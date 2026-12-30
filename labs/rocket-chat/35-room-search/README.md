# Rocket.chat — Embedded search

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Modernize EmbeddedChat APIs, migrate DDP and add federation, adapter support and accessibility improvements.

**Here:** A related issue exercise: isolate search results by room or host and guard request ordering in Python and JavaScript.

**Not covered:** No actual React migration, federation, DDP or AI adapter.

**Upstream context:** [RocketChat/EmbeddedChat](https://github.com/RocketChat/EmbeddedChat) (repository; ISC for packages/react only). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 35
python3 labs/rocket-chat/35-room-search/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

See the [issue review](../../ISSUES.md) for the distinction between local examples and upstream work.

See the [React reproduction](REPRODUCTION.md) and run the [JavaScript tests](search.test.mjs).

Additional commands are in the [lab guide](../../README.md).

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/Rocket.chat/Accepted/RC%20-%20Embedded%20Chat%202026%20Proposal%20-%20Aryan%20Verma.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
