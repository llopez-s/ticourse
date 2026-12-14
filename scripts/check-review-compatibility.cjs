// Run with Playwright on NODE_PATH. Old signatures come from the compiled quiz banks.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');

(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try {
    for(const [track,id,signature,answer,chosen=2] of [
      ['secplus','sp1m7q4',-58624328,/periodically issued revocation list/],
      ['secplus','sp1m7q6',-753986897,/Key escrow of the encryption/,0],
      ['secplus','sp2m8q3',1718978176,/Enforce the approved baseline/,3],
      ['secplus','sp4m2q5',-1332817145,/MDM enrollment with a selectively/],
      ['secplus','sp4m9q6',1644690296,/Continuous integration with testing/],
      ['gcti','s5m4q9',1726519192,/Publish specific allegations/],
      ['opo','op3m6q3',333594,/authPriv con HMAC-SHA-256 .*AES-128/,1],
      ['opo','op5m4q3',383734704,/Que recomienda al menos 3 agentes/],
      ['opo','op5m4q4',-205503354,/El perfil excluye HTTP Redirect/],
    ]){
      const page=await browser.newPage({viewport:{width:390,height:844}});
      await page.addInitScript(({track,id,signature,chosen})=>{
        const row = {id,signature,chosen,misses:1,blanks:0,last:1,attempted:1,immediate:false,
          schedule:{reps:0,due:'2026-01-01',lapses:1,ease:2,interval:1}};
        localStorage.setItem('intelforge-v1',JSON.stringify({version:3,state:{track}}));
        localStorage.setItem('alertopolis-errors-v1-'+track,JSON.stringify({generation:0,rows:[row]}));
        localStorage.setItem('alertopolis-review-v1-'+track,JSON.stringify({generation:0,items:[{id,signature}],answers:[]}));
      },{track,id,signature,chosen});
      await page.goto((process.argv[2]||server.resolvedUrls.local[0])+'#/errors');
      await page.getByRole('button',{name:'Continuar repaso'}).press('Enter');
      await page.getByRole('button',{name:answer}).press('Enter');
      await page.getByRole('heading',{name:'Acierto'}).waitFor();
      const saved=await page.evaluate(t=>JSON.parse(localStorage.getItem('alertopolis-errors-v1-'+t)).rows[0],track);
      assert.equal(saved.misses,1);
      assert.equal(saved.signature,signature);
      assert.equal(saved.chosen,chosen);
      if (id==='sp4m2q5') {
        const lesson = page.getByRole('link',{name:'Gestión de dispositivos'}).first();
        assert.equal(await lesson.getAttribute('href'),'#/learn/sp4m2?block=9');
        await lesson.press('Enter');
        await page.locator('.search-target:focus').filter({hasText:'Movilidad'}).waitFor();
      }
      if (id==='op3m6q3') {
        await page.goto((process.argv[2]||server.resolvedUrls.local[0])+'#/quiz/op3m6');
        const choices=page.locator('main button[lang][aria-pressed]');
        await choices.nth(1).press('Enter');
        const labels=await choices.allInnerTexts();
        await page.evaluate(()=>{
          const key='alertopolis:quiz:v1:op3m6';
          const attempt=JSON.parse(sessionStorage.getItem(key));
          const pair=attempt.revision.find(([qid])=>qid==='op3m6q3');
          if (pair[1]!==1975858213) throw Error('Unexpected quiz revision');
          pair[1]=333594;
          sessionStorage.setItem(key,JSON.stringify(attempt));
        });
        await page.reload();
        await page.getByText(/Intento recuperado/).waitFor();
        assert.deepEqual(await choices.allInnerTexts(),labels);
        assert.equal(await choices.nth(1).getAttribute('aria-pressed'),'true');
      }
      console.log('legacy',id,'ok');
      await page.context().close();
    }
  } finally {await browser.close();server?.httpServer.close();}
})();
