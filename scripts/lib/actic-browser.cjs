// Helpers shared by local browser checks. Each context gets a fresh profile.
const assert = require('node:assert/strict');
const { chromium } = require('playwright');
const key = 'alertopolis:actic:v1';
const shared = 'intelforge-v1';
const bankPath = /\/exam([ABXYZ])(?:-[\w-]+\.js|\.ts)(?:\?|$)/;
const read = (page) => page.evaluate((k) => JSON.parse(localStorage.getItem(k)), key);
const profile = (page) => page.evaluate((k) => JSON.parse(localStorage.getItem(k))?.state, shared);
const button = (page, name) => page.getByRole('button', { name, exact: typeof name === 'string' });
const head = (page, name) => page.getByRole('heading', { name, exact: typeof name === 'string' });
const widthOK = async (page, where) => {
  const size = await page.evaluate(() => [innerWidth, document.documentElement.scrollWidth]);
  assert.ok(size[1] <= size[0] + 1, where + ' desborda ' + size.join('/'));
};
async function fresh(browser, width = 1366) {
  const page = await browser.newPage({ viewport: { width, height: 820 }, locale: 'ca-ES', acceptDownloads: true });
  const errors = [],
    banks = new Set();
  page.on('pageerror', (err) => {
    errors.push(err.message);
    console.error(err.message);
  });
  page.on('request', (req) => {
    const bank = bankPath.exec(req.url());
    if (bank) banks.add(bank[1]);
  });
  page.setDefaultNavigationTimeout(120000);
  page.setDefaultTimeout(60000);
  const close = async () => {
    await page.context().close();
    assert.deepEqual(errors, []);
  };
  return { page, banks, close };
}
async function run(check) {
  const url = process.argv[2];
  const server = url ? null : await (await import('vite')).preview({ preview: { host: '127.0.0.1' } });
  const base = url || server.resolvedUrls.local[0];
  assert.ok(['127.0.0.1', 'localhost'].includes(new URL(base).hostname));
  const browser = await chromium.launch({ executablePath: process.env.CH });
  try {
    const data = await (await import('./actic-inventory.mjs')).readActic();
    await check(browser, base, data);
  } finally {
    await browser.close();
    server?.httpServer.close();
  }
}
async function open(page, base, hash = 'actic') {
  await page.goto(base + '#/' + hash, { waitUntil: 'domcontentloaded' });
  await page.locator('.ac h1').first().waitFor();
  await page.locator('html[lang=ca]').waitFor({ state: 'attached' });
}
async function prepare(page, form) {
  await button(page, form === 'extra' ? 'Prepara una prova addicional' : 'Prepara el simulacre ' + form).click();
  await head(page, '60 activitats preparades').waitFor();
}
async function start(page, minutes = 100) {
  if (minutes === 125) await page.getByLabel('Ampliat · 125 minuts').check();
  await button(page, 'Comença el simulacre · ' + minutes + ' min').click();
  await page.getByRole('timer').waitFor();
  const b = await read(page);
  assert.equal(b.active.minutes, minutes);
  return b.active;
}
function bankOf(data) {
  return Object.fromEntries(Array.from('ABXYZ').flatMap((p) => data[p].map((t, i) => [p + '-' + i, t])));
}
// Drive the rendered form using visible option labels. No writes to application
// storage. Flush a browser task per change to cover both React and Preact.
async function respond(scope, task, miss = false) {
  await scope.evaluate(
    async (root, { task, miss }) => {
      const next = () => new Promise((resolve) => setTimeout(resolve, 0));
      const tap = async (el, text) => {
        if (!el || el.disabled || el.getAttribute('aria-disabled') === 'true')
          throw Error('Control inactiu ' + task.prompt + ' / ' + text);
        el.click();
        await next();
      };
      const match = (row, what, query) =>
        [...row.querySelectorAll(query)].find((el) => el.textContent.trim() === what);
      if (task.kind === 'steps') {
        for (const row of task.rows) {
          const text = row.options[row.correct[0]];
          await tap(match(root, text, '.ac-sim button'), text);
        }
      } else if (task.kind === 'order') {
        for (const text of task.rows[0].options) {
          const all = [...root.querySelectorAll('[aria-label="Accions disponibles"] button')];
          await tap(
            all.find((b) => b.textContent.trim().slice(1).trim() === text),
            text,
          );
        }
      } else {
        for (const [i, row] of task.rows.entries()) {
          const choices = miss ? [row.correct[0] === 0 ? 1 : 0] : row.correct;
          for (const k of choices) {
            const field = root.querySelectorAll('fieldset')[i];
            const label = field && match(field, row.options[k], 'label');
            const input = label?.querySelector('input');
            if (!input?.checked) await tap(input, row.options[k]);
          }
        }
      }
    },
    { task, miss },
  );
}
module.exports = {
  read,
  profile,
  button,
  head,
  fresh,
  run,
  open,
  prepare,
  start,
  bankOf,
  respond,
  widthOK,
  bankPath,
};
