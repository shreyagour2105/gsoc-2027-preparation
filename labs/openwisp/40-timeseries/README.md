# OpenWISP — Monitoring backends

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Add InfluxDB 2 and Elasticsearch clients with runtime switching, query parity across 19 charts, CI and deployment support.

**Here:** One time-range query in three dialects and response normalization using synthetic fixtures.

**Not covered:** No running backends, full chart coverage, Django integration or deployment.

**Upstream context:** [openwisp/openwisp-monitoring](https://github.com/openwisp/openwisp-monitoring) (repository; GPL-3.0 text). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 40
python3 labs/openwisp/40-timeseries/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

See the [issue review](../../ISSUES.md) for the distinction between local examples and upstream work.

The [dashboard sample](dashboard.py) is separate from the query adapter. It generates inputs from a local field schema; it is not a Django REST Framework fix.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/OpenWISP/accepted/OpenWISP_GSOC_Pushpit_proposal_final%20%287%29.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
