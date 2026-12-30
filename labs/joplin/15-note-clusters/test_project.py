import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_tags(self):
        self.assertEqual(run(EXAMPLE)[0]["tags"], ["pytest", "python"])

    def test_isolated(self):
        self.assertEqual(len(run(EXAMPLE)), 2)


if __name__ == "__main__":
    unittest.main()
