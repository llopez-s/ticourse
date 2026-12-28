// Local ACTIC routes, rendered accessibility tree and optional QA snapshots.
const assert = require('node:assert/strict');
const path = require('node:path');
const {
  run,
  open,
  fresh,
  button,
  head,
  prepare,
  start,
  widthOK,
  respond,
} = require('./lib/actic-browser.cjs');
const screens = [
  ['actic', 'mapa', /La ciutat/],
  ['section/ac1', 'districte', 'Biblioteca central'],
  ['placement', 'diagnosi', 'Diagnosi inicial'],
  ['actic/diagnosi-ampliada', 'ampliada', 'Diagnosi ampliada'],
  ['learn/ac3m3', 'model', 'Una peça a mida'],
  ['learn/ac1m3', 'reserves', 'Reserves que no quadren'],
  ['learn/ac4m2?objectiu=4.2.4&pas=solo', 'decisions', 'Les dades imprescindibles'],
  ['boss/ac1', 'repte', 'Horaris amb criteri'],
  ['search', 'cerca', 'Cerca dins del curs'],
  ['glossary', 'glossari', 'Glossari'],
  ['errors', 'llibreta', 'Llibreta de repàs'],
  ['cards', 'targetes', 'Targetes de repàs'],
  ['profile', 'perfil', 'Perfil i progrés'],
  ['achievements', 'fites', 'Fites del curs'],
  ['print/index', 'guia', 'Guia de l’ACTIC avançat'],
  ['exam', 'simulacres', 'Simulacres'],
];
run(async (browser, base, data) => {
  const failures = [];
  const shots = process.env.SHOTS;
  const quick = process.argv.includes('--screens');
  for (const width of quick ? [1366, 390] : [1366, 390, 320]) {
    const { page, close, banks } = await fresh(browser, width);
    const verify = async (name) => {
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(100);
      try {
        await widthOK(page, width + ' ' + name);
      } catch (e) {
        failures.push(e.message);
      }
      assert.equal(await page.locator('main h1:visible').count(), 1, name);
      if (shots && [1366, 390].includes(width)) {
        await page.screenshot({
          path: path.join(shots, 'actic-' + width + '-' + name + '.png'),
          animations: 'disabled',
        });
      }
      if (quick) return;
      if (!(await page.evaluate(() => !!window.axe)))
        await page.addScriptTag({ path: require.resolve('axe-core/axe.min.js') });
      const issues = await page.evaluate(async () =>
        (await axe.run()).violations.map((v) => ({
          id: v.id,
          n: v.nodes.length,
          target: v.nodes.at(0)?.target,
          why: v.nodes.at(0)?.failureSummary?.slice(0, 230),
        })),
      );
      if (issues.length) {
        console.log(width, name, JSON.stringify(issues));
        failures.push([width, name, issues.map((v) => v.id)]);
      }
    };
    for (const [route, name, h1] of screens) {
      if (quick && !['mapa', 'districte', 'reserves', 'model', 'simulacres'].includes(name)) continue;
      await open(page, base, route);
      await head(page, h1).first().waitFor();
      if (name === 'model') await page.locator('.ac-model').waitFor();
      if (name === 'decisions') await head(page, 'Cas autònom A').waitFor();
      if (name === 'cerca') {
        const input = page.locator('.ac input[type=search]');
        await input.fill('1.3.2');
        await head(page, 'Validar les inscripcions').first().waitFor();
        const text = await page.locator('main').innerText();
        assert.ok(!data.B.some((q) => text.includes(q.prompt)));
      }
      await verify(name);
      if (name === 'ampliada') {
        await respond(page.locator('.ac section'), data.EXTENDED_DIAGNOSIS[0]);
        await button(page, 'Comprova la resposta').click();
        await page.getByText('Ho tens.', { exact: true }).waitFor();
        await verify('convalidat');
        await button(page, 'Resum').click();
        await head(page, 'La teva orientació').waitFor();
        await page.locator('.ac-credit summary').click();
        await verify('convalidacions');
      }
      if (name === 'decisions') {
        await button(page, 'Repassa el nivell 2').click();
        await page.getByRole('dialog').waitFor();
        await verify('suport');
        await page.keyboard.press('Escape');
      }
    }
    assert.equal(banks.size, 0);
    await prepare(page, 'A');
    await verify('abans');
    await start(page);
    await verify('prova');
    await button(page, 'Acaba').click();
    await verify('confirmacio');
    await button(page, 'Confirma i acaba').click();
    await head(page, 'Resultat i revisió').waitFor();
    await verify('resultat');
    console.log(width, 'pantalles completades');
    await close();
  }
  assert.deepEqual(failures, []);
});
