# tasks
## [x] PRD questions

Read `original-description.md` and create `prd-questions-1.md` with a list of the questions we should get answers to in order to write a useful product description document.

Where plausible, include recommendations.

Also create `other-information-1.md` with a list of the information from `original-description.md` that would be incorporated into other documents including what other document they would be used in.


## [x] Best PRD Guesses

Read `original-description.md` and `prd-questions-1.md` and create `prd-attempt-1.md` with you best attempt to make a product description document clearly marking your assumptions.

## [x] Refine the PRD by answering the highest-impact open questions

If there are unanswered questions, presume that the user is accepting all of your recommendations.

Created `prd-decisions-2.md` and `prd-attempt-2.md`.

do not modify or delete any existing files other than tasks.md

all new files should end in `-2.md`


## [x] Convert the PRD into implementation epics and feature specs

Created `epics-and-feature-specs-2.md`.

do not modify or delete any existing files other than tasks.md

all new files should end in `-2.md`

## [x] Prioritize the epics into a release sequence.

Created `release-sequence-3.md`.

do not modify or delete any existing files other than tasks.md

all new files should end in `-3.md`

## [x] Turn the feature specs into tickets with estimates and dependencies.

Created `tickets-3.md`.

do not modify or delete any existing files other than tasks.md

all new files should end in `-3.md`



## [x] Convert the tickets into a tracker-ready import format.

Created `tracker-import-4.md`.

do not modify or delete any existing files other than tasks.md

all new files should end in `-4.md`

## [x] Add owners and milestone dates to the release plan.

Created `release-plan-4.md`.

do not modify or delete any existing files other than tasks.md

all new files should end in `-4.md`

## [x] steps

create `toc.md` that lists all the 
`*.md` files except `tasks.md` and explains there purpose

make a directory `./steps/`

move all the `*.md` files except `tasks.md` and `read-me-first.md` to `./steps/`

mark the files in `./steps/` and directory itself read-only.

Completed by creating `steps/`, moving the source and planning Markdown files there, and marking the directory and files read-only.

## [x] add trace-ability

following the trace-ability guide from 

`./steps/documentation-standard.md`

make a version of the requirements in `./docs/` with the appropriate markers.

Created `docs/requirements/product-requirements.md`, `docs/requirements/acceptance-criteria.md`, `docs/testing/traceability.md`, and `docs/generated/traceability-report.md`.


## [x] verify that we have the right numb or phase bellow

if it is incorrect, add this file to fix it.

Verified that the four phases below match `steps/release-sequence-3.md`; no correction file was needed.

## Phase 1: 

### [x] from `master` make a new branch `codex/phase-1`

### [x] during phase 1, update the `README.md` with assumptions, features, usage, and current limits

### [x] at the end of phase 1, write `acceptance-test-01.md`

### [x] implement phase 1 using red-green-blue TDD

### [x] apply fixes from `steps/fixing-acceptance-testing.md`
### [x] implement and execute `acceptance-test-01.md`

### [x] create or update the documents from `Summary Of Required Minimum Set` in `./steps/documentation-standard.md`

### [x] once phase 1 passes the acceptance test, merge into `master`, then merge into `prodtest` creating the branch if necessary

### [x] rerun all TDD tests and the acceptance test in `prodtest`

### [x] when phase 1 passes in `prodtest`, add a label to the commit `completed-phase-1`

## Phase 2: 

### [x] from `master` make a new branch `codex/phase-2`

### [x] during phase 2, update the `README.md` with assumptions, features, usage, and current limits

### [x] at the end of phase 2, write `acceptance-test-02.md`

### [x] implement phase 2 using red-green-blue TDD

### [x] implement and execute `acceptance-test-02.md`

### [x] create or update the documents from `Summary Of Required Minimum Set` in `./steps/documentation-standard.md`

### [x] once phase 2 passes the acceptance test, merge into `master`, then merge into `prodtest`

### [x] rerun all TDD tests and the acceptance test in `prodtest`

### [x] when phase 2 passes in `prodtest`, add a label to the commit `completed-phase-2`

## Phase 3: 

### [x] from `master` make a new branch `codex/phase-3`

### [x] during phase 3, update the `README.md` with assumptions, features, usage, and current limits

### [x] at the end of phase 3, write `acceptance-test-03.md`

### [x] implement phase 3 using red-green-blue TDD

### [x] implement and execute `acceptance-test-03.md`

### [x] create or update the documents from `Summary Of Required Minimum Set` in `./steps/documentation-standard.md`

### [x] once phase 3 passes the acceptance test, merge into `master`, then merge into `prodtest`

### [x] rerun all TDD tests and the acceptance test in `prodtest`

### [x] when phase 3 passes in `prodtest`, add a label to the commit `completed-phase-3`

## Phase 4: 

### [x] from `master` make a new branch `codex/phase-4`

### [x] during phase 4, update the `README.md` with assumptions, features, usage, and current limits

### [x] at the end of phase 4, write `acceptance-test-04.md`

### [x] implement phase 4 using red-green-blue TDD

### [x] implement and execute `acceptance-test-04.md`

### [x] create or update the documents from `Summary Of Required Minimum Set` in `./steps/documentation-standard.md`

### [x] once phase 4 passes the acceptance test, merge into `master`, then merge into `prodtest`

### [x] rerun all TDD tests and the acceptance test in `prodtest`

### [x] when phase 4 passes in `prodtest`, add a label to the commit `completed-phase-4`

### [x] make each next phase branch from `master`

## [x] resolve browser acceptance automation

Diagnose and fix the Playwright-based browser acceptance flow so acceptance tests can run in a real browser without hanging.


## [x] Remove Python bytecode and Playwright result artifacts from version control and add appropriate ignore rules.

## [x] add a real application UI so that  browser workflow can exercise product behavior rather than the acceptance demo page. 

Do not remove the CLI-first MVP.

Be sure both are tested.

Be sure both are documented in the README.md
