# The Linux Foundation — Binding tests

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Expand Go CPython binding tests, native fuzzing, platform coverage and CI.

**Here:** Integer conversion contract with native Go boundary tests and fuzzing plus a Python reference.

**Not covered:** No CPython calls, scripts, cross-platform matrix or bindings.

**Upstream context:** [OpenPrinting/go-mfp](https://github.com/OpenPrinting/go-mfp) (repository; BSD-2-Clause). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 37
python3 labs/the-linux-foundation/37-binding-checks/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

Additional commands are in the [lab guide](../../README.md).

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/The%20Linux%20Foundation/Accepted/Proposal-GSoC-2026.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
