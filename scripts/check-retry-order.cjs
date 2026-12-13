// Run after npm run build. A fresh, fictional profile per lesson.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');

async function observe(page) {
  const attempts = new Map();
  const options = page.getByRole('group',{ name: 'Opciones de respuesta' }).getByRole('button');
  for (let i=0; i<40; i++) {
    if(i) await page.locator('p:focus[lang]').waitFor();
    await options.first().waitFor();
    const before = await options.allTextContents();
    assert.equal(before.length,4);
    const key = await page.locator('main p[lang].font-medium').textContent();
    assert.ok(!attempts.has(key), 'Expected each prompt once');
    attempts.set(key,before);
    if (!i && process.env.SHOTS) {
      await options.first().focus();
      await page.screenshot({animations:'disabled',path:process.env.SHOTS+'/order-'+page.url().split('/').pop()+'.png'});
    }
    await options.first().press('Enter');
    await page.getByRole('button',{name:'Responder',exact:true}).press('Enter');
    const next=page.getByRole('button',{name:/^(Siguiente →|Ver resultado)$/});
    const last=(await next.innerText()).includes('resultado');
    assert.deepEqual(await options.allTextContents(),before,'Order changed on confirmation');
    await next.press('Enter');
    if (last) break;
  }
  await page.locator('h2:focus').waitFor();
  const compared = await page.locator('main details ul').evaluateAll(lists =>
    lists.map(ul=>[ul.closest('details').parentElement.querySelector('span[lang]').textContent,
      Array.from(ul.querySelectorAll('li strong'),el=>el.textContent.replace(/:$/, ''))]));
  assert.ok(compared.length>0);
  let aligned=0;
  for (const [key,choices] of compared) {
    const asked=attempts.get(key);
    assert.ok(asked,'Comparison belongs to another question');
    assert.deepEqual([...asked].sort(),[...choices].sort());
    if (JSON.stringify(asked)===JSON.stringify(choices)) aligned++;
  }
  if (process.env.SHOTS) {
    const control=page.locator('main details summary').first();
    await control.press('Enter');
    await control.evaluate(el=>window.scrollBy({top:el.getBoundingClientRect().top-135,behavior:'instant'}));
    await page.screenshot({animations:'disabled',path:process.env.SHOTS+'/order-review-'+page.url().split('/').pop()+'.png'});
  }
  return {attempts,aligned,compared:compared.length};
}

(async () => {
  const server = process.argv[2] ? null : await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser = await chromium.launch({executablePath:process.env.CH});
  try {
    for(const [track,id] of [['gcti','s4m5'],['opo','op2m4'],['secplus','sp1m1']]){
      const page = await browser.newPage({viewport:{width:390,height:844}});
      await page.addInitScript(track=>localStorage.setItem('intelforge-v1',JSON.stringify({version:3,state:{track}})),track);
      await page.goto((process.argv[2] || server.resolvedUrls.local[0])+'#/quiz/'+id,{waitUntil:'domcontentloaded'});
      const first = await observe(page);
      await page.getByRole('button',{name:/Reintentar/}).press('Enter');
      const second = await observe(page);
      assert.equal(first.attempts.size,second.attempts.size);
      let changed=0;
      for(const [key,choices] of second.attempts){
        assert.ok(first.attempts.has(key));
        if(JSON.stringify(first.attempts.get(key))!==JSON.stringify(choices)) changed++;
      }
      console.log(id, {questions:first.attempts.size,changed,aligned:first.aligned+second.aligned,compared:first.compared+second.compared});
      assert.ok(changed>0, 'Identical order throughout both attempts');
      assert.equal(first.aligned+second.aligned,first.compared+second.compared);
      await page.close();
    }
  } finally {
    await browser.close();
    await server?.httpServer.close();
  }
})().catch(err=>{console.error(err);process.exitCode=1;});
