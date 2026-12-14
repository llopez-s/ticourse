// Counts, from the quizzes as shown: questions without per-option explanations, objectives or a review heading.
// Usage: node scripts/review-worklist.mjs <out.json>  (also writes <dir>/lessons/<lessonId>.json for content work)
import { build } from 'esbuild';
import { writeFileSync } from 'node:fs';
const { outputFiles } = await build({ entryPoints: ['src/data/tracks.ts'], platform: 'node', format: 'cjs', bundle: true, write: false, loader: { '.json': 'json' } });
const m = { exports: {} }; new Function('module', 'require', outputFiles[0].text)(m, () => ({}));
const { TRACKS } = m.exports; const out = {};
for (const t of Object.values(TRACKS)) {
  const o = out[t.id] = { q: 0, noWhy: [], generic: [], noObj: [], target: 0, noTarget: [], lessons: t.modules.length };
  for (const mod of t.modules) for (const q of mod.quiz) {
    o.q++;
    if (!q.choiceExplanations) o.noWhy.push(q.id);
    else if (q.choiceExplanations.some(s => /does not meet the specific requirement/.test(s))) o.generic.push(q.id);
    if (!q.objectiveIds?.length) o.noObj.push(q.id);
    if (q.reviewTarget) o.target++; else o.noTarget.push(q.id);
  }
}
writeFileSync(process.argv[2], JSON.stringify(out));
for (const [k, o] of Object.entries(out)) console.log(k, o.lessons, 'lessons', o.q, 'q; noWhy', o.noWhy.length, 'generic', o.generic.length, 'noObj', o.noObj.length, 'target', o.target);
console.log('gcti noWhy', out.gcti.noWhy.join(' ')); console.log('opo noWhy', out.opo.noWhy.join(' ')); console.log('generic', out.secplus.generic.join(' '));
const by = {}; for (const id of out.gcti.noObj) { const l = id.replace(/q\d+$/, ''); by[l] = (by[l] || 0) + 1; } console.log('gcti noObj by lesson', JSON.stringify(by));
// headings + displayed questions per lesson, for the content agents
import { mkdirSync } from 'node:fs'; import { dirname } from 'node:path';
const dir = dirname(process.argv[2]) + '/lessons'; mkdirSync(dir, { recursive: true });
for (const t of Object.values(TRACKS)) for (const mod of t.modules) {
  const heads = mod.blocks.map((b, i) => b.t === 'h' ? `${i}\t${b.text}` : null).filter(Boolean);
  const qs = mod.quiz.map(q => ({ id: q.id, prompt: q.prompt, choices: q.choices, answer: q.answer, explain: q.explain, objectiveIds: q.objectiveIds, reviewTarget: q.reviewTarget, hasWhy: !!q.choiceExplanations && !q.choiceExplanations.some(s => /does not meet the specific requirement/.test(s)) }));
  writeFileSync(`${dir}/${mod.id}.json`, JSON.stringify({ id: mod.id, title: mod.title, objectives: mod.objectives, headings: heads, quiz: qs }, null, 1));
}
