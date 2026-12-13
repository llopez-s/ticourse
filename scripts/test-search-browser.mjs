// Run after npm run build. PLAYWRIGHT_MODULE_PATH can point to an existing Playwright installation.
import assert from 'node:assert/strict';
import { mkdir } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { join } from 'node:path';
import { preview } from 'vite';

const require = createRequire(import.meta.url);
const { chromium } = require(process.env.PLAYWRIGHT_MODULE_PATH || 'playwright');
const published = process.env.SEARCH_TEST_URL;
const server = published ? undefined : await preview({ preview: { host: '127.0.0.1', port: 5184, strictPort: true } });
const base = new URL(published || server.resolvedUrls.local[0]);
const artifacts = process.env.SEARCH_TEST_ARTIFACTS;
let browser;

try {
  browser = await chromium.launch({ channel: 'chrome', headless: true });
  const context = await browser.newContext();
  await context.route('**/*', (route) => new URL(route.request().url()).origin === base.origin
    ? route.continue()
    : route.abort());
  const page = await context.newPage();
  const pageErrors = [];
  page.on('pageerror', (error) => pageErrors.push(error.message));
  page.setDefaultTimeout(60_000);

  const search = page.getByRole('searchbox', { name: 'Palabra clave' });
  const navigation = page.getByRole('navigation', { name: 'Navegación del curso' });
  const switcher = page.getByRole('tablist', { name: 'Track de estudio' });
  const status = page.locator('main [role="status"]');
  const active = (locator) => locator.evaluate((element) => element === document.activeElement);
  const widths = [320, 360, 390, 768, 1024, 1366, 1920];
  const tracks = [
    { name: /GCTI/, term: 'SIEM' },
    { name: /Security\+/, term: 'SIEM' },
    { name: /Redes y ENS/, term: 'DNS' },
  ];

  for (const [index, width] of widths.entries()) {
    const track = tracks[index % tracks.length];
    await page.setViewportSize({ width, height: 900 });
    await page.goto(`${base}#/`, { waitUntil: 'domcontentloaded' });
    const tab = switcher.getByRole('tab', { name: track.name });
    await tab.press('Enter');
    assert.equal(await tab.getAttribute('aria-selected'), 'true');
    if (width < 768) {
      await navigation.getByRole('link', { name: /^S1 — \S/ }).waitFor();
    }

    await page.goto(`${base}#/search`, { waitUntil: 'domcontentloaded' });
    await search.focus();
    await search.pressSequentially(track.term);
    assert.equal(await search.inputValue(), track.term, `characters lost at ${width}px`);
    await page.waitForURL(new RegExp(`/search\\?q=${track.term}$`));
    await status.filter({ hasText: new RegExp(`[1-9]\\d* resultados? para «${track.term}»`) }).waitFor();
    await page.getByRole('group', { name: 'Filtrar resultados' }).waitFor();

    const clear = page.getByRole('button', { name: 'Borrar', exact: true });
    await page.keyboard.press('Tab');
    assert.ok(await active(clear), `Tab did not reach Borrar at ${width}px`);
    const target = await clear.boundingBox();
    assert.ok(target && target.width >= 24 && target.height >= 24);
    await page.keyboard.press('Enter');
    await page.waitForURL(/#\/search$/);
    assert.equal(await search.inputValue(), '');
    assert.ok(await active(search), `Borrar lost focus at ${width}px`);

    const longQuery = 'x'.repeat(200);
    await search.fill(longQuery);
    await status.filter({ hasText: `0 resultados para «${longQuery}»` }).waitFor();
    const scrollWidth = await page.evaluate(() => document.documentElement.scrollWidth);
    assert.ok(scrollWidth <= width, `at ${width}px the document exceeded the viewport (${scrollWidth}px)`);

    if (width === 320 && artifacts) {
      await mkdir(artifacts, { recursive: true });
      await page.screenshot({ path: join(artifacts, 'busqueda-320-despues.png') });
    }

    await page.goto(`${base}#/search?q=${track.term}`, { waitUntil: 'domcontentloaded' });
    await status.filter({ hasText: `para «${track.term}»` }).waitFor();
    assert.equal(await search.inputValue(), track.term, `deep link did not populate search at ${width}px`);
    await page.goBack();
    await status.filter({ hasText: `para «${longQuery}»` }).waitFor();
    assert.equal(await search.inputValue(), longQuery, `browser Back did not restore search at ${width}px`);
    console.log(`PASS ${width}px ${track.name}`);
  }
  assert.deepEqual(pageErrors, []);
} finally {
  await browser?.close();
  await server?.close();
}
