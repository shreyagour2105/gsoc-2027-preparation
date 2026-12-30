import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_switch(self):
        self.assertEqual(run(EXAMPLE)[3]["results"], [])

    def test_stale_reply(self):
        states = run(EXAMPLE)
        self.assertEqual(states[-2]["results"], [])
        self.assertEqual(states[-1]["results"], ["b"])


if __name__ == "__main__":
    unittest.main()
