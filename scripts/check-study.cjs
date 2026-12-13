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
        const filter = page.getByRole('button',{name:/^Lecciones/});
        await filter.press('Enter');
        await page.locator('main button[aria-pressed=true]').filter({hasText:'Lecciones'}).waitFor();
        assert.ok(await filter.evaluate(el=>el.getBoundingClientRect().height>=44));
        const href = await link.getAttribute('href');
        await link.press('Enter');
        const target = page.locator('main .search-target:focus');
        await target.waitFor();
        assert.ok(await target.evaluate(el=>{
          const r=el.getBoundingClientRect();
          return el.contains(document.elementFromPoint(r.left+5,r.top+4));
        }),track+' '+width+' obscured search target');
        assert.equal(await page.evaluate(()=>location.hash),href);
        await page.goBack();
        await ready.waitFor();
        assert.equal(await ready.inputValue(),term);
        assert.equal(await filter.getAttribute('aria-pressed'),'true');
        await page.locator('main a:focus').waitFor();
        assert.equal(await page.locator('main a:focus').getAttribute('href'),href);
        assert.ok(await page.locator('main a:focus').evaluate(el=>{
          const r=el.getBoundingClientRect();
          return el.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2));
        }));
        if (track==='opo' && [390,1366].includes(width))
          await page.screenshot({path:require('node:path').join(require('node:os').tmpdir(),'back-search-'+width+'.png')});
        await ready.fill('zzzzxyznoresult');
        await page.waitForFunction(() => location.hash.includes('zzzzxyz'));
        await page.reload({waitUntil:'domcontentloaded'});
        await ready.waitFor();
        assert.equal(await ready.inputValue(), 'zzzzxyznoresult');
        assert.equal(await filter.getAttribute('aria-pressed'),'true');
        const clear = page.getByRole('button',{name:'Borrar',exact:true});
        assert.ok(await clear.evaluate(el=>el.getBoundingClientRect().height>=44));
        await clear.press('Enter');
        await page.waitForFunction(()=>location.hash.endsWith('/search'));
        assert.ok(await ready.evaluate(el=>el===document.activeElement));
        await ready.fill(term);
        await page.locator('main button[aria-pressed=true]').filter({hasText:'Todo'}).waitFor();
        await filter.press('Enter');
        await page.locator('main button[aria-pressed=true]').filter({hasText:'Lecciones'}).waitFor();
        await ready.fill('zzzzxyznoresult');
        await page.waitForFunction(()=>location.hash.includes('zzzzxyz') && location.hash.includes('kind=lesson'));
        await page.waitForFunction(()=>parseInt(document.querySelector('main [role=status]')?.textContent,10)===0);
        // Clear and type in the same turn, before the URL transition renders.
        const immediate=await ready.evaluate((input,term)=>{
          const clear=input.parentElement.querySelector('button');
          clear.click();
          Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(input,term);
          input.dispatchEvent(new Event('input',{bubbles:true}));
          return location.hash;
        },term);
        assert.equal(new URLSearchParams(immediate.split('?')[1]).get('kind'),null,immediate);
        await page.locator('main button[aria-pressed=true]').filter({hasText:'Todo'}).waitFor();
        assert.equal(await ready.inputValue(),term);
        if(track==='opo') assert.equal(parseInt(await page.locator('main [role=status]').innerText(),10),39);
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
