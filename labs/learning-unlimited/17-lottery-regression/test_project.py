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


if __name__ == "__main__":
    unittest.main()
