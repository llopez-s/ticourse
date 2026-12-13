// Fresh, fictional state. Pointer-events:none makes a point test alone insufficient.
const assert=require('node:assert/strict');
const {chromium}=require('playwright');
const path=require('node:path');
const os=require('node:os');

async function run(browser,base,track,lesson,width,height) {
  const page=await browser.newPage({viewport:{width,height}});
  try {
    page.setDefaultTimeout(15000);
    await page.addInitScript(track=>localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track,xp:199}})),track);
    const click=name=>page.getByRole('button',{name}).first().click();
    const stack=page.locator('.toast-stack');
    async function check(kind){
      await stack.locator('> div').first().waitFor();
      await page.waitForTimeout(300);
      assert.equal(await stack.getAttribute('aria-live'),'polite');
      const info=await stack.evaluate(stack=>{
        const area=stack.getBoundingClientRect();
        const overlap=[...document.querySelectorAll('main button,main a,main p,main h1,main h2,main legend,main summary')]
          .filter(el=>!stack.contains(el)).filter(el=>{
            const r=el.getBoundingClientRect();
            return r.width && r.height && r.bottom>area.top && r.top<area.bottom && r.left<area.right && r.right>area.left;
          }).map(el=>el.innerText.slice(0,40));
        return {overlap,width:document.documentElement.scrollWidth,text:stack.innerText};
      });
      assert.deepEqual(info.overlap,[],kind+' '+track+' '+width);
      assert.equal(info.width,width);
      if(kind==='cards')assert.match(info.text,/Nivel 2/);
      else {
        assert.match(info.text,/XP/);
        assert.match(info.text,/Logro/);
        if(/\+(5[1-9]|[6-9]\d) XP/.test(info.text)) assert.doesNotMatch(info.text,/Checkpoint/);
      }
      if(track==='opo' && [360,640,1366].includes(width)){
        await stack.evaluate(el=>el.scrollIntoView({block:'end',behavior:'instant'}));
        await page.screenshot({path:path.join(os.tmpdir(),kind+'-notice-'+width+'.png')});
      }
    }
    await page.goto(base+'#/cards');
    await click(/Empezar sesión/);
    await click(/Mostrar respuesta/);
    await click(/Bien/);
    await check('cards');
    const exit=page.getByRole('button',{name:/Salir de la sesión/});
    assert.ok((await exit.boundingBox()).height>=44);
    await exit.click({trial:true});
    await page.getByRole('button',{name:/Mostrar respuesta/}).click({trial:true});
    await page.goto(base+'#/learn/'+lesson);
    await page.reload();
    await page.locator('main h1').first().waitFor();
    const checks=page.getByRole('button',{name:'Comprobar',exact:true});
    const complete=page.getByRole('button',{name:/Completar lección/});
    await complete.waitFor();
    while(await checks.count()){
      await checks.first().locator('..').locator('button').first().click();
      await checks.first().click();
    }
    await complete.click();
    await check('lesson');
    await page.getByRole('link',{name:/Hacer el quiz/}).first().click({trial:true});
    console.log(track,width,height);
  } finally {await page.context().close();}
}
(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try {
    for(const width of [360,640,320,390,768,1024,1366,1920])
      for(const [track,lesson] of Object.entries({opo:'op1m1',gcti:'s1m1',secplus:'sp1m1'}))
        await run(browser,process.argv[2]||server.resolvedUrls.local[0],track,lesson,width,width===360?420:width===640?360:800);
  }finally{await browser.close();server?.httpServer.close();}
})();
