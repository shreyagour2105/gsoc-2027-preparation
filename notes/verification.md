# Local verification · 30 December 2026

AI-assisted study notes. No upstream changes were submitted. A passing check here is not a maintainer review, a qualification, or a statement about GSoC acceptance.

## Source revisions

These are GitHub source archives, not full clones. The branch names identify where the revisions were found. Follow the links to inspect the exact code rather than assuming today's branch head is unchanged.

| Repository | Branch | Revision | Checks |
| --- | --- | --- | --- |
| [sugarlabs/musicblocks](https://github.com/sugarlabs/musicblocks/tree/f18aac79b9893e70b7475f135470de45d7a128c5) | master | `f18aac79b989` | Build, lint, Python workflow tests, Jest, HTTP smoke check |
| [fossasia/eventyay](https://github.com/fossasia/eventyay/tree/f3b8fceeb5fffa69d72b9bb7af550c4b09ee3a8a) | dev | `f3b8fceeb5ff` | Django video tests, middleware reproduction, focused lint |
| [precogly/precogly](https://github.com/precogly/precogly/tree/a03e8aba094db237cc218fd3eae8e9ec55d14da3) | main | `a03e8aba094d` | Vitest, build, Django checks, backend pytest, lint |
| [openwisp/openwisp-controller](https://github.com/openwisp/openwisp-controller/tree/227fc06c3ca40508a017548362da8e6992b26bca) | master | `227fc06c3ca4` | Django controller suite, runner checks, registry reproduction |
| [learningequality/kolibri](https://github.com/learningequality/kolibri/tree/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316) | develop | `c5c1bf90ad17` | Job tests, notification filter, duplicate-job reproduction |

## Results and how to repeat them

Use separate environments and disposable databases. Never run test setup against live data. The local run used Python 3.12, Node 24 and npm 11. Docker was unavailable. The commands below assume dependencies and services have already been configured following each repository's instructions.

### Sugar Labs · Music Blocks

The build and ESLint passed. The local HTTP server returned 200 for the entry page and JavaScript loader. That is not an interactive browser test. npm warned that one dependency requested Node 20. Repeat on a CI-supported version (20 or 22) before attributing other failures to the application.

```sh
npm ci --ignore-scripts
npm run build
npm run lint
python3 -m unittest discover -s .github/scripts -p 'test_*.py' -v
npm test -- --runInBand --silent
```

**152 Python tests passed. Jest: 22,169 passed, 2 failed** across 401 suites. Both failing cases in [IntervalsBlocks.test.js](https://github.com/sugarlabs/musicblocks/blob/f18aac79b9893e70b7475f135470de45d7a128c5/js/blocks/__tests__/IntervalsBlocks.test.js#L2137) expected `singer.inDuplicate` to be true. The current [arpeggio implementation](https://github.com/sugarlabs/musicblocks/blob/f18aac79b9893e70b7475f135470de45d7a128c5/js/blocks/IntervalsBlocks.js#L900) saves and restores arpeggio data instead. There is already an [issue](https://github.com/sugarlabs/musicblocks/issues/12062) and [a proposed fix](https://github.com/sugarlabs/musicblocks/pull/12063). Do not duplicate it.

Before a first PR, make and share your own project and capture it. Follow the [PR template](https://github.com/sugarlabs/musicblocks/blob/master/.github/pull_request_template.md), including AI disclosure. For maintenance research, trace [the CI workflow](https://github.com/sugarlabs/musicblocks/blob/f18aac79b9893e70b7475f135470de45d7a128c5/.github/workflows/ci.yml#L212) from the Jest command to its report. Explain why a failing test is different from a failed upload.

### FOSSASIA · Eventyay

The locked dependencies included eight Git-hosted plugins. After a Git TLS failure, the same revisions were installed from local archives. Plugin translation builds needed GNU gettext. The first PostgreSQL run lacked `pg_trgm`. A fresh test database template with that extension enabled gave **41 passing tests**. The two files below had three lint findings. Separately, 56 JavaScript and 7 Python workflow-helper tests and the cache-key shell check passed.

```sh
cd app
python -m pytest -q tests/stable/test_video_embed.py --maxfail=1 --tb=short
ruff check eventyay/base/middleware.py tests/stable/test_video_embed.py
# Back at the repository root, with pytest-split installed
cd ..
node --test .github/scripts/*.test.mjs
python -m unittest discover -s .github/scripts -p '*_test.py' -v
bash .github/actions/migrated-test-db/cache-key.test.sh
```

[Issue #9109](https://github.com/fossasia/eventyay/issues/9109) is a study case only. Calling [the parser](https://github.com/fossasia/eventyay/blob/f3b8fceeb5fffa69d72b9bb7af550c4b09ee3a8a/app/eventyay/base/middleware.py#L178) directly with `default-src 'self'` succeeded. A trailing semicolon, two separators in a row, and the standalone directive `sandbox` each caused a ValueError. Splitting each segment into a key and value assumes both exist. The passing middleware test covers a different path. The issue has an interested contributor and a warning against unverified work.

Read [contribution rules](https://github.com/fossasia/eventyay/blob/dev/CONTRIBUTING.md) and [AI attribution instructions](https://github.com/fossasia/eventyay/blob/dev/agents.md). Check the CLA, link an issue, provide the requested screencast, and respect the limit on open PRs.

### OWASP · Precogly

The frontend build passed, with a chunk-size warning. **391 tests passed in 44 files**. ESLint reported 11 errors and backend Ruff reported 19. The Django system check passed. The focused validation run passed 16 tests and 19 subtests. After starting a disposable PostgreSQL database, the **full backend run passed 794 tests and 124 subtests**. The focused counts are included, not added on top.

```sh
# In frontend/
npm run build
npm run lint
npx vitest run
# In backend/ with the backend environment active
python manage.py check
python -m pytest -q apps/threat_models/tests/test_tmbom_validation.py
python -m pytest -q --maxfail=1 --tb=short
ruff check .
```

For the [diagram layout idea](https://community.owasp.org/initiatives/gsoc/gsoc2027ideas), I checked [the placement helper](https://github.com/precogly/precogly/blob/a03e8aba094db237cc218fd3eae8e9ec55d14da3/backend/apps/threat_models/tmbom/dfd_layout.py#L67) with 0, 1, 3, 4 and 7 nodes. All positions were distinct within each case. Four nodes occupied two rows. This does **not** test edge crossings or readable labels. For [#684](https://github.com/precogly/precogly/issues/684), compare a crowded example before and after a layout change, checking that node IDs and connections survive.

[Precogly's rules](https://github.com/precogly/precogly/blob/main/CONTRIBUTING.md) require human review and human-authored GitHub operations. These notes are not an upstream submission. Check the CLA and use the appropriate project channel before contributing.

### OpenWISP · Controller

The test runner's eight unit tests and three Django converter tests passed. The initial non-browser run had 1,058 errors and one failure across 1,250 tests. Redis was unavailable. The rerun used a separate authenticated loopback service, not an existing installation. Its final result was pending when these initial notes were written.

```sh
python -m unittest tests.test_runner
./runtests openwisp_controller.config.tests.test_converters
./runtests --suite --exclude-tag=selenium_tests
```

In a disposable process I registered a test command, checked the registry and choices, then unregistered it. Both reflected the new entry, but the default organisation list and schema did not. The [module](https://github.com/openwisp/openwisp-controller/blob/227fc06c3ca40508a017548362da8e6992b26bca/openwisp_controller/connection/commands.py#L105) builds those structures at import time. [#1605](https://github.com/openwisp/openwisp-controller/issues/1605) is not available for external contributors. Read the [validation rules](https://openwisp.io/docs/dev/developer/contributing.html#look-for-validated-issues) before choosing any issue.

### Learning Equality · Kolibri

**41 job tests passed** and Ruff passed for the tasks package. The first analytics test run stopped at a version-sensitive assertion. An archive has no Git tags, so its local build used a placeholder version. The filter matched `0.0.0+local` against `<0.0.1`. With `0.19.5+local` based on the changelog, the same test passed. Neither placeholder is a claim about the release version of this snapshot.

```sh
python -m pytest -q kolibri/core/tasks/test/test_job.py
python -m pytest -q kolibri/core/analytics/test/test_api.py::PingbackNotificationTestCase::test_filter_by_semantic_versioning
ruff check kolibri/core/tasks
```

A separate local Django reproduction confirmed [#16436](https://github.com/learningequality/kolibri/issues/16436): the first job was still SELECTED when a second enqueue returned a different ID. [The active-state filter](https://github.com/learningequality/kolibri/blob/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316/kolibri/core/tasks/storage.py#L170) skips SELECTED. There is already [a proposed fix](https://github.com/learningequality/kolibri/pull/16440). Follow [Learning Equality's rules](https://learningequality.org/contributing-to-our-open-code-base/) for assignment and AI use. Do not open an unassigned PR.

## Issue review

The live finder returned 24 unassigned links from five small samples. A second pass through issue descriptions, discussion and PR references showed why these links are not assignments. For example, [Music Blocks #12065](https://github.com/sugarlabs/musicblocks/issues/12065) already has [PR #12066](https://github.com/sugarlabs/musicblocks/pull/12066). [Kolibri #16492](https://github.com/learningequality/kolibri/issues/16492) explicitly excludes outside contributions. [Precogly #266](https://github.com/precogly/precogly/issues/266) has several interested contributors and deferred scope. None of the reviewed leads was cleared for a new PR.

## Deciding what to do next

Prioritise Eventyay for Python and Music Blocks for CI experience. Treat Precogly, OpenWISP and Kolibri as alternatives. This is a learning priority, not a forecast about acceptance. The [Google timeline](https://developers.google.com/open-source/gsoc/timeline) lists the organisation announcement on 18 February 2027. Recheck project availability and requirements then. A project idea is not an acceptance notice.

## Follow-up snapshot checks · 30 December 2026

These are focused reruns on the same source archives, not full CI runs. No changes were submitted upstream.

| Snapshot | Focused result | Scope |
|---|---|---|
| Eventyay | 41 passed | Video embed tests with a disposable PostgreSQL instance and pg_trgm. A separate five-case middleware check reproduced four failures. See the [independent study](../labs/issue_studies/README.md). |
| Precogly | 2 passed | Countermeasure listing and description matching, not validation of all six routes in #266. |
| Kolibri | 41 passed | Job tests. The separate SELECTED-state issue has [PR #16440](https://github.com/learningequality/kolibri/pull/16440). |
| OpenWISP | 9 passed | Connection consumer tests with `TESTING=1`, a fresh local Redis instance on the test's hardcoded loopback port and a 30-second pytest timeout. |
| Music Blocks | 2 failing assertions reproduced | Both nested-arpeggio tests expected `inDuplicate` to be true and got undefined. The Jest process later exhausted heap memory; this was not a successful rerun. [PR #12063](https://github.com/sugarlabs/musicblocks/pull/12063) already addresses the tests. |

The earlier OpenWISP Redis run finished with 17 passed and one connection failure. A subsequent connection-only run with a local Redis server but without `TESTING=1` timed out in two WebSocket cases even after increasing the pytest timeout. The test settings enable eager Celery execution in testing mode. The nine passing tests do not supersede the larger run.

For OpenWISP, use a disposable local Redis service, not a live datastore. From the test checkout with the development environment active:

```sh
TESTING=1 python -m pytest -q openwisp_controller/connection/tests/pytest.py --tb=short --timeout=30
```
