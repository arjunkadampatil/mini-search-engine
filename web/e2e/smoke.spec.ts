import { expect, test, type Page } from '@playwright/test';

// Runs against the production build (vite preview) and the real API serving an index (the sample one in CI).

function watchErrors(page: Page) {
  const errors: string[] = [];
  page.on('pageerror', (e) => errors.push(`pageerror: ${e.message}`));
  page.on('console', (m) => m.type() === 'error' && errors.push(`console: ${m.text()}`));
  return errors;
}

async function noHorizontalOverflow(page: Page) {
  const width = await page.evaluate(() => document.documentElement.scrollWidth);
  expect(width, 'page is wider than the screen').toBeLessThanOrEqual(page.viewportSize()!.width);
}

async function total(page: Page, q: string) {
  await page.goto(`/search?q=${encodeURIComponent(q)}`);
  const stats = page.getByTestId('result-stats');
  await expect(stats).toBeVisible();
  const text = (await stats.textContent()) ?? '';
  return text.startsWith('No results') ? 0 : Number(text.match(/About ([\d,]+)/)![1].replace(/,/g, ''));
}

test('every page loads without errors', async ({ page }) => {
  const errors = watchErrors(page);
  for (const [path, heading] of [
    ['/', /MiniSearch/],
    ['/search?q=algorithm', /Results for algorithm/],
    ['/doc/0', /./],
    ['/stats', /Index statistics/],
    ['/about', /How it works/],
    ['/no-such-page', /Page not found/],
  ] as const) {
    await page.goto(path);
    await expect(page.getByRole('heading', { level: 1 }).first()).toHaveText(heading);
    if (path === '/stats') await expect(page.getByTestId('stat').first()).toBeVisible();
    if (path.startsWith('/doc')) await expect(page.getByTestId('doc-text')).not.toBeEmpty();
    await noHorizontalOverflow(page);
  }
  expect(errors).toEqual([]);
});

test('search from the home page with autocomplete', async ({ page }) => {
  const errors = watchErrors(page);
  await page.goto('/');
  const box = page.getByRole('combobox', { name: 'Search' });
  await box.fill('algori');
  const option = page.getByRole('option').first();
  await expect(option).toHaveText(/^algori/);
  await box.press('ArrowDown');
  await box.press('Enter');
  await expect(page).toHaveURL(/\/search\?q=algori\w+/);
  const results = page.getByTestId('result');
  await expect(results.first()).toBeVisible();
  expect(await results.count()).toBeGreaterThan(1);
  await expect(page.getByTestId('snippet').first().locator('mark').first()).toBeVisible();
  await expect(page.getByTestId('result-stats')).toHaveText(/\(\d+(\.\d)? ms\)/);
  await noHorizontalOverflow(page);
  expect(errors).toEqual([]);
});

test('phrase and boolean queries narrow the results', async ({ page }) => {
  const errors = watchErrors(page);
  const words = await total(page, 'binary search');
  const phrase = await total(page, '"binary search"');
  expect(phrase).toBeGreaterThan(0);
  expect(phrase).toBeLessThan(words);
  await expect(page.getByTestId('snippet').first().locator('mark')).toContainText([/binary/i, /search/i]);

  const algorithm = await total(page, 'algorithm');
  const without = await total(page, 'algorithm -sorting');
  const both = await total(page, 'algorithm AND sorting');
  const either = await total(page, 'sorting OR hashing');
  expect(without).toBeGreaterThan(0);
  expect(without + both).toBe(algorithm);
  expect(either).toBeGreaterThanOrEqual(both);
  expect(errors).toEqual([]);
});

test('ranking switch, spelling correction, pagination and the indexed text', async ({ page }) => {
  const errors = watchErrors(page);
  await page.goto('/search?q=algoritm');
  const fix = page.getByTestId('did-you-mean').getByRole('link');
  await expect(fix).toHaveText('algorithm');
  await fix.click();
  await expect(page).toHaveURL('/search?q=algorithm');

  await page.getByText('TF-IDF', { exact: true }).click();
  await expect(page).toHaveURL('/search?q=algorithm&mode=tfidf');
  await expect(page.getByRole('radio', { name: 'TF-IDF' })).toBeChecked();
  await expect(page.getByTestId('result').first()).toBeVisible();

  await page.getByRole('link', { name: 'Page 2' }).click();
  await expect(page).toHaveURL('/search?q=algorithm&mode=tfidf&page=2');
  await expect(page.getByTestId('result-stats')).toHaveText(/^Page 2 of about/);

  await page.getByRole('link', { name: 'Indexed text' }).first().click();
  await expect(page.getByTestId('doc-text')).not.toBeEmpty();
  await expect(page.getByRole('link', { name: /Back to results for/ })).toBeVisible();
  expect(errors).toEqual([]);
});

test('dark mode persists across pages', async ({ page }) => {
  await page.goto('/about');
  await page.getByRole('button', { name: 'Switch to dark mode' }).click();
  await page.goto('/stats');
  await expect(page.locator('html')).toHaveClass(/dark/);
});
