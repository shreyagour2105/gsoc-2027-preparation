# Haskell — Dependency navigation

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Index package HIE metadata, resolve definitions beyond the current project and open dependency sources read-only.

**Here:** Package-qualified symbol index and read-only location records.

**Not covered:** No GHC artifacts, editor integration or source download.

**Upstream context:** [haskell/haskell-language-server](https://github.com/haskell/haskell-language-server) (repository; Apache-2.0). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 12
python3 labs/haskell/12-definition-index/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/Haskell/Accepted/Goto_Dependency_Defination.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
