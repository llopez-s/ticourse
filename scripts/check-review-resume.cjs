// Run after npm run build with Playwright available on NODE_PATH.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const { readdirSync } = require('node:fs');
const { resolve } = require('node:path');
const { pathToFileURL } = require('node:url');

async function task(browser,base,track,id,width) {
  const page = await browser.newPage({viewport:{width,height:760}});
  page.setDefaultTimeout(30000);
  const file = readdirSync('dist/assets').find(f=>f.startsWith('quiz-'+id+'-'));
  const {default:bank} = await import(pathToFileURL(resolve('dist/assets',file)));
  const rows = bank.slice(0,3).map((q,i)=>{
    let signature = 0;
    for(const c of JSON.stringify([q.prompt,q.choices,q.answer]))
      signature = (Math.imul(signature,31)+c.charCodeAt(0))|0;
    return {id:q.id,signature,chosen:(q.answer+1)%q.choices.length,misses:1,blanks:0,
      last:100+i,attempted:100+i,immediate:false,schedule:{reps:0,due:'2026-01-01',lapses:1,ease:2,interval:1}};
  });
  const errors = 'alertopolis-errors-v1-'+track;
  const draft = 'alertopolis-review-v1-'+track;
  await page.addInitScript(({track,errors,rows})=>{
    if(!localStorage.getItem('intelforge-v1')){
      localStorage.setItem('intelforge-v1',JSON.stringify({version:3,state:{track,quizBest:{s2m1:87},xp:150}}));
      localStorage.setItem(errors,JSON.stringify({generation:0,rows}));
    }
  },{track,errors,rows});
  const press = name => page.getByRole('button',{name,exact:true}).press('Enter');
  const fit = async () => assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
  const stored = key => page.evaluate(k=>localStorage.getItem(k),key);
  if (!process.env.BASELINE && !process.env.QUICK_BACK && track==='opo' && width===390) {
    await page.goto(base+'#/errors?due=1&review=due&limit=2');
    await page.getByRole('region',{name:'Tramo del plan de hoy'}).waitFor();
    const before = await stored(errors);
    await press('Repasar 2 preguntas del plan');
    assert.match(await page.locator('main h1:focus').innerText(),/1 de 2/);
    await press('Pausar repaso');
    await press('Cerrar serie y conservar errores');
    assert.equal(await stored(errors),before,'Opening and closing a plan must not alter notebook answers');
    assert.equal(await stored(draft),null);
  }
  await page.goto(base+'#/errors');
  await press('Repasar 3');
  await press('Dejar en blanco');
  await page.locator('h2:focus').waitFor();
  const first = await stored(errors);
  assert.equal(JSON.parse(first).rows[0].blanks,1);
  await page.reload();
  await page.locator('main article').first().waitFor();
  const resume = page.getByRole('button',{name:'Continuar repaso',exact:true});
  if (process.env.BASELINE) {
    console.log(track,width,'blank saved, resume controls:',await resume.count());
    await page.context().close();
    return;
  }
  await resume.waitFor();
  await fit();
  if (track==='opo' && [390,1366].includes(width) && process.env.SHOTS)
    await page.screenshot({path:process.env.SHOTS+'/resume-review-'+width+'.png'});
  await resume.press('Enter');
  assert.match(await page.locator('main h1:focus').innerText(),/2 de 3/);
  assert.equal(await stored(errors),first);
  await press('Pausar repaso');
  await resume.press('Enter');
  const correct=bank[1].choices[bank[1].answer].replace(/[`*]/g,'');
  await press(correct);
  await page.locator('h2:focus').waitFor();
  const target = bank[1].reviewTarget;
  const lesson = '#/learn/'+id+(target ? '?block='+target.block : '');
  await page.locator('main a[href="'+lesson+'"]').first().press('Enter');
  await page.waitForURL(url => url.hash === lesson);
  if (!process.env.QUICK_BACK) await page.locator('main a.font-mono[href="#/section/'+id.split('m')[0]+'"]').last().waitFor();
  await page.goBack();
  await page.waitForURL('**/errors');
  // Back before the lazy lesson mounts may keep the correction in memory.
  const next = page.getByRole('button',{name:'Siguiente',exact:true});
  if (process.env.QUICK_BACK) await resume.or(next).waitFor();
  if (process.env.QUICK_BACK && await next.isVisible()) {
    assert.match(await page.locator('main h1').innerText(),/2 de 3/);
    await next.press('Enter');
  } else await resume.press('Enter');
  assert.match(await page.locator('main h1:focus').innerText(),/3 de 3/);
  await press('Dejar en blanco');
  await page.locator('h2:focus').waitFor();
  const last = await stored(errors);
  await page.reload();
  await press('Ver resumen guardado');
  await page.getByText('Has acertado 1 de 3.',{exact:true}).waitFor();
  assert.equal(await stored(errors),last);
  await fit();
  await press('Volver al cuaderno');
  assert.equal(await stored(draft),null);
  const profile = JSON.parse(await stored('intelforge-v1')).state;
  assert.equal(profile.xp,150);
  assert.equal(profile.quizBest.s2m1,87);
  if (!process.env.BASELINE && !process.env.QUICK_BACK && track==='opo' && width===390) {
    await page.goto(base+'#/errors?review=practice&limit=2');
    await page.getByRole('region',{name:'Tramo del plan de hoy'}).waitFor();
    await press('Repasar 2 preguntas del plan');
    assert.match(await page.locator('main h1:focus').innerText(),/1 de 2/);
    await press('Pausar repaso');
    await press('Cerrar serie y conservar errores');
    assert.equal(await stored(errors),last);
    assert.equal(await stored(draft),null);
  }
  await page.context().close();
  console.log(track,width,'ok');
}

(async () => {
  const server = process.argv[2] ? null : await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser = await chromium.launch({executablePath:process.env.CH});
  try {
    for (const width of process.env.BASELINE ? [390] : process.env.QUICK_BACK ? [320] : [390,1366,320,360,768,1024,1920])
      await Promise.all(Object.entries({gcti:'s1m1',secplus:'sp1m1',opo:'op1m1'})
        .map(([track,id]) => task(browser, process.argv[2] || server.resolvedUrls.local[0],track,id,width)));
  } finally {
    await browser.close();
    server?.httpServer.close();
  }
})();
