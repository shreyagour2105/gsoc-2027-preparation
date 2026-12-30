# Python Software Foundation — Image registration

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Implement a mutual-information similarity metric and benchmark it in DIPY’s nonrigid registration workflow.

**Here:** Discrete mutual information for aligned sample vectors, in bits.

**Not covered:** No interpolation, registration optimizer or real medical images.

**Upstream context:** [dipy/dipy](https://github.com/dipy/dipy) (repository; BSD 3-clause default, file exceptions). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 32
python3 labs/python-software-foundation/32-mutual-information/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/Python%20Software%20Foundation/Accepted/DIPY.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
