import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_retry(self):
        self.assertEqual(run(EXAMPLE), {"completed": 2, "retries": 1, "next": None})

    def test_skip(self):
        with self.assertRaises(ValueError):
            run(dict(EXAMPLE, attempts=[[1, True]]))

    def test_reject_truthy_text(self):
        with self.assertRaises(ValueError):
            run(dict(EXAMPLE, attempts=[[0, "false"]]))


if __name__ == "__main__":
    unittest.main()
