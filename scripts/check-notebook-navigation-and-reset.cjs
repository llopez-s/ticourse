// Run after the build with external Playwright; disposable local profiles only.
const assert = require('node:assert/strict');
const { chromium } = require('playwright');
const { readdirSync } = require('node:fs');
const { pathToFileURL } = require('node:url');
const path = require('node:path');

async function fixtures() {
  const name = readdirSync('dist/assets').find(f => f.startsWith('quiz-op1m1-'));
  assert.ok(name, 'Run the local build first');
  const { default: bank } = await import(pathToFileURL(path.resolve('dist/assets', name)));
  assert.ok(bank.length >= 2);
  return bank.slice(0, 2).map((q, i) => {
    let signature = 0;
    for (const c of JSON.stringify([q.prompt, q.choices, q.answer]))
      signature = (Math.imul(signature, 31) + c.charCodeAt(0)) | 0;
    const at = Date.now() - (i ? 60_000 : 3 * 86400000);
    return { id:q.id, signature, chosen:(q.answer+1)%q.choices.length, misses:1, blanks:0,
      last:at, attempted:at, immediate:false,
      schedule:{ due:'2020-01-01', interval:0, ease:2.3, lapses:0, reps:0 } };
  });
}
async function navigation(browser, base, rows, width) {
  const page = await browser.newPage({ viewport:{ width, height:760 } });
  try {
    await page.addInitScript(rows => {
      if (!localStorage.getItem('intelforge-v1')) {
        localStorage.setItem('intelforge-v1', JSON.stringify({version:4,state:{track:'opo'}}));
        localStorage.setItem('alertopolis-errors-v1-opo', JSON.stringify({generation:0,rows}));
      }
    },rows);
    await page.goto(base+'#/errors');
    const filter = page.getByRole('combobox',{name:'Tipo de error'});
    await filter.waitFor();
    assert.equal(await page.locator('main article').count(),2);
    const original = await page.evaluate(()=>localStorage.getItem('alertopolis-errors-v1-opo'));
    const select = async expected => {
      await page.waitForFunction(value=>document.querySelector('select[aria-label="Tipo de error"]')?.value===value,expected);
    };
    await filter.selectOption('repeat');
    await page.evaluate(()=>{ location.hash='/errors?due=1'; });
    await select('due');
    assert.equal(await page.locator('main article').count(),1);
    // Browser history stays in the same component, but changes the requested view.
    await page.evaluate(()=>history.back());
    await select('pending');
    assert.equal(await page.locator('main article').count(),2);
    await page.evaluate(()=>history.forward());
    await select('due');
    await filter.selectOption('all');
    assert.equal(await page.locator('main article').count(),2);
    await page.evaluate(()=>{ location.hash='/errors?due=1&review=due&limit=1'; });
    await page.getByRole('region',{name:'Tramo del plan de hoy'}).waitFor();
    await page.getByRole('link',{name:'Ver cuaderno completo'}).click();
    await select('due');
    assert.equal(await page.locator('main article').count(),1);
    assert.equal(await page.evaluate(()=>localStorage.getItem('alertopolis-errors-v1-opo')),original);
  } finally { await page.context().close(); }
}
async function reset(browser, base, width) {
  const context = await browser.newContext({viewport:{width,height:760}});
  try {
    await context.addInitScript(()=>{
      if (!localStorage.getItem('intelforge-v1'))
        localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track:'opo'}}));
    });
    const quiz = await context.newPage();
    await quiz.goto(base+'#/quiz/op1m1');
    const option = quiz.locator('main button[lang][aria-pressed]').first();
    await option.click();
    await quiz.getByRole('button',{name:'Responder'}).waitFor();
    const profile = await context.newPage();
    await profile.goto(base+'#/profile');
    await profile.getByRole('button',{name:/Resetear progreso/}).click();
    await profile.getByRole('button',{name:'Sí, borrar el progreso local'}).click();
    await quiz.getByRole('alert').filter({hasText:'Este intento pertenece a un perfil anterior'}).waitFor();
    assert.equal(await quiz.getByRole('button',{name:'Responder'}).count(),0);
    const progress = () => quiz.evaluate(()=>JSON.parse(localStorage.getItem('intelforge-v1')).state);
    assert.equal((await progress()).totals.questions,0);
    await quiz.getByRole('link',{name:'Volver al panel'}).last().click();
    await quiz.goto(base+'#/quiz/op1m1');
    await quiz.locator('main button[lang][aria-pressed]').first().click();
    await quiz.getByRole('button',{name:'Responder'}).click();
    await quiz.waitForFunction(()=>JSON.parse(localStorage.getItem('intelforge-v1')).state.totals.questions===1);
    assert.equal((await progress()).totals.questions,1);
  } finally { await context.close(); }
}
(async () => {
  const server = process.argv[2] ? null : await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const base = process.argv[2] || server.resolvedUrls.local[0];
  const browser = await chromium.launch({executablePath:process.env.CH});
  try {
    assert.ok(['127.0.0.1','localhost','[::1]'].includes(new URL(base).hostname),'Local preview only');
    const rows = await fixtures();
    for(const width of [390,1366]) {
      await navigation(browser,base,rows,width);
      await reset(browser,base,width);
      console.log(width,'notebook route filters and cross-tab quiz reset');
    }
  } finally { await browser.close(); server?.httpServer.close(); }
})();
