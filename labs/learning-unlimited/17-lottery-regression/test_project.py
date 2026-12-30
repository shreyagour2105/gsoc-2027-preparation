import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_capacity(self):
        for count in range(8):
            result = run(dict(EXAMPLE, capacity=count))
            self.assertEqual(len(result["assigned"]), min(3, count))
            self.assertCountEqual(
                result["assigned"] + result["waiting"], EXAMPLE["students"]
            )

    def test_duplicate(self):
        self.assertEqual(run(dict(EXAMPLE, students=["A", "A"]))["assigned"], ["A"])

    def test_boolean_capacity(self):
        with self.assertRaises(ValueError):
            run(dict(EXAMPLE, capacity=True))


if __name__ == "__main__":
    unittest.main()
