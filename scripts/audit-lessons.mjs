// Structural reading audit of every lesson, from the itineraries as shown. Counts only: it
// judges form (orientation, pacing, retrieval practice), never whether the content is right.
// Usage: node scripts/audit-lessons.mjs [out.json]
import { build } from 'esbuild';
import { writeFileSync } from 'node:fs';
const { outputFiles } = await build({ entryPoints: ['src/data/tracks.ts'], platform: 'node', format: 'cjs', bundle: true, write: false, loader: { '.json': 'json' } });
const m = { exports: {} }; new Function('module', 'require', outputFiles[0].text)(m, () => ({}));
const words = s => (s.match(/[\p{L}\p{N}]+/gu) ?? []).length;
const text = b => b.t === 'p' || b.t === 'quote' ? b.md : b.t === 'list' ? b.items.join(' ')
  : b.t === 'table' ? [...b.headers, ...b.rows.flat()].join(' ') : b.t === 'callout' ? `${b.title ?? ''} ${b.md ?? ''}` : '';
const rows = [];
for (const track of Object.values(m.exports.TRACKS)) for (const mod of track.modules) {
  const blocks = mod.blocks;
  const heads = blocks.flatMap((b, i) => b.t === 'h' ? [i] : []);
  const checks = blocks.flatMap((b, i) => b.t === 'check' && !b.q.optional ? [i] : []);
  const total = blocks.reduce((n, b) => n + words(text(b)), 0);
  // Longest run of prose between two headings, and between two checkpoints.
  const run = marks => { let best = 0, n = 0; blocks.forEach((b, i) => { if (marks.includes(i)) { best = Math.max(best, n); n = 0; } else n += words(text(b)); }); return Math.max(best, n); };
  const longP = blocks.filter(b => b.t === 'p' && words(b.md) > 150).length;
  const lastCheck = checks.at(-1) ?? -1;
  const afterLast = blocks.slice(lastCheck + 1).reduce((n, b) => n + words(text(b)), 0);
  const issues = [];
  if (total > 600 && heads.length === 0) issues.push('sin encabezados');
  else if (total > 1500 && heads.length < 4) issues.push('pocos encabezados');
  if (heads.length && run(heads) > 900) issues.push('tramo largo sin encabezado');
  if (total > 600 && checks.length === 0) issues.push('sin checkpoints');
  if (checks.length && run(checks) > 1200) issues.push('tramo largo sin checkpoint');
  if (longP) issues.push(`${longP} párrafos de más de 150 palabras`);
  if (!mod.objectives?.length) issues.push('sin objetivos');
  if (new Set(heads.map(i => blocks[i].text)).size !== heads.length) issues.push('encabezados repetidos');
  if (mod.quiz.length === 0 && track.id !== 'secplus' ? !/^s6|^sp6/.test(mod.id) : false) issues.push('sin quiz');
  // Declared minutes against a reading estimate (200 words a minute, one minute a checkpoint).
  const est = Math.round(total / 200 + checks.length);
  if (mod.minutes && (est > mod.minutes * 1.6 || est < mod.minutes * 0.4)) issues.push(`duración declarada ${mod.minutes} min, estimada ${est}`);
  rows.push({ track: track.id, id: mod.id, words: total, headings: heads.length, checks: checks.length,
    maxHeadingRun: run(heads), maxCheckRun: run(checks), afterLastCheck: afterLast, minutes: mod.minutes, est, quiz: mod.quiz.length, issues });
}
if (process.argv[2]) writeFileSync(process.argv[2], JSON.stringify(rows, null, 1));
const tally = {};
for (const r of rows) for (const i of r.issues) { const k = i.replace(/\d+/g, 'N'); (tally[k] ??= []).push(r.id); }
console.log(rows.length, 'lecciones;', rows.filter(r => r.issues.length === 0).length, 'sin observaciones');
for (const [k, ids] of Object.entries(tally).sort((a, b) => b[1].length - a[1].length)) console.log(String(ids.length).padStart(3), k, '·', ids.join(' '));
