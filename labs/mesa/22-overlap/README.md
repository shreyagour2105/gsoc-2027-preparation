# Mesa — Meta-agents

**Prototype** · [Proposal PDF](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/Mesa/Accepted/Meta_Agents_Proposal.pdf) (29 pages)

**Requested:** Model overlapping groups using hypergraph incidences, typed membership, lifecycle operations and group-level aggregation.

**Here:** Role-aware membership, removal and group totals.

**Not covered:** No Mesa-native API, scheduler or spatial integration.

**Upstream context:** [mesa/mesa](https://github.com/mesa/mesa) (repository; Apache-2.0). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 22
python3 labs/mesa/22-overlap/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.
