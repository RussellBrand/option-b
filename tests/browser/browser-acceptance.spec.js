import { test, expect } from '@playwright/test';

test('browser acceptance runs a real workflow in the browser UI', async ({ page }) => {
  await page.goto('/');
  await expect(page.locator('#title')).toHaveText('Option B Workspace');

  await page.getByLabel('Workspace name').fill('Browser Demo');
  await page.getByRole('button', { name: 'Create Workspace' }).click();
  await expect(page.locator('#workspace-status')).toContainText('workspace-created');

  await page.getByLabel('Problem').fill('Founders need a browser workflow');
  await page.getByLabel('Target user').fill('Founders');
  await page.getByLabel('Desired outcome').fill('A validated UI flow');
  await page.getByRole('button', { name: 'Capture Intake' }).click();
  await page.getByRole('button', { name: 'Generate PRD' }).click();
  await expect(page.locator('#prd-output')).toContainText('Founders need a browser workflow');

  await page.getByLabel('Reviewer').fill('qa@example.com');
  await page.getByRole('button', { name: 'Approve PRD' }).click();
  await expect(page.locator('#workspace-status')).toContainText('prd-approved');

  await page.getByLabel('Requirement title').fill('Critical flow review');
  await page.getByLabel('Requirement summary').fill('Critical flows need evidence');
  await page.getByRole('button', { name: 'Add Requirement' }).click();
  await expect(page.locator('#requirements')).toContainText('REQ-001');

  await page.getByLabel('Criterion statement').fill('Critical flow has evidence and sign-off');
  await page.getByLabel('Critical flow').check();
  await page.getByRole('button', { name: 'Add Acceptance Criterion' }).click();
  await expect(page.locator('#criteria')).toContainText('AC-001');

  await page.getByRole('button', { name: 'Add Validation Finding' }).click();
  await page.getByRole('button', { name: 'Add Evidence Item' }).click();
  await page.getByRole('button', { name: 'Sign Off Critical Flow' }).click();
  await page.getByRole('button', { name: 'Build Traceability' }).click();
  await page.getByRole('button', { name: 'Export Packet' }).click();
  await page.getByRole('button', { name: 'Issue Certificate' }).click();

  await expect(page.locator('#traceability')).toContainText('REQ-001');
  await expect(page.locator('#exports')).toContainText('defensibility-packet.md');
  await expect(page.locator('#certificate')).toContainText('CERT-001');
});
