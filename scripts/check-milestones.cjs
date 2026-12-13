// Old achievement identifiers must retain the saved award and date across tracks.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');

async function run(browser,base,track,width) {
  const page=await browser.newPage({viewport:{width,height:800}});
  const awards={'exam-ready':'2026-01-02T12:00:00Z','gcti-slayer':'2026-01-03T12:00:00Z'};
  try {
    await page.addInitScript(({track,awards})=>{
      localStorage.setItem('intelforge-v1',JSON.stringify({version:3,state:{track,xp:250,achievements:awards}}));
    },{track,awards});
    await page.goto(base+'#/achievements');
    for (const [pct,xp] of [[75,100],[85,150]]) {
      const title=page.getByText('Hito del '+pct+' %',{exact:false}).first();
      await title.waitFor();
      const card=title.locator('..');
      assert.match(await card.innerText(),new RegExp('\\+'+xp+' XP'));
      assert.ok((await card.innerText()).includes('✓'));
      await title.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
      assert.ok(await title.evaluate(el=>{
        const r=el.getBoundingClientRect();
        return el.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2));
      }));
    }
    await page.addScriptTag({path:require.resolve('axe-core/axe.min.js')});
    const issues=await page.evaluate(async()=> (await axe.run()).violations.map(v=>[v.id,v.nodes[0].target]));
    assert.deepEqual(issues,[]);
    const locked=page.locator('main .grayscale').first();
    assert.equal(await locked.evaluate(el=>getComputedStyle(el).opacity),'1');
    assert.ok((await locked.innerText()).includes('Pendiente.'));
    assert.equal(await page.getByText('Conseguido.',{exact:true}).count(),2);
    const saved=await page.evaluate(()=>JSON.parse(localStorage['intelforge-v1']).state);
    assert.deepEqual(saved.achievements,awards);
    assert.equal(saved.xp,250);
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
    if(process.env.SHOTS && track==='opo' && [390,1366].includes(width))
      await page.screenshot({path:process.env.SHOTS+'/milestones-'+width+'.png'});
    console.log(track,width,'v3 awards preserved');
  } finally { await page.context().close(); }
}
(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try {
    for(const width of [320,390,1366,360,768,1024,1920])
      for(const track of ['opo','gcti','secplus'])
        await run(browser,process.argv[2]||server.resolvedUrls.local[0],track,width);
  } finally { await browser.close();server?.httpServer.close(); }
})();
