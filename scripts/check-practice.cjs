const {chromium} = require('playwright');
const assert = require('node:assert/strict');

(async () => {
  const server = process.argv[2] ? null : await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser = await chromium.launch({executablePath:process.env.CH});
  try {
    for (const width of [320,360,390,768,1024,1366,1920]) for (const route of ['lab/opl1a','supuesto/op1s1','lab/lab1a','lab/spl1a']) {
      const page = await browser.newPage({ viewport: {width,height:800} });
      await page.goto((process.argv[2] || server.resolvedUrls.local[0]) + '#/' + route, {waitUntil:'domcontentloaded'});
      await page.locator('main').getByText(/Práctica guiada|Supuesto práctico ·/).first().waitFor();
      const control = page.locator('main button:visible, main a:visible').first();
      await control.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
      await control.click({trial:true});
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
      if (![320,1366].includes(width)) { await page.context().close(); continue; }
      await page.addScriptTag({path:require.resolve('axe-core/axe.min.js')});
      const errors = await page.evaluate(async () => (await axe.run()).violations.map(v => v.id));
      console.log(route, errors);
      assert.ok(!errors.includes('color-contrast'));
      await page.context().close();
    }
  } finally { await browser.close(); server?.httpServer.close(); }
})();
