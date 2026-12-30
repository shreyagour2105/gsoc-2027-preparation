import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_locked(self):
        self.assertEqual(run(EXAMPLE), [[1, 0], [0.75, 0.25], [0.75, 0]])

    def test_shape(self):
        with self.assertRaises(ValueError):
            run(dict(EXAMPLE, noise=[[0]]))

    def test_fractional_steps(self):
        with self.assertRaises(ValueError):
            run(dict(EXAMPLE, steps=1.5))


if __name__ == "__main__":
    unittest.main()
