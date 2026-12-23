# Specification index

## Status vocabulary

| Status | Meaning |
| --- | --- |
| Established | Approved and documented in `docs/decisions.md` |
| Proposed | A source recommendation not yet approved |
| Assumed | A working interpretation that must be confirmed |
| Unresolved | An open question that prevents or may alter a decision |
| Evidence gap | A required fact or policy not yet supported by primary evidence |

No status in this set should be upgraded to Established merely because the source repeated it.

## Program domains

| Domain | Canonical specification | Key source areas |
| --- | --- | --- |
| Structure | [Blueprint structure](blueprint-structure.md) | layers, roles, housing approaches, launch checks |
| Pilot plan | [Pilot plan](pilot-plan.md) | phases, staffing, budget, pause and stop rules |
| Program model | [Program model](program-model.md) | recruitment, eligibility, assessment, development tracks |
| Governance | [Governance and accountability](governance-and-accountability.md) | board, entities, controls, conflicts, oversight |
| Participant rights | [Participant rights and safety](participant-rights-and-safety.md) | consent, due process, privacy, complaints, exploitation |
| Safeguarding | [Safeguarding](safeguarding.md) | abuse prevention and reporting, conduct rules, children, shared housing |
| Healthcare | [Healthcare](healthcare.md) | care coordination, medication, emergencies, health privacy |
| Housing | [Housing and family integration](housing-and-family-integration.md) | bunkhouse, rentals, ownership, family, accessibility |
| Infrastructure | [Infrastructure](infrastructure.md) | water, wastewater, power, fire protection, buildings, maintenance |
| Workforce | [Education and workforce development](workforce-and-education.md) | trades, employers, wages, apprenticeships, business development |
| Sustainability | [Financial sustainability](financial-sustainability.md) | funding, capital, operating reserves, revenue, pricing |
| Community | [Community and local partnerships](community-and-local-partnerships.md) | public acceptance, institutions, government, advisory council |
| Legal and regulatory | [Legal and regulatory requirements](legal-and-regulatory.md) | entities, permits, housing, employment, records, licensing |
| Evaluation | [Research and evaluation](research-and-evaluation.md) | baselines, outcomes, accountability, independent evaluation |
| Failure management | [Failure and exit planning](failure-and-exit-planning.md) | triggers, restructuring, continuity, closure |
| AI compatibility | [AI Framework compatibility](ai-framework-compatibility.md) | repository-local specifications, traceability, implementation boundaries |

## Profiles and examples

- [Texas state profile](../profiles/texas.md)
- [Quanah local example](../examples/quanah.md), an illustration only; no site is planned there

The safeguarding, healthcare, and infrastructure drafts still need professional review (G017).

## Traceability model

- `E###`: source or external evidence, cited with a section such as `E### §2`.
- `A###`: assumption.
- `Q###`: open question.
- `P###`: working position chosen by the project owner; not approved policy.
- `D###`: decision area awaiting approval.
- `SS-AREA-###`: consolidated requirement.
- `G###`: conflict or gap.

Evidence is recorded in [requirements.md](../spec/requirements.md). Links to positions, assumptions,
decision areas, questions, and gaps are in
[traceability-matrix.md](../spec/traceability-matrix.md).

Run `python3 scripts/check_spec.py` after any change. It checks IDs, evidence sections, and links.
