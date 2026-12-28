// Real lesson and challenge controls, synthetic learner. No evaluation answers
// or profile records are injected. The local browser never needs a real account.
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const {
  run,
  open,
  fresh,
  button,
  head,
  respond,
  read,
  profile,
  widthOK,
} = require('./lib/actic-browser.cjs');

async function guide(page) {
  await page.getByRole('link', { name: 'Guia i fitxers', exact: true }).click();
  await head(page, 'Guia de l’ACTIC avançat').waitFor();
  assert.equal(await page.locator('.ac-print section ol li').count(), 208);
  for (const file of ['quadern-actic-3.pdf', 'practiques-actic-3.zip']) {
    const link = page.locator('.ac-print a[download][href$="' + file + '"]');
    const [download] = await Promise.all([page.waitForEvent('download'), link.click()]);
    assert.equal(download.suggestedFilename(), file);
    const bytes = await fs.readFile(await download.path());
    assert.ok(bytes.equals(await fs.readFile(path.join(__dirname, '../public/actic', file))));
    await download.delete();
  }
  await page.emulateMedia({ media: 'print' });
  assert.equal(await page.locator('.ac-print a[download]').first().isVisible(), false);
  assert.equal(
    await page.locator('aside.no-print + div').evaluate((el) => getComputedStyle(el).paddingLeft),
    '0px',
  );
  if (process.env.PRINT_GUIDE) await page.pdf({ path: process.env.PRINT_GUIDE, format: 'A4' });
  await page.emulateMedia({ media: 'screen' });
  console.log('guia imprimible, quadern i paquet de pràctiques verificats');
}

async function diagnosis(page, base, questions) {
  await open(page, base, 'placement');
  for (const [i, t] of questions.entries()) {
    await head(page, t.prompt).waitFor();
    await respond(page.locator('.ac section'), t);
    await button(page, 'Comprova la resposta').click();
    await page.getByText('Ho tens.', { exact: true }).waitFor();
    await button(page, i === questions.length - 1 ? 'Veure el resum' : 'Següent →').click();
  }
  await head(page, 'La teva orientació').waitFor();
  assert.equal(
    Object.values((await read(page)).evidence).some((e) => e.independent),
    false,
  );
  assert.equal(Object.keys((await profile(page)).lessons).filter((k) => k.startsWith('ac')).length, 0);
  const summary = await page.locator('.ac-credit').innerText();
  assert.match(summary, /15 blocs convalidats/);
  assert.match(summary, /52 h 20 min/);
  assert.match(summary, /11 setmanes/);
  console.log('diagnosi 15/15, 7 h 40 min convalidades sense atorgar pràctiques');
}
async function materials(page, mission, ref) {
  const files = page.locator('.ac-files a[download]');
  const summary = page.getByText('Fitxers de pràctica opcionals', { exact: true });
  await summary.click();
  await files.first().waitFor();
  assert.equal(await files.count(), ref.files.length + 1);
  for (const [i, link] of (await files.all()).entries()) {
    const [download] = await Promise.all([page.waitForEvent('download'), link.click()]);
    const file = download.suggestedFilename();
    const bytes = await fs.readFile(await download.path());
    const body = bytes.toString('utf8').replaceAll('\r\n', '\n').trim();
    if (i === ref.files.length) {
      assert.equal(file, 'guia-' + mission.id + '.txt');
      assert.ok(body.includes(ref.solution));
    } else {
      const data = ref.files[i];
      assert.equal(file, data.name);
      if (data.body) assert.equal(body, data.body);
      else {
        const original = await fs.readFile(path.join(__dirname, '../public/actic/reserves.xlsx'));
        assert.ok(bytes.equals(original));
      }
    }
    await download.delete();
  }
  await page.getByText('Compara la feina amb la solució comentada', { exact: true }).click();
  await button(page, 'Ho he pogut justificar').click();
  await page.getByText(/Has indicat que has resolt/).waitFor();
  await widthOK(page, 'fitxers ' + mission.code);
  assert.equal((await read(page)).evidence['ACTIC-2026/N3/' + ref.focus].independent, 0);
  await summary.click();
}
async function simulator(page, m, lab) {
  const box = page.locator('.ac-experiment');
  if (!(await box.evaluate((el) => el.open))) await box.locator(':scope > summary').click();
  await box.getByText(lab.objective[0], { exact: false }).first().waitFor();
  await box.getByRole('button', { name: 'Fixa el resultat per comparar' }).click();
  await box.getByText('Referència guardada', { exact: false }).first().waitFor();
  const field = box.locator('select,input').first();
  const adjust = await field.evaluate((el) => (el.tagName === 'SELECT' ? 'select' : el.type));
  if (adjust === 'select') await field.selectOption('1');
  else if (adjust === 'range') await field.press('ArrowRight');
  else await field.click();
  await button(page, 'Desfés l’últim canvi').click();
  await widthOK(page, 'simulador ' + m.code);
  await button(page, /Prova la segona situació/).click();
  await box.getByText(lab.objective[1], { exact: false }).first().waitFor();
  await widthOK(page, 'variant ' + m.code);
  await button(page, /Recupera la primera situació/).click();
  await box.getByText('Referència guardada', { exact: false }).first().waitFor();
}
async function station(page, base, m, a, task) {
  await open(page, base, 'learn/' + m.id + '?objectiu=' + a.code + '&pas=solo');
  await head(page, a.title).waitFor();
  if (a.code === '1.3.2') {
    for (const label of [
      'Retallo els espais dels extrems i unifico majúscules',
      'Persona i sessió',
      'Aparto la fila per revisar-la',
      'A tota la taula a mesura que creix',
    ]) {
      await page.getByRole('radio', { name: label, exact: true }).check();
    }
    await button(page, 'Afegeix la nova fila').click();
    await button(page, 'Comprova el recompte').click();
    await page.getByText('Resolució autònoma', { exact: true }).waitFor();
  } else {
    await head(page, 'Cas autònom A').waitFor();
    await page.locator('.ac-decision').first().waitFor();
    await page.locator('.ac-work').evaluate(async (root, choices) => {
      for (const [i, row] of choices.entries()) {
        const field = root.querySelectorAll('fieldset.ac-decision')[i];
        const label = [...field.querySelectorAll('label')].find((l) => l.textContent.trim() === row[3][0]);
        if (!label) throw Error('Falta una opció de la decisió ' + i);
        label.querySelector('input').click();
        await new Promise((resolve) => setTimeout(resolve, 0));
      }
    }, task.choices);
    await button(page, 'Comprova la proposta').click();
    await page.getByText('Proposta resolta amb autonomia', { exact: true }).waitFor();
  }
  const b = await read(page);
  for (const outcome of a.outcomes)
    assert.ok(b.evidence['ACTIC-2026/N3/' + outcome.key]?.independent, outcome.key);
  await widthOK(page, a.code);
}
async function challenge(page, base, d, data) {
  await open(page, base, 'boss/' + d.id);
  await head(page, d.challenge).waitFor();
  for (const [title, tasks] of [
    ['Solució', data.build],
    ['Canvi de condicions', data.adjust],
    ['Justificació', data.argue],
  ]) {
    await button(page, title + ' →').click();
    await head(page, title).waitFor();
    for (const [i, task] of tasks.entries()) await respond(page.locator('.ac-part').nth(i), task);
    await widthOK(page, d.name + ' ' + title);
  }
  await button(page, 'Comprova el repte').click();
  await head(page, /100 % · Repte superat/).waitFor();
  await page.locator('.ac-rules input').first().check();
  const xp = (await profile(page)).xp;
  await page.reload({ waitUntil: 'domcontentloaded' });
  await head(page, /100 % · Repte superat/).waitFor();
  assert.ok(await page.locator('.ac-rules input').first().isChecked());
  assert.equal((await profile(page)).xp, xp);
  console.log('repte', d.name, 'correcte');
}

run(async (browser, base, data) => {
  const { page, banks, close } = await fresh(browser, 390);
  const stations = Object.assign(
    {},
    ...(await Promise.all(Object.values(data.loadStations).map((get) => get()))),
  );
  await open(page, base);
  await guide(page);
  if (process.argv.includes('--guide')) {
    assert.equal(banks.size, 0);
    return close();
  }
  await diagnosis(page, base, data.DIAGNOSIS);
  let files = 0,
    steps = 0;
  for (const d of data.DISTRICTS) {
    for (const m of data.MISSIONS.filter((m) => m.sectionId === d.id)) {
      await page.setViewportSize({ width: [320, 390, 1366][(steps + d.num) % 3], height: 840 });
      await open(page, base, 'learn/' + m.id);
      await head(page, m.title).waitFor();
      await simulator(page, m, data.labs[m.code]);
      await materials(page, m, data.materials[m.code]);
      files += data.materials[m.code].files.length;
      for (const a of m.aims) {
        await station(page, base, m, a, stations[a.code]);
        steps += a.outcomes.length;
      }
      await page.getByText(/^Missió completada/).waitFor();
      await page.waitForFunction(
        (id) => JSON.parse(localStorage.getItem('intelforge-v1')).state.lessons[id],
        m.id,
      );
      console.log(m.code, steps, 'objectius', files, 'fitxers i guies');
    }
    await open(page, base);
    await head(page, d.challenge).waitFor();
    await page.getByRole('link', { name: 'Ves al repte', exact: true }).waitFor();
    await challenge(page, base, d, data.CHALLENGES[d.id]);
  }
  await open(page, base);
  await head(page, 'Has completat les 19 missions i els 5 reptes').waitFor();
  await page.getByRole('link', { name: 'Repassa els errors', exact: true }).click();
  await page.getByText(/^Has resolt 208 de 208/).waitFor();
  const state = await profile(page);
  assert.equal(data.MISSIONS.filter((m) => state.lessons[m.id]).length, 19);
  assert.equal(banks.size, 0, 'banc de prova carregat durant la pràctica');
  assert.equal(files, 41);
  await close();
  console.log('208 objectius, 19 missions, 38 situacions, 5 reptes, 41 fitxers i 19 guies · OK');
});
