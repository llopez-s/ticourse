// Temporary profiles only. Resume a live attempt after resizing and going back.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const key = 'alertopolis-security-learning-v1';

async function run(browser, base, form, width) {
  const page = await browser.newPage({ viewport: { width, height: 800 } });
  page.setDefaultTimeout(12000);
  try {
    await page.clock.install();
    await page.goto(base + '#/security/assessment/' + form);
    await page.getByText('Comenzar evaluación').press('Enter');
    const saved = () => page.evaluate(k => JSON.parse(localStorage.getItem(k)).attempts, key);
    const before = await saved();
    const button = name => page.getByRole('button',{name,exact:true});
    const nav = page.getByText('Navegar y revisar preguntas marcadas');
    await nav.press('Enter');
    await button('Elemento 8').press('Enter');
    await button('Anterior').press('Enter');
    await button('Siguiente').press('Enter');
    const question = page.locator('legend');
    const prompt = await question.innerText();
    await button('Marcar para revisar').press('Enter');
    const marked = await saved();
    assert.equal(marked[0].deadline,before[0].deadline);
    assert.deepEqual(marked[0].flagged,[before[0].itemIds[7]]);
    await page.setViewportSize({width:width===320?1366:320,height:780});
    await page.reload();
    const restored = async () => {
      await page.getByText(/Has vuelto a la pregunta 8/).waitFor();
      await page.locator('legend:focus').waitFor();
      assert.equal(await question.innerText(),prompt);
      await button('Quitar marca').waitFor();
      assert.deepEqual(await saved(),marked);
      await page.waitForFunction(() => {
        const el = document.querySelector('legend');
        const r = el.getBoundingClientRect();
        return el.contains(document.elementFromPoint(r.left+4,r.top+4));
      });
    };
    await restored();
    await page.setViewportSize({width,height:800});
    await page.getByRole('link',{name:/Evaluaciones y evidencias/}).press('Enter');
    await page.waitForURL('**/security/study?view=exam');
    await page.getByText('Navegar y revisar preguntas marcadas').waitFor({state:'detached'});
    await page.locator('main h1').first().waitFor();
    await page.goBack();
    await restored();
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth),width);
    if (form === 'form-A' && [390,1366].includes(width)) {
      if (process.env.SHOTS) await page.screenshot({path:process.env.SHOTS+'/position-security-'+width+'.png'});
      await page.addScriptTag({path:require.resolve('axe-core/axe.min.js')});
      assert.deepEqual(await page.evaluate(async () => (await axe.run()).violations.map(v=>v.id)),[]);
    }
    await button('Anterior').press('Enter');
    await page.reload();
    await page.getByText(/Has vuelto a la pregunta 7/).waitFor();
    if (width === 390) {
      await page.clock.fastForward(100*60*1000);
      await button('Repetir para practicar').waitFor();
      const completed = await saved();
      assert.equal(completed.length,1);
      assert.equal(completed[0].finishedAt,marked[0].deadline);
      await page.reload();
      await button('Repetir para practicar').press('Enter');
      await button('Marcar para revisar').waitFor();
      assert.match(await page.locator('[aria-current=step]').getAttribute('aria-label'),/^Elemento 1$/);
      assert.equal((await saved()).length,2);
    }
    console.log(form,width,'restored');
  } finally { await page.context().close(); }
}
(async () => {
  const server = process.argv[2] ? null : await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser = await chromium.launch({executablePath:process.env.CH});
  try {
    for (const form of ['form-A','form-B','form-C','foundation-exit'])
      for (const width of [390,1366,320,360,768,1024,1920])
        await run(browser,process.argv[2]||server.resolvedUrls.local[0],form,width);
  } finally { await browser.close(); server?.httpServer.close(); }
})();
