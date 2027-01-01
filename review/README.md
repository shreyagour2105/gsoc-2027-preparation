# Music Blocks · GSoC 2027 review pack

**Historical baseline.** See the [latest review pack](../follow-up/README.md) for the open PRs, follow-ups and current evidence. These older results refer to the original fork snapshots only. A fork branch is not an accepted contribution.

[Maintenance draft](maintenance.md) · [Visualizer draft](visualizer.md) · [Policy checks](policies.md) · [Personal review and PR notes](review-checklist.md)

## Reproduced results

All four branches were checked against [upstream master at 9b1f1ea](https://github.com/sugarlabs/musicblocks/commit/9b1f1ea6e13e2566a5616a36acd095ead3a97a5c). Each fork branch was one commit ahead of that base at verification. Git transport failed TLS verification, so the files and dependencies for these checks were retrieved individually via GitHub and compared to Git blob IDs. No full repository checkout or full CI run is claimed.

| Change | Commit | Old implementation with new tests | Patched implementation |
| --- | --- | --- | --- |
| [Rhythm Ruler](https://github.com/shreyagour2105/musicblocks/tree/fix/rhythm-ruler-ties) and [LilyPond](https://github.com/shreyagour2105/musicblocks/tree/fix/lilypond-pdf-filename) | [ff9d510](https://github.com/shreyagour2105/musicblocks/commit/ff9d51065fa9a3aa3958e6940be5d17df9723457) + [fa950da](https://github.com/shreyagour2105/musicblocks/commit/fa950dac8cbab868c96540bef9d98b770bcb31ec) | 3 failures, 338 passes | 341/341 across 2 suites |
| [ProjectStorage](https://github.com/shreyagour2105/musicblocks/tree/review/project-storage-12137) | [515a9af](https://github.com/shreyagour2105/musicblocks/commit/515a9afc1af5b37e317bb000c91496c49a9a6bda) | 3 failures, 111 passes | 114/114 |
| [CI explanation prototype](https://github.com/shreyagour2105/musicblocks/tree/review/ci-reasons) | [7a2664b](https://github.com/shreyagour2105/musicblocks/commit/7a2664bc7a05eb59c8bad322c32e0cfb8b0c4668) | 1 failure, 79 passes | 80/80 |

Node 20.19.6, Jest 29.7.0, jsdom environment 30.4.1, upstream Jest configuration with coverage disabled, ESLint 9.39.5 and Prettier 3.9.5. All eight changed JavaScript files passed focused lint and formatting. The generated plan JSON matched the upstream generator byte for byte, including the required two-space indentation. These are targeted runs, not confirmation of a previous local report of 403 suites.

The [browser harness](evidence/components.html) ran offline using Chromium 133.0.6943.0. It invoked the real Rhythm Ruler tap handler and actual SaveInterface anchor creation. It used synthetic tap intervals, a stubbed converter and a listener that prevented downloads. The [baseline](evidence/before.json) passed 4/8; the [patched code](evidence/after.json) passed 8/8. Each row is case, observed, expected, match. No live conversion, actual score download or full editor interaction was tested.

## Repeating the checks

Use a clean checkout for each branch, Node 20 and the project lockfile. Run from the Music Blocks root after installing dependencies with `npm ci`:

```sh
# Select the path relevant to the checked-out branch.
npm test -- --runInBand --coverage=false --runTestsByPath js/utils/__tests__/utils-logic.test.js
npm test -- --runInBand --coverage=false --runTestsByPath js/__tests__/SaveInterface.test.js
npm test -- --runInBand --coverage=false --runTestsByPath planet/js/__tests__/ProjectStorage.test.js
npm test -- --runInBand --coverage=false --runTestsByPath .github/scripts/__tests__/pr-ci-comparison.test.js
# Rhythm Ruler only: check the generated fixture, don't reformat it.
npm run generate-tests -- --module js/utils/utils-logic.js --check scripts/generate-tests/__tests__/fixtures/utils-logic.plan.json
```

The two browser fixes were combined only in a disposable test directory. For the same comparison, use a temporary checkout of the pinned base and apply both commits there, keeping the review branches independent. From the preparation repo, install Playwright in a disposable directory, not in the Music Blocks package:

```sh
tmpdir=$(mktemp -d)
npm install --prefix "$tmpdir" playwright-core@1.51.1
"$tmpdir/node_modules/.bin/playwright-core" install chromium
NODE_PATH="$tmpdir/node_modules" node review/evidence/check.cjs /path/to/musicblocks
node --test review/visualizer/lanes.test.mjs
python3 follow-up/proposal_check.py review/maintenance.md
python3 follow-up/proposal_check.py review/visualizer.md
```

The component checker deliberately exits nonzero on the unpatched base. The isolated visualizer model passed five Node tests. Both drafts passed the ten-heading check and each schedule sums to 150 hours. The checker does not assess application quality or eligibility.
