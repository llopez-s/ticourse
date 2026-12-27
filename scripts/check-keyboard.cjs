// Keyboard-only journey and accessibility-tree checks, fresh contexts, fictitious answers.
// It does not replace a screen reader: it checks what one depends on (names, focus order,
// visible focus, landmarks, heading outline, announcements). No mouse is used after page load.
// Usage: node scripts/check-keyboard.cjs [baseUrl]   REPORT=1 lists findings instead of failing.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const LESSON={gcti:'s1m2',secplus:'sp2m3',opo:'op3m2'};
const findings=[];
const note=(where,what)=>{findings.push(`${where}: ${what}`)};

// Static structure a screen-reader user navigates by.
const structure=()=>{
  const out=[];
  const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'};
  if(document.querySelectorAll('main').length!==1) out.push('main landmarks: '+document.querySelectorAll('main').length);
  const h1=[...document.querySelectorAll('h1')].filter(vis);
  if(h1.length!==1) out.push('visible h1: '+h1.length);
  let last=0;
  for(const h of [...document.querySelectorAll('main h1,main h2,main h3,main h4')].filter(vis)){
    const level=Number(h.tagName[1]);
    if(last&&level>last+1) out.push(`heading jumps h${last}→h${level}: ${h.textContent.trim().slice(0,40)}`);
    last=level;
  }
  if(!document.documentElement.lang) out.push('no lang on html');
  for(const el of [...document.querySelectorAll('main img')].filter(vis)) if(!el.hasAttribute('alt')) out.push('img without alt');
  for(const el of [...document.querySelectorAll('main input,main select,main textarea')].filter(vis)){
    const named=el.labels?.length||el.getAttribute('aria-label')||el.getAttribute('aria-labelledby')||el.title;
    if(!named) out.push('unlabelled field '+el.outerHTML.slice(0,60));
  }
  for(const el of [...document.querySelectorAll('nav')].filter(vis)) if(document.querySelectorAll('nav').length>1&&!el.getAttribute('aria-label')&&!el.getAttribute('aria-labelledby')) out.push('unnamed nav');
  return out;
};
// The element holding focus: named, visibly focused and on screen below the pinned header.
const focusState=()=>{
  const el=document.activeElement;
  if(!el||el===document.body) return {none:true};
  const cs=getComputedStyle(el),r=el.getBoundingClientRect();
  const header=document.querySelector('header');
  const pinned=header&&['sticky','fixed'].includes(getComputedStyle(header).position);
  const hb=pinned&&!header.contains(el)?header.getBoundingClientRect().bottom:0;
  const ring=(cs.outlineStyle!=='none'&&parseFloat(cs.outlineWidth)>0)||cs.boxShadow!=='none';
  const name=(el.getAttribute('aria-label')||el.textContent||el.labels?.[0]?.textContent||el.value||'').trim().replace(/\s+/g,' ');
  return {tag:el.tagName,name:name.slice(0,60),ring,onScreen:r.bottom>hb+1&&r.top<innerHeight&&r.width>0,inMain:!!el.closest('main')};
};

async function run(browser,base,track,width){
  const context=await browser.newContext({viewport:{width,height:800}});
  const page=await context.newPage();
  page.setDefaultTimeout(60000);
  page.setDefaultNavigationTimeout(120000);
  const at=`${track} ${width}`;
  try{
    await context.addInitScript(track=>{
      if(!localStorage.getItem('intelforge-v1')) localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track}}));
    },track);
    const tabTo=async(test,limit=80,where='')=>{
      for(let i=0;i<limit;i++){
        await page.keyboard.press('Tab');
        const f=await page.evaluate(focusState);
        if(f.none) continue;
        if(!f.name) note(`${at} ${where}`,`focus on unnamed ${f.tag}`);
        if(!f.ring) note(`${at} ${where}`,`no visible focus on «${f.name}»`);
        if(!f.onScreen) note(`${at} ${where}`,`focused «${f.name}» is off screen or under the header`);
        if(await test(f)) return i+1;
      }
      throw new Error(`${at} ${where}: target not reached by keyboard`);
    };
    const check=async where=>{for(const s of await page.evaluate(structure)) note(`${at} ${where}`,s)};
    const titles=new Set();
    if(track==='actic'){
      const skip=async()=>{
        await page.keyboard.press('Tab');
        const first=await page.evaluate(focusState);
        assert.equal(first.name,'Salta al contingut');
        await page.keyboard.press('Enter');
        assert.equal((await page.evaluate(focusState)).inMain,true);
      };
      await page.goto(base+'#/actic');
      await page.locator('.ac-hero').waitFor();
      await check('mapa');
      await skip();
      await tabTo(f=>f.name.startsWith('Comença la diagnosi'),12,'mapa');
      await page.keyboard.press('Enter');
      await page.getByRole('heading',{name:'Diagnosi inicial'}).waitFor();
      await check('diagnosi');
      await tabTo(f=>f.tag==='INPUT',50,'diagnosi');
      await page.keyboard.press('Space');
      await tabTo(f=>f.name==='Comprova la resposta',15,'comprovació');
      await page.keyboard.press('Enter');
      await page.locator('.ac-solution').waitFor();
      await page.goto(base+'#/learn/ac1m3?objectiu=1.3.2&pas=guide');
      await page.locator('.ac-sheet').waitFor();
      await check('reserves');
      await tabTo(f=>f.name.startsWith('Repassa el nivell 2'),60,'nivell mitjà');
      await page.keyboard.press('Enter');
      await page.getByRole('dialog').waitFor();
      await check('diàleg');
      await page.keyboard.press('Escape');
      await page.getByRole('dialog').waitFor({state:'hidden'});
      assert.match((await page.evaluate(focusState)).name,/Repassa el nivell 2/);
      await page.goto(base+'#/exam');
      await page.getByRole('button',{name:'Prepara el simulacre A'}).waitFor();
      await tabTo(f=>f.name==='Prepara el simulacre A',60,'selecció de prova');
      await page.keyboard.press('Enter');
      await page.getByRole('heading',{name:'60 activitats preparades'}).waitFor();
      await tabTo(f=>f.name.startsWith('Comença el simulacre'),60,'prova');
      await page.keyboard.press('Enter');
      await page.locator('.ac-live section h2:focus').waitFor();
      await check('prova');
      await tabTo(f=>f.tag==='INPUT'||f.tag==='BUTTON',20,'primera activitat');
      await page.keyboard.press('Space');
      await tabTo(f=>f.name.startsWith('Següent'),70,'navegació');
      await page.keyboard.press('Enter');
      await page.locator('.ac-live section h2:focus').waitFor();
      await page.keyboard.press('Shift+Tab');
      await page.keyboard.press('Shift+Tab');
      assert.equal((await page.evaluate(focusState)).name,'Acaba');
      await page.keyboard.press('Enter');
      await page.getByRole('dialog').waitFor();
      await page.keyboard.press('Escape');
      await page.getByRole('dialog').waitFor({state:'hidden'});
      assert.equal((await page.evaluate(focusState)).name,'Acaba');
      console.log(at,'mapa, diagnosi, reforç i simulacre amb teclat');
      return;
    }

    // Dashboard: skip link first, then the session controls by keyboard alone.
    await page.goto(base+'#/');
    await page.locator('[data-study-session]').waitFor();
    titles.add(await page.title());
    await check('dashboard');
    await page.keyboard.press('Tab');
    const first=await page.evaluate(()=>({text:document.activeElement?.textContent?.trim(),href:document.activeElement?.getAttribute?.('href')}));
    if(!/saltar|contenido/i.test(first.text||'')) note(`${at} dashboard`,`first Tab stop is «${first.text}», not a skip link`);
    else{
      await page.keyboard.press('Enter');
      const inMain=await page.evaluate(()=>!!document.activeElement?.closest('main'));
      if(!inMain) note(`${at} dashboard`,'skip link does not move focus into main');
    }
    const stops=await tabTo(f=>/^5\s*min/.test(f.name),80,'dashboard');
    if(stops>12) note(`${at} dashboard`,`${stops} Tab stops from the skip link to the session`);
    await page.keyboard.press('Space');
    assert.equal(await page.evaluate(()=>document.activeElement.getAttribute('aria-pressed')),'true',`${at} time chip not pressed by keyboard`);
    assert.match(await page.locator('[data-study-summary]').innerText(),/^Tienes 5 minutos/);
    const live=await page.evaluate(()=>!!document.querySelector('[data-study-summary]').closest('[aria-live],[role=status]'));
    if(!live) note(`${at} dashboard`,'changing the time is not announced (summary is not a live region)');

    // Lesson: open the contents and jump to a section, all by keyboard.
    await page.goto(base+'#/learn/'+LESSON[track]);
    await page.locator('[data-lesson-contents]').waitFor();
    titles.add(await page.title());
    await check('lesson');
    await tabTo(f=>/^En esta lección/.test(f.name),120,'lesson');
    await page.keyboard.press('Enter');
    await page.keyboard.press('Tab');
    const target=await page.evaluate(()=>document.activeElement.textContent.trim());
    await page.keyboard.press('Enter');
    await page.waitForFunction(t=>document.activeElement?.textContent.trim()===t&&document.activeElement.tagName==='H2',target);
    const f=await page.evaluate(focusState);
    if(!f.onScreen) note(`${at} lesson`,'section heading focused under the header');

    // Quiz: answer one question by keyboard; the verdict must reach assistive tech.
    await page.goto(base+'#/quiz/'+LESSON[track]);
    await page.getByRole('group',{name:'Opciones de respuesta'}).waitFor();
    titles.add(await page.title());
    await check('quiz');
    await tabTo(async()=>page.evaluate(()=>!!document.activeElement.closest('[role=group][aria-label="Opciones de respuesta"]')),120,'quiz');
    await page.keyboard.press('Enter');
    const picked=await page.evaluate(()=>{const e=document.activeElement;return e.getAttribute('aria-pressed')||e.getAttribute('aria-checked')||String(e.checked)});
    if(picked!=='true') note(`${at} quiz`,`chosen option state not exposed (${picked})`);
    await tabTo(f=>/^Responder/.test(f.name),30,'quiz');
    await page.keyboard.press('Enter');
    await page.locator('#answer-reason').waitFor();
    const told=await page.evaluate(()=>{
      const r=document.querySelector('#answer-reason');
      const region=r.closest('[aria-live],[role=status],[role=alert]');
      const a=document.activeElement;
      return {live:!!region,focusInside:!!(region||r.parentElement).contains(a),described:!!a?.getAttribute?.('aria-describedby')};
    });
    if(!told.live&&!told.focusInside&&!told.described) note(`${at} quiz`,'verdict is neither announced nor focused');
    const next=await page.evaluate(focusState);
    if(next.none) note(`${at} quiz`,'focus lost after answering');

    // Profile and cards: structure only, plus the cards session by keyboard.
    await page.goto(base+'#/profile');
    await page.locator('[data-evidence-summary]').waitFor();
    titles.add(await page.title());
    await check('profile');
    await page.goto(base+'#/cards');
    await page.getByRole('button',{name:/Empezar sesión/}).waitFor();
    titles.add(await page.title());
    await check('cards');
    await tabTo(f=>/Empezar sesión/.test(f.name),120,'cards');
    await page.keyboard.press('Enter');
    await page.getByRole('button',{name:/Mostrar respuesta/}).waitFor();
    const after=await page.evaluate(focusState);
    if(after.none) note(`${at} cards`,'focus lost after starting the session');
    if(titles.size<4) note(at,`document title barely changes between routes (${[...titles].join(' | ')})`);
    console.log(at,'journey done');
  }finally{await context.close()}
}
(async()=>{
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try{
    for(const width of [1366,390]) for(const track of ['opo','gcti','secplus','actic'])
      await run(browser,process.argv[2]||server.resolvedUrls.local[0],track,width);
  }finally{await browser.close();server?.httpServer.close()}
  const unique=[...new Set(findings)];
  for(const f of unique) console.log('·',f);
  console.log(unique.length,'findings');
  if(unique.length&&process.env.REPORT!=='1') process.exit(1);
})();
