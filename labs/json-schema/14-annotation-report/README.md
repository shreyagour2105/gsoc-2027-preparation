# JSON Schema — Annotation reports

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Collect annotation test outcomes by draft and present compatibility results through Bowtie’s reporting interface.

**Here:** Per-draft counts with separate skips, failures and harness errors.

**Not covered:** No validator harness, actual schema suite or public site integration.

**Upstream context:** [bowtie-json-schema/bowtie](https://github.com/bowtie-json-schema/bowtie) (repository; MIT); [json-schema-org/JSON-Schema-Test-Suite](https://github.com/json-schema-org/JSON-Schema-Test-Suite) (repository; MIT). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 14
python3 labs/json-schema/14-annotation-report/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

See the [issue review](../../ISSUES.md) for the distinction between local examples and upstream work.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/JSON%20Schema/Accepted/Add%20Support%20for%20Reporting%20on%20the%20Annotation%20Test%20Suite_VIDIT45AGARWAL.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
