# CNCF — Reactive agents

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Route Drasi changes to Dapr topics, trigger workflows and manage agent subscriptions via MCP.

**Here:** Fan-out of synthetic changes with replay protection within one batch.

**Not covered:** No persistent state, brokers or agent runtime.

**Upstream context:** [dapr/dapr-agents](https://github.com/dapr/dapr-agents) (repository; Apache-2.0); [drasi-project/drasi-platform](https://github.com/drasi-project/drasi-platform) (repository; Apache-2.0). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 05
python3 labs/cncf/05-change-router/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

See the [issue review](../../ISSUES.md) for the distinction between local examples and upstream work.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/CNCF/Accepted/Reactive_Agents_With_Drasi_And_Dapr_JeffreyJPZ.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
