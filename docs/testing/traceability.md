# Traceability

## Identifier Format

- Requirements use `REQ-###`.
- Acceptance criteria use `AC-###`.
- Epics use `E#`.
- Features use `F#.#`.
- Tickets use `T#`.

## Link Rules

- Every accepted requirement must map to one or more acceptance criteria.
- Every acceptance criterion should map to one or more tickets or validation artifacts.
- Every validation outcome should reference the requirement and acceptance criterion it covers.
- Every certificate record must reference the reviewed version and covered requirement set.

## Mapping Approach

| Work Item | Planned Implementation Link | Planned Validation Link |
| --- | --- | --- |
| `REQ-001` | `T1`, `T2` | `AC-001` |
| `REQ-002` | `T3`, `T4`, `T5`, `T6` | `AC-002` |
| `REQ-003` | `T7`, `T8` | `AC-003` |
| `REQ-004` | `T9` | `AC-004` |
| `REQ-005` | `T10`, `T11` | `AC-005` |
| `REQ-006` | `T12`, `T13` | `AC-006` |
| `REQ-007` | `T14`, `T15`, `T16` | `AC-007` |
| `REQ-008` | `T17` | `AC-008` |
| `REQ-009` | `T18` | `AC-009` |
| `REQ-010` | `T19`, `T20` | `AC-010`, `AC-011` |

## Generated Artifact Location

- Human-readable report: `docs/generated/traceability-report.md`
- Planned implementation backlog: `steps/tickets-3.md`
- Planned release mapping: `steps/release-sequence-3.md`
