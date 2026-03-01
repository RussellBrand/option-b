# Product Requirements

## Document Status

- Status: Draft
- Source PRD: `steps/prd-attempt-2.md`
- Traceability prefix: `REQ`

## Problem Statement

Early-stage founders often build before scope, architecture, and acceptance expectations are defined. This creates rework and reduces trust in the resulting product during mentorship and due diligence.

## Scope

The MVP covers a service-led workspace for intake, PRD generation, requirements capture, guardrails, build change logging, validation review, evidence linking, export, and version-specific certificate issuance.

## Goals

- `REQ-001` Create an isolated workspace per engagement with role-based access.
- `REQ-002` Generate and approve a PRD from structured intake inputs.
- `REQ-003` Capture requirements and acceptance criteria with stable identifiers.
- `REQ-004` Record architecture and stack decisions with rationale and tradeoffs.
- `REQ-005` Generate a guardrails pack that constrains implementation.
- `REQ-006` Capture implementation changes and material deviations.
- `REQ-007` Support human validation with findings and evidence.
- `REQ-008` Maintain traceability from requirements to validation outputs.
- `REQ-009` Export a defensibility packet for outside review.
- `REQ-010` Issue a version-specific certificate only when thresholds are met.

## Non-Goals

- deep penetration testing
- full compliance certification
- full CI or source-control hosting
- guarantees of bug-free, secure, scalable, or investment-worthy outcomes

## Stakeholders

- accelerators and venture studios
- non-technical founders
- reviewers
- mentors and investors

## Major Functional Expectations

- `REQ-001` through `REQ-003` define the planning baseline.
- `REQ-004` and `REQ-005` define technical direction and build constraints.
- `REQ-006` and `REQ-007` govern the validation workflow.
- `REQ-008` through `REQ-010` govern defensibility and certification outputs.

## Acceptance Reference

Acceptance criteria are defined in `docs/requirements/acceptance-criteria.md` using linked `REQ-*` identifiers.
