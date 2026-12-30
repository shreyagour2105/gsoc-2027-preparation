# Rocket.chat — Room toolbar

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Add versioned workspace preferences for pinned actions, ordering and overflow, with administrator controls.

**Here:** Deterministic layout with deduplication, filtering and capacity limits.

**Not covered:** No admin interface, settings persistence or Rocket.Chat hooks.

**Upstream context:** [RocketChat/Rocket.Chat](https://github.com/RocketChat/Rocket.Chat) (repository; MIT for core, separate enterprise and third-party terms). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 36
python3 labs/rocket-chat/36-toolbar/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/Rocket.chat/Accepted/Room%20Header%20Buttons%20Ordering_TheRazorbill.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
