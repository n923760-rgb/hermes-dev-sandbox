import hashlib
import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import file_manifest  # noqa: E402


class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        (self.root / "a.txt").write_text("alpha\n")
        (self.root / "empty.txt").write_bytes(b"")
        (self.root / "sub").mkdir()
        (self.root / "sub" / "b.bin").write_bytes(b"\x00\x01\x02")
        (self.root / ".git").write_text("gitdir: /tmp/example.git\n")
        (self.root / "sub" / ".git").mkdir()
        (self.root / "sub" / ".git" / "config").write_text("secret\n")
        os.symlink(self.root / "a.txt", self.root / "link.txt")

    def test_manifest_is_deterministic_and_skips_git_and_symlinks(self):
        first = file_manifest.build_manifest(self.root)
        second = file_manifest.build_manifest(self.root)
        self.assertEqual(first, second)
        self.assertEqual([item["path"] for item in first["files"]],
                         ["a.txt", "empty.txt", "sub/b.bin"])
        self.assertEqual(first["count"], 3)
        self.assertEqual(first["total_bytes"], 9)
        by_path = {item["path"]: item for item in first["files"]}
        self.assertEqual(by_path["a.txt"]["sha256"],
                         hashlib.sha256(b"alpha\n").hexdigest())
        self.assertEqual(by_path["a.txt"]["size"], 6)
        self.assertEqual(by_path["a.txt"]["mode"],
                         format(stat.S_IMODE((self.root / "a.txt").stat().st_mode), "04o"))
        self.assertNotIn("link.txt", by_path)
        self.assertNotIn(".git/config", by_path)

    def test_exclude_filters_relative_paths(self):
        result = file_manifest.build_manifest(self.root, excludes=["*.bin"])
        self.assertEqual([item["path"] for item in result["files"]],
                         ["a.txt", "empty.txt"])

    def test_missing_root_is_rejected(self):
        with self.assertRaises(file_manifest.ManifestError):
            file_manifest.build_manifest(self.root / "missing")

    def test_file_root_is_rejected(self):
        with self.assertRaises(file_manifest.ManifestError):
            file_manifest.build_manifest(self.root / "a.txt")

    def test_cli_outputs_json_and_exit_zero(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "file_manifest.py"), str(self.root)],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        data = json.loads(result.stdout)
        self.assertEqual(data["count"], 3)
        self.assertEqual(data["root"], str(self.root.resolve()))

    def test_cli_missing_root_exits_two(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "file_manifest.py"),
             str(self.root / "missing")],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
        self.assertEqual(result.returncode, 2)
        self.assertIn("MANIFEST_ERROR", result.stderr.decode())


if __name__ == "__main__":
    unittest.main()
