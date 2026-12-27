// Run after npm run build with npm run preview; only a local test build.
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const { chromium } = require(process.env.PLAYWRIGHT_MODULE_PATH || 'playwright');
const base = new URL(process.env.STUDY_PLAN_URL || 'http://localhost:4173/ticourse/');
assert(['localhost', '127.0.0.1', '[::1]'].includes(base.hostname), 'Use a local test build only.');
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const key = 'alertopolis:exam:v1:opo';

try {
  const context = await browser.newContext({ viewport: { width: 390, height: 900 } });
  await context.route('**/*', request => new URL(request.request().url()).origin === base.origin
    ? request.continue() : request.abort());
  const dashboard = await context.newPage();
  await dashboard.goto(new URL('#/', base).href);
  await dashboard.getByRole('tab', { name: /Redes y ENS/ }).click();
  await dashboard.locator('[data-study-session]').waitFor();
  const writer = await context.newPage();
  await writer.goto(new URL('#/exam', base).href);
  await writer.getByRole('button', { name: /Sprint/ }).click();
  await writer.locator('main button[aria-pressed]').first().click();
  await writer.getByRole('button', { name: 'Responder', exact: true }).click();
  await writer.waitForFunction(k => JSON.parse(localStorage.getItem(k))?.answers.length === 1, key);

  // The dashboard was already open, and storage events should reflect the new attempt.
  const resume = dashboard.locator('[data-study-primary="exam-resume"]');
  await resume.getByText('Continuar el examen · pregunta 2 de 40').waitFor();
  const shortened = await writer.evaluate(k => {
    const draft = JSON.parse(localStorage.getItem(k));
    draft.deadline = Date.now() + 5000; // synthetic shortened deadline, never production
    const raw = JSON.stringify(draft);
    localStorage.setItem(k, raw);
    return raw;
  }, key);
  // No navigation, input or reload on Dashboard; its countdown must switch by itself.
  await resume.getByText('Su reloj sigue corriendo: quedan unos 1 min.').waitFor();
  await resume.getByText('Corregir y ver el resultado').waitFor({ timeout: 15_000 });
  await dashboard.getByText(/Se agotó el tiempo: abre el examen/).first().waitFor();
  assert.equal(await dashboard.evaluate(k => localStorage.getItem(k), key), shortened);

  await writer.evaluate(k => localStorage.removeItem(k), key);
  await resume.waitFor({ state: 'hidden' });
  assert.equal(await dashboard.evaluate(k => localStorage.getItem(k), key), null);
  await context.close();
  console.log('Dashboard: detects cross-tab attempt, expires in place, leaves confirmed answers intact and hides discarded attempt.');
} finally {
  await browser.close();
}
