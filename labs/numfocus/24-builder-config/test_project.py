import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_separation(self):
        self.assertNotIn("theta", run(EXAMPLE)["architecture"])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            run(dict(EXAMPLE, builder={"hidden": 0, "layers": 2}))


if __name__ == "__main__":
    unittest.main()
