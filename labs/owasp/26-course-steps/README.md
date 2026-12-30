# OWASP — Learning tracks

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Build structured course steps, interactive practice, feedback and recommendations for different learning tracks.

**Here:** Sequential completion with retries, progress and skip prevention.

**Not covered:** No live security exercises, platform, scoring service or tutor.

**Upstream context:** [OWASP-BLT/BLT-University](https://github.com/OWASP-BLT/BLT-University) (reference only; repository and license not verified). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 26
python3 labs/owasp/26-course-steps/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/OWASP/Accepted/Blt%20University%20%20security%20focused%20platform_e-esakman.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
