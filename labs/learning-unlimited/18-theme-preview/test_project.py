import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_contrast(self):
        self.assertEqual(run({"surface": "#000000", "text": "#ffffff"})["contrast"], 21)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            run(dict(EXAMPLE, text="red"))


if __name__ == "__main__":
    unittest.main()
