"""Write the checksum manifest and the portable archive (standard library only).

    python3 scripts/make-dist.py           # write SHA256SUMS and the ZIP in dist/
    python3 scripts/make-dist.py --check   # verify SHA256SUMS against the files; exit 1 on mismatch

Paths in SHA256SUMS are relative to the folder above reference-library/ (the
repository root), so ``sha256sum -c reference-library/SHA256SUMS`` works from
there. The ZIP uses sorted entries, fixed timestamps (library.json date) and
fixed permissions, so unchanged sources give a byte-identical archive. The
reviewed DIST-FILES.txt is the sole inventory, even outside a Git checkout.
SHA256SUMS and dist/ are build products and are not committed.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

LIB_DIR = Path(__file__).resolve().parent.parent
TOP = LIB_DIR.parent
MANIFEST = LIB_DIR / 'SHA256SUMS'
INVENTORY = 'DIST-FILES.txt'


def release_file(name: str) -> Path:
    """Only regular files with plain, library-relative paths may be distributed."""
    path = LIB_DIR
    for part in name.split('/'):
        if name != '.gitignore' and not re.fullmatch(r'[A-Za-z0-9_-][A-Za-z0-9_.-]*', part):
            raise ValueError('Invalid release path in DIST-FILES.txt')
        path = path / part
        if path.is_symlink():
            raise ValueError(f'Release paths must not contain symbolic links: {name}')
    if not path.is_file():
        raise ValueError(f'Missing release file: {name}')
    return path


def library_files() -> list[Path]:
    names = release_file(INVENTORY).read_text(encoding='utf-8').splitlines()
    if names != sorted(set(names)) or not {INVENTORY, 'library.json'} <= set(names):
        raise ValueError('Keep DIST-FILES.txt sorted, unique and complete')
    for name in names:
        # Never distribute personal build directories, even if added to the inventory.
        if (name.startswith('output/') and name != 'output/pdf/pictures-to-printable-cad.pdf'
                or name.startswith(('examples/output/', 'tmp/', 'dist/', 'node_modules/'))
                or name == MANIFEST.name):
            raise ValueError(f'Local output is not a release input: {name}')
    return [release_file(name) for name in names]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b''):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    files = library_files()
    if MANIFEST.is_symlink():
        raise ValueError('SHA256SUMS must not be a symbolic link')
    # Recompute from reviewed inputs. Never follow paths supplied by a previous manifest.
    manifest = ''.join(f'{sha256(p)}  {p.relative_to(TOP).as_posix()}\n' for p in files)
    if '--check' in sys.argv:
        matches = MANIFEST.is_file() and MANIFEST.read_text(encoding='utf-8') == manifest
        problems = [] if matches else ['Manifest missing or different from the reviewed release files']
        print(json.dumps({'manifest': MANIFEST.relative_to(TOP).as_posix(),
                          'entries': len(files), 'problems': problems}, indent=2))
        return 0 if matches else 1
    lib = json.loads((LIB_DIR / 'library.json').read_text(encoding='utf-8'))
    if not re.fullmatch(r'[A-Za-z0-9_-][A-Za-z0-9_.-]*\.zip', lib['archive_name']):
        raise ValueError('Expected a ZIP filename in library.json')
    archive = LIB_DIR / 'dist' / lib['archive_name']
    if archive.parent.is_symlink() or archive.is_symlink():
        raise ValueError('Archive paths must not contain symbolic links')
    MANIFEST.write_text(manifest, encoding='utf-8')
    stamp = tuple(int(x) for x in lib['date'].split('-')) + (12, 0, 0)
    archive.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for p in files + [MANIFEST]:
            info = zipfile.ZipInfo(p.relative_to(TOP).as_posix(), date_time=stamp)
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            zf.writestr(info, p.read_bytes(), compresslevel=9)
    print(json.dumps({'files': len(files), 'manifest': str(MANIFEST.relative_to(TOP)),
                      'archive': str(archive.relative_to(TOP)), 'archive_bytes': archive.stat().st_size,
                      'archive_sha256': sha256(archive)}, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
