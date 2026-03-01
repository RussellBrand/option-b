# Option B

Option B is a service-led validation workspace for defining a product before implementation and producing reviewable artifacts after the build.

## Assumptions

- the MVP is operated by an internal reviewer
- one workspace represents one engagement
- the initial implementation uses local filesystem storage
- the CLI remains the system-of-record workflow
- the browser UI is a local workflow surface for acceptance and demo usage

## Features

- create workspaces with role assignments
- capture structured intake
- generate PRD drafts from intake
- approve PRDs for later planning phases
- create requirements and linked acceptance criteria
- record architecture decisions
- generate guardrails packs
- record change logs
- record validation findings and evidence
- sign off critical flows
- generate traceability links
- export defensibility packets
- issue version-specific certificates
- complete the full workflow in a browser UI

## Usage

Create a workspace:

```bash
python3 -m option_b.cli create-workspace --name "Demo" --roles reviewer-admin founder-builder
```

Capture intake:

```bash
python3 -m option_b.cli capture-intake --workspace-id demo --problem "Problem" --target-user "Founder" --desired-outcome "Approved PRD"
```

Generate and approve a PRD:

```bash
python3 -m option_b.cli generate-prd --workspace-id demo
python3 -m option_b.cli approve-prd --workspace-id demo --reviewer reviewer@example.com
```

Browser UI:

```bash
python3 -m http.server 4174 --directory web
```

Then open `http://127.0.0.1:4174`.

## Current Limits

- no browser interface yet
- no persistent database yet
- browser UI is local-only and client-side
- browser state is not yet synchronized with CLI workspace files

## Documentation

- [Product Requirements](/Users/reallyrussell/xall/programming/chris-prds/option-b/docs/requirements/product-requirements.md)
- [Acceptance Criteria](/Users/reallyrussell/xall/programming/chris-prds/option-b/docs/requirements/acceptance-criteria.md)
- [Executive Description](/Users/reallyrussell/xall/programming/chris-prds/option-b/docs/executive/executive-description.md)
- [Traceability](/Users/reallyrussell/xall/programming/chris-prds/option-b/docs/testing/traceability.md)
- [User Instructions](/Users/reallyrussell/xall/programming/chris-prds/option-b/docs/user/user-instructions.md)
- [Operations](/Users/reallyrussell/xall/programming/chris-prds/option-b/docs/operations/dev-ops-instructions.md)
