import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_unknown(self):
        self.assertEqual(run(EXAMPLE)["review"], ["X"])

    def test_no_overlap(self):
        self.assertEqual(run(dict(EXAMPLE, claims=[["A", "Friday"]]))["accepted"], [])


if __name__ == "__main__":
    unittest.main()
