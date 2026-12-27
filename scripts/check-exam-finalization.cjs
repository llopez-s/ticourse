// Local synthetic regression for failed finalization and cross-tab completed review.
// Run against a local preview build only: node scripts/check-exam-finalization.cjs [baseUrl]
const assert = require('node:assert/strict');
const { chromium } = require('playwright');
const base = new URL(process.argv[2] || 'http://localhost:4173/ticourse/');
assert.ok(['localhost', '127.0.0.1', '[::1]'].includes(base.hostname), 'Use a local build only');
const key = 'alertopolis:exam:v1:opo';
const raw = page => page.evaluate(k => localStorage.getItem(k), key);
const parsed = async page => JSON.parse(await raw(page));
const count = page => page.evaluate(() => (JSON.parse(localStorage.getItem('intelforge-v1')).state.exams ?? []).length);

(async () => {
  const browser = await chromium.launch();
  const context = await browser.newContext({ viewport: { width: 390, height: 900 } });
  try {
    await context.route('**/*', route => new URL(route.request().url()).origin === base.origin ? route.continue() : route.abort());
    await context.addInitScript(() => {
      if (!localStorage.getItem('intelforge-v1')) localStorage.setItem('intelforge-v1', JSON.stringify({ version: 4, state: { track: 'opo' } }));
    });
    const first = await context.newPage();
    await first.goto(new URL('#/exam', base).href);
    await first.getByRole('button', { name: /Sprint/ }).click();
    await first.waitForFunction(k => JSON.parse(localStorage.getItem(k))?.revision.length > 1, key);
    await first.evaluate(k => {
      const d = JSON.parse(localStorage.getItem(k));
      // Leave only the last question pending, with synthetic confirmed answers.
      d.answers = d.revision.slice(0, -1).map(() => ({ chosen: 0 }));
      d.chosen = null;
      localStorage.setItem(k, JSON.stringify(d));
    }, key);
    await first.reload();
    await first.getByRole('button', { name: /Continuar en la pregunta/ }).click();
    await first.evaluate(k => {
      const original = Storage.prototype.removeItem;
      window.restoreExamRemove = () => { Storage.prototype.removeItem = original; };
      Storage.prototype.removeItem = function (name) {
        if (name === k) throw Error('synthetic removal failure');
        return original.call(this, name);
      };
    }, key);
    await first.getByRole('group', { name: 'Opciones de respuesta' }).getByRole('button').first().click();
    await first.getByRole('button', { name: /^Responder/ }).click();
    await first.getByRole('button', { name: 'Reintentar finalizar' }).waitFor();
    assert.equal(await first.getByRole('group', { name: 'Opciones de respuesta' }).count(), 0);
    assert.equal(await count(first), 0);
    await first.waitForFunction(k => {
      const d = JSON.parse(localStorage.getItem(k));
      return d && d.answers.length === d.revision.length && d.chosen === null;
    }, key);
    await first.evaluate(() => window.restoreExamRemove());
    await first.getByRole('button', { name: 'Reintentar finalizar' }).click();
    await first.locator('[data-quiz-result]').waitFor();
    assert.equal(await count(first), 1);
    assert.equal(await raw(first), null);

    // Another tab can start a new draft without dismissing the completed review.
    const other = await context.newPage();
    await other.goto(new URL('#/exam', base).href);
    await other.getByRole('button', { name: /Sprint/ }).click();
    await other.waitForFunction(k => JSON.parse(localStorage.getItem(k))?.revision.length > 0, key);
    const newDraft = await raw(other);
    // Retrying from the old result must go to the existing draft, not replace it.
    await first.getByRole('button', { name: /Reintentar/ }).click();
    await first.locator('[data-paused-exam]').waitFor();
    assert.equal(await raw(other), newDraft);
    assert.equal(await count(first), 1);

    // The confirmation applies to the displayed snapshot, not an answer added in another tab.
    first.once('dialog', async dialog => {
      await other.getByRole('group', { name: 'Opciones de respuesta' }).getByRole('button').first().click();
      await other.getByRole('button', { name: /^Responder/ }).click();
      await other.waitForFunction(k => JSON.parse(localStorage.getItem(k))?.answers.length === 1, key);
      await dialog.accept();
    });
    await first.getByRole('button', { name: 'Descartar sin nota' }).click();
    await first.getByText('El intento guardado cambió. No se ha descartado.').waitFor();
    assert.equal((await parsed(other)).answers.length, 1);
    assert.equal(await count(first), 1);
    console.log('Exam finalization: frozen answers, explicit retry, completed review and guarded discard.');
  } finally { await context.close(); await browser.close(); }
})();
