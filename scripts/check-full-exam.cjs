// Exercise both complete draws, including the GCTI lesson fallback, in isolated contexts.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');

async function run(browser,base,track,width){
  const n=track==='opo'?100:82;
  const page=await browser.newPage({viewport:{width,height:800}});
  try {
    await page.addInitScript(track=>{
      if(!localStorage.getItem('intelforge-v1'))
        localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track}}));
    },track);
    await page.clock.install();
    await page.goto(base+'#/exam');
    await page.getByRole('button',{name:/Simulacro completo/}).press('Enter');
    await page.locator('main button[aria-pressed]').first().waitFor();
    await page.clock.fastForward(181*60*1000);
    await page.locator('[data-quiz-result]').waitFor();
    const heading=page.locator('[data-quiz-result] h2:focus');
    await heading.waitFor();
    await heading.evaluate(async el=>{
      await Promise.all(el.closest('[data-quiz-result]').getAnimations().map(a=>a.finished));
    });
    assert.ok(await heading.evaluate(el=>{
      const r=el.getBoundingClientRect();
      return el.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2));
    }),track+' '+width+' result heading obscured');
    const result=await page.locator('[data-quiz-result]').innerText();
    assert.ok(result.includes('0 aciertos · 0 fallos · '+n+' en blanco'));
    assert.ok(result.includes('Los XP te ayudan a subir de nivel y no cambian la nota.'));
    assert.ok(result.includes('Aciertos por dominio'));
    assert.equal(result.includes('antes de restar los fallos'),track==='opo');
    assert.equal(await page.evaluate(()=>JSON.parse(localStorage['intelforge-v1']).state.xp),40);
    if(track==='gcti'){
      const combo=page.locator('[data-quiz-result] span').filter({hasText:'combo máx'}).first();
      // Emoji can use a separate font fragment on the same line.
      const rects=await combo.evaluate(el=>Array.from(el.getClientRects(),r=>[r.top,r.bottom]));
      assert.ok(rects.length && Math.max(...rects.map(r=>r[0]))<Math.min(...rects.map(r=>r[1])),JSON.stringify(rects));
    }
    const rows=await page.evaluate(t=>JSON.parse(localStorage['alertopolis-errors-v1-'+t]).rows,track);
    assert.equal(rows.length,n);
    assert.equal(new Set(rows.map(m=>m.id)).size,n);
    assert.ok(rows.every(m=>m.blanks===1&&m.chosen===-1));
    assert.equal(rows.filter(m=>/^s\d+m\d+q/.test(m.id)).length,track==='opo'?0:16);
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
    if(process.env.SHOTS && [390,1366].includes(width))
      await page.screenshot({animations:'disabled',path:process.env.SHOTS+'/complete-'+track+'-'+width+'.png'});
    await page.getByRole('link',{name:/Abrir cuaderno/}).click();
    await page.locator('main article').first().waitFor();
    await page.reload();
    await page.locator('main article').first().waitFor();
    assert.equal(await page.locator('main article').count(),n);
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
    console.log(track,width,n,'unique blanks recovered after reload');
  }finally{await page.context().close()}
}

(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try{
    for(const width of [320,390,1366,360,768,1024,1920])
      for(const track of ['opo','gcti'])
        await run(browser,process.argv[2]||server.resolvedUrls.local[0],track,width);
  }finally{await browser.close();server?.httpServer.close()}
})();
