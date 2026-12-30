import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_mismatch(self):
        report = run(EXAMPLE)
        self.assertEqual(report["drafts"]["2020-12"]["fail"], 1)
        self.assertEqual(report["exit_status"], 0)

    def test_error(self):
        self.assertEqual(
            run({"rows": [{"draft": "7", "error": "invalid harness"}]})["exit_status"],
            1,
        )


if __name__ == "__main__":
    unittest.main()
