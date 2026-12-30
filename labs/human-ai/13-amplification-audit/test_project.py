import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_repeats(self):
        self.assertAlmostEqual(run(EXAMPLE)["forum"]["repeat_fraction"], 1 / 3)

    def test_empty(self):
        self.assertEqual(run({"events": []}), {})


if __name__ == "__main__":
    unittest.main()
