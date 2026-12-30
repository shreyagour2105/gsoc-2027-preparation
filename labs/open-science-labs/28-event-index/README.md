# Open Science Labs — Event directory

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Normalize and deduplicate event data, automate enrichment and distribution, improve search and offline discovery.

**Here:** Normalized event titles and dates, deduplication and keyword filtering.

**Not covered:** No geocoder, calendar subscription, website or offline cache.

**Upstream context:** [data-umbrella/du-event-board](https://github.com/data-umbrella/du-event-board) (repository; BSD-3-Clause). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 28
python3 labs/open-science-labs/28-event-index/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/Open%20Science%20Labs/Accepted/Automating%20Event%20Data%20Pipelines%20and%20Enhancing%20Discovery%20UX%20for%20DU%20Event%20Board_sanvishukla.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
