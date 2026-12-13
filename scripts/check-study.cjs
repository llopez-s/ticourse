// NODE_PATH must expose Playwright. Pass a Pages URL or omit it for Vite preview.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');

async function run(browser, base, track, width) {
  const page = await browser.newPage({ viewport: { width, height: 800 } });
  page.setDefaultTimeout(60000);
  await page.addInitScript(track => {
    if (!localStorage.getItem('intelforge-v1')) {
      localStorage.setItem('intelforge-v1', JSON.stringify({
        version: 3, state: { track, quizBest: { s2m1: 87 } },
      }));
    }
  }, track);
  try {
    for (const route of ['search', 'exam']) {
      const url = base + '#/' + route;
      const ready = route === 'search' ? page.locator('#course-search') :
        track === 'secplus' ? page.locator('a[href="#/security/assessment/form-A"]').first() :
        page.getByRole('button', { name: /Sprint/ });
      if (width === 320 && (route === 'search' || track !== 'secplus')) {
        const pattern = '**/*course-' + route + '-' + track + '-*.js';
        await page.route(pattern, async request => {
          await new Promise(resolve => setTimeout(resolve, 750));
          await request.abort();
        }, { times: 1 });
        await page.goto(url, { waitUntil: 'domcontentloaded' });
        await page.getByRole('button', { name: /Recargar/ }).first().click();
      } else {
        await page.goto(url, { waitUntil: 'domcontentloaded' });
      }
      await ready.waitFor();
      if (route === 'search') {
        const term = {gcti:'Sherman Kent',opo:'DNS',secplus:'security'}[track];
        await ready.pressSequentially(term);
        const link = page.locator('main a[href*="?block="]').first();
        await link.waitFor();
        await page.waitForFunction(t=>document.querySelector('main [role=status]')?.innerText.includes(t),term);
        if (width === 390 || width === 1366)
          await page.screenshot({path:require('node:path').join(require('node:os').tmpdir(),'search-'+track+width+'.png')});
        const href = await link.getAttribute('href');
        await link.click();
        await page.locator('.search-target').waitFor();
        assert.equal(await page.evaluate(()=>location.hash),href);
        await page.goBack();
        await ready.waitFor();
        assert.equal(await ready.inputValue(),term);
        await ready.fill('zzzzxyznoresult');
        await page.waitForFunction(() => location.hash.includes('zzzzxyz'));
        await page.reload({waitUntil:'domcontentloaded'});
        await ready.waitFor();
        assert.equal(await ready.inputValue(), 'zzzzxyznoresult');
      } else if (track !== 'secplus') {
        await ready.click();
        await page.locator('main button[aria-pressed]').first().waitFor();
      }
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
      assert.equal(await page.evaluate(() => JSON.parse(localStorage['intelforge-v1']).state.quizBest.s2m1), 87);
      console.log(track, width, route);
    }
  } finally { await page.context().close(); }
}

(async () => {
  const server = process.argv[2] ? null : await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser = await chromium.launch({executablePath:process.env.CH});
  try {
    for (const width of [320,360,390,768,1024,1366,1920])
      await Promise.all(['gcti','opo','secplus'].map(track =>
        run(browser, process.argv[2] || server.resolvedUrls.local[0], track, width)));
  } finally { await browser.close(); server?.httpServer.close(); }
})();
