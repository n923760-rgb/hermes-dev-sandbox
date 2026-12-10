"""Exercise the text statistics CLI as a user would run it."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class TextStatsCLITests(unittest.TestCase):
    def setUp(self):
        self.tmp = self.enterContext(tempfile.TemporaryDirectory())
        self.input_path = Path(self.tmp) / "input.txt"

    def run_cli(self):
        return subprocess.run(
            [sys.executable, "-B", "-m", "text_stats", str(self.input_path)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
            timeout=5,
        )

    def assert_counts(self, expected):
        result = self.run_cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, expected)
        self.assertEqual(result.stderr, "")

    def test_counts_utf8_words_and_blank_lines(self):
        self.input_path.write_text("café\tworld\n\nhello moon\n", encoding="utf-8")
        self.assert_counts("Lines: 3\nWords: 4\n")

    def test_empty_file_has_zero_counts(self):
        self.input_path.write_bytes(b"")
        self.assert_counts("Lines: 0\nWords: 0\n")

    def test_counts_mixed_line_boundaries_without_final_newline(self):
        self.input_path.write_bytes("one\r\ntwo\rthree\u2028four".encode("utf-8"))
        self.assert_counts("Lines: 4\nWords: 4\n")

    def test_missing_file_reports_clean_error(self):
        result = self.run_cli()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("cannot read input", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_invalid_utf8_reports_clean_error(self):
        self.input_path.write_bytes(b"\xff\xfe")
        result = self.run_cli()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("not valid UTF-8", result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
