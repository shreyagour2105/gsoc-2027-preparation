# Kiwix — Article pipeline

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Separate MWoffliner components and stream articles and media through the processing pipeline.

**Here:** Lazy extraction of direct and nested media references, with ordered deduplication.

**Not covered:** No fetching, ZIM writing or live wiki.

**Upstream context:** [openzim/mwoffliner](https://github.com/openzim/mwoffliner) (repository; GPL-3.0). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 16
python3 labs/kiwix/16-article-stream/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

See the [issue review](../../ISSUES.md) for the distinction between local examples and upstream work.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/Kiwix/Accepted/Architectural%20Refactoring%20of%20MWoffliner_VikramAditya33.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
