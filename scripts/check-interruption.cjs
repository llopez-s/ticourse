// 2026-12-14: written for the common exam before it was stored locally. Its GCTI and Redes y ENS
// steps expect the old «leave and lose the attempt» prompts; use check-exam-recovery.cjs for those.
// Fresh browser contexts only. Cancel real browser reloads, not just synthetic events.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');

async function run(browser,base,track,width){
  const page=await browser.newPage({viewport:{width,height:800}});
  page.setDefaultTimeout(12000);
  try {
    await page.addInitScript(track=>{
      if(!localStorage.getItem('intelforge-v1'))
        localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track}}));
    },track);
    await page.clock.install();
    await page.goto(base+'#/exam');
    const fits=async()=>assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
    const guarded=()=>page.evaluate(()=>!window.dispatchEvent(new Event('beforeunload',{cancelable:true})));
    const cancelReload=async()=>{
      const dialog=page.waitForEvent('dialog');
      await page.evaluate(()=>{setTimeout(()=>location.reload(),0)});
      const alert=await dialog;
      assert.equal(alert.type(),'beforeunload');
      await alert.dismiss();
    };
    if(track==='secplus'){
      await page.waitForURL('**/security/study?view=exam');
      await page.locator('main h1').first().waitFor();
      assert.equal(await page.locator('#exam-interruption').count(),0);
      assert.equal(await guarded(),false);
      await fits();
      console.log(track,width,'independent');
      return;
    }
    const sprint=page.getByRole('button',{name:/Sprint/});
    await sprint.waitFor();
    assert.equal(await page.locator('button[aria-describedby="exam-interruption"]').count(),2);
    assert.match(await page.locator('#exam-interruption').innerText(),/perderás el intento/);
    await fits();
    if(process.env.SHOTS && [320,390,1366].includes(width))
      await page.screenshot({path:process.env.SHOTS+'/exit-'+track+'-'+width+'.png'});
    await sprint.press('Enter');
    const choice=page.locator('main button[aria-pressed]').first();
    await choice.waitFor();
    assert.equal(await guarded(),false);
    if(track==='opo' && width===360){
      await page.getByRole('button',{name:'Dejar en blanco'}).press('Enter');
    }else{
      await choice.press('Enter');
      await cancelReload();
      assert.equal(await choice.getAttribute('aria-pressed'),'true');
      await page.getByRole('button',{name:'Responder',exact:true}).press('Enter');
    }
    const second=page.getByText(/^2\/(25|40)$/);
    await second.waitFor();
    const selected=page.getByRole('tab',{selected:true});
    const another=page.locator('[data-track="secplus"]:visible');
    const cards=page.getByRole('link',{name:/Flashcards ·/});
    async function decide(action,leave=false){
      const response=page.waitForEvent('dialog').then(async d=>{
        const type=d.type(), message=d.message();
        if(leave)await d.accept();else await d.dismiss();
        assert.equal(type,'confirm');
        assert.match(message,/Perderás este intento/);
      });
      await Promise.all([response,action()]);
    }
    await decide(()=>selected.press('ArrowRight'));
    assert.equal(await selected.evaluate(el=>el===document.activeElement),true);
    await decide(()=>another.click());
    assert.equal(await selected.evaluate(el=>el===document.activeElement),true);
    await decide(()=>cards.press('Enter'));
    assert.equal(await selected.getAttribute('data-track'),track);
    assert.equal(await page.evaluate(()=>JSON.parse(localStorage.getItem('intelforge-v1')).state.totals?.questions??0),0);
    assert.equal(await page.evaluate(()=>JSON.parse(localStorage.getItem('intelforge-v1')).state.xp??0),0);
    if(process.env.SHOTS && [390,1366].includes(width))
      await page.screenshot({path:process.env.SHOTS+'/stay-'+track+'-'+width+'.png'});
    await cancelReload();
    assert.equal(await second.isVisible(),true);
    await fits();
    const exams=()=>page.evaluate(()=>JSON.parse(localStorage.getItem('intelforge-v1')).state.exams?.length||0);
    assert.equal(await exams(),0);
    await page.clock.fastForward(46*60*1000);
    await page.locator('[data-quiz-result]').waitFor();
    assert.equal(await guarded(),false);
    assert.equal(await exams(),1);
    await page.reload();
    await sprint.waitFor();
    assert.equal(await exams(),1);
    await sprint.press('Enter');
    await choice.press('Enter');
    await page.getByRole('button',{name:'Responder',exact:true}).press('Enter');
    await second.waitFor();
    if(width===390){
      await decide(()=>another.click(),true);
      await page.waitForURL('**/security/study?view=exam');
      await page.locator('main h1').first().waitFor();
      assert.equal(await selected.getAttribute('data-track'),'secplus');
    }else{
      await decide(()=>cards.click(),true);
      await page.waitForURL('**/cards');
      await page.getByRole('button',{name:/Empezar sesión/}).waitFor();
    }
    assert.equal(await exams(),1);
    assert.equal(await page.evaluate(()=>JSON.parse(localStorage.getItem('intelforge-v1')).state.totals.questions),track==='opo'&&width===360?1:2);
    console.log(track,width,'cancelled, timed out, recorded once');
  }finally{await page.context().close()}
}
(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try{
    for(const width of [320,390,1366,360,768,1024,1920])
      for(const track of ['opo','gcti','secplus'])
        await run(browser,process.argv[2]||server.resolvedUrls.local[0],track,width);
  }finally{await browser.close();server?.httpServer.close()}
})();
