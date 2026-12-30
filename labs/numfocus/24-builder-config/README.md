# NumFOCUS — Builder configuration

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Separate preprocessing from neural architecture, validate dataclass parameters early and serialize configurations.

**Here:** Immutable builder and scaling configuration with independent validation and JSON-compatible output.

**Not covered:** No trained estimators, actual network construction or migration of sbi APIs.

**Upstream context:** [sbi-dev/sbi](https://github.com/sbi-dev/sbi) (repository; Apache-2.0). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 24
python3 labs/numfocus/24-builder-config/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/NumFOCUS/Accepted/sbi_Neural%20Network%20Builder%20API%20Refactor_satwiksps.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
