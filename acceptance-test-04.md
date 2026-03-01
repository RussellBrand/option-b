# Acceptance Test 04

## Purpose

Verify traceability, export, and certificate issuance after validation is complete.

## Command

```bash
python3 -m unittest tests.test_acceptance_phase04
```

## Expected Result

- traceability links are generated
- a defensibility packet is exported
- a certificate is issued only after evidence and sign-off exist
