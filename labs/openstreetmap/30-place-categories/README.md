# OpenStreetMap — Place categories

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Represent multi-tagged objects once, support category-based search and migrate Nominatim indexing.

**Here:** Merge categories for each object and filter with set intersection.

**Not covered:** No PostGIS migration, geocoding server or complete taxonomy.

**Upstream context:** [osm-search/Nominatim](https://github.com/osm-search/Nominatim) (repository; GPL-3.0). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 30
python3 labs/openstreetmap/30-place-categories/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/OpenStreetMap/Accepted/category%29support_nominatim_rupam-golui.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
