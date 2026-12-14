// Fresh browser contexts only, fictitious answers. The common timed exam (GCTI, Redes y ENS)
// survives a reload, never restarts its clock, and is graded once even with two tabs.
// Usage: node scripts/check-exam-recovery.cjs [baseUrl]   (CH = Chromium path, optional)
const {chromium}=require('playwright');
const assert=require('node:assert/strict');

const state=page=>page.evaluate(()=>JSON.parse(localStorage.getItem('intelforge-v1')).state);
const draft=(page,track)=>page.evaluate(k=>JSON.parse(localStorage.getItem(k)),'alertopolis:exam:v1:'+track);
const answer=async(page,n)=>{
  for(let i=0;i<n;i++){
    const before=await page.locator('main p.font-medium').first().innerText();
    await page.getByRole('group',{name:'Opciones de respuesta'}).getByRole('button').nth(1).click();
    await page.getByRole('button',{name:/^Responder/}).click();
    await page.waitForFunction(t=>document.querySelector('main p.font-medium')?.innerText!==t,before);
  }
};

async function run(browser,base,track,width){
  const context=await browser.newContext({viewport:{width,height:800}});
  const page=await context.newPage();
  page.setDefaultTimeout(15000);
  try{
    await context.addInitScript(track=>{
      if(!localStorage.getItem('intelforge-v1'))
        localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track}}));
    },track);
    await page.goto(base+'#/exam');
    const fits=async p=>assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),width);
    await fits(page);
    await page.getByRole('button',{name:/Sprint/}).click();
    await answer(page,3);
    const first=await draft(page,track);
    assert.equal(first.answers.length,3);
    // Nothing in the stored attempt says which answers were right.
    assert.doesNotMatch(JSON.stringify(first),/"ok"|"answer"|explain/);
    const question=await page.locator('main p.font-medium').first().innerText();

    // Reload: no beforeunload prompt, nothing graded, the same question and the same deadline.
    let dialogs=0;
    page.on('dialog',d=>{dialogs++;d.accept()});
    await page.reload();
    await page.locator('[data-paused-exam]').waitFor();
    assert.match(await page.locator('[data-paused-exam]').innerText(),/3 de \d+ preguntas respondidas/);
    assert.equal(await page.getByRole('button',{name:/Sprint/}).isDisabled(),true);
    assert.equal((await state(page)).exams.length,0);
    await fits(page);
    await page.getByRole('button',{name:/^Continuar en la pregunta 4/}).click();
    await page.getByRole('group',{name:'Opciones de respuesta'}).waitFor();
    assert.equal(await page.locator('main p.font-medium').first().innerText(),question);
    assert.equal((await draft(page,track)).deadline,first.deadline);
    assert.equal(dialogs,0);

    // A second tab continues the attempt: the first one stops and records nothing.
    const other=await context.newPage();
    other.setDefaultTimeout(15000);
    await other.goto(base+'#/exam');
    await other.getByRole('button',{name:/^Continuar en la pregunta 4/}).click();
    await other.getByRole('group',{name:'Opciones de respuesta'}).waitFor();
    await page.getByText(/continuó, se entregó o se descartó en otra pestaña/).waitFor();
    assert.equal(await page.getByRole('group',{name:'Opciones de respuesta'}).count(),0);
    await answer(other,1);
    assert.equal((await draft(other,track)).answers.length,4);
    assert.equal((await draft(other,track)).deadline,first.deadline);

    // Time runs out while away: graded once, with the confirmed answers only.
    await other.evaluate(k=>{
      const d=JSON.parse(localStorage.getItem(k));
      d.started=Date.now()-d.minutes*60000-60000;
      d.deadline=Date.now()-60000;
      localStorage.setItem(k,JSON.stringify(d));
    },'alertopolis:exam:v1:'+track);
    await other.reload();
    await other.getByRole('button',{name:/^Corregir y ver el resultado/}).click();
    await other.locator('[data-quiz-result]').waitFor();
    assert.equal((await state(other)).exams.length,1);
    assert.equal(await draft(other,track),null);
    const xp=(await state(other)).xp;
    await other.reload();
    await other.getByRole('button',{name:/Sprint/}).waitFor();
    assert.equal(await other.locator('[data-paused-exam]').count(),0);
    assert.equal((await state(other)).exams.length,1);
    assert.equal((await state(other)).xp,xp);

    // An attempt this version cannot read is kept, and blocks a new one until discarded.
    await other.evaluate(k=>localStorage.setItem(k,'{"v":99}'),'alertopolis:exam:v1:'+track);
    await other.reload();
    await other.getByText(/esta versión no puede leer/).waitFor();
    assert.equal(await other.getByRole('button',{name:/Sprint/}).isDisabled(),true);
    assert.equal(await other.evaluate(k=>localStorage.getItem(k),'alertopolis:exam:v1:'+track),'{"v":99}');
    other.on('dialog',d=>d.accept());
    await other.getByRole('button',{name:/Descartar intento/}).click();
    await other.waitForFunction(k=>localStorage.getItem(k)===null,'alertopolis:exam:v1:'+track);
    assert.equal(await other.getByRole('button',{name:/Sprint/}).isDisabled(),false);
    assert.equal((await state(other)).exams.length,1);
    await fits(other);
    console.log(track,width,'reloaded, moved to a second tab, expired, graded once');
  }finally{await context.close()}
}
(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try{
    for(const width of [320,390,1366])
      for(const track of ['opo','gcti'])
        await run(browser,process.argv[2]||server.resolvedUrls.local[0],track,width);
  }finally{await browser.close();server?.httpServer.close()}
})();
