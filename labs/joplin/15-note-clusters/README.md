# Joplin — Note grouping

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Cluster notes locally, recommend tags and notebook organization and surface neglected notes.

**Here:** Connected components based on shared tokens and repeated-word tags.

**Not covered:** No embeddings, notebook changes or Joplin plugin.

**Upstream context:** [laurent22/joplin](https://github.com/laurent22/joplin) (repository; AGPL-3.0-or-later, directory exceptions). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 15
python3 labs/joplin/15-note-clusters/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/Joplin/Accepted/AI-based%20Note%20Categorisation%20and%20Taggin%20.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
