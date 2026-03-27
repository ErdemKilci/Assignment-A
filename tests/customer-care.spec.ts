import { test, expect } from '@playwright/test';

test('should submit customer care form successfully', async ({ page }) => {
  // Step 1: Navigate to ParaBank homepage
  await page.goto('https://parabank.parasoft.com/parabank/index.htm');

  // Step 2: Navigate to the Customer Care page
  await page.goto('https://parabank.parasoft.com/parabank/contact.htm');

  // Step 3-6: Fill in the contact form
  await page.fill('#name', 'Test User');
  await page.fill('#email', 'testuser@example.com');
  await page.fill('#phone', '12345678');
  await page.fill('#message', 'This is a test message');

  // Step 7: Submit the form
  await page.click('input[value="Send to Customer Care"]');

  // Verify confirmation message
  await expect(page.locator('#rightPanel')).toContainText(
    'A Customer Care Representative will be contacting you'
  );
});
