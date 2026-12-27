"""Tests use synthetic files only, not APK execution or unpacking."""
import hashlib
import tempfile
import unittest
from pathlib import Path
from verify_artifacts import verify


class IntegrityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "sample.bin").write_bytes(b"synthetic fixture")
        self.row = {
            "path": "sample.bin",
            "size_bytes": len(b"synthetic fixture"),
            "sha256": hashlib.sha256(b"synthetic fixture").hexdigest(),
        }

    def tearDown(self):
        self.tmp.cleanup()

    def run_check(self, rows):
        return verify(self.root, {"schema_version": 1, "artifacts": rows})

    def test_valid(self):
        self.assertEqual(self.run_check([self.row]), (["sample.bin"], []))

    def test_hash_mismatch_even_if_size_matches(self):
        (self.root / "sample.bin").write_bytes(b"synthetic tamper!")
        self.assertEqual(len(self.run_check([self.row])[1]), 1)

    def test_missing_file(self):
        (self.root / "sample.bin").unlink()
        self.assertEqual(len(self.run_check([self.row])[1]), 1)

    def test_duplicate_path(self):
        self.assertEqual(len(self.run_check([self.row, self.row])[1]), 1)

    def test_path_traversal(self):
        self.assertEqual(len(self.run_check([dict(self.row, path="../sample.bin")])[1]), 1)

    def test_empty_inventory(self):
        self.assertEqual(len(self.run_check([])[1]), 1)


if __name__ == "__main__":
    unittest.main()
