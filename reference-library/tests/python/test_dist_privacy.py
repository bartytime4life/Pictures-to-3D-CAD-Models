"""Keep private inputs out of both the portable library and its checksums."""
import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

import _helpers


SPEC = importlib.util.spec_from_file_location("make_dist", _helpers.ROOT / "scripts/make-dist.py")
dist = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(dist)


class Packaging(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.top = Path(temp.name)
        self.library = self.top / "reference-library"
        self.inventory = self.library / dist.INVENTORY
        self.manifest = self.library / "SHA256SUMS"
        self.archive = self.library / "dist/library.zip"
        patch = mock.patch.multiple(dist, TOP=self.top, LIB_DIR=self.library, MANIFEST=self.manifest)
        patch.start()
        self.addCleanup(patch.stop)
        self.public = {dist.INVENTORY, "library.json", "output/pdf/pictures-to-printable-cad.pdf",
                       "examples/openscad-starter/plate/model.stl", "assets/data/openscad-models.json"}
        for name in self.public:
            self.write(name)
        self.write("library.json", json.dumps({"date": "2026-01-01", "archive_name": "library.zip"}))
        self.list_files(self.public)

    def write(self, name, content="fixture"):
        path = self.library / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def list_files(self, names):
        self.inventory.write_text("".join(name + "\n" for name in sorted(names)), encoding="utf-8")

    def run_dist(self, *args):
        with mock.patch("sys.argv", ["make-dist.py", *args]), contextlib.redirect_stdout(io.StringIO()):
            return dist.main()

    def test_personal_files_excluded_from_archive_and_checksums_without_git(self):
        for name in ("output/my-measured-part/parameters.csv", "output/my-measured-part/model.stl",
                     ".venv/lib/private.py", ".cache/file", ".env", "assets/.env.local", ".local/library.db",
                     "assets/data/private.json", "examples/family.jpg", "personal.key", "notes.txt"):
            self.write(name, "private fixture")
        self.assertEqual(self.run_dist(), 0)
        expected = {"reference-library/" + name for name in self.public}
        with zipfile.ZipFile(self.archive) as bundle:
            self.assertEqual(set(bundle.namelist()), expected | {"reference-library/SHA256SUMS"})
            manifest = bundle.read("reference-library/SHA256SUMS").decode().splitlines()
            self.assertEqual({row.split("  ")[1] for row in manifest}, expected)
        self.assertEqual(self.run_dist("--check"), 0)
        self.write("assets/data/openscad-models.json", "changed")
        self.assertEqual(self.run_dist("--check"), 1)

    def test_unapproved_input_cannot_be_added_through_a_stale_checksum_file(self):
        self.assertEqual(self.run_dist(), 0)
        with self.manifest.open("a", encoding="utf-8") as handle:
            handle.write("0" * 64 + "  ../private.txt\n")
        self.assertEqual(self.run_dist("--check"), 1)

    def test_invalid_inventory_refuses_release(self):
        for name in ("missing.txt", "../outside", "/outside", "assets/../../outside",
                     "assets/.env", "output/private.stl", "examples/output/private.stl"):
            with self.subTest(name=name):
                self.list_files(self.public | {name})
                with self.assertRaises(ValueError):
                    self.run_dist()
                self.assertFalse(self.archive.exists())

    def test_links_cannot_replace_a_reviewed_file_or_folder(self):
        self.write("personal/file.txt")
        try:
            (self.library / "link").symlink_to("personal", target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("symbolic links unavailable")
        (self.library / "link.txt").symlink_to("personal/file.txt")
        for name in ("link.txt", "link/file.txt"):
            with self.subTest(name=name):
                self.list_files(self.public | {name})
                with self.assertRaisesRegex(ValueError, "symbolic links"):
                    self.run_dist()
                self.assertFalse(self.manifest.exists())


if __name__ == "__main__":
    unittest.main()
