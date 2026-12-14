// Fresh contexts with synthetic errors and a clock, never a learner profile.
const assert=require('node:assert/strict');
const {chromium}=require('playwright');

async function run(browser,base,track,width){
 const p=await browser.newPage({viewport:{width,height:760}});
 p.setDefaultTimeout(15000);
 try{
 await p.addInitScript(track=>{localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track}}))},track);
 await p.clock.install();
 let url;
 p.on('response',r=>{if(r.url().includes('course-exam-'+track+'-'))url=r.url()});
 await p.goto(base+'#/exam');
 await p.getByRole('button',{name:/Sprint/}).press('Enter');
 const choices=p.locator('main button[aria-pressed][lang]');
 await choices.first().waitFor();
 const key='alertopolis-errors-v1-'+track;
 const match=wrong=>p.evaluate(async ({key,url,wrong})=>{
   const bank=(await import(url)).default;
   const plain=s=>s.replace(/\x60([^\x60]+)\x60|\*\*([^*]+)\*\*|\*([^*]+)\*/g,(_,a,b,c)=>a??b??c).replace(/\s+/g,' ').trim();
   const labels=[...document.querySelectorAll('main button[aria-pressed][lang]')].map(e=>plain(e.innerText));
   const prompt=plain(document.querySelector('main p[lang]').innerText);
   const q=[...bank.examBank,...bank.modules.flatMap(m=>m.quiz)].find(q=>plain(q.prompt)===prompt&&q.choices.every(c=>labels.includes(plain(c))));
   if(!q) throw Error('Could not match the first displayed question to its bank');
   if(wrong)return {id:q.id,idx:labels.indexOf(plain(q.choices[(q.answer+1)%q.choices.length]))};
   let signature=0;
   for(const c of JSON.stringify([q.prompt,q.choices,q.answer]))signature=(Math.imul(signature,31)+c.charCodeAt(0))|0;
   const last=Date.now()-86400000+10*60000;
   localStorage.setItem(key,JSON.stringify({generation:0,rows:[{id:q.id,signature,last,attempted:last,chosen:-1,misses:0,blanks:1,immediate:false,schedule:{reps:0,interval:0,due:'2026-01-01',lapses:0,ease:2.3}}]}));
   return {id:q.id,idx:labels.indexOf(plain(q.choices[q.answer]))};
 },{key,url,wrong});
 const item=await match(false);
 const read=()=>p.evaluate(({key,item})=>JSON.parse(localStorage.getItem(key)).rows.find(m=>m.id===item.id),{key,item});
 const before=await read();
 const answer=await choices.nth(item.idx).innerText();
 await choices.nth(item.idx).press('Enter');
 await p.getByRole('button',{name:'Responder',exact:true}).press('Enter');
 await p.getByText(/^2\/(25|40)$/).waitFor();
 const second=await match(true);
 await choices.nth(second.idx).press('Enter');
 await p.getByRole('button',{name:'Responder',exact:true}).press('Enter');
 await p.getByText(/^3\/(25|40)$/).waitFor();
 assert.deepEqual(await read(),before);
 await p.clock.fastForward(46*60*1000);
 await p.locator('[data-quiz-result]').waitFor();
 const after=await read();
 assert.equal(after.immediate,true);
 assert.equal(after.schedule.reps,0);
 assert.deepEqual({...after,immediate:false,attempted:before.attempted},before);
 const profile=()=>p.evaluate(()=>{const {xp,totals,exams,srs}=JSON.parse(localStorage.getItem('intelforge-v1')).state;return {xp,totals,exams,srs}});
 const saved=await profile();
 assert.equal(saved.exams.length,1);
 assert.equal(saved.exams[0].correct,1);
 assert.equal(saved.exams[0].wrong,1);
 assert.match(await p.locator('[data-quiz-result]').innerText(),/1 acierto · 1 fallo · (23|38) en blanco/);
 const notice=p.getByText(/Puedes practicar ahora/);
 const center=el=>el.scrollIntoView({block:'center',behavior:'instant'});
 const visible=el=>{
   const r=el.getBoundingClientRect();
   return [r.top+4,r.bottom-4].every(y=>el.contains(document.elementFromPoint(r.left+6,y)));
 };
 const heading=p.locator('[data-quiz-result] h2:focus');
 await heading.evaluate(async el=>{
   await Promise.all(el.closest('[data-quiz-result]').getAnimations().map(a=>a.finished));
   if(innerWidth>=1024)window.scrollTo({top:0,behavior:'instant'});
   else window.scrollBy({top:el.getBoundingClientRect().top-135,behavior:'instant'});
 });
 if(width>=1024)assert.ok(await p.locator('main h1').evaluate(visible));
 assert.ok(await heading.evaluate(visible));
 assert.ok(await notice.evaluate(visible));
 assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),width);
 if(process.env.SHOTS&&[390,1366].includes(width))
   await p.screenshot({path:process.env.SHOTS+'/exam-recall-'+track+'-'+width+'.png',animations:'disabled'});
 await p.evaluate(()=>window.scrollTo(0,0));
 await p.waitForTimeout(500);
 const other=()=>p.evaluate(k=>JSON.parse(localStorage.getItem(k)).rows.find(m=>m.id===document.querySelectorAll('[data-solution]')[12].dataset.solution),key);
 const hidden=await other();
 assert.equal(hidden.blanks,1);
 await p.clock.fastForward(3*86400000);
 const shown=p.locator('[data-solution="'+item.id+'"]');
 await shown.evaluate(center);
 assert.ok(await shown.evaluate(visible));
 await p.waitForFunction(({key,id,at})=>JSON.parse(localStorage.getItem(key)).rows.find(m=>m.id===id).attempted>at+2*86400000,{key,id:item.id,at:after.attempted});
 assert.deepEqual({...await read(),attempted:after.attempted},after);
 assert.deepEqual(await other(),hidden);
 // Returning to a tab showing the correction must restart the 24-hour wait.
 const viewed=await read();
 await p.clock.fastForward(2*86400000);
 await p.evaluate(()=>document.dispatchEvent(new Event('visibilitychange')));
 assert.ok((await read()).attempted>=viewed.attempted+86400000);
 assert.deepEqual(await other(),hidden);
 await p.getByRole('link',{name:/Abrir cuaderno/}).press('Enter');
 await p.locator('#error-'+item.id).locator('..').getByRole('button',{name:/Reintentar/}).press('Enter');
 const opts=p.locator('main button[lang]');
 await opts.first().waitFor();
 const i=(await opts.allInnerTexts()).indexOf(answer);
 assert.ok(i>=0);
 await opts.nth(i).press('Enter');
 await p.getByText(/Acierto de práctica/).first().waitFor();
 assert.equal((await read()).schedule.reps,0);
 assert.deepEqual(await profile(),saved);
 console.log(track,width,'ok');
 }finally{await p.context().close()}
}
(async()=>{
 const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
 const browser=await chromium.launch({executablePath:process.env.CH});
 try{
   for(const width of [390,1366,320,360,768,1024,1920])
    for(const track of ['opo','gcti'])await run(browser,process.argv[2]||server.resolvedUrls.local[0],track,width);
 }finally{await browser.close();server?.httpServer.close()}
})();
