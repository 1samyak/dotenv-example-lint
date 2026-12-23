import unittest
from env_lint import lint

class EnvLintTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(lint(["# sample", "", " export PORT = 8000", "HOST="],
                              ["PORT", "HOST"]), [])

    def test_duplicate(self):
        self.assertEqual(lint(["A=x", "A=y"]), ["line 2: duplicate key A"])

    def test_missing(self):
        self.assertEqual(lint(["A="], ["C", "B"]), ["missing key B", "missing key C"])

    def test_invalid(self):
        self.assertEqual(lint(["1BAD=x", "oops"]), ["line 1: invalid assignment",
                                                     "line 2: invalid assignment"])

    def test_values_not_output(self):
        issues = lint(["TOKEN=private-synthetic-value", "TOKEN=other-value"])
        self.assertNotIn("private-synthetic-value", str(issues))

    def test_invalid_required(self):
        with self.assertRaises(ValueError):
            lint([], ["BAD-KEY"])

if __name__ == "__main__":
    unittest.main()
