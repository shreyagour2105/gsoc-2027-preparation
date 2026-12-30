# GSoC 2026 archive labs

Independent, AI-assisted learning exercises for GSoC 2027 preparation. These are not applications, upstream contributions or replicas of accepted projects. [Download individual prototype reports](REPORTS.md). The [coverage tracker](COVERAGE.md) maps each source to a narrowly scoped exercise and its gaps. [Issue review](ISSUES.md) is separate.

## Run offline from the repository root

Python 3.10+ with the standard library is sufficient. Use small trusted synthetic inputs. No secrets, network calls or external services are needed.

```sh
python3 labs/run.py list
python3 labs/run.py 09
python3 labs/run.py 09 --summary
python3 labs/run.py examples
python3 labs/run.py 40
python3 labs/run.py test
```

To edit a fixture, copy the `EXAMPLE` dictionary from its `project.py` into JSON and run `python3 labs/run.py 09 sample.json`. Each folder also runs independently through `python3 project.py` and `python3 test_project.py`. IDs are local, not GSoC project numbers. ID 06 has notes only. The examples command checks the catalog and JSON output. The test command runs each suite in an isolated process, including the [issue studies](issue_studies/README.md).

## Additional checks

```sh
node --test labs/rocket-chat/35-room-search/search.test.mjs labs/stdlib/39-batch-kmeans/kmeans.test.mjs
(cd labs/the-linux-foundation/37-binding-checks && GO111MODULE=off go test -fuzz=FuzzInteger -fuzztime=2s -parallel=2 .)
(cd labs/stdlib/39-batch-kmeans && cc -std=c11 -Wall -Wextra -Werror kmeans.c test_kmeans.c -lm -o check && ./check)
```

The chat test uses Node 22+ for Promise.withResolvers. The theme preview is a standalone HTML file. The C example assumes valid buffers of the specified sizes.

## Sources and limits

The [community archive](https://github.com/satwiksps/GSoC_archive_2026/tree/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f) was filtered by case-insensitive directory label. The 40 accepted-labelled PDFs total 981 pages. The extracted text and OCR on image-heavy pages informed the technical summaries; diagrams and scans can contain recognition errors. Labels are not proof of final selection or delivery. No proposals, extracted text, applicant contact details, models, upstream code, screenshots or private test fixtures are distributed.

The [catalog](catalog.json) records each source, checksum, scope and reference. GitHub metadata and available license files were checked for the referenced repositories. Some projects have only related references or unresolved licenses. A repository license is not a license to republish applicants' proposals. Upstream terms do not automatically apply to this original code.

## Verification

On 30 December 2026, Python 3.12 passed 106 tests (96 prototype tests and 10 issue-study tests) in 43 suites. All 39 examples ran. Node 24 passed five tests, the C executable passed its assertions and Go 1.24.4 passed unit and fuzz checks. A separate jsdom check exercised theme switching and persistence. These results cover the labs only. See the [separate upstream snapshot checks](../notes/verification.md).

The later [five issue-based exercises](issue_studies/fieldwork/README.md) add 20 tests in one suite. The revised auction adds regression checks for exact boundaries and trace output. See the [current verification record](VERIFICATION.md).
