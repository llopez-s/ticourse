// NODE_PATH points to external Playwright. CH selects a Chromium executable.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const os = require('node:os');

async function task(browser, base, track, id, width) {
  const page = await browser.newPage({ viewport: { width, height: 760 } });
  page.setDefaultTimeout(45000);
  await page.addInitScript(track => {
    if (!localStorage.getItem('intelforge-v1')) localStorage.setItem('intelforge-v1',
      JSON.stringify({ version: 3, state: { track, xp: 150, quizBest: { s2m1: 87 } } }));
  }, track);
  await page.goto(base + '#/learn/' + id);
  const title = page.locator('main h1').first();
  await title.waitFor();
  await page.keyboard.press('End');
  const key = 'alertopolis-reading-v1-' + track;
  await page.waitForFunction(k => !!localStorage.getItem(k), key);
  await page.keyboard.press('PageUp');
  await page.waitForTimeout(300);
  await page.reload();
  const button = page.getByRole('button', { name: /Retomar lectura/ });
  await button.waitFor();
  const index = await page.evaluate(k => JSON.parse(localStorage.getItem(k))[0].index, key);
  assert.ok(index > 0);
  assert.match(await button.innerText(), new RegExp('bloque ' + (index + 1) + '$'));
  if (track === 'opo' && [390,1366].includes(width)) {
    await button.scrollIntoViewIfNeeded();
    await page.screenshot({path:path.join(os.tmpdir(), 'reading-' + width + '.png')});
  }
  await page.setViewportSize({ width: width === 320 ? 1366 : 320, height: 700 });
  await button.press('Enter');
  const verify = () => page.evaluate(() => {
    const el = document.activeElement;
    const r = el.getBoundingClientRect();
    return [Array.from(el.parentElement.children).indexOf(el),
      el.contains(document.elementFromPoint(r.left + 5, r.top + 4)),
      document.documentElement.scrollWidth <= innerWidth];
  });
  assert.deepEqual(await verify(), [index, true, true], track + width);
  await page.goto(base + '#/');
  const link = page.locator('main a[href="#/learn/' + id + '?resume"]').first();
  await link.click();
  await title.waitFor();
  await page.waitForTimeout(300);
  assert.deepEqual(await verify(), [index, true, true], 'panel ' + track + width);
  await page.getByRole('button', {name:'Empezar desde el principio'}).click();
  assert.equal(await page.evaluate(k => JSON.parse(localStorage.getItem(k)).length, key), 0);
  assert.equal(await page.evaluate(() => JSON.parse(localStorage.getItem('intelforge-v1')).state.quizBest.s2m1), 87);
  await page.context().close();
  console.log(track, width, index);
}

(async () => {
  const server = process.argv[2] ? null : await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser = await chromium.launch({executablePath:process.env.CH});
  try {
    for (const width of [390,1366,320,360,768,1024,1920])
      await Promise.all(Object.entries({gcti:'s1m1',secplus:'sp1m1',opo:'op1m1'})
        .map(([track,id]) => task(browser, process.argv[2] || server.resolvedUrls.local[0],track,id,width)));
  } finally {
    await browser.close();
    server?.httpServer.close();
  }
})();
