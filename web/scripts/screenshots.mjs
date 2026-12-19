// Captures README screenshots from the running preview (npm run preview, with the API on :8000).
import { chromium } from '@playwright/test';

const BASE = process.env.BASE_URL ?? 'http://localhost:4177';
const OUT = process.argv[2] ?? '../docs';
const SHOTS = [
  ['home', '/', 'light', 1280],
  ['results', '/search?q=binary+search+tree', 'light', 1280],
  ['results-dark', '/search?q=%22dynamic+programming%22+-graph', 'dark', 1280],
  ['did-you-mean', '/search?q=dijkstra+algoritm&mode=bm25', 'light', 1280],
  ['stats', '/stats', 'light', 1280],
  ['about', '/about', 'dark', 1280],
  ['mobile', '/search?q=hash+table', 'light', 360],
];

const browser = await chromium.launch({ channel: 'chrome' });
for (const [name, path, theme, width] of SHOTS) {
  const page = await browser.newPage({ viewport: { width, height: width < 500 ? 780 : 860 }, deviceScaleFactor: width < 500 ? 2 : 1, colorScheme: theme });
  const errors = [];
  page.on('pageerror', (e) => errors.push(e.message));
  page.on('console', (m) => m.type() === 'error' && errors.push(m.text()));
  await page.goto(BASE + path);
  await page.waitForLoadState('networkidle');
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: `${OUT}/${name}.png` });
  console.log(name, errors.length ? errors : 'ok');
  await page.close();
}
await browser.close();
