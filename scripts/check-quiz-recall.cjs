// Run with Playwright on NODE_PATH against dist or a published base URL.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
async function run(browser,base,track,id,width) {
 const page=await browser.newPage({viewport:{width,height:800}});
 page.setDefaultTimeout(15000);
 try {
 const key='alertopolis-errors-v1-'+track;
 const read=()=>page.evaluate(k=>JSON.parse(localStorage.getItem(k)).rows[0],key);
 const press=name=>page.getByRole('button',{name}).first().press('Enter');
 await page.addInitScript(track=>{
   if (!localStorage.getItem('intelforge-v1')) localStorage.setItem('intelforge-v1',JSON.stringify({version:3,state:{track,xp:150}}));
 },track);
 await page.goto(base+'#/quiz/'+id);
 for(let i=0;i<15;i++) {
   await page.locator('main button[lang][aria-pressed]').first().press('Enter');
   await press('Responder');
   await page.locator('#answer-verdict').waitFor();
   if ((await page.locator('#answer-verdict').innerText()).includes('Incorrecto')) break;
   await press(/Siguiente|Ver resultado/);
   if (await page.locator('[data-quiz-result]').count()) await press(/Reintentar/);
 }
 const answer=await page.locator('main button.border-emerald-500[lang]').innerText();
 await page.evaluate(k=>{
   const data=JSON.parse(localStorage.getItem(k));
   Object.assign(data.rows[0],{last:Date.now()-3*86400000,attempted:Date.now()-3*86400000});
   data.rows[0].schedule.due='2026-01-01';
   localStorage.setItem(k,JSON.stringify(data));
 },key);
 const before=await read();
 const profile=()=>page.evaluate(()=>{
   const {xp,calibration,quizBest}=JSON.parse(localStorage.getItem('intelforge-v1')).state;
   return {xp,calibration,quizBest};
 });
 const oldProfile=await profile();
 await page.reload();
 await page.locator('#answer-reason').waitFor();
 const after=await read();
 assert.ok(after.attempted>before.attempted);
 assert.deepEqual({...after,attempted:before.attempted},before);
 assert.deepEqual(await profile(),oldProfile);
 const notice=page.getByText(/Has vuelto a ver la solución/);
 await notice.waitFor();
 await page.getByRole('group',{name:/Incorrecto/}).and(page.locator('[aria-describedby~="recall-notice"]')).waitFor();
 assert.match(await page.locator('#recall-notice').innerText(),/24 horas/);
 await page.evaluate(()=>new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(()=>done()))));
 assert.ok(await notice.evaluate(el=>{
   const r=el.getBoundingClientRect();
   return el.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2));
 }));
 assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
 if(track==='opo' && process.env.SHOTS && [390,1366].includes(width))
   await page.screenshot({path:process.env.SHOTS+'/recall-'+width+'.png',animations:'disabled'});
 await page.goto(base+'#/errors');
 await press(/Reintentar/);
 const choices=page.locator('main button[lang]');
 await choices.first().waitFor();
 const idx=(await choices.allInnerTexts()).indexOf(answer);
 assert.ok(idx>=0);
 await choices.nth(idx).press('Enter');
 await page.locator('main h2:focus').waitFor();
 const saved=await read();
 assert.equal(saved.schedule.reps,0);
 assert.equal(saved.immediate,true);
 await page.getByText(/Acierto de práctica/).waitFor();
 assert.deepEqual(await profile(),oldProfile);
 // Finish later. An earlier answer stays due until its solution is shown.
 await page.goto(base+'#/quiz/'+id);
 await page.locator('#answer-reason').waitFor();
 await page.evaluate(k=>{
   const data=JSON.parse(localStorage.getItem(k));
   data.rows[0].attempted=data.rows[0].last;
   localStorage.setItem(k,JSON.stringify(data));
 },key);
 for(let i=0;i<20;i++) {
   const next=page.getByRole('button',{name:/Siguiente|Ver resultado/}).last();
   const end=(await next.innerText()).includes('Ver resultado');
   await next.press('Enter');
   if(end) break;
   await page.locator('main button[lang][aria-pressed]').first().press('Enter');
   await press('Responder');
 }
 const solution=page.locator('[data-solution="'+before.id+'"]');
 await solution.waitFor();
 await solution.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
 await page.waitForFunction(({key,id})=>{
   const row=JSON.parse(localStorage.getItem(key)).rows.find(m=>m.id===id);
   return row.attempted>row.last && row.misses===1 && row.schedule.reps===0;
 },{key,id:before.id});
 console.log(track,width,'practice and review ok');
 }finally{await page.close();}
}
(async()=>{
 const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
 const browser=await chromium.launch({executablePath:process.env.CH});
 try{
   for(const width of [390,1366,320,360,768,1024,1920])
     await Promise.all(Object.entries({opo:'op1m1',gcti:'s1m1',secplus:'sp1m1'}).map(
       ([track,id])=>run(browser,process.argv[2]||server.resolvedUrls.local[0],track,id,width)));
 }finally{await browser.close();server?.httpServer.close();}
})();
