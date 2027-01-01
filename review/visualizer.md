# Music Blocks Visualizer · 150-hour technical draft

**For Shreya's review, not an application.** This is an alternative to Maintenance. The design is conditional on mentor and learner feedback.

## Problem and motivation

When two mice run long stacks, it can be difficult to tell whether a sound, a rest or a drawing command came from the first stack or the second. A learner should be able to pause at a moment, identify what each mouse is doing, and get back to the corresponding blocks without needing to read notation.

## Technical approach

Provide an optional widget with one row per mouse, a shared time axis, text and shapes for note, rest and graphic events, and a visible playhead. A keyboard-accessible list conveys the same information. The widget should follow playback rather than schedule any sound.

The first design question is when to capture an event. Reading the blocks alone misses runtime changes and loops. The [Singer path](https://github.com/sugarlabs/musicblocks/blob/9b1f1ea6e13e2566a5616a36acd095ead3a97a5c/js/turtle-singer.js#L2350) is a starting point, not a confirmed hook. Compare scheduled times there with the [graphics queue](https://github.com/sugarlabs/musicblocks/blob/9b1f1ea6e13e2566a5616a36acd095ead3a97a5c/js/blocks/GraphicsBlocks.js#L350). Record only finalized events, not intermediate tie or chord bookkeeping. Associate a run ID, voice ID, source block, kind and start/end on a common clock. Start with a single trace per run. Invalidate it on stop or restart.

For the first prototype, scan a small array of events. If measured costs justify it, use sorted per-voice intervals and a bounded visible window. Batch rendering outside the sound path. Recompute highlights after seek; never activate a block that has been deleted. Use the existing workspace navigation behavior rather than mutating blocks.

## Scope and deliverables

Deliver a non-notation timeline, a keyboard-accessible equivalent, a safe path back to a source block, tests, a short user guide and a demo. A separate staff view is optional only if the core tasks pass. No changes to audio scheduling, project serialization, cloud storage or collaboration.

## Timeline and milestones

Weeks 1–12 total 150 hours. Week 6 ends with a midterm demonstration. During bonding, agree on project examples, accessibility needs and a review cadence.

| Week | Hours | Deliverable |
|---|---:|---|
| 1 | 12 | Trace a two-voice performance; agree on timing and source IDs. |
| 2 | 13 | Compare scheduled and displayed times for rests, overlap and graphics. |
| 3 | 12 | Test a read-only event adapter with start, stop and restart boundaries. |
| 4 | 13 | Render a single lane and an equivalent text list. |
| 5 | 12 | Add the shared cursor and concurrent lanes. |
| 6 | 13 | Demonstrate a two-voice example; document timing errors and open questions. |
| 7 | 12 | Add source-block navigation and guard against stale targets. |
| 8 | 13 | Test ties, loops, changed tempo, pauses and source edits. |
| 9 | 12 | Check keyboard navigation, zoom, contrast and screen-reader output. |
| 10 | 13 | Observe consenting users trying two tasks; fix the main obstacle. |
| 11 | 12 | Profile long runs and repeat regression tests; reserve time for repairs. |
| 12 | 13 | Deliver a demo, user guide, evaluation notes and maintenance handover. |

## Verification and tests

Compare the widget trace with known event boundaries in a two-voice example. Check that adjacent intervals never double-highlight, overlapping events remain visible and a restart clears stale state. Compare the same project with the widget off and on: the scheduled events must match. Record frame time and event-buffer size for a long synthetic run before choosing an optimization. Ask learners to identify the active mouse and locate its source block without coaching. Track task success and errors, including a keyboard-only attempt. Report the actual sample size and limits.

## Risks and fallbacks

If the playback path cannot identify one source reliably, show the nearest verified parent and label the link. If the traces diverge in real time, scope the first demo to a recorded trace with a scrubber. If learner testing is unavailable, report a mentor walkthrough separately and do not claim user validation.

## Preparation and prior work

A [small independent model](visualizer/lanes.mjs) groups active events by voice. Its [five tests](visualizer/lanes.test.mjs) cover overlaps, boundaries, backwards seeking, empty input and invalid records. It does not yet connect to Music Blocks. The [Rhythm Ruler experiment](https://github.com/shreyagour2105/musicblocks/commit/ff9d51065fa9a3aa3958e6940be5d17df9723457) provides a concrete timing example, not an upstream merge. A [follow-up](https://github.com/shreyagour2105/musicblocks/commit/07ee5897c4e0719f6d89b58bdc4f5f6f82ff15f5) tests the risks of scaling a large count before division.

## Communication and mentor feedback

The idea lists Walter Bender for coding and Devin Ulibarri for design. Ask which event best represents what a learner hears and what the least confusing display is for a beginner. Propose weekly public progress notes and a short demo at each milestone. After the program, propose maintaining the example and documenting new timing cases.

## Availability and personal review

The hours are provisional. Shreya must confirm exam commitments, personal details, a project she created, experience, mentor assessment and evidence of real community interaction. Avoid presenting a proposed study as completed.

## AI assistance

ChatGPT helped explore source files, implement a synthetic model, run tests and organize this draft to compare design choices. Codex assisted the existing fork fixes. Shreya must independently inspect and explain the work, revise the draft in her own words and disclose how and why AI was used.

## References

[2027 idea](https://github.com/sugarlabs/GSoC/blob/master/Ideas-2027.md#music-blocks-visualizer) · [Sugar Labs template](https://github.com/sugarlabs/GSoC/blob/master/Template.md) · [Google timeline](https://developers.google.com/open-source/gsoc/timeline) · [Review evidence](../follow-up/README.md)
