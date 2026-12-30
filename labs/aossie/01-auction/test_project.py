import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_match(self):
        self.assertEqual(
            run(EXAMPLE), {"time": "6", "price": "88", "filled": 5, "remaining": [3, 0]}
        )

    def test_cutoff_is_inclusive(self):
        self.assertEqual(run(dict(EXAMPLE, duration=6))["time"], "6")

    def test_fractional_crossing(self):
        result = run(dict(EXAMPLE, sell=[69, 3, 5]))
        self.assertEqual((result["time"], result["price"]), ("31/5", "438/5"))

    def test_reject_non_integer(self):
        for quantity in (True, 2.5):
            with self.subTest(quantity=quantity), self.assertRaises(ValueError):
                run(dict(EXAMPLE, buy=[100, 2, quantity]))

    def test_zero_slope(self):
        self.assertIsNone(run(dict(EXAMPLE, buy=[100, 0, 8], sell=[70, 0, 5])))
        self.assertEqual(
            run(dict(EXAMPLE, buy=[70, 0, 8], sell=[70, 0, 5]))["time"], "0"
        )

    def test_trace(self):
        from project import trace

        self.assertEqual(
            trace(EXAMPLE, [0, 6, 10]),
            [
                {"time": 0, "bid": 100, "ask": 70, "gap": 30},
                {"time": 6, "bid": 88, "ask": 88, "gap": 0},
                {"time": 10, "bid": 80, "ask": 100, "gap": -20},
            ],
        )
        with self.assertRaises(ValueError):
            trace(EXAMPLE, [11])

    def test_expired(self):
        self.assertIsNone(run(dict(EXAMPLE, duration=5)))


if __name__ == "__main__":
    unittest.main()
