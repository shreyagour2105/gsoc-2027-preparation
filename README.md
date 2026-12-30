# GSoC 2027 preparation

A personal study project about finding a useful first open-source contribution. The [research notes](notes/projects.md) compare five codebases and show how to check whether someone is already working on a fix.

This is independent preparation, not an official GSoC project, a proposal, or a record of upstream contributions. The notes and Python exercise were prepared with AI assistance.

## Try the issue finder

Use Python 3.10 or later. No packages or GitHub credentials are required.

```sh
# Run offline tests using synthetic examples
python3 -m unittest discover -s tests -v

# Inspect one public repository (requires internet access)
python3 triage.py fossasia/eventyay

# Or sample all five repositories
python3 triage.py
```

The script requests the first 25 recently updated open items per repository. GitHub's [issues endpoint](https://docs.github.com/en/rest/issues/issues#list-repository-issues) includes pull requests, so the script excludes those and skips issues with assignees or missing assignment information. It prints links only. It doesn't save snapshots, post comments, or claim issues.

**A link is a starting point, not an invitation to contribute.** Read the discussion, check linked and competing PRs, and follow the project's contribution rules before starting. A zero count only describes this sample. If a request fails, the script reports the error, continues with the other repositories and exits with status 1.

## Learning exercise

In `tests/test_triage.py`, add a case for an unassigned issue that has a linked PR in the discussion. Explain why the list endpoint alone cannot establish whether that work is already underway. Compare your answer with the [Music Blocks example](notes/projects.md#checking-for-duplicate-work).
