// Exercise a local download and restore through the normal controls.
// All browser profiles, including the simulated out-of-space one, are temporary.
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const {
  run,
  open,
  fresh,
  button,
  head,
  read,
  profile,
  prepare,
  start,
  respond,
} = require('./lib/actic-browser.cjs');

const file = (page, bytes) =>
  page.locator('input[type=file]').setInputFiles({
    name: 'progres.json',
    mimeType: 'application/json',
    buffer: Buffer.from(bytes),
  });
const confirmRestore = (page) => button(page, 'Confirma la restauració').click();
async function download(page) {
  const [backup] = await Promise.all([
    page.waitForEvent('download'),
    button(page, 'Descarrega el progrés en JSON').click(),
  ]);
  const bytes = await fs.readFile(await backup.path());
  assert.ok(bytes.length < 2 * 1024 * 1024);
  const data = JSON.parse(bytes.toString('utf8'));
  await backup.delete();
  return data;
}
async function recover(page, base) {
  await page.goto(base + '#/recupera-actic', { waitUntil: 'domcontentloaded' });
  await head(page, 'Restaura el progrés d’Alertópolis').waitFor();
}
async function answer(page, task, n) {
  for (const [i, row] of task.choices.entries()) {
    await page.locator('.ac-decision').nth(i).getByRole('radio', { name: row[n][0], exact: true }).check();
  }
  await button(page, 'Comprova la proposta').click();
}
async function original(browser, base, data) {
  const { page, close } = await fresh(browser);
  const task = (await data.loadStations.ac1())['1.1.1'];
  await open(page, base, 'learn/ac1m1?objectiu=1.1.1&pas=solo');
  await head(page, 'Cas autònom A').waitFor();
  await button(page, 'Demana una pista').click();
  await answer(page, task, 3);
  await page.getByText('Proposta resolta amb suport', { exact: true }).waitFor();
  const key = 'ACTIC-2026/N3/1.1.1.1';
  assert.equal((await read(page)).evidence[key].independent, 0);
  await open(page, base, 'errors');
  await page.getByRole('link', { name: 'Recupera el pas', exact: true }).click();
  await head(page, 'Cas autònom B').waitFor();
  assert.match(page.url(), /cas=1/);
  await page.reload({ waitUntil: 'domcontentloaded' });
  await head(page, 'Cas autònom B').waitFor();
  await answer(page, task, 4);
  await page.getByText('Proposta resolta amb autonomia', { exact: true }).waitFor();
  assert.ok((await read(page)).evidence[key].independent);
  // Back up one active credit and one explicitly returned to the learning plan.
  const extra = data.EXTENDED_DIAGNOSIS[0];
  for (const [path, item] of [
    ['actic/diagnosi', data.DIAGNOSIS[0]],
    ['actic/diagnosi-ampliada', extra],
  ]) {
    await open(page, base, path);
    await head(page, item.prompt).waitFor();
    await respond(page.locator('.ac section'), item);
    await button(page, 'Comprova la resposta').click();
    await page.getByText('Ho tens.', { exact: true }).waitFor();
  }
  await button(page, 'Torna a incloure el bloc ' + extra.indicator).click();
  await open(page, base, 'exam');
  await prepare(page, 'A');
  await start(page);
  await button(page, 'Acaba').click();
  await button(page, 'Confirma i acaba').click();
  await head(page, 'Resultat i revisió').waitFor();
  // Review and the form chooser share a URL. Use the same control as the learner.
  await button(page, '← Totes les proves').click();
  await head(page, 'Simulacres').waitFor();
  await prepare(page, 'B');
  const d = await start(page);
  await open(page, base, 'profile');
  await head(page, 'Perfil i progrés').waitFor();
  const saved = await download(page);
  assert.match(await page.locator('.ac-credit').innerText(), /59 h 30 min/);
  assert.equal(saved.actic.work['diag-0'].solved, true);
  assert.equal(saved.actic.work['extra-' + extra.indicator].solved, true);
  assert.deepEqual(saved.actic.selections['study-' + extra.indicator], [1]);
  assert.equal(saved.actic.history.length, 1);
  assert.equal(saved.actic.history[0].form, 'A');
  assert.equal(saved.actic.evidence[key].count, 2);
  assert.ok(saved.actic.evidence[key].independent);
  assert.equal(saved.actic.active, undefined);
  assert.equal(saved.state.exams.length, 1);
  assert.equal(saved.state.track, 'actic');
  await file(page, JSON.stringify(saved));
  await confirmRestore(page);
  await page.getByText(/Aquest navegador ja té dades/).waitFor();
  assert.equal((await read(page)).active.id, d.id);
  assert.equal((await profile(page)).exams.length, 1);
  console.log(
    'pista, cas B, represa, prova tancada exportada, prova en curs exclosa i perfil existent protegit · OK',
  );
  await close();
  return saved;
}

async function restore(browser, base, saved) {
  const { page, banks, close } = await fresh(browser, 390);
  await recover(page, base);
  await file(
    page,
    JSON.stringify({
      ...saved,
      actic: { ...saved.actic, history: [...saved.actic.history, ...saved.actic.history] },
    }),
  );
  await page.getByText(/No s’ha pogut llegir una còpia compatible/).waitFor();
  assert.equal(await button(page, 'Confirma la restauració').count(), 0);
  assert.equal(await read(page), null);
  assert.ok(!(await profile(page)));
  await file(page, JSON.stringify(saved));
  await confirmRestore(page);
  await head(page, /La ciutat\s*connectada/).waitFor();
  assert.deepEqual(await read(page), saved.actic);
  assert.match(await page.locator('.ac-summary').innerText(), /59 h 30 min/);
  await open(page, base, 'profile');
  await head(page, 'Perfil i progrés').waitFor();
  assert.match(await page.locator('.ac-credit').innerText(), /1 bloc convalidat/);
  await page.locator('.ac-credit summary').click();
  await page.getByRole('button', { name: /^Convalida el bloc / }).click();
  assert.match(await page.locator('.ac-credit').innerText(), /2 blocs convalidats/);
  console.log('Convalidació i bloc tornat al pla restaurats amb la còpia JSON · OK');
  assert.equal((await profile(page)).exams.length, 1);
  assert.equal(banks.size, 0);
  await open(page, base, 'exam');
  await head(page, 'Simulacres').waitFor();
  assert.equal(await page.getByRole('timer').count(), 0);
  assert.equal(banks.size, 0);
  await close();
  console.log('còpia danyada rebutjada i restauració exacta en perfil buit sense carregar cap banc · OK');
}
async function legacy(browser, base, saved) {
  const { page, close } = await fresh(browser);
  await recover(page, base);
  const previous = {
    version: 4,
    state: { ...saved.state, track: 'opo', xp: 85, exams: [], lessons: { op1m1: true }, achievements: {} },
  };
  await file(page, JSON.stringify(previous));
  await confirmRestore(page);
  await page.locator('html[lang=es] main h1').first().waitFor();
  assert.equal((await profile(page)).track, 'opo');
  assert.equal((await profile(page)).xp, 85);
  assert.equal((await profile(page)).lessons.op1m1, true);
  assert.equal(await read(page), null);
  await open(page, base);
  assert.equal((await profile(page)).lessons.op1m1, true);
  await close();
  console.log('perfil anterior de la versió 4 sense llibreta ACTIC, retorn a oposicions i canvi de curs · OK');
}
async function quota(browser, base) {
  const { page, close } = await fresh(browser);
  await page.addInitScript(() => {
    const write = Storage.prototype.setItem;
    Storage.prototype.setItem = function (key, value) {
      if (key === 'alertopolis:actic:v1') throw new DOMException('Full', 'QuotaExceededError');
      return write.call(this, key, value);
    };
  });
  await open(page, base, 'learn/ac1m1?objectiu=1.1.1&pas=solo');
  await page.getByText('No es poden desar els canvis en aquest navegador.').waitFor();
  await button(page, 'Demana una pista').click();
  await page.getByRole('link', { name: 'Descarrega una còpia del progrés', exact: true }).click();
  const data = await download(page);
  assert.ok(data.actic.work['solo-1.1.1-0'].helped);
  assert.equal(await read(page), null);
  await close();
  console.log('quota esgotada, avís i descàrrega del treball de la sessió · OK');
}
run(async (browser, base, data) => {
  const saved = await original(browser, base, data);
  await restore(browser, base, saved);
  await legacy(browser, base, saved);
  await quota(browser, base);
}).catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
