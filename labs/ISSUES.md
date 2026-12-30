# Beginner issue review

[Five additional issue studies](issue_studies/fieldwork/README.md) document labels, related PRs, local fixes, tests and features. None was claimed or submitted.

The 30 December 2026 search used open issues with the exact label `good first issue` and no assignee, taking up to three results per repository. The table lists one lead per matching repository. It is not a claim that an issue is still available. Check assignment, discussions, linked PRs, contributor rules and AI policies again before any upstream work. No issue was claimed or submitted.

| Repository | Lead | Local outcome |
|---|---|---|
| ankidroid/Anki-Android | [#21780](https://github.com/ankidroid/Anki-Android/issues/21780) | [Insets exercise; release prerequisite in issue.](issue_studies/layout/test_study.py) |
| dapr/dapr-agents | [#911](https://github.com/dapr/dapr-agents/issues/911) | Lead only. No change attempted. |
| mandiant/flare-floss | [#696](https://github.com/mandiant/flare-floss/issues/696) | Lead only. No change attempted. |
| fossasia/scrum_helper | [#999](https://github.com/fossasia/scrum_helper/issues/999) | Lead only. No change attempted. |
| bowtie-json-schema/bowtie | [#809](https://github.com/bowtie-json-schema/bowtie/issues/809) | [Harness-error status exercise](json-schema/14-annotation-report/README.md); not an upstream change. |
| openzim/mwoffliner | [#2745](https://github.com/openzim/mwoffliner/issues/2745) | [Nested media source exercise](kiwix/16-article-stream/README.md); no upstream verification. |
| OWASP/Nest | [#6084](https://github.com/OWASP/Nest/issues/6084) | [Fictional navigation exercise; other contributors expressed interest.](issue_studies/navigation/test_study.py) |
| RocketChat/Rocket.Chat | [#26723](https://github.com/RocketChat/Rocket.Chat/issues/26723) | Lead only. No change attempted. |
| RocketChat/EmbeddedChat | [#1589](https://github.com/RocketChat/EmbeddedChat/issues/1589) | [Reproduced privately](rocket-chat/35-room-search/REPRODUCTION.md); existing PR #1593. Independent tests only. |
| jlab-sensing/ENTS-backend | [#958](https://github.com/jlab-sensing/ENTS-backend/issues/958) | [Read-only eligibility exercise; no bot or assignment.](issue_studies/assignment/test_study.py) |
| stdlib-js/stdlib | [#17883](https://github.com/stdlib-js/stdlib/issues/17883) | Lead only. No change attempted. |
| openwisp/openwisp-monitoring | [#715](https://github.com/openwisp/openwisp-monitoring/issues/715) | [Local filter schema and tests](openwisp/40-timeseries/README.md); not an upstream change. |

Other repositories yielded no matching result in this sample, could not be queried or lacked a verified repository. No blanket inference about availability or suitability is warranted.

## Follow-up decisions

The initial twelve leads and the five preparation targets below were rechecked against their issue discussions and a sample of PR search results on 30 December 2026. A search match is not proof that a PR resolves an issue. The links below are reasons to avoid duplicating work, not assignments.

- Dapr [#936](https://github.com/dapr/dapr-agents/pull/936), Scrum Helper [#1001](https://github.com/fossasia/scrum_helper/pull/1001), MWoffliner [#2747](https://github.com/openzim/mwoffliner/pull/2747), EmbeddedChat [#1593](https://github.com/RocketChat/EmbeddedChat/pull/1593), stdlib [#17898](https://github.com/stdlib-js/stdlib/pull/17898) and OpenWISP Monitoring [#751](https://github.com/openwisp/openwisp-monitoring/pull/751) already cover related work.
- Rocket.Chat transfer comments have multiple related efforts. Bowtie, Nest and ENTS have existing contributor discussions. AnkiDroid lists a release prerequisite. FLOSS is outside the scope of these defensive display exercises.
- No issue is marked ready to submit. The [snapshot report](../notes/verification.md) records the separate checks.

| Repository | Issue | Decision |
|---|---|---|
| fossasia/eventyay | [#9109](https://github.com/fossasia/eventyay/issues/9109) | Unverified; maintainers advised against work. Four failures reproduced, with an [independent header study](issue_studies/README.md). |
| sugarlabs/musicblocks | [#12062](https://github.com/sugarlabs/musicblocks/issues/12062) | Two failures reproduced. [PR #12063](https://github.com/sugarlabs/musicblocks/pull/12063) already addresses them. |
| openwisp/openwisp-controller | [#1605](https://github.com/openwisp/openwisp-controller/issues/1605) | Maintainer says no external contributions. Earlier reproduction only; separate consumer suite passed. |
| learningequality/kolibri | [#16436](https://github.com/learningequality/kolibri/issues/16436) | [PR #16440](https://github.com/learningequality/kolibri/pull/16440) already covers the duplicate job. |
| precogly/precogly | [#266](https://github.com/precogly/precogly/issues/266) | Maintainer suggested waiting for 0.6.0. Listing tests are not a fix for malformed query parameters. |
