// Mission and district tests, second chances and credit from a challenge, driven
// through the rendered controls with fresh local profiles.
// Usage: node scripts/check-actic-validation.cjs [local URL] [previous dist directory]
// The optional directory is a build that already includes ACTIC: a copy with test
// results must load there unchanged and come back with every credit.
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const { run, open, fresh, read, profile, button, head, respond, widthOK } = require('./lib/actic-browser.cjs');

const text = (page) => page.locator('.ac').innerText();
const link = (page, name) => page.getByRole('link', { name, exact: typeof name === 'string' });
const byCode = (tasks, code) => tasks.find((t) => t.indicator === code);
async function reload(page) {
  await page.reload({ waitUntil: 'domcontentloaded' });
  await page.locator('.ac h1').first().waitFor();
}
// Answer every question of the running test. `miss` lists the positions to fail.
async function answer(page, tasks, miss = [], blank = []) {
  for (const [i, task] of tasks.entries()) {
    await head(page, task.prompt).waitFor();
    if (!blank.includes(i)) {
      const scope = page.locator('.ac section').first();
      // An ordering has no wrong option to pick, so leave these correct.
      await respond(scope, task, miss.includes(i));
    }
    if (i < tasks.length - 1) await button(page, 'Següent →').click();
  }
}

async function secondChance(browser, base, data) {
  const { page, banks, close } = await fresh(browser, 360);
  try {
    const first = data.DIAGNOSIS[0];
    const code = first.indicator;
    const second = byCode(data.SECOND_CHECKS, code);
    await open(page, base, 'actic/diagnosi');
    await head(page, first.prompt).waitFor();
    await respond(page.locator('.ac section').first(), first, true);
    await button(page, 'Comprova la resposta').click();
    await button(page, 'Prova una altra pregunta').click();
    await head(page, second.prompt).waitFor();
    await widthOK(page, 'segona oportunitat');
    // From the mission, a missed block leads straight to the second question.
    await open(page, base, 'learn/ac1m1?objectiu=' + code + '&pas=demo');
    await link(page, 'Torna a provar de convalidar aquest bloc amb una altra pregunta').click();
    await head(page, second.prompt).waitFor();
    await respond(page.locator('.ac section').first(), second);
    await reload(page);
    await head(page, second.prompt).waitFor();
    await button(page, 'Comprova la resposta').click();
    await page.getByText('Ho tens.', { exact: true }).waitFor();
    assert.match(await text(page), /Bloc convalidat · 30 min/);
    assert.equal(await button(page, 'Prova una altra pregunta').count(), 0);
    assert.equal(banks.size, 0);
    console.log('Segona oportunitat des de la diagnosi i la missió, amb recàrrega · OK');
  } finally {
    await close();
  }
}

async function missionTest(browser, base, data) {
  const { page, banks, close } = await fresh(browser, 360);
  try {
    const m = data.MISSIONS.find((x) => x.id === 'ac1m3');
    const all = [...data.DIAGNOSIS, ...data.EXTENDED_DIAGNOSIS];
    const tasks = m.aims.map((a) => byCode(all, a.code));
    await open(page, base, 'learn/' + m.id);
    await link(page, 'Convalida la missió').click();
    await head(page, /Abans de començar · 5 preguntes/).waitFor();
    assert.match(await text(page), /Cal demostrar 4 de 5 blocs/);
    await widthOK(page, 'presentació de la prova');
    await button(page, 'Comença la prova').click();
    await head(page, tasks[0].prompt).waitFor();
    await respond(page.locator('.ac section').first(), tasks[0]);
    // No feedback before the end, and drafts survive a reload.
    assert.doesNotMatch(await text(page), /Ho tens|Val la pena/);
    assert.ok(!(await text(page)).includes(tasks[0].why));
    await reload(page);
    await head(page, tasks[1].prompt).waitFor();
    await button(page, /^Pregunta 1, contestada/).click();
    await answer(page, tasks, [4]);
    await widthOK(page, 'prova de la missió');
    await button(page, 'Corregeix la prova').click();
    await head(page, /4 de 5 blocs · Convalidat/).waitFor();
    await widthOK(page, 'resultat de la prova');
    const saved = await read(page);
    assert.equal(saved.selections['prova-ac1m3'], undefined);
    assert.equal((await profile(page)).xp, 0);
    assert.equal(Object.keys((await profile(page)).lessons).length, 0);
    await open(page, base, 'section/ac1');
    assert.match(await page.locator('ol .ac-row').nth(2).innerText(), /Convalidada/i);
    await open(page, base, 'learn/' + m.id);
    assert.equal(await link(page, 'Convalida la missió').count(), 0);
    await open(page, base, 'errors');
    await head(page, m.aims[4].title).waitFor();
    await open(page, base, 'profile');
    await page.locator('.ac-credit summary').click();
    assert.match(await page.locator('.ac-credit').innerText(), /Inclòs en una prova superada/);
    assert.equal(banks.size, 0);
    console.log('Prova de la missió 4 de 5, sense pistes, represa, repàs del bloc fallat i cap XP · OK');

    // Below the threshold: correct blocks count and only the blank one is asked again.
    const n = data.MISSIONS[0];
    const open4 = n.aims.map((a) => byCode(all, a.code));
    await open(page, base, 'actic/convalida/' + n.id);
    await button(page, 'Comença la prova').click();
    await answer(page, open4, [], [3]);
    await page.getByText(/^1 pregunta en blanc/).waitFor();
    await button(page, 'Corregeix la prova').click();
    await head(page, /3 de 4 blocs · Encara no/).waitFor();
    await head(page, /Un altre intent · 1 pregunta/).waitFor();
    await button(page, 'Torna-ho a provar').click();
    await answer(page, [open4[3]]);
    await button(page, 'Corregeix la prova').click();
    await head(page, /4 de 4 blocs · Convalidat/).waitFor();
    console.log('Resposta en blanc, segon intent amb una sola pregunta i missió convalidada · OK');
  } finally {
    await close();
  }
}

async function districtTest(browser, base, data) {
  const { page, close } = await fresh(browser, 1366);
  try {
    const d = data.DISTRICTS[4];
    const own = data.MISSIONS.filter((m) => m.sectionId === d.id);
    const all = [...data.DIAGNOSIS, ...data.EXTENDED_DIAGNOSIS];
    await open(page, base, 'section/' + d.id);
    await link(page, 'Convalida el districte').click();
    await button(page, 'Comença la prova').click();
    await page.getByText(/Pregunta 1 de 10/i).waitFor();
    const codes = (await read(page)).selections['prova-' + d.id].map((v) =>
      String(v % 1000).split('').join('.'),
    );
    const tasks = codes.map((code) => byCode(all, code));
    const canMiss = tasks.flatMap((t, i) => (t.kind === 'order' ? [] : [i])).slice(0, 2);
    await answer(page, tasks, canMiss);
    await button(page, 'Corregeix la prova').click();
    await head(page, /8 de 10 blocs · Convalidat/).waitFor();
    await open(page, base);
    assert.match(await page.locator('.ac-summary').innerText(), new RegExp(own.length + ' / 19'));
    assert.match(await page.locator('.ac-summary').innerText(), /0 \/ 5/);
    await link(page, 'Proves de convalidació').click();
    await head(page, 'Proves de convalidació').waitFor();
    assert.equal(await page.getByText('Convalidat', { exact: true }).count(), 1 + own.length);
    await page.setViewportSize({ width: 320, height: 800 });
    await widthOK(page, 'llista de proves a 320 px');
    console.log('Prova de districte 8 de 10, missions cobertes i reptes pendents · OK');
  } finally {
    await close();
  }
}

async function challenge(browser, base, data) {
  const { page, close } = await fresh(browser, 1366);
  try {
    const d = data.DISTRICTS[0];
    const c = data.CHALLENGES[d.id];
    const groups = [c.build, c.adjust, c.argue];
    const solve = async () => {
      await button(page, 'Solució →').click();
      for (const [g, tasks] of groups.entries()) {
        for (const [i, task] of tasks.entries()) await respond(page.locator('.ac-part').nth(i), task);
        await button(page, g === 2 ? 'Comprova el repte' : ['Canvi de condicions →', 'Justificació →'][g]).click();
      }
      await page.getByText(/^100 %/).waitFor();
    };
    await open(page, base, 'boss/' + d.id);
    await solve();
    const expected = [...new Set(groups.flat().map((t) => t.indicator))].map((code) => 'proven-' + code).sort();
    const proven = (book) => Object.keys(book.selections).filter((k) => k.startsWith('proven-')).sort();
    assert.deepEqual(proven(await read(page)), expected);
    await open(page, base, 'profile');
    await page.locator('.ac-credit summary').click();
    assert.match(await page.locator('.ac-credit').innerText(), /Encertat en un repte/);
    console.log('Repte al primer intent, ' + expected.length + ' blocs convalidats i origen visible · OK');
  } finally {
    await close();
  }
}

async function previousVersion(browser, base, data) {
  if (!process.argv[3]) return;
  const outDir = path.resolve(process.argv[3]);
  assert.notEqual(outDir, path.resolve('dist'));
  const server = await (
    await import('vite')
  ).preview({ configFile: false, base: '/ticourse/', build: { outDir }, preview: { host: '127.0.0.1' } });
  const older = server.resolvedUrls.local[0];
  const profiles = [await fresh(browser), await fresh(browser)];
  try {
    const { page } = profiles[0];
    const m = data.MISSIONS[2];
    const all = [...data.DIAGNOSIS, ...data.EXTENDED_DIAGNOSIS];
    await open(page, base, 'actic/convalida/' + m.id);
    await button(page, 'Comença la prova').click();
    await answer(page, m.aims.map((a) => byCode(all, a.code)), [4]);
    await button(page, 'Corregeix la prova').click();
    await head(page, /4 de 5 blocs · Convalidat/).waitFor();
    const exportCopy = async (from, url) => {
      await open(from, url, 'profile');
      const [download] = await Promise.all([
        from.waitForEvent('download'),
        button(from, 'Descarrega el progrés en JSON').click(),
      ]);
      const bytes = await fs.readFile(await download.path());
      await download.delete();
      return bytes;
    };
    const restore = async (to, url, buffer) => {
      await to.goto(url + '#/recupera-actic', { waitUntil: 'domcontentloaded' });
      await to
        .locator('input[accept*="json"]')
        .setInputFiles({ name: 'progres.json', mimeType: 'application/json', buffer });
      await Promise.all([
        to.waitForNavigation({ waitUntil: 'domcontentloaded' }),
        button(to, 'Confirma la restauració').click(),
      ]);
      await to.locator('main h1').first().waitFor();
    };
    const saved = await read(page);
    const old = profiles[1].page;
    await restore(old, older, await exportCopy(page, base));
    assert.deepEqual(await read(old), saved);
    // The older version only knows the credits won with its own questions.
    await open(old, older, 'profile');
    await old.getByText('4 blocs convalidats', { exact: true }).waitFor();
    const back = await fresh(browser);
    profiles.push(back);
    await restore(back.page, base, await exportCopy(old, older));
    assert.deepEqual(await read(back.page), saved);
    await open(back.page, base, 'profile');
    await back.page.getByText('5 blocs convalidats', { exact: true }).waitFor();
    console.log('Còpia amb una prova superada oberta a la versió anterior i recuperada sense canvis · OK');
  } finally {
    await Promise.all(profiles.map((p) => p.close()));
    await server.close();
  }
}

run(async (browser, base, data) => {
  // Independent profiles, so the four journeys can share the browser.
  const results = await Promise.allSettled(
    [secondChance, missionTest, districtTest, challenge, previousVersion].map((check) => check(browser, base, data)),
  );
  const failed = results.filter((r) => r.status === 'rejected');
  for (const { reason } of failed) console.error(reason);
  if (failed.length) throw new Error(failed.length + ' recorreguts amb errors');
}).catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
