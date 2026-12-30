# Five issue-based exercises

Independent Python models for practice. Four issues carried the exact label `good first issue`, and the Kolibri issue carried `help wanted`. On 30 December 2026 each had related PRs, so these exercises are neither upstream patches nor claims of availability.

[Read the six-page report](issue-studies.pdf) for examples, fixes and test results.

## Run the checks

From the repository root, use Python 3.10+ with the IANA time-zone database installed. On Windows, install the Python `tzdata` package if the system does not provide it.

```sh
python3 labs/issue_studies/fieldwork/test_study.py -v
python3 labs/run.py test
```

| Issue and related PR | Local bug and fix | Added feature and test |
|---|---|---|
| [Sugar Labs #1052](https://github.com/sugarlabs/musicblocks-v4/issues/1052), [#1231](https://github.com/sugarlabs/musicblocks-v4/pull/1231) | A ceiling of 1 loses every larger octave count. Apply a minimum instead. Reject non-integers and magnitudes above 128 in this model. | `octave_preview(3)` lists four boundaries, 0 through 3. The regression case checks that 8 stays 8. |
| [FOSSASIA #400](https://github.com/fossasia/WPFAevent/issues/400), [#403](https://github.com/fossasia/WPFAevent/pull/403) | A naive timestamp depends on the host clock. Interpret the stored value as UTC, then convert to the chosen zone. | `time_pair` returns both displays with offsets. Two New York timestamps at 01:30 have distinct offsets when clocks turn back. |
| [OWASP #3483](https://github.com/OWASP/Nest/issues/3483), [#5809](https://github.com/OWASP/Nest/pull/5809) | A denied view must not be mistaken for a missing page in this model. Only an explicit missing result shows “not found”. | `dashboard_notice` presents a short message. It receives an already-decided result, not credentials, and makes no authorization decision. |
| [OpenWISP #717](https://github.com/openwisp/openwisp-utils/issues/717), [#863](https://github.com/openwisp/openwisp-utils/pull/863) | A nonempty string such as "0" is truthy. Parse explicit on/off values; reject paths and unknown switches. | `log_preview` shows the proposed filename without reading the environment, starting a browser or writing logs. |
| [Learning Equality #15703](https://github.com/learningequality/kolibri/issues/15703), [#16493](https://github.com/learningequality/kolibri/pull/16493) | A blank title was handled as a generic failure. Only title-specific BLANK or UNIQUE errors should direct focus to the title. | `lesson_notice` returns a focus hint and actionable message. No DOM, requests or lesson changes. |

## Verify the difference

The first local exercise run failed 9 of 15 tests. After correcting the five models and adding one feature test per organisation, all 20 passed under UTC, Asia/Kolkata and America/Los_Angeles. These were authored reproduction fixtures, not failures observed in five running upstream apps.

Try swapping `max` for `min` in a disposable copy of `octaves`. Run `python3 test_study.py SugarLabs.test_set_eight` from this directory. Explain why the input 8 now produces 1, then restore the original. For the time exercise, try removing the UTC assignment and changing the host time zone.

[Implementation](examples.py) · [Regression and feature tests](test_study.py)
