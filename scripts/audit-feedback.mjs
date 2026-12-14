// Run against npm run build output. Never imports the user's progress.
import { build } from 'esbuild';
import { readdirSync } from 'node:fs';
import { resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
const dir = resolve(process.argv[2] || 'dist', 'assets');
const files = readdirSync(dir);
const sections = {};
const published = {
  lessons: files.flatMap(file => /^lesson-(\D+\d+m\d+)-/.exec(file)?.[1] ?? []),
  quizzes: [],
};
const errors = [], flags = [], texts = new Map();
const normalize = s => s.normalize('NFKC').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
const generic = /does not meet the specific requirement/i;
// Same detector as src/data/positionRefs.test.ts, which also covers checkpoints, reserved banks,
// placement blocks and the Security+ forms that never reach a quiz chunk.
const bundle = async file => {
  const { outputFiles } = await build({
    entryPoints: [fileURLToPath(new URL(file, import.meta.url))],
    platform: 'node', format: 'cjs', bundle: true, write: false,
  });
  const compiled = { exports: {} };
  new Function('module', outputFiles[0].text)(compiled);
  return compiled.exports;
};
const { positionRefs } = await bundle('../src/data/positionRefs.ts');
const seen = new Set();
const buckets = new Map();
for (const file of files.sort()) {
  const match = /^quiz-((\D+\d+)m\d+)-/.exec(file);
  if (!match) continue;
  const [,lesson,section] = match;
  const {default: bank} = await import(pathToFileURL(resolve(dir,file)));
  published.quizzes.push({lesson, questions:bank});
  const stat = sections[section] ??= { questions:0, feedback:0, generic:0, positions:[] };
  for (const q of bank) {
    const report = (list, issue) => list.push({lesson,id:q.id,issue});
    stat.questions++;
    if (seen.has(q.id)) report(errors,'duplicate id');
    seen.add(q.id);
    if (!q.id.startsWith(lesson+'q')) report(flags,'nonstandard lesson link');
    if (!q.choices[q.answer]?.trim()) report(errors,'missing answer');
    const choices = q.choices.map(normalize);
    if (new Set(q.choices.map(s=>s.trim())).size !== choices.length) report(errors,'duplicate choices');
    else if (new Set(choices).size !== choices.length) report(flags,'similar choices');
    const lengths = choices.map(s=>s.length);
    if (Math.max(...lengths)>Math.max(30,3*Math.min(...lengths))) report(flags,'length imbalance');
    stat.positions[q.answer] = (stat.positions[q.answer] || 0)+1;
    if (q.choiceExplanations) {
      stat.feedback++;
      if (q.choiceExplanations.length !== choices.length) report(errors,'incomplete feedback');
      if (q.choiceExplanations.some(s=>generic.test(s))) stat.generic++;
    }
    for (const s of [q.explain,...(q.choiceExplanations || [])]) {
      if (!s?.trim()) {report(errors,'empty explanation'); continue;}
      if (positionRefs(s).length) report(flags,'position');
      const t=normalize(s);
      if (choices.includes(t) || generic.test(s)) report(flags,'possible circularity');
      if (texts.has(t)) {report(flags,'duplicate of '+texts.get(t));continue;}
      texts.set(t,q.id);
      const words=t.split(' ');
      if (words.length<10) continue;
      const grams = new Set(words.slice(2).map((_,i)=>words.slice(i,i+3).join(' ')));
      const candidates = new Map();
      for (const g of grams) {
        const bucket = buckets.get(g) || [];
        for (const item of bucket) candidates.set(item,(candidates.get(item)||0)+1);
      }
      for (const [item,count] of candidates) {
        if (count/(grams.size+item.size-count) >= .78) {report(flags,'near duplicate of '+item.id);break;}
      }
      const item = {id:q.id,size:grams.size};
      for (const g of grams) {
        if (!buckets.has(g)) buckets.set(g,[]);
        buckets.get(g).push(item);
      }
    }
  }
}
// Build the checker in memory only. Its source catalog never reaches the app.
const compiled = { exports: await bundle('../src/data/feedbackReferences.ts') };
const references = compiled.exports.checkReferences(published);
errors.push(...references.errors);
flags.push(...references.flags);
for (const [section,s] of Object.entries(sections)) {
  if (s.questions>=20 && Math.max(...s.positions.filter(Boolean))>s.questions*.55) flags.push({section,issue:'answer distribution'});
}
console.log(JSON.stringify({sections,errors,flags},null,2));
if (errors.length) process.exitCode=1;
