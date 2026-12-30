// Run against a local test preview only. Seed synthetic progress, never a real profile.
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { build } from 'esbuild';

const require = createRequire(import.meta.url);
const { chromium } = require(process.env.PLAYWRIGHT_MODULE_PATH || 'playwright');
const base = new URL(process.env.NOTEBOOK_URL || 'http://localhost:4173/ticourse/');
assert(['localhost', '127.0.0.1', '[::1]'].includes(base.hostname), 'Use a local test build only.');
const browser = await chromium.launch(process.env.CHROMIUM_EXECUTABLE
  ? { executablePath: process.env.CHROMIUM_EXECUTABLE, headless: true }
  : { channel: 'chrome', headless: true });
const key = 'alertopolis-errors-v1-opo';
const now = Date.parse('2026-12-30T12:00:00Z');

try {
  // Use the exact same catalogue projection as the Vite loader, but retain only
  // question IDs and compatibility signatures. All mistake/progress data is synthetic.
  const { outputFiles } = await build({
    entryPoints: ['src/data/courseCatalogSource.ts'], platform: 'node',
    format: 'cjs', bundle: true, write: false,
  });
  const compiled = { exports: {} };
  new Function('module', outputFiles[0].text)(compiled);
  const scope = compiled.exports.default;
  const bank = new Map([
    ...Object.entries(scope.quizzes).filter(([id]) => id.startsWith('op')).flatMap(([, questions]) => questions),
    ...scope.exam.opo.examBank,
  ].map(q => [q.id, q]));
  const rows = [...bank.values()].slice(0, 400).map((q, i) => {
    let signature = 0;
    for (const c of JSON.stringify([q.prompt, q.choices, q.answer])) {
      signature = (Math.imul(signature, 31) + c.charCodeAt(0)) | 0;
    }
    return {
      id: q.id, signature, chosen: -1, misses: i % 3 ? 1 : 2, blanks: 1,
      last: now - 86_399_000, attempted: now - 86_399_000, immediate: false,
      schedule: { reps: 0, interval: 0, lapses: 0, ease: 2.5, due: '2026-12-30' },
    };
  });
  assert.equal(rows.length, 400);
  const context = await browser.newContext({ viewport: { width: 390, height: 900 }, timezoneId: 'Europe/Madrid' });
  await context.route('**/*', route => new URL(route.request().url()).origin === base.origin
    ? route.continue() : route.abort());
  await context.addInitScript(({ key, rows }) => {
    if (localStorage.getItem('intelforge-v1') === null) {
      localStorage.setItem('intelforge-v1', JSON.stringify({ version: 4, state: { track: 'opo', resetGeneration: 0 } }));
      localStorage.setItem(key, JSON.stringify({ generation: 0, rows }));
    }
  }, { key, rows });
  const page = await context.newPage();
  await page.clock.setFixedTime(new Date(now));
  await page.goto(new URL('#/errors', base).href);
  await page.getByRole('heading', { name: 'Cuaderno de errores', exact: true }).waitFor();
  const select = page.getByLabel('Tipo de error');
  const cards = page.locator('main article[aria-labelledby^="error-"]');
  async function count(expected) {
    const status = expected === 0 ? 'No hay errores para esta selección.' :
      expected === 1 ? '1 pregunta' : expected + ' preguntas';
    await page.getByRole('status').filter({ hasText: new RegExp('^' + status.replace('.', '\\.') + '$') }).waitFor();
    assert.equal(await cards.count(), expected);
  }
  await count(400);
  await page.evaluate(() => {
    window.notebookSignatureReads = 0;
    const stringify = JSON.stringify;
    JSON.stringify = function (value, ...args) {
      // Only compatibility signatures, not ordinary profile/review serialization.
      if (Array.isArray(value) && value.length === 3 && typeof value[0] === 'string' &&
          Array.isArray(value[1]) && Number.isInteger(value[2])) window.notebookSignatureReads++;
      return stringify.call(this, value, ...args);
    };
  });
  const recurring = rows.filter(row => row.misses >= 2).length;
  const steps = [['repeat', recurring], ['blank', 400], ['all', 400], ['due', 0],
    ['pending', 400], ['repeat', recurring], ['all', 400], ['due', 0]];
  for (const [filter, expected] of steps) {
    await select.selectOption(filter);
    await count(expected);
  }
  const filterReads = await page.evaluate(() => window.notebookSignatureReads);
  // Passing the 24-hour boundary changes queue eligibility on the next render,
  // even though the catalogue/signature projection is unchanged.
  await page.clock.setFixedTime(new Date(now + 2_000));
  await select.selectOption('pending');
  await count(400);
  await select.selectOption('due');
  await count(400);
  const clockRenderReads = await page.evaluate(() => window.notebookSignatureReads) - filterReads;

  await page.getByRole('button', { name: 'Repasar 3', exact: true }).click();
  await page.getByRole('heading', { name: 'Repaso · 1 de 3', exact: true }).waitFor();
  const beforeMutation = await page.evaluate(() => window.notebookSignatureReads);
  await page.getByRole('button', { name: 'Dejar en blanco', exact: true }).click();
  await page.getByRole('heading', { name: 'En blanco', exact: true }).waitFor();
  const updated = await page.evaluate(key => JSON.parse(localStorage.getItem(key)).rows, key);
  assert.equal(updated.length, 400);
  const changed = updated.filter(row => row.blanks === 2);
  assert.equal(changed.length, 1);
  assert.equal(changed[0].attempted, now + 2_000);
  const mutationReads = await page.evaluate(() => window.notebookSignatureReads) - beforeMutation;
  assert(mutationReads >= 400, 'New notebook data must revalidate compatibility.');
  await page.getByRole('button', { name: 'Pausar repaso', exact: true }).click();
  await count(399);
  console.log(JSON.stringify({ rows:400, filters:steps.length, filterReads, clockRenderReads, mutationReads, remainingDue:399 }));
  // Baseline reporting can observe the entire old flow before showing the perf failure.
  assert.equal(filterReads, 0, 'Filters must not re-sign unchanged question data.');
  assert.equal(clockRenderReads, 0, 'Clock eligibility must not re-sign unchanged question data.');
  await context.close();
} finally {
  await browser.close();
}
