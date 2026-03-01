# Tracker Import 4

This file provides a tracker-ready import table for the ticket set in `tickets-3.md`.

| Key | Summary | Type | Epic | Phase | Estimate Days | Depends On | Milestone |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| T1 | Create workspace model and status flow | Story | E1 | 1 | 2 |  | Phase 1 Complete |
| T2 | Implement role assignment for MVP roles | Story | E1 | 1 | 1 | T1 | Phase 1 Complete |
| T3 | Build structured intake form and persistence | Story | E1 | 1 | 3 | T1 | Phase 1 Complete |
| T4 | Generate intake brief artifact | Story | E1 | 1 | 2 | T3 | Phase 1 Complete |
| T5 | Generate PRD draft from intake | Story | E2 | 1 | 3 | T3 | Phase 1 Complete |
| T6 | Add PRD revision and approval workflow | Story | E2 | 1 | 2 | T5 | Phase 1 Complete |
| T7 | Create requirement registry with stable IDs | Story | E2 | 2 | 2 | T6 | Phase 2 Complete |
| T8 | Add acceptance criteria linked to requirements | Story | E2 | 2 | 2 | T7 | Phase 2 Complete |
| T9 | Implement architecture decision record workflow | Story | E3 | 2 | 2 | T6 | Phase 2 Complete |
| T10 | Generate guardrails pack from approved scope | Story | E3 | 2 | 3 | T8,T9 | Phase 2 Complete |
| T11 | Add definition-of-done checklist | Story | E3 | 2 | 1 | T10 | Phase 2 Complete |
| T12 | Build change log entry model and UI | Story | E4 | 3 | 2 | T6 | Phase 3 Complete |
| T13 | Add scope deviation flags and reviewer alerts | Story | E4 | 3 | 2 | T12 | Phase 3 Complete |
| T14 | Implement validation findings workflow | Story | E5 | 3 | 3 | T8 | Phase 3 Complete |
| T15 | Create evidence library and attachment links | Story | E5 | 3 | 3 | T14 | Phase 3 Complete |
| T16 | Add critical-flow review and sign-off status | Story | E5 | 3 | 2 | T14,T15 | Phase 3 Complete |
| T17 | Implement traceability link model | Story | E6 | 4 | 2 | T8,T15 | Phase 4 Complete |
| T18 | Build defensibility packet export | Story | E6 | 4 | 3 | T17,T16 | Phase 4 Complete |
| T19 | Implement certificate issuance rules | Story | E6 | 4 | 2 | T16,T17 | Phase 4 Complete |
| T20 | Add certificate record with expiry and exclusions | Story | E6 | 4 | 1 | T19 | Phase 4 Complete |
| T21 | Final release hardening and acceptance test support | Task | cross-cutting | 4 | 3 | T18,T20 | Phase 4 Complete |

## Suggested CSV Header

```text
Key,Summary,Type,Epic,Phase,Estimate Days,Depends On,Milestone
```
