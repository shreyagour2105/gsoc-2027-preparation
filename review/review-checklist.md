# Personal review before any upstream action

**Suggested first review: Rhythm Ruler.** See the [updated review pack](../follow-up/README.md). It has a small deterministic reproduction, and no server is required. These notes are not PRs, and no issue or mentor contact is claimed.

## Rhythm Ruler

**Suggested title:** Round exact halfway taps down on the 25-part grid.

With the five-way setting, a tap halfway through the interval should allocate 12 of 25 steps to the first segment and 13 to the remainder. The old sum of repeated floating-point increments drifted below the mathematical midpoint, giving 13 first. The new code computes a scaled value directly and selects the lower subdivision on an exact tie. The generator fixture records the changed control flow.

**Review:** Check 49.99%, 50% and 50.01% against the expected 12, 12 and 13 steps. Check other grid sizes and a large denominator. In the real widget, select the five-way division, tap near the middle and check that the cell durations sum to the original. A physical tap is not precise enough to prove an exact tie; use the deterministic regression for that. Confirm no change to normal playback.

## LilyPond PDF

**Suggested title:** Remove the LilyPond source suffix from PDF filenames.

The conversion callback previously forwarded a filename such as `song.ly` to the generic PDF downloader. The result was `song.ly.pdf`. The fix strips one terminal `.ly`, case-insensitively, only in the successful PDF callback. The source export and generic downloader are unchanged.

**Review:** Export an original test project as a PDF with a functioning converter. Verify the actual filename, open the downloaded PDF and confirm the source file still uses `.ly`. Test a dotted name, a cancellation and a conversion failure. The component tests do not prove the server or the file itself works.

## ProjectStorage · [issue #12137](https://github.com/sugarlabs/musicblocks/issues/12137)

When a delayed rename or publication callback targets a deleted project, the old code throws before it can save. The draft guards both writes and checks the missing-data, missing-collection and missing-project cases. It also verifies an existing project still receives the published data.

**Review:** Recheck the issue, request `/context` personally before pursuing an upstream contribution, inspect any competing work and confirm a stale callback should be a no-op. In a disposable profile, verify that a delayed rename does not restore a deleted project. The guard is not a general concurrency solution.

## What still needs Shreya

- [ ] Create and share an original Music Blocks project; save a genuine screenshot or recording. Include the link and describe what makes the project interesting. One idea is a two-voice timing experiment with a rest and a graphic action, built and explained personally.
- [ ] Read the [contribution guide](https://github.com/sugarlabs/musicblocks/blob/master/CONTRIBUTING.md) and [current PR form](https://github.com/sugarlabs/musicblocks/blob/master/.github/pull_request_template.md). Search current discussions and PRs again. No directly matching open issue was found for the first two fixes in the targeted search. Use the template's no-issue explanation if appropriate; don't invent an issue number.
- [ ] Independently inspect each diff, repeat the full repository checks, and complete the real editor checks above. Verify the existing sign-offs personally. The two review-only commits are unsigned. Do not sign anything you cannot certify.
- [ ] Disclose AI use accurately. Codex assisted the two original fixes. ChatGPT helped with focused verification, the storage change, CI prototype, review notes and technical drafts. Review those descriptions before using them.
- [ ] Pick one contribution for review. Keep the CI experiment separate unless a maintainer wants it. Do not send a batch of PRs. The four open PRs are already under review; do not open duplicates.
- [ ] After organization selection, discuss scope publicly, verify mentor fit, confirm availability and revise one proposal in your own words. Do not claim mentor feedback or upstream merges that did not occur.
