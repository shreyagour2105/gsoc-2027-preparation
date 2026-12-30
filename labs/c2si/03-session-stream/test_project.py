import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_isolation(self):
        self.assertEqual(run(EXAMPLE), [[], ["paused"]])

    def test_closed(self):
        with self.assertRaises(ValueError):
            run({"events": [["open", "a"], ["close", "a"], ["read", "a"]]})


if __name__ == "__main__":
    unittest.main()
