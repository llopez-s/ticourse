// A learner can use the same local profile for all four itineraries. The second
// context should get a different ten-minute recommendation without shared state.
const assert = require('node:assert/strict');
const {
  run,
  open,
  fresh,
  read,
  profile,
  button,
  head,
  respond,
  widthOK,
} = require('./lib/actic-browser.cjs');

async function active(page, track) {
  const language = track === 'actic' ? 'ca' : 'es';
  await page.locator('html[lang="' + language + '"]').waitFor({ state: 'attached' });
  await page
    .locator('[data-track="' + track + '"][aria-selected="true"]:visible')
    .first()
    .waitFor();
  assert.equal((await profile(page)).track, track);
  await widthOK(page, track);
}

async function recommend(page, base, data, code) {
  const i = data.DIAGNOSIS.findIndex((q) => q.indicator === code);
  const title = data.MISSIONS.flatMap((m) => m.aims).find((a) => a.code === code).title;
  await open(page, base);
  await page.getByRole('link', { name: 'Comença la diagnosi' }).click();
  await button(page, 'Activitat ' + (i + 1) + ', pendent').click();
  const task = data.DIAGNOSIS[i];
  await head(page, task.prompt).waitFor();
  await respond(page.locator('.ac section'), task, true);
  await button(page, 'Comprova la resposta').click();
  await page.getByText('Val la pena practicar aquest pas.', { exact: true }).waitFor();
  await page.getByRole('link', { name: 'Deixa la diagnosi per a més tard' }).click();
  const planner = page.locator('.ac-planner');
  await button(planner, '10 min').click();
  const suggestion = planner.getByRole('link').first();
  const expected = 'objectiu=' + code + '&pas=guide';
  assert.ok((await suggestion.getAttribute('href')).includes(expected));
  assert.equal(await planner.getByRole('link').count(), 1);
  assert.ok((await suggestion.innerText()).includes(title));
  await button(planner, 'Canvia la proposta').click();
  assert.ok(!(await suggestion.getAttribute('href')).includes(expected));
  await page.reload({ waitUntil: 'domcontentloaded' });
  await planner.locator('button[aria-pressed=true]').waitFor();
  assert.equal(await planner.locator('button[aria-pressed=true]').innerText(), '10 min');
  assert.ok((await suggestion.getAttribute('href')).includes(expected));
  const outline = await planner.ariaSnapshot();
  assert.ok(outline.includes(title));
  await open(page, base, 'errors');
  await head(page, title).waitFor();
  await page.getByRole('link', { name: 'Recupera el pas', exact: true }).click();
  await head(page, title).waitFor();
  assert.ok(page.url().includes(expected));
  assert.equal((await read(page)).evidence['ACTIC-2026/N3/' + code].independent, 0);
  assert.equal(Object.keys((await read(page)).evidence).length, 1);
  console.log(code, '· 10 min, orientació, alternativa, recàrrega i llibreta verificades');
}

async function tour(page, base, track, lesson) {
  await page.goto(base + '#/learn/' + lesson, { waitUntil: 'domcontentloaded' });
  await page.locator('[data-lesson-contents]').waitFor();
  await active(page, track);
  await page.goto(base + '#/placement');
  await head(page, /Qué te puedes saltar/).waitFor();
  await active(page, track);
  await page.goto(base + '#/errors');
  await head(page, 'Cuaderno de errores').waitFor();
  await active(page, track);
  await page.goto(base + '#/exam');
  if (track === 'secplus')
    await page
      .getByText(/Tres formas de 90 elementos/)
      .first()
      .waitFor();
  else await button(page, /Simulacro completo/).waitFor();
  await active(page, track);
  console.log(track, '· accés directe, diagnosi, llibreta i examen en castellà');
}

run(async (browser, base, data) => {
  const a = await fresh(browser, 390);
  const b = await fresh(browser, 1366);
  await recommend(a.page, base, data, '1.3.2');
  await recommend(b.page, base, data, '4.2.4');
  const page = a.page;
  await open(page, base, 'cards');
  await button(page, 'Mostra la resposta').click();
  await page.getByRole('status').filter({ hasText: /.+/ }).first().waitFor();
  await button(page, /^Bé ·/).click();
  await button(page, 'Mostra la resposta').waitFor();
  const cards = (await profile(page)).srs;
  assert.equal(Object.keys(cards).length, 1);
  const work = await read(page);
  for (const [id, lesson] of [
    ['gcti', 's1m2'],
    ['opo', 'op3m2'],
    ['secplus', 'sp2m3'],
  ]) {
    await tour(page, base, id, lesson);
  }
  await page.goto(base + '#/learn/ac1m3?objectiu=1.3.2&pas=guide');
  await page.locator('.ac-sheet').waitFor();
  await active(page, 'actic');
  await open(page, base, 'exam');
  await button(page, 'Prepara el simulacre A').waitFor();
  await active(page, 'actic');
  assert.deepEqual((await read(page)).evidence, work.evidence);
  assert.deepEqual((await profile(page)).srs, cards);
  assert.ok(!(await read(b.page)).evidence['ACTIC-2026/N3/1.3.2']);
  assert.equal(a.banks.size + b.banks.size, 0);
  console.log('ACTIC · retorn en català, targeta i progrés conservats, cap banc descarregat');
  await a.close();
  await b.close();
});
