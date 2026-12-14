// Run with external Playwright on NODE_PATH. Use only disposable profiles.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const os = require('node:os');

async function task(browser, base, track, id, width) {
  const page = await browser.newPage({ viewport: { width, height: 760 } });
  page.setDefaultTimeout(45000);
  await page.addInitScript(track => {
    if (!localStorage.getItem('intelforge-v1')) localStorage.setItem('intelforge-v1',
      JSON.stringify({version:3,state:{track,quizBest:{s2m1:87},xp:150}}));
  }, track);
  const key = 'alertopolis-errors-v1-' + track;
  const rows = () => page.evaluate(k=>JSON.parse(localStorage.getItem(k))?.rows, key);
  const press = name => page.getByRole('button',{name}).first().press('Enter');
  const fit = async () => assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
  await page.goto(base+'#/quiz/'+id);
  for (let i=0;i<10;i++) {
    await page.locator('main button[lang][aria-pressed]').first().press('Enter');
    await press('Responder');
    const group = page.locator('main [role=group]:focus');
    const text = await group.innerText();
    if (text.includes('Incorrecto')) break;
    if ((await page.getByRole('button',{name:/Ver resultado/}).count())) break;
    await press('Siguiente');
  }
  const [miss] = await rows();
  assert.ok(miss && miss.chosen>=0 && miss.misses===1);
  const progress = () => page.evaluate(()=> {
    const s=JSON.parse(localStorage.getItem('intelforge-v1')).state;
    return [s.xp,s.quizBest,s.srs,s.exams];
  });
  const before = await progress();
  await page.goto(base+'#/errors');
  await page.reload();
  const article = page.locator('main article').first();
  await article.waitFor().catch(async e=>{console.log(page.url(),(await page.locator('main').innerText()).slice(0,320));throw e;});
  await fit();
  assert.doesNotMatch(await page.locator('main').innerText(),/\b1 (preguntas|fallos)\b/);
  // A past error is eligible today. Opening its solution must postpone credit
  // without removing the text while the learner is still reading it.
  await page.evaluate(k=>{
    const data=JSON.parse(localStorage.getItem(k));
    Object.assign(data.rows[0],{last:Date.now()-3*86400000,attempted:Date.now()-3*86400000});
    data.rows[0].schedule.due='2026-01-01';
    localStorage.setItem(k,JSON.stringify(data));
  },key);
  await page.reload();
  const type=page.getByRole('combobox',{name:'Tipo de error'});
  await type.selectOption('due');
  await article.locator('summary').press('Enter');
  await page.waitForFunction(k=>JSON.parse(localStorage.getItem(k)).rows[0].attempted>Date.now()-60000,key);
  await page.waitForTimeout(200);
  assert.equal(await page.locator('main article details[open]').count(),1,'correction vanished under due filter');
  assert.match(await article.innerText(),/Tu respuesta/);
  await fit();
  if(track==='opo' && [390,1366].includes(width))
    await page.screenshot({path:path.join(os.tmpdir(),'due-'+width+'.png')});
  await article.locator('summary').press('Enter');
  await page.waitForFunction(()=>!document.querySelector('main article'));
  assert.ok(await type.evaluate(el=>document.activeElement===el));
  const shift = async days => {
    const time = Date.now() + days * 86400000;
    await page.clock.setFixedTime(new Date(time));
    await page.evaluate(() => document.dispatchEvent(new Event('visibilitychange')));
    return time;
  };
  await type.selectOption('pending');
  const closed = (await rows())[0].attempted;
  await shift(3);
  assert.equal((await rows())[0].attempted,closed,'closed correction changed');
  await article.locator('summary').press('Enter');
  assert.match(await article.innerText(),/Tu respuesta/);
  await page.waitForFunction(k => JSON.parse(localStorage.getItem(k)).rows[0].attempted > JSON.parse(localStorage.getItem(k)).rows[0].last,key);
  const correct = await article.locator('p.text-emerald-200 span').innerText();
  const showAnswer = async () => {
    await page.locator('main p.text-emerald-200').first().evaluate(el=>el.scrollIntoView({block:'center'}));
    await page.waitForFunction(()=>{
      const el = document.querySelector('main p.text-emerald-200');
      const r = el.getBoundingClientRect();
      return el.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2));
    });
  };
  await showAnswer();
  const back = await shift(6);
  assert.equal((await rows())[0].attempted,back,'return to visible solution');
  await page.setViewportSize({width,height:320});
  await page.evaluate(()=>window.scrollTo({top:0,behavior:'instant'}));
  await page.waitForFunction(()=>document.querySelector('main p.text-emerald-200').getBoundingClientRect().top > innerHeight);
  const away = await shift(7);
  assert.equal((await rows())[0].attempted,back,'offscreen correction changed');
  await showAnswer();
  await page.waitForFunction(([k,time])=>JSON.parse(localStorage.getItem(k)).rows[0].attempted===time,[key,away]);
  await page.setViewportSize({width,height:760});
  await press('Reintentar');
  const choice = page.locator('main button[lang]');
  await choice.first().waitFor();
  const labels = await choice.allInnerTexts();
  assert.ok(labels.includes(correct),correct);
  await choice.nth(labels.indexOf(correct)).press('Enter');
  await page.locator('main h2:focus').waitFor();
  await fit();
  assert.equal((await rows())[0].schedule.reps,0);
  assert.equal((await rows())[0].immediate,true);
  await showAnswer();
  const revisit = await shift(9);
  assert.equal((await rows())[0].attempted,revisit,'return to review feedback');
  assert.equal((await rows())[0].schedule.reps,0);
  if (track==='opo' && [390,1366].includes(width))
    await page.screenshot({path:path.join(os.tmpdir(),'return-feedback-'+width+'.png'),animations:'disabled'});
  await press('Ver resumen');
  await page.getByText(/Has acertado toda la serie/).waitFor();
  await press('Volver al cuaderno');
  await press('Repasar 1');
  await press('Dejar en blanco');
  assert.equal((await rows())[0].blanks,1);
  assert.equal((await rows())[0].chosen,-1);
  await press('Ver resumen');
  await press('Volver al cuaderno');
  await fit();
  if ([390,1366].includes(width) && track==='opo')
    await page.screenshot({path:path.join(os.tmpdir(),'notes-'+width+'.png')});
  assert.deepEqual(await progress(),before);
  await page.context().close();
  console.log(track,width,miss.id);
}

async function blanks(browser, base) {
  const page = await browser.newPage({ viewport: {width:360,height:720} });
  await page.addInitScript(()=>localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track:'opo'}})));
  await page.goto(base+'#/exam');
  const sprint = page.getByRole('button',{name:/Sprint/});
  const n = Number((await sprint.innerText()).match(/(\d+) preguntas/)[1]);
  await sprint.click();
  const saved = () => page.evaluate(()=>JSON.parse(localStorage.getItem('alertopolis-errors-v1-opo')));
  for (let i=0;i<n;i++) {
    assert.equal(await saved(),null);
    await page.getByRole('button',{name:/Dejar en blanco/}).click();
  }
  await page.locator('main h2:focus').waitFor();
  const {rows} = await saved();
  assert.equal(rows.length,n);
  assert.ok(rows.every(m=>m.blanks===1&&m.chosen===-1));
  await page.getByRole('link',{name:/Abrir cuaderno/}).click();
  await page.locator('main article').first().waitFor();
  assert.equal(await page.locator('main article').count(),n);
  for (const size of [3,5,10]) {
    await page.getByRole('button',{name:'Repasar '+size,exact:true}).click();
    for(let i=0;i<size;i++){
      await page.getByRole('button',{name:'Dejar en blanco'}).click();
      await page.getByRole('button',{name:i===size-1?'Ver resumen':'Siguiente'}).click();
    }
    await page.getByText('Has acertado 0 de '+size+'.',{exact:true}).waitFor();
    assert.equal(await page.locator('main p a').count(),1);
    await page.getByRole('button',{name:'Volver al cuaderno'}).click();
  }
  console.log('Sprint',n,'en blanco y sesiones de 3, 5 y 10');
  await page.context().close();
}

(async () => {
  const server = process.argv[2] ? null : await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser = await chromium.launch({executablePath:process.env.CH});
  try {
    for (const width of [390,1366,320,360,768,1024,1920])
      await Promise.all(Object.entries({gcti:'s1m1',secplus:'sp1m1',opo:'op1m1'})
        .map(([track,id]) => task(browser, process.argv[2] || server.resolvedUrls.local[0],track,id,width)));
    await blanks(browser,process.argv[2] || server.resolvedUrls.local[0]);
  } finally {
    await browser.close();
    server?.httpServer.close();
  }
})();
