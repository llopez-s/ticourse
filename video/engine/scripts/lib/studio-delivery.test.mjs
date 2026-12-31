import test from 'node:test';
import assert from 'node:assert/strict';
import { insertVideo, producedEntry, publicTranscript, readSheet, refreshSheet, sha256, uploadProblems, uploadSheet } from './studio-delivery.mjs';

const chapters = [
  { title: 'Uno', start: 0 },
  { title: 'Dos', start: 19.9 },
  { title: 'Tres', start: 61 },
];
const limits = { titleMax: 100, tagsMax: 500, tagsLength: (t) => t.join(',').length };
const draft = uploadSheet({
  title: 'Un vídeo',
  youtubeTitle: 'Un vídeo | Oposiciones TIC',
  chapters,
  questions: 4,
  music: 'Go On Going - Stayloose.mp3',
  notice: 'Simulación educativa',
  hashtags: '#Redes',
  tags: ['redes', 'VPN'],
  playlist: 'Redes y ENS',
  voice: 'Locutor',
});

test('la ficha de subida nace del episodio y no se puede enviar sin el resumen', () => {
  assert.match(draft, /Hay cuatro preguntas tipo test\. Pausa el vídeo para resolverlas/);
  assert.match(draft, /Capítulos\n00:00 Uno\n00:19 Dos\n01:01 Tres\n\n/);
  assert.match(draft, /Música «Go On Going», de Stayloose\./);
  assert.match(draft, /\nLocución sintética en español de España con la voz Locutor, creada/);
  assert.deepEqual(uploadProblems(readSheet(draft), chapters, 90, limits), ['queda texto pendiente de escribir']);
  const ready = refreshSheet(draft.replace(/PENDIENTE: el caso[^\n]*/, 'Llega un aviso.'), chapters, ' (SHA)');
  assert.deepEqual(uploadProblems(readSheet(ready), chapters, 90, limits), []);
  assert.match(ready, /\n- Vídeo \(SHA\)\n/);
  // A person's text survives a second preparation with other chapters.
  const moved = refreshSheet(ready, [{ title: 'Uno', start: 0 }, { title: 'Dos', start: 25 }, chapters[2]], ' (OTRA)');
  assert.match(moved, /Llega un aviso\.[\s\S]*00:25 Dos/);
  assert.match(uploadProblems(readSheet(ready), [chapters[0], { title: 'Dos', start: 25 }, chapters[2]], 90, limits)[0], /--preparar/);
});
test('los límites salen todos a la vez', () => {
  const meta = { title: 'x'.repeat(101), description: 'mira https://a.es <b>', tags: ['y'.repeat(501)] };
  const found = uploadProblems(meta, [chapters[0], { title: 'Corto', start: 5 }, chapters[2]], 90, limits).join('\n');
  for (const text of ['título', 'enlace', 'no admite', 'etiquetas', 'capítulos no son', 'menos de 10 s: Uno']) assert.ok(found.includes(text), text);
});
test('la transcripción pública separa las opciones y comprueba cuántas preguntas trae', () => {
  const raw = 'T\r\nAlertópolis\r\n\r\nHola.\r\n¿Qué eliges?\r\nA. Una\r\nB. Dos\r\nC. Tres\r\nD. Cuatro\r\nEs la B.\r\n';
  const options = { title: 'T', context: 'Redes · Bloque', notice: 'Ficticio', questions: 1, voice: 'Norte' };
  const out = publicTranscript(raw, options);
  assert.match(out, /^T\nAlertópolis · Redes · Bloque\nFicticio\nLocución sintética[^\n]* la voz Norte,[^\n]*\n\nHola\./);
  assert.match(out, /¿Qué eliges\?\n\n {2}A\. Una\n {2}B\. Dos\n {2}C\. Tres\n {2}D\. Cuatro\n\nEs la B\./);
  assert.throws(() => publicTranscript(raw, { ...options, questions: 2 }), /1 preguntas y el guion 2/);
});

const lesson = (blocks, id = 'op2m3') => `import type { Module } from '../../lib/types';

export const M: Module = {
  id: '${id}',
  sectionId: 'op2',
  blocks: [
${blocks}  ],
  quiz: [
  ],
};
`;
const heading = "    { t: 'h', text: 'Hola' },\n";
const older = "    {\n      t: 'video',\n      title: 'Segunda',\n      transcript: 'videos/dos-transcript.txt',\n    },\n";
const video = { lesson: 'op2m3', slug: 'uno', title: "L'hora", youtube: 'abc', first: true, helper: '../security/chapter-links' };
test('el vídeo entra al final de su lección, y una primera parte antes que la segunda', () => {
  const plain = insertVideo(lesson(heading), video);
  assert.match(plain, /types';\nimport \{ chapterLinks \} from '\.\.\/security\/chapter-links';\n/);
  assert.match(plain, /Hola' \},\n {4}\{\n {6}t: 'video',\n {6}title: 'L\\'hora',[\s\S]*chapterLinks\('uno', 'op2m3'\),\n {2}\],\n {2}quiz/);
  const both = lesson(heading + older);
  const order = (text) => [text.indexOf('videos/uno-transcript'), text.indexOf('videos/dos-transcript')];
  const [a, b] = order(insertVideo(both, video));
  assert.ok(a < b);
  const [c, d] = order(insertVideo(both, { ...video, first: false }));
  assert.ok(c > d);
  assert.equal(insertVideo(plain, { ...video, slug: 'tres' }).match(/import \{ chapterLinks/g).length, 1);
  assert.throws(() => insertVideo(plain, video), /ya tiene/);
  assert.throws(() => insertVideo(lesson(heading, 'op9m9'), video), /No encuentro/);
});
test('en un archivo con varias lecciones solo cambia la pedida', () => {
  const nested = (id) => `  {\n    id: '${id}',\n    sectionId: 's1',\n    blocks: [\n      { t: 'p', md: '${id}' },\n    ],\n    quiz: [],\n  },\n`;
  const source = `import a from 'a';\nexport const S = [\n${nested('s1m1')}${nested('s1m2')}${nested('s1m3')}];\n`;
  const out = insertVideo(source, { ...video, lesson: 's1m2' });
  assert.ok(out.indexOf('videos/uno-poster') > out.indexOf("md: 's1m2'") && out.indexOf('videos/uno-poster') < out.indexOf("id: 's1m3'"));
  assert.match(out, /\n {6}chapterLinks\('uno', 's1m2'\),\n {4}\],/);
});
test('el registro guarda las huellas de lo que se publica', () => {
  const control = { media: { seconds: 475.2, chapters, timelineHash: 't', audioSourceHash: 'a', renderedHash: 'r' } };
  const entry = producedEntry({ slug: 'uno', track: 'opo', lesson: 'op2m3', title: 'T', youtube: 'abc', control, day: '2026-12-29', assets: { 'videos/uno-captions.vtt': Buffer.from('x') } });
  assert.equal(entry.durationSeconds, 476);
  assert.deepEqual(entry.chapters.map((c) => c.start), [0, 19, 61]);
  assert.equal(entry.production.assets['videos/uno-captions.vtt'], sha256('x'));
});
