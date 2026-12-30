# Open Science Labs — Provider updates

**Prototype** · [Proposal PDF](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/Open%20Science%20Labs/Accepted/Implement%20Enterprise%20Security%20%26%20Provider%20Ecosystem%20Expansion_atharvamhaske.pdf) (29 pages)

**Requested:** Add provider adapters for 1Password, Doppler and Infisical plus authentication, monitoring and rotation support.

**Here:** Detect changes to synthetic provider-scoped version IDs.

**Not covered:** No real secret values, credentials, Docker plugins or rotations.

**Upstream context:** [sciops-org/swarm-external-secrets](https://github.com/sciops-org/swarm-external-secrets) (repository; BSD-3-Clause). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 29
python3 labs/open-science-labs/29-version-watch/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.
