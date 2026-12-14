// Storage faults in disposable Chromium contexts. No remote sync code is supplied.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');

async function run(browser,base,track,lesson,width,fault){
  const page=await browser.newPage({viewport:{width,height:800}});
  const errors=[];
  page.on('pageerror',err=>errors.push(err.message));
  const raw=fault==='corrupt'?'{broken':JSON.stringify({
    version:fault==='future'?99:4,state:{track,xp:37,quizBest:{s1m1:86}},
  });
  const key='intelforge-v1';
  const notes='alertopolis-errors-v1-'+track;
  try {
    await page.addInitScript(({key,notes,raw,fault})=>{
      localStorage.setItem(key,raw);
      if(fault==='off')Object.defineProperty(window,'localStorage',{get(){throw new DOMException('disabled','SecurityError')}});
      if(fault==='full'){
        const original=Storage.prototype.setItem;
        Storage.prototype.setItem=()=>{throw new DOMException('full','QuotaExceededError')};
        window.restoreWrites=()=>{Storage.prototype.setItem=original};
      }
      if(fault==='notes')localStorage.setItem(notes,'{broken');
    },{key,notes,raw,fault});
    await page.goto(base+'#/errors',{waitUntil:'domcontentloaded'});
    await page.locator('main h1').first().waitFor();
    const tab=page.locator('[data-track="'+track+'"]:visible').first();
    if(await tab.getAttribute('aria-selected')!=='true')await tab.press('Enter');
    await page.waitForFunction(t=>document.querySelector('[aria-selected=true][data-track]')?.dataset.track===t,track);
    await page.evaluate(id=>{location.hash='/quiz/'+id},lesson);
    async function respond(){
      await page.locator('main button[aria-pressed]').first().press('Enter');
      await page.getByRole('button',{name:'Responder',exact:true}).press('Enter');
      await page.locator('main [role=group]:focus').waitFor();
      await page.getByRole('button',{name:/Siguiente/}).waitFor();
    }
    await respond();
    const warning=page.locator('main [role=alert]').first();
    if(fault==='notes'){
      await page.getByText('No se pudo guardar el intento en el cuaderno local.').waitFor();
      assert.equal(await page.evaluate(k=>localStorage.getItem(k),notes),'{broken');
    }else{
      await warning.waitFor();
      assert.match(await warning.innerText(),/Puedes seguir practicando/);
    }
    if(!['off','notes'].includes(fault))
      assert.equal(await page.evaluate(k=>localStorage.getItem(k),key),raw);
    if(fault==='off'||fault==='full')
      await page.getByText('No se pudo guardar el intento en el cuaderno local.').waitFor();
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
    if(process.env.SHOTS && track==='opo' && [390,1366].includes(width) && fault==='full'){
      await page.evaluate(()=>scrollTo(0,0));
      await page.screenshot({path:process.env.SHOTS+'/quota-'+width+'.png',animations:'disabled'});
    }
    if(fault==='full'){
      await page.evaluate(()=>window.restoreWrites());
      await page.getByRole('button',{name:/Siguiente/}).press('Enter');
      await respond();
      assert.equal(await warning.count(),0);
      const state=await page.evaluate(k=>JSON.parse(localStorage.getItem(k)).state,key);
      assert.equal(state.quizBest.s1m1,86);
      assert.equal(state.totals.questions,2);
    }
    assert.deepEqual(errors,[]);
    console.log(track,width,fault,'ok');
  }finally{await page.context().close()}
}
(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try {
    for(const width of [320,390,1366,360,768,1024,1920])
      for(const fault of ['full','off','corrupt','future','notes'])
        await Promise.all(Object.entries({opo:'op1m1',gcti:'s1m1',secplus:'sp1m1'}).map(([track,id])=>
          run(browser,process.argv[2]||server.resolvedUrls.local[0],track,id,width,fault)));
  }finally{await browser.close();server?.httpServer.close()}
})();
