# User Instructions

## Intended Audience

Internal reviewers and builders operating the current CLI-based MVP.

## Access Or Start Instructions

Run commands with `python3 -m option_b.cli`.

For the browser UI, run `python3 -m http.server 4174 --directory web` and open `http://127.0.0.1:4174`.

## Normal Usage

1. Create a workspace.
2. Capture intake.
3. Generate and approve the PRD.
4. Add requirements and acceptance criteria.
5. Record validation activity.
6. Build traceability, export the packet, and issue the certificate.

## Known Constraints

- local filesystem storage only
- no browser interface
- no multi-user access control enforcement yet
- browser UI is local and client-side only
- CLI and browser state are not yet synchronized

## Support

Escalate implementation issues to the development team maintaining this repository.
