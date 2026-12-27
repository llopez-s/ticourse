// Run on a disposable Chromium profile. All progress is fictional.
const assert=require('node:assert/strict');
const {chromium}=require('playwright');
(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const base=process.argv[2]||server.resolvedUrls.local[0];
  const browser=await chromium.launch({executablePath:process.env.CH});
  try {
    for(const width of [320,360,390,768,1024,1366,1920]){
      const page=await browser.newPage({viewport:{width,height:760}});
      await page.addInitScript(()=>{
        if(!localStorage.getItem('intelforge-v1')) localStorage.setItem('intelforge-v1',JSON.stringify({version:3,state:{
          track:'opo',xp:150,quizBest:{s1m1:86},lessons:{op1m1:true},exempt:{
            op1m2:{status:'exempt',score:93,at:'2026-12-01T10:00:00Z',via:'op1'}
          }
        }}));
      });
      await page.goto(base+'#/learn/op1m1');
      await page.locator('main h1').first().waitFor();
      await page.keyboard.press('End');
      await page.waitForTimeout(650);
      for(const id of ['secplus','gcti','actic','opo']){
        const tab=page.locator('[data-track="'+id+'"]:visible').first();
        await tab.press('Enter');
        await page.locator('[data-track="'+id+'"][aria-selected="true"]:visible').first().waitFor();
        if(id==='actic'){
          await page.locator('.ac-hero h1').waitFor();
          await page.locator('html[lang=ca]').waitFor({state:'attached'});
          assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
        }else await page.locator('html[lang=es]').waitFor({state:'attached'});
      }
      await page.reload();
      await page.locator('main a[href^="#/learn/op1m3"]').first().waitFor();
      const state=await page.evaluate(()=>JSON.parse(localStorage.getItem('intelforge-v1')).state);
      assert.equal(state.exempt.op1m2.score,93);
      assert.equal(state.lessons.op1m1,true);
      assert.equal(state.quizBest.s1m1,86);
      assert.equal(state.track,'opo');
      console.log(width,'ok');
      await page.context().close();
    }
  }finally{await browser.close();server?.httpServer.close();}
})();
