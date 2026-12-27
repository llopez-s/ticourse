// Write the same files that the student can download in each lesson.
// Usage: node scripts/export-actic-materials.mjs <new-directory>
import { strict as assert } from 'node:assert';
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { basename, join, resolve } from 'node:path';
import { readActic } from './lib/actic-inventory.mjs';

const target = process.argv[2];
if (!target) throw new Error('Indica una carpeta nova per a les pràctiques.');
const root = resolve(target);
const data = await readActic();
const { MISSIONS, materials, worksheet, resourceUrl } = data;
const prepared = [];
const index = [
  'Alertópolis    ACTIC avançat    Pràctiques de nivell 3',
  '',
  'Cada carpeta correspon a una missió. Obre primer el fitxer que comença per guia-.',
  'Treballa amb una còpia i comprova les dues variants abans de consultar la solució.',
  'Les dades són fictícies. No hi afegeixis dades personals.',
  'Pots fer tot el curs al navegador. Aquests fitxers són per practicar pel teu compte.',
  '',
  'Als CSV, tria UTF-8 i el punt i coma com a separador. Conserva els codis com a text.',
  'Al llibre de la missió 1.3, edita els camps grocs i comprova els dos mesos.',
  'Els fitxers TXT, MD i SCAD es poden llegir en un editor de text. Els SVG es poden obrir al navegador.',
  '',
];
for (const m of MISSIONS) {
  const d = materials[m.code];
  const files = [];
  index.push(m.code + '    ' + m.title + '    ' + m.minutes + ' min de missió');
  for (const resource of [worksheet(m), ...d.files]) {
    const { name, body } = resource;
    assert.equal(basename(name), name);
    assert.match(name, /^[a-z0-9-]+\.(?:csv|xlsx|txt|svg|md|scad)$/);
    if (body === undefined) assert.equal(name, 'reserves.xlsx');
    const contents =
      body === undefined
        ? await readFile(new URL('../public/actic/reserves.xlsx', import.meta.url))
        : Buffer.from(decodeURIComponent(resourceUrl(resource, '/').split(',')[1]), 'utf8');
    assert.ok(contents.length);
    assert.ok(!files.some((f) => f.name === name));
    files.push({ name, contents });
  }
  prepared.push({ dir: m.code, files });
}
const fileCount = prepared.reduce((n, m) => n + m.files.length - 1, 0);
assert.deepEqual([prepared.length, fileCount], [19, 41]);
await mkdir(root); // Require a new destination. Never overwrite work done on the files.
await writeFile(join(root, 'Llegeix-me.txt'), index.join('\r\n') + '\r\n', { flag: 'wx' });
for (const m of prepared) {
  const folder = join(root, m.dir);
  await mkdir(folder);
  for (const { name, contents } of m.files) {
    const path = join(folder, name);
    await writeFile(path, contents, { flag: 'wx' });
    assert.ok((await readFile(path)).equals(contents));
  }
}
if (process.argv[3] === '--programa') {
  // The printable workbook uses only the student-facing briefs and objectives.
  // Never send practice solutions or the timed bank to the PDF renderer.
  const { DISTRICTS, CHALLENGES, labs, allocation, WEEKS, SYLLABUS } = data;
  process.stdout.write(
    JSON.stringify({
      districts: DISTRICTS.map((d) => {
        const { brief, materials, twist, checks } = CHALLENGES[d.id];
        return { ...d, challengeInfo: { brief, materials, twist, checks } };
      }),
      missions: MISSIONS.map((m) => ({
        ...m,
        timing: allocation(m.id, m.minutes),
        challenge: labs[m.code].objective,
        files: materials[m.code].files.map((f) => f.name),
      })),
      weeks: WEEKS,
      syllabus: SYLLABUS,
    }),
  );
} else {
  console.log(prepared.length + ' guies i ' + fileCount + ' fitxers comprovats.');
}
