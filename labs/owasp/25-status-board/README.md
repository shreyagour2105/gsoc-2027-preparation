# OWASP — BLT service status

**Prototype** · [Proposal PDF](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/OWASP/Accepted/BLT%20NEXT_mdkaifansari04.pdf) (69 pages)

**Requested:** Connect BLT subprojects with a shared dashboard, API and developer tooling including MCP integrations.

**Here:** Per-service availability and latest status from sample checks.

**Not covered:** No remote monitoring, live API or authentication.

**Upstream context:** [OWASP-BLT/BLT-Next](https://github.com/OWASP-BLT/BLT-Next) (reference only; repository and license not verified). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 25
python3 labs/owasp/25-status-board/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.
