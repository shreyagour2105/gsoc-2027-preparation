import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_system(self):
        self.assertEqual(run(EXAMPLE)["mode"], "dark")

    def test_manual(self):
        self.assertEqual(run(dict(EXAMPLE, mode="light"))["mode"], "light")


if __name__ == "__main__":
    unittest.main()
