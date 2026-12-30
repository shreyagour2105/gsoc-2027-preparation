# ML4SCI — Lensing baseline

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Train and evaluate a Fourier neural operator for strong lensing, comparing with physical reference calculations.

**Here:** Tiny periodic 1D spectral Poisson solver with a zeroed DC mode.

**Not covered:** No 2D lens simulation, training or performance claims.

**Upstream context:** [Metrex-Nova/lensing-fno-surrogate](https://github.com/Metrex-Nova/lensing-fno-surrogate) (reference only; repository and license not verified). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 20
python3 labs/ml4sci/20-spectral-lens/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/ML4SCI/Accepted/Neural%20Operators%20for%20Fast%20Simulation%20of%20Strong%20Gravitational%20Lensing_Metrex-Nova.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
