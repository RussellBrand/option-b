# PRD Decisions 2

This document answers the highest-impact open questions from `prd-attempt-1.md` using the recommendations as accepted defaults.

## Product model

- Option B is a hybrid product-plus-service offer.
- The MVP is service-led and reviewer-driven rather than self-serve.
- The core software surface is a workspace for producing, linking, reviewing, and exporting validation artifacts.

## Customer and packaging

- Primary launch customer: accelerators and venture studios.
- Secondary customer: non-technical founders buying direct.
- Operationally, the MVP should run one standard workflow with light tier variation.
- Commercial packages:
  - Starter: intake, PRD, stack decision, guardrails
  - Validated: Starter plus review, defensibility packet, certificate
  - Validated Plus: Validated plus one revalidation and mentor prep support

## Workspace and roles

- One engagement equals one workspace.
- A workspace can contain multiple users.
- MVP roles:
  - reviewer-admin
  - founder-builder
  - accelerator-admin
  - external-viewer

## Editing model

- Core artifacts are created through guided flows.
- Users may edit generated content, but the system must preserve version history.
- Approved artifacts are read-only until a new revision is opened.

## Intake requirements

The intake flow must capture:

- problem statement
- target user
- desired outcome
- business constraints
- technical constraints
- regulated or sensitive data risk
- existing artifacts
- timeline
- success definition

## Stack decision rules

Each engagement must store:

- recommended stack
- architecture summary
- rationale
- tradeoffs
- known risks
- disallowed or discouraged alternatives where relevant

## Guardrails pack minimum contents

- repository structure guidance
- coding conventions
- environment setup
- API and data patterns
- acceptance checklist
- definition of done
- change log expectations

## Change logging rules

- Client changes must be logged against requirement or feature IDs where possible.
- Each log entry must record change summary, reason, impacted artifacts, and date.
- Material deviations from approved scope must be flagged for reviewer attention.

## Validation threshold

The Human Validated stamp may be issued only when all of the following are true:

- PRD revision is approved
- validated feature scope is listed
- all critical flows have acceptance criteria
- all critical flows have linked evidence
- known gaps and risks are disclosed
- reviewed version identifier is recorded
- reviewer sign-off is recorded

## Stamp validity

- Default validity: 30 days from issuance.
- The stamp becomes invalid earlier if a major change is made.
- Major change means any change to scope, architecture, sensitive data handling, auth, payments, or any critical user flow.

## Evidence model

Required MVP evidence types:

- reviewer notes
- linked tests or manual test cases
- test results or execution notes
- screenshots or exported proof artifacts
- version reference for the reviewed build

## Export package

Every validated engagement must export:

- PRD
- architecture summary
- requirements and acceptance criteria
- validation report
- evidence summary
- README and runbook
- mentor Q&A brief
- certificate record

Preferred export formats:

- Markdown for hand-maintained artifacts
- PDF for investor or mentor sharing

## Risk and legal framing

- The certificate must explicitly exclude bug-free, secure, scalable, and investment-worthiness claims.
- Regulated or high-risk domains must be flagged for enhanced review and may be declared partially out of MVP scope.

## Data retention

- Evidence and generated artifacts should be retained for 12 months by default.
- Certificate records should be retained longer for audit history.
- Workspace owners must be able to request archive or deletion subject to retention policy.
