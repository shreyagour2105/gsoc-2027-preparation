# CDLI — CDLI research tools

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Provide MCP search, canonical term grounding, metadata and entity lookup plus a research workflow.

**Here:** Fuzzy grounding and multi-field matching of in-memory records; ambiguous terms are rejected.

**Not covered:** No CDLI requests, MCP transport or generated papers.

**Upstream context:** [armaanngupta/cdli-mcp-server](https://github.com/armaanngupta/cdli-mcp-server) (reference only; repository and license not verified). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 04
python3 labs/cdli/04-artifact-search/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/CDLI/Accepted/CDLI_MCP_GSOC26.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
