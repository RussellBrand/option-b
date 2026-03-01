# PRD Questions 1

This document lists the highest-value questions that should be answered to turn the source concept into a useful product requirements document. Each question includes a recommendation where a default is plausible.

## 1. Product form and delivery model

1. Is Option B primarily a service with supporting software, a SaaS product with services, or a hybrid offer?
Recommendation: treat the MVP as a hybrid offer, with a service-led workflow backed by a lightweight software workspace and export system.

2. What is the product boundary for the MVP?
Recommendation: include document generation, requirements tracking, validation workflow, evidence capture, and export; exclude custom engineering services and full code hosting.

3. Who is the first paying customer segment for launch?
Recommendation: optimize first for accelerators and venture studios, with founder-direct sales as a secondary path.

## 2. User roles and permissions

1. Which roles must exist in the system at MVP?
Recommendation: founder/builder, reviewer, accelerator admin, and read-only external viewer.

2. Does one workspace support multiple founders, reviewers, and mentors, or is each engagement isolated?
Recommendation: each engagement should be isolated as a workspace, with optional multiple users inside it.

3. Can clients edit generated PRDs and requirements directly, or only through guided flows?
Recommendation: allow guided editing with version history; avoid unconstrained free-form editing for core validated artifacts.

## 3. Core workflow details

1. What exact inputs are required during intake?
Recommendation: problem, target user, desired outcome, constraints, existing artifacts, timeline, and risk-sensitive domains.

2. How structured should PRD creation be?
Recommendation: use a guided interview plus generated draft, then require human confirmation before approval.

3. What does "stack selection" mean in practice?
Recommendation: record a recommended stack, rationale, key tradeoffs, and disallowed alternatives for the engagement.

4. What are the minimum outputs of the "guardrails pack"?
Recommendation: coding conventions, repository structure, environment setup, API/data patterns, acceptance checklist, and definition of done.

5. How are client changes during vibe coding captured?
Recommendation: require decision log entries tied to requirement IDs and changed artifacts.

## 4. Validation and stamp rules

1. What minimum evidence is required before a reviewer can issue the Human Validated stamp?
Recommendation: approved PRD, mapped acceptance criteria, test evidence for critical flows, disclosed gaps, and version-specific review notes.

2. What is the exact validity period of the stamp?
Recommendation: default to 30 days or until a material product change, whichever comes first.

3. What qualifies as a "major change" that invalidates the stamp?
Recommendation: any change to user-facing scope, architecture, data handling, security-sensitive logic, or critical flows.

4. Does the stamp apply to code only, product behavior only, or the full documented package?
Recommendation: apply it to the reviewed product version plus its linked documentation and evidence packet.

5. Who is authorized to issue or revoke a stamp?
Recommendation: only trained internal reviewers, with revocation recorded in the audit log.

## 5. Traceability and evidence

1. What identifier scheme should be used for requirements, tests, decisions, and evidence?
Recommendation: use stable, human-readable IDs with project prefix and sequence numbers.

2. What evidence types must be supported at MVP?
Recommendation: manual review notes, test results, screenshots, links to code/tests, and exported reports.

3. How much traceability automation is required in the MVP?
Recommendation: partial automation is enough if the exported evidence packet is complete and auditable.

## 6. Outputs and export package

1. Which deliverables are required for every validated engagement?
Recommendation: PRD, architecture summary, requirements and acceptance criteria, validation report, evidence summary, README/runbook, Q&A prep, and certificate.

2. What export formats are required?
Recommendation: Markdown and PDF at minimum, with JSON or CSV only if needed for internal tooling.

3. Does the due-diligence packet need a standard structure?
Recommendation: yes; use a fixed template so reviewers and buyers can compare engagements consistently.

## 7. Commercial and operational constraints

1. What turnaround time is promised for the PRD sprint and for post-build validation?
Recommendation: define fixed target windows for each package tier before launch.

2. What reviewer effort is budgeted per engagement?
Recommendation: cap MVP review scope tightly and define escalation paths for out-of-scope findings.

3. How much customization is allowed per accelerator or founder?
Recommendation: keep core templates standardized and allow limited configurable sections only.

## 8. Risk, compliance, and legal framing

1. What disclaimer language is required around the Human Validated stamp?
Recommendation: explicitly exclude guarantees of security, scalability, bug-free operation, and investment quality.

2. Are there verticals or use cases that require extra validation steps?
Recommendation: yes; flag fintech, health, legal, identity, and regulated-data products as enhanced-review cases.

3. What data retention policy applies to uploaded artifacts and evidence?
Recommendation: define explicit retention periods and deletion rules before launch.

## 9. Success metrics

1. What metrics will determine whether Option B is working commercially and operationally?
Recommendation: track rework reduction, PRD-to-build change rate, review turnaround, acceptance coverage, repeat buyers, and mentor/investor confidence outcomes.

2. What is the minimum acceptable quality bar for MVP?
Recommendation: set thresholds for critical-flow coverage, artifact completeness, and reviewer sign-off before allowing a stamp.

## 10. Open product strategy choices

1. Should the system support multiple packaged tiers at MVP, or only one default offering?
Recommendation: support one default workflow operationally, while presenting tier differences commercially if needed.

2. Is "Mentor Mode Q&A prep" a document, an interactive feature, or a service session?
Recommendation: treat it as a generated briefing document first, with interactive support deferred.
