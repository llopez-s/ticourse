// End-to-end learning checks. Always works on two isolated temporary profiles.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const key = 'alertopolis:actic:v1';
(async () => {
  const server = process.argv[2] ? null : await (await import('vite')).preview({ preview: { host: '127.0.0.1' } });
  const base = process.argv[2] || server.resolvedUrls.local[0];
  assert.ok(['127.0.0.1', 'localhost'].includes(new URL(base).hostname));
  const browser = await chromium.launch({ executablePath: process.env.CH });
  try {
    for (const assisted of [true, false]) {
      const page = await browser.newPage({ viewport: { width: assisted ? 390 : 1366, height: 840 } });
      page.setDefaultNavigationTimeout(120000);
      page.setDefaultTimeout(90000);
      const errors = [];
      page.on('pageerror', (err) => {
        errors.push(err.message);
        console.error(err.message);
      });
      page.on('request', (req) => {
        if (/\/(?:exam[A-BX-Z]|extraPool|bank[A-BX-Z])-/.test(req.url())) errors.push('early exam bank');
      });
      const read = () => page.evaluate((k) => JSON.parse(localStorage.getItem(k)), key);
      const button = (name) => page.getByRole('button', { name });
      const choose = async (name) => page.getByRole('radio', { name, exact: true }).check();
      const sheet = page.locator('.ac-sheet');
      const heading = page.getByRole('heading', { name: 'Reserves que no quadren' });
      if (assisted) {
        await page.goto(base, { waitUntil: 'domcontentloaded' });
        await page.locator('[data-track=actic]:visible').first().click();
        await page.getByRole('heading', { name: /La ciutat/ }).waitFor();
        await page.locator('main a[href="#/section/ac1"]').click();
        await page.locator('main a[href="#/learn/ac1m3"]').click();
      } else await page.goto(base + '#/learn/ac1m3');
      await heading.waitFor();
      assert.equal(await page.locator('html').getAttribute('lang'), 'ca');
      await sheet.getByText('2 vàlides').waitFor();
      await choose('La persona i la sessió');
      await sheet.getByText('3 vàlides').waitFor();
      await button('Configura una regla').click();
      await choose('Retallo els espais dels extrems i unifico majúscules');
      await choose('Persona i sessió');
      if (assisted) {
        await choose('Compto la primera aparició');
        await button('Comprova el recompte').click();
        await page.getByText('Revisa la regla', { exact: true }).waitFor();
        await button('Repassa el nivell 2').press('Enter');
        await page.getByRole('dialog').getByRole('button', { name: 'Revisa', exact: true }).click();
        await page.keyboard.press('Escape');
        await page.getByRole('dialog').waitFor({ state: 'hidden' });
        assert.ok(await button('Repassa el nivell 2').evaluate((el) => el === document.activeElement));
        assert.ok(await page.getByRole('radio', { name: 'Persona i sessió' }).isChecked());
        await page.reload();
        await heading.waitFor();
        assert.ok(await page.getByRole('radio', { name: 'Compto la primera aparició' }).isChecked());
        assert.ok((await read()).evidence['ACTIC-2026/N2/1.3.2']);
      }
      await choose('Aparto la fila per revisar-la');
      await button('Comprova el recompte').click();
      await page.getByText('Resolució amb suport', { exact: true }).waitFor();
      await button('Prova-ho sense ajuda').click();
      for (const round of assisted ? [1, 2] : [1]) {
        await page.getByRole('heading', { name: 'Cas autònom · Llista ' + round }).waitFor();
        const support = assisted && round === 1;
        await choose('Retallo els espais dels extrems i unifico majúscules');
        await choose('Persona i sessió');
        await choose('Aparto la fila per revisar-la');
        if (support) {
          await button('Repassa el nivell 2').click();
          await button('Torna a la tasca').click();
        }
        await choose('A tota la taula a mesura que creix');
        const current = (await read()).selections;
        assert.deepEqual(current['pilot-2-' + (round - 1)]?.slice(0, 4), [1, 3, 2, 2], JSON.stringify(current));
        await button('Afegeix la nova fila').click();
        await button('Comprova el recompte').click();
        await page.getByText(support ? 'Resolució amb suport' : 'Resolució autònoma', { exact: true }).waitFor();
        const data = await read();
        for (const n of [1, 2, 3]) assert.equal(!!data.evidence['ACTIC-2026/N3/1.3.2.' + n].independent, !support);
        if (support) await button('Practica amb una altra llista').click();
      }
      await page.reload();
      await page.getByText('Resolució autònoma', { exact: true }).waitFor();
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth), false);
      for (const id of ['opo', 'secplus', 'gcti', 'actic']) {
        await page
          .locator('[data-track=' + id + ']:visible')
          .first()
          .press('Enter');
        await page.locator('html[lang=' + (id === 'actic' ? 'ca' : 'es') + ']').waitFor();
        await page.locator('main h1').first().waitFor();
      }
      assert.equal((await read()).evidence['ACTIC-2026/N3/1.3.2.1'].recent.at(-1).helped, false);
      assert.deepEqual(errors, []);
      console.log(assisted ? 'Pilot amb suport, retorn i transferència correcta' : 'Pilot autònom correcte');
      await page.close();
    }
  } finally {
    await browser.close();
    if (server) await server.close();
  }
})().catch((err) => {
  console.error(err);
  process.exitCode = 1;
});
