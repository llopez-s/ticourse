const {chromium}=require('playwright');
const path=require('node:path');
const os=require('node:os');
const assert=require('node:assert/strict');

(async()=>{
 const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
 const base=process.argv[2]||server.resolvedUrls.local[0];
 const browser=await chromium.launch({executablePath:process.env.CH});
 try{
 for (const width of [320,1366]){
 for(const [track,id] of Object.entries({opo:'op1m1',gcti:'s1m1',secplus:'sp1m1'})){
  const p=await browser.newPage({viewport:{width,height:760}});
  await p.addInitScript(track=>localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track}})),track);
  await p.goto(base);
  await p.addScriptTag({path:require.resolve('axe-core/axe.min.js')});
  for(const [route,selector] of [['','main a[href="#/errors"]'],['errors','main select'],['learn/'+id,'main h1'],['quiz/'+id,'main button[aria-pressed]']]){
    await p.goto(base+'#/'+route);
    await p.locator(selector).first().waitFor();
    await p.waitForTimeout(250);
    const tree=await p.locator('main').ariaSnapshot();
    if(route==='errors')assert.match(tree,/combobox "Lección"/);
    const issues=await p.evaluate(async()=> (await axe.run()).violations.map(v=>[v.id,v.nodes[0].target]));
    const style=await p.addStyleTag({content:'html {font-size:200% !important}'});
    await p.waitForTimeout(200);
    const result=await p.evaluate(()=>{
      const w=document.documentElement.scrollWidth;
      const outside=[...document.querySelectorAll('main *')].find(el=>el.getBoundingClientRect().right>innerWidth+2);
      return [w, outside?.tagName,outside?.innerText?.slice(0,40)];
    });
    console.log(JSON.stringify({width,track,route,issues,result}));
    assert.deepEqual(issues, []);
    assert.equal(result[0], width);
    assert.ok(await p.evaluate(()=>{
      const header=document.querySelector('header');
      return getComputedStyle(header).position==='static'||header.offsetHeight<=innerHeight/4;
    }));
    if(width===320&&track==='opo')await p.screenshot({path:path.join(os.tmpdir(),'txt-'+(route.split('/')[0]||'home')+'.png')});
    await style.evaluate(el=>el.remove());
  }
  await p.context().close();
 }
 }
 }finally{await browser.close();server?.httpServer.close();}
})();
