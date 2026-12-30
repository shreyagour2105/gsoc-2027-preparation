# Issue studies

These are independent, AI-assisted exercises with synthetic inputs. They are not upstream patches. Run `python3 labs/run.py test` from the root, or run a single `test_study.py` in its directory.

| Study | What to verify | What it does not do |
|---|---|---|
| [Header round trip](csp/csp.py) | Empty segments and directives without values survive a parse/render cycle. Duplicate keys retain the first value. | No enforcement, policy rewriting in production or Django middleware changes. |
| [Ticket eligibility](assignment/assignment.py) | Closed, reserved and assigned tickets are excluded. An eligible result is only a local rule. | No API request, issue claim or automatic assignment. |
| [Screen bounds](layout/layout.py) | Insets reduce the usable screen area; reject impossible rectangles. | No Android runtime, platform migration or release check. |
| [Program navigation](navigation/navigation.py) | A known program redirects to its detail view; unknown keys fall back to a collection. | Fictional routes, no server authorization or changes to Nest. |

[Five issue-based exercises](fieldwork/README.md) cover Sugar Labs, FOSSASIA, OWASP, OpenWISP and Learning Equality. They add 20 regression and feature tests.

## Reproducing the Eventyay observation

The [pinned middleware](https://github.com/fossasia/eventyay/blob/f3b8fceeb5fffa69d72b9bb7af550c4b09ee3a8a/app/eventyay/base/middleware.py#L178) was imported in a disposable Django test environment. Of five checks, these four failed:

- A trailing semicolon after a source directive raised a value-unpacking error.
- A value-free directive raised the same error.
- Empty segments combined with a value-free directive raised the same error.
- Rendering a value-free directive inserted an extra space before the delimiter.

The ordinary multi-value case passed. The [study tests](csp/test_study.py) exercise equivalent cases using a separate implementation. This is not evidence of a change to the original application. [Issue #9109](https://github.com/fossasia/eventyay/issues/9109) was unverified during review.
