// Run after npm run build with Playwright available on NODE_PATH.
// Optional argument: published base URL. Each task uses a disposable context.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');

async function task(browser, base, track, id, width) {
  const page = await browser.newPage({ viewport: { width, height: 760 } });
  page.setDefaultTimeout(15000);
  await page.addInitScript(track => {
    if (!localStorage.getItem('intelforge-v1')) {
      localStorage.setItem('intelforge-v1', JSON.stringify({
        version: 3, state: { track, xp: 150, quizBest: { s2m1: 87 } },
      }));
    }
  }, track);
  const enter = loc => loc.first().press('Enter');
  const link = path => page.locator('a[href="#/' + path + '"]');
  const fits = async () => assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width, page.url());
  const direct = process.env.REVIEW_SECURITY || process.env.REVIEW_EVIDENCE;
  const capture = direct === 'continuity' || process.env.REVIEW_EVIDENCE ? id : track;
  const section = id.split('m')[0];
  if (direct) {
    await page.goto(base+'#/quiz/'+id,{waitUntil:'domcontentloaded'});
  } else {
    await page.goto(base, { waitUntil: 'domcontentloaded' });
    await enter(link('learn/' + id));
    await enter(page.locator('main a.font-mono[href="#/section/' + section + '"]').last());
    await enter(link('quiz/' + id));
  }
  const lang = track === 'opo' ? 'es' : 'en';
  const targeted = ['suppliers','reasoning','indicators','stix'].includes(process.env.REVIEW_EVIDENCE);
  let targets = [];
  if (targeted) {
    const file = require('node:fs').readdirSync('dist/assets').find(f=>f.startsWith('quiz-'+id+'-'));
    const bank = (await import('../dist/assets/'+file)).default;
    targets = bank.filter(q=>q.reviewTarget);
    assert.equal(targets.length, {sp2m2:2,sp2m3:3,sp2m4:2,sp2m5:5,sp2m6:4,sp2m7:1,sp2m8:1,s1m3:1,s3m5:8,s4m3:1,s4m4:3,s4m5:1}[id]);
  }
  let count = 0;
  while (++count < 40) {
    const choices = page.locator('main button[aria-pressed][lang=' + lang + ']');
    await choices.first().waitFor();
    const prompt = targeted ? await page.locator('main').innerText() : '';
    const target = targets.find(q=>prompt.includes(q.prompt));
    if (target) {
      const wrong = target.choices[(target.answer+1)%target.choices.length];
      await enter(page.getByRole('button',{name:wrong,exact:true}));
    } else await enter(choices);
    for (let i = 0; i < 12 && await page.locator(':focus').innerText() !== 'Responder'; i++)
      await page.keyboard.press('Tab');
    assert.equal(await page.locator(':focus').innerText(), 'Responder');
    await page.keyboard.press('Enter');
    const group = page.locator('[role=group]:focus');
    await group.waitFor();
    const box = await group.boundingBox();
    assert.ok(box.y >= 0 && box.y < 760, JSON.stringify(box));
    if (box.height < 600) assert.ok(box.y + box.height <= 761, JSON.stringify(box));
    assert.match(await group.ariaSnapshot(), /group .*orrecto/);
    assert.equal(await group.locator('p').last().getAttribute('lang'), lang);
    if ((await group.innerText()).includes('Incorrecto')) assert.match(await group.innerText(), /Correcta:/);
    await fits();
    if (count === 1 && [320,390].includes(width) && process.env.SHOTS)
      await page.screenshot({animations:'disabled',path: process.env.SHOTS + '/' + capture + width + '.png'});
    await page.keyboard.press('Tab');
    const next = await page.locator(':focus').innerText();
    assert.match(next, /Siguiente|Ver resultado/);
    await page.keyboard.press('Enter');
    if (next.includes('resultado')) break;
    await page.locator('p:focus[lang=' + lang + ']').waitFor();
  }
  const heading=page.locator('[data-quiz-result] h2:focus');
  await heading.waitFor();
  await heading.evaluate(async el=>{
    await Promise.all(el.closest('[data-quiz-result]').getAnimations().map(a=>a.finished));
  });
  assert.ok(await heading.evaluate(el=>{
    const r=el.getBoundingClientRect();
    return el.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2));
  }),track+' '+width+' result heading obscured');
  await fits();
  if (direct) {
    // Match the displayed pairs after shuffling to the compiled original bank.
    const { readdirSync } = require('node:fs');
    const { resolve } = require('node:path');
    const { pathToFileURL } = require('node:url');
    const file = readdirSync('dist/assets').find(f=>f.startsWith('quiz-'+id+'-'));
    const {default:bank} = await import(pathToFileURL(resolve('dist/assets',file)));
    const explained = bank.filter(q=>q.choiceExplanations);
    assert.ok(explained.length>0);
    if (['op3m3','op3m5','s1m6','sp3m3','op6m1','op6m7','sp2m1','sp4m2','s1m5','s3m1','op1m4','op1m5','op6m3','op6m6','op3m1'].includes(id) || !process.env.REVIEW_EVIDENCE || ['transport','cloud','response','availability','architecture','directory','infrastructure','continuityOpo'].includes(process.env.REVIEW_EVIDENCE)) assert.equal(explained.length,bank.length);
    // Compare visible labels, preserving any literal punctuation inside inline code.
    const plain = text => text.replace(/\x60([^\x60]+)\x60|\*\*([^*]+)\*\*|\*([^*]+)\*/g,
      (_,code,bold,em) => code ?? bold ?? em);
    const expected = explained.flatMap(q=>q.choices.map((choice,i)=>plain(choice)+': '+plain(q.choiceExplanations[i])));
    if (id === 'op4m2') {
      const code = await page.locator('main details strong code').allTextContents();
      assert.ok(code.includes('balance leastconn'), 'Missing inline code in comparison');
    }
    const actual = await page.locator('main details li').allTextContents();
    assert.deepEqual(actual.sort(),expected.sort(),id);
    assert.equal(count,bank.length);
    if (id === 'sp4m2') {
      for (const q of bank) {
        const card = page.locator('main details').filter({hasText:q.choiceExplanations[0]}).locator('..');
        const index = Number(q.id.split('q')[1]);
        const block = [1,4,4,9,9,14,14][index-1];
        const link = card.getByRole('link',{name:/^Repasar/});
        assert.equal(await link.getAttribute('href'),'#/learn/sp4m2?block='+block);
        const videos = card.getByRole('link',{name:/^Ver vídeo/});
        assert.equal(await videos.count(),block===4?1:0);
        if (block===4) assert.equal(await videos.getAttribute('href'),'#/learn/sp4m2?video=wifi-halden&start=0');
      }
    }
  }
  const comparisons = page.locator('main details');
  const balanced = {sp1m7:'A regular publication interval',sp2m8:'restoring the approved timeout',
    sp4m2:'A managed work profile',sp4m9:'release eligibility'};
  const indicators = {sp2m2:'web address in ordinary text',sp2m3:'social norm',sp2m6:'mining pool. Together',
    sp2m7:'difference in inputs',sp2m8:'Restricting communication'};
  const example = process.env.REVIEW_EVIDENCE === 'indicators' ? indicators[id] : process.env.REVIEW_EVIDENCE === 'balance' ? balanced[id] : {
    sp4m10: 'test it during the next exercise',
    sp4m11: 'establish authenticity',
    op1m3: 'los dos accesos P4 y P5',
    op1m4: '128 direcciones',
    op1m5: '3,5 W de margen',
    op4m1: 'testigo siga accesible',
    op4m3: 'almacén compartido disponible',
    op4m5: 'intersección está vacía',
    op4m2: 'conexiones teniendo en cuenta',
    op4m4: 'dos minutos y medio',
    op6m1: 'regla de independencia',
    op2m1: 'valorar un núcleo',
    op2m2: '20 + 8 + 37 = 65',
    op2m3: '2 + 3 × 2',
    op3m1: 'faltan datos necesarios',
    op3m2: 'punto de delegación',
    op3m3: process.env.REVIEW_EVIDENCE === 'protocols' ? 'límite de saltos' : 'recomienda usar el 546',
    op3m5: 'identificador de grupo transporta',
    op3m6: process.env.REVIEW_EVIDENCE === 'protocols' ? 'autenticador de 192 bits' : '134 − 128 = 6',
    op6m3: 'R3 con R5',
    op6m4: 'un mes para presentar',
    op6m6: process.env.REVIEW_EVIDENCE === 'compliance' ? 'delegar el envío' : 'cada año',
    op6m7: 'El certificado cualificado acredita',
    sp2m1: 'working hypothesis',
    sp2m2: 'upstream vendor',
    sp2m4: 'remaining service period',
    sp2m5: 'Discovery weeks later',
    sp2m6: 'approved corporate baseline',
    sp2m3: 'believing it to be true',
    sp2m8: 'disposition history',
    sp3m3: 'incorrect values',
    sp4m1: process.env.REVIEW_EVIDENCE === 'exceptions' ? 'timing budget' : 'running one',
    sp4m5: 'before renewal',
    sp4m6: process.env.REVIEW_EVIDENCE === 'evidence' ? 'only ciphertext' : 'Normalization gives',
    sp4m7: 'without guaranteeing rejection',
    sp3m5: 'the filter at the corporate VPN gateway',
    sp4m2: process.env.REVIEW_EVIDENCE === 'connectivity' ? 'earlier SAE sessions' : 'selection rule',
    sp3m2: 'own operating system kernel',
    sp3m4: 'receiving a copy',
    s5m3: 'STRICT suffix',
    s5m4: 'does not establish guilt',
    op5m1: 'hexadecimal 2A',
    op5m3: 'ventana de renovación de siete días',
    op5m2: 'esquema común',
    op5m4: 'recomendación de diseño para producción',
    sp3m1: 'reference for detecting drift',
    sp4m9: 'detective guardrail',
    sp4m8: 'Proofing establishes who a person is',
    s1m2: 'Knowing which actors',
    s1m4: 'two-day delay',
    s1m6: '125 days',
    s1m5: 'cannot speak for December',
    s3m1: 'one original report',
    s3m5: 'both originals',
    s1m3: 'Selective interest in one programme',
    s4m3: 'if reporting was reliable',
    s4m4: process.env.REVIEW_EVIDENCE === 'reasoning' ? 'before merging' : 'Compare the cases both reports include',
    s4m5: process.env.REVIEW_EVIDENCE === 'reasoning' ? 'unwarranted confidence' : 'STIX 2.1 makes confidence optional',
  }[id];
  const comparison = process.env.REVIEW_EVIDENCE === 'topics' && id === 'sp4m2'
    ? page.getByRole('link',{name:/Repasar .*Seguridad de las cookies/}).locator('../..').locator('details')
    : example ? comparisons.filter({hasText:example}) : comparisons.first();
  const summary=comparison.locator('summary');
  async function checkSummary(){
    const visible=await summary.evaluate(el=>{
      const r=el.getBoundingClientRect();
      return r.height>=44 && [r.top+2,r.bottom-2].every(y=>el.contains(document.elementFromPoint(r.left+10,y)));
    });
    assert.ok(visible,'Comparison control obscured or undersized '+id+' '+width);
  }
  await page.locator('[data-quiz-result]').evaluate(el=>Promise.all(el.getAnimations().map(a=>a.finished)));
  await enter(summary);
  await checkSummary();
  assert.equal(await comparison.locator('li').count(), 4);
  assert.equal(await comparison.locator('ul').getAttribute('lang'), lang);
  if (process.env.SHOTS && [390,1366].includes(width)) {
    // Centering a tall expanded list can move its summary behind the header.
    await summary.evaluate(el => window.scrollBy({top:el.getBoundingClientRect().top-135,behavior:'instant'}));
    if (['indicators','stix'].includes(process.env.REVIEW_EVIDENCE)) {
      await comparison.evaluate(el=>{
        const top = el.parentElement.getBoundingClientRect().top;
        const bottom = el.getBoundingClientRect().bottom;
        window.scrollBy({top:Math.max(top-100,bottom-innerHeight+18),behavior:'instant'});
      });
      assert.ok(await comparison.evaluate(el=>[...el.querySelectorAll('li')].every(li=>{
        const r=li.getBoundingClientRect();
        return [r.top+3,r.bottom-3].every(y=>li.contains(document.elementFromPoint(r.left+4,y)));
      })), 'Covered explanation '+id+' '+width);
    }
    await checkSummary();
    const shot = {animations:'disabled',path:process.env.SHOTS+'/'+capture+'-review-'+width+'.png'};
    if (id === 's1m6' || (process.env.REVIEW_EVIDENCE === 'accounts' && ['op5m1','op5m3'].includes(id))) {
      const readable = await comparison.evaluate(el => [...el.querySelectorAll('li')].every(li => {
        const r = li.getBoundingClientRect();
        return r.left >= 0 && r.right <= innerWidth && li.scrollWidth <= li.clientWidth + 1 &&
          [r.top+3,r.bottom-3].every(y => li.contains(document.elementFromPoint(r.left+4,y)));
      }));
      assert.ok(readable, 'Obscured explanation '+id+' '+width);
      await comparison.screenshot(shot);
    } else await page.screenshot(shot);
  }
  if (id === 'sp4m8') {
    const links = comparison.locator('..').getByRole('link',{name:/^Ver vídeo/});
    assert.equal(await links.count(),2);
    for (const [video,title] of [
      ['iam-halden','Identidad y acceso'],
      ['tokens-correo','La sesión sigue abierta'],
    ]) {
      const link = links.filter({hasText:title});
      assert.equal(await link.getAttribute('href'),'#/learn/sp4m8?video='+video+'&start=0');
      await link.focus();
      await link.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
      assert.ok(await link.evaluate(el=>{
        const r=el.getBoundingClientRect();
        return r.height>=44 && el.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2));
      }));
    }
    if (process.env.SHOTS && [390,1366].includes(width))
      await page.screenshot({animations:'disabled',path:process.env.SHOTS+'/video-links-'+width+'.png'});
  }
  await fits();
  if (targeted) {
    const href=q=>'#/learn/'+id+'?block='+q.reviewTarget.block;
    for(const q of targets){
      const card=page.locator('main details').filter({hasText:q.choiceExplanations[0]}).locator('..');
      assert.equal(await card.getByRole('link',{name:/^Repasar/}).getAttribute('href'),href(q));
      const video=card.getByRole('link',{name:/^Ver vídeo/});
      const vid=q.reviewTarget.videoId;
      assert.equal(await video.count(),vid?1:0);
      if(vid)assert.equal(await video.getAttribute('href'),'#/learn/'+id+'?video='+vid+'&start=0');
    }
    const jump=async(link,q)=>{
      await enter(link);
      await page.waitForURL('**/'+href(q).slice(2));
      const block=page.locator('.search-target:focus');
      await block.waitFor();
      assert.ok(await block.evaluate(el=>{
        const r=el.getBoundingClientRect();
        return el.contains(document.elementFromPoint(r.left+8,r.top+8));
      }));
      await fits();
    };
    const q=targets[0];
    await jump(page.locator('main a[href="'+href(q)+'"]'),q);
    if (id === 's3m5') {
      const code=page.locator('main pre').filter({hasText:'created_by_ref'});
      const example=JSON.parse(await code.innerText());
      assert.equal(example.object_marking_refs[0],'marking-definition--939a9414-2ddd-4d32-a0cd-375ea402b003');
      assert.equal(example.created,'2026-03-11T08:00:00.000Z');
      await page.getByText(/dos copias del mismo informe/).first().waitFor();
      await fits();
    }
    await page.goto(base+'#/errors');
    for(const item of targets){
      const article=page.locator('#error-'+item.id).locator('..');
      await enter(article.locator('summary'));
      await article.locator('a[href="'+href(item)+'"]').waitFor();
    }
    const last=targets.at(-1);
    await jump(page.locator('#error-'+last.id).locator('..').locator('a[href="'+href(last)+'"]'),last);
  } else if (id === 'sp4m2') {
    const link = page.getByRole('link',{name:/Repasar .*Seguridad de las cookies/});
    await link.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
    assert.ok(await link.evaluate(el=>{
      const r=el.getBoundingClientRect();
      return r.height>=44 && el.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2));
    }));
    await enter(link);
    await page.waitForURL('**/learn/sp4m2?block=14');
    const target = page.locator('.search-target:focus');
    await target.waitFor();
    assert.match(await target.innerText(),/Seguridad de aplicaciones/);
    assert.ok(await target.evaluate(el=>{
      const r=el.getBoundingClientRect();
      return el.contains(document.elementFromPoint(r.left+8,r.top+8));
    }));
  } else {
    await enter(page.getByRole('link', {name: /Repasar .*pregunta/}));
    await page.waitForURL('**/learn/' + id);
  }
  await page.reload({waitUntil:'domcontentloaded'});
  if (id === 'sp4m2') await page.locator('.search-target:focus').filter({hasText:'Seguridad de aplicaciones'}).waitFor();
  await page.locator('main a.font-mono[href="#/section/' + section + '"]').last().waitFor();
  await fits();
  const best = await page.evaluate(() => JSON.parse(localStorage.getItem('intelforge-v1')).state.quizBest);
  assert.equal(best.s2m1, 87);
  assert.ok(id in best);
  console.log(track, width, count, best[id]);
  await page.context().close();
}

(async () => {
  const server = process.argv[2] ? null : await (await import('vite')).preview({preview:{host:'127.0.0.1'}});
  const browser = await chromium.launch({executablePath:process.env.CH});
  try {
    if (process.env.REVIEW_EVIDENCE) {
      const lessons = {
        response: [['secplus','sp4m10'],['secplus','sp4m11']],
        continuityOpo: [['opo','op4m1'],['opo','op4m2'],['opo','op4m3'],['opo','op4m4'],['opo','op4m5']],
        availability: [['opo','op4m2'],['opo','op4m4']],
        infrastructure: [['opo','op2m1'],['opo','op2m2'],['opo','op2m3']],
        services: [['opo','op3m1'],['opo','op3m2'],['opo','op3m3'],['opo','op3m6']],
        compliance: [['opo','op6m3'],['opo','op6m4'],['opo','op6m6']],
        networks: [['opo','op1m3'],['opo','op1m4'],['opo','op1m5']],
        protocols: [['opo','op3m3'],['opo','op3m5'],['opo','op3m6']],
        retention: [['gcti','s1m6']],
        reasoning: [['gcti','s1m3'],['gcti','s4m3'],['gcti','s4m4'],['gcti','s4m5']],
        stix: [['gcti','s3m5']],
        indicators: [['secplus','sp2m2'],['secplus','sp2m3'],['secplus','sp2m6'],['secplus','sp2m7'],['secplus','sp2m8']],
        suppliers: [['secplus','sp2m2'],['secplus','sp2m4'],['secplus','sp2m5'],['secplus','sp2m6']],
        evidence: [['secplus','sp4m6'],['secplus','sp4m7'],['secplus','sp4m8']],
        exceptions: [['secplus','sp4m1'],['secplus','sp4m5'],['secplus','sp4m6']],
        priorities: [['gcti','s1m2'],['gcti','s1m4'],['gcti','s1m5'],['gcti','s3m1']],
        topics: [['secplus','sp4m2'],['secplus','sp4m8']],
        connectivity: [['secplus','sp3m5'],['secplus','sp4m2']],
        signature: [['opo','op6m7']],
        ens: [['opo','op6m1'],['opo','op6m6']],
        balance: [['secplus','sp1m7'],['secplus','sp2m8'],['secplus','sp4m2'],['secplus','sp4m9']],
        judgment: [['secplus','sp2m1'],['secplus','sp2m3'],['secplus','sp2m8']],
        operations: [['secplus','sp3m3'],['secplus','sp4m1'],['secplus','sp4m2']],
        architecture: [['secplus','sp3m2'],['secplus','sp3m4']],
        dissemination: [['gcti','s5m3'],['gcti','s5m4']],
        accounts: [['opo','op5m1'],['opo','op5m2'],['opo','op5m3'],['opo','op5m4'],['opo','op5m5']],
        directory: [['opo','op5m2'],['opo','op5m4']],
        cloud: [['secplus','sp3m1'],['secplus','sp4m9']],
        attribution: [['gcti','s4m4'],['gcti','s4m5']],
        identity: [['opo','op5m5'],['secplus','sp4m8']],
        transport: [['opo','op2m4'],['opo','op2m5']],
      }[process.env.REVIEW_EVIDENCE] ?? [['gcti','s2m3'],['gcti','s2m4']];
      for (const width of [320,390,1366,360,768,1024,1920])
        for (const [track,id] of lessons)
          await task(browser, process.argv[2] || server.resolvedUrls.local[0],track,id,width);
      return;
    }
    if (process.env.REVIEW_SECURITY) {
      for (const width of [320,390,360,768,1024,1366,1920]) {
        const lessons = process.env.REVIEW_SECURITY === 'continuity'
          ? ([390,1366].includes(width) ? ['sp1m6','sp3m6','sp3m7','sp4m3'] : ['sp3m7','sp4m3'])
          : [390,1366].includes(width) ? ['sp5m7','sp5m8','sp1m6','sp1m7','sp5m6','sp5m2'] : [width===768 || width===360 ? 'sp1m7' : 'sp5m2'];
        for (const id of lessons) {
          await task(browser, process.argv[2] || server.resolvedUrls.local[0], 'secplus',id,width);
        }
      }
      return;
    }
    for (const width of [320,390,360,768,1024,1366,1920])
      await Promise.all(Object.entries({gcti:'s1m1',secplus:'sp1m1',opo:'op1m1'})
        .map(([track,id]) => task(browser, process.argv[2] || server.resolvedUrls.local[0],track,id,width)));
  } finally {
    await browser.close();
    server?.httpServer.close();
  }
})();
