import { test, expect } from '@playwright/test';

// --- CHANGE THESE TO YOUR OWN CREDENTIALS ---
const USERNAME = 'erdemk';
const PASSWORD = 'Scve8f@BdKwY6';

test.describe('ParaBank Test Suite', () => {

  // 2.7 - BeforeEach: Login before every test
  test.beforeEach(async ({ page }) => {
    await page.goto('https://parabank.parasoft.com/parabank/index.htm');
    await page.locator('input[name="username"]').fill(USERNAME);
    await page.locator('input[name="password"]').fill(PASSWORD);
    await page.locator('input[value="Log In"]').click();
    // Wait for login to complete - check for the logout link which confirms we are logged in
    await expect(page.locator('a[href="logout.htm"]')).toBeVisible({ timeout: 15000 });
  });

  // 2.8 - AfterEach: Logout after every test
  test.afterEach(async ({ page }) => {
    await page.locator('a[href="logout.htm"]').click();
    await expect(page.locator('input[name="username"]')).toBeVisible({ timeout: 10000 });
  });

  // 2.5 - Test Case 1: Account Overview
  test('should display account overview', async ({ page }) => {
    await page.click('a[href="overview.htm"]');
    await expect(page.locator('#accountTable')).toBeVisible({ timeout: 10000 });
  });

  // 2.6 - Test Case 2: Transfer Funds
  test('should transfer funds between accounts', async ({ page }) => {
    await page.click('a[href="transfer.htm"]');
    await page.fill('#amount', '100');
    // Wait for account dropdowns to load
    await page.locator('#fromAccountId').waitFor({ timeout: 10000 });
    await page.click('input[value="Transfer"]');
    await expect(page.locator('#rightPanel')).toContainText(
      'has been transferred', { timeout: 10000 }
    );
  });

  // 2.9 - Test Case 3: Open New Account
  test('should open a new savings account', async ({ page }) => {
    await page.click('a[href="openaccount.htm"]');
    await page.selectOption('#type', 'SAVINGS');
    // Wait for the form to fully load
    await page.locator('#fromAccountId').waitFor({ timeout: 10000 });
    await page.click('input[value="Open New Account"]');
    await expect(page.locator('#rightPanel')).toContainText(
      'Congratulations, your account is now open', { timeout: 10000 }
    );
  });

});
