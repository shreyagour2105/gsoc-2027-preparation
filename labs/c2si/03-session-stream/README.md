# C2SI — Debugger UI

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Isolate GDB instances by session, stream results to WebSockets and sandbox project processes in containers.

**Here:** Bounded session registry with independent output queues and close semantics.

**Not covered:** No debugger process, networking or sandbox.

**Upstream context:** [c2siorg/GDB-UI](https://github.com/c2siorg/GDB-UI) (repository; Apache-2.0). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 03
python3 labs/c2si/03-session-stream/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/C2SI/Accepted/GDB_UI_Proposal.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
