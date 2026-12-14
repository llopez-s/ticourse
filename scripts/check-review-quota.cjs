// Run with Playwright on NODE_PATH against the matching compiled quiz bank.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const { readdirSync } = require('node:fs');
const { pathToFileURL } = require('node:url');
const { resolve, join } = require('node:path');
const { tmpdir } = require('node:os');

async function run(browser,base,track,lesson,width) {
  const file = readdirSync('dist/assets').find(f=>f.startsWith('quiz-'+lesson+'-'));
  const [q] = (await import(pathToFileURL(resolve('dist/assets',file)))).default;
  let signature = 0;
  for (const c of JSON.stringify([q.prompt,q.choices,q.answer])) signature=(Math.imul(signature,31)+c.charCodeAt(0))|0;
  const page = await browser.newPage({viewport:{width,height:760}});
  page.setDefaultTimeout(15000);
  const key = 'alertopolis-errors-v1-' + track;
  await page.addInitScript(({key,track,id,signature,chosen})=>{
    if (!localStorage.getItem(key)) {
      localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track,xp:70}}));
      const row={id,signature,chosen,last:Date.now()-4*86400000,attempted:Date.now()-2*86400000,
        misses:1,blanks:0,immediate:false,schedule:{reps:1,ease:2.3,due:'2025-01-01',lapses:0,interval:1}};
      localStorage.setItem(key,JSON.stringify({generation:0,rows:[row]}));
    }
    const original=Storage.prototype.setItem;
    Storage.prototype.setItem=function(name,value) {
      if (name===key && window.full) throw new DOMException('Full','QuotaExceededError');
      return original.call(this,name,value);
    };
  },{key,track,id:q.id,signature,chosen:(q.answer+1)%q.choices.length});
  const read=()=>page.evaluate(k=>JSON.parse(localStorage.getItem(k)).rows[0],key);
  await page.goto(base+'#/errors?due=1');
  const article=page.locator('main article');
  await article.waitFor();
  const before=await read();
  await page.evaluate(()=>window.full=true);
  await article.locator('summary').press('Enter');
  await page.locator('main [role=alert]').first().waitFor();
  const correct=await article.locator('p.text-emerald-200 span').innerText();
  assert.deepEqual(await read(),before);
  const retry=page.getByRole('button',{name:'Guardar cambios del cuaderno'});
  await retry.press('Enter');
  await page.getByText(/Los cambios siguen sin guardarse/).waitFor();
  assert.deepEqual(await read(),before);
  assert.equal(await page.getByRole('button',{name:'Repasar 1'}).count(),0);
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
  if(track==='opo' && [390,1366].includes(width)) {
    await page.evaluate(()=>window.scrollTo(0,0));
    await page.screenshot({path:join(tmpdir(),'review-full-'+width+'.png'),animations:'disabled'});
  }
  await page.evaluate(()=>location.hash='/');
  const panel=page.getByText('Cambios sin guardar en esta pestaña');
  await panel.waitFor();
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
  await panel.locator('..').press('Enter');
  await retry.waitFor();
  assert.deepEqual(await read(),before);
  await page.evaluate(()=>window.full=false);
  await page.getByRole('button',{name:'Reintentar'}).press('Enter');
  const choices=page.locator('main button[lang]');
  await choices.first().waitFor();
  const index=(await choices.allInnerTexts()).indexOf(correct);
  assert.ok(index>=0);
  await choices.nth(index).press('Enter');
  await page.locator('main h2:focus').waitFor();
  const after=await read();
  assert.equal(after.schedule.reps,1);
  assert.equal(after.immediate,true);
  assert.equal(await page.locator('main [role=alert]').count(),0);
  await page.getByText(/Acierto de práctica/).waitFor();
  assert.equal(await page.locator('main p span[lang]').filter({hasText:correct}).count(),1);
  const primary=await page.getByRole('button',{name:'Ver resumen'}).boundingBox();
  const pause=await page.getByRole('button',{name:'Pausar repaso'}).boundingBox();
  assert.ok(pause.x-primary.x-primary.width>=8 || pause.y-primary.y-primary.height>=8);
  assert.ok(await page.locator('main h2:focus').evaluate(el=>{
    const r=el.getBoundingClientRect();
    return el.contains(document.elementFromPoint(r.left+10,r.top+r.height/2));
  }));
  if(track==='opo' && [390,1366].includes(width))
    await page.screenshot({path:join(tmpdir(),'practice-credit-'+width+'.png'),animations:'disabled'});
  const press=name=>page.getByRole('button',{name,exact:true}).press('Enter');
  await press('Ver resumen');
  await press('Volver al cuaderno');
  await page.getByRole('combobox',{name:'Tipo de error'}).selectOption('pending');
  await press('Reintentar pregunta 1');
  await page.evaluate(()=>window.full=true);
  await press('Dejar en blanco');
  await page.getByRole('heading',{name:'En blanco'}).waitFor();
  assert.deepEqual(await read(),after);
  await page.evaluate(()=>window.full=false);
  await retry.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
  assert.ok(await retry.evaluate(el=>{
    const r=el.getBoundingClientRect();
    return r.height>=44 && el.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2));
  }));
  await retry.press('Enter');
  await page.getByText('Cambios del cuaderno guardados.').waitFor();
  const saved=await read();
  assert.equal(saved.blanks,1);
  assert.equal(saved.misses,1);
  assert.equal(saved.schedule.reps,0);
  await page.reload();
  await press('Ver resumen guardado');
  await page.getByRole('heading',{name:'Resultado del repaso'}).waitFor();
  assert.deepEqual(await read(),saved);
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
  await press('Volver al cuaderno');
  // Simulate two later visits with no intervening reveal.
  for (const n of [1,2]) {
    await page.evaluate(k=>{
      const data=JSON.parse(localStorage.getItem(k));
      data.rows[0].attempted=Date.now()-3*86400000;
      data.rows[0].schedule.due='2025-01-01';
      localStorage.setItem(k,JSON.stringify(data));
    },key);
    await page.reload();
    await press('Reintentar pregunta 1');
    await choices.first().waitFor();
    const correctIndex=(await choices.allInnerTexts()).indexOf(correct);
    assert.ok(correctIndex>=0);
    await choices.nth(correctIndex).press('Enter');
    await page.getByText(n===1?/Primer acierto espaciado/:/Ya has conseguido dos aciertos espaciados/).waitFor();
    assert.equal((await read()).schedule.reps,n);
    await press('Ver resumen');
    if(n===1) await page.getByText(/Un acierto espaciado · Próximo repaso desde/).waitFor();
    else {
      await page.getByText(/Cada pregunta tiene dos aciertos espaciados/).waitFor();
      await page.getByText(/Sin repaso pendiente/).waitFor();
      assert.doesNotMatch(await page.locator('main').innerText(),/Próximo repaso desde/);
      if(track==='opo' && [390,1366].includes(width))
        await page.screenshot({path:join(tmpdir(),'spaced-summary-'+width+'.png'),animations:'disabled'});
    }
    await press('Volver al cuaderno');
  }
  await page.getByRole('combobox',{name:'Tipo de error'}).selectOption('pending');
  assert.equal(await article.count(),0);
  await page.getByRole('combobox',{name:'Tipo de error'}).selectOption('all');
  assert.match(await article.innerText(),/Sin repaso pendiente/);
  console.log(track,width,'ok');
  await page.context().close();
}

(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try {
    for (const width of [390,1366,320,360,768,1024,1920]) await Promise.all(Object.entries({gcti:'s1m1',secplus:'sp1m1',opo:'op1m1'})
      .map(([track,id])=>run(browser,process.argv[2]||server.resolvedUrls.local[0],track,id,width)));
  } finally {await browser.close();server?.httpServer.close();}
})();
