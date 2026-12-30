# GSoC 2027 preparation

A personal study project about finding a useful first open-source contribution. The [research notes](notes/projects.md) compare five codebases and show how to check whether someone is already working on a fix.

This is independent preparation, not an official GSoC project, a proposal, or a record of upstream contributions. The notes and Python exercise were prepared with AI assistance.

Read the [local verification report](notes/verification.md) for pinned revisions, test results, and examples of issues to avoid duplicating.

## Try the issue finder

Use Python 3.10 or later. No packages or GitHub credentials are required.

```sh
# Run offline tests using synthetic examples
python3 -m unittest discover -s tests -v

# Inspect one public repository (requires internet access)
python3 triage.py fossasia/eventyay

# Check the discussion count and linked PRs for a specific issue
python3 triage.py sugarlabs/musicblocks --inspect 12062

# Or sample all five repositories
python3 triage.py
```

The script requests the first 25 recently updated open items per repository. GitHub's [issues endpoint](https://docs.github.com/en/rest/issues/issues#list-repository-issues) includes pull requests, so the script excludes those and skips issues with assignees or missing assignment information. The default mode prints links only. It doesn't save snapshots, post comments, or claim issues.

**A link is a starting point, not an invitation to contribute.** Read the discussion, check linked and competing PRs, and follow the project's contribution rules before starting. A zero count only describes this sample. If a request fails, the script reports the error, continues with the other repositories and exits with status 1.

The optional `--inspect` mode makes two requests: issue metadata and the first 100 timeline events. It shows assignment, the comment count and same-repository PR cross-references. It does not read comment text, determine whether those PRs are still open, or find every competing change. Check the issue and search for the affected code before taking action. GitHub may rate-limit unauthenticated requests.

## Learning exercise

Run the example above and compare the results with the [issue timeline](https://github.com/sugarlabs/musicblocks/issues/12062). Why might a PR reference appear even when the issue has no comments? Try adding a test where a PR mentions the issue in plain text but no timeline event is returned. Compare your answer with the [Music Blocks example](notes/projects.md#checking-for-duplicate-work).

## Five issue studies

[Independent issue exercises](labs/issue_studies/fieldwork/README.md) demonstrate bug fixes, tests and features on synthetic inputs for five organisations. [Read the report](labs/issue_studies/fieldwork/issue-studies.pdf) or [check the local verification record](labs/VERIFICATION.md). No upstream submissions.

## GSoC 2026 proposal archive study

I compared the [archive's verifiable metadata](notes/gsoc-2026-archive-patterns.md) across 48 PDFs, and built an original [research-only outline](templates/proposal-outline.md) plus an [offline checker](proposal_check.py) with [10 tests](tests/test_proposal_check.py). The original notes are metadata-only. The later [archive labs](labs/README.md) use the extracted proposal contents. Read the [individual prototype PDFs](labs/REPORTS.md) or see the [coverage tracker](labs/COVERAGE.md) for 39 independent prototypes and one documentation-only entry, or the [issue review](labs/ISSUES.md) for local investigations. None is a completed upstream project.

```sh
python3 -m unittest discover -s tests -v
python3 proposal_check.py templates/proposal-outline.md
```

The second command intentionally warns about placeholders and exits with status 1. This is not an acceptance predictor and does not replace the organisation's rules.
