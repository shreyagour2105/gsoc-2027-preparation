import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_deduplicate(self):
        self.assertEqual(len(run({"items": EXAMPLE["items"] * 2})), 2)

    def test_gitea(self):
        self.assertEqual(
            run(
                {
                    "items": [
                        {"provider": "gitea", "repo": "x", "kind": "issue", "number": 2}
                    ]
                }
            )[0]["id"],
            "2",
        )


if __name__ == "__main__":
    unittest.main()
