# ML4SCI — Squared amplitude baseline

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Use physics-informed encodings and sequence models to predict symbolic squared amplitudes and evaluate generalization.

**Here:** Coherent addition of complex terms and a squared magnitude reference, including cancellation.

**Not covered:** No symbolic transformer or training dataset.

**Upstream context:** [Ria-K912/SYMBA-GSoC-tasks](https://github.com/Ria-K912/SYMBA-GSoC-tasks) (related reference; MIT). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 21
python3 labs/ml4sci/21-amplitude-baseline/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/ML4SCI/Accepted/Physics-Informed%20Models%20for%20Squared%20Amplitude%20Calculation.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
