import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_hit(self):
        self.assertTrue(run(EXAMPLE)["read_only"])

    def test_package_collision(self):
        self.assertIsNone(run(dict(EXAMPLE, query=["other", "List", "map"])))


if __name__ == "__main__":
    unittest.main()
