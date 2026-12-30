import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_means(self):
        self.assertEqual(run(EXAMPLE)["centers"], [0.5, 9.5])

    def test_empty(self):
        self.assertEqual(run(dict(EXAMPLE, centers=[0, 10, 50]))["centers"][2], 50)


if __name__ == "__main__":
    unittest.main()
