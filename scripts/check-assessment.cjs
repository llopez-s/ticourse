// Run with Playwright and axe-core on NODE_PATH. Use a fresh profile per width.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');

(async () => {
  const server = process.argv[2] ? null : await (await import('vite')).preview({ preview: { host: '127.0.0.1' } });
  const browser = await chromium.launch({ executablePath: process.env.CH });
  try {
    for (const width of [320, 1366, 360, 390, 768, 1024, 1920]) {
      const page = await browser.newPage({ viewport: { width, height: 800 } });
      await page.goto((process.argv[2] || server.resolvedUrls.local[0]) + '#/security/assessment/form-A',
        { waitUntil: 'domcontentloaded' });
      await page.getByText('Comenzar evaluación', { exact: true }).click();
      await page.getByRole('button', { name: 'Siguiente', exact: true }).press('Enter');
      const legend = page.locator('legend:focus');
      await legend.waitFor();
      await page.waitForFunction(() => {
        const top = document.activeElement.getBoundingClientRect().top;
        return top >= 48 && top < 700;
      });
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
      assert.equal(await legend.evaluate(el => el.closest('[lang]').lang), 'en');
      console.log(width, await legend.boundingBox());
      if ([320, 1366].includes(width)) {
        console.log((await page.locator('main').ariaSnapshot()).slice(0, 460));
        if (process.env.SHOTS) await page.screenshot({path: process.env.SHOTS + '/form' + width + '.png'});
        await page.addScriptTag({path: require.resolve('axe-core/axe.min.js')});
        const issues = await page.evaluate(async () => (await axe.run()).violations.map(v => v.id));
        assert.deepEqual(issues, []);
      }
      await page.context().close();
    }
  } finally { await browser.close(); server?.httpServer.close(); }
})();
