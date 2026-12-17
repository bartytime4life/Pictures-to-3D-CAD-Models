"""Regression checks for the files published from this repository."""

import gzip
import io
from zipfile import ZipFile

import pytest

from scripts.check_repository_privacy import ROOT, check_identity, check_index, inspect


def test_nested_archives_keep_contact_details_and_home_paths_out_of_public_builds():
    archive = io.BytesIO()
    with ZipFile(archive, "w") as package:
        package.writestr("log.gz", gzip.compress(b"/home/" + b"sample-account/parts"))
        package.writestr("file.txt", b"example@" + b"example.com")
        package.writestr("subdir/.env.local", b"")
    assert inspect("study.zip", archive.getvalue()) == {
        "home directory",
        "private filename",
        "contact address",
    }


def test_local_files_private_keys_and_templates():
    assert inspect("sample/.env.example", b"") == set()
    assert inspect(".local/.env.example", b"") == {"private filename"}
    assert inspect("run.xml", b'<testsuite hostname="localhost"/>') == set()
    assert inspect("run.xml", b"<testsuite host" + b'name="test-pc"/>') == {"machine hostname"}
    assert inspect("file.txt", b"-----BEGIN " + b"OPENSSH PRIVATE KEY-----") == {"private key"}
    assert inspect("demo.txt", b"C:\\Users\\" + b"sample\\parts") == {"home directory"}
    for filename in ["catalog.sqlite3-wal", "folder/photo-library.csv", "backup.pfx", ".local/x"]:
        assert inspect(filename, b"") == {"private filename"}


def test_private_profile_paths_and_hostnames():
    for profile in (b"C:\\Users\\" + b"Sample Person\\Documents", b"/Users/" + b"sample"):
        assert inspect("log.txt", profile) == {"home directory"}
    assert inspect("run.xml", b"<testsuite HOST" + b"NAME='sample-pc'/>") == {"machine hostname"}


def test_contact_in_filename_and_github_attribution():
    assert inspect("data/sample@" + "example.com.png", b"\0") == {"contact address"}
    assert inspect("log.txt", b"123+sample@users.noreply.github.com") == set()
    assert inspect("log.txt", b"noreply@github.com") == set()


def test_effective_git_emails_are_checked_separately_without_printing(monkeypatch, capsys):
    for role in ("AUTHOR", "COMMITTER"):
        monkeypatch.setenv(f"GIT_{role}_NAME", "Sample")
        monkeypatch.setenv(f"GIT_{role}_EMAIL", "123+sample@users.noreply.github.com")
    assert check_identity() == []
    for role in ("AUTHOR", "COMMITTER"):
        with monkeypatch.context() as env:
            env.setenv(f"GIT_{role}_EMAIL", "private@example.invalid")
            assert check_identity() == [f"Git {role.lower()} needs a GitHub no-reply address"]
            assert capsys.readouterr() == ("", "")


@pytest.mark.skipif(not (ROOT / ".git").exists(), reason="source archive without a Git index")
def test_published_files_do_not_contain_private_data():
    assert check_index() == [], "Use git ls-files -s to locate the flagged blobs"
