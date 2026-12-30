import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch
from urllib.error import URLError

import triage


class TriageTests(unittest.TestCase):
    def setUp(self):
        self.repo = triage.REPOS[0]
        self.issue = {"state": "open", "number": 42, "assignees": []}

    def links(self, *items):
        return list(triage.review_links(self.repo, list(items)))

    def test_builds_link_without_copying_user_data(self):
        item = dict(self.issue, title="Example title", body="Example body")
        self.assertEqual(self.links(item), [f"https://github.com/{self.repo}/issues/42"])

    def test_skips_pull_requests_and_closed_issues(self):
        self.assertEqual(self.links(dict(self.issue, pull_request={}),
                                    dict(self.issue, state="closed")), [])

    def test_skips_assigned_and_unknown_assignment(self):
        self.assertEqual(self.links(dict(self.issue, assignees=[{}]),
                                    dict(self.issue, assignee={"id": 1}),
                                    {"state": "open", "number": 8}), [])

    def test_skips_invalid_ids(self):
        for number in (True, 0, -1, "4", None):
            with self.subTest(number=number):
                self.assertEqual(self.links(dict(self.issue, number=number)), [])

    def test_rejects_malformed_response(self):
        with self.assertRaises(ValueError):
            list(triage.review_links(self.repo, {"message": "rate limit"}))

    def test_single_repo_only(self):
        with patch("triage.fetch", return_value=[]) as fetch, redirect_stdout(io.StringIO()):
            self.assertEqual(triage.main([self.repo]), 0)
        fetch.assert_called_once_with(self.repo)

    def test_partial_failure_retains_other_results(self):
        responses = [URLError("offline")] + [[self.issue]] * (len(triage.REPOS) - 1)
        out, err = io.StringIO(), io.StringIO()
        with patch("triage.fetch", side_effect=responses), redirect_stdout(out), redirect_stderr(err):
            self.assertEqual(triage.main([]), 1)
        self.assertIn(self.repo, err.getvalue())
        self.assertIn(triage.REPOS[-1] + "/issues/42", out.getvalue())
