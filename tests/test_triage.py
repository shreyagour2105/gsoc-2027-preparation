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
        with self.assertRaises(TypeError):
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

    def test_inspect_collects_distinct_local_prs_without_echoing_discussion(self):
        issue = dict(self.issue, comments=3, body="Private example")
        pr = {"number": 17, "pull_request": {},
              "repository_url": f"https://api.github.com/repos/{self.repo}"}
        def reference(item):
            return {"event": "cross-referenced", "source": {"issue": item}}

        events = [reference(pr), reference(pr), reference(dict(pr, number=6)),
                  reference(dict(pr, number=True)), reference(self.issue),
                  reference(dict(pr, number=21, repository_url="https://example.org")),
                  {"event": "commented", "body": "Private example"}]
        out = io.StringIO()
        with patch("triage.read_json", side_effect=[issue, events]) as fetch, redirect_stdout(out):
            self.assertEqual(triage.main([self.repo, "--inspect", "42"]), 0)
        self.assertEqual([c.args[0] for c in fetch.call_args_list],
                         [f"{self.repo}/issues/42", f"{self.repo}/issues/42/timeline?per_page=100"])
        report = out.getvalue()
        self.assertIn("comments: 3", report)
        self.assertEqual(report.count("/pull/17"), 1)
        self.assertLess(report.index("/pull/6"), report.index("/pull/17"))
        self.assertNotIn("/pull/21", report)
        self.assertNotIn("/pull/True", report)
        self.assertNotIn("Private example", report)
        self.assertIn("Manual review required", report)

    def test_inspect_warns_when_page_may_be_incomplete(self):
        issue = dict(self.issue, state="closed", assignees=[{}], comments=0)
        out = io.StringIO()
        with patch("triage.read_json", side_effect=[issue, [{}] * 100]), redirect_stdout(out):
            self.assertEqual(triage.main([self.repo, "--inspect", "42"]), 0)
        self.assertIn("(closed)", out.getvalue())
        self.assertIn("Assigned: yes", out.getvalue())
        self.assertIn("More events may exist", out.getvalue())

    def test_inspect_rejects_prs_and_malformed_responses(self):
        issue = dict(self.issue, comments=0)
        for responses in ([dict(issue, pull_request={})], [dict(issue, number=7)],
                          [issue, {"message": "error"}], [issue, [None]],
                          [issue, URLError("offline")]):
            with self.subTest(responses=responses), patch("triage.read_json", side_effect=responses):
                with redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()) as out:
                    self.assertEqual(triage.main([self.repo, "--inspect", "42"]), 1)
                self.assertEqual(out.getvalue(), "")

    def test_inspect_rejects_invalid_arguments_before_network_access(self):
        with patch("triage.read_json") as read, redirect_stderr(io.StringIO()):
            for args in (["--inspect", "1"], [self.repo, "--inspect", "0"]):
                with self.assertRaises(SystemExit):
                    triage.main(args)
            read.assert_not_called()
