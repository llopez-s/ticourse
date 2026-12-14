const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path'),os=require('node:os');
const {pathToFileURL}=require('node:url');
async function seed(page,base,track,lesson){
  const file=fs.readdirSync('dist/assets').find(f=>f.startsWith('quiz-'+lesson+'-'));
  const questions=(await import(pathToFileURL(path.resolve('dist/assets',file)))).default.slice(0,3);
  const rows=questions.map((q,i)=>{
    let signature=0;
    for (const c of JSON.stringify([q.prompt,q.choices,q.answer])) signature=(Math.imul(signature,31)+c.charCodeAt(0))|0;
    return {id:q.id,signature,chosen:i===1?-1:(q.answer+1)%q.choices.length,last:1,attempted:1,
      misses:i===1?0:1,blanks:i===1?1:0,immediate:false,schedule:{reps:0,ease:2.3,due:'2025-01-01',lapses:0,interval:0}};
  });
  await page.addInitScript(({track,rows})=>{
    localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track}}));
    localStorage.setItem('alertopolis-errors-v1-'+track,JSON.stringify({generation:0,rows}));
  },{track,rows});
  await page.goto(base+'#/errors');
  await page.locator('main article').nth(2).waitFor();
  await page.addScriptTag({path:require.resolve('axe-core/axe.min.js')});
}
const tracks={opo:'op1m1',gcti:'s1m1',secplus:'sp4m2'};
async function check(p,base,track,lesson,mode,width){
  p.setDefaultTimeout(18000);
  await seed(p,base,track,lesson);
  const main=p.locator('main');
  if(mode==='text') await p.addStyleTag({content:'html {font-size:200% !important}'});
  await p.waitForTimeout(250);
  const lang=track==='opo'?'es':'en';
  const client=await p.context().newCDPSession(p);
  const {nodes}=await client.send('Accessibility.getFullAXTree');
  for(const n of [1,2,3]){
    for (const name of ['Ver corrección de la pregunta '+n,'Reintentar pregunta '+n]) {
      assert.ok(nodes.some(node=>!node.ignored && node.name?.value===name),name);
    }
    const card=main.getByRole('article',{name:new RegExp('^Pregunta '+n+' ')});
    await card.waitFor();
    assert.equal(await card.locator('h2 span').getAttribute('lang'),lang);
    assert.equal(await card.locator('p[lang]').first().getAttribute('lang'),lang);
  }
  async function fit(stage){
    assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth===innerWidth),[track,mode,width,stage].join(' '));
  }
  async function pixels(stage,save=false){
    // Playwright's clipped screenshot may be blank on scrolled, natively
    // zoomed tabs. Capture the full visible surface and check actual paint.
    const {data}=await client.send('Page.captureScreenshot',{format:'png',fromSurface:true});
    const painted=await p.evaluate(async png=>{
      const bytes=Uint8Array.from(atob(png),c=>c.charCodeAt(0));
      const bitmap=await createImageBitmap(new Blob([bytes],{type:'image/png'}));
      const canvas=new OffscreenCanvas(bitmap.width,bitmap.height);
      const ctx=canvas.getContext('2d');
      ctx.drawImage(bitmap,0,0);
      bitmap.close();
      const colors=ctx.getImageData(0,0,canvas.width,canvas.height).data;
      let count=0;
      for(let i=0;i<colors.length;i+=4) if(colors[i+1]>130 && colors[i+2]>130) count++;
      return count;
    },data);
    assert.ok(painted>250,'Blank screenshot: '+[stage,track,mode,width,painted].join(' '));
    if(save) fs.writeFileSync(path.join(os.tmpdir(),'notebook-access-'+mode+'-'+width+'.png'),Buffer.from(data,'base64'));
  }
  async function audit(stage){
    if(mode==='zoom') await pixels(stage);
    await fit(stage);
    const issues=await p.evaluate(async()=> (await axe.run()).violations.map(v=>[v.id,v.nodes[0].target]));
    assert.deepEqual(issues,[],[track,mode,width,stage,JSON.stringify(issues)].join(' '));
  }
  async function focused(stage){
    await p.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve()))));
    const hit=await p.evaluate(()=>{
      const el=document.activeElement;
      const r=el.getBoundingClientRect();
      const header=document.querySelector('header');
      const top=getComputedStyle(header).position==='sticky' ? header.getBoundingClientRect().bottom : 0;
      const points=r.height>innerHeight-top?[Math.max(top,r.top)+4]:[r.top+3,r.bottom-3];
      return points.every(y=>el.contains(document.elementFromPoint(r.left+r.width/2,y)))?null:
        {top,y:r.y,bottom:r.bottom,tag:el.tagName};
    });
    assert.equal(hit,null,JSON.stringify({track,mode,width,stage,hit}));
  }
  async function checkHit(locator){
    await p.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve()))));
    assert.ok(await locator.evaluate(el=>{
      const r=el.getBoundingClientRect();
      return r.height>=44 && [r.top+3,r.bottom-3].every(y=>el.contains(document.elementFromPoint(r.left+10,y)));
    }),[track,mode,width,await locator.innerText(),await locator.evaluate(el=>JSON.stringify(el.getBoundingClientRect()))].join(' '));
  }
  await audit('history');
  const second=main.locator('article').nth(1);
  const summary=second.locator('summary');
  const retry=second.getByRole('button',{name:'Reintentar pregunta 2'});
  await retry.focus();
  await p.keyboard.press('Tab');
  assert.ok(await summary.evaluate(el=>el===document.activeElement));
  await checkHit(summary);
  await p.keyboard.press('Enter');
  await second.locator('details[open]').waitFor();
  await audit('solution');
  assert.equal(await second.locator('details p.text-emerald-200 span').getAttribute('lang'),lang);
  if(track==='opo' && (width===390 || width===1366 || mode==='zoom')){
    await summary.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
    await pixels('solution',true);
  }
  await p.keyboard.press('Enter');
  await p.keyboard.press('Shift+Tab');
  assert.ok(await retry.evaluate(el=>el===document.activeElement));
  await checkHit(retry);
  await p.keyboard.press('Enter');
  const choices=main.getByRole('group',{name:'Respuestas de la pregunta 1'});
  await choices.waitFor();
  assert.equal(await choices.locator('button[lang='+lang+']').count(),4);
  await audit('review');
  await focused('heading');
  await p.keyboard.press('Tab');
  assert.ok(await choices.locator('button').first().evaluate(el=>el===document.activeElement));
  await focused('first response');
  await p.keyboard.press('Enter');
  await main.locator('h2:focus').waitFor();
  await audit('feedback');
  await focused('feedback');
  await main.getByRole('button',{name:'Ver resumen'}).press('Enter');
  await main.locator('h1:focus').filter({hasText:'Resultado del repaso'}).waitFor();
  await main.getByRole('heading',{name:/^Pregunta 1 /}).waitFor();
  await audit('summary');
  await focused('summary');
  console.log(track,width,mode,'ok');
}

(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const base=process.argv[2]||server.resolvedUrls.local[0];
  const browser=await chromium.launch({executablePath:process.env.CH});
  try {
    for(const [width,height,mode] of [[320,680,'text'],[390,760,'normal'],[768,320,'landscape'],[1366,768,'normal'],
      [360,740,'text'],[1024,768,'text'],[1920,1080,'text'],[390,760,'text'],[1366,768,'text'],[768,920,'text']]){
      await Promise.all(Object.entries(tracks).map(async([track,id])=>{
        const p=await browser.newPage({viewport:{width,height}});
        try {await check(p,base,track,id,mode,width)} finally {await p.context().close()}
      }));
    }
    const ext=fs.mkdtempSync(path.join(os.tmpdir(),'tic-notebook-zoom-'));
    fs.writeFileSync(path.join(ext,'manifest.json'),JSON.stringify({
      manifest_version:3,name:'Notebook zoom check',version:'1.0',background:{service_worker:'zoom.js'}
    }));
    fs.writeFileSync(path.join(ext,'zoom.js'),'chrome.runtime.onInstalled.addListener(()=>{});');
    const context=await chromium.launchPersistentContext('',{
      executablePath:process.env.FULL_CH,headless:true,viewport:{width:1366,height:768},
      args:['--disable-extensions-except='+ext,'--load-extension='+ext]
    });
    try {
      const worker=context.serviceWorkers()[0]||await context.waitForEvent('serviceworker',{timeout:15000});
      for(const [track,id] of Object.entries(tracks)){
        const p=await context.newPage();
        await p.goto(base);
        await p.bringToFront();
        const zoom=await worker.evaluate(async()=>{
          const [tab]=await chrome.tabs.query({active:true,currentWindow:true});
          await chrome.tabs.setZoom(tab.id,2);
          return chrome.tabs.getZoom(tab.id);
        });
        assert.equal(zoom,2);
        await p.waitForFunction(()=>innerWidth<=684);
        await p.goto('about:blank');
        await check(p,base,track,id,'zoom',1366);
        assert.equal(await p.evaluate(()=>devicePixelRatio),2);
        await p.close();
      }
    } finally {await context.close()}
  } finally {await browser.close();server?.httpServer.close()}
})();
