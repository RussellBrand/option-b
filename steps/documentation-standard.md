# Documentation Standard

## Purpose

This document defines the standard set of documents used across the organization.

The goals of the standard are:

- consistent documentation across all teams and projects
- clear leadership visibility into what each system does and how it works
- end-to-end traceability from requirement, feature request, or bug report to code, tests, test results, and deployment
- the smallest practical required set of documents

This is a single organization-wide standard. It applies to all projects and all stacks.

## Scope

This standard applies to:

- internal tools
- client projects
- SaaS products
- libraries
- infrastructure systems
- data systems
- mobile applications
- other software projects maintained by the organization

It applies across the stacks currently in use, including Python, TypeScript, JavaScript, shell scripting, Flask, FastAPI, Django, React, Vue, Vite, Express, Deno/Fresh, Postgres, MongoDB, Supabase, SQLite, MySQL, Azure, Deno Deploy, Railway, Vercel, and GitHub.

## Rule Language

- `Must` means required.
- `Should` means recommended unless there is a documented reason not to do it.
- `May` means optional.

If a required document does not apply to a project, the document should still exist and state `Not applicable` with a short explanation.

## Core Principles

- One standard across the organization.
- Project-level governance, traceability, approval, release-readiness, and executive-summary documentation must be uniform across stacks.
- Stack-specific differences are allowed only in implementation and operations details.
- Human-maintained documents should prefer Markdown.
- Generated documents must be kept separate from hand-maintained documents.
- A project becomes official only when its product requirements document is approved.
- The standard does not require separate documents for red, green, and blue TDD stages. Tests are the required workflow artifact; implementation and refactoring details remain in code and commit history.

## Repository Layout

Every project repository must use this layout:

```text
README.md
docs/
  requirements/
    product-requirements.md
    acceptance-criteria.md
  executive/
    executive-description.md
  architecture/
    architecture.md
    decisions/
  development/
    developer-guide.md
  testing/
    traceability.md
  operations/
    dev-ops-instructions.md
    deployment-runbook.md
    migration.md
    rollback.md
    environments.md
  user/
    user-instructions.md
    quick-start.md
    feature-guide.md
    faq.md
  integrations/
  generated/
    traceability-report.md
    test-runs/
    deployments/
```

Notes:

- `README.md` is the top-level entry point and must link to the required project documents.
- `docs/generated/` is for generated or machine-produced output.
- `docs/integrations/` is for project-specific tool, service, or platform documentation.
- `docs/architecture/decisions/` may contain one file per design decision when needed.

## Organization-Wide Documentation Repository

In addition to project-local docs, the organization should maintain a separate repository for:

- templates
- organization-wide standards
- usage guidelines
- stack-specific guidance
- tool-specific guidance

Suggested layout for the organization-wide documentation repository:

```text
README.md
standards/
  documentation-standard.md
  merge-strategy.md
templates/
  project/
  stack/
  tool/
stacks/
  python/
  typescript/
  javascript/
  shell/
tools/
  ci-cd/
  browser-automation/
  package-management/
  hosting/
```

## Naming Conventions

- Hand-maintained documents must use lowercase kebab-case file names.
- Required document names are fixed and should not vary by project.
- Directory names should also use lowercase kebab-case.
- Generated artifacts should use stable names where possible so tooling can validate them.

## File Formats

- Hand-maintained documents should be Markdown files with the `.md` extension.
- Generated human-readable reports should usually also be Markdown.
- Machine-readable generated artifacts may use formats such as JSON, CSV, JUnit XML, or similar when needed for tooling.

## Traceability Standard

Traceability must exist from:

- requirement
- feature request
- bug report

to:

- code change
- test case
- test run result
- deployment

### Traceability Identifier

Each requirement, feature request, and bug report must receive an identifier when it is accepted.

Suggested identifier format:

```text
<short-kebab-case-description>-<globally-unique-id>
```

Example:

```text
user-login-timeout-20260301-001
```

The exact globally unique suffix may be numeric, timestamp-based, UUID-derived, or provided by an external tracking system, but it must be stable and unique.

### Traceability Requirements

- Traceability must be both human-readable and machine-readable.
- Each accepted requirement, feature request, and bug report must be linked to the code changes that implement it.
- Each implemented change must be linked to one or more tests.
- Release readiness must include visibility to test run results and deployments.

## Required Project Documents

The following documents are required for every project.

### `README.md`

- Status: `Must`
- Owner: development team
- Approval: none required
- Purpose: entry point for the repository
- Minimum contents:
  - project name
  - short system description
  - links to required project documents
  - local development or usage entry points

### `docs/requirements/product-requirements.md`

- Status: `Must`
- Owner: project owner
- Approval: formal approval required
- Purpose: defines the project and makes the project official once approved
- Minimum contents:
  - problem statement
  - scope
  - goals
  - non-goals
  - stakeholders
  - major functional expectations
  - acceptance reference

### `docs/requirements/acceptance-criteria.md`

- Status: `Must`
- Owner: project owner
- Approval: formal approval required
- Purpose: defines what must be true for work to be accepted
- Minimum contents:
  - linked requirement, feature request, and bug identifiers
  - acceptance statements
  - out-of-scope clarifications where needed

### `docs/executive/executive-description.md`

- Status: `Must`
- Owner: development team
- Approval: none required
- Purpose: explains for leadership what the system does and how it works
- Minimum contents:
  - business purpose
  - major capabilities
  - high-level architecture
  - major dependencies
  - operational model
  - current state summary

### `docs/testing/traceability.md`

- Status: `Must`
- Owner: development team
- Approval: none required
- Purpose: describes the traceability model and where trace links are recorded
- Minimum contents:
  - identifier format
  - link rules
  - mapping approach from accepted work item to code, tests, test results, and deployments
  - location of generated traceability artifacts

### `docs/generated/traceability-report.md`

- Status: `Must`
- Owner: development team
- Approval: none required
- Purpose: human-readable release or current-state traceability output
- Minimum contents:
  - accepted work items
  - linked code changes
  - linked test cases
  - linked test run results
  - linked deployments

### `docs/user/user-instructions.md`

- Status: `Must`
- Owner: development team
- Approval: none required
- Purpose: explains how the intended user or consumer uses the system
- Minimum contents:
  - intended audience
  - access/start instructions
  - normal usage
  - known constraints
  - support or escalation pointer if relevant

If a project has no direct end-user interface, this file must say so and redirect to the applicable consumer, operator, or developer instructions.

### `docs/operations/dev-ops-instructions.md`

- Status: `Must`
- Owner: development team
- Approval: none required
- Purpose: operational instructions for running and supporting the system
- Minimum contents:
  - deployment model
  - required environments
  - configuration overview
  - migration and rollback references
  - operational responsibilities

If a project is not deployed, this file must say so and explain why the operational model is not applicable.

## Conditional Project Documents

The following documents exist when their trigger conditions apply.

### `docs/architecture/architecture.md`

- Status: `Should`
- Trigger: non-trivial system design, multiple services, important integrations, or non-obvious technical decisions
- Purpose: describes the system structure and major technical decisions

### `docs/architecture/decisions/*.md`

- Status: `May`
- Trigger: architecture decisions that need separate records
- Purpose: one file per significant decision

### `docs/development/developer-guide.md`

- Status: `Should`
- Trigger: more than one contributor, non-trivial setup, or project-specific development workflow
- Purpose: local setup, workflow, commands, and conventions not already covered by organization-wide stack guides

### `docs/operations/deployment-runbook.md`

- Status: `Should`
- Trigger: deployable services or applications
- Purpose: step-by-step deployment procedure

### `docs/operations/migration.md`

- Status: `Must` when migrations exist
- Trigger: schema, data, or configuration migrations
- Purpose: migration procedure, prerequisites, validation, fallback considerations

### `docs/operations/rollback.md`

- Status: `Must` when deployment rollback is possible or required
- Trigger: deployable services or applications
- Purpose: rollback steps and conditions

### `docs/operations/environments.md`

- Status: `Should`
- Trigger: multiple runtime environments
- Purpose: environment definitions and differences

### `docs/user/quick-start.md`

- Status: `Should`
- Trigger: user-facing product where rapid onboarding matters
- Purpose: shortest path to first successful use

### `docs/user/feature-guide.md`

- Status: `May`
- Trigger: complex product behavior or multiple major features
- Purpose: feature-level usage guidance

### `docs/user/faq.md`

- Status: `May`
- Trigger: recurring support questions
- Purpose: common issues and answers

### `docs/integrations/<name>.md`

- Status: `Must` when a project depends on a project-specific external system, service, or tool
- Trigger: external platform, hosted service, production-critical library, browser automation, custom CI/CD behavior, or database-specific operations
- Purpose: project-specific integration and operational notes

## Organization-Wide Stack Documents

The organization-wide documentation repository should contain these documents for each stack:

- `stack-overview.md`
- `project-layout.md`
- `local-development.md`
- `testing.md`
- `package-management.md`
- `deployment.md`
- `database.md` when the stack commonly includes persistence

These stack documents should define:

- standard project layout
- local development setup
- testing commands and frameworks
- package and dependency management
- deployment expectations
- database usage and migration patterns

Projects should link to these organization-wide documents and only create project-local overrides when the project differs from the standard.

## Tool-Specific Documents

Tool-specific documentation should exist in the organization-wide documentation repository when a tool category matters across multiple projects.

Current examples include:

- CI/CD
- testing frameworks
- browser automation
- package management
- hosting platforms

Project-local tool documents should exist only when a project has behavior that differs from the organization-wide guidance or when the tool is project-specific.

## Ownership And Approval

- Project owner owns requirements, bug reports, feature requests, and acceptance criteria.
- Development team owns all other project documentation.
- Product requirements and acceptance criteria require formal approval by the project owner.
- Other documents do not require formal approval unless a project chooses to add stricter controls.

## Pull Request Update Rules

The following updates must happen as part of a pull request when relevant:

- update traceability links or the traceability report for implemented work
- update acceptance criteria status when behavior changes
- update user instructions when user-visible behavior changes
- update dev-ops instructions when deployment, migration, configuration, or rollback behavior changes
- update architecture documentation when the design materially changes

## Release Readiness Requirements

A release is not documentation-ready unless the following exist and are current:

- `docs/generated/traceability-report.md`
- `docs/user/user-instructions.md`
- `docs/operations/dev-ops-instructions.md`
- `docs/requirements/product-requirements.md`
- `docs/executive/executive-description.md`

When applicable, release readiness must also include:

- migration instructions
- rollback instructions
- relevant integration documents

## Incident, Postmortem, And Decommissioning Documents

- Incident and postmortem documents are not currently mandatory under this standard.
- Migration documentation is required when migration work exists.
- Decommissioning documents may be added when needed but are not currently mandatory.

## Missing Or Stale Documents

When a required document is missing or stale:

- the project owner must be alerted
- the issue should be treated as a gap against the project standard

## Legacy Projects

This standard defines the desired future state.

- New projects must follow it.
- Legacy projects are not required to meet the full standard immediately.
- Legacy projects should adopt the standard incrementally when touched or when brought under active modernization.

## Validation And Automation

Document names and locations should be chosen to support automated validation.

The organization should add tooling over time to validate:

- required file presence
- required directory layout
- traceability report generation
- consistency between accepted work items and linked code/tests/deployments

## Summary Of Required Minimum Set

Every project must have, at minimum:

- `README.md`
- `docs/requirements/product-requirements.md`
- `docs/requirements/acceptance-criteria.md`
- `docs/executive/executive-description.md`
- `docs/testing/traceability.md`
- `docs/generated/traceability-report.md`
- `docs/user/user-instructions.md`
- `docs/operations/dev-ops-instructions.md`

That is the smallest practical mandatory set for this organization.

