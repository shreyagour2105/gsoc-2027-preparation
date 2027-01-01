# Music Blocks Maintenance · 150-hour technical draft

**For Shreya's review, not an application.** This proposal is an alternative to the Visualizer, not a second simultaneous commitment. It assumes Sugar Labs is accepted and the scope is agreed with mentors.

## Problem and motivation

A maintainer needs to decide whether a red check is new, already present, or impossible to compare. A missing job report is not a passing test. In the current comparison script, a verdict can call all inconclusive items baseline failures even when the baseline job status itself is missing. That distinction affects whether a reviewer should investigate code or rerun a job.

There is a second risk: replacing CreateJS across a large, interactive workspace at once would make it hard to attribute regressions. I propose to improve the evidence available to reviewers first, use it to validate one small rendering experiment, and document the release decision.

## Technical approach

1. **PR evidence.** Build on the existing comparison formatter and the reason-count prototype rather than creating a second bot. Keep the comparison algorithm unchanged. Start with a bounded summary of reasons and links to the run, with no automatic approval. Use the tested base SHA, distinguish missing evidence from a known failure and keep unknown reasons out of the summary text. Trial the output on saved, anonymized fixtures before asking to enable anything.
2. **CreateJS migration.** Trace stage creation, containers, event listeners, redraw and teardown. Start with a read-only overlay in a disposable page. Compare native Canvas and the existing renderer for high-DPI scaling, coordinates, resize and disposal. If the experiment proves parity, propose a small adapter behind an opt-in switch. Do not change saved projects or replace the editor's whole stage.
3. **Release checks.** Rehearse a release on a disposable branch. Document how to tie a candidate to its commit and test reports, identify a failed check, revert an optional change, and repeat the smoke test. No production release credentials are needed.

## Scope and deliverables

A reviewed report format with fixtures, a comparison of two renderers with a reproducible demo, and a release runbook with a recorded dry run. A production migration needs separate maintainer approval. Automated merge decisions, large dependency upgrades and changes to learner projects are out of scope.

## Timeline and milestones

Weeks 1–12 total 150 hours. Week 6 ends with a midterm review. Bonding is for setup, reading release history and agreeing on examples, not production work.

| Week | Hours | Deliverable |
|---|---:|---|
| 1 | 12 | Record current review steps and select 12 fixture pairs with mentors. |
| 2 | 13 | Document the expected verdict for each pair and reproduce ambiguous outputs. |
| 3 | 12 | Review the prototype against the fixtures and bound the summary output. |
| 4 | 13 | Test missing jobs, changed errors, skipped and duplicate tests, and stale baselines. |
| 5 | 12 | Run a blind comparison of old and new reports with consenting reviewers. |
| 6 | 13 | Revise the report, document limitations and prepare midterm evidence. |
| 7 | 12 | Map CreateJS lifecycle and pick one low-risk overlay with a maintainer. |
| 8 | 13 | Build a standalone native Canvas trial with an unchanged default. |
| 9 | 12 | Compare pointer coordinates, scaling and cleanup on desktop and touch. |
| 10 | 13 | Write release checks and capture a rehearsal on a disposable branch. |
| 11 | 12 | Address review feedback and exercise rollback; buffer for failures. |
| 12 | 13 | Publish the demo, runbook, measurements, limitations and follow-up work. |

## Verification and tests

Label 12 anonymized cases with a maintainer before comparing outputs. Require no false claim of a fix when a test did not execute. Record classification accuracy and time to find the first useful action; report individual results, not a promised speedup. Check that existing verdicts do not change on correctly classified cases. For rendering, compare alignment at two pixel ratios and verify no duplicate listeners after 20 open/close cycles. Run the repository's normal tests and lint on supported Node versions. If available, ask users to repeat the same editor action on both versions and record any difference.

## Risks and fallbacks

When comparable runs are missing, return an explicit inconclusive result. If the overlay changes pointer behavior, retain the existing renderer and deliver a migration inventory plus a failing parity case. If reviewer time is limited, use the fixtures only and label the timing study incomplete. Do not infer reduced workload from passing tests.

## Preparation and prior work

The [CI experiment](https://github.com/shreyagour2105/musicblocks/commit/7a2664bc7a05eb59c8bad322c32e0cfb8b0c4668) is an open [proof of concept](https://github.com/sugarlabs/musicblocks/pull/12299), not an accepted change. It adds a reason breakdown and a test distinguishing missing job evidence from skipped tests. The focused suite passed 80 tests. The [storage exercise](https://github.com/shreyagour2105/musicblocks/commit/515a9afc1af5b37e317bb000c91496c49a9a6bda) illustrates an asynchronous callback after a project disappears. A regression showed that the original guard alone could let a Git response recreate the deleted project. The [follow-up](https://github.com/shreyagour2105/musicblocks/commit/4b902fd1b875d5025bb798b3dfdb90ab24450297) tests the handler as well. Neither is an accepted upstream contribution. See [review evidence](../follow-up/README.md).

## Communication and mentor feedback

The idea lists Walter Bender and Om Santosh Suneri. Before treating this plan as suitable, ask which review step actually consumes time, where a rendering experiment is safe and who reviews the release path. Propose a weekly public update with evidence, a blocker and one decision. Keep a record of changes requested and report unresolved issues at evaluations. After GSoC, propose a periodic check of stale fixtures and respond to follow-up reports.

## Availability and personal review

The 12–13 hours per week are a proposed allocation, not confirmed availability. Shreya needs to confirm exam dates, breaks, capacity, the actual project link, contact details, language, relevant experience and mentor assessment. Include only interactions that happened. Do not publish personal details here.

## AI assistance

ChatGPT helped inspect source, write tests, try a CI prototype and structure this draft so that the proposed work has measurable checkpoints. Codex assisted the existing fork fixes. The applicant must independently review, run and explain the work, revise the proposal in her own words and disclose the tools and their purpose accurately.

## References

[2027 idea](https://github.com/sugarlabs/GSoC/blob/master/Ideas-2027.md#music-blocks-maintenance) · [Comparison script](https://github.com/sugarlabs/musicblocks/blob/9b1f1ea6e13e2566a5616a36acd095ead3a97a5c/.github/scripts/pr-ci-comparison.js) · [Stage initialization](https://github.com/sugarlabs/musicblocks/blob/9b1f1ea6e13e2566a5616a36acd095ead3a97a5c/js/activity.js#L2860) · [Sugar Labs template](https://github.com/sugarlabs/GSoC/blob/master/Template.md) · [Google timeline](https://developers.google.com/open-source/gsoc/timeline)
