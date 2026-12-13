// Run against npm run preview or set QUIZ_REVIEW_URL to a published build.
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { join } from 'node:path';

const require = createRequire(import.meta.url);
const { chromium } = require(process.env.PLAYWRIGHT_MODULE_PATH || 'playwright');
const base = process.env.QUIZ_REVIEW_URL || 'http://localhost:4173/ticourse/';
const browser = await chromium.launch({ channel: 'chrome', headless: true });

try {
  const page = await browser.newPage({ viewport: { width: 390, height: 900 }, reducedMotion: 'reduce' });
  await page.goto(base + '#/');
  await page.getByRole('tab', { name: /Redes y ENS/ }).click();
  await page.goto(base + '#/exam');
  await page.getByRole('button', { name: /Sprint/ }).click();
  for (let i = 0; i < 40; i++) {
    if (i % 5 === 0) {
      await page.getByRole('button', { name: 'Dejar en blanco' }).click();
    } else {
      await page.locator('main button[aria-pressed]').first().click();
      await page.getByRole('button', { name: /^(Responder|Terminar)$/ }).click();
    }
  }

  const score = page.getByRole('heading', { name: /^Resultado \d+%$/ });
  await score.waitFor();
  assert.equal(await score.evaluate((heading) => document.activeElement === heading), true);
  const stack = page.locator('.toast-stack');
  assert.match(await stack.innerText(), /Examen de práctica/);
  const review = page.getByRole('heading', { name: 'Revisión', exact: true });
  const stackBottom = await stack.evaluate((node) => node.getBoundingClientRect().bottom + scrollY);
  const reviewTop = await review.evaluate((node) => node.getBoundingClientRect().top + scrollY);
  assert.equal(await stack.evaluate((node) => getComputedStyle(node).position), 'static');
  assert(stackBottom <= reviewTop, 'Las recompensas se superponen a la revisión.');

  const rows = page.locator('[data-quiz-result]').getByText(/^Pregunta \d+$/);
  assert.equal(await rows.count(), 40);
  const filter = page.getByRole('checkbox', { name: /Solo fallos y preguntas en blanco/ });
  await filter.press('Space');
  assert.equal(await page.getByText('En blanco.', { exact: true }).count(), 8);
  assert.equal(await page.getByRole('status').innerText(), (await rows.count()) + ' de 40 preguntas');
  if (process.env.TICOURSE_CAPTURES) {
    await review.evaluate((node) => scrollTo(0, node.getBoundingClientRect().top + scrollY - 240));
    await page.screenshot({ path: join(process.env.TICOURSE_CAPTURES, 'revision-redes-despues.png') });
  }
  await filter.press('Space');
  assert.equal(await rows.count(), 40);

  await page.reload();
  await page.getByText('Historial de exámenes').waitFor();
  await page.getByRole('cell', { name: /8 en blanco/ }).waitFor();
  console.log('390 px, Redes y ENS: foco en la nota, 8 omisiones, avisos fuera de la revisión e historial después de recargar.');
} finally {
  await browser.close();
}
