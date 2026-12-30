import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_phase(self):
        self.assertAlmostEqual(run(EXAMPLE)["phase_steps"][0], 1.57079632679)

    def test_constant(self):
        self.assertEqual(run(dict(EXAMPLE, samples=[[1, 0]] * 3))["phase_steps"], [0.0])

    def test_invalid_taps(self):
        with self.assertRaises(ValueError):
            run(dict(EXAMPLE, taps=True))


if __name__ == "__main__":
    unittest.main()
