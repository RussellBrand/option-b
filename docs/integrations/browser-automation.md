# Browser Automation

## Purpose

This project uses repo-owned Playwright for browser acceptance verification.

## Commands

```bash
npm install
npm run test:browser
npm run test:acceptance
```

## Notes

- the test target is `web/index.html`, which now exercises the real workflow UI rather than a static demo page
- the local server is configured in `playwright.config.mjs`
- this avoids reliance on external wrapper scripts that may hang in the current environment
