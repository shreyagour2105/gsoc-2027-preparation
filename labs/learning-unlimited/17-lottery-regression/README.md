# Learning Unlimited — ESP tests

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Expand regression coverage across registration, lottery assignments, check-in and administrative workflows.

**Here:** Seeded allocation model with capacity and duplicate invariants.

**Not covered:** No real ESP controller, persistence or Django tests.

**Upstream context:** [learning-unlimited/ESP-Website](https://github.com/learning-unlimited/ESP-Website) (repository; MIT). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 17
python3 labs/learning-unlimited/17-lottery-regression/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/Learning%20Unlimited/Accepted/Regression_Tests_Expansion%28vipulpandey21%29.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
