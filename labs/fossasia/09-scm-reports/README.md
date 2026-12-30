# FOSSASIA — SCM adapters

**Prototype** · [Proposal PDF](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/FOSSASIA/Accepted/Cross-Platform%20SCM%20Support%20for%20Scrum%20Helper_mateeb-haider.pdf) (3 pages)

**Requested:** Repair GitLab cloud and self-hosted flows and add Bitbucket Cloud and Gitea activity, authentication and report filters.

**Here:** Normalize provider-specific IDs, deduplicate and filter repositories.

**Not covered:** No live APIs, tokens, remote pagination or private data.

**Upstream context:** [fossasia/scrum_helper](https://github.com/fossasia/scrum_helper) (repository; LGPL-2.1). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 09
python3 labs/fossasia/09-scm-reports/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

See the [issue review](../../ISSUES.md) for the distinction between local examples and upstream work.
