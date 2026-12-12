import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class RepositoryTests(unittest.TestCase):

    def test_readme_exists(self):
        self.assertTrue((ROOT / "README.md").is_file())

    def test_readme_not_empty(self):
        self.assertTrue(
            (ROOT / "README.md").read_text().strip()
        )

    def test_gitignore_exists(self):
        self.assertTrue((ROOT / ".gitignore").is_file())

if __name__ == "__main__":
    unittest.main()
