import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(run(EXAMPLE)["docs"]["uptime"], 0.5)

    def test_empty(self):
        self.assertEqual(run({"checks": []}), {})


if __name__ == "__main__":
    unittest.main()
