# R — Help translations

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Package section-level translations of R documentation, preserve dynamic expressions and let readers toggle originals.

**Here:** Match source versions and preserve placeholder signatures with fallback.

**Not covered:** No R package, Rd renderer or installable translations.

**Upstream context:** [r-devel/r-dev-env](https://github.com/r-devel/r-dev-env) (repository; MIT); [r-devel/rdevguide](https://github.com/r-devel/rdevguide) (reference only; repository and license not verified). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 33
python3 labs/r/33-translation-store/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/R/Accepted/Multilingual%20Documenta%20on%20of%20R%20Packages_adit-0132.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
