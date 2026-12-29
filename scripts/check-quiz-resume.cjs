// Disposable browser contexts. Pass a base URL; --focus-only runs the narrow-screen regression.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');

async function run(browser, url, track, id, width, fixedTime) {
  const page = await browser.newPage({viewport:{width,height:800}});
  const key = 'alertopolis:quiz:v1:' + id;
  page.setDefaultTimeout(16000);
  try {
    if (fixedTime !== undefined) await page.clock.setFixedTime(new Date(fixedTime));
    await page.addInitScript(track => {
      if (!localStorage.getItem('intelforge-v1'))
        localStorage.setItem('intelforge-v1', JSON.stringify({version:3,state:{track,xp:150}}));
    }, track);
    const choices = page.locator('main button[lang][aria-pressed]');
    const confidence = page.locator('main button[aria-pressed]:not([lang])').last();
    const grade = page.getByRole('button',{name:'Responder'});
    const feedback = page.locator('[role=group]:focus');
    const data = () => page.evaluate(track => {
      const {xp,calibration,quizBest} = JSON.parse(localStorage.getItem('intelforge-v1')).state;
      return {xp,calibration,quizBest,errors:localStorage.getItem('alertopolis-errors-v1-'+track)};
    },track);
    const reload = async () => {
      await page.reload({waitUntil:'domcontentloaded'});
      await page.getByText(/Intento recuperado/).waitFor();
      await choices.first().waitFor();
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
    };
    await page.goto(url+'#/quiz/'+id);
    await choices.nth(1).press('Enter');
    await confidence.press('Enter');
    const options = await choices.allInnerTexts();
    await reload();
    assert.deepEqual(await choices.allInnerTexts(),options);
    assert.equal(await choices.nth(1).getAttribute('aria-pressed'),'true');
    assert.equal(await confidence.getAttribute('aria-pressed'),'true');
    await grade.press('Enter');
    await feedback.waitFor();
    const first = await data();
    assert.equal(first.calibration.high.n,1);
    const correction = await feedback.locator('p').last().innerText();
    await reload();
    await feedback.waitFor();
    assert.equal(await feedback.locator('p').last().innerText(),correction);
    assert.ok(await choices.first().isDisabled());
    const recovered = await data();
    const previousRows = JSON.parse(first.errors)?.rows ?? [];
    const currentRows = JSON.parse(recovered.errors)?.rows ?? [];
    if (previousRows.length) {
      assert.ok(currentRows[0].attempted >= previousRows[0].attempted);
      previousRows[0].attempted = currentRows[0].attempted;
      first.errors = JSON.stringify({...JSON.parse(first.errors), rows:previousRows});
    }
    assert.deepEqual(recovered,first);
    await page.evaluate(()=>new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(()=>done()))));
    assert.ok(await feedback.evaluate(el=>{
      const r=el.getBoundingClientRect();
      return el.contains(document.elementFromPoint(r.x+r.width/2,r.y+20));
    }));
    await page.keyboard.press('Tab');
    assert.match(await page.locator(':focus').innerText(),/Siguiente/);
    await page.keyboard.press('Enter');
    await grade.waitFor();
    const second = await choices.allInnerTexts();
    await reload();
    assert.deepEqual(await choices.allInnerTexts(),second);
    assert.ok(await grade.isDisabled());
    assert.deepEqual(await data(),first);
    if (track==='opo' && [390,1366].includes(width) && process.env.SHOTS) {
      await page.evaluate(()=>window.scrollTo({top:0,behavior:'instant'}));
      await page.screenshot({path:process.env.SHOTS+'/quiz-resume-'+width+'.png',animations:'disabled'});
    }
    const reset = page.getByRole('button',{name:'Empezar de nuevo'});
    page.once('dialog',d=>d.dismiss());
    await reset.press('Enter');
    assert.deepEqual(await choices.allInnerTexts(),second);
    if (width===320) {
      page.once('dialog',d=>d.accept());
      await reset.press('Enter');
      await reset.waitFor({state:'hidden'});
      assert.deepEqual(await data(),first);
    } else {
      let n=1;
      while (++n<30) {
        await choices.first().press('Enter');
        await grade.press('Enter');
        await feedback.waitFor();
        const next=page.getByRole('button',{name:/Siguiente|Ver resultado/}).last();
        const end=(await next.innerText()).includes('Ver resultado');
        await next.press('Enter');
        if (end) break;
      }
      await page.locator('[data-quiz-result]').waitFor();
      const last=await data();
      assert.equal(last.calibration.med.n+last.calibration.high.n,n);
      assert.ok(id in last.quizBest);
    }
    assert.equal(await page.evaluate(k=>sessionStorage.getItem(k),key),null);
    console.log(track,width,'ok');
  } finally { await page.close(); }
}

async function failures(browser, url) {
  const key = 'alertopolis:quiz:v1:op1m1';
  for (const reason of ['blocked','quota','corrupt','future']) {
    const page = await browser.newPage({viewport:{width:320,height:680}});
    try {
      await page.addInitScript(({key,reason})=>{
        if (reason==='blocked') Object.defineProperty(window,'sessionStorage',{get(){throw Error();}});
        if (reason==='future') sessionStorage.setItem(key,'{"v":99}');
        if (reason==='corrupt') sessionStorage.setItem(key,'{');
      },{key,reason});
      await page.goto(url+'#/quiz/op1m1');
      await page.locator('main button[lang][aria-pressed]').first().press('Enter');
      if (reason==='quota') await page.evaluate(()=>{
        const write=Storage.prototype.setItem;
        Storage.prototype.setItem=function(k,v){
          if (this===sessionStorage) throw new DOMException('Quota','QuotaExceededError');
          write.call(this,k,v);
        };
      });
      await page.getByRole('button',{name:'Responder'}).press('Enter');
      await page.locator('[role=group]:focus').waitFor();
      await page.getByText(/No se puede guardar este intento/).waitFor();
      if (reason!=='blocked') assert.equal(await page.evaluate(k=>sessionStorage.getItem(k),key),
        reason==='quota'?null:reason==='future'?'{"v":99}':'{');
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),320);
      console.log(reason,'ok');
    } finally { await page.close(); }
  }
}

async function back(browser,url) {
  const page=await browser.newPage({viewport:{width:360,height:740}});
  try {
    const choices=page.locator('main button[lang][aria-pressed]');
    await page.goto(url+'#/quiz/op1m1');
    await choices.first().press('Enter');
    const before=await choices.allInnerTexts();
    await page.evaluate(()=>{location.hash='/quiz/s1m1';});
    await page.locator('main button[lang=en][aria-pressed]').nth(2).press('Enter');
    await page.goBack();
    await page.getByText(/Intento recuperado/).waitFor();
    assert.deepEqual(await choices.allInnerTexts(),before);
    assert.equal(await choices.first().getAttribute('aria-pressed'),'true');
    await page.goForward();
    await page.locator('main button[lang=en][aria-pressed]').first().waitFor();
    assert.equal(await choices.nth(2).getAttribute('aria-pressed'),'true');
    console.log('back ok');
  } finally { await page.close(); }
}

(async()=>{
  const baseArg=process.argv.slice(2).find(arg=>!arg.startsWith('--'));
  const server=baseArg?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try {
    const url=baseArg||server.resolvedUrls.local[0];
    // This seed produces a long recovered correction at 320px. The focused
    // verdict must stay visible beneath the measured sticky header.
    const focusSeed=Date.UTC(2026,0,15,12);
    if(process.argv.includes('--focus-only')) {
      await run(browser,url,'opo','op1m1',320,focusSeed);
      return;
    }
    await failures(browser,url);
    await back(browser,url);
    for (const width of [390,1366,320,360,768,1024,1920])
      await Promise.all(Object.entries({gcti:'s1m1',secplus:'sp1m1',opo:'op1m1'}).map(
        ([track,id])=>run(browser,url,track,id,width,width===320&&track==='opo'?focusSeed:undefined)));
  } finally { await browser.close(); server?.httpServer.close(); }
})();
