import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_multitag(self):
        self.assertEqual(len(run(EXAMPLE)[0]["categories"]), 3)

    def test_intersection(self):
        self.assertEqual(run(dict(EXAMPLE, require=["cuisine.vegan"])), [])


if __name__ == "__main__":
    unittest.main()
