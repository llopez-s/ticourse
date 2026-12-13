// Production-build regression using an isolated Chromium profile.
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { join } from 'node:path';
import { preview } from 'vite';

const require = createRequire(import.meta.url);
const { chromium } = require(process.env.PLAYWRIGHT_MODULE_PATH || 'playwright');
const port = 5177;
const published = process.env.ROUTE_RECOVERY_URL;
const server = published ? null : await preview({ preview: { host: '127.0.0.1', port, strictPort: true } });
const base = published || 'http://127.0.0.1:' + port + '/ticourse/';
const cardsAsset = /\/assets\/CardsPage-[^/]+\.js$/;

function savedCards(page) {
  return page.evaluate(() => JSON.parse(localStorage.getItem('intelforge-v1')).state.srs);
}

let browser;
try {
  browser = await chromium.launch({ channel: 'chrome', headless: true });
  for (const [width, track] of [[320, /GCTI/], [768, /Security\+/], [1920, /Redes y ENS/]]) {
    const context = await browser.newContext({ viewport: { width, height: 900 } });
    try {
      const seedPage = await context.newPage();
      await seedPage.goto(base + '#/');
      await seedPage.getByRole('tab', { name: track }).click();
      await seedPage.goto(base + '#/cards');
      await seedPage.getByRole('button', { name: /Empezar sesión/ }).click();
      await seedPage.getByRole('button', { name: /Mostrar respuesta/ }).click();
      await seedPage.getByRole('button', { name: /Fácil/ }).click();
      const saved = await savedCards(seedPage);
      assert.equal(Object.keys(saved).length, 1);
      await seedPage.close();

      let blocked = 0;
      await context.route(cardsAsset, (request) => {
        blocked++;
        return request.abort('failed');
      });
      const page = await context.newPage();
      await page.goto(base + '#/cards');
      const recovery = page.getByRole('alert').filter({ hasText: 'No se pudo abrir esta página' });
      await recovery.waitFor({ timeout: 15_000 });
      assert(blocked > 0);
      assert.equal(await page.locator('main').count(), 1);
      assert.equal(await page.getByRole('tab', { name: track, selected: true }).count(), 1);
      assert.deepEqual(await savedCards(page), saved);
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);

      if (width === 320 && process.env.TICOURSE_CAPTURES) {
        await page.screenshot({ path: join(process.env.TICOURSE_CAPTURES, 'carga-interrumpida-despues.png') });
      }

      // Leaving the failed route clears its error state in the same document.
      await page.goto(base + '#/profile');
      await page.getByRole('heading', { name: /Perfil y estadísticas/ }).waitFor();
      assert.equal(await recovery.count(), 0);

      await page.goto(base + '#/cards');
      const reload = recovery.getByRole('button', { name: 'Recargar la página' });
      await reload.waitFor();
      await context.unroute(cardsAsset);
      await reload.focus();
      await page.keyboard.press('Enter');
      await page.getByRole('heading', { name: /Flashcards/ }).waitFor();
      assert.deepEqual(await savedCards(page), saved);
      assert.equal(await recovery.count(), 0);
      console.log(width + ' px ' + track.source + ': recuperación por teclado y repaso conservado');
    } finally {
      await context.close();
    }
  }
} finally {
  await browser?.close();
  await new Promise((resolve) => server ? server.httpServer.close(resolve) : resolve());
}
