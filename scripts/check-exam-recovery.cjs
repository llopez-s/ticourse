// Fresh browser contexts only, fictitious answers. The common timed exam (GCTI, Redes y ENS)
// survives a reload, never restarts its clock, and is graded once even with two tabs.
// Usage: node scripts/check-exam-recovery.cjs [baseUrl] [--clock-only]   (CH = Chromium path, optional)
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
    const discard=other.getByRole('button',{name:'Descartar intento',exact:true});
    const confirmation=other.getByRole('dialog',{name:'¿Descartar este intento?'});
    await discard.press('Enter');
    await confirmation.waitFor();
    assert.equal(await other.locator(':focus').innerText(),'Conservar intento');
    await other.keyboard.press('Escape');
    await confirmation.waitFor({state:'hidden'});
    assert.ok(await discard.evaluate(el=>document.activeElement===el));
    assert.equal(await other.evaluate(k=>localStorage.getItem(k),'alertopolis:exam:v1:'+track),'{"v":99}');
    await discard.press('Enter');
    await confirmation.getByRole('button',{name:'Conservar intento'}).press('Enter');
    await confirmation.waitFor({state:'hidden'});
    assert.ok(await discard.evaluate(el=>document.activeElement===el));
    assert.equal(await other.evaluate(k=>localStorage.getItem(k),'alertopolis:exam:v1:'+track),'{"v":99}');
    await discard.press('Enter');
    await confirmation.getByRole('button',{name:'Confirmar descarte'}).press('Enter');
    await other.waitForFunction(k=>localStorage.getItem(k)===null,'alertopolis:exam:v1:'+track);
    assert.equal(await other.getByRole('button',{name:/Sprint/}).isDisabled(),false);
    await other.locator('button:focus').filter({hasText:'Sprint'}).waitFor();
    assert.equal((await state(other)).exams.length,1);
    await fits(other);
    console.log(track,width,'reloaded, moved to a second tab, expired, graded once');
  }finally{await context.close()}
}
// The dashboard and exam page observe the same paused deadline. Simulate a
// restored background tab, two minute boundaries and cross-tab completion.
async function pausedViews(browser,base,track){
  const context=await browser.newContext({viewport:{width:390,height:800}});
  try{
    await context.addInitScript(track=>{
      if(!localStorage.getItem('intelforge-v1'))
        localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track}}));
    },track);
    const exam=await context.newPage(), dashboard=await context.newPage();
    // One Playwright clock per context, shared by both pages.
    await exam.clock.install({time:new Date('2026-01-15T12:00:00Z')});
    await exam.goto(base+'#/exam');
    await exam.getByRole('button',{name:/Sprint/}).click();
    await answer(exam,1);
    const original=await draft(exam,track);
    await exam.reload();
    const panel=exam.locator('[data-paused-exam]');
    await panel.waitFor();
    await dashboard.goto(base);
    const summary=dashboard.locator('[data-study-summary]');
    await dashboard.locator('[data-study-primary="exam-resume"]').waitFor();
    assert.match(await panel.innerText(),/1 de \d+ preguntas respondidas/);
    assert.equal((await state(exam)).exams.length,0);
    const now=await exam.evaluate(()=>Date.now());
    await exam.clock.pauseAt(new Date(now+10_000));
    await exam.clock.setSystemTime(new Date(original.deadline-60_001));
    for(const page of [exam,dashboard])
      await page.evaluate(()=>document.dispatchEvent(new Event('visibilitychange')));
    await exam.waitForFunction(()=>document.querySelector('[data-paused-exam]')?.textContent.includes('Quedan unos 2 min'),undefined,{polling:100,timeout:10000});
    await dashboard.waitForFunction(()=>document.querySelector('[data-study-summary]')?.textContent.includes('unos 2 min'),undefined,{polling:100,timeout:10000});
    await exam.clock.runFor(1);
    await exam.waitForFunction(()=>document.querySelector('[data-paused-exam]')?.textContent.includes('Quedan unos 1 min'),undefined,{polling:100,timeout:10000});
    assert.match(await summary.innerText(),/unos 1 min/);
    await exam.clock.runFor(60_000);
    await exam.getByRole('button',{name:'Corregir y ver el resultado'}).waitFor();
    await dashboard.getByRole('link',{name:/Corregir y ver el resultado/}).first().waitFor();
    assert.equal((await draft(exam,track)).deadline,original.deadline);
    assert.equal((await state(exam)).exams.length,0);
    // Neither paused timer grades; correction is a conscious action.
    await exam.clock.resume();
    await exam.getByRole('button',{name:'Corregir y ver el resultado'}).click();
    await exam.locator('[data-quiz-result]').waitFor();
    assert.equal((await state(exam)).exams.length,1);
    assert.equal(await draft(exam,track),null);
    await dashboard.locator('[data-study-primary="exam-resume"]').waitFor({state:'detached'});
    console.log(track,'both paused views 2→1→correction, no early grading, cross-tab cleanup');
  }finally{await context.close()}
}
(async()=>{
  const baseArg=process.argv.slice(2).find(arg=>!arg.startsWith('--'));
  const server=baseArg?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try{
    const base=baseArg||server.resolvedUrls.local[0];
    if(!process.argv.includes('--clock-only'))
      for(const width of [320,390,1366])
        for(const track of ['opo','gcti']) await run(browser,base,track,width);
    for(const track of ['opo','gcti']) await pausedViews(browser,base,track);
  }finally{await browser.close();server?.httpServer.close()}
})();
