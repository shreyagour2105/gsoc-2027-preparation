# GNU Octave — ANOVA object

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Wrap existing Octave ANOVA routines in a stateful class providing a unified results interface.

**Here:** One-way group means, degrees of freedom, sums of squares and F statistic.

**Not covered:** No Octave binding, multi-factor analysis or p-values.

**Upstream context:** [gnu-octave/statistics](https://github.com/gnu-octave/statistics) (repository; GPL-3.0). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 11
python3 labs/gnu-octave/11-anova/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/GNU%20Octave/Accepted/Add%20anova%20Classdef%20Object%20to%20the%20GNU%20Octave%20Statistics%20Package_beingamanforever.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
