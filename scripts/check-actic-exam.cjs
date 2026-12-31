// Local integration checks. Complete all 300 original exercises through the
// application UI, then separately test the clock, recovery and failed resources.
const assert = require('node:assert/strict');
const {
  run,
  open,
  fresh,
  button,
  head,
  prepare,
  start,
  bankOf,
  respond,
  read,
  profile,
  widthOK,
  bankPath,
} = require('./lib/actic-browser.cjs');
const results = (page) => head(page, 'Resultat i revisió').waitFor();
const list = async (page, base) => {
  await open(page, base, 'exam');
  await head(page, 'Simulacres').first().waitFor();
};
async function sets(browser, base, bank) {
  const { page, banks, close } = await fresh(browser);
  await open(page, base);
  await list(page, base);
  assert.equal(banks.size, 0, 'bank loaded before choosing a test');
  const seen = new Set();
  const scope = page.locator('.ac-live section');
  for (const [turn, form] of ['A', 'B', 'extra', 'extra', 'extra'].entries()) {
    await prepare(page, form);
    if (!turn) assert.deepEqual([...banks], ['A']);
    assert.equal(await page.getByText(/^Ja has vist /).count(), 0);
    const d = await start(page);
    let missed;
    const formats = new Set();
    for (const [i, id] of d.ids.entries()) {
      const task = bank[id];
      assert.ok(!seen.has(id), 'repeated ' + id);
      seen.add(id);
      await head(page, task.prompt).waitFor();
      if (!formats.has(task.kind)) {
        formats.add(task.kind);
        await widthOK(page, id);
        assert.equal(await page.locator('.ac-solution').count(), 0);
      }
      const wrong = !turn && !missed && task.kind === 'single';
      if (wrong) missed = task;
      await respond(scope, task, wrong);
      await button(page, i === 59 ? 'Valida i acaba' : 'Valida').click();
    }
    await results(page);
    const b = await read(page);
    assert.equal(formats.size, 10);
    assert.equal(b.active, undefined);
    assert.equal(b.history.length, turn + 1);
    assert.equal(b.history.at(-1).end, 'validated');
    assert.equal(b.history.at(-1).points, turn ? 570 : 562);
    // Only blocks with every activity right, and never on a lone true/false.
    const byBlock = Map.groupBy(d.ids.map((id) => bank[id]), (task) => task.indicator);
    const proven = [...byBlock].filter(([code]) => (b.selections['proven-' + code] ?? []).includes(1));
    if (!turn) {
      assert.ok(proven.length > 0 && proven.length < byBlock.size);
      assert.ok(proven.every(([, tasks]) => tasks.some((task) => task.kind !== 'boolean')));
      assert.equal(b.selections['proven-' + missed.indicator], undefined);
    }
    console.log('lot', form, 'global', seen.size, 'punts', b.history.at(-1).points);
    if (!turn) {
      const review = page.locator('details').filter({ has: page.locator('.ac-solution') });
      assert.equal(await review.count(), 1);
      await review.locator('summary').click();
      await review.getByRole('link', { name: /Practica l’objectiu/ }).click();
      await page.getByText('Encàrrec de pràctica', { exact: true }).waitFor();
      await open(page, base, 'errors');
      await head(page, 'Llibreta de repàs').waitFor();
      await page
        .getByText(/Has perdut punts al simulacre/)
        .first()
        .waitFor();
      assert.equal(banks.has('B'), false);
      await list(page, base);
    } else {
      await button(page, '← Totes les proves').click();
    }
  }
  assert.equal(seen.size, 300);
  assert.equal((await profile(page)).exams.filter((e) => e.track === 'actic').length, 5);
  await prepare(page, 'extra');
  await page.getByText(/Ja has vist 60/).waitFor();
  await close();
}

async function recovery(browser, base, bank) {
  const { page, close } = await fresh(browser, 390);
  await page.clock.install();
  await open(page, base);
  await list(page, base);
  await prepare(page, 'B');
  const d = await start(page, 125);
  const jump = async (i) => {
    await page.locator('.ac-numbers button').nth(i).click();
    await head(page, bank[d.ids[i]].prompt).waitFor();
  };
  const pos = d.ids.findIndex((id) => bank[id].kind === 'steps');
  const task = bank[d.ids[pos]];
  await jump(pos);
  const wrong = task.rows[0].options[1];
  await button(page, wrong).click();
  await button(page, wrong).click();
  await page.getByText(/Et queden 1 intent|Et queda 1 intent/).waitFor();
  await button(page, /Marca per revisar/).click();
  const options = await page.locator('.ac-sim button').allTextContents();
  await page.clock.fastForward(63000);
  await page.reload({ waitUntil: 'domcontentloaded' });
  await head(page, task.prompt).waitFor();
  const active = (await read(page)).active;
  assert.deepEqual(active.ids, d.ids);
  assert.equal(active.started, d.started);
  assert.deepEqual(active.flagged, [pos]);
  assert.equal(active.cursor, pos);
  assert.equal(active.saved[pos].tries[0], 2);
  assert.deepEqual(await page.locator('.ac-sim button').allTextContents(), options);
  assert.ok(Number((await page.getByRole('timer').innerText()).split(':')[0]) <= 123);
  await button(page, wrong).click();
  await head(page, task.rows[1].label).waitFor();
  assert.equal((await read(page)).active.saved[pos].tries[0], 3);
  await jump(d.ids.findIndex((id) => bank[id].kind === 'pair'));
  await jump(pos);
  await head(page, task.rows[1].label).waitFor();
  const s = d.ids.findIndex((id) => bank[id].kind === 'single');
  await jump(s);
  const row = bank[d.ids[s]].rows[0];
  await page.getByLabel(row.options[0], { exact: true }).check();
  await jump(pos);
  await jump(s);
  await page.getByLabel(row.options[1], { exact: true }).check();
  const captured = (await read(page)).active;
  assert.deepEqual(captured.saved[s].picks, [[0]]);
  assert.deepEqual(captured.edit.picks, [[1]]);
  await open(page, base, 'actic');
  await head(page, 'Simulacre pendent').waitFor();
  await page.clock.fastForward(125 * 60_000);
  await open(page, base, 'exam');
  await results(page);
  const b = await read(page);
  assert.equal(b.history.length, 1);
  assert.equal(b.history[0].points, 8);
  assert.equal(b.history[0].closed, d.started + 125 * 60_000);
  assert.equal(b.history[0].end, 'timeout');
  await page.reload({ waitUntil: 'domcontentloaded' });
  await button(page, 'Revisa les respostes').click();
  await results(page);
  assert.equal((await read(page)).history.length, 1);
  assert.equal((await profile(page)).exams.filter((e) => e.track === 'actic').length, 1);
  console.log('represa, tercer intent, ordre, 125 min, caducitat, edició pendent i resultat únic · OK');
  await close();
}

async function unavailable(browser, base) {
  const { page, close } = await fresh(browser, 320);
  await open(page, base);
  await page.route(bankPath, (r) => r.abort('failed'));
  await list(page, base);
  await button(page, 'Prepara el simulacre A').click();
  await page.getByText(/No s’han pogut preparar les 60/).waitFor();
  assert.equal((await read(page))?.active, undefined);
  await page.getByRole('link', { name: /pràctica curta/ }).click();
  await head(page, 'Reserves que no quadren').waitFor();
  await close();
  console.log('sense banc disponible · rellotge aturat i pràctica accessible');
}

run(async (browser, base, data) => {
  const bank = bankOf(data);
  await unavailable(browser, base);
  await recovery(browser, base, bank);
  if (!process.argv.includes('--clock-only')) await sets(browser, base, bank);
});
