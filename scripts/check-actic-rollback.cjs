// Usage: node scripts/check-actic-rollback.cjs <current local URL> <previous dist directory>
// Keep the previous build in a separate directory. Never replace a live student profile.
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const { run, open, fresh, button, head, read, profile } = require('./lib/actic-browser.cjs');

async function exportCopy(page, ca = false) {
  const [download] = await Promise.all([
    page.waitForEvent('download'),
    button(page, ca ? 'Descarrega el progrés en JSON' : 'Descargar progreso en JSON').click(),
  ]);
  const bytes = await fs.readFile(await download.path());
  await download.delete();
  return bytes;
}
const load = (page, buffer) =>
  page.locator('input[accept*="json"]').setInputFiles({
    name: 'progres.json',
    mimeType: 'application/json',
    buffer,
  });

run(async (browser, current) => {
  assert.ok(process.argv[3], 'Falta la carpeta de la compilació anterior');
  const outDir = path.resolve(process.argv[3]);
  assert.notEqual(outDir, path.resolve('dist'));
  await fs.access(path.join(outDir, 'index.html'));
  const previous = await (
    await import('vite')
  ).preview({
    base: new URL(current).pathname,
    build: { outDir },
    preview: { host: '127.0.0.1' },
  });
  const before = previous.resolvedUrls.local[0];
  assert.notEqual(before, current);
  try {
    const source = await fresh(browser);
    await source.page.addInitScript(() => {
      if (!localStorage.getItem('intelforge-v1'))
        localStorage.setItem(
          'intelforge-v1',
          JSON.stringify({
            version: 4,
            state: { track: 'opo', xp: 85, lessons: { op1m1: true } },
          }),
        );
    });
    await source.page.goto(before + '#/profile', { waitUntil: 'domcontentloaded' });
    const oldCopy = await exportCopy(source.page);
    const original = JSON.parse(oldCopy.toString());
    assert.equal(original.actic, undefined);
    assert.equal(original.state.xp, 85);
    await source.close();
    console.log('1. Còpia real de la compilació anterior · OK');

    const test = await fresh(browser);
    const page = test.page;
    await page.goto(current + '#/recupera-actic', { waitUntil: 'domcontentloaded' });
    await load(page, oldCopy);
    await Promise.all([
      page.waitForNavigation({ waitUntil: 'domcontentloaded' }),
      button(page, 'Confirma la restauració').click(),
    ]);
    await page.locator('main h1').first().waitFor();
    assert.equal((await profile(page)).track, 'opo');
    await open(page, current, 'learn/ac1m1?objectiu=1.1.1&pas=solo');
    await button(page, 'Demana una pista').click();
    await open(page, current, 'profile');
    const newCopy = await exportCopy(page, true);
    const changed = JSON.parse(newCopy.toString());
    assert.ok(changed.actic.work['solo-1.1.1-0'].helped);
    assert.equal(changed.state.lessons.op1m1, true);
    assert.equal(changed.state.xp, 85);
    console.log('2. Progrés antic conservat en activar l’ACTIC i segona còpia independent · OK');

    const rollback = await fresh(browser);
    await rollback.page.goto(before + '#/profile', { waitUntil: 'domcontentloaded' });
    await load(rollback.page, newCopy);
    await rollback.page.getByText(/No se pudo leer una copia compatible/).waitFor();
    assert.ok(!(await profile(rollback.page)));
    await load(rollback.page, oldCopy);
    await Promise.all([
      rollback.page.waitForNavigation({ waitUntil: 'domcontentloaded' }),
      button(rollback.page, 'Confirmar restauración').click(),
    ]);
    await button(rollback.page, 'Descargar progreso en JSON').waitFor();
    const restored = await profile(rollback.page);
    assert.equal(restored.track, 'opo');
    assert.equal(restored.xp, 85);
    assert.equal(restored.lessons.op1m1, true);
    const roundTrip = JSON.parse((await exportCopy(rollback.page)).toString());
    assert.deepEqual(roundTrip, original);
    assert.equal(await read(rollback.page), null);
    await rollback.close();
    await open(page, current, 'learn/ac1m1');
    await head(page, 'Cas autònom A').waitFor();
    assert.deepEqual((await read(page)).work, changed.actic.work);
    await test.close();
    console.log('3. Tornada amb la còpia original idèntica. La sessió ACTIC continua intacta · OK');
  } finally {
    await previous.close();
  }
}).catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
