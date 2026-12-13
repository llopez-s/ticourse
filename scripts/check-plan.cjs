// Run after the build with external Playwright. Each profile is disposable.
const assert = require('node:assert/strict');
const { chromium } = require('playwright');
const { readdirSync } = require('node:fs');
const { pathToFileURL } = require('node:url');
const path = require('node:path');
const os = require('node:os');

const files = readdirSync('dist/assets');
const chunk = prefix => import(pathToFileURL(path.resolve('dist/assets',files.find(f=>f.startsWith(prefix)))));
async function fixtures(track, prefix, cards) {
  const ids = files.map(f=>/^lesson-([a-z]+\d+m\d+)-/.exec(f)?.[1])
    .filter(id=>id && id.split(/\d/)[0]===prefix && !id.startsWith('sp7'));
  const all = Object.fromEntries(ids.map(id=>[id,true]));
  const [id] = cards[track].map(c=>c.id);
  const old = '2020-01-01';
  const state = {track,lessons:all,srs:{[id]:{due:old,interval:1,ease:2.5,lapses:1,reps:1}}};
  const rows = [];
  for(const name of ids.slice(0,4)) {
    const {default:questions} = await chunk('quiz-'+name+'-');
    for (const q of questions) {
      let signature = 0;
      for(const c of JSON.stringify([q.prompt,q.choices,q.answer]))
        signature = (Math.imul(signature,31)+c.charCodeAt(0))|0;
      const at = Date.now() - (rows.length<3?3*86400000:60000);
      rows.push({id:q.id,signature,chosen:(q.answer+1)%q.choices.length,misses:2,blanks:0,last:at,
        attempted:at,immediate:false,schedule:{due:old,interval:0,ease:2.3,lapses:0,reps:0}});
    }
  }
  assert.ok(rows.length>=20);
  return {state,rows};
}

async function check(browser,base,width,track,profile) {
  const page=await browser.newPage({viewport:{width,height:844}});
  try {
    await page.addInitScript(track=>{
      if(!localStorage.getItem('intelforge-v1'))
        localStorage.setItem('intelforge-v1',JSON.stringify({version:3,state:{track}}));
    },track);
    await page.goto(base);
    const main=page.locator('main');
    const card=main.locator('a[href="#/cards"]');
    const badge=page.locator('header a[aria-label][href="#/cards"]');
    const first=main.locator('a').first();
    const fit=async()=>assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
    await card.waitFor();
    assert.match(await card.innerText(),/0 para repasar hoy · 10 nuevas/);
    assert.match(await badge.getAttribute('aria-label'),/0 para repasar hoy · 10 nuevas/);
    assert.match(await first.getAttribute('href'),/^#\/learn\//);
    await fit();
    const seed=async(state,rows=[])=>{
      await page.evaluate(({state,rows})=>{
        localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state}));
        localStorage.setItem('alertopolis-errors-v1-'+state.track,JSON.stringify({generation:0,rows}));
      },{state,rows});
      await page.reload();
      await card.waitFor();
    };
    if (process.env.PAUSED_REVIEW) {
      const draft = 'alertopolis-review-v1-'+track;
      const resume = main.locator('a[href="#/errors?resume=1"]');
      const setDraft = async answers => {
        await page.evaluate(({draft,items,answers}) => {
          localStorage.setItem(draft,JSON.stringify({generation:0,items,answers}));
        },{draft,items:profile.rows.slice(0,5).map(({id,signature})=>({id,signature})),answers});
        await page.reload();
        await card.waitFor();
      };
      await seed({track},profile.rows);
      const lesson = await first.getAttribute('href');
      await setDraft([-1,0]);
      if (process.env.BASELINE) {
        console.log(track,width,await main.locator('a[href="#/errors"]').innerText(),await resume.count());
        return;
      }
      assert.equal(await first.getAttribute('href'),lesson);
      assert.match(await resume.innerText(),/3 de 5/);
      await fit();
      await resume.press('Enter');
      await main.getByRole('heading',{name:'Repaso · 3 de 5'}).waitFor();
      await main.locator('h1:focus').waitFor();
      await page.getByRole('button',{name:'Pausar repaso'}).press('Enter');
      await page.reload();
      await page.getByRole('button',{name:'Continuar repaso'}).waitFor();
      await page.goto(base);
      await card.waitFor();
      await seed(profile.state,profile.rows);
      assert.equal(await first.getAttribute('href'),'#/errors?resume=1');
      assert.match(await first.innerText(),/3 de 5/);
      await fit();
      if(track==='opo' && [390,1366].includes(width))
        await page.screenshot({path:path.join(os.tmpdir(),'plan-resume-'+width+'.png')});
      const style=await page.addStyleTag({content:'html {font-size:200% !important}'});
      await fit();
      await style.evaluate(el=>el.remove());
      await first.focus();
      assert.ok(await first.evaluate(el=>{
        const r=el.getBoundingClientRect();
        return el.contains(document.elementFromPoint(r.left+10,r.top+r.height/2));
      }));
      await setDraft([-1,0,1,-1,2]);
      assert.match(await resume.innerText(),/Ver resumen/);
      await resume.press('Enter');
      await main.getByRole('heading',{name:'Resultado del repaso'}).waitFor();
      await page.getByRole('button',{name:'Volver al cuaderno'}).press('Enter');
      assert.equal(await page.evaluate(k=>localStorage.getItem(k),draft),null);
      console.log(track,width,'resumed');
      return;
    }
    await seed({track,lessons:profile.state.lessons});
    assert.equal(await first.getAttribute('href'),'#/exam');
    await seed(profile.state);
    assert.equal(await first.getAttribute('href'),'#/cards');
    assert.match(await first.innerText(),/1 para repasar hoy · 10 nuevas/);
    await fit();
    await seed(profile.state,profile.rows);
    assert.equal(await first.getAttribute('href'),'#/errors?due=1');
    assert.match(await first.innerText(),/3 para hoy/);
    assert.match(await main.locator('a[href="#/errors"]').innerText(),new RegExp(profile.rows.length+' por consolidar'));
    await fit();
    if(track==='opo' && [390,1366].includes(width))
      await page.screenshot({path:path.join(os.tmpdir(),'plan-'+width+'.png')});
    if (width===390) {
      assert.ok(await card.evaluate(el=>{
        const r=el.getBoundingClientRect();
        return r.bottom<=innerHeight && el.contains(document.elementFromPoint(r.left+10,r.top+10));
      }),track+' cards should be reachable in the first screen');
    }
    const style=await page.addStyleTag({content:'html {font-size:200% !important}'});
    await page.waitForTimeout(200);
    await fit();
    // At 200% the skyline must stay below the text on all tested screens.
    const clearance=await main.locator('section').first().evaluate(banner=>{
      const text=banner.querySelector('p:last-child').getBoundingClientRect();
      const art=banner.querySelector('svg').getBoundingClientRect();
      return art.top-text.bottom;
    });
    assert.ok(clearance>=0,track+' '+width+' skyline intersects the greeting by '+(-clearance));
    const clipped=await main.evaluate(el=>[...el.querySelectorAll('a,details,summary')].filter(a=>
      a.scrollWidth>a.clientWidth+2 && a.clientWidth>0).map(a=>a.innerText.slice(0,40)));
    assert.deepEqual(clipped,[],track+' '+width);
    if(track==='opo' && [320,768].includes(width))
      await page.screenshot({path:path.join(os.tmpdir(),'planText-'+width+'.png')});
    await style.evaluate(el=>el.remove());
    await first.press('Enter');
    await page.getByRole('combobox',{name:'Tipo de error'}).waitFor();
    assert.equal(await page.getByRole('combobox',{name:'Tipo de error'}).inputValue(),'due');
    assert.equal(await main.locator('article').count(),3);
    await fit();
    console.log(track,width,profile.rows.length);
  } finally {await page.context().close();}
}
(async()=>{
  const cards=Object.values(await chunk('studyAids-')).find(value=>value?.opo?.[0]?.id);
  const server=process.argv[2]?null:await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser=await chromium.launch({executablePath:process.env.CH});
  try {
    for(const [track,prefix] of Object.entries({opo:'op',secplus:'sp',gcti:'s'})){
      const profile=await fixtures(track,prefix,cards);
      for(const width of process.env.BASELINE ? [390] : [390,1366,320,360,768,1024,1920])
        await check(browser,process.argv[2]||server.resolvedUrls.local[0],width,track,profile);
    }
  }finally{await browser.close();server?.httpServer.close();}
})();
