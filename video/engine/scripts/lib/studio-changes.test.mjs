import test from 'node:test';
import { correctionsReport } from './studio-report.mjs';
import { strict as assert } from 'node:assert';
import { correction, checkCorrection, proof } from './studio-changes.mjs';
import { resolve } from 'node:path';

const original = {
  source: 'a',
  design: '1',
  models: { red: 'hash' },
  frames: 100,
  wav: { t1: 'a', t2: 'b' },
  clips: { s1: 'u', s2: 'v' },
  owner: { t1: 's1', t2: 's2' },
  video: 'v',
  audio: 'a',
  captions: 'text',
  stems: { Voz: '1', Musica: '2', Efectos: '3', Mezcla: '4' },
};
const diff = (type, id, variant) =>
  checkCorrection(original, { ...original, design: '2', created: [], ...variant }, { type, id });

test('solo los cambios ligados a una toma o escena admiten identificador', () => {
  assert.deepEqual(correction('voz:t1=diseno alternativo.json'), {
    type: 'voz',
    id: 't1',
    file: resolve('diseno alternativo.json'),
  });
  assert.equal(correction('subtitulos=C:/local/a=b.json').file, resolve('C:/local/a=b.json'));
  for (const spec of ['rotulo=xx', 'voz:=xx', 'voz:../t1=xx', 'subtitulos:t1=x', 'musica=x\nxx', 'musica=', 'mezcla=x'])
    assert.throws(() => correction(spec));
});

test('un cambio de texto conserva las dos pistas y no renderiza ni sintetiza', () => {
  const edited = { captions: 'nueva división' };
  assert.equal(diff('subtitulos', undefined, edited).audio, false);
  for (const extra of [
    { video: 'otra' },
    { audio: 'otra' },
    { frames: 99 },
    { created: ['previo-lift'] },
    { created: ['detalle-lift-0004'] },
    { created: ['video-s1'] },
    { created: ['asr-t1'] },
    { created: ['modelo-red'] },
    { models: {} },
    { source: 'otro' },
    { design: '1' },
    { wav: { t1: 'a' } },
  ])
    assert.throws(() => diff('subtitulos', undefined, { ...edited, ...extra }));
});
test('un rótulo afecta a una escena, incluso si se regenerase un clip idéntico en otra', () => {
  const edited = { video: 'otro', clips: { s1: 'new', s2: 'v' }, created: ['previa-s1', 'video-s1'] };
  assert.deepEqual(diff('rotulo', 's1', edited).pictures, ['s1']);
  assert.throws(() => diff('rotulo', 's2', edited));
  assert.throws(() => diff('rotulo', 's1', { ...edited, created: ['previa-s2'] }));
});
test('música, efectos, voz y mezcla se identifican por separado', () => {
  const edited = { audio: 'otro', stems: { ...original.stems, Musica: 'u', Mezcla: 'v' } };
  assert.deepEqual(diff('musica', null, edited).stems, ['Mezcla', 'Musica']);
  assert.throws(() => diff('musica', null, { ...edited, stems: { ...edited.stems, Efectos: 'c' } }));
});
test('la duración puede cambiar al corregir una sola toma', () => {
  const edited = {
    frames: 106,
    video: 'otro',
    clips: { s1: 'new', s2: 'v' },
    audio: 'otro',
    captions: 'new',
    wav: { t1: 'nueva', t2: 'b' },
    stems: { ...original.stems, Voz: 'u', Mezcla: 'v' },
    created: ['voz-t1', 'codigo-t1', 'asr-t1', 'video-s1'],
  };
  assert.deepEqual(diff('voz', 't1', edited).voices, ['t1']);
  assert.throws(() => diff('voz', 't2', edited));
  assert.throws(() => diff('voz', 't1', { ...edited, created: ['codigo-t2'] }));
  assert.throws(() => diff('voz', 't1', { ...edited, clips: { s1: 'new', s2: 'other' } }));
});

test('un resultado anterior de control se conserva solo si la ejecución actual lo verificó en la caché', () => {
  const existing = { technical: 'verificado', run: 'primera' };
  const hit = [{ task: 'revision', cached: true }];
  const cold = [{ task: 'revision', cached: false }];
  assert.deepEqual(proof(existing, 'actual', hit), { proofRun: 'primera', proofReused: true });
  assert.deepEqual(proof(existing, 'primera', cold), { proofRun: 'primera', proofReused: false });
  assert.throws(() => proof(existing, 'actual', cold));
  assert.throws(() => proof(existing, 'actual', []));
  assert.throws(() => proof({ ...existing, technical: 'pendiente' }, 'actual', hit));
});

function editSample(id, seconds, restart = false) {
  const before = { ...original, created: [] };
  const after = { ...original, design: 'nueva', captions: 'subtítulos', created: ['master'] };
  function result(sample, netSeconds, hot) {
    return {
      design: sample.design,
      source: sample.source,
      wav: sample.wav,
      frames: sample.frames,
      models: sample.models,
      master: sample.captions,
      netSeconds,
      warm: hot,
      built: hot ? 0 : 1,
      reused: 5,
      peakMiB: 30,
    };
  }
  const sample = restart ? after : before;
  const cold = result(sample, restart ? seconds : 200, false);
  const warm = result(sample, 5, true);
  const trial = { id, phase: 'producir', runs: [cold, warm], snapshot: sample };
  if (!restart)
    trial.changes = [
      {
        type: 'subtitulos',
        initial: warm,
        restore: warm,
        edit: result(after, seconds, false),
        before,
        after,
        difference: checkCorrection(before, after, { type: 'subtitulos' }),
      },
    ];
  return trial;
}

test('la mejora exige resultados corregidos idénticos y ensayos independientes en ambos lados', () => {
  const a = editSample('ed1', 8),
    b = editSample('ed2', 12);
  const first = editSample('completo1', 90, true),
    second = editSample('completo2', 110, true);
  const pair = [first, second];
  assert.match(correctionsReport([a, b], pair), /10,00 \| 100,00 \| 10,00×/);
  assert.throws(() => correctionsReport([a, b], [first, first]), /independiente/);
  assert.doesNotMatch(correctionsReport([a, b], [first]), /×/);
  a.changes.push(a.changes[0]);
  assert.doesNotMatch(correctionsReport([a], pair), /×/);
  assert.match(correctionsReport([a, b], pair), /10,00×/);
  for (const key of ['video', 'audio', 'captions', 'stems']) {
    const wrong = structuredClone(second);
    wrong.snapshot[key] = 'alterado';
    const report = correctionsReport([a, b], [first, wrong]);
    assert.doesNotMatch(report, /×/);
    assert.match(report, /sin pareja equivalente · completo2/);
  }
  const hot = editSample('ahorrado', 2);
  hot.changes[0].edit.built = 0;
  hot.changes[0].after.created = [];
  assert.doesNotMatch(correctionsReport([b, hot], pair), /×/);
  b.changes[0].restore.master = 'falta';
  assert.throws(() => correctionsReport([b], pair), /incoherente/);
});
