# Rocket.chat — Message analysis

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Add new-user activity monitoring, configurable thresholds, daily summaries and proportionate moderation.

**Here:** Sliding-window volume and channel counts for synthetic events.

**Not covered:** No account profiling, sanctions or live moderation.

**Upstream context:** [RocketChat/Rocket.Chat](https://github.com/RocketChat/Rocket.Chat) (repository; MIT for core, separate enterprise and third-party terms). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 34
python3 labs/rocket-chat/34-message-window/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/Rocket.chat/Accepted/New_Users_Anti_Spammer_System_meet_jain.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
