// 2026-12-14: written for the common exam before it was stored locally. Its GCTI and Redes y ENS
// steps expect the old «leave and lose the attempt» prompts; use check-exam-recovery.cjs for those.
// After npm run build, use Playwright with isolated contexts and synthetic progress.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');

async function run(browser,base,track,width){
  const page=await browser.newPage({viewport:{width,height:760}});
  page.setDefaultTimeout(13000);
  try{
    await page.addInitScript(({track,width})=>{
      localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track}}));
      if(width===360)Object.defineProperty(window,'navigation',{value:undefined});
    },{track,width});
    await page.clock.install();
    await page.goto(base+'#/cards');
    const go=id=>page.locator('a[href="#/'+id+'"]:visible').first().press('Enter');
    const sprint=page.getByRole('button',{name:/Sprint/});
    const options=page.locator('main button[aria-pressed][lang]');
    const state=()=>page.evaluate(()=>{
      const s=JSON.parse(localStorage.getItem('intelforge-v1')).state;
      return [s.totals?.questions??0,s.exams?.length??0,s.xp??0];
    });
    let count=0,leave=false;
    page.on('dialog',async d=>{
      assert.equal(d.type(),'confirm');
      assert.match(d.message(),/Perderás este intento/);
      count++;
      if(leave)await d.accept();else await d.dismiss();
    });
    await go('exam');
    await sprint.waitFor();
    await go('cards');
    await page.waitForURL('**/cards');
    await page.goBack();
    await sprint.press('Enter');
    const length=()=>page.evaluate(()=>history.length);
    const entries=await length();
    const chosen=options.nth(1);
    const choose=async()=>{
      await chosen.press('Enter');
      await chosen.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
    };
    const remaining=async()=>{
      const text=await page.locator('[data-unsaved-exam] span').filter({hasText:/⏱/}).first().innerText();
      const parts=text.match(/\d+/g).map(Number);
      return parts.reduce((seconds,n)=>seconds*60+n,0);
    };
    const again=async action=>{
      const before=count;
      const seconds=await remaining();
      const prompt=await page.locator('main p[lang]').first().innerText();
      const labels=await options.allTextContents();
      await action();
      await page.waitForURL('**/exam');
      await page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve()))));
      assert.equal(count,before+1);
      assert.ok(await remaining()<=seconds,'cancel restarted timer');
      assert.equal(await chosen.getAttribute('aria-pressed'),'true');
      assert.deepEqual(await options.allTextContents(),labels);
      assert.equal(await page.locator('main p[lang]').first().innerText(),prompt);
      assert.ok(await chosen.evaluate(el=>{
        const r=el.getBoundingClientRect();
        return document.activeElement===el && el.contains(document.elementFromPoint(r.left+8,r.top+8));
      }),track+' '+width+' lost focus or covered selection');
      assert.deepEqual(await state(),[0,0,0]);
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
    };
    await choose();
    const start=await remaining();
    await page.clock.fastForward(75000);
    await page.waitForFunction(()=>document.querySelector('[data-unsaved-exam] span.font-bold')!==null);
    assert.ok(await remaining()<=start-74);
    await again(()=>page.goForward());
    await again(()=>page.goBack());
    assert.equal(await length(),entries);
    if(track==='opo'&&width===320)await page.getByRole('button',{name:'Dejar en blanco'}).press('Enter');
    else await page.getByRole('button',{name:'Responder',exact:true}).press('Enter');
    await page.getByText(/^2\/(25|40)$/).waitFor();
    await choose();
    await again(()=>page.goBack());
    if(width!==360)await again(()=>page.evaluate(()=>{location.hash='/glossary'}));
    if(process.env.SHOTS&&[390,1366].includes(width))
      await page.screenshot({path:process.env.SHOTS+'/history-'+track+'-'+width+'.png',animations:'disabled'});
    if([320,1366].includes(width)){
      await page.clock.fastForward(46*60*1000);
      await page.locator('[data-quiz-result]').waitFor();
      const before=count;
      await page.goBack();
      await page.waitForURL('**/cards');
      assert.equal(count,before);
      assert.equal((await state())[1],1);
    }else{
      leave=true;
      const before=count;
      await page.goBack();
      await page.waitForURL('**/cards');
      await page.getByRole('button',{name:/Empezar sesión/}).waitFor();
      assert.equal(count,before+1);
      assert.deepEqual((await state()).slice(0,2),[1,0]);
      await page.goForward();
      await sprint.waitFor();
      assert.equal(await page.locator('[data-unsaved-exam]').count(),0);
    }
    console.log(track,width,count,'ok');
  }finally{await page.context().close()}
}
(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try{
    for(const width of [390,1366,320,360,768,1024,1920])
      for(const track of ['opo','gcti'])await run(browser,process.argv[2]||server.resolvedUrls.local[0],track,width);
  }finally{await browser.close();server?.httpServer.close()}
})();
