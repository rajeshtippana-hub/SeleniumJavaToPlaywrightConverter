import { chromium } from 'playwright';

(async () => {
  const browser = await chromium.launch();
  const context = await browser.newContext();
  const page = await context.newPage();

  // Set up ChromeDriver (Selenium 4.6+ auto-handles driver)
  await page.goto('https://example.com/login');

  // Locate fields
  const username = await page.locator('#username').waitFor({ state: 'visible' });
  const password = await page.locator('#password').waitFor({ state: 'visible' });
  const loginButton = await page.locator('#loginBtn').waitFor({ state: 'visible' });

  // Enter credentials
  await username.type('testuser');
  await password.type('password123');

  // Click login
  await loginButton.click();

  // Verify successful login (example: dashboard element)
  await page.waitForNavigation({ urlContains: 'dashboard' });
  console.log('Login successful!');

  // Close browser
  await browser.close();
})();