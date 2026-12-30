# Archive comparison: what is actually common?

Research date: 30 December 2026. Source: [satwiksps/GSoC_archive_2026](https://github.com/satwiksps/GSoC_archive_2026).

## Verified archive metadata

The repository has **48 PDF files** filed under **36 organisation folders**: **40 labelled accepted** and **8 labelled rejected**. These are **repository folder labels, not independently verified selection decisions**. See [the generated complete manifest](archive-2026-manifest.csv). This is a voluntary archive, not a representative sample of every GSoC participant.

### Evidence boundary

I verified the recursive GitHub file tree and filenames. The GitHub connector rejected the PDF binaries, and the alternate PDF access route also failed. **I could not read the individual proposals**, so I cannot truthfully claim the following proposal structure appeared in *all* accepted PDFs or quantitatively distinguish accepted from rejected proposal writing.

### Direct commonalities

- Entries are organised by **organisation, outcome and project-specific topic**. The archive contains proposals, **not the implementation code of 48 projects**.
- There are examples under [FOSSASIA](https://github.com/satwiksps/GSoC_archive_2026/tree/main/FOSSASIA/Accepted), [OWASP](https://github.com/satwiksps/GSoC_archive_2026/tree/main/OWASP) and [OpenWISP](https://github.com/satwiksps/GSoC_archive_2026/tree/main/OpenWISP/accepted), overlapping three of the five codebases studied for GSoC 2027.
- Sugar Labs and Learning Equality have no top-level archive entries in this snapshot. Their absence says nothing about participation in 2027.
- The project topics differ. **There is no single feature or technology to copy into every repo.**

## The shared *method* worth implementing

The following are **recommended proposal design principles** from official GSoC workflow and contributor proposal guidance, not findings measured inside the inaccessible PDF files.

| Component | Evidence you should produce | What a reviewer should be able to verify |
| --- | --- | --- |
| Problem and impact | User symptom, linked issue, code location | What is currently wrong and why does it matter? |
| Technical feasibility | Diagram, integration points, tradeoffs | Why this design, not a tempting shortcut? |
| Measurable scope | Specific deliverables, exclusions and demo | Can each item be reviewed? |
| Timeline | Weekly milestones, evaluation and buffer | What happens if a milestone slips? |
| Tests | Reproduction, regression tests, commands | How would a maintainer confirm the fix? |
| Risks | Dependencies, blockers, fallback design | What changes if the plan fails? |
| Actual preparation | Verified links to work you understand | What have you personally learned and built? |
| Collaboration | Maintainer feedback and policy compliance | Did you follow the organisation's instructions? |
| Real availability | Hours, examinations and competing obligations | Is the schedule feasible? |
| Evidence links | Official ideas, code, issue and PR links | Can major statements be independently checked? |

See [the GSoC process](https://summerofcode.withgoogle.com/how-it-works/) and the [Rust project proposal guide](https://github.com/rust-lang/google-summer-of-code/blob/main/gsoc/proposal-guide.md). The checker below deliberately does **not** predict acceptance.

## Implemented in this repository

1. [Research-only proposal template](../templates/proposal-outline.md), with 10 sections and explicit placeholders.
2. [Offline Python completeness checker](../proposal_check.py) flags missing headings, evidence links, week milestones and placeholders.
3. [10 standard-library tests](../tests/test_proposal_check.py) validate the checker; run `python3 -m unittest discover -s tests -v`.
4. A [full manifest](archive-2026-manifest.csv) of all 48 archive filenames, outcomes and byte sizes. No PDF contents were copied.

Run `python3 proposal_check.py templates/proposal-outline.md`. It is **expected to exit 1** until the real fields are supplied.

## Application to the five codebases

| Study repo | Archive overlap | Current technical work | Next grounded deliverable |
| --- | --- | --- | --- |
| Sugar Labs / Music Blocks | Not listed | Build and 152 Python workflow tests passed; two Jest failures have an existing PR | Original Music Blocks project/demo; trace one CI regression |
| FOSSASIA / Eventyay | Yes | 41 Django tests passed; CSP parser edge cases reproduced | Find a validated unclaimed issue; add a regression test when authorised |
| OWASP / Precogly | Yes (other 2026 topics) | 391 frontend and 794 backend tests passed | Test edge preservation and overlaps in diagram layout |
| OpenWISP / controller | Yes | Registry inconsistency reproduced; full suite unresolved | Record complete Redis-backed test summary; choose validated issue |
| Learning Equality / Kolibri | Not listed | 41 job tests; duplicate-job issue reproduced but PR exists | Respect assignment gate; investigate approved first issues |

**Do not copy archived applicants' prose, timelines, diagrams or contribution claims.** Tailor each future proposal to the **current** 2027 organisation instructions, your own work and genuine maintainer feedback. Historical archive labels cannot prove 2027 acceptance.
