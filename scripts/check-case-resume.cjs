// Run after npm run build with Playwright and axe-core on NODE_PATH.
// Every case is isolated in a fresh Chromium context with synthetic answers.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');

async function run(browser,base,id,mode,width){
  const page=await browser.newPage({viewport:{width,height:760}});
  page.setDefaultTimeout(15000);
  try{
    const exam=mode==='exam';
    const key='alertopolis-labs-v1:supuesto/'+id+'/'+mode+'/v1';
    const saved=()=>page.evaluate(k=>JSON.parse(localStorage.getItem(k)).current.draft.run,key);
    const press=name=>page.getByRole('button',{name,exact:typeof name==='string'}).first().press('Enter');
    const heading=page.locator('h2[id^=phase-]:focus');
    const check=async()=>{
      await heading.waitFor();
      await page.evaluate(()=>new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(()=>done()))));
      assert.ok(await heading.evaluate(el=>{
        const r=el.getBoundingClientRect();
        return el.contains(document.elementFromPoint(r.left+6,r.top+9));
      }),id+' '+mode+' '+width+' obscured');
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
    };
    await page.goto(base+'#/supuesto/'+id+'?mode='+mode);
    await press('Empezar');
    await check();
    if(width<768){
      const phase=page.getByRole('tab',{name:'Fase'});
      await phase.press('ArrowLeft');
      const dossier=page.getByRole('tab',{name:/Expediente/});
      assert.equal(await dossier.getAttribute('aria-selected'),'true');
      assert.ok(await dossier.evaluate(el=>document.activeElement===el));
      await page.keyboard.press('End');
      assert.equal(await phase.getAttribute('aria-selected'),'true');
    }
    const input=page.locator('input[id$="-num"]').first();
    if(id==='op1s1') await input.fill('37');
    if(!exam) {
      await press('Entregar fase');
      await page.getByText(/Fase 1 de .*corrección/).waitFor();
      await check();
    }
    const before=await saved();
    await page.reload();
    await page.getByText('Tienes este supuesto a medias').waitFor();
    if(exam) assert.match(await page.getByRole('timer').innerText(),/\d+:\d\d/);
    else await page.getByText(/Estabas revisando la corrección de la fase 1/).waitFor();
    let asked=false;
    page.once('dialog',async dialog=>{asked=true;await dialog.dismiss()});
    await press('Empezar de nuevo');
    assert.ok(asked);
    assert.deepEqual(await saved(),before);
    await press('Continuar');
    await check();
    assert.deepEqual(await saved(),before);
    if(id==='op1s1'){
      assert.equal(await input.inputValue(),'37');
      assert.equal(await input.isDisabled(),!exam);
    }
    if(id==='op1s1' && [390,1366].includes(width)){
      if(process.env.SHOTS)await page.screenshot({path:process.env.SHOTS+'/case-'+mode+'-'+width+'.png',animations:'disabled'});
      if(width===390){
        const table=page.getByRole('region',{name:'Tabla de respuestas'}).first();
        await table.press('ArrowRight');
        await page.waitForFunction(()=>document.activeElement?.scrollLeft>0);
      }
      await page.addScriptTag({path:require.resolve('axe-core/axe.min.js')});
      const issues=await page.evaluate(async()=> (await axe.run()).violations.map(v=>[v.id,v.nodes[0].target]));
      console.log('axe',mode,width,JSON.stringify(issues));
      assert.deepEqual(issues,[]);
    }
    if(exam){
      assert.equal(await page.locator('#case-phase-progress').filter({hasText:/corrección/i}).count(),0);
      await page.setViewportSize({width,height:300});
      await page.reload();
      await press('Continuar');
      await check();
      assert.equal((await saved()).startedAt,before.startedAt);
      if(width===390) {
        await page.evaluate(k=>{
          const ws=JSON.parse(localStorage.getItem(k));
          ws.current.draft.run.startedAt=new Date(Date.now()-86400000).toISOString();
          localStorage.setItem(k,JSON.stringify(ws));
        },key);
        await page.reload();
        await page.locator('#self-title:focus,#result-title:focus').first().waitFor();
        assert.ok((await saved()).finishedAt);
        assert.equal(await page.locator('#case-phase-progress').filter({hasText:/corrección/i}).count(),0);
      }
    }else{
      await press(/Siguiente fase/);
      await check();
      assert.equal((await saved()).reviewingPhase,undefined);
      await page.reload();
      await page.getByText(/Vas por la fase 2/).waitFor();
      await press('Continuar');
      await check();
      if(width===390){
        for(let i=0;i<15;i++){
          const last=await page.getByRole('button',{name:'Entregar la última fase'}).count();
          await press(last?'Entregar la última fase':'Entregar fase');
          await check();
          if(last) break;
          await press(/Siguiente fase/);
          await check();
        }
        const done=await saved();
        assert.ok(done.finishedAt);
        await page.reload();
        await check();
        assert.deepEqual(await saved(),done);
        await press(/Terminar y ver la nota/);
        await page.locator('#self-title:focus,#result-title:focus').first().waitFor();
        assert.equal((await saved()).reviewingPhase,undefined);
      }else{
        await page.reload();
        page.once('dialog',d=>d.accept());
        await press('Empezar de nuevo');
        await check();
        assert.deepEqual((await saved()).answers,{});
        assert.equal((await saved()).phaseIndex,0);
      }
    }
    console.log(id,mode,width,'ok');
  }finally{await page.context().close();}
}
(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try{
    for(const width of [390,1366,320,360,768,1024,1920])
      for(const id of width===390?['op1s1','op2s1','op2s2','op3s1','op3s2','op4s1','op4s2','op5s1','op5s2','op6s1','op6s2']:['op1s1'])
        for(const mode of ['practice','exam'])await run(browser,process.argv[2]||server.resolvedUrls.local[0],id,mode,width);
  }finally{await browser.close();server?.httpServer.close();}
})();
