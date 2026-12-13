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
  await article.locator('summary').press('Enter');
  assert.match(await article.innerText(),/Tu respuesta/);
  await page.waitForFunction(k => JSON.parse(localStorage.getItem(k)).rows[0].attempted > JSON.parse(localStorage.getItem(k)).rows[0].last,key);
  const correct = await article.locator('p.text-emerald-200 span').innerText();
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
  await press('Ver resumen');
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
  await page.getByRole('button',{name:'Repasar 3',exact:true}).click();
  for(let i=0;i<3;i++){
    await page.getByRole('button',{name:'Dejar en blanco'}).click();
    await page.getByRole('button',{name:i===2?'Ver resumen':'Siguiente'}).click();
  }
  await page.getByText(/Has acertado 0 de 3/).waitFor();
  console.log('Sprint',n,'en blanco y sesión de tres');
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
