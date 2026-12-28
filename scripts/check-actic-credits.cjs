// A fresh local learner profile. Exercise the same controls a student would use.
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

const link = (scope, name) => scope.getByRole('link', { name, exact: true });
async function solve(page, task, miss = false) {
  await head(page, task.prompt).waitFor();
  await respond(page.locator('.ac section').first(), task, miss);
  await button(page, 'Comprova la resposta').click();
  await page.getByText(miss ? 'Val la pena practicar aquest pas.' : 'Ho tens.', { exact: true }).waitFor();
}

async function firstCredit(browser, base, data) {
  const { page, banks, close } = await fresh(browser, 360);
  try {
    await open(page, base);
    await link(page, 'Comença la diagnosi').click();
    await solve(page, data.DIAGNOSIS[0]);
    assert.match(await page.locator('.ac').innerText(), /Bloc convalidat · 30 min/);
    await button(page, 'Resum').click();
    await head(page, 'La teva orientació').waitFor();
    assert.match(await page.locator('.ac').innerText(), /59 h 30 min/);
    await widthOK(page, 'resum de la diagnosi');
    await page.reload({ waitUntil: 'domcontentloaded' });
    await head(page, 'La teva orientació').waitFor();
    assert.match(await page.locator('.ac').innerText(), /59 h 30 min/);
    assert.equal((await profile(page)).xp, 0);
    assert.equal(Object.keys((await profile(page)).lessons).length, 0);
    assert.equal(banks.size, 0);
    console.log('Primer encert, 30 min convalidats, recàrrega sense XP ni lliçons artificials · OK');
    await open(page, base);
    assert.match(await page.locator('.ac-summary').innerText(), /59 h 30 min/);
    const m = data.MISSIONS[0];
    await open(page, base, 'section/' + m.sectionId);
    assert.match(await page.locator('ol .ac-row').first().innerText(), /1 h 30 min/i);
    await open(page, base, 'learn/' + m.id + '?objectiu=1.1.1&pas=solo');
    const onward = page.getByRole('link', { name: /^Bloc següent ·/ });
    await onward.waitFor();
    assert.ok((await onward.getAttribute('href')).includes('objectiu=' + m.aims[2].code));
    await open(page, base, 'learn/' + m.id + '?objectiu=1.1.3&pas=demo');
    assert.match(await page.locator('.ac-work').innerText(), /Bloc convalidat/);
    await open(page, base, 'learn/' + m.id);
    await head(page, m.aims[0].title).waitFor();
    await link(page, 'Comprova si pots convalidar aquest bloc').click();
    const first = data.EXTENDED_DIAGNOSIS.find((t) => t.indicator === m.aims[0].code);
    await head(page, first.prompt).waitFor();
    await button(page, 'Omet aquesta activitat').click();
    const select = page.getByRole('combobox', { name: 'Tria un bloc' });
    await select.selectOption(first.indicator);
    await head(page, first.prompt).waitFor();
    await solve(page, first);
    assert.ok(
      (await select.locator('option:checked').innerText()).startsWith(first.indicator + ' · Convalidat'),
    );
    await button(page, 'Resum').click();
    await head(page, 'La teva orientació').waitFor();
    assert.match(await page.locator('.ac-credit').innerText(), /2 blocs convalidats/);
    await open(page, base, 'learn/' + m.id);
    await head(page, m.aims[2].title).waitFor();
    assert.equal(banks.size, 0);
    console.log(
      'Mapa, districte, consulta voluntària, diagnosi des de la missió i represa al primer bloc pendent · OK',
    );
    const practice = await data.loadStations[m.sectionId]();
    for (const a of m.aims.slice(2)) {
      await open(page, base, 'learn/' + m.id + '?objectiu=' + a.code + '&pas=solo');
      await head(page, 'Cas autònom A').waitFor();
      for (const [j, row] of practice[a.code].choices.entries()) {
        await page
          .locator('.ac-decision')
          .nth(j)
          .getByRole('radio', { name: row[3][0], exact: true })
          .check();
      }
      await button(page, 'Comprova la proposta').click();
      await page.getByText('Proposta resolta amb autonomia', { exact: true }).waitFor();
    }
    await page.getByText(/^Missió coberta amb convalidacions/).waitFor();
    const evidence = (await read(page)).evidence;
    assert.ok(!(await profile(page)).lessons[m.id]);
    await open(page, base);
    assert.match(await page.locator('.ac-summary').innerText(), /1 \/ 19/);
    await link(page, 'Revisa les convalidacions').click();
    await page.locator('.ac-credit summary').click();
    await button(page, 'Torna a incloure el bloc 1.1.3').click();
    await open(page, base);
    assert.match(await page.locator('.ac-summary').innerText(), /0 \/ 19/);
    assert.deepEqual((await read(page)).evidence, evidence);
    await link(page, 'Reprèn la missió ' + m.code).click();
    await head(page, m.title).waitFor();
    assert.equal(await page.locator('#block').innerText(), m.aims[1].title);
    assert.equal(banks.size, 0);
    console.log(
      'Missió coberta amb dues convalidacions i casos autònoms, revisió sense perdre evidències · OK',
    );
  } finally {
    await close();
  }
}

async function partial(browser, base, data) {
  const { page, banks, close } = await fresh(browser, 320);
  try {
    const task = data.EXTENDED_DIAGNOSIS.find((t) => t.kind === 'multiple' && t.rows[0].correct.length > 1);
    const row = task.rows[0];
    const path = 'actic/diagnosi-ampliada?bloc=' + task.indicator;
    await open(page, base, path);
    await head(page, task.prompt).waitFor();
    await widthOK(page, 'ampliació a 320 px');
    const box = page.getByRole('checkbox', { name: row.options[row.correct[0]], exact: true });
    await box.focus();
    await page.keyboard.press('Space');
    assert.equal(await box.isChecked(), true);
    await link(page, 'Deixa la diagnosi per a més tard').click();
    const resume = link(page, 'Amplia la diagnosi');
    await resume.waitFor();
    assert.ok((await resume.getAttribute('href')).includes('bloc=' + task.indicator));
    await resume.click();
    await head(page, task.prompt).waitFor();
    assert.equal(await box.isChecked(), true);
    await button(page, 'Omet aquesta activitat').click();
    await button(page, 'Resum').click();
    await head(page, 'La teva orientació').waitFor();
    assert.match(await page.locator('.ac-credit').innerText(), /60 h/);
    await open(page, base, path);
    await page.reload({ waitUntil: 'domcontentloaded' });
    await head(page, task.prompt).waitFor();
    assert.equal(await box.isChecked(), true);
    await button(page, 'Comprova la resposta').click();
    await page.getByText('Val la pena practicar aquest pas.', { exact: true }).waitFor();
    assert.equal(await button(page, 'Comprova la resposta').count(), 0);
    const work = (await read(page)).work['extra-' + task.indicator];
    assert.equal(work.checked, true);
    assert.equal(work.solved, false);
    await button(page, 'Resum').click();
    await head(page, 'La teva orientació').waitFor();
    assert.match(await page.locator('.ac-credit').innerText(), /0 blocs convalidats/);
    assert.match(await page.locator('.ac-credit').innerText(), /60 h/);
    await open(page, base, 'errors');
    const aim = data.MISSIONS.flatMap((m) => m.aims).find((a) => a.code === task.indicator);
    await head(page, aim.title).waitFor();
    assert.equal(banks.size, 0);
    console.log(
      'Omissió i esborrany amb teclat, resposta parcial sense convalidació i derivació al repàs · OK',
    );
  } finally {
    await close();
  }
}

async function finish(page, tasks) {
  for (const [i, task] of tasks.entries()) {
    await solve(page, task);
    await button(page, i === tasks.length - 1 ? 'Veure el resum' : 'Següent →').click();
  }
  await head(page, 'La teva orientació').waitFor();
}

async function extended(browser, base, data) {
  const { page, banks, close } = await fresh(browser, 360);
  try {
    await open(page, base);
    await link(page, 'Comença la diagnosi').click();
    await finish(page, data.DIAGNOSIS);
    const summary = page.locator('.ac-credit');
    assert.match(await summary.innerText(), /15 blocs convalidats/);
    assert.match(await summary.innerText(), /52 h 20 min/);
    assert.match(await summary.innerText(), /11 setmanes/);
    assert.equal(await link(page.locator('.ac section'), 'Amplia la diagnosi').count(), 1);
    await link(page, 'Amplia la diagnosi').click();
    await head(page, 'Diagnosi ampliada').waitFor();
    await widthOK(page, 'diagnosi ampliada');
    await finish(page, data.EXTENDED_DIAGNOSIS);
    assert.match(await summary.innerText(), /70 blocs convalidats/);
    assert.match(await summary.innerText(), /24 h/);
    assert.match(await summary.innerText(), /5 setmanes/);
    const firstChallenge = page.locator('.ac section a[href="#/boss/' + data.DISTRICTS[0].id + '"]');
    assert.equal(await firstChallenge.count(), 1);
    await summary.locator('summary').click();
    const code = data.DIAGNOSIS[0].indicator;
    await button(page, 'Torna a incloure el bloc ' + code).click();
    assert.match(await summary.innerText(), /24 h 30 min/);
    await page.reload({ waitUntil: 'domcontentloaded' });
    await head(page, 'La teva orientació').waitFor();
    assert.match(await summary.innerText(), /69 blocs convalidats/);
    await summary.locator('summary').click();
    await button(page, 'Convalida el bloc ' + code).click();
    assert.match(await summary.innerText(), /70 blocs convalidats/);
    await widthOK(page, 'llista de convalidacions');
    assert.equal((await profile(page)).xp, 0);
    assert.equal(Object.keys((await profile(page)).lessons).length, 0);
    assert.equal(
      Object.values((await read(page)).evidence).some((e) => e.independent),
      false,
    );
    assert.equal(banks.size, 0);
    console.log('15 + 55 encerts, 24 h, reversió i persistència sense XP ni casos independents · OK');
    await open(page, base);
    const map = await page.locator('.ac-summary').innerText();
    assert.match(map, /24 h/);
    assert.match(map, /19 \/ 19/);
    assert.match(map, /0 \/ 5/);
    assert.equal(await link(page, 'Ves al repte').count(), 1);
    const cal = page.locator('details').filter({ hasText: 'Calendari orientatiu' });
    await cal.locator('summary').click();
    assert.equal(await cal.locator('ol li').count(), 5);
    assert.doesNotMatch(await cal.innerText(), /1\.1 ·/);
    await widthOK(page, 'calendari reduït');
    await page.setViewportSize({ width: 1366, height: 850 });
    await open(page, base, 'profile');
    await head(page, 'Perfil i progrés').waitFor();
    assert.match(await page.locator('.ac').innerText(), /19 de 19 missions cobertes/);
    assert.match(await page.locator('.ac').innerText(), /0 \/ 208/);
    assert.equal(await page.getByText('Fita assolida', { exact: true }).count(), 0);
    assert.match(await page.locator('.ac-credit').innerText(), /24 h/);
    for (const d of data.DISTRICTS) {
      const n = data.MISSIONS.filter((m) => m.sectionId === d.id).length;
      const nav = page
        .getByRole('navigation', { name: 'Navegació del curs' })
        .locator('a[href="#/section/' + d.id + '"]')
        .first();
      assert.ok((await nav.innerText()).includes(n + '/' + n));
    }
    await open(page, base, 'print/index');
    await head(page, 'Guia de l’ACTIC avançat').waitFor();
    assert.match(await page.locator('.ac-print').innerText(), /24 h/);
    assert.equal(await page.locator('.ac-print h3').filter({ hasText: 'Convalidat' }).count(), 70);
    assert.equal(await page.locator('.ac-print details ol li').count(), 5);
    assert.equal(banks.size, 0);
    console.log('19 missions cobertes, 5 setmanes, reptes pendents, perfil, navegació i guia adaptats · OK');
  } finally {
    await close();
  }
}

run(async (browser, base, data) => {
  await partial(browser, base, data);
  await firstCredit(browser, base, data);
  await extended(browser, base, data);
});
