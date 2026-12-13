// External Playwright and axe-core. Only fictional state in new Chromium contexts.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const os = require('node:os');

async function check(browser, base, track, size, width) {
  const page = await browser.newPage({ viewport: {width,height:800} });
  try {
    await page.addInitScript(track => {
      if (!localStorage.getItem('intelforge-v1'))
        localStorage.setItem('intelforge-v1', JSON.stringify({version:4,state:{track}}));
    }, track);
    await page.goto(base+'#/glossary',{waitUntil:'domcontentloaded'});
    const input=page.getByRole('textbox',{name:'Buscar término en el glosario'});
    await input.waitFor();
    const rows=page.locator('main .space-y-2 > div');
    const original=await rows.evaluateAll(items=>items.map(row=>({
      term:row.querySelector('span').textContent,
      def:row.querySelector('p').textContent,
      ca:row.querySelector('[lang=ca]')?.textContent.slice(5) || '',
    })));
    assert.equal(original.length,size);
    const status=page.locator('main [role=status]');
    async function verify(term) {
      const expected=original.filter(e=>Object.values(e).some(v=>v.toLowerCase().includes(term.toLowerCase())));
      await page.waitForFunction(({term,count})=>
        (new URLSearchParams(location.hash.split('?')[1]).get('q')||'')===term &&
        parseInt(document.querySelector('main [role=status]')?.textContent,10)===count,
        {term,count:expected.length});
      assert.deepEqual(await rows.locator('span:first-child').allTextContents(),expected.map(e=>e.term));
    }
    await input.pressSequentially('DNS');
    await verify('DNS');
    await input.fill('TCP');
    await verify('TCP');
    await input.fill('zzzzxyznoresult');
    await verify('zzzzxyznoresult');
    assert.match(await status.textContent(),/^0 /);
    await input.fill('');
    await verify('');
    if(width===320 || width===1366) {
      const term=track==='opo'?original.find(e=>e.ca.includes('ó'))?.ca:original[3].term;
      assert.ok(term);
      await input.fill(term);
      await verify(term);
      await page.reload({waitUntil:'domcontentloaded'});
      await input.waitFor();
      assert.equal(await input.inputValue(),term);
      await verify(term);
      await page.addScriptTag({path:require.resolve('axe-core/axe.min.js')});
      const issues=await page.evaluate(async()=> (await axe.run()).violations.map(v=>[v.id,v.nodes[0].target]));
      assert.deepEqual(issues,[]);
      await input.fill('');
      await verify('');
      await page.emulateMedia({media:'print'});
      assert.equal(await rows.count(),size);
      assert.equal(await input.isVisible(),false);
      await page.emulateMedia({media:'screen'});
    }
    const sidebar=page.locator('aside.no-print');
    assert.equal(await sidebar.isVisible(), width>=768);
    await page.addStyleTag({content:'html {font-size:200% !important}'});
    await page.waitForTimeout(300);
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
    assert.equal(await sidebar.isVisible(), width>=1536);
    assert.ok(await input.evaluate(el=>el.clientWidth>=Math.min(260,innerWidth/2)));
    if (track==='opo' && width===768)
      await page.screenshot({path:path.join(os.tmpdir(),'glossary-768.png')});
    await input.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
    await input.click({trial:true});
    if(track==='opo' && [320,1366].includes(width))
      await page.screenshot({path:path.join(os.tmpdir(),'glossary-'+width+'.png')});
    console.log(track,width,size);
  } finally {await page.context().close();}
}
(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try {
    for(const width of [320,1366,360,390,768,1024,1920])
      for(const [track,size] of Object.entries({opo:501,gcti:248,secplus:798}))
        await check(browser,process.argv[2]||server.resolvedUrls.local[0],track,size,width);
  } finally {await browser.close();server?.httpServer.close();}
})();
