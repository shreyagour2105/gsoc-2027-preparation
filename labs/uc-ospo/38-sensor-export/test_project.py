import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_csv(self):
        self.assertIn("1,2,4,0.5", run(EXAMPLE))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            run(dict(EXAMPLE, equation=["a", "**", "b"]))


if __name__ == "__main__":
    unittest.main()
