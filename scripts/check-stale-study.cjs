// Simulate data written after reset while the old document has not seen its notice.
// Use fresh Chromium contexts only. All data below are fictional.
const assert = require('node:assert/strict');
const { chromium } = require('playwright');

async function check(browser, base, track, lesson) {
  const page = await browser.newPage({ viewport: { width:390, height:844 } });
  page.setDefaultTimeout(45000);
  await page.addInitScript(track => {
    localStorage.setItem('intelforge-v1', JSON.stringify({version:3,state:{track,resetGeneration:0}}));
  }, track);
  await page.goto(base+'#/learn/'+lesson);
  await page.locator('main h1').first().waitFor();
  const reading = 'alertopolis-reading-v1-'+track;
  const errors = 'alertopolis-errors-v1-'+track;
  await page.keyboard.press('End');
  await page.waitForFunction(k=>!!localStorage.getItem(k),reading);
  const positionOK = await page.evaluate(k=>{
    const newer=JSON.parse(localStorage.getItem(k));
    newer[0].generation=2;
    const saved=JSON.stringify(newer);
    window.scrollBy({top:-innerHeight,behavior:'instant'});
    window.dispatchEvent(new Event('scroll'));
    localStorage.setItem(k,saved);
    window.dispatchEvent(new Event('pagehide'));
    return localStorage.getItem(k)===saved;
  },reading);
  await page.goto(base+'#/quiz/'+lesson);
  const choose = async () => {
    await page.locator('main button[lang][aria-pressed]').first().press('Enter');
    await page.getByRole('button',{name:'Responder',exact:true}).press('Enter');
    await page.locator('main [role=group]:focus').waitFor();
  };
  await choose();
  const saved=await page.evaluate(k=>{
    const data=JSON.parse(localStorage.getItem(k));
    data.generation=2;
    const raw=JSON.stringify(data);
    localStorage.setItem(k,raw);
    return raw;
  },errors);
  await page.getByRole('button',{name:/Siguiente/}).press('Enter');
  await page.locator('main p:focus[lang]').waitFor();
  await choose();
  const notebookOK=await page.evaluate(k=>localStorage.getItem(k),errors)===saved;
  console.log(track,{positionOK,notebookOK});
  assert.ok(positionOK && notebookOK,track);
  await page.context().close();
}

(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try {
    for(const [track,lesson] of Object.entries({opo:'op1m1',gcti:'s1m1',secplus:'sp1m1'}))
      await check(browser,process.argv[2]||server.resolvedUrls.local[0],track,lesson);
  } finally {
    await browser.close();
    await server?.httpServer.close();
  }
})().catch(err=>{console.error(err);process.exitCode=1;});
