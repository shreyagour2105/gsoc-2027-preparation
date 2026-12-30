import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_revision(self):
        self.assertEqual(
            len(run(dict(EXAMPLE, reviews=EXAMPLE["reviews"] * 2))["c1"]["reviews"]), 1
        )

    def test_missing_source(self):
        with self.assertRaises(ValueError):
            run(dict(EXAMPLE, reviews=[["c1", "a", "supported", ""]]))


if __name__ == "__main__":
    unittest.main()
