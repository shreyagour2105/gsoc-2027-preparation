# FOSSASIA — SCM adapters

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Repair GitLab cloud and self-hosted flows and add Bitbucket Cloud and Gitea activity, authentication and report filters.

**Here:** Normalize provider-specific IDs, filter repositories and count unique activity by provider and type.

**Not covered:** No live APIs, tokens, remote pagination or private data.

**Upstream context:** [fossasia/scrum_helper](https://github.com/fossasia/scrum_helper) (repository; LGPL-2.1). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 09
python3 labs/run.py 09 --summary
python3 labs/fossasia/09-scm-reports/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

See the [issue review](../../ISSUES.md) for the distinction between local examples and upstream work.

### Try a filtered report

Save the following as `sample.json`:

```json
{"repos":["app"],"items":[
  {"provider":"gitea","repo":"app","kind":"commit","hash":"c1"},
  {"provider":"gitea","repo":"app","kind":"commit","hash":"c1"},
  {"provider":"gitea","repo":"other","kind":"commit","hash":"c2"}
]}
```

Run `python3 labs/run.py 09 sample.json --summary`. The result is `{"gitea":{"commit":1}}`: the duplicate counts once and the other repository is excluded. Omit `repos` to include all repositories; an empty list selects none.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/FOSSASIA/Accepted/Cross-Platform%20SCM%20Support%20for%20Scrum%20Helper_mateeb-haider.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
