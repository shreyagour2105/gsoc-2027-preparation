import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_threshold(self):
        self.assertEqual(run(EXAMPLE)[0]["channels"], 2)

    def test_expiry(self):
        self.assertEqual(run(dict(EXAMPLE, window=3)), [])


if __name__ == "__main__":
    unittest.main()
