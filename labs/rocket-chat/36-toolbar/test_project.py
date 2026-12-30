import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_priority(self):
        self.assertEqual(run(EXAMPLE)["visible"], ["pin", "info", "search"])

    def test_disabled(self):
        self.assertEqual(run(dict(EXAMPLE, actions=["call"]))["visible"], ["call"])


if __name__ == "__main__":
    unittest.main()
