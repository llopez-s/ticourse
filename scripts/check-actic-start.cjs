// Run against a local build on disposable Chromium profiles only.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');

(async () => {
  const server = await (await import('vite')).preview({ preview: { host: '127.0.0.1' } });
  const browser = await chromium.launch({ executablePath: process.env.CH });
  try {
    for (const [mode, hash] of [
      ['inici', '#/'],
      ['retorn', '#/'],
      ['ACTIC', '#/actic'],
    ]) {
      if (mode === 'ACTIC' && process.argv.includes('--baseline')) continue;
      const page = await browser.newPage({ viewport: { width: 1366, height: 850 } });
      const requests = [];
      const errors = [];
      page.on('pageerror', (err) => errors.push(err.message));
      page.on('request', (req) => requests.push(req.url()));
      const url = server.resolvedUrls.local[0] + hash;
      if (mode === 'retorn')
        await page.addInitScript(() => {
          localStorage.setItem(
            'intelforge-v1',
            JSON.stringify({
              version: 4,
              state: {
                track: 'opo',
                xp: 150,
                quizBest: { op1m1: 86 },
                lessons: { op1m1: true },
              },
            }),
          );
        });
      await page.goto(url);
      await page.locator('main h1').first().waitFor();
      await page.waitForLoadState('networkidle');
      const resources = await page.evaluate(() =>
        [performance.getEntriesByType('navigation')[0], ...performance.getEntriesByType('resource')]
          .filter((e) => e.name.startsWith(location.origin))
          .map((e) => ({
            file: e.name.slice(e.name.lastIndexOf('/') + 1),
            encoded: e.encodedBodySize,
            decoded: e.decodedBodySize,
          })),
      );
      const js = resources.filter((r) => r.file.endsWith('.js'));
      console.log(
        mode,
        JSON.stringify({
          requests: requests.length,
          bytes: resources.reduce((n, r) => n + r.encoded, 0),
          js: js.reduce((n, r) => n + r.encoded, 0),
          rawJS: js.reduce((n, r) => n + r.decoded, 0),
          scripts: js.map((r) => r.file),
        }),
      );
      assert.deepEqual(errors, []);
      assert.equal(
        requests.some((r) => /\/(?:exam[A-BX-Z]|extraPool|bank[A-BX-Z])-/i.test(r)),
        false,
      );
      await page.close();
    }
  } finally {
    await browser.close();
    await server.close();
  }
})().catch((err) => {
  console.error(err);
  process.exitCode = 1;
});
