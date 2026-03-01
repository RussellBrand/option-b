# Fixing Acceptance Testing

This document explains how the browser acceptance path was fixed in this repository after the original Playwright wrapper flow hung.

## Problem Summary

The original browser automation attempt used the local Codex Playwright wrapper script:

- `~/.codex/skills/playwright/scripts/playwright_cli.sh`

That path consistently hung in this environment, including simple commands such as:

- `playwright_cli.sh --help`
- `playwright_cli.sh open ...`
- `playwright_cli.sh snapshot`

The result was that browser acceptance could not be treated as reliable automation.

## What Actually Worked

The reliable path was to stop depending on the wrapper and make browser acceptance a normal repo-owned Playwright setup.

The working pieces are:

- local dependency in `package.json`: `@playwright/test`
- repo config: `playwright.config.mjs`
- repo browser spec: `tests/browser-acceptance.spec.js`
- repo scripts:
  - `npm run test:browser`
  - `npm run test:acceptance`

## Key Fixes

### 1. Install Playwright locally

Use a local dependency instead of relying on transient `npx` package execution for test imports:

```bash
npm install -D @playwright/test
```

Why:

- `npx playwright test` could start the runner, but the test file could not import `@playwright/test` or `playwright` reliably without a local package.

### 2. Use a repo-local Playwright config

The repo now uses [playwright.config.mjs](/Users/reallyrussell/xall/programming/chris-prds/option-a/playwright.config.mjs).

Important parts:

- starts a local static server with `python3 -m http.server 4174`
- uses `http://127.0.0.1:4174` as the base URL
- writes artifacts under `output/playwright/test-results`

### 3. Point Playwright at an existing browser binary

After installing `@playwright/test`, Playwright expected a newer cached Chromium revision than the machine currently had.

The practical fix was to set `launchOptions.executablePath` in `playwright.config.mjs` to an already installed Chromium binary:

```text
$HOME/Library/Caches/ms-playwright/chromium-1187/chrome-mac/Chromium.app/Contents/MacOS/Chromium
```

The config also supports override via:

```text
PLAYWRIGHT_BROWSER_PATH
```

If the browser cache path differs on another machine, either:

1. update `PLAYWRIGHT_BROWSER_PATH`, or
2. run `npx playwright install`

### 4. Use the repo-owned browser spec

The browser acceptance flow is implemented in:

- [browser-acceptance.spec.js](/Users/reallyrussell/xall/programming/chris-prds/option-a/tests/browser-acceptance.spec.js)

This spec walks the real app through:

- project creation
- source material creation
- interview save
- PRD generation and confirmation
- requirement creation
- test generation
- validation update
- evidence attachment
- export verification
- mentor-mode session
- deletion controls

### 5. Run the right commands

Browser-only:

```bash
npm run test:browser
```

Full acceptance stack:

```bash
npm run test:acceptance
```

## Failure Modes And Fast Fixes

### Wrapper hangs

Symptom:

- `playwright_cli.sh` commands never return useful output

Fix:

- do not debug the wrapper first
- switch immediately to repo-owned Playwright Test

### Spec cannot import Playwright

Symptom:

- `Cannot find package '@playwright/test'`
- `Cannot find package 'playwright'`

Fix:

- install local dependency:

```bash
npm install -D @playwright/test
```

### Browser executable missing

Symptom:

- Playwright says the browser executable does not exist

Fix options:

1. point config to an existing cached browser using `PLAYWRIGHT_BROWSER_PATH`
2. or install browsers:

```bash
npx playwright install
```

### Web server cannot bind in sandbox

Symptom:

- Playwright web server fails with a bind or permission error

Fix:

- rerun browser acceptance with the command allowed outside sandbox

In this workspace, `npm run test:browser` and `npm run test:acceptance` were used with escalation when needed.

### Browser spec fails on selectors

Symptom:

- browser launches, but expectations fail on the wrong element

Fix:

- treat this as a real test bug, not an environment issue
- tighten the selector to the intended element

Example from this repo:

- changed the project assertion from a broad text locator to `#project-name-display`

## Minimal Recovery Checklist

If another person needs to recover this quickly, use this order:

1. Verify `npx playwright test --help` works.
2. Install local Playwright test dependency:
   `npm install -D @playwright/test`
3. Confirm `playwright.config.mjs` exists and starts a local server.
4. Confirm the Chromium executable path in the config is valid, or set `PLAYWRIGHT_BROWSER_PATH`.
5. Run:
   `npm run test:browser`
6. If that passes, run:
   `npm run test:acceptance`
7. If the browser suite runs but fails assertions, fix selectors or workflow assumptions in `tests/browser-acceptance.spec.js`.

## Files Involved

- [package.json](/Users/reallyrussell/xall/programming/chris-prds/option-a/package.json)
- [package-lock.json](/Users/reallyrussell/xall/programming/chris-prds/option-a/package-lock.json)
- [playwright.config.mjs](/Users/reallyrussell/xall/programming/chris-prds/option-a/playwright.config.mjs)
- [browser-acceptance.spec.js](/Users/reallyrussell/xall/programming/chris-prds/option-a/tests/browser-acceptance.spec.js)
- [README.md](/Users/reallyrussell/xall/programming/chris-prds/option-a/README.md)
- [dev-ops-instructions.md](/Users/reallyrussell/xall/programming/chris-prds/option-a/docs/operations/dev-ops-instructions.md)
