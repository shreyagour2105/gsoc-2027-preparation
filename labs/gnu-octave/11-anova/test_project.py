import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_statistic(self):
        self.assertEqual(run(EXAMPLE)["F"], 13.5)

    def test_constant(self):
        self.assertIsNone(run({"groups": [[1, 1], [2, 2]]})["F"])


if __name__ == "__main__":
    unittest.main()
