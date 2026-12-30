import unittest


class TestStudy(unittest.TestCase):
    def test_reserved_assignment(self):
        from assignment import eligibility

        self.assertEqual(
            eligibility({"state": "open", "labels": ["reserved"], "assignees": []}),
            "reserved",
        )

    def test_issue_state(self):
        from assignment import eligibility

        record = {"state": "open", "labels": [], "assignees": []}
        self.assertEqual(eligibility(record), "eligible")
        self.assertEqual(eligibility(dict(record, state="closed")), "closed")
        self.assertEqual(eligibility(dict(record, assignees=["someone"])), "assigned")
        self.assertEqual(eligibility(dict(record, pull_request={})), "not an issue")


if __name__ == "__main__":
    unittest.main()
