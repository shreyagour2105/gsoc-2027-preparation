import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_interference(self):
        self.assertEqual(run(EXAMPLE)["squared"], 10)

    def test_cancellation(self):
        self.assertEqual(run({"terms": [[2, 3], [-2, -3]]})["squared"], 0)


if __name__ == "__main__":
    unittest.main()
