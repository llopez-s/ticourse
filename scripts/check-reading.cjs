// NODE_PATH points to external Playwright. CH selects a Chromium executable.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const os = require('node:os');

async function task(browser, base, track, id, width) {
  const page = await browser.newPage({ viewport: { width, height: 760 } });
  page.setDefaultTimeout(45000);
  await page.addInitScript(track => {
    if (!localStorage.getItem('intelforge-v1')) localStorage.setItem('intelforge-v1',
      JSON.stringify({ version: 3, state: { track, xp: 150, quizBest: { s2m1: 87 } } }));
  }, track);
  await page.goto(base + '#/learn/' + id);
  const title = page.locator('main h1').first();
  await title.waitFor();
  await page.keyboard.press('End');
  const key = 'alertopolis-reading-v1-' + track;
  await page.waitForFunction(k => !!localStorage.getItem(k), key);
  await page.keyboard.press('PageUp');
  await page.waitForTimeout(300);
  await page.reload();
  const button = page.getByRole('button', { name: /Retomar lectura/ });
  await button.waitFor();
  const index = await page.evaluate(k => JSON.parse(localStorage.getItem(k))[0].index, key);
  assert.ok(index > 0);
  assert.match(await button.innerText(), new RegExp('bloque ' + (index + 1) + '$'));
  if (track === 'opo' && [390,1366].includes(width)) {
    await button.scrollIntoViewIfNeeded();
    await page.screenshot({path:path.join(os.tmpdir(), 'reading-' + width + '.png')});
  }
  await page.setViewportSize({ width: width === 320 ? 1366 : 320, height: 700 });
  await button.press('Enter');
  const verify = () => page.evaluate(() => {
    const el = document.activeElement;
    const r = el.getBoundingClientRect();
    return [Array.from(el.parentElement.children).indexOf(el),
      el.contains(document.elementFromPoint(r.left + 5, r.top + 4)),
      document.documentElement.scrollWidth <= innerWidth];
  });
  assert.deepEqual(await verify(), [index, true, true], track + width);
  await page.goto(base + '#/');
  const link = page.locator('main a[href="#/learn/' + id + '?resume"]').first();
  await link.click();
  await title.waitFor();
  await page.waitForTimeout(300);
  assert.deepEqual(await verify(), [index, true, true], 'panel ' + track + width);
  const saved = await page.evaluate(k=>localStorage.getItem(k),key);
  const blocks = await page.evaluate(()=>Array.from(document.activeElement.parentElement.children,
    (el,i)=>({i,height:el.offsetHeight})));
  await page.setViewportSize({width,height:width===768?360:760});
  const tall = blocks.filter(b=>b.i!==index).sort((a,b)=>b.height-a.height)[0].i;
  await page.goto(base+'#/learn/'+id+'?block='+tall+'&resume');
  const target=page.locator('main .search-target');
  await target.waitFor();
  await page.waitForTimeout(550);
  const result=await target.evaluate(el=>{
    const r=el.getBoundingClientRect();
    return {focus:el===document.activeElement, top:Math.round(r.top),
      clear:el.contains(document.elementFromPoint(r.left+5,r.top+4)),
      index:Array.from(el.parentElement.children).indexOf(el)};
  });
  assert.equal(await page.evaluate(k=>localStorage.getItem(k),key),saved,'A direct visit replaced reading progress');
  if (process.env.BASELINE) console.log(track,width,result);
  else {
    assert.equal(result.index,tall);
    assert.ok(result.focus && result.clear,JSON.stringify(result));
    if(track==='opo' && [390,1366].includes(width))
      await page.screenshot({path:path.join(os.tmpdir(),'block-link-'+width+'.png')});
  }
  if (!process.env.BASELINE) {
    const video = {gcti:'dato-a-juicio',opo:'trama-arcedo',secplus:'controles-halden'}[track];
    const style=await page.addStyleTag({content:'html {font-size:200% !important}'});
    await page.waitForTimeout(200);
    await page.goto(base+'#/learn/'+id+'?video='+video+'&start=5&resume');
    await page.locator('main .search-target:focus').filter({has:page.locator('video,iframe,button,img')}).waitFor();
    await page.waitForTimeout(550);
    assert.equal(await page.evaluate(()=>getComputedStyle(document.documentElement).fontSize),'32px');
    assert.deepEqual((await verify()).slice(1),[true,true],track+' '+width+' video at 200%');
    assert.equal(await page.evaluate(k=>localStorage.getItem(k),key),saved);
    await page.goto(base+'#/learn/'+id+'?block='+tall);
    await page.waitForFunction(i=>{
      const el=document.activeElement;
      return el.matches('main .search-target') && Array.from(el.parentElement.children).indexOf(el)===i;
    },tall);
    assert.deepEqual(await verify(),[tall,true,true],track+' '+width+' block at 200%');
    await style.evaluate(el=>el.remove());
  }
  await page.getByRole('button', {name:'Empezar desde el principio'}).click();
  assert.equal(await page.evaluate(k => JSON.parse(localStorage.getItem(k)).length, key), 0);
  assert.equal(await page.evaluate(() => JSON.parse(localStorage.getItem('intelforge-v1')).state.quizBest.s2m1), 87);
  await page.context().close();
  console.log(track, width, index);
}

(async () => {
  const server = process.argv[2] ? null : await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser = await chromium.launch({executablePath:process.env.CH});
  try {
    for (const width of process.env.BASELINE ? [390,1366] : [390,1366,320,360,768,1024,1920])
      await Promise.all(Object.entries({gcti:'s1m1',secplus:'sp1m1',opo:'op1m1'})
        .map(([track,id]) => task(browser, process.argv[2] || server.resolvedUrls.local[0],track,id,width)));
  } finally {
    await browser.close();
    server?.httpServer.close();
  }
})();
