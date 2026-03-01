import { test, expect } from '@playwright/test';

test('browser acceptance loads the local repo-owned page', async ({ page }) => {
  await page.goto('/');
  await expect(page.locator('#title')).toHaveText('Option B Acceptance Demo');
  await expect(page.locator('[data-phase="4"]')).toContainText('export and certification');
});
