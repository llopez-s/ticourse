// Run after BASE_PATH=/ npm run build, or pass --actic for a normal /ticourse/ build.
// Optional: PLAYWRIGHT_MODULE_PATH and CHROMIUM_EXECUTABLE. All requests stay local.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { createRequire } from 'node:module';
import { preview } from 'vite';

const require = createRequire(import.meta.url);
const { chromium } = require(process.env.PLAYWRIGHT_MODULE_PATH || 'playwright');
const code = 'synthetic-sync-café-2026';
const hash = createHash('sha256').update(code).digest('hex');
const progressKey = 'intelforge-v1';
const syncKey = 'intelforge-sync';
const notebookKey = 'alertopolis-errors-v1-gcti';
const path = '/__sync_browser_fixture/p/' + hash;

const withActic = process.argv.includes('--actic');
const server = await preview({
  base: process.env.BASE_PATH ?? (withActic ? '/ticourse/' : '/'),
  preview: { host: '127.0.0.1', port: 52994, strictPort: true },
});
const base = new URL(server.resolvedUrls.local[0]);
let browser;
let bucket;
let writes = 0;
const pageErrors = [];

async function profile(name, quizBest, marker, ca = false, options = {}) {
  const notebook = 'local-only-' + name;
  const context = await browser.newContext({ serviceWorkers: 'block' });
  let offline = false;
  await context.addInitScript(({ progressKey, notebookKey, notebook, quizBest, marker, ca, scoreFixture }) => {
    if (!localStorage.getItem(progressKey)) {
      localStorage.setItem(progressKey, JSON.stringify({
        version: 4, state: {
          track: ca ? 'actic' : 'gcti', resetGeneration: marker, quizBest,
          ...(scoreFixture ? { lessons: { s1m1: true } } : {}),
          ...(ca ? {
            lessons: { ac1m1: true }, bosses: { ac1: 84 },
            exams: [{ track: 'actic', date: '2026-12-01T10:00:00Z', pct: 71, correct: 42, total: 60, domains: {} }],
          } : {}),
        },
      }));
      localStorage.setItem(notebookKey, notebook);
      if (scoreFixture) localStorage.setItem('alertopolis:plan:v1', JSON.stringify({
        v: 1, minutes: 10, prep: { gcti: true },
      }));
      if (ca) localStorage.setItem('alertopolis:actic:v1', JSON.stringify({
        v: 1, generation: marker, revision: 1, work: {}, evidence: {},
        selections: { 'local-only-case': [27] }, history: [],
      }));
    }
    const originalFetch = window.fetch.bind(window);
    window.fetch = (input, init) => {
      const url = new URL(input instanceof Request ? input.url : input, location.href);
      if (url.origin === 'https://ticourse-sync.ojamajo.workers.dev') {
        return originalFetch('/__sync_browser_fixture' + url.pathname, init);
      }
      return originalFetch(input, init);
    };
  }, { progressKey, notebookKey, notebook, quizBest, marker, ca, scoreFixture: !!options.scoreFixture });
  await context.route('**/*', async route => {
    const req = route.request();
    const url = new URL(req.url());
    if (url.origin !== base.origin) return route.abort();
    if (!url.pathname.startsWith('/__sync_browser_fixture/')) return route.continue();
    assert.equal(url.pathname, path, 'Only the normalized code digest identifies the dataset');
    if (offline) return route.abort('internetdisconnected');
    if (req.method() === 'GET') {
      await options.beforePull?.();
      return bucket
        ? route.fulfill({ json: bucket })
        : route.fulfill({ status: 404 });
    }
    assert.equal(req.method(), 'PUT');
    const blob = req.postDataJSON();
    assert.equal(blob.v, 1);
    assert.deepEqual(Object.keys(blob).sort(), ['data', 'v']);
    assert.equal('resetGeneration' in blob.data, false);
    assert.equal('actic' in blob.data, false);
    assert.doesNotMatch(req.postData(), /synthetic-sync|local-only/);
    bucket = blob;
    writes++;
    return route.fulfill({ status: 204 });
  });
  const page = await context.newPage();
  page.setDefaultTimeout(60_000);
  page.on('pageerror', err => pageErrors.push(err.message));
  const ok = () => page.getByText(ca ? 'Sincronitzat' : 'Sincronizado', { exact: true }).waitFor();
  await page.goto(new URL('#/profile', base).href);
  await page.getByRole('textbox', { name: ca ? 'Codi de sincronització' : 'Código de sincronización' }).waitFor();
  return {
    page,
    setOffline(next) { offline = next; },
    async connect(value, wait = true) {
      await page.getByRole('textbox', { name: ca ? 'Codi de sincronització' : 'Código de sincronización' }).fill(value);
      await page.getByRole('button', { name: ca ? 'Connecta' : 'Conectar', exact: true }).click();
      await page.getByRole('button', { name: ca ? 'Connecta i sincronitza' : 'Conectar y sincronizar' }).click();
      if (wait) await ok();
    },
    async sync() {
      const [, response] = await Promise.all([
        page.getByRole('button', { name: ca ? 'Sincronitza ara' : 'Sincronizar ahora' }).click(),
        page.waitForResponse(r => r.url().endsWith(path) && r.request().method() === 'GET'),
      ]);
      await response.finished();
      await ok();
    },
    async expectState(quizBest) {
      const state = await page.evaluate(({ progressKey, notebookKey }) => ({
        progress: JSON.parse(localStorage.getItem(progressKey)).state,
        notebook: localStorage.getItem(notebookKey),
      }), { progressKey, notebookKey });
      assert.deepEqual(state.progress.quizBest, quizBest);
      assert.equal(state.progress.resetGeneration, marker);
      assert.equal(state.notebook, notebook);
    },
  };
}

try {
  browser = await chromium.launch({ executablePath: process.env.CHROMIUM_EXECUTABLE });
  const a = await profile('a', { shared: 56, a: 72 }, 101);
  await a.connect(code);
  const b = await profile('b', { shared: 83, b: 62 }, 202);
  await b.connect(code.normalize('NFD').toUpperCase());
  const combined = { shared: 83, a: 72, b: 62 };
  await a.sync();
  await a.expectState(combined);
  await b.expectState(combined);

  b.setOffline(true);
  await b.page.evaluate(key => {
    const progress = JSON.parse(localStorage.getItem(key));
    progress.state.quizBest.offline = 77;
    progress.state.quizBest.shared = 58;
    localStorage.setItem(key, JSON.stringify(progress));
  }, progressKey);
  const before = writes;
  await b.page.reload();
  await b.page.getByText('Error de sincronización', { exact: true }).waitFor();
  await b.expectState({ ...combined, shared: 58, offline: 77 });
  assert.equal(writes, before);

  b.setOffline(false);
  await b.sync();
  await a.sync();
  const reunited = { ...combined, offline: 77 };
  await a.expectState(reunited);
  await b.expectState(reunited);
  assert.deepEqual(bucket.data.quizBest, reunited);
  const complete = writes;
  await a.sync();
  await b.sync();
  assert.equal(writes, complete, 'An already-converged dataset should not be written');

  await b.page.getByRole('button', { name: 'Desconectar' }).click();
  assert.equal(await b.page.evaluate(key => JSON.parse(localStorage.getItem(key)).state.code, syncKey), '');
  await b.expectState(reunited);
  assert.deepEqual(bucket.data.quizBest, reunited);
  if (withActic) {
    const c = await profile('c', {}, 303, true);
    await c.connect(code);
    await a.sync();
    const converged = writes;
    await c.sync();
    await a.sync();
    await c.expectState(reunited);
    await a.expectState(reunited);
    assert.equal(writes, converged, 'Changing the local itinerary must not trigger uploads');
    for (const [device, track] of [[a, 'gcti'], [c, 'actic']]) {
      const current = await device.page.evaluate(key => JSON.parse(localStorage.getItem(key)).state, progressKey);
      assert.equal(current.track, track);
      assert.equal(current.lessons.ac1m1, true);
      assert.equal(current.bosses.ac1, 84);
      assert.equal(current.exams.filter(e => e.track === 'actic').length, 1);
    }
    assert.equal(await a.page.evaluate(() => localStorage.getItem('alertopolis:actic:v1')), null);
    assert.deepEqual(await c.page.evaluate(() =>
      JSON.parse(localStorage.getItem('alertopolis:actic:v1')).selections), { 'local-only-case': [27] });
    await c.page.getByRole('button', { name: 'Desconnecta' }).click();
    await c.page.getByRole('textbox', { name: 'Codi de sincronització' }).waitFor();
    console.log('ACTIC and GCTI converged without changing tracks, duplicating exam results or moving the local workbook.');
  }
  // A sync that finishes while the dashboard is mounted must refresh the
  // reasoning text even when the weakest quiz remains the same lesson.
  // All earlier profiles are disposable; close them before reusing the mock bucket.
  for (const context of browser.contexts()) await context.close();
  const priorBucket = bucket;
  let releasePull;
  const waiting = new Promise(resolve => { releasePull = resolve; });
  let dashboard;
  try {
    bucket = {
      v: 1, data: { ...priorBucket.data, lessons: { s1m1: true }, quizBest: { s1m1: 60 } },
    };
    dashboard = await profile('dashboard-score', { s1m1: 40 }, 404, false, {
      scoreFixture: true,
      beforePull: () => waiting,
    });
    await dashboard.connect(code, false);
    await dashboard.page.evaluate(() => { location.hash = '#/'; });
    const practice = dashboard.page.locator('[data-study-primary="practice"]');
    await practice.getByText(/tu nota más baja \(40 %\)/).waitFor();
    assert.equal(await practice.getAttribute('href'), '#/quiz/s1m1');
    releasePull();
    await dashboard.page.waitForFunction(key =>
      JSON.parse(localStorage.getItem(key))?.state?.quizBest?.s1m1 === 60, progressKey);
    await practice.getByText(/tu nota más baja \(60 %\)/).waitFor({ timeout: 5000 });
    assert.equal(await practice.getAttribute('href'), '#/quiz/s1m1');
    console.log('Dashboard: remote score changes 40→60 for the same recommended quiz, without reloading.');
  } finally {
    releasePull();
    await dashboard?.page.context().close();
    bucket = priorBucket;
  }
  assert.deepEqual(pageErrors, []);
  console.log('Passed: two isolated profiles, shared digest, stale/offline survival, rejoin, converged no-op writes, local-only notebook/reset marker, and disconnect.');
} finally {
  await browser?.close();
  await new Promise(resolve => server.httpServer.close(resolve));
}
