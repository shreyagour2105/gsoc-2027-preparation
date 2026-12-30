# FLARE — FLOSS rendering

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Integrate Quantumstrand metadata and tagged string rendering with FLOSS and provide a filterable GUI.

**Here:** Display rules for pre-tagged synthetic strings, with hide taking precedence over highlight.

**Not covered:** No binary processing, analysis or extraction.

**Upstream context:** [mandiant/flare-floss](https://github.com/mandiant/flare-floss) (repository; Apache-2.0). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 08
python3 labs/flare/08-tag-viewer/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/FLARE/Accepted/quantumstrand-vee1e-proposal.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
