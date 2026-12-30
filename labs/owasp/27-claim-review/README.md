# OWASP — Board review

**Prototype** · [Proposal PDF](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/OWASP/Accepted/Nest_Rudransh_Shrivastava.pdf) (20 pages)

**Requested:** Add evidence-based candidate claim review and board activity reporting to Nest via Django, GraphQL and a frontend.

**Here:** Fictional claims with per-reviewer decisions and required evidence IDs.

**Not covered:** No real candidates, fact-checking decisions, database or authentication.

**Upstream context:** [OWASP/Nest](https://github.com/OWASP/Nest) (repository; MIT). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 27
python3 labs/owasp/27-claim-review/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.
