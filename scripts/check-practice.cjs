const {chromium} = require('playwright');
const assert = require('node:assert/strict');

(async () => {
  const server = process.argv[2] ? null : await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser = await chromium.launch({executablePath:process.env.CH});
  try {
    for (const route of ['lab/opl1a','supuesto/op1s1','lab/lab1a','lab/spl1a']) {
      const page = await browser.newPage({ viewport: {width:360,height:800} });
      await page.goto((process.argv[2] || server.resolvedUrls.local[0]) + '#/' + route, {waitUntil:'domcontentloaded'});
      await page.locator('main').getByText(/Práctica guiada|Supuesto práctico ·/).first().waitFor();
      await page.addScriptTag({path:require.resolve('axe-core/axe.min.js')});
      const errors = await page.evaluate(async () => (await axe.run()).violations.map(v => v.id));
      console.log(route, errors);
      assert.ok(!errors.includes('color-contrast'));
      await page.context().close();
    }
  } finally { await browser.close(); server?.httpServer.close(); }
})();
