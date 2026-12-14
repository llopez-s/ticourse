// Temporary profiles only. Simulate a full Security+ workbook after starting.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const key = 'alertopolis-security-learning-v1';

async function run(browser, base, form, width) {
  const page = await browser.newPage({ viewport: { width, height: 800 } });
  page.setDefaultTimeout(12000);
  try {
    await page.addInitScript(key => {
      const save = Storage.prototype.setItem;
      Storage.prototype.setItem = function(k, v) {
        if (k === key && window.full) throw new DOMException('Full', 'QuotaExceededError');
        return save.call(this, k, v);
      };
    }, key);
    await page.goto(base + '#/security/assessment/' + form);
    await page.getByText('Comenzar evaluación').press('Enter');
    const control = page.locator('fieldset input, fieldset select').first();
    await control.waitFor();
    const saved = () => page.evaluate(k => JSON.parse(localStorage.getItem(k)).attempts, key);
    const before = await saved();
    assert.equal(before.length, 1);
    await page.evaluate(() => window.full = true);
    if (await control.evaluate(el => el.tagName === 'SELECT')) await control.selectOption({index:1});
    else await control.press('Space');
    const selected = () => control.evaluate(el => el.checked || el.selectedIndex > 0);
    assert.ok(await selected());
    await page.getByText('Marcar para revisar',{exact:true}).press('Enter');
    assert.ok(await selected());
    assert.deepEqual(await saved(), before);
    const retry = page.getByRole('button',{name:'Reintentar guardado'});
    await retry.focus();
    await retry.evaluate(el => el.scrollIntoView({block:'center'}));
    await page.waitForFunction(() => {
      const el = document.activeElement;
      const r = el.getBoundingClientRect();
      return el.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2));
    });
    assert.match(await page.locator('main [role=alert]').innerText(),/solo en esta pestaña/);
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth),width);
    if (form === 'form-A' && [390,1366].includes(width)) {
      if (process.env.SHOTS) await page.screenshot({path:process.env.SHOTS+'/quota-security-'+width+'.png'});
      await page.addScriptTag({path:require.resolve('axe-core/axe.min.js')});
      assert.deepEqual(await page.evaluate(async () => (await axe.run()).violations.map(v=>v.id)),[]);
    }
    if (width === 390) {
      const dialog = page.waitForEvent('dialog');
      await page.evaluate(() => { setTimeout(() => location.reload(), 0); });
      const warning = await dialog;
      assert.equal(warning.type(), 'beforeunload');
      await warning.dismiss();
      assert.ok(await selected());
    }
    await page.evaluate(() => window.full = false);
    await retry.press('Enter');
    await page.locator('legend:focus').waitFor();
    const after = await saved();
    assert.equal(after.length,1);
    assert.equal(after[0].deadline,before[0].deadline);
    assert.equal(after[0].id,before[0].id);
    assert.equal(after[0].flagged.length,1);
    assert.deepEqual(Object.keys(after[0].answers),after[0].flagged);
    assert.equal(await page.evaluate(() => window.dispatchEvent(new Event('beforeunload',{cancelable:true}))),true);
    await page.reload();
    await page.getByText('Quitar marca',{exact:true}).waitFor();
    assert.ok(await selected());
    assert.deepEqual(await saved(),after);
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
