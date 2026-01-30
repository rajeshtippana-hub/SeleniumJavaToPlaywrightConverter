# SOP: Selenium to Playwright Conversion logic

## Goal
Convert Java Selenium code (often utilizing TestNG) into idiomatic TypeScript Playwright code.

## 1. Import Mapping
| Java Selenium | Playwright TS |
| :--- | :--- |
| `import org.openqa.selenium.WebDriver;` | `import { test, expect, Page } from '@playwright/test';` |
| `import org.openqa.selenium.By;` | (Not needed, use locators) |
| `import org.testng.annotations.Test;` | `test('...', async ({ page }) => { ... })` |

## 2. Driver & Navigation
- **Driver Initialization**:
    - Java: `WebDriver driver = new ChromeDriver();`
    - Playwright: Handled by test fixture `test('name', async ({ page }) => {})`.
- **Navigation**:
    - Java: `driver.get("url");`
    - Playwright: `await page.goto('url');`

## 3. Element Interaction (Locators)
Playwright recommends user-facing locators.

| Java Strategy | Playwright Strategy | Example |
| :--- | :--- | :--- |
| `By.id("foo")` | `page.locator('#foo')` | `await page.locator('#foo').click();` |
| `By.xpath("//div[@id='foo']")` | `page.locator('xpath=//div[@id="foo"]')` | (Better: `page.getBy...`) |
| `By.cssSelector(".bar")` | `page.locator('.bar')` | |
| **Best Practice** | **Semantic Locators** | `page.getByRole('button', { name: 'Submit' })` |

## 4. Actions
All Playwright actions are async and auto-waiting.

- `element.click()` -> `await locator.click()`
- `element.sendKeys("text")` -> `await locator.fill("text")`
- `element.getText()` -> `await locator.textContent()`

## 5. Assertions (TestNG -> Playwright)
| TestNG | Playwright |
| :--- | :--- |
| `Assert.assertEquals(actual, expected)` | `expect(actual).toBe(expected)` |
| `Assert.assertTrue(condition)` | `expect(condition).toBeTruthy()` |
| **Web Assertions** | **Web Assertions** |
| `driver.findElement(...).isDisplayed()` | `await expect(locator).toBeVisible()` |

## 6. Page Object Model (POM) Structure
If the input is a Class with fields as Locators, convert to a Class exporting a PO.
- Java: `private By submitBtn = By.id("submit");`
- Playwright:
```typescript
export class LoginPage {
  readonly page: Page;
  readonly submitBtn: Locator;

  constructor(page: Page) {
    this.page = page;
    this.submitBtn = page.locator('#submit');
  }
}
```

## 7. Edge Case Handling
- **Waits**: Remove `Thread.sleep` or explicit `WebDriverWait` if waiting for visibility. Playwright auto-waits.
- **Alerts**: Handle with `page.on('dialog', ...)` listeners.
