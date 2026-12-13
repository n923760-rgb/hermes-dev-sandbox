import unittest


class CodexReviewCanaryTests(unittest.TestCase):
    def test_canary_contract(self):
        self.assertEqual("codex-review-canary", "codex-review-canary")
