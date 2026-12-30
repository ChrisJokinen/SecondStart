# AI Framework compatibility

## Scope

This document distinguishes current AI Framework capabilities from future proposals. SecondStart uses
one implemented framework tool, the provisional `ai-spec-check` command. It does not use any other
framework product.

AI Framework was reviewed as the repository in `ChrisJokinen/ai-framework`; OpenApprentice was
reviewed as an applied example and not modified. Statements about the validator, CLI, and tests
describe AI Framework v0.10.0 (commit `aea06de`), the version that SecondStart's CI installs.

## What AI Framework already supports

The current AI Framework repository provides:

- documentation of spec-driven development;
- a repository-local `.ai-spec` concept;
- stable, cited requirement and evidence concepts;
- documented discovery, question, specification, implementation, verification, and
  synchronization stages;
- visible human review gates;
- provisional JSON Schemas for document envelopes, knowledge records, verification results, and
  semantic change contracts;
- `ai-spec-check`, a local command that checks the structure of specification records, with
  executable tests;
- package and integration boundaries;
- local-first and vendor-neutral principles;
- a documented relationship to OpenApprentice.

Apart from `ai-spec-check`, these are architectural and documentation capabilities. The repository
README states that no runtime, repository analyzer, or agent integration is shipped yet.

SecondStart uses `ai-spec-check` only to check structure: IDs, references, field values, file
registration, citations of numbered sections, coverage, and links. Passing does not mean that a
requirement is right or that its evidence supports it. The tool and its configuration format are
provisional and may change.

The tool can also compare record versions. For projects that keep records in AI Framework's own
format, it can check approvals, read recorded check results, report the status of each criterion, and
apply gates that fail on chosen statuses. It does not run any checks itself. SecondStart keeps its
records in its own Markdown tables and uses none of these features.

AI Framework's record format is now 0.9. That version changes only knowledge records, so it does not
affect SecondStart's tables. The format of `.ai-spec/checker.yaml` has its own version, still 0.1.

## What AI Framework is missing

The current repository does not implement:

- a final `.ai-spec` standard;
- project bootstrapping or migration tooling (there is a written guide for upgrading and converting
  records, but no tool that rewrites them);
- repository analyzers;
- semantic change-impact analysis;
- traceability queries beyond the coverage report in `ai-spec-check`;
- verification execution;
- provider or source-control integrations;
- a complete lifecycle for rules, evidence, questions, conflicts, or execution state, although
  `ai-spec-check` covers parts of one, such as approvals and replaced records.

Beyond what `ai-spec-check` covers, adoption of the existing guidance therefore requires manual
project conventions and a toolchain selected or developed by a future change.

## What should remain SecondStart-specific

SecondStart should own:

- its vision and program charter;
- participant eligibility and safety rules;
- housing and family policies;
- workforce, education, and professional-reentry rules;
- financial and legal controls;
- governance and approval records;
- community agreements;
- evaluation methods and data protections;
- assumptions and open questions;
- source evidence and conflict registers;
- and any real-world decisions.

AI Framework should not encode Quanah-specific facts, criminal-law decisions, wage rates,
housing standards, healthcare policies, or economic estimates unless SecondStart independently
provides approved evidence.

## Candidate adoption pattern

SecondStart has a project-owned `.ai-spec/` folder that holds only `checker.yaml`, the
`ai-spec-check` configuration. After the specification and decision model stabilize, SecondStart
could extend it with stable rules, open questions, evidence, feature specifications,
traceability, and execution state. Canonical markdown documents should remain authoritative;
machine-readable indexes should link to them rather than copy full requirements.

The initial markdown and `spec/` files in this repository are sufficient for an independent
review. `ai-spec-check` reads them where they are, so the records have not moved into `.ai-spec/`.
The `.ai-spec` standard is not final, and this repository does not claim to follow a
framework-native layout.

## Impact on OpenApprentice

No framework change is required to complete the SecondStart specifications.

Possible future AI Framework enhancements could affect OpenApprentice if they alter shared
schemas, workflow terminology, validator behavior, or `.ai-spec` layout. OpenApprentice already
documents a repository-specific implementation, including a local validator and status vocabulary;
those conventions should not be treated as a framework standard until the framework implements
and publishes them.

Potential framework changes should preserve backward compatibility or provide a migration plan.
SecondStart should not be used as a reason to modify OpenApprentice or add its domain rules to
AI Framework.
