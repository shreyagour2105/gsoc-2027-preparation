import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_overlap(self):
        self.assertEqual(run(EXAMPLE)["red"]["total"], 5)

    def test_removal(self):
        self.assertEqual(run(dict(EXAMPLE, removed=["a"]))["blue"]["total"], 0)


if __name__ == "__main__":
    unittest.main()
