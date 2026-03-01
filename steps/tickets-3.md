# Tickets 3

Estimates use ideal engineering days for one experienced full-stack engineer with normal review overhead.

## Phase 1 Tickets

### T1 Create workspace model and status flow

- Epic: E1
- Estimate: 2 days
- Dependencies: none

### T2 Implement role assignment for MVP roles

- Epic: E1
- Estimate: 1 day
- Dependencies: T1

### T3 Build structured intake form and persistence

- Epic: E1
- Estimate: 3 days
- Dependencies: T1

### T4 Generate intake brief artifact

- Epic: E1
- Estimate: 2 days
- Dependencies: T3

### T5 Generate PRD draft from intake

- Epic: E2
- Estimate: 3 days
- Dependencies: T3

### T6 Add PRD revision and approval workflow

- Epic: E2
- Estimate: 2 days
- Dependencies: T5

## Phase 2 Tickets

### T7 Create requirement registry with stable IDs

- Epic: E2
- Estimate: 2 days
- Dependencies: T6

### T8 Add acceptance criteria linked to requirements

- Epic: E2
- Estimate: 2 days
- Dependencies: T7

### T9 Implement architecture decision record workflow

- Epic: E3
- Estimate: 2 days
- Dependencies: T6

### T10 Generate guardrails pack from approved scope

- Epic: E3
- Estimate: 3 days
- Dependencies: T8, T9

### T11 Add definition-of-done checklist

- Epic: E3
- Estimate: 1 day
- Dependencies: T10

## Phase 3 Tickets

### T12 Build change log entry model and UI

- Epic: E4
- Estimate: 2 days
- Dependencies: T6

### T13 Add scope deviation flags and reviewer alerts

- Epic: E4
- Estimate: 2 days
- Dependencies: T12

### T14 Implement validation findings workflow

- Epic: E5
- Estimate: 3 days
- Dependencies: T8

### T15 Create evidence library and attachment links

- Epic: E5
- Estimate: 3 days
- Dependencies: T14

### T16 Add critical-flow review and sign-off status

- Epic: E5
- Estimate: 2 days
- Dependencies: T14, T15

## Phase 4 Tickets

### T17 Implement traceability link model

- Epic: E6
- Estimate: 2 days
- Dependencies: T8, T15

### T18 Build defensibility packet export

- Epic: E6
- Estimate: 3 days
- Dependencies: T17, T16

### T19 Implement certificate issuance rules

- Epic: E6
- Estimate: 2 days
- Dependencies: T16, T17

### T20 Add certificate record with expiry and exclusions

- Epic: E6
- Estimate: 1 day
- Dependencies: T19

### T21 Final release hardening and acceptance test support

- Epic: cross-cutting
- Estimate: 3 days
- Dependencies: T18, T20
