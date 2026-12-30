import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_priority(self):
        self.assertEqual(run(EXAMPLE)["visible"], ["pin", "info", "search"])

    def test_disabled(self):
        self.assertEqual(run(dict(EXAMPLE, actions=["call"]))["visible"], ["call"])

    def test_capacity(self):
        with self.assertRaises(ValueError):
            run(dict(EXAMPLE, limit=True))

    def test_duplicate_pins(self):
        result = run(dict(EXAMPLE, pinned=["pin", "pin", "gone"], limit=0))
        self.assertEqual(result["visible"], ["pin"])
        self.assertCountEqual(result["overflow"], ["info", "search", "call"])


if __name__ == "__main__":
    unittest.main()
