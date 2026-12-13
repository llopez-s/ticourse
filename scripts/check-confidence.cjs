// Playwright and axe-core on NODE_PATH. No real student data.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');

async function run(browser,base,track,id,width) {
  const page=await browser.newPage({viewport:{width,height:844}});
  page.setDefaultTimeout(12000);
  try {
    await page.addInitScript(track=>{
      if(!localStorage.getItem('intelforge-v1'))
        localStorage.setItem('intelforge-v1',JSON.stringify({version:3,state:{track,
          calibration:{low:{c:0,n:0},med:{c:7,n:10},high:{c:1,n:1}}}}));
    },track);
    const fits=async()=>assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width,page.url());
    const shot=async(name,loc)=>{
      if(track!=='opo'||!process.env.SHOTS||![320,390,1366].includes(width))return;
      await loc.evaluate(el=>scrollBy(0,el.getBoundingClientRect().top-135));
      await page.screenshot({path:process.env.SHOTS+'/'+name+'-'+width+'.png',animations:'disabled'});
    };
    await page.goto(base+'#/profile');
    const title=page.getByRole('heading',{name:/Calibración/});
    const panel=title.locator('..');
    await title.waitFor();
    await fits();
    const details=panel.locator('summary');
    await details.press('Enter');
    const text=await panel.innerText();
    for(const fact of ['Sin respuestas','7 de 10 · 70 %','1 de 1 · 100 %','95–99 %','Meta del juego ≥85 %'])
      assert.ok(text.includes(fact),fact);
    assert.ok(!text.includes('85–95%'));
    assert.equal(await panel.locator('strong[lang=en]').count(),3);
    await shot('calibration',title);
    async function audit(selector){
      if(![320,1366].includes(width))return;
      await page.addScriptTag({path:require.resolve('axe-core/axe.min.js')});
      const issues=await page.evaluate(async selector=>(await axe.run(document.querySelector(selector))).violations
        .map(v=>[v.id,v.nodes.map(n=>n.target)]),selector);
      assert.deepEqual(issues,[]);
    }
    await audit('main');
    await page.addStyleTag({content:'html{font-size:200%!important}'});
    await fits();
    if(track==='opo' && width===320){
      const region=page.getByRole('region',{name:'Notas por supuesto'});
      await region.press('ArrowRight');
      await page.waitForFunction(()=>document.querySelector('[aria-label="Notas por supuesto"]').scrollLeft>0);
      assert.equal(await page.evaluate(()=>window.scrollX),0);
    }
    await page.goto(base+'#/quiz/'+id);
    await page.reload();
    const group=page.getByRole('group',{name:/Cuánta confianza/});
    await group.waitFor();
    const options=page.getByRole('group',{name:'Opciones de respuesta'});
    await options.getByRole('button').first().press('Enter');
    const high=group.getByRole('button',{name:/Almost certain/});
    assert.equal(await group.locator('button span[lang=en]').count(),3);
    assert.equal(await group.getByRole('button',{pressed:true}).innerText().then(x=>x.startsWith('Likely')),true);
    assert.ok(await group.locator('button').evaluateAll(bs=>bs.every(b=>b.getBoundingClientRect().height>=44)));
    await high.press('Space');
    assert.equal(await high.getAttribute('aria-pressed'),'true');
    const tree=await group.ariaSnapshot();
    assert.match(tree,/Ganas 20 XP al acertar/);
    assert.match(tree,/No pierdes XP al fallar/);
    await fits();
    await shot('confidence',group);
    await audit('main');
    await page.addStyleTag({content:'html{font-size:200%!important}'});
    await fits();
    await page.getByRole('button',{name:'Responder',exact:true}).press('Enter');
    await page.locator('[role=group]:focus').waitFor();
    const saved=await page.evaluate(()=>JSON.parse(localStorage.getItem('intelforge-v1')).state.calibration);
    assert.equal(saved.high.n,2);
    assert.equal(saved.med.n,10);
    assert.equal(saved.low.n,0);
    console.log(track,width,'ok');
  }finally{await page.context().close()}
}
(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try{
    for(const width of [320,390,1366,360,768,1024,1920])
      for(const [track,id] of Object.entries({opo:'op1m1',gcti:'s1m1',secplus:'sp1m1'}))
        await run(browser,process.argv[2]||server.resolvedUrls.local[0],track,id,width);
  }finally{await browser.close();server?.httpServer.close()}
})();
