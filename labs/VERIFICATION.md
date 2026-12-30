# Verification record | 30 December 2026

Local Python 3.12 checks on trusted synthetic inputs only. These runs do not demonstrate deployment, upstream acceptance or a completed GSoC project.

| Check | Command from the root | Result |
|---|---|---|
| Catalog and example outputs | `python3 -B labs/run.py examples` | 39/39 examples |
| Isolated regression suites | `python3 -B labs/run.py test` | 44/44 suites; 131 tests counted from individual runs |
| Five issue exercises | `python3 -B labs/issue_studies/fieldwork/test_study.py -v` | 20/20 under UTC, Asia/Kolkata and America/Los_Angeles |
| Auction | `python3 -B labs/aossie/01-auction/test_project.py -v` | 7/7, including zero-time and deadline crossings, exact fractions and invalid quantities |

The 131 tests comprise 101 prototype tests, 10 earlier issue-study tests and 20 new ones. Repeated runs are not counted multiple times. The [fieldwork notes](issue_studies/fieldwork/README.md) describe the independent reproduction cases. [Earlier upstream checks](../notes/verification.md) are separate.

The original auction accepted boolean and fractional quantities. Two subcases failed before input validation was added. The new trace test also failed because the feature did not yet exist. The final tests exercise the validation and the trace together.
