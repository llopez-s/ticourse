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
    await first.getByRole('button', { name: 'Terminar', exact: true }).click();
    await first.getByRole('button', { name: 'Reintentar finalizar' }).waitFor();
    assert.equal(await first.getByRole('group', { name: 'Opciones de respuesta' }).count(), 0);
    assert.equal(await count(first), 0);
    await first.waitForFunction(k => {
      const d = JSON.parse(localStorage.getItem(k));
      return d && d.answers.length === d.revision.length && d.chosen === null;
    }, key);
    // The pending panel must still participate in the common exam exit guard.
    await first.locator('[data-saved-exam]').waitFor();
    let exitMessage = '';
    first.once('dialog', async dialog => {
      exitMessage = dialog.message();
      await dialog.dismiss();
    });
    await first.locator('a[href$="#/"]:visible').first().click();
    assert.match(exitMessage, /intento queda guardado/);
    await first.getByRole('button', { name: 'Reintentar finalizar' }).waitFor();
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
    const discard = first.getByRole('button', { name: 'Descartar sin nota' });
    await discard.click();
    const confirmation = first.getByRole('dialog', { name: '¿Descartar este intento?' });
    await confirmation.waitFor();
    assert.equal(await first.locator(':focus').innerText(), 'Conservar intento');
    await other.getByRole('group', { name: 'Opciones de respuesta' }).getByRole('button').first().click();
    await other.getByRole('button', { name: /^Responder/ }).click();
    await other.waitForFunction(k => JSON.parse(localStorage.getItem(k))?.answers.length === 1, key);
    const newerDraft = await raw(other);
    await confirmation.getByRole('button', { name: 'Confirmar descarte' }).click();
    await first.getByText('El intento guardado cambió. No se ha descartado.').waitFor();
    assert.ok(await discard.evaluate(el => document.activeElement === el));
    assert.equal(await raw(first), newerDraft);
    assert.equal(await raw(other), newerDraft);
    assert.equal((await parsed(other)).answers.length, 1);
    assert.equal(await count(first), 1);
    // A profile reset from a third tab invalidates an open discard intent.
    // The old dialog must disappear, and a fresh-generation draft survives.
    const resetContext = await browser.newContext({ viewport: { width: 390, height: 900 } });
    try {
      await resetContext.route('**/*', route => new URL(route.request().url()).origin === base.origin ? route.continue() : route.abort());
      await resetContext.addInitScript(() => {
        if (!localStorage.getItem('intelforge-v1')) localStorage.setItem('intelforge-v1', JSON.stringify({ version: 4, state: { track: 'opo' } }));
      });
      const owner = await resetContext.newPage();
      await owner.goto(new URL('#/exam', base).href);
      await owner.getByRole('button', { name: /Sprint/ }).click();
      await owner.waitForFunction(k => JSON.parse(localStorage.getItem(k))?.revision.length > 0, key);
      const old = await parsed(owner);
      const reviewer = await resetContext.newPage();
      await reviewer.goto(new URL('#/exam', base).href);
      await reviewer.getByRole('button', { name: 'Descartar sin nota' }).click();
      const oldDialog = reviewer.getByRole('dialog', { name: '¿Descartar este intento?' });
      await oldDialog.waitFor();
      const resetter = await resetContext.newPage();
      await resetter.goto(new URL('#/profile', base).href);
      await resetter.getByRole('button', { name: /Resetear progreso/ }).click();
      await resetter.getByRole('button', { name: 'Sí, borrar el progreso local' }).click();
      await resetter.waitForFunction(({ k, generation }) => localStorage.getItem(k) === null && JSON.parse(localStorage.getItem('intelforge-v1')).state.resetGeneration > generation, { k: key, generation: old.generation });
      await oldDialog.waitFor({ state: 'hidden' });
      await resetter.goto(new URL('#/exam', base).href);
      await resetter.getByRole('button', { name: /Sprint/ }).click();
      await resetter.waitForFunction(({ k, generation }) => JSON.parse(localStorage.getItem(k))?.generation > generation, { k: key, generation: old.generation });
      await resetter.getByRole('group', { name: 'Opciones de respuesta' }).getByRole('button').first().click();
      await resetter.getByRole('button', { name: /^Responder/ }).click();
      await resetter.waitForFunction(k => JSON.parse(localStorage.getItem(k))?.answers.length === 1, key);
      const fresh = await raw(resetter);
      await reviewer.waitForFunction(() => /1 de \d+ preguntas respondidas/.test(document.querySelector('[data-paused-exam]')?.textContent ?? ''));
      assert.equal(await oldDialog.count(), 0);
      assert.equal(await raw(reviewer), fresh);
      assert.equal(await count(resetter), 0);
    } finally { await resetContext.close(); }
    // If both final-answer persistence and draft removal fail, internal
    // navigation must warn that this session contains unsaved answers.
    const isolated = await browser.newContext({ viewport: { width: 390, height: 900 } });
    try {
      await isolated.route('**/*', route => new URL(route.request().url()).origin === base.origin ? route.continue() : route.abort());
      await isolated.addInitScript(() => {
        if (!localStorage.getItem('intelforge-v1')) localStorage.setItem('intelforge-v1', JSON.stringify({ version: 4, state: { track: 'opo' } }));
      });
      const unsaved = await isolated.newPage();
      await unsaved.goto(new URL('#/exam', base).href);
      await unsaved.getByRole('button', { name: /Sprint/ }).click();
      await unsaved.waitForFunction(k => JSON.parse(localStorage.getItem(k))?.revision.length > 1, key);
      await unsaved.evaluate(k => {
        const d = JSON.parse(localStorage.getItem(k));
        d.answers = d.revision.slice(0, -1).map(() => ({ chosen: 0 }));
        d.chosen = null;
        localStorage.setItem(k, JSON.stringify(d));
      }, key);
      await unsaved.reload();
      await unsaved.getByRole('button', { name: /Continuar en la pregunta/ }).click();
      await unsaved.evaluate(k => {
        const set = Storage.prototype.setItem;
        const remove = Storage.prototype.removeItem;
        Storage.prototype.setItem = function (name, value) {
          if (name === k) throw Error('synthetic final-answer save failure');
          return set.call(this, name, value);
        };
        Storage.prototype.removeItem = function (name) {
          if (name === k) throw Error('synthetic removal failure');
          return remove.call(this, name);
        };
      }, key);
      await unsaved.getByRole('group', { name: 'Opciones de respuesta' }).getByRole('button').first().click();
      await unsaved.getByRole('button', { name: 'Terminar', exact: true }).click();
      await unsaved.getByRole('button', { name: 'Reintentar finalizar' }).waitFor();
      await unsaved.locator('[data-unsaved-exam]').waitFor();
      let warning = '';
      unsaved.once('dialog', async dialog => {
        warning = dialog.message();
        await dialog.dismiss();
      });
      await unsaved.locator('a[href$="#/"]:visible').first().click();
      assert.match(warning, /Perderás este intento/);
      await unsaved.getByRole('button', { name: 'Reintentar finalizar' }).waitFor();
      assert.equal(await count(unsaved), 0);
    } finally { await isolated.close(); }
    console.log('Exam finalization: frozen answers, explicit retry, completed review, guarded discard, profile reset and exit.');
  } finally { await context.close(); await browser.close(); }
})();
