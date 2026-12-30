# GA4GH — Evidence checks

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Ground regulatory reports against retrieved sources and validate citations before returning a result.

**Here:** Source allow-list and word-overlap check on fictional workshop notices.

**Not covered:** No genomics, real consent, legal decision or retrieval model.

**Upstream context:** [ga4gh/GA4GH-RegBot](https://github.com/ga4gh/GA4GH-RegBot) (repository; MIT). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 10
python3 labs/ga4gh/10-evidence-filter/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/GA4GH/Accepted/Genomic-Data-Compliance-RegBot.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
