# UC OSPO — Sensor views

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Add dashboard layouts, a sensor registry, validated equations and data export.

**Here:** Allow-listed binary arithmetic on equal-length series and CSV export.

**Not covered:** No dashboard, network service or registry persistence.

**Upstream context:** [jlab-sensing/ENTS-backend](https://github.com/jlab-sensing/ENTS-backend) (repository; MIT). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 38
python3 labs/uc-ospo/38-sensor-export/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/UC%20OSPO/Accepted/Environmental%20NeTworked%20Sensor%20I.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
