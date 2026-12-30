import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_fold(self):
        self.assertEqual(len(run(EXAMPLE)), 2)

    def test_unfold(self):
        self.assertEqual(
            [r["depth"] for r in run(dict(EXAMPLE, collapsed=[]))], [0, 0, 1, 1]
        )


if __name__ == "__main__":
    unittest.main()
