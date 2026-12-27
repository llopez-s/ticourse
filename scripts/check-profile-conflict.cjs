// Local synthetic profile conflict regression; never run against a live profile.
const assert = require('node:assert/strict');
const { chromium } = require('playwright');
const base = new URL(process.argv[2] || 'http://localhost:4173/ticourse/');
assert.ok(['localhost', '127.0.0.1', '[::1]'].includes(base.hostname), 'Use a local build only');
(async () => {
  const browser = await chromium.launch();
  const context = await browser.newContext({ viewport: { width: 390, height: 900 }, acceptDownloads: true });
  try {
    await context.route('**/*', route => new URL(route.request().url()).origin === base.origin ? route.continue() : route.abort());
    await context.addInitScript(() => {
      if (localStorage.getItem('intelforge-v1') === null)
        localStorage.setItem('intelforge-v1', JSON.stringify({ version: 4, state: { track: 'opo', xp: 117 } }));
    });
    const page = await context.newPage();
    await page.goto(new URL('#/profile', base).href);
    await page.getByRole('button', { name: 'Resetear progreso…' }).click();
    // Simulate another tab's newer valid save arriving while confirmation is open.
    const expected = await page.evaluate(() => {
      const current = JSON.parse(localStorage.getItem('intelforge-v1'));
      current.state.xp = 222;
      const raw = JSON.stringify(current);
      localStorage.setItem('intelforge-v1', raw);
      localStorage.setItem('alertopolis:exam:v1:opo', '{"v":99}');
      return raw;
    });
    await page.getByRole('button', { name: 'Sí, borrar el progreso local' }).click();
    await page.getByText('Otra pestaña ha guardado un progreso diferente.', { exact: false }).waitFor();
    assert.equal(await page.evaluate(() => localStorage.getItem('intelforge-v1')), expected);
    assert.equal(await page.evaluate(() => localStorage.getItem('alertopolis:exam:v1:opo')), '{"v":99}');
    assert.equal(await page.getByRole('button', { name: 'Resetear progreso…' }).isDisabled(), true);
    // The conflict copy in memory can still be exported without overwriting disk.
    const download = page.waitForEvent('download');
    await page.getByRole('button', { name: 'Descargar progreso en JSON' }).click();
    const file = await download;
    const stream = await file.createReadStream();
    const chunks = [];
    for await (const chunk of stream) chunks.push(chunk);
    assert.equal(JSON.parse(Buffer.concat(chunks).toString('utf8')).state.xp, 117);
    assert.equal(await page.evaluate(() => localStorage.getItem('intelforge-v1')), expected);
    console.log('Profile conflict: newer disk save and ancillary draft preserved; memory export available.');
  } finally { await context.close(); await browser.close(); }
})();
