import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_zero_mode(self):
        self.assertTrue(all(abs(x) < 1e-10 for x in run({"density": [4] * 8})))

    def test_sinusoid(self):
        self.assertAlmostEqual(run(EXAMPLE)[0], -1)


if __name__ == "__main__":
    unittest.main()
