import unittest

from project import EXAMPLE, run


class TestLab(unittest.TestCase):
    def test_deduplicate(self):
        self.assertEqual(len(run({"items": EXAMPLE["items"] * 2})), 2)

    def test_gitea_commit_survives_filter(self):
        items = [
            {"provider": "gitea", "repo": "app", "kind": "commit", "hash": "abc123"},
            {"provider": "gitea", "repo": "other", "kind": "commit", "hash": "def456"},
        ]
        self.assertEqual(
            run({"items": items, "repos": ["app"]}),
            [{"provider": "gitea", "repo": "app", "kind": "commit", "id": "abc123"}],
        )
        self.assertEqual(run({"items": items, "repos": []}), [])

    def test_provider_identity(self):
        rows = [
            {"provider": name, "repo": "app", "kind": "commit", "hash": "abc123"}
            for name in ("gitlab", "gitea", "bitbucket")
        ]
        self.assertEqual(len(run({"items": rows + rows})), 3)

    def test_report_summary(self):
        from project import summarize

        counts = summarize(EXAMPLE)
        self.assertEqual(counts, {"gitlab": {"review": 1}, "bitbucket": {"review": 1}})
        self.assertEqual(summarize(dict(EXAMPLE, repos=[])), {})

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

    def test_grouped_counts(self):
        from project import summarize

        items = EXAMPLE["items"] + [
            {"provider": "gitlab", "repo": "app", "kind": "commit", "hash": "c1"}
        ]
        self.assertEqual(
            summarize({"items": items * 2})["gitlab"], {"review": 1, "commit": 1}
        )


if __name__ == "__main__":
    unittest.main()
