import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_match(self):
        self.assertEqual(
            run(EXAMPLE), {"time": "6", "price": "88", "filled": 5, "remaining": [3, 0]}
        )

    def test_expired(self):
        self.assertIsNone(run(dict(EXAMPLE, duration=5)))


if __name__ == "__main__":
    unittest.main()
