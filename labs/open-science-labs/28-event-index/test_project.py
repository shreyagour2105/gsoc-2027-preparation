import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_duplicate(self):
        self.assertEqual(len(run(EXAMPLE)), 1)

    def test_date(self):
        self.assertEqual(run(dict(EXAMPLE, **{"from": "2027-02-01"})), [])


if __name__ == "__main__":
    unittest.main()
