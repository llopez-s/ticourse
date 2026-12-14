// Run against the last production build with Playwright available on NODE_PATH.
const { chromium } = require('playwright');

// Synthetic unanswered questions from the actual build, without a prior page
// visit that would warm the cache. Use ROUTES=errors to exercise the notebook.
async function notebookRows(outDir) {
  const { join } = require('node:path');
  const { pathToFileURL } = require('node:url');
  const dir = join(outDir,'assets');
  const banks = require('node:fs').readdirSync(dir).filter(f=>/^quiz-op1m[12]-.*[.]js$/.test(f)).sort();
  const questions = [];
  for (const bank of banks) questions.push(...(await import(pathToFileURL(join(dir,bank)).href)).default);
  if (questions.length < 10) throw Error('Expected at least ten questions');
  return questions.slice(0,10).map(q=>{
    let signature = 0;
    for (const c of JSON.stringify([q.prompt,q.choices,q.answer]))
      signature = (Math.imul(signature,31)+c.charCodeAt(0))|0;
    return {id:q.id,signature,chosen:-1,misses:0,blanks:1,last:1,attempted:1,immediate:false,
      schedule:{reps:0,interval:0,lapses:0,ease:2.3,due:'2025-01-01'}};
  });
}

(async () => {
  // Re-run the old DNS wait criterion on the same pair of builds. ABBA
  // balances it against the alternating build order in each four-round set.
  const replay = process.env.REPLAY_SEARCH === '1';
  if (replay && (process.env.ROUTES !== 'search' || process.argv.length !== 4 ||
      !Number.isInteger(Number(process.env.ROUNDS)) || Number(process.env.ROUNDS) < 4 ||
      Number(process.env.ROUNDS) % 4 !== 0)) {
    throw Error('Replay requires ROUTES=search, two builds and ROUNDS divisible by four');
  }
  const { preview } = await import('vite');
  const servers = [];
  for (const outDir of process.argv.length > 2 ? process.argv.slice(2) : ['dist'])
    servers.push({ outDir, server: await preview({build:{outDir},preview:{host:'127.0.0.1'}}) });
  const browser = await chromium.launch({executablePath:process.env.CH});
  try {
    for (let i=0; i<Number(process.env.ROUNDS || 7); i++) {
      for (const scenario of (process.env.ROUTES || 'exam,quiz/op1m1,search,cards,glossary').split(',')) {
      const route = scenario.replace(/-gcti$/, '');
      const track = scenario.endsWith('-gcti') || route === 'quiz/s3m5' ? 'gcti' : 'opo';
      for (const {outDir, server} of i%2 ? [...servers].reverse() : servers) {
        const legacy = replay && (i%4 === 0 || i%4 === 3);
        const p = await browser.newPage({viewport:{width:390,height:844}});
        await p.addInitScript(track => localStorage.setItem('intelforge-v1',JSON.stringify({version:4,state:{track}})),track);
        if (route === 'errors') await p.addInitScript(rows =>
          localStorage.setItem('alertopolis-errors-v1-opo',JSON.stringify({generation:0,rows})),await notebookRows(outDir));
        await p.addInitScript(() => {
          window.tasks = [];
          new PerformanceObserver(list => {
            for (const task of list.getEntries()) window.tasks.push([Math.round(task.startTime), Math.round(task.duration)]);
          }).observe({type:'longtask',buffered:true});
        });
        await p.route('https://**', r => r.abort());
        const client = await p.context().newCDPSession(p);
        await client.send('Network.enable');
        await client.send('Network.setCacheDisabled',{cacheDisabled:true});
        await client.send('Network.emulateNetworkConditions',{offline:false,latency:50,downloadThroughput:1000000,uploadThroughput:500000});
        await client.send('Emulation.setCPUThrottlingRate',{rate:2});
        const stopTrace = process.env.STUDY_TRACE === '1' ? await require('./study-trace.cjs').startTrace(client,p) : null;
        await p.goto(server.resolvedUrls.local[0]+'#/'+route,{waitUntil:'domcontentloaded'});
        const control = route==='errors' ? p.locator('main article summary').first() :
          route==='exam' ? p.getByRole('button',{name:/Sprint/}) :
          p.locator(route.startsWith('quiz')?'main button[aria-pressed]':
            route==='cards'?'main button:visible':'main input').first();
        await control.click({trial:true,timeout:60000});
        const metrics = await p.evaluate(() => {
          const js=performance.getEntriesByType('resource').filter(r=>r.name.endsWith('.js'));
          const sum=k=>js.reduce((n,r)=>n+r[k],0);
          return [Math.round(performance.now()),sum('transferSize'),sum('encodedBodySize'),sum('decodedBodySize'),
            js.map(r=>r.name.split('/').pop().replace(/-[\w-]{8}\.js$/, '')).join(',')].join(' ');
        });
        // With the full index visible, DNS and TCP are already in the DOM.
        // Require the committed query and the matching list, not a string anywhere on the page.
        const query = async term => {
          await control.fill(term);
          await p.waitForFunction(({term,route,track}) => {
            if (new URLSearchParams(location.hash.split('?')[1]).get('q') !== term) return false;
            const status = document.querySelector('main [role=status]')?.textContent || '';
            if (route === 'search' && track === 'gcti') return status.includes(term) &&
              parseInt(status,10) === (term === 'TAXII' ? 5 : 12) && !!document.querySelector('main a[href="#/learn/s3m5"]');
            if (route === 'search') return status.includes(term) && parseInt(status,10) === (term === 'DNS' ? 39 : 42) &&
              !!document.querySelector('main a[href*="?block="]');
            // Check both the count and the current term for the chosen glossary.
            const expected = track === 'gcti' ? (term === 'TAXII' ? 2 : 6) : (term === 'DNS' ? 24 : 23);
            const rows = document.querySelectorAll('main .space-y-2 > div');
            return parseInt(status,10) === expected && rows.length === expected &&
              [...rows].every(row => row.textContent.toUpperCase().includes(term));
          }, {term,route,track});
        };
        const start = stopTrace
          ? await p.evaluate(() => performance.mark('study-ready').startTime)
          : await p.evaluate(() => performance.now());
        if (route === 'search' || route === 'glossary') {
          if (legacy) {
            await control.fill('DNS');
            await p.waitForFunction(() => document.querySelector('main')?.innerText.toLowerCase().includes('dns'));
          } else await query(track === 'gcti' ? 'TAXII' : 'DNS');
        } else {
          await control.click();
          if (route === 'errors') {
            await p.locator('main details[open] p.text-emerald-200').waitFor();
            if (await p.locator('main article').count() !== 10) throw Error('Incomplete notebook');
          }
          if (route === 'exam') await p.locator('main button[aria-pressed]').first().waitFor();
        }
        const cost = await p.evaluate(t => new Promise(resolve =>
          requestAnimationFrame(() => requestAnimationFrame(() => resolve(Math.round(performance.now()-t))))), start);
        // Check the state *after* timing so the historical wait itself is unchanged.
        const committed = replay ? await p.evaluate(() =>
          new URLSearchParams(location.hash.split('?')[1]).get('q') === 'DNS' &&
          document.querySelector('main [role=status]')?.textContent.includes('39 resultados para «DNS»') &&
          !!document.querySelector('main a[href*="?block="]')) : undefined;
        const second = await p.evaluate(() => performance.now());
        if (route === 'search' || route === 'glossary') {
          await query(track === 'gcti' ? 'STIX' : 'TCP');
        } else if (route === 'errors') {
          await p.getByRole('button',{name:'Reintentar pregunta 1',exact:true}).click();
          await p.locator('main button[lang]').first().waitFor();
        } else if (route === 'cards') {
          await p.getByRole('button',{name:'Mostrar respuesta'}).click();
        } else {
          await p.locator('main button[aria-pressed]').nth(1).click();
        }
        const subsequent = await p.evaluate(t => new Promise(resolve =>
          requestAnimationFrame(() => requestAnimationFrame(() => resolve(Math.round(performance.now()-t))))), second);
        const tasks = await p.evaluate(() => window.tasks);
        const trace = stopTrace ? await stopTrace(start,tasks) : undefined;
        const [ready, transferred, encoded, bytes, names] = metrics.split(' ');
        console.log(JSON.stringify({version:servers.findIndex(s=>s.outDir===outDir), round:i+1, route:scenario,
          ready:+ready, transferred:+transferred, encoded:+encoded, decoded:+bytes, modules:names.split(','), trace,
          ...(replay ? {wait:legacy?'text':'results',committed:!!committed} : {}),
          requests:names.split(',').length, cost, subsequent, tasks}));
        const [, , , decoded, modules] = metrics.split(' ');
        const budget = { 'quiz/op1m1': 500000, 'quiz/s3m5': 500000, cards: 1100000, glossary: 1100000 }[route];
        if (budget && (Number(decoded) > budget || modules.split(',').includes('tracks'))) {
          throw new Error('Unexpected full catalog or JS budget exceeded on ' + route);
        }
        await p.context().close();
      }
      }
    }
  } finally {await browser.close();for (const {server} of servers) server.httpServer.close()}
})();
