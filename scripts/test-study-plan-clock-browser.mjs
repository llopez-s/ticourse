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
  await context.addInitScript(() => {
    // Separate synthetic due rows; the dashboard needs only local counts, not answer banks.
    for (const track of ['gcti', 'opo']) {
      const storageKey = 'alertopolis-errors-v1-' + track;
      if (localStorage.getItem(storageKey) !== null) continue;
      localStorage.setItem(storageKey, JSON.stringify({ generation: 0, rows: [{
        id: 'synthetic-' + track, signature: 0, chosen: 0, misses: 1, blanks: 0,
        last: 0, attempted: 0, immediate: false,
        schedule: { reps: 0, interval: 0, lapses: 0, ease: 2.5, due: '2000-01-01' },
      }] }));
    }
  });
  const dashboard = await context.newPage();
  await dashboard.goto(new URL('#/', base).href);
  await dashboard.locator('[data-study-primary="review"]').waitFor();
  await dashboard.getByRole('button', { name: 'Ahora no, proponme otra cosa' }).click();
  await dashboard.locator('[data-study-primary="review"]').waitFor({ state: 'hidden' });
  await dashboard.getByRole('tab', { name: /Redes y ENS/ }).click();
  await dashboard.locator('[data-study-primary="review"]').waitFor();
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
  console.log('Dashboard: independent track skips, detects cross-tab attempt, expires in place, leaves confirmed answers intact and hides discarded attempt.');

  const overnight = await browser.newContext({ viewport: { width: 390, height: 900 }, timezoneId: 'Europe/Madrid' });
  await overnight.route('**/*', request => new URL(request.request().url()).origin === base.origin
    ? request.continue() : request.abort());
  await overnight.addInitScript(() => {
    const key = 'intelforge-v1';
    if (localStorage.getItem(key) !== null) return;
    localStorage.setItem(key, JSON.stringify({ version: 4, state: {
      track: 'gcti', resetGeneration: 0,
      day: { date: '2026-12-27', lessons: 0, questions: 0, correct: 0, cards: 10,
        labs: 0, highConfCorrect: 0, xpEarned: 20, newCards: 10, questsAwarded: [] },
    } }));
  });
  const cards = await overnight.newPage();
  await cards.clock.install({ time: new Date('2026-12-27T22:59:50Z') });
  await cards.goto(new URL('#/cards', base).href);
  await cards.getByRole('heading', { name: 'Nada pendiente por hoy' }).waitFor();
  await cards.clock.runFor(11_000);
  await cards.getByRole('button', { name: /Empezar sesión · 10 cartas/ }).waitFor();
  await overnight.close();
  console.log('Cards: exhausted local quota refreshes at midnight without navigation.');
} finally {
  await browser.close();
}
