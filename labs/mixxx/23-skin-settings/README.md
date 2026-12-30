# Mixxx — QML layout

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Port the LateNight skin to QML, composing components and exposing skin settings and migration guidance.

**Here:** Independent responsive panel placement and visibility logic.

**Not covered:** No Qt rendering, skin assets, audio or Mixxx integration.

**Upstream context:** [mixxxdj/mixxx](https://github.com/mixxxdj/mixxx) (repository; GPL-2.0-or-later, see exceptions). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 23
python3 labs/mixxx/23-skin-settings/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/Mixxx/Accepted/Mixxx_LatenightQML_Ayush.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
