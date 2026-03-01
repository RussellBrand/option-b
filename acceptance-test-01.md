# Acceptance Test 01

## Purpose

Verify the Phase 1 foundation workflow from workspace creation through PRD approval.

## Command

```bash
python3 -m unittest tests.test_acceptance_phase01
```

## Expected Result

- the CLI creates a workspace
- intake data is stored successfully
- a PRD draft is generated from intake
- the PRD can be approved by a reviewer

## Execution Note

This acceptance flow is automated by `tests/test_acceptance_phase01.py`.
