# Shreya · GSoC 2027 contribution review

**Not a submission.** Start with the Rhythm Ruler. The drafts are for personal review only. Do not paste them unchanged: the proposed follow-ups are on separate fork branches, not in the open PRs. No upstream changes were made during this review.

[Maintenance · 150 hours](../review/maintenance.md) · [Visualizer · 150 hours](../review/visualizer.md) · [Contribution policies](../review/policies.md) · [Earlier evidence](../review/README.md)

## Six PRs, five follow-ups

| PR | Upstream status | Fork commit | Description | Checks and next decision |
| --- | --- | --- | --- | --- |
| [#12292](https://github.com/sugarlabs/musicblocks/pull/12292) · Rounding | open | [07ee589](https://github.com/shreyagour2105/musicblocks/tree/review/12292-precision) | [Draft](12292.md) | 148/148 · review first |
| [#12296](https://github.com/sugarlabs/musicblocks/pull/12296) · PDF filenames | open | [021eedf](https://github.com/shreyagour2105/musicblocks/tree/review/12296-padded-filename) | [Draft](12296.md) | 196/196 · verify live download |
| [#12298](https://github.com/sugarlabs/musicblocks/pull/12298) · Deleted project | open | [4b902fd](https://github.com/shreyagour2105/musicblocks/tree/review/12298-deleted-project) | [Draft](12298.md) | 175/175 · hold for overlap |
| [#12299](https://github.com/sugarlabs/musicblocks/pull/12299) · CI comparison | open | [7a2664b](https://github.com/shreyagour2105/musicblocks/commit/7a2664bc7a05eb59c8bad322c32e0cfb8b0c4668) | [Draft](12299.md) | 80/80 · ask about scope |
| [#9157](https://github.com/fossasia/eventyay/pull/9157) · Check-in answers | closed | [f1d8efb](https://github.com/shreyagour2105/eventyay/tree/review/9157-preserve-zero-false) | [Draft](9157.md) | 12/12 isolated · hold |
| [#9158](https://github.com/fossasia/eventyay/pull/9158) · Entry limits | closed | [03eca70](https://github.com/shreyagour2105/eventyay/tree/review/9158-positions-api) | [Draft](9158.md) | 6 SQL comparisons · hold |

No merge is claimed. The two Eventyay issues are still marked `not verified`. Keep both closed until confirmed by maintainers, with linked issues, integration results and recordings. Check [#12139](https://github.com/sugarlabs/musicblocks/pull/12139) before continuing Planet; a second implementation may not be needed.

## What ran

- **Music Blocks:** Node 20.19.6, Jest 29.7.0, jsdom, upstream configuration with coverage disabled. The initial five suites passed 595 tests. Four added checks exposed three failures: two large-number rounding errors and a deleted project restored by a late Git response. The whitespace test already passed. The [combined rerun](green.txt) passed 599/599. Separate runs: [Ruler](ruler.txt), [PDF](pdf-final.txt), [Planet](storage.txt), [CI](ci.txt). The PDF suite needed the repository's index.html fixture. All ten changed JavaScript files passed focused ESLint and Prettier. The plan fixture matched its generator. This is not full CI.
- **Browser:** [8/8 checks](chromium.txt) in Chromium 133 with [the offline harness](../review/evidence/check.cjs). It drives real components, but the converter is stubbed and the download is intercepted. Neither a live conversion nor a shared project was verified.
- **Eventyay:** [Isolated output](eventyay.txt) and [reproduction harness](check_eventyay.py). Django 6.0.11 and SQLite ran the actual answer-saving function and rule translator with minimal test models. The four failures on the original answer code were zero and false, each with and without a prior answer. The SQL baseline is reproduced by reverting only the comparison operator. The API and required-answer tests have not run in the full app. Python compilation and Ruff passed on the changed files. After installing additional dependencies, the full suite still stopped at Django startup: the partial checkout lacks the eventyay.agenda application. Run the new tests in a full clone with the project test services.
- **Proposal drafts:** the [outline check](proposal_check.py) found 10/10 headings in each draft. Both sum to 150 hours. The [independent Visualizer model](../review/visualizer/lanes.mjs) passed [five tests](../review/visualizer/lanes.test.mjs), not a live editor integration.

## Personal review

1. Open the [rounding diff](https://github.com/shreyagour2105/musicblocks/compare/ff9d51065fa9a3aa3958e6940be5d17df9723457...07ee5897c4e0719f6d89b58bdc4f5f6f82ff15f5). Explain why multiplying before division can lose precision. Verify the existing sign-off, review the unsigned follow-up and repeat tests on a complete checkout. A physical tap cannot prove an exact tie; use the deterministic tests.
2. Make an original Music Blocks project. Share the link and a real screenshot or recording. For example, try two voices with a rest and a graphic action and explain what you notice. Do not reuse the component harness as project evidence.
3. Check each PR description against the live branch. Leave personal checkboxes unchecked until verified. Keep author and AI disclosures accurate, preserve bot summaries and do not sign work you cannot certify.
4. Confirm availability, choose one proposal, discuss scope with a mentor and rewrite in your own words. The [2027 calendar](https://developers.google.com/open-source/gsoc/timeline) lists organization announcements on February 18 and applications March 15–30. A published idea is not acceptance.

Reviewed with ChatGPT.
