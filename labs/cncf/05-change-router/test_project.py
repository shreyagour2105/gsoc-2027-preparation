import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_fanout(self):
        self.assertEqual([r["topic"] for r in run(EXAMPLE)], ["alerts", "warehouse"])

    def test_replay(self):
        self.assertEqual(
            run(dict(EXAMPLE, changes=EXAMPLE["changes"] * 2)), run(EXAMPLE)
        )


if __name__ == "__main__":
    unittest.main()
