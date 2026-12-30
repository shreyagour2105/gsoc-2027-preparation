import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_compact(self):
        self.assertEqual(run(dict(EXAMPLE, width=300))["items"][2]["row"], 2)

    def test_hide(self):
        self.assertEqual(len(run(dict(EXAMPLE, show_meters=False))["items"]), 2)


if __name__ == "__main__":
    unittest.main()
