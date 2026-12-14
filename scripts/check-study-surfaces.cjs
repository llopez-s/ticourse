// Fresh browser contexts only, fictitious answers. Mobile and accessibility checks for the
// surfaces added on 2026-12-14: study session, lesson contents, per-option reason, evidence panel
// and the cards summary. Three tracks, seven widths; 640 px at scale 2 stands for 200 % zoom on 1280.
// Usage: node scripts/check-study-surfaces.cjs [baseUrl]   (CH = Chromium path, optional)
const {chromium}=require('playwright');
const assert=require('node:assert/strict');

const LESSON={gcti:'s1m2',secplus:'sp2m3',opo:'op3m2'};

// Every visible control has a name, is at least 44 px tall (inline text links excepted when
// they sit inside a sentence) and is not covered by another element at its centre.
const controls=()=>{
  const bad=[];
  const header=document.querySelector('header')?.getBoundingClientRect().bottom??0;
  for(const el of document.querySelectorAll('main button, main a, main summary, main input, main select')){
    const r=el.getBoundingClientRect();
    if(!r.width||!r.height||getComputedStyle(el).visibility==='hidden') continue;
    const name=(el.getAttribute('aria-label')||el.textContent||el.labels?.[0]?.textContent||'').trim();
    if(!name) bad.push('unnamed '+el.outerHTML.slice(0,80));
    const inline=el.tagName==='A'&&getComputedStyle(el).display==='inline';
    if(el.closest('[data-study-session],[data-lesson-contents],[data-paused-exam]')&&!inline&&el.tagName!=='INPUT'&&r.height<43.5)
      bad.push(`short ${Math.round(r.height)}px ${name.slice(0,30)}`);
    const y=r.top+r.height/2,x=r.left+r.width/2;
    if(y>header+2&&y<innerHeight&&x>0&&x<innerWidth){
      const top=document.elementFromPoint(x,y);
      if(top&&!el.contains(top)&&!top.contains(el)&&!top.closest('label')?.contains(el)) bad.push(`covered ${name.slice(0,30)} by ${top.tagName}.${String(top.className).slice(0,30)}`);
    }
  }
  return bad;
};

async function run(browser,base,track,width,scale){
  const context=await browser.newContext({viewport:{width,height:800},deviceScaleFactor:scale});
  const page=await context.newPage();
  page.setDefaultTimeout(15000);
  const errors=[];
  page.on('pageerror',e=>errors.push(String(e)));
  try{
    await context.addInitScript(track=>{
      if(!localStorage.getItem('intelforge-v1'))
        localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track}}));
    },track);
    const fits=async where=>assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width,`${where} overflows`);
    const clean=async where=>assert.deepEqual(await page.evaluate(controls),[],where);

    // Study session: one main action, time chips, skip.
    await page.goto(base+'#/');
    const session=page.locator('[data-study-session]');
    await session.waitFor();
    assert.match(await page.locator('[data-study-summary]').innerText(),/^Tienes 10 minutos\./);
    await session.getByRole('button',{name:/^5/}).click();
    assert.match(await page.locator('[data-study-summary]').innerText(),/^Tienes 5 minutos\./);
    assert.equal(await session.getByRole('button',{name:/^5/}).getAttribute('aria-pressed'),'true');
    assert.equal(await page.locator('[data-study-primary]').count(),1);
    await fits('dashboard');await clean('dashboard');
    await session.getByRole('button',{name:/Ahora no/}).click();
    await session.getByRole('button',{name:/Volver a la propuesta inicial/}).click();

    // Lesson contents: jump to a section, which takes focus below the sticky header.
    await page.goto(base+'#/learn/'+LESSON[track]);
    const contents=page.locator('[data-lesson-contents]');
    await contents.locator('summary').click();
    const link=contents.getByRole('link').nth(2);
    const heading=(await link.innerText()).trim();
    await link.click();
    await page.waitForFunction(t=>document.activeElement?.classList.contains('search-target')&&document.activeElement.textContent.trim()===t,heading);
    const place=await page.evaluate(()=>{
      const r=document.activeElement.getBoundingClientRect();
      const header=document.querySelector('header').getBoundingClientRect();
      const pinned=['sticky','fixed'].includes(getComputedStyle(document.querySelector('header')).position);
      return {top:r.top,clear:!pinned||r.top>=header.bottom-1,inView:r.top<innerHeight};
    });
    assert.ok(place.clear&&place.inView,`section hidden under the header at ${place.top}`);
    await fits('lesson');

    // Quiz: a wrong answer shows why the chosen option fails, without naming positions.
    await page.goto(base+'#/quiz/'+LESSON[track]);
    const options=page.getByRole('group',{name:'Opciones de respuesta'}).getByRole('button');
    let reasons=0;
    for(let i=0;i<8&&!(reasons&&i>=3);i++){
      await options.first().click();
      await page.getByRole('button',{name:/^Responder/}).click();
      await page.locator('#answer-reason').waitFor();
      const reason=page.locator('[data-chosen-reason]');
      if(await reason.count()){
        reasons++;
        assert.doesNotMatch(await reason.innerText(),/\b(primera|segunda|tercera|última) opción|\b(first|second|third|last) option/i);
      }
      await fits('quiz feedback');await clean('quiz feedback');
      await page.getByRole('button',{name:/Siguiente/}).click();
    }
    assert.ok(reasons>0,'no wrong answer in eight tries');

    // Profile: the evidence panel reads the quiz just left half-way and the notebook.
    await page.goto(base+'#/profile');
    await page.locator('[data-evidence-summary]').waitFor();
    assert.match(await page.locator('[data-evidence-summary]').innerText(),/[1-9]\d* por consolidar/);
    await page.locator('details',{has:page.getByText('Por consolidar',{exact:true})}).first().locator('summary').click();
    await fits('profile');

    // Cards: comprehension prompt and a summary of what needed a second try.
    await page.goto(base+'#/cards');
    await page.getByLabel(/Modo comprensión/).check();
    await page.getByRole('button',{name:/Empezar sesión/}).click();
    await page.locator('[data-cards-explain]').waitFor();
    await fits('cards');await clean('cards');
    let first=true;
    while(await page.getByRole('button',{name:/Mostrar respuesta/}).count()){
      await page.getByRole('button',{name:/Mostrar respuesta/}).click();
      const grades=page.locator('fieldset button');
      await (first?grades.first():grades.last()).click();
      first=false;
    }
    await page.locator('[data-cards-again]').waitFor();
    await fits('cards summary');
    assert.deepEqual(errors,[]);
    console.log(track,width,scale===2?'(zoom 200 %)':'','ok');
  }finally{await context.close()}
}
(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try{
    for(const [width,scale] of [[320,1],[360,1],[390,1],[640,2],[768,1],[1024,1],[1366,1],[1920,1]])
      for(const track of ['opo','gcti','secplus'])
        await run(browser,process.argv[2]||server.resolvedUrls.local[0],track,width,scale);
  }finally{await browser.close();server?.httpServer.close()}
})();
