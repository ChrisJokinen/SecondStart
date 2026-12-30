# SecondStart

SecondStart is a proposed, location-neutral blueprint for a voluntary reentry and
community-development program in the United States. Independent local operators would run any site.
Texas is the first state profile, and Quanah, Texas is the worked local example.

> **Quanah is an example only.** It shows how the blueprint would be applied to a real town. No site
> is planned or proposed there, and no Quanah or Hardeman County body has endorsed, agreed to, or
> been asked to take part in this project.

This repository separates source ideation from independently organized specifications and does not
represent the source documents as approved policy.

## Specification status

The initial specification set is a consolidation of project vision material. It identifies:

- proposed program requirements;
- areas that require legal, technical, financial, or community validation;
- unresolved questions and conflicts;
- evidence gaps and assumptions; and
- a preliminary compatibility assessment for AI Framework.

No policy, eligibility rule, financial estimate, or organizational commitment is established until
it is recorded as an approved decision. The working positions in [Decisions](docs/decisions.md) are
the project owner's direction, not approved policy.

## Start here

- [Specification index](docs/specification-index.md)
- [Blueprint structure](docs/blueprint-structure.md)
- [Pilot plan](docs/pilot-plan.md)
- [To do: example inquiry letters](docs/todo.md)
- [Texas state profile](profiles/texas.md)
- [Quanah local example](examples/quanah.md) (illustration only)
- [Program model](docs/program-model.md)
- [Governance and accountability](docs/governance-and-accountability.md)
- [Participant rights and safety](docs/participant-rights-and-safety.md)
- [Safeguarding](docs/safeguarding.md)
- [Healthcare](docs/healthcare.md)
- [Infrastructure](docs/infrastructure.md)
- [Housing and family integration](docs/housing-and-family-integration.md)
- [Education and workforce development](docs/workforce-and-education.md)
- [Community and local partnerships](docs/community-and-local-partnerships.md)
- [Financial sustainability](docs/financial-sustainability.md)
- [Legal and regulatory requirements](docs/legal-and-regulatory.md)
- [Research and evaluation](docs/research-and-evaluation.md)
- [Failure and exit planning](docs/failure-and-exit-planning.md)
- [AI Framework compatibility](docs/ai-framework-compatibility.md)
- [Requirements](spec/requirements.md)
- [Traceability matrix](spec/traceability-matrix.md)
- [Evidence register](spec/evidence-register.md)
- [Assumptions and open questions](docs/assumptions-and-open-questions.md)
- [Decisions](docs/decisions.md)
- [Conflicts and gaps](spec/conflicts-and-gaps.md)

## Checking changes

Run both checkers from the repository root after editing. CI runs them on every pull request and on
pushes to `main`.

```bash
python3 scripts/check_spec.py
ai-spec-check --strict
```

`scripts/check_spec.py` needs only Python 3. It reports undefined IDs, evidence sections that do not
exist, and broken links. Both checkers also require every "Owner direction" requirement to name a
working position.

`ai-spec-check` comes from [AI Framework](https://github.com/ChrisJokinen/ai-framework) and reads
[`.ai-spec/checker.yaml`](.ai-spec/checker.yaml). It needs Python 3.10 or newer. Install the version
that CI uses, preferably in a virtual environment:

```bash
python3 -m pip install "git+https://github.com/ChrisJokinen/ai-framework@v0.10.0"
```

With `--strict`, warnings also fail the check unless `accepted_warnings` in the configuration lists
them with a reason. The accepted ones are four existing citations of section numbers that appear twice
in a source. A new citation of a repeated number fails the check. The
[evidence register](spec/evidence-register.md) lists the repeated numbers.

Passing means the records are consistent. It does not mean that a requirement is right or that its
evidence supports it.

## Source material

The original ChatGPT response documents remain in [`ideation/`](ideation/). Their inventory and
provenance are documented in [ideation/README.md](ideation/README.md).