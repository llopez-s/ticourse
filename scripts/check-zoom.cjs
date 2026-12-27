// Chromium with a disposable profile. A temporary extension sets actual tab zoom.
const fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const assert=require('node:assert/strict');
const {chromium}=require('playwright');
(async()=>{
 const ext=fs.mkdtempSync(path.join(os.tmpdir(),'tic-zoom-'));
 fs.writeFileSync(path.join(ext,'manifest.json'),JSON.stringify({
  manifest_version:3, name:'Study zoom check',version:'1.0',background:{service_worker:'zoom.js'}
 }));
 fs.writeFileSync(path.join(ext,'zoom.js'),'chrome.runtime.onInstalled.addListener(()=>{});');
 const server=process.argv[2]==='local'?await (await import('vite')).preview({preview:{host:'127.0.0.1'}}):null;
 const context=await chromium.launchPersistentContext('',{
  executablePath:process.env.FULL_CH,headless:true,viewport:{width:1366,height:768},
  args:['--disable-extensions-except='+ext,'--load-extension='+ext]
 });
 try {
  const worker=context.serviceWorkers()[0]||await context.waitForEvent('serviceworker',{timeout:15000});
  const p=context.pages()[0];
  const base=server?.resolvedUrls.local[0]||process.argv[2]||'https://llopez-s.github.io/ticourse/';
  p.setDefaultTimeout(60000);
  p.setDefaultNavigationTimeout(120000);
  await p.goto(base+'#/errors');
  await p.getByRole('combobox').first().waitFor();
  console.log('before',await p.evaluate(()=>[innerWidth,devicePixelRatio]));
  const zoom=await worker.evaluate(async()=>{
    const [tab]=await chrome.tabs.query({active:true,currentWindow:true});
    await chrome.tabs.setZoom(tab.id,2);
    return chrome.tabs.getZoom(tab.id);
  });
  assert.equal(zoom,2);
  await p.waitForFunction(()=>innerWidth<=684);
  for(const route of ['errors','learn/op1m1','quiz/op1m1','learn/sp1m1','quiz/sp1m1','learn/s1m1','quiz/s1m1','search',
    'learn/op1m1?block=7','learn/sp1m1?block=6','learn/s1m1?block=38']){
    await p.goto(base+'#/'+route);
    await p.locator(route==='errors'?'main select':route==='search'?'#course-search':route.startsWith('quiz')?'main button[aria-pressed]':'main h1').first().waitFor();
    await p.waitForTimeout(500);
    assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth===innerWidth),true);
    if (route.includes('?block=')) {
      const target = p.locator('main .search-target:focus');
      await target.waitFor();
      assert.ok(await target.evaluate(el=>{
        const r=el.getBoundingClientRect();
        return el.contains(document.elementFromPoint(r.left+5,r.top+4));
      }),route);
      await p.addScriptTag({path:require.resolve('axe-core/axe.min.js')});
      const issues=await p.evaluate(async()=> (await axe.run()).violations.map(v=>v.id));
      assert.deepEqual(issues,[]);
    }
    console.log(route,zoom,await p.evaluate(()=>[innerWidth,innerHeight,document.documentElement.scrollWidth,devicePixelRatio]));
    if(route==='errors'||route==='quiz/op1m1')await p.screenshot({path:path.join(os.tmpdir(),'zoom-'+route.split('/')[0]+'.png')});
  }
  if(server){
    for(const [route,ready] of [
      ['actic','.ac-hero'],['placement','.ac-rules'],['learn/ac3m3','.ac-model'],
      ['learn/ac1m3','.ac-sheet'],['boss/ac1','.ac nav[aria-label="Fases del repte"]'],
      ['profile','.ac #pla, .ac .ac-card'],['exam','.ac section button']
    ]){
      await p.goto(base+'#/'+route);
      await p.locator(ready).first().waitFor();
      await p.waitForTimeout(300);
      assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth===innerWidth),true,route);
      assert.equal(await p.evaluate(()=>document.documentElement.lang),'ca');
      const issues=await p.evaluate(async()=>(await axe.run()).violations.map(v=>v.id));
      assert.deepEqual(issues,[],route+' '+issues.join(','));
      console.log(route,zoom,await p.evaluate(()=>[innerWidth,innerHeight,document.documentElement.scrollWidth,devicePixelRatio]));
    }
  }
 } finally {await context.close();server?.httpServer.close();}
})();
