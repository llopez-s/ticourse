// Walk every compiled lesson with fresh fictional progress. Run after building.
const { chromium } = require('playwright');
const { readdirSync } = require('node:fs');
const assert = require('node:assert/strict');
const path = require('node:path');
const os = require('node:os');

(async () => {
  const server = process.argv[2] ? null : await (await import('vite')).preview({ preview: { host: '127.0.0.1' } });
  const base = process.argv[2] || server.resolvedUrls.local[0];
  const browser = await chromium.launch({ executablePath: process.env.CH });
  const ids = readdirSync('dist/assets').map(file => /^lesson-([a-z]+\d+m\d+)-/.exec(file)?.[1]).filter(Boolean);
  const failures = [];
  try {
    assert.ok(ids.length > 0);
    for (const [prefix,track] of [['s','gcti'],['sp','secplus'],['op','opo']]) {
      const page = await browser.newPage({ viewport: {width:320,height:760} });
      await page.addInitScript(track=>localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track}})),track);
      page.on('pageerror',error=>failures.push(String(error)));
      const lessons = ids.filter(id=>id.split(/\d/)[0]===prefix);
      assert.ok(lessons.length);
      for (const id of lessons) {
        const previous = await page.locator('main h1').first().textContent({timeout:500}).catch(()=>null);
        const chunk = page.waitForResponse(r=>r.url().includes('/lesson-'+id+'-') && r.ok());
        await page.goto(base+'#/learn/'+id,{waitUntil:'domcontentloaded'});
        await chunk;
        await page.waitForFunction(old=>{
          const h=document.querySelector('main h1');
          return h && h.textContent!==old && document.querySelector('main').innerText.length>500;
        },previous);
        await page.evaluate(()=>document.fonts.ready);
        const width=await page.evaluate(()=>document.documentElement.scrollWidth);
        if(width>320) failures.push({id,width});
        if(id==='sp7m7' && process.env.CASE801){
          const title=page.getByText(/Del 701 al 801 · un proveedor/).first();
          for(const width of [320,360,390,768,1024,1366,1920]){
            await page.setViewportSize({width,height:800});
            await title.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
            assert.ok(await title.evaluate(el=>{
              const r=el.getBoundingClientRect();
              return el.contains(document.elementFromPoint(r.left+5,r.top+5)) && document.documentElement.scrollWidth<=innerWidth;
            }));
            if([390,1366].includes(width)) await page.screenshot({path:path.join(os.tmpdir(),'case801-'+width+'.png')});
          }
          for(const n of [1,3,4,5]) assert.ok(await page.locator('main a[href="#/learn/sp5m'+n+'"]').count());
          await page.setViewportSize({width:320,height:760});
        }
      }
      console.log(track,lessons.length,failures);
      await page.context().close();
    }
    assert.deepEqual(failures,[]);
  } finally { await browser.close(); server?.httpServer.close(); }
})();
