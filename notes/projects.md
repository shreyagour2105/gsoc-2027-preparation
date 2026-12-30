# Choosing a project

The five repositories below are study targets. An idea on an organisation's website does not establish GSoC acceptance. Check the [official programme](https://summerofcode.withgoogle.com/) before planning an application.

| Codebase | Why study it? | First exercise |
| --- | --- | --- |
| [Sugar Labs · Music Blocks](https://github.com/sugarlabs/musicblocks) | The [2027 ideas](https://github.com/sugarlabs/GSoC/blob/master/Ideas-2027.md#music-blocks-maintenance) include maintenance, automated checks and replacing an unmaintained dependency. | Pick one [workflow](https://github.com/sugarlabs/musicblocks/tree/master/.github/workflows). Trace it from its trigger to the command that fails a build. Describe one regression it would miss. |
| [FOSSASIA · Eventyay](https://github.com/fossasia/eventyay) | A Python/Django backend with a [development branch](https://github.com/fossasia/eventyay/blob/dev/app/pyproject.toml) that documents its dependencies. | Trace one form submission from URL routing through validation. Identify a test that covers an invalid input. |
| [OWASP · Precogly](https://github.com/precogly/precogly) | The [ideas page](https://community.owasp.org/initiatives/gsoc/gsoc2027ideas) is a starting point for studying automatic diagram layout. | Draw a small graph with two boundaries and a shared node. Define a test for preserving the edges when the layout changes. |
| [OpenWISP · Controller](https://github.com/openwisp/openwisp-controller) | Django and network management. The [2026 ideas](https://openwisp.io/docs/dev/developer/gsoc-ideas-2026.html) are historical examples only. | Sketch the states of a background job. What should the interface show after a timeout? |
| [Learning Equality · Kolibri](https://github.com/learningequality/kolibri) | An offline-first learning platform. | Map the steps of importing content. What should happen if the import is interrupted and retried? |

## Checking for duplicate work

[Music Blocks #11914](https://github.com/sugarlabs/musicblocks/issues/11914) is a useful example. Two separate PRs, [#11924](https://github.com/sugarlabs/musicblocks/pull/11924) and [#11934](https://github.com/sugarlabs/musicblocks/pull/11934), both reference that issue. A list of open issues alone would miss that overlap. Instead of writing a third fix, compare the regression tests in the two PRs. Check their current status before drawing conclusions.

For a new issue, read the report and comments, search for the issue number and the affected component in PRs, and check the latest development branch. Read the repository's contribution and AI-use policies before contacting a maintainer. If the ownership or scope is unclear, ask one specific question rather than claiming the issue.
