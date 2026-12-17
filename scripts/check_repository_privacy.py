"""Inspect the Git index for accidental disclosures without printing matched data."""

from __future__ import annotations

import argparse
import gzip
import io
import re
import subprocess
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 128 * 1024 * 1024  # Largest current decoded report is about 92 MB.
PRIVATE_FILE = re.compile(
    r"(?:^|/)(?:\.env(?!\.example$)(?:\..*)?|\.netrc|\.npmrc|id_rsa|id_ed25519|credentials\.json|"
    r"service-account[^/]*\.json|photo-library\.(?:json|csv)|"
    r"[^/]*\.(?:key|pem|p12|pfx|jks|(?:sqlite3?|db)(?:-wal|-shm)?))$"
    r"|(?:^|/)(?:\.ssh|\.aws|\.local|uploads)/",
    re.IGNORECASE,
)
# Match the start of a profile, including a bare home directory or a name with spaces.
HOME = re.compile(rb"""(?:/(?:home|Users)/|(?i:[a-z]:[\\/]+users[\\/]+))([^/\\\s"'<>]+)""")
CONTACT = re.compile(
    rb"[\w.+-]{1,64}@(?:[\w-]+\.)+(?:com|net|org|edu|gov|us|io|me|co|uk|de|ca|app|dev|ai)\b",
    re.IGNORECASE,
)
NOREPLY = re.compile(
    rb"(?:[\w.+-]+@users\.noreply\.github\.com|noreply@github\.com)", re.IGNORECASE
)
HOSTNAME = re.compile(rb"""\bhostname["']?\s*[:=]\s*["']([^"']{1,255})["']""", re.IGNORECASE)
KEY = re.compile(rb"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----")


def has_contact(value: bytes) -> bool:
    if b"@" not in value:
        return False
    return any(not NOREPLY.fullmatch(m[0]) for m in CONTACT.finditer(value))


def check_identity() -> list[str]:
    """Check Git's effective identities, including environment overrides, without logging them."""
    findings = []
    for role in ("AUTHOR", "COMMITTER"):
        identity = subprocess.run(
            ["git", "var", f"GIT_{role}_IDENT"], cwd=ROOT, capture_output=True, check=False
        )
        address = re.search(rb"<([^<>]+)> \d+ [+-]\d{4}\s*$", identity.stdout)
        if identity.returncode or not address or not NOREPLY.fullmatch(address[1]):
            findings.append(f"Git {role.lower()} needs a GitHub no-reply address")
    return findings


def inspect(name: str, data: bytes, depth: int = 0) -> set[str]:
    """Read archives in memory only. Do not extract files or import embedded code."""
    flags = set()
    name = name.replace("\\", "/")
    if PRIVATE_FILE.search(name):
        flags.add("private filename")
    if depth > 3 or len(data) > MAX_BYTES:
        return flags | {"archive limit exceeded"}
    if any(m[1] not in {b"me", b"you"} for m in HOME.finditer(data)):
        flags.add("home directory")
    if has_contact(name.encode()) or (b"\0" not in data and has_contact(data)):
        flags.add("contact address")
    if b"\0" not in data and any(m[1].lower() != b"localhost" for m in HOSTNAME.finditer(data)):
        flags.add("machine hostname")
    if KEY.search(data):
        flags.add("private key")
    if data.startswith(b"\x1f\x8b"):
        with gzip.GzipFile(fileobj=io.BytesIO(data)) as stream:
            flags.update(inspect(name.removesuffix(".gz"), stream.read(MAX_BYTES + 1), depth + 1))
    elif data.startswith(b"PK\x03\x04"):
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            entries = archive.infolist()
            if sum(item.file_size for item in entries) > MAX_BYTES:
                return flags | {"archive limit exceeded"}
            for entry in entries:
                flags.update(inspect(entry.filename, archive.read(entry), depth + 1))
    return flags


def check_index() -> list[str]:
    # Use staged bytes, even when the working file has additional unstaged edits.
    entries = subprocess.check_output(["git", "ls-files", "-sz"], cwd=ROOT)
    findings = []
    with subprocess.Popen(
        ["git", "cat-file", "--batch"], cwd=ROOT, stdin=subprocess.PIPE, stdout=subprocess.PIPE
    ) as git:
        for entry in entries.split(b"\0"):
            if not entry:
                continue
            meta, path = entry.split(b"\t", 1)
            mode, oid, stage = meta.split()
            if mode == b"160000":  # Submodules store a commit ID, not file contents.
                continue
            git.stdin.write(oid + b"\n")
            git.stdin.flush()
            obj, kind, size = git.stdout.readline().split()
            if obj != oid or kind != b"blob" or stage != b"0":
                raise ValueError("Expected a resolved file in the Git index")
            raw = git.stdout.read(int(size))
            if len(raw) != int(size) or git.stdout.read(1) != b"\n":
                raise ValueError("Incomplete Git object")
            try:
                flags = inspect(path.decode(errors="replace"), raw)
            except (OSError, EOFError, RuntimeError, zipfile.BadZipFile):
                flags = {"unreadable archive"}
            if flags:
                # Identify the offending blob without copying private paths or values to CI.
                findings.append(f"{oid[:12].decode()}  {', '.join(sorted(flags))}")
        git.stdin.close()
        if git.wait():
            raise RuntimeError("Git object reader failed")
    return findings


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check-identity",
        action="store_true",
        help="Require GitHub no-reply author and committer addresses",
    )
    args = parser.parse_args()
    problems = check_index()
    if args.check_identity:
        problems.extend(check_identity())
    if problems:
        print("Review staged blobs with git ls-files -s before publishing.")
        print("\n".join(problems))
        raise SystemExit(1)
    print("Staged privacy checks passed.")
