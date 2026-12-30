import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_perfect(self):
        self.assertEqual(run(EXAMPLE), 1)

    def test_independent(self):
        self.assertEqual(run(dict(EXAMPLE, moving=[0, 1, 0, 1])), 0)


if __name__ == "__main__":
    unittest.main()
