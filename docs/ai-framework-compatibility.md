# AI Framework compatibility

## Scope

This document distinguishes current AI Framework capabilities from future proposals. It does not
claim that SecondStart can yet use an implemented framework product.

AI Framework was reviewed as the repository in `ChrisJokinen/ai-framework`; OpenApprentice was
reviewed as an applied example and not modified.

## What AI Framework already supports

The current AI Framework repository provides:

- documentation of spec-driven development;
- a repository-local `.ai-spec` concept;
- stable, cited requirement and evidence concepts;
- documented discovery, question, specification, implementation, verification, and
  synchronization stages;
- visible human review gates;
- provisional JSON Schemas for document envelopes, knowledge records, and semantic change
  contracts;
- package and integration boundaries;
- local-first and vendor-neutral principles;
- a documented relationship to OpenApprentice.

These are architectural and documentation capabilities. The repository README explicitly states
that no runtime, CLI, repository analyzer, validator, agent integration, or executable test suite
is currently shipped.

## What AI Framework is missing

The current repository does not implement:

- a final `.ai-spec` standard;
- project bootstrapping or migration tooling;
- a structural validator or CI gate;
- repository analyzers;
- semantic change-impact analysis;
- traceability queries;
- verification execution and reporting;
- provider or source-control integrations;
- an implemented rule, evidence, question, conflict, or execution state lifecycle.

Adoption of the existing guidance therefore requires manual project conventions and a toolchain
selected or developed by a future change.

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

After the specification and decision model stabilize, SecondStart could add a project-owned
`.ai-spec/` containing stable rules, open questions, evidence, feature specifications,
traceability, and execution state. Canonical markdown documents should remain authoritative;
machine-readable indexes should link to them rather than copy full requirements.

The initial markdown and `spec/` files in this repository are sufficient for an independent
review, but they do not currently establish a framework-native `.ai-spec` layout.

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
