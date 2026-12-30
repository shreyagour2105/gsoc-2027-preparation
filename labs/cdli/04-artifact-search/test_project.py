import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_typo(self):
        self.assertEqual(run(EXAMPLE)["matches"][0]["id"], 1)

    def test_unknown(self):
        self.assertEqual(run(dict(EXAMPLE, filters={"site": "XYZ"}))["matches"], [])


if __name__ == "__main__":
    unittest.main()
