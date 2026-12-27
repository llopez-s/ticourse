// Run with node scripts/test-study-aids-browser.mjs after npm run build.
// PLAYWRIGHT_MODULE_PATH supports an external Playwright installation.
// STUDY_AIDS_BASELINE=1 records the existing build without enforcing the JavaScript budget.
import assert from 'node:assert/strict';
import { mkdir } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { join } from 'node:path';
import { preview } from 'vite';

const require = createRequire(import.meta.url);
const { chromium } = require(process.env.PLAYWRIGHT_MODULE_PATH || 'playwright');
const artifacts = process.env.STUDY_AIDS_ARTIFACTS;
const mode = process.env.STUDY_AIDS_BASELINE === '1' ? 'antes' : 'despues';
const viewports = [
  [320, 'gcti'], [360, 'secplus'], [390, 'opo'], [768, 'gcti'],
  [1024, 'secplus'], [1366, 'opo'], [1920, 'gcti'], [320, 'opo'],
];

if (artifacts) await mkdir(artifacts, { recursive: true });

const server = process.env.STUDY_AIDS_URL ? undefined : await preview({
  build: { outDir: process.env.STUDY_AIDS_DIST || 'dist' },
  preview: { host: '127.0.0.1', port: 52983, strictPort: true },
});
const base = new URL(process.env.STUDY_AIDS_URL || server.resolvedUrls.local[0]);
let browser;

async function coldRoute(width, track, route) {
  const context = await browser.newContext({ viewport: { width, height: 900 } });
  await context.addInitScript(({ track }) => {
    if (!localStorage.getItem('intelforge-v1')) {
      localStorage.setItem('intelforge-v1', JSON.stringify({ state: { track }, version: 4 }));
    }
  }, { track });
  await context.route('**/*', (request) => new URL(request.request().url()).origin === base.origin
    ? request.continue()
    : request.abort());
  const page = await context.newPage();
  const errors = [];
  page.on('pageerror', (error) => errors.push(error.message));

  try {
    await page.goto(new URL('#/' + route, base).href, { waitUntil: 'domcontentloaded' });
    await page.getByRole('heading', { name: route === 'cards' ? /Flashcards/ : /Glosario/ }).waitFor();
    await page.evaluate(() => document.fonts.ready);

    const measurement = await page.evaluate(() => {
      const scripts = performance.getEntriesByType('resource').filter(
        ({ name }) => new URL(name).origin === location.origin && new URL(name).pathname.endsWith('.js'),
      );
      return {
        width: document.documentElement.scrollWidth,
        js: scripts.reduce((total, resource) => total + resource.decodedBodySize, 0),
        scripts: scripts.map(({ name }) => new URL(name).pathname.split('/').pop()),
      };
    });
    assert.ok(measurement.js > 0, 'Missing JavaScript resource timing');
    if (mode === 'despues') {
      assert.equal(measurement.width, width, track + ' ' + route + ' page overflow');
      // The measured split is about 1.08 MB decoded. Catch a return to the 4.44 MB graph.
      assert.ok(measurement.js < 1_250_000, route + ' exceeds its 1.25 MB decoded JavaScript budget');
    }
    if (artifacts && (width === 390 || width === 768)) {
      await page.screenshot({ path: join(artifacts, 'ticourse-' + route + '-' + width + '-' + mode + '.png') });
    }

    if (route === 'cards') {
      const start = () => page.getByRole('button', { name: /Empezar sesión/ });
      const queueText = await start().textContent();
      const deckSize = await page.getByRole('main').getByText(/^0\/\d+$/).textContent();
      await start().press('Enter');
      const question = page.getByRole('heading', { level: 1 });
      assert.equal(await question.getAttribute('lang'), track === 'opo' ? 'es' : 'en');
      const firstCard = await question.textContent();
      const reveal = () => page.getByRole('button', { name: 'Mostrar respuesta' }).press('Enter');
      await reveal();
      await page.getByRole('button', { name: /Otra vez/ }).click();
      await reveal();
      await page.getByRole('button', { name: /Fácil/ }).click();
      await page.reload({ waitUntil: 'domcontentloaded' });
      assert.match(await start().textContent(), /Empezar sesión · 9 cartas/);
      await start().press('Enter');
      assert.equal(await question.textContent(), firstCard, 'The failed card is first after reloading');
      if (mode === 'despues' && track === 'opo' && width === 390) {
        // A dashboard-style due-only route starts exactly the requested short queue.
        await page.goto(new URL('#/cards?session=due&limit=1', base).href);
        await page.getByText('Tramo del plan de hoy', { exact: false }).waitFor();
        assert.match(await start().textContent(), /Empezar sesión · 1 carta/);
        await start().press('Enter');
        assert.equal(await question.textContent(), firstCard);
        await reveal();
        await page.getByRole('button', { name: /Fácil/ }).click();
        await page.getByRole('heading', { name: 'Sesión completada' }).waitFor();
        // Due-only is now empty; a new-card plan selects no due cards and respects the cap.
        await page.goto(new URL('#/cards?session=fresh&limit=2', base).href);
        await page.getByText('Tramo del plan de hoy', { exact: false }).waitFor();
        assert.match(await start().textContent(), /Empezar sesión · 2 cartas/);
        await start().press('Enter');
        await page.getByText('Quedan 2 · hechas 0', { exact: true }).waitFor();
      }
      console.log(JSON.stringify({ track, route, viewport: width, queueText, deckSize, ...measurement }));
    } else {
      const search = page.getByRole('textbox', { name: 'Buscar término en el glosario' });
      const count = page.getByText(/^\d+ términos$/);
      const all = Number.parseInt(await count.textContent(), 10);

      if (mode === 'despues' && track === 'opo' && width === 390) {
        const cdp = await context.newCDPSession(page);
        await cdp.send('Emulation.setCPUThrottlingRate', { rate: 6 });
        await search.pressSequentially('DN y RDN');
        assert.equal(await search.inputValue(), 'DN y RDN', 'Keyboard entry lost characters');
        await page.waitForURL(/glossary\?q=DN\+y\+RDN$/);
        await page.getByText('1 término', { exact: true }).waitFor();
        await page.getByText(/^El RDN nombra una entrada/).waitFor();
        await page.goto(new URL('#/glossary?q=Kerberos', base).href);
        await page.locator('input[value="Kerberos"]').waitFor();
        await page.goBack();
        await page.locator('input[value="DN y RDN"]').waitFor();
        await page.getByText(/^El RDN nombra una entrada/).waitFor();
        await cdp.send('Emulation.setCPUThrottlingRate', { rate: 1 });
        await cdp.detach();
        await search.clear();
        await page.getByText(all + ' términos', { exact: true }).waitFor();
      }

      const firstSection = page.getByRole('button', { name: 'S1', exact: true });
      await firstSection.click();
      await page.getByText(all + ' términos', { exact: true }).waitFor({ state: 'hidden' });
      const section = Number.parseInt(await count.textContent(), 10);
      assert.ok(section > 0 && section < all, 'The section filter keeps only its terms');
      await search.fill('sin-resultados-ticourse-9999');
      await page.getByText('0 términos', { exact: true }).waitFor();
      if (mode === 'despues') {
        assert.equal(await firstSection.getAttribute('aria-pressed'), 'true');
        await page.getByRole('status').filter({ hasText: '0 términos' }).waitFor();
        await page.getByText('No hay términos que coincidan.', { exact: false }).waitFor();
      }
      await search.clear();
      await page.getByText(section + ' términos', { exact: true }).waitFor();
      if (track === 'secplus') await page.getByRole('button', { name: 'S7', exact: true }).waitFor();
      console.log(JSON.stringify({ track, route, viewport: width, all, section, ...measurement }));
    }
    assert.deepEqual(errors, []);
  } finally {
    await context.close();
  }
}

try {
  browser = await chromium.launch({ channel: 'chrome', headless: true });
  for (const [width, track] of viewports) {
    await coldRoute(width, track, 'cards');
    await coldRoute(width, track, 'glossary');
  }
} finally {
  await browser?.close();
  await server?.close();
}
