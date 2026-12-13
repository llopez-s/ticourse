import { readFile, writeFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { build } from 'esbuild';

const root = fileURLToPath(new URL('../', import.meta.url));
const readme = new URL('../README.md', import.meta.url);
const { outputFiles } = await build({
  absWorkingDir: root,
  entryPoints: ['src/data/tracks.ts'],
  bundle: true,
  platform: 'node',
  format: 'esm',
  write: false,
});
const { TRACKS } = await import('data:text/javascript;base64,' + Buffer.from(outputFiles[0].text).toString('base64'));

function count(track, isIncluded = () => true) {
  const modules = track.modules.filter((item) => isIncluded(item.sectionId));
  const checks = modules.flatMap((item) => item.blocks.filter((block) => block.t === 'check'));
  return [
    modules.length,
    modules.reduce((total, item) => total + item.quiz.length, 0),
    checks.filter((check) => !check.q.optional).length,
    checks.filter((check) => check.q.optional).length,
    track.labs.filter((item) => isIncluded(item.sectionId)).length,
    track.flashcards.filter((item) => isIncluded(item.sectionId)).length,
    track.glossary.filter((item) => isIncluded(item.sectionId)).length,
    track.sections.filter((item) => item.boss && isIncluded(item.id)).length,
    track.placement.filter((item) => isIncluded(item.sectionId)).reduce((total, item) => total + item.questions.length, 0),
    track.supuestos.length,
  ];
}

const labels = [
  'Lecciones', 'Preguntas de quiz', 'Checkpoints obligatorios', 'Checkpoints opcionales',
  'Laboratorios', 'Flashcards', 'Entradas de glosario', 'Jefes', 'Preguntas de nivel', 'Supuestos prácticos',
];
const counts = [
  count(TRACKS.gcti),
  count(TRACKS.secplus, (section) => section !== 'sp7'),
  count(TRACKS.secplus, (section) => section === 'sp7'),
  count(TRACKS.opo),
];
const start = '<!-- course-statistics:start -->';
const end = '<!-- course-statistics:end -->';
const table = [
  start, '',
  '| | CTI · GCTI | Security+ (SY0-701) | Security+ (SY0-801) · ampliación | Redes y ENS |',
  '|---|---:|---:|---:|---:|',
  ...labels.map((label, index) => '| ' + [label, ...counts.map((items) => items[index])].join(' | ') + ' |'),
  '', end,
];

const current = await readFile(readme, 'utf8');
const section = /<!-- course-statistics:start -->[\s\S]*?<!-- course-statistics:end -->/;
if (!section.test(current)) throw new Error('No se encontró el bloque de cifras en README.md.');
const next = current.replace(section, table.join(current.includes('\r\n') ? '\r\n' : '\n'));
if (process.argv.includes('--write')) {
  if (current !== next) await writeFile(readme, next);
  console.log(table.slice(2, -2).join('\n'));
} else if (current !== next) {
  throw new Error('Las cifras del README han cambiado. Ejecuta node scripts/course-statistics.mjs --write.');
}
