// Run with external Playwright against the build or the published URL.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');

async function study(browser, base, width) {
  const page = await browser.newPage({ viewport: { width, height: 760 } });
  page.setDefaultTimeout(30000);
  const old = { ease:2.4, interval:8, reps:2, lapses:1, due:'2025-01-01' };
  await page.addInitScript(card => {
    if (!localStorage.getItem('intelforge-v1')) localStorage.setItem('intelforge-v1',
      JSON.stringify({ version:4, state:{ track:'gcti', srs:{fc315:card} } }));
  }, old);
  const main = page.locator('main');
  const fit = async () => assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
  try {
    await page.goto(base+'#/cards');
    await main.locator('button:visible').first().press('Enter');
    await main.getByText('STIX vs TAXII',{exact:true}).waitFor();
    await main.getByRole('button',{name:'Mostrar respuesta'}).press('Enter');
    const answer = main.getByText(/Channel operations are left/);
    await answer.waitFor();
    assert.equal(await answer.getAttribute('lang'),'en');
    assert.ok(await answer.evaluate(el=>document.activeElement===el));
    await fit();
    await page.goto(base+'#/glossary');
    await main.locator('input').first().fill('TAXII');
    await main.getByText(/Las operaciones de los canales/).waitFor();
    await page.waitForFunction(()=>document.querySelectorAll('main .space-y-2 > div').length===2);
    await fit();
    await page.goto(base+'#/search');
    for (const [term,n] of [['TAXII',5],['STIX',12]]) {
      await main.locator('input').first().fill(term);
      await main.getByText(n+' resultados para «'+term+'»',{exact:true}).waitFor();
      await fit();
    }
    await main.locator('a[href="#/learn/s3m5"]').first().press('Enter');
    await main.getByText(/deja sus operaciones para una versión futura/).waitFor();
    const code = main.locator('pre').filter({hasText:'created_by_ref'});
    assert.equal(JSON.parse(await code.innerText()).object_marking_refs[0],
      'marking-definition--939a9414-2ddd-4d32-a0cd-375ea402b003');
    await fit();
    await page.goBack();
    await main.getByText('12 resultados para «STIX»',{exact:true}).waitFor();
    assert.deepEqual(await page.evaluate(()=>JSON.parse(localStorage.getItem('intelforge-v1')).state.srs.fc315),old);
    console.log('gcti',width,'card, glossary, search, lesson and back ok');
  } finally { await page.context().close(); }
}

(async()=>{
  const server = process.argv[2] ? null : await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser = await chromium.launch({executablePath:process.env.CH});
  try {
    for(const width of [390,1366,320,360,768,1024,1920])
      await study(browser,process.argv[2] || server.resolvedUrls.local[0],width);
  } finally {await browser.close();server?.httpServer.close();}
})();
