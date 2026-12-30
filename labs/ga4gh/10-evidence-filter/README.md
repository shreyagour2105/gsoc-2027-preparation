# GA4GH — Evidence checks

**Prototype** · [Proposal PDF](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/GA4GH/Accepted/Genomic-Data-Compliance-RegBot.pdf) (10 pages)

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
