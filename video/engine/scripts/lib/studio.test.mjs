import test from 'node:test';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import {
  checkDestination,
  inventoryStatus,
  partialDestination,
  plan,
  preflight,
  protectedSnapshots,
  safe,
  selectSources,
} from './studio.mjs';
import { VOICES } from './studio-voice.mjs';

function tmp(t) {
  const root = mkdtempSync(join(tmpdir(), 'estudio-prueba-'));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  return root;
}

function production(track = 'opo') {
  const segment = { id: 's1-a', scene: 's1', text: '{marca}Una frase corta.' };
  const manifest = { slug: 'prueba', output: 'prueba', track };
  const design = { version: 1, slug: manifest.slug, pilot: [segment.id], scenes: {} };
  const storyboard = { title: 'Un reloj', scenes: [{ id: 's1', title: 'El inicio', requiredCues: ['marca'] }] };
  const parsed = {
    display: 'Una frase corta.',
    spoken: 'Una frase corta.',
    directions: [],
    displayTokens: [],
    cues: [{ id: 'marca', displayIndex: 0 }],
  };
  return {
    manifest,
    design,
    scope: 'piloto',
    sources: { storyboard, narration: { segments: [segment] }, lexicon: {} },
    script: { segments: [{ id: segment.id, parsed, pauseMs: 200 }], warnings: [] },
  };
}

const inventory = (status) =>
  'export const VIDEO_INVENTORY: Row[] = ' + JSON.stringify([{ id: 'prueba', status }]) + ';\n';

function checkout(t) {
  const root = tmp(t);
  const episode = join(root, 'video/prueba');
  mkdirSync(episode, { recursive: true });
  mkdirSync(join(root, 'src/data/security'), { recursive: true });
  writeFileSync(join(root, 'src/data/security/video-inventory.ts'), inventory('scripted'));
  let origin = 'scripted',
    branch = '',
    ignored = true;
  const probe = (cmd) =>
    ({
      'rev-parse': 'abc',
      'for-each-ref': branch,
      show: inventory(origin),
      worktree: 'worktree ' + root + '\0\0',
      'check-ignore': ignored ? 'probe.wav' : '',
    })[cmd];
  return {
    root,
    episode,
    attempt: (extra) =>
      preflight(root, 'prueba', { probe, batch: (_, refs) => refs.map((r) => r + ' missing').join('\n'), ...extra }),
    mark: (state) => {
      origin = state;
    },
    branch: (ref) => {
      branch = ref;
    },
    expose: () => {
      ignored = false;
    },
  };
}

test('a writable production must be pending locally and on the remote snapshot', (t) => {
  const env = checkout(t);
  assert.deepEqual(env.attempt(), { upstream: 'abc', trees: 1, refs: 0 });
  for (const status of ['recorded', 'published', 'integrated', 'approved', 'other']) {
    env.mark(status);
    assert.throws(env.attempt, /protegida/);
  }
  env.mark('scripted');
  env.branch('origin/grabacion-prueba');
  assert.throws(env.attempt, /protegida/);
  assert.equal(inventoryStatus(inventory('scripted'), 'sin-ficha'), undefined);
  env.branch('');
  env.expose();
  assert.throws(env.attempt, /sin excluir/);
});

test('a listening copy in out does not count as a recording, and the refusal names the file', (t) => {
  const env = checkout(t);
  const out = join(env.episode, 'out');
  mkdirSync(out, { recursive: true });
  writeFileSync(join(out, 'escucha-narracion.mp3'), '');
  assert.equal(env.attempt().upstream, 'abc');
  for (const name of ['narracion.mp3', 'escucha-entrega.mp4', 'voz-escucha-1.wav']) {
    writeFileSync(join(out, name), '');
    assert.throws(env.attempt, (error) => /protegida/.test(error.message) && error.message.includes(name));
    rmSync(join(out, name));
  }
  mkdirSync(join(env.episode, 'recording'));
  writeFileSync(join(env.episode, 'recording/escucha-a.wav'), '');
  assert.throws(env.attempt, /protegida/);
});

test('an uploaded video can only be redone by naming it, with an intact copy and before it reaches main', (t) => {
  const env = checkout(t);
  const id = 'abcdefghi_1';
  const redo = () => env.attempt({ replacing: id });
  const data = join(env.root, 'src/data/security');
  const save = (video) =>
    writeFileSync(
      join(data, 'produced-videos.json'),
      JSON.stringify([
        { id: 'prueba', youtube: id, production: { renderedHash: createHash('sha256').update(video).digest('hex') } },
      ])
    );
  writeFileSync(join(data, 'video-inventory.ts'), inventory('integrated'));
  mkdirSync(join(env.episode, 'out'), { recursive: true });
  writeFileSync(join(env.episode, 'out/youtube-upload.json'), '{}');
  save('película');
  assert.throws(env.attempt, /protegida/);
  assert.throws(redo, /Guarda antes la entrega/);
  const copy = join(env.episode, 'out/estudio/anteriores', id, 'entrega');
  mkdirSync(copy, { recursive: true });
  writeFileSync(join(copy, 'prueba.mp4'), 'otra');
  assert.throws(redo, /no es el vídeo subido/);
  writeFileSync(join(copy, 'prueba.mp4'), 'película');
  assert.equal(redo().upstream, 'abc');
  assert.throws(env.attempt, /protegida/);
  assert.throws(() => env.attempt({ replacing: 'abcdefghi_2' }), /no es el vídeo registrado/);
  env.mark('integrated');
  assert.throws(redo, /origin\/main · integrated/);
  env.mark('scripted');
  writeFileSync(join(env.episode, 'voz.wav'), 'x');
  assert.throws(redo, /grabación/);
});

test('different refs can protect the same script even if no branch name mentions it', () => {
  const a = 'a'.repeat(40),
    b = 'b'.repeat(40);
  const refs = ['main', 'generic', 'duplicate', 'no-inventory'];
  const batch = (mode, lines) => {
    if (mode === '--batch-check') {
      assert.deepEqual(
        lines,
        refs.map((r) => r + ':inventory.ts')
      );
      return [a + ' blob 72', b + ' blob 70', b + ' blob 70', 'no-inventory:inventory.ts missing', ''].join('\n');
    }
    assert.equal(mode, '--batch');
    assert.deepEqual(lines, [a, b]);
    return [a + ' blob 72', inventory('scripted'), b + ' blob 70', inventory('finished'), ''].join('\n');
  };
  assert.deepEqual(protectedSnapshots(refs, 'inventory.ts', 'prueba', batch), ['generic · finished']);
  assert.deepEqual(protectedSnapshots(refs, 'inventory.ts', 'otro', batch), []);
  assert.throws(() => protectedSnapshots(refs, 'inventory.ts', 'prueba', () => ''), /inventarios/);
});

for (const name of [
  'tts/nueva.wav',
  'out/primero.blend',
  'out/estudio/piloto/approved',
  'out/estudio/aprobado',
  'locucion.wav',
  'out/rodaje.mkv',
  'voz.aiff',
  'out/estudio/episodio/aprobado',
]) {
  test('preserve existing material in ' + name, (t) => {
    const env = checkout(t);
    const file = join(env.episode, name);
    mkdirSync(join(file, '..'), { recursive: true });
    writeFileSync(file, 'original');
    assert.throws(env.attempt, /protegida/);
  });
}

test('partial renders keep the same cache and separate the delivery paths', (t) => {
  const root = tmp(t);
  const studio = join(root, 'video/prueba/out/estudio');
  const work = join(studio, 'piloto');
  assert.equal(partialDestination(work, {}), undefined);
  const folder = partialDestination(work, { scene: 'dos' });
  assert.equal(folder, join(work, 'parciales/escenas/dos'));
  assert.notEqual(folder, partialDestination(work, { take: 'dos' }));
  checkDestination(studio, folder);
  mkdirSync(join(work, 'entrega'), { recursive: true });
  writeFileSync(join(work, 'entrega/aprobado'), '');
  assert.throws(() => checkDestination(studio, work), /protegida/);
  assert.throws(() => checkDestination(studio, root), /pertenecer/);
  for (const id of ['../otro', 'x.mov', 'con', 'nul', 'x:y', 'lpt1', 'a\\b', '', undefined]) assert.ok(!safe(id));
  assert.throws(() => partialDestination(work, { scene: '../otro' }), /válida/);
});

for (const track of ['opo', 'gcti', 'secplus']) {
  test('same local plan and stable seed in pilot and full production for ' + track, () => {
    const req = production(track);
    const pilot = plan(req);
    const episode = plan({ ...req, scope: 'episodio' });
    assert.equal(pilot.release, false);
    assert.match(pilot.sourceHash, /^[a-f0-9]{64}$/);
    assert.deepEqual(pilot.scenes, episode.scenes);
    assert.equal(pilot.warnings.length, 1);
    req.design.takes = { 's1-a': { spoken: 'La frase corregida.', seed: 555 } };
    const [take] = plan(req).scenes[0].takes;
    assert.equal(take.spoken, 'La frase corregida.');
    assert.equal(take.display, 'Una frase corta.');
    assert.equal(take.seed, 555);
    assert.equal(plan(req).sourceHash, pilot.sourceHash);
    req.sources.lexicon = { MTTR: 'eme te te erre' };
    assert.notEqual(plan(req).sourceHash, pilot.sourceHash);
  });
}

test('plan acepta version 2 y la expone', () => {
  const req = production();
  assert.equal(plan(req).designVersion, 1);
  assert.equal(plan(req).autoSfx, true);
  const v2 = plan({ ...req, design: { ...req.design, version: 2 } });
  assert.equal(v2.designVersion, 2);
});

test('plan acepta version 3 y rechaza las que no existen', () => {
  const req = production();
  assert.equal(plan({ ...req, design: { ...req.design, version: 3 } }).designVersion, 3);
  assert.throws(
    () => plan({ ...req, design: { ...req.design, version: 4 } }),
    /El plan de planos no corresponde al guion/
  );
});

test('the wide compositions belong to version 3 and take shots and transitions', async () => {
  const { checkScene } = await import('./studio-plan.mjs');
  const display = 'uno dos tres cuatro cinco seis';
  const cues = [{ id: 'a', displayIndex: 0 }, { id: 'b', displayIndex: 3 }];
  const scene = (beats, version, exam) =>
    checkScene({ id: 's1', title: 'Hora', art: { model: 'sede', beats }, takes: [{ display, cues, exam }] }, version);
  const a = { at: 'a', big: 'Uno', layout: 'amplia', label: 'LA HORA', emphasis: [{ text: 'HORA', as: 'marca', word: 'dos' }] };
  const b = { at: 'b', big: 'Dos', layout: 'amplia', model: 'perimetro', transition: 'cortina' };
  assert.doesNotThrow(() => scene([a, b], 3));
  assert.doesNotThrow(() => scene([a, { ...b, layout: 'amplia-izquierda', transition: undefined }], 3));
  assert.throws(() => scene([{ ...a, emphasis: [] }, b], 2), /«amplia» exige la versión 3/);
  assert.throws(() => scene([a, { ...b, style: 'steps', rows: [['x', 'y']] }], 3), /Estilo solo en lateral/);
  assert.throws(() => scene([a, b], 3, { at: 'b', text: 'x', objective: 'y' }), /Tarjeta de examen solo en lateral/);
});

test('reject invalid production settings before allocating models', () => {
  const req = production();
  const invalid = [
    { version: 5 },
    { music: '../voz.mp3' },
    { mix: { profile: 'falso' } },
    { scenes: { otro: {} } },
    { pilot: ['falta'] },
    { pilot: [] },
    { takes: { 's1-a': { tempo: 1.3 } } },
    { scenes: { s1: { beats: [{ at: 'otra' }] } } },
    { takes: { 's1-a': { seed: -9 } } },
  ];
  for (const override of invalid) assert.throws(() => plan({ ...req, design: { ...req.design, ...override } }));
  assert.throws(() => plan({ ...req, take: 's2-a' }), /ausente/);
  assert.throws(() => plan({ ...req, scene: 's3' }), /ausente/);
  assert.throws(() => plan({ ...req, manifest: { ...req.manifest, output: '../../otro' } }));
  assert.throws(() => plan({ ...req, manifest: { ...req.manifest, track: 'sin-pista' } }));
});

test('pilot must preserve the order, resolution and distractor of each question', () => {
  const { storyboard, narration } = production().sources;
  narration.segments[0].question = { revealAt: 'ok', trapAt: 'trampa' };
  const ids = ['s1-a', 's1-b', 's1-c'];
  narration.segments.push(
    { id: ids[1], scene: 's1', text: '{ok}Sí.' },
    { id: ids[2], scene: 's1', text: '{trampa}Fin.' }
  );
  for (const bad of [ids.slice(0, 2), ids.toReversed(), [...ids, ids[0]]]) {
    assert.throws(() => selectSources(storyboard, narration, bad));
  }
  const picked = selectSources(storyboard, narration, ids);
  assert.equal(picked.narration.segments.length, 3);
  assert.deepEqual(picked.storyboard.scenes[0].requiredCues, ['marca']);
});

test('fallbacks follow the narration parser and honor the full five seconds', () => {
  const req = production();
  const row = req.script.segments[0];
  row.exam = { text: 'Una frase', objective: 'Tiempo', at: null, holdSec: 5 };
  assert.equal(plan(req).scenes[0].takes[0].exam.holdSec, 5);
  delete row.exam;
  row.question = { revealAt: 'marca', countdownMs: 4999 };
  assert.throws(() => plan(req), /pausa/);
  row.question.countdownMs = 5000;
  const q = plan(req).scenes[0].takes[0].question;
  assert.equal(q.trapAt, 'marca');
  assert.ok(q.tag);
});

test('validate costly mistakes without loading a synthesizer or rendering a frame', () => {
  const cfg = production();
  const valid = { at: 'marca', big: 'Un reloj', motion: 'connect', word: 'frase', actionCues: { 15: 'corta' } };
  const scene = (beat, opts = {}) => ({
    ...cfg,
    design: { ...cfg.design, scenes: { s1: { model: 'portal', ...opts, beats: [beat] } } },
  });
  assert.equal(plan(scene(valid)).scenes[0].art.beats.length, 1);
  for (const extra of [
    { word: 'inexistente' },
    { resultAt: 'antes' },
    { sync: { line: 'ausente' } },
    { sync: { otro: 'frase' } },
    { style: 'ninguno' },
    { style: 'formula' },
    { style: 'steps', rows: [['uno']] },
    { motion: 'up' },
    { actionCues: { 33: 'frase' } },
    { firstPose: 20 },
    { scale: 0 },
    { comparison: ['solo'] },
    { options: { width: -2 }, model: 'lift' },
    { model: 'portal', options: { units: 4 } },
    { model: 'balanceo', options: { units: 1 } },
    { model: 'balanceo', options: { units: 5 } },
  ])
    assert.throws(() => plan(scene({ ...valid, ...extra })));
  // The poses follow the order of the words, and an accent does not tell two words apart.
  assert.equal(plan(scene({ ...valid, actionCues: { 10: 'frase', 20: 'corta' } })).scenes[0].art.beats.length, 1);
  for (const actionCues of [{ 10: 'corta', 20: 'frase' }, { 10: 'frase', 20: 'fráse' }])
    assert.throws(() => plan(scene({ ...valid, actionCues })), /no se dice después de «(corta|frase)».*sin tildes/);
  // The load-balancing set takes from two to four servers.
  for (const units of [2, 3, 4]) assert.equal(plan(scene({ ...valid, model: 'balanceo', options: { units } })).scenes[0].art.beats.length, 1);
  for (const mix of [{ musicDb: 17 }, { musicEnergy: -0.2 }, { musicEnergy: 1.2 }, { fxGain: 0 }, { fxGain: '1' }]) {
    assert.throws(() => plan({ ...cfg, design: { ...cfg.design, mix } }));
  }
  function override(take) {
    return plan({ ...cfg, design: { ...cfg.design, takes: { 's1-a': take } } });
  }
  assert.equal(override({ captionBreaks: ['Una frase\ncorta.'], breath: [[0.45, 0.62, 8]] }).ids.length, 1);
  for (const take of [
    { captionBreaks: ['Una frase'] },
    { captionBreaks: ['Una\nfrase\ncorta.'] },
    { breath: [[-0.3, 1, 7]] },
    { breath: [[0.4, 0.8, 13]] },
    {
      breath: [
        [0.4, 0.8, 5],
        [0.6, 0.9, 6],
      ],
    },
  ]) {
    assert.throws(() => override(take));
  }
});

test('the emotion of a take is declared in the design and leaves neutral requests unchanged', async () => {
  const { directionSheet } = await import('./studio-plan.mjs');
  const req = production();
  const ask = (emocion, narrator) =>
    plan({ ...req, manifest: { ...req.manifest, narrator }, design: { ...req.design, takes: { 's1-a': { seed: 5, emocion } } } });
  const original = JSON.stringify(plan({ ...req, design: { ...req.design, takes: { 's1-a': { seed: 5 } } } }));
  assert.ok(!original.includes('emocion'));
  assert.equal(JSON.stringify(ask('neutra')), original);
  const listed = JSON.parse(readFileSync(new URL('../../studio/emociones.json', import.meta.url), 'utf8'));
  assert.deepEqual(Object.keys(listed), ['intriga', 'sorpresa', 'calidez', 'alegria', 'complicidad']);
  for (const name of Object.keys(listed)) {
    // Every emotion belongs to some voice, and a voice without its example says so before any model loads.
    const [narrator] = Object.keys(VOICES.voices).filter((k) => VOICES.voices[k].emotions.includes(name));
    const p = ask(name, narrator);
    assert.equal(p.scenes[0].takes[0].emocion, name);
    assert.equal(p.sourceHash, ask('neutra', narrator).sourceHash);
    assert.match(directionSheet(p), new RegExp('Emoción de la voz · ' + name));
  }
  assert.throws(() => ask('intriga', 'locutor'), /Locutor no tiene ejemplo de intriga · s1-a\. Tiene sorpresa, calidez, complicidad/);
  assert.throws(() => ask('complicidad', 'norte'), /Norte no tiene ejemplo de complicidad/);
  assert.doesNotMatch(directionSheet(ask('neutra')), /Emoción de la voz/);
  for (const bad of ['enfado', 'Intriga', 'toString', '', null, 3, ['intriga']])
    assert.throws(() => ask(bad), /Emoción desconocida · s1-a · .*sorpresa/);
});

test('only a take somebody has heard can overrule the accent check', () => {
  const req = production();
  const ask = (acento) => plan({ ...req, design: { ...req.design, takes: { 's1-a': { acento } } } });
  assert.equal(ask('escuchado').scenes[0].takes[0].acento, 'escuchado');
  assert.ok(!JSON.stringify(plan(req)).includes('acento'));
  for (const bad of ['', true, 'ok', null]) assert.throws(() => ask(bad), /solo admite «escuchado» · s1-a/);
});

test('direction sheet follows real script cues and keeps the spoken and display forms distinct', async () => {
  const { directionSheet } = await import('./studio-plan.mjs');
  const req = production();
  req.design.takes = { 's1-a': { spoken: 'Un ejemplo para Norte.' } };
  const p = plan(req);
  assert.ok(p.warnings.some((w) => w.includes('alternativa')));
  const text = directionSheet(p);
  assert.match(text, /alternativa con el guion · Una frase corta/);
  assert.match(text, /s1-a · pausa de 200 ms/);
  assert.match(text, /Lectura de la voz · Un ejemplo para Norte/);
  assert.match(text, /marca \| Una frase corta/);
  assert.match(text, /Falta dirigir/);
});

test('formulas with consistent units and literal percentages require correct arithmetic', () => {
  const req = production();
  const beat = {
    at: 'marca',
    style: 'formula',
    big: 'Porcentaje',
    detail: 'Fracción',
    top: '3 600 h',
    bottom: '3 600 h + 1 h',
    result: '99,97 %',
  };
  req.design.scenes.s1 = { beats: [beat] };
  assert.doesNotThrow(() => plan(req));
  beat.result = '99,95 %';
  assert.throws(() => plan(req), /Porcentaje/);
  beat.top = 'MTBF';
  beat.bottom = 'MTBF + MTTR';
  assert.doesNotThrow(() => plan(req));
  beat.top = '345';
  beat.bottom = '0';
  assert.throws(() => plan(req), /Porcentaje/);
});

test('check both fractions of an equivalent pair and do not accept a broken question board', () => {
  const req = production();
  const art = (req.design.scenes.s1 = { proposals: ['Subir', 'Bajar'], prompt: 'Dos opciones', ask: '¿Cuál?' });
  assert.throws(() => plan(req), /propuestas/);
  req.script.segments[0].question = { revealAt: 'marca', countdownMs: 5000 };
  art.after = {
    top: '4 000 / 4 002',
    bottom: '2 000 / 2 001',
    equalPercent: true,
    result: '99,95 %',
    note: 'Misma proporción',
  };
  assert.doesNotThrow(() => plan(req));
  art.after.bottom = '2 000 / 2 002';
  assert.throws(() => plan(req), /Porcentaje/);
  delete art.after.note;
  assert.throws(() => plan(req), /Resolución/);
  art.proposals.pop();
  assert.throws(() => plan(req), /propuestas/);
});

test('a version 2 design may draw a diagram and use the new beat fields; Python checks them in detail', () => {
  const req = production();
  const said = req.script.segments[0].parsed;
  said.display = said.spoken = 'Una frase corta y otra frase corta.';
  said.cues.push({ id: 'luego', displayIndex: 3 });
  const diagram = {
    at: 'marca',
    big: 'Cuatro marcas',
    style: 'diagram',
    layout: 'diagrama',
    arrange: 'extremos',
    nodes: [
      { id: 'a', label: 'Cliente', color: 'cyan', word: 'frase' },
      { id: 'b', label: 'Servidor', color: 'amber', word: 'corta' },
    ],
    edges: [{ from: 'a', to: 'b', word: 'corta' }],
    marks: [{ edge: 0, text: 'T1', word: 'corta', side: 'top' }],
    travel: [{ icon: 'packet', path: [{ node: 'a' }, { node: 'b' }], from: 'frase', to: 'corta' }],
  };
  const moving = {
    at: 'luego',
    big: 'Una planta',
    layout: 'protagonista',
    keys: [[0, 1, 1, 1, 1]],
    move: { to: 'lateral' },
    pins: [{ anchor: 'CPD', text: 'CPD', word: 'frase' }],
    rings: [{ anchor: 'CPD', word: 'corta' }],
    still: true,
    stillWhy: 'Se lee',
    second: { pose: 2, label: 'Después' },
    focus: 'CPD',
    sfx: false,
  };
  req.design.scenes.s1 = { beats: [diagram, moving] };
  assert.throws(() => plan(req), /estilo no es válido/); // version 1 knows no diagram
  req.design.version = 2;
  assert.doesNotThrow(() => plan(req));
  const only = (beat) => plan({ ...req, design: { ...req.design, scenes: { s1: { beats: [beat] } } } });
  assert.throws(() => only({ ...diagram, layout: 'lateral' }), /diagrama/);
  const { big, ...nameless } = diagram;
  assert.ok(big);
  assert.throws(() => only(nameless), /Falta el titular big del paso · marca · s1/);
});

test('reveal goes per take in the design and reaches the question; a beat refuses it', () => {
  const req = production();
  req.script.segments[0].question = { revealAt: 'marca', countdownMs: 5000 };
  const reveal = { motion: 'connect', rings: [{ anchor: 'CPD', word: 'frase' }] };
  req.design.takes = { 's1-a': { reveal } };
  assert.throws(() => plan(req), /versión 2/); // version 1 has no answer image
  req.design.version = 2;
  assert.deepEqual(plan(req).scenes[0].takes[0].question.reveal, reveal);
  req.design.takes = { 's1-a': { reveal: 'still' } };
  assert.throws(() => plan(req), /reveal no válido/);
  req.design.takes = {};
  req.script.segments[0].question.reveal = { still: true, stillWhy: 'Se lee' }; // the narration's, as a fallback
  assert.equal(plan(req).scenes[0].takes[0].question.reveal.still, true);
  delete req.script.segments[0].question;
  req.design.takes = { 's1-a': { reveal } };
  assert.throws(() => plan(req), /pregunta/);
  req.design.takes = {};
  req.design.scenes.s1 = { beats: [{ at: 'marca', big: 'Un paso', reveal }] };
  assert.throws(() => plan(req), /design\.takes/);
});

test('the version 2 examples of estudio-local.md pass the cheap checks', async () => {
  const { checkScene } = await import('./studio-plan.mjs');
  const doc = readFileSync(new URL('../../docs/estudio-local.md', import.meta.url), 'utf8').replace(/\r\n/g, '\n');
  const blocks = [...doc.matchAll(/```json\n([\s\S]*?)\n```/g)].map((m) => m[1]).filter((b) => b.includes('"version": 2'));
  assert.equal(blocks.length, 2);
  const [design, montage] = blocks.map((b) => JSON.parse(b));
  const [[id, art]] = Object.entries(design.scenes);
  const display = 'La primera planta falla Ahora comparamos En este recorrido Una pausa';
  const cues = [
    { id: 'inicio', displayIndex: 0 },
    { id: 'comparar', displayIndex: 4 },
    { id: 'recorrido', displayIndex: 6 },
    { id: 'pausa', displayIndex: 9 },
  ];
  assert.doesNotThrow(() => checkScene({ id, art, takes: [{ display, cues }] }, design.version));
  // «Montaje y gestos»: its words are looked up from the mark of their step.
  const [[other, scene]] = Object.entries(montage.scenes);
  const told = {
    display: 'La sede trabaja El cortafuegos corta una conexión El aviso a la Agencia llega en setenta y dos horas',
    cues: [
      { id: 'hoy', displayIndex: 0 },
      { id: 'borde', displayIndex: 3 },
      { id: 'aviso', displayIndex: 8 },
    ],
  };
  assert.doesNotThrow(() => checkScene({ id: other, art: scene, takes: [told] }, montage.version));
});

test('variety warnings flag explanatory scenes with no 3D action or a single composition', () => {
  const cfg = production();
  cfg.script.segments[0].parsed.cues.push({ id: 'luego', displayIndex: 2 });
  const at = (beats, version) => ({
    ...cfg,
    design: { ...cfg.design, version, scenes: { s1: { model: 'portal', beats } } },
  });
  const warned = (beats, version = 2) => plan(at(beats, version)).warnings.filter((w) => w.startsWith('Variedad'));
  const still = { at: 'marca', big: 'Un reloj' };
  const moving = { at: 'luego', big: 'Un reloj', motion: 'connect', layout: 'protagonista' };
  assert.deepEqual(warned([still]), [
    'Variedad · escena sin acción 3D · s1',
    'Variedad · escena con una sola composición · s1',
  ]);
  assert.deepEqual(warned([still, moving]), []);
  // Version 1 has no compositions to vary; only the missing action is reported.
  assert.deepEqual(warned([still], 1), ['Variedad · escena sin acción 3D · s1']);
});

test('episode variety asks for more maquettes, more action and no repeated gesture', async () => {
  const { episodeVariety } = await import('./studio-plan.mjs');
  const words = (n) => Array(n).fill('voz').join(' ');
  const scene = (id, beats, n, extra = {}) => ({ id, art: { model: 'portal', beats }, takes: [{ display: words(n), ...extra }] });
  const step = (model, motion, more = {}) => ({ at: 'a', big: 'x', model, ...(motion && { motion }), ...more });

  const poor = [
    scene('s1', [step('niveles', 'nomina'), step('niveles', 'nomina'), step('niveles', 'nomina'), step('niveles')], 300),
    scene('s2', [step('niveles'), step('triaje', 'clasificar')], 250),
  ];
  assert.deepEqual(episodeVariety(poor, 2), [
    'Variedad · pocas maquetas · 2 de 6',
    'Variedad · maqueta demasiado repetida · niveles · 5 de 6 pasos',
    'Variedad · pocos pasos con acción 3D · 4 de 6',
    'Variedad · acción repetida · niveles.nomina · 3 veces',
  ]);

  const rich = [
    scene('s1', [step('portal', 'connect'), step('sede', 'connect'), step('triaje', 'clasificar')], 200),
    scene('s2', [step('obra', 'firma', { second: { model: 'campus' } }), step('niveles', 'alta')], 250),
  ];
  assert.deepEqual(episodeVariety(rich, 2), []);
  // Diagrams have no maquette and a declared still step is allowed: neither counts as a step without action.
  const quiet = [step('obra', null, { layout: 'diagrama' }), step('obra', null, { still: true })];
  assert.deepEqual(episodeVariety([scene('s0', quiet, 10), ...rich], 2), []);
  // The model carries over from step to step, as in the montage.
  const carried = [scene('s1', [step('obra', 'firma'), { at: 'a', big: 'x' }, { at: 'a', big: 'x' }, { at: 'a', big: 'x' }], 90)];
  assert.deepEqual(episodeVariety(carried, 2), [
    'Variedad · maqueta demasiado repetida · obra · 4 de 4 pasos',
    'Variedad · pocos pasos con acción 3D · 1 de 4',
  ]);
  // An action told in stages moves something new each time; replaying it from the same pose does not.
  const stages = [60, 80, null].map((firstPose) => step('obra', 'firma', firstPose ? { firstPose } : {}));
  assert.deepEqual(episodeVariety([scene('s1', stages, 90)], 2), []);
  const { actions } = JSON.parse(readFileSync(new URL('../../studio/library.json', import.meta.url), 'utf8'));
  const same = [null, actions.obra.firma[0], null].map((firstPose) => step('obra', 'firma', firstPose ? { firstPose } : {}));
  assert.deepEqual(episodeVariety([scene('s1', same, 90)], 2), ['Variedad · acción repetida · obra.firma · 3 veces']);
  // An answer shows the maquette in use when the question comes in: one seen and a gesture played, but not a step.
  const asked = (id, reveal, n) => ({
    id,
    art: { model: 'portal', beats: [{ ...step('triaje', 'clasificar'), at: 'a' }, { ...step('obra'), at: 'z', still: true }] },
    takes: [
      { display: words(n), cues: [{ id: 'a' }] },
      { display: 'voz', cues: [{ id: 'q' }], question: { reveal } },
      { display: 'voz', cues: [{ id: 'z' }] },
    ],
  });
  const ask = (reveal) => ['s1', 's2', 's3'].map((id) => asked(id, reveal, 20));
  assert.deepEqual(episodeVariety(ask({ motion: 'rasguno' }), 2), [
    'Variedad · acción repetida · triaje.clasificar · 3 veces',
    'Variedad · acción repetida · triaje.rasguno · 3 veces',
  ]);
  // Without directed movement the maquette still shows, so a lone question counts it.
  const lone = { id: 's1', art: { model: 'sede', beats: [] }, takes: [{ display: words(90), question: {} }] };
  assert.deepEqual(episodeVariety([lone], 2), []);
  assert.deepEqual(episodeVariety([{ ...lone, takes: [{ display: words(190), question: {} }] }], 2), ['Variedad · pocas maquetas · 1 de 2']);
  // Delivered version 1 designs keep their own rules.
  assert.deepEqual(episodeVariety(poor, 1), []);
});

test('version 2 accepts data beats, transitions, shots and emphasis, and checks their words early', () => {
  const req = production();
  const said = req.script.segments[0].parsed;
  said.display = said.spoken = 'Esta es una frase corta.';
  said.cues[0].displayIndex = 1; // on the first word of a scene there is nothing to change from
  const only = (beat) => plan({ ...req, design: { ...req.design, scenes: { s1: { beats: [{ at: 'marca', big: 'Un dato', ...beat }] } } } });
  const figure = { kind: 'cifra', from: 0, to: 72, unit: 'horas', word: 'frase' };
  const rows = [{ label: 'A', value: 1, word: 'frase' }, { label: 'B', value: 2, word: 'corta' }];
  const steps = [{ label: 'Aviso', when: 'hoy', word: 'frase' }, { label: 'Informe', when: 'mañana', word: 'corta' }];
  const good = [
    { layout: 'datos', data: figure },
    { style: 'cifra', data: figure },
    { layout: 'datos', data: { kind: 'barras', unit: 'h', rows } },
    { layout: 'datos', data: { kind: 'linea', items: steps } },
    { model: 'sede', transition: 'cortina' },
    { model: 'sede', shots: [{ anchor: 'CPD', zoom: 1.8, word: 'frase' }, { whole: true, word: 'corta' }] },
    { emphasis: [{ text: 'dato', as: 'subraya', word: 'corta' }], enter: 'escalonada' },
    { style: 'steps', rows: [['Uno', 'a'], ['Dos', 'b']], rowCues: { 1: 'frase', 2: 'corta' } },
  ];
  req.design.version = 1; // a version 1 design never had them
  for (const beat of good) assert.throws(() => only(beat), /exige la versión 2 del diseño/, JSON.stringify(beat));
  req.design.version = 2;
  for (const beat of good) assert.doesNotThrow(() => only(beat), JSON.stringify(beat));
  const lost = /No se encuentra «ausente» desde s1 · marca/;
  const missing = [
    { layout: 'datos', data: { ...figure, word: 'ausente' } },
    { style: 'cifra', data: { ...figure, word: 'ausente' } },
    { layout: 'datos', data: { kind: 'barras', unit: 'h', rows: [rows[0], { ...rows[1], word: 'ausente' }] } },
    { layout: 'datos', data: { kind: 'linea', items: [{ ...steps[0], word: 'ausente' }, steps[1]] } },
    { model: 'sede', shots: [{ anchor: 'CPD', zoom: 1.8, word: 'ausente' }] },
    { emphasis: [{ text: 'dato', as: 'subraya', word: 'ausente' }] },
    { style: 'steps', rows: [['Uno', 'a']], rowCues: { 1: 'ausente' } },
  ];
  for (const beat of missing) assert.throws(() => only(beat), lost, JSON.stringify(beat));
});

test('a data beat of the wrong shape fails with a clear message, not a crash', () => {
  const req = production();
  req.design.version = 2;
  const only = (beat) => plan({ ...req, design: { ...req.design, scenes: { s1: { beats: [{ at: 'marca', big: 'Un dato', ...beat }] } } } });
  const figure = { kind: 'cifra', to: 72, unit: 'horas', word: 'frase' };
  assert.throws(() => only({ layout: 'datos' }), /Falta data en el paso · s1 · marca/);
  assert.throws(() => only({ layout: 'datos', data: { kind: 'tarta' } }), /Dato desconocido · tarta\. Usa cifra, barras, linea/);
  assert.throws(() => only({ style: 'cifra', data: { kind: 'barras' } }), /Solo la cifra cabe en lateral/);
  assert.throws(() => only({ style: 'cifra', layout: 'protagonista', data: figure }), /en lateral con el estilo «cifra»/);
  assert.throws(() => only({ data: figure }), /data va en la composición «datos»/);
  for (const beat of [{ shots: 'CPD' }, { shots: ['CPD'] }, { emphasis: {} }, { emphasis: [null] }, { layout: 'datos', data: { kind: 'barras', rows: { A: 1 } } }])
    assert.throws(() => only(beat), /es una lista de objetos/, JSON.stringify(beat));
  assert.throws(() => only({ rowCues: ['frase'] }), /rowCues/);
});

test('version 2 rejects before the voice what the montage always rejects', () => {
  const req = production();
  req.design.version = 2;
  const parsed = req.script.segments[0].parsed;
  parsed.display = parsed.spoken = 'cero uno dos tres cuatro cinco';
  parsed.cues[0].displayIndex = 1; // on the first word of a scene there is nothing to change from
  const only = (beat) => plan({ ...req, design: { ...req.design, scenes: { s1: { beats: [{ at: 'marca', big: 'Un dato', ...beat }] } } } });
  const passes = (...beats) => beats.forEach((beat) => assert.doesNotThrow(() => only(beat), JSON.stringify(beat)));
  const fails = (cases) => cases.forEach(([beat, message]) => assert.throws(() => only(beat), message, JSON.stringify(beat)));

  // Transitions. Python skips empty values.
  const sede = { model: 'sede' };
  passes({ ...sede, transition: 'fundido' }, { transition: null }, { transition: '' });
  const same = /Transición sin cambio de maqueta en la misma composición · s1 · marca/;
  fails([
    [{ ...sede, transition: 'giro' }, /Transición desconocida · giro\. Usa fundido, empuje, relevo, cortina · s1 · marca/],
    [{ transition: 'cortina' }, same],
    [{ ...sede, layout: 'doble', transition: 'empuje' }, same],
  ]);

  // Shots.
  const near = { anchor: 'CPD', zoom: 1.8, word: 'dos' };
  const whole = { whole: true, word: 'tres' };
  const shots = (...list) => ({ ...sede, shots: list });
  passes(shots(near, whole), { ...shots(near), pins: [], still: false }, { ...shots(near), layout: 'protagonista' }, { shots: [] });
  fails([
    [shots(near, whole, { ...near, word: 'cuatro' }, { ...whole, word: 'cinco' }), /Como mucho 3 planos por paso/],
    [{ ...shots(near), pins: [{ anchor: 'CPD', text: 'x', word: 'dos' }] }, /Un paso con shots no lleva pins/],
    [{ ...shots(near), still: true }, /Un paso con shots no lleva still/],
    [{ ...shots(near), layout: 'doble' }, /Los planos van en lateral o en protagonista/],
    [shots({ ...near, scale: 2 }), /Campo de plano desconocido · scale/],
    [shots({ anchor: 'CPD', zoom: 1.8 }), /Falta la palabra del plano/],
    [shots({ word: 'dos' }), /Un plano va a un ancla \(anchor\) o al conjunto \(whole\)/],
    [shots({ ...near, whole: true }), /Un plano va a un ancla/],
    [shots(near, { ...whole, zoom: 1.5 }), /El conjunto no lleva zoom/],
    [shots(whole), /El conjunto va después de un acercamiento/],
    [shots(near, whole, { ...whole, word: 'cuatro' }), /El conjunto va después de un acercamiento/],
    [shots({ ...near, anchor: 'torre' }), /Ancla desconocida · torre/],
    [{ shots: [near] }, /Ancla desconocida · CPD/], // network has none
    [shots({ ...near, zoom: 2.5 }), /El zoom de un plano va de 1,2 a 2,2 · CPD/],
    [shots({ anchor: 'CPD', word: 'dos' }), /El zoom de un plano/],
    [shots(near, { ...whole, word: 'uno' }), /Dos planos sin tiempo entre ellos/],
  ]);

  // Data.
  const datos = (data) => ({ layout: 'datos', data });
  const figure = { kind: 'cifra', to: 72, unit: 'horas', word: 'dos' };
  const bar = (label, value, word, more = {}) => ({ label, value, word, ...more });
  const bars = (rows, more = {}) => datos({ kind: 'barras', unit: 'h', rows, ...more });
  const two = [bar('A', 1.5, 'dos'), bar('B', 2, 'uno')]; // bars may grow in any order
  const stop = (label, word, more = {}) => ({ label, when: 'hoy', word, ...more });
  const line = (...items) => datos({ kind: 'linea', items });
  passes(datos(figure), datos({ ...figure, from: 0.125, note: null }), bars(two, { max: 2 }), line(stop('A', 'dos'), stop('B', 'tres')));
  passes(line(stop('A', 'dos', { at: 0 }), stop('B', 'tres', { at: 72 })), { ...datos(figure), motion: null, pins: [] });
  fails([
    [datos({ ...figure, max: 3 }), /Campo desconocido en data · max\. Usa kind, from, to, unit, word, decimals, note/],
    [datos({ ...figure, to: '72' }), /Número no válido · to/],
    [datos({ ...figure, to: 1e12 }), /Número demasiado grande · to/],
    [datos({ ...figure, from: 72 }), /La cifra empieza y acaba en el mismo valor/],
    [datos({ ...figure, unit: ' ' }), /Falta la unidad de la cifra \(unit\)/],
    [datos({ ...figure, decimals: 4 }), /decimals va de 0 a 3/],
    [datos({ ...figure, to: 0.95, decimals: 1 }), /0,95 necesita 2 decimales y decimals dice 1/],
    [datos({ ...figure, to: 0.1234 }), /necesita 4 decimales y el máximo es 3/],
    [datos({ ...figure, note: 3 }), /note es una línea de texto/],
    [datos({ ...figure, word: undefined }), /Falta la palabra de entrada \(word\) · cifra/],
    [bars([two[0]]), /Un dato «barras» lleva de 2 a 5 barras en rows/],
    [bars(two, { unit: undefined }), /Falta la unidad de las barras/],
    [bars([two[0], bar('B', -1, 'tres')]), /El valor de una barra no puede ser negativo/],
    [bars([two[0], bar('B', 1, 'tres', { color: 'rojo' })]), /Color de barra desconocido · rojo/],
    [bars([two[0], bar('B', 1)]), /Falta la palabra de entrada \(word\) · barra «B»/],
    [bars(two, { max: 1 }), /max es menor que la barra «B»/],
    [bars([bar('A', 0, 'dos'), bar('B', 0, 'tres')]), /Todas las barras valen cero/],
    [line(stop('A', 'dos')), /Un dato «linea» lleva de 2 a 5 hitos en items/],
    [line(stop('A', 'dos'), stop('B', 'tres', { when: '' })), /Falta cuándo ocurre \(when\) · hito «B»/],
    [line(stop('A', 'dos', { at: 0 }), stop('B', 'tres')), /Pon at en todos los hitos o en ninguno/],
    [line(stop('A', 'dos', { at: 5 }), stop('B', 'tres', { at: 5 })), /Los hitos van en orden/],
    [line(stop('A', 'tres'), stop('B', 'dos')), /El punto se queda sin tiempo para llegar · de «A» a «B»/],
    [{ ...datos(figure), detail: 'x' }, /Un paso de datos no lleva detail/],
    [{ ...datos(figure), model: 'sede' }, /Un paso de datos no lleva model/],
    [{ ...datos(figure), style: 'warning' }, /Un paso de datos no lleva estilo/],
  ]);

  // Emphasis, entrances and rows.
  const mark = { text: 'dato', as: 'subraya', word: 'dos' };
  const steps = { style: 'steps', rows: [['Uno', 'a'], ['Dos', 'b']] };
  passes({ emphasis: [mark] }, { enter: 'lado' }, { ...steps, rowCues: { 1: 'dos', 2: 'dos' } }, { ...steps, rowCues: { 2: 'dos' } });
  fails([
    [{ emphasis: [mark, mark, mark] }, /Como mucho 2 énfasis por paso/],
    [{ emphasis: [{ ...mark, text: '' }] }, /Un énfasis necesita su texto/],
    [{ emphasis: [{ ...mark, color: 'cyan' }] }, /Campo de énfasis desconocido · color · dato/],
    [{ emphasis: [{ ...mark, as: 'negrita' }] }, /Énfasis desconocido · negrita · usa subraya, tacha, marca, recuadra/],
    [{ emphasis: [{ text: 'dato', as: 'marca' }] }, /Falta la palabra · énfasis dato/],
    [{ enter: 'baja' }, /Entrada desconocida · baja · usa sube, lado, escalonada/],
    [{ enter: 'lado', still: true }, /Un paso con still no mueve sus rótulos/],
    [{ rowCues: { 1: 'dos' } }, /rowCues solo vale con el estilo steps o times/],
    [{ ...steps, rowCues: { 4: 'dos' } }, /Fila desconocida · 4 · usa de 1 a 3/],
    [{ ...steps, rowCues: { 3: 'dos' } }, /La fila 3 no existe · el paso muestra 2/],
    [{ ...steps, rowCues: { 1: 'dos' } }, /Falta la palabra de la fila 2/],
    [{ ...steps, rowCues: { 1: 'tres', 2: 'dos' } }, /La fila 2 entra antes que la 1/],
  ]);

  // Diagrams.
  const node = (id, word, more = {}) => ({ id, label: id, color: 'cyan', word, ...more });
  const abc = [node('a', 'uno'), node('b', 'dos'), node('c', 'tres')];
  const arrow = (from, to, word, more = {}) => ({ from, to, word, ...more });
  const drawn = (arrange, nodes, more = {}) => ({ layout: 'diagrama', style: 'diagram', arrange, nodes, ...more });
  const flow = (...edges) => drawn('linea', abc, { edges });
  const marked = (more) =>
    drawn('linea', abc, {
      edges: [arrow('a', 'b', 'tres', { id: 'ida' })],
      marks: [{ edge: 'ida', text: 'T1', word: 'cuatro', side: 'top', ...more }],
    });
  passes(drawn('extremos', abc.slice(0, 2)), drawn('pila', abc), drawn('estrella', abc, { edges: [arrow('b', 'a', 'dos')] }));
  passes(marked({}), marked({ edge: 0 }), flow(arrow('a', 'b', 'dos'), arrow('b', 'a', 'tres', { back: true })));
  passes({ ...drawn('linea', abc), detail: '', pins: [] });
  const crossed = /La flecha cruza otro nodo/;
  fails([
    [drawn('extremos', abc), /La disposición «extremos» lleva exactamente 2 nodos · s1 · marca/],
    [drawn('circulo', abc), /Disposición desconocida · circulo\. Usa linea, extremos, pila, estrella/],
    [drawn('linea', abc.slice(0, 1)), /Un diagrama admite de 2 a 5 nodos/],
    [drawn('linea', undefined), /Un diagrama admite de 2 a 5 nodos/],
    [drawn('linea', [abc[0], abc[0]]), /Nodos sin identificador único/],
    [drawn('linea', [abc[0], node('b', 'dos', { label: '' })]), /Un nodo necesita una etiqueta · nodo b/],
    [drawn('linea', [abc[0], node('b', 'dos', { color: 'rojo' })]), /Color de nodo desconocido · rojo/],
    [drawn('linea', [abc[0], node('b', 'dos', { icon: 'nube' })]), /Icono de nodo desconocido · nube/],
    [drawn('linea', [abc[0], node('b')]), /Falta la palabra de entrada · nodo b/],
    [drawn('linea', [abc[0], node('b', 'ausente')]), /No se encuentra «ausente»/],
    [flow(arrow('a', 'z', 'tres')), /Nodo desconocido · z/],
    [flow(arrow('a', 'a', 'tres')), /Una flecha necesita dos nodos distintos/],
    [flow(arrow('a', 'b')), /Falta la palabra de entrada · flecha a → b/],
    [flow(arrow('b', 'c', 'dos')), /La flecha entra antes que sus nodos · b → c/],
    [flow(arrow('a', 'c', 'tres')), crossed],
    [drawn('estrella', abc, { edges: [arrow('b', 'c', 'tres')] }), crossed],
    [marked({ edge: 'vuelta' }), /Flecha desconocida · vuelta/],
    [marked({ edge: 1 }), /Flecha desconocida · 1/],
    [marked({ side: 'left' }), /Lado de marca desconocido · left/],
    [marked({ text: '' }), /Una marca necesita texto/],
    [marked({ word: 'dos' }), /La marca entra antes que su flecha · T1/],
    [{ ...drawn('linea', abc), rows: [['x', 'y']] }, /Un diagrama no lleva rows/],
    [{ ...drawn('linea', abc), stamps: [{ text: 'OK', word: 'dos', at: [500, 500] }] }, /Un diagrama no admite sellos/],
    [{ ...drawn('linea', abc), style: 'normal' }, /Un diagrama usa la composición «diagrama» con el estilo «diagram»/],
  ]);
});

test('version 2 follows the steps of a scene in time, as the montage does', async () => {
  const { checkScene } = await import('./studio-plan.mjs');
  const display = 'cero uno dos «Tres», cuatro el cinco seis el siete';
  const cues = [{ id: 'a', displayIndex: 0 }, { id: 'b', displayIndex: 2 }, { id: 'c', displayIndex: 6 }];
  const scene = (beats, take = {}, art = {}, version = 2) =>
    checkScene({ id: 's1', title: 'La hora', art: { ...art, beats: beats.map((b) => ({ big: 'Un dato', ...b })) }, takes: [{ display, cues, ...take }] }, version);
  const passes = (...args) => assert.doesNotThrow(() => scene(...args), JSON.stringify(args));
  const fails = (message, ...args) => assert.throws(() => scene(...args), message, JSON.stringify(args));
  const a = { at: 'a' }, b = { at: 'b' }, c = { at: 'c' };
  const mark = (word, text = 'dato') => ({ emphasis: [{ text, as: 'marca', word }] });

  // A word belongs to its step: from the word that opens it to the one that opens the next.
  passes([a, { ...b, ...mark('TRES') }, c]);
  passes([a, { ...b, ...mark('siete') }]);
  const late = /Palabra fuera del paso · «siete» se dice cuando ya ha empezado el siguiente · s1 · b/;
  const early = /Palabra fuera del paso · «dos» se dice antes de que empiece · s1 · b/;
  fails(late, [a, { ...b, ...mark('siete') }, c]);
  fails(late, [c, { ...b, ...mark('siete') }, a]); // the order of the design does not matter
  const figure = (word) => ({ layout: 'datos', data: { kind: 'cifra', to: 72, unit: 'horas', word } });
  const rows = [['Uno', 'a'], ['Dos', 'b']];
  const node = (id, word) => ({ id, label: id, color: 'cyan', word });
  for (const [word, own, message] of [['siete', {}, late], ['dos', { word: 'tres' }, early]])
    for (const more of [
      mark(word),
      figure(word),
      { style: 'steps', rows, rowCues: { 2: word } },
      { model: 'sede', shots: [{ anchor: 'CPD', zoom: 1.5, word }] },
      { layout: 'diagrama', style: 'diagram', arrange: 'linea', nodes: [node('x', word), node('y', word)] },
    ])
      fails(message, [a, { ...b, ...own, ...more }, c]);
  fails(/Dos pasos empiezan en la misma palabra · s1 · a/, [a, b, { ...a, word: 'dos' }]);

  // The maquette on screen is the last one named in time, with its options.
  passes([{ ...c, shots: [{ anchor: 'CPD', zoom: 1.5, word: 'siete' }] }, { ...a, model: 'sede' }]);
  const same = /Transición sin cambio de maqueta en la misma composición/;
  const push = { model: 'sede', transition: 'empuje' };
  const wide = { layout: 'protagonista' };
  const servers = (units) => ({ model: 'balanceo', options: { units } });
  passes([a, { ...b, ...push }]);
  passes([{ ...b, ...push }]); // the scene opens by itself before a step that starts later
  passes([{ ...a, ...wide }, { ...b, ...push, ...wide }]);
  passes([{ ...a, ...servers(2) }, { ...b, ...servers(3), transition: 'relevo' }]);
  passes([{ ...a, ...wide }, { ...b, ...push }], { think: { q: '¿Y tú?', holdMs: 3000 } }); // a pause comes between
  fails(same, [{ ...a, ...push }]);
  fails(same, [{ ...b, ...push, ...wide }]);
  fails(same, [{ ...a, model: 'sede' }, { ...b, ...push }]);
  fails(same, [{ ...a, ...servers(2) }, { ...b, ...servers(2), transition: 'relevo' }]);
  fails(same, [a, { ...b, ...push }], {}, { model: 'sede' });
  fails(same, [{ ...a, ...wide }, { ...b, ...push }]);

  // A new maquette fades in, so no shot may start on its first word. A transition brings it already still.
  const first = { shots: [{ anchor: 'CPD', zoom: 1.5, word: 'dos' }] };
  passes([a, { ...b, ...first, ...push }]);
  passes([{ ...a, model: 'sede' }, { ...b, ...first }]);
  passes([{ ...a, model: 'sede', shots: [{ anchor: 'CPD', zoom: 1.5, word: 'cero' }] }]); // the scene starts before its voice
  fails(/El plano empieza antes de que la maqueta esté quieta/, [a, { ...b, ...first, model: 'sede' }]);

  // Before a transition, the last shot of the previous step goes back to the whole maquette.
  const near = { anchor: 'CPD', zoom: 1.5, word: 'uno' };
  passes([{ ...a, model: 'sede', shots: [near, { whole: true, word: 'dos' }] }, { ...c, model: 'campus', transition: 'relevo' }]);
  passes([{ ...a, model: 'sede', shots: [near] }, { ...c, model: 'campus', transition: 'fundido' }]);
  fails(/El plano anterior no vuelve al conjunto · transición/, [{ ...a, model: 'sede', shots: [near] }, { ...c, model: 'campus', transition: 'relevo' }]);

  // An exam card that no step names is one more step, in lateral.
  const card = { exam: { at: 'b', text: 'Regla clave', objective: 'op3' } };
  passes([a, { ...c, ...push }], card);
  passes([{ ...a, ...mark('uno') }], card);
  fails(late, [{ ...b, ...mark('siete') }], { exam: { ...card.exam, at: 'c' } });
  fails(same, [{ ...a, ...wide }, { ...c, ...push, ...wide }], card);
  fails(/Dos pasos empiezan en la misma palabra/, [a, { ...a, word: 'dos' }], card);

  // Without rows, steps add up one row per step.
  const step = { style: 'steps', detail: 'algo' };
  passes([{ ...a, ...step }, { ...b, ...step, rowCues: { 2: 'tres' } }]);
  fails(/La fila 2 no existe · el paso muestra 1/, [a, { ...b, ...step, rowCues: { 2: 'tres' } }]);

  // An emphasis goes over words that the step shows, whole and written the same.
  const shown = (text, more = {}, ...rest) => [[a, { ...b, ...more, ...mark('tres', text) }], ...rest];
  passes(...shown('Un  dato'));
  passes(...shown('LA HORA'));
  passes(...shown('Redes', {}, {}, { label: 'Redes' }));
  passes(...shown('= 72 %', { style: 'formula', detail: 'x', top: '72 h', bottom: '100 h', result: '72 %' }));
  passes(...shown('delta', { style: 'steps', rows: [['Alfa', 'beta'], ['Gamma', 'delta']] }));
  passes(...shown('El ciclo', step));
  passes(...shown('horas', { style: 'cifra', data: figure('dos').data }));
  passes(...shown('Regla', { style: 'closing' }, { exam: { at: 'b', text: 'Regla clave', objective: 'op3' } }));
  passes(...shown('algo', { ...wide, detail: 'algo' }));
  fails(/no está en los rótulos/, ...shown('dato', { style: 'steps', rows })); // the rows take the place of the headline
  const absent = /El texto del énfasis no está en los rótulos del paso/;
  for (const args of [['plazo'], ['Dato'], ['LA HORA', wide], ['algo', { style: 'levers', detail: 'nada' }], ['horas', figure('dos')]])
    fails(absent, ...shown(...args));
  fails(/El énfasis corta una palabra · dat/, ...shown('dat'));

  // Compositions.
  const pair = { ...b, layout: 'doble', detail: 'Uno', second: { model: 'sede', label: 'Dos' } };
  passes([a, pair]);
  passes([{ ...a, layout: 'centro' }], {}, {}, 1); // version 1 does not read it
  fails(/Composición desconocida · centro\. Usa lateral, protagonista, doble, diagrama, datos/, [{ ...a, layout: 'centro' }]);
  fails(/Composición desconocida · null/, [{ ...a, layout: null }]);
  fails(/Falta la segunda maqueta · doble/, [a, { ...pair, second: undefined }]);
  fails(/Falta el rótulo de cada maqueta · doble/, [a, { ...pair, detail: undefined }]);
  fails(/Estilo solo en lateral · steps/, [{ ...a, ...wide, style: 'steps', rows, rowCues: { 1: 'uno', 2: 'dos' } }]);
  fails(/Estilo solo en lateral · conversion/, [{ ...a, ...wide, conversion: '1 h' }]);
  fails(/Tarjeta de examen solo en lateral/, [{ ...a, ...wide }], { exam: { at: 'a', text: 'x', objective: 'y' } });
  fails(/Un paso de datos no lleva estilo/, [{ ...a, ...figure('uno'), style: null }]);

  // Limits of the drawings that no label can change.
  const bars = (value, more) => {
    const list = [{ label: 'A', value, word: 'cero' }, { label: 'B', value: 100, word: 'uno' }];
    return [{ ...a, layout: 'datos', data: { kind: 'barras', unit: 'h', ...more, rows: list } }];
  };
  passes(bars(1));
  fails(/La barra «A» mide menos de 6 px · esa comparación necesita otra imagen/, bars(0));
  fails(/La barra «A» mide menos de 6 px/, bars(0.6, { max: 200 }));
  const line = (at) => {
    const items = [['A', 'cero', 0], ['B', 'uno', at], ['C', 'dos', 100]].map(([label, word, x]) => ({ label, when: 'hoy', word, at: x }));
    return [{ ...a, layout: 'datos', data: { kind: 'linea', items } }];
  };
  passes(line(4));
  fails(/Los hitos «A» y «B» quedan demasiado juntos/, line(3.8));
  fails(/Los hitos «B» y «C» quedan demasiado juntos/, line(97));
  const side = { ...a, style: 'cifra', data: { ...figure('uno').data, note: 'Una nota' } };
  passes([side]);
  fails(/Debajo de la cifra va una sola línea · usa detail o note/, [{ ...side, detail: 'Otra' }]);
  fails(/Un plano va a un ancla/, [{ ...b, model: 'sede', shots: [{ anchor: 'CPD', zoom: 1.5, whole: null, word: 'tres' }] }]);
});

test('variety warns about one transition for everything, too many emphases and crowded steps', async () => {
  const { episodeVariety } = await import('./studio-plan.mjs');
  const scene = (id, beats) => ({ id, art: { model: 'portal', beats }, takes: [{ display: 'voz' }] });
  const about = (what, ...scenes) => episodeVariety(scenes, 2).filter((w) => w.startsWith('Variedad · ' + what));
  const steps = (names, more = () => ({})) => names.map((model, i) => ({ at: 'm' + i, big: 'x', model, ...more(i) }));
  const five = ['sede', 'obra', 'triaje', 'niveles', 'campus']; // four changes: the first step has none before it

  const same = 'siempre la misma transición';
  const fades = ['Variedad · siempre la misma transición · fundido · 4 cambios'];
  assert.deepEqual(about(same, scene('s1', steps(five))), fades);
  assert.deepEqual(about(same, scene('s1', steps(five, () => ({ transition: 'cortina' })))), [
    'Variedad · siempre la misma transición · cortina · 4 cambios',
  ]);
  assert.deepEqual(about(same, scene('s1', steps(five.slice(1)))), []); // three changes
  assert.deepEqual(about(same, scene('s1', steps(five, (i) => (i === 2 ? { transition: 'empuje' } : {})))), []);
  // An explicit fade is the default one.
  assert.deepEqual(about(same, scene('s1', steps(five, (i) => (i === 2 ? { transition: 'fundido' } : {})))), fades);
  // Changes are counted within each scene, and the same maquette again is not a change.
  assert.deepEqual(about(same, scene('s1', steps(five.slice(0, 3))), scene('s2', steps(five.slice(2)))), fades);
  assert.deepEqual(about(same, scene('s1', steps(['sede', 'sede', 'obra', 'obra', 'triaje', 'sede']))), []);
  // After a step without a maquette nothing leaves the screen, so there is no change to dress.
  for (const layout of ['datos', 'diagrama']) {
    const cut = steps(['sede', 'obra', 'triaje', 'triaje', 'campus', 'sede'], (i) => (i === 3 ? { layout } : {}));
    assert.deepEqual(about(same, scene('s1', cut)), []);
  }

  // Between two compositions, or in `doble`, only the fade exists, so those changes are not advice to give.
  const layouts = ['lateral', 'protagonista', 'lateral', 'protagonista', 'lateral'];
  assert.deepEqual(about(same, scene('s1', steps(five, (i) => ({ layout: layouts[i] })))), []);
  assert.deepEqual(about(same, scene('s1', steps(five, () => ({ layout: 'doble' })))), []);
  assert.deepEqual(about(same, scene('s1', steps(five, () => ({ layout: 'protagonista' })))), fades);

  const many = 'demasiados énfasis';
  const one = { emphasis: [{ text: 'x', as: 'marca', word: 'x' }] };
  const marked = (n, of) => steps(Array(of).fill('sede'), (i) => (i < n ? one : { emphasis: [] }));
  assert.deepEqual(about(many, scene('s1', marked(2, 5))), []); // exactly 40 %
  assert.deepEqual(about(many, scene('s1', marked(3, 5))), ['Variedad · demasiados énfasis · 3 de 5 pasos']);
  assert.deepEqual(about(many, scene('s1', marked(3, 3))), []); // too few steps for a share

  const full = 'paso recargado';
  const three = { pins: [1], rings: [1, 2], travel: [1], stamps: [], enter: 'lado' };
  assert.deepEqual(about(full, scene('s1', steps(['sede'], () => three))), []);
  assert.deepEqual(about(full, scene('s1', steps(['sede'], () => ({ ...three, ...one })))), [
    'Variedad · paso recargado · s1 · m0 · emphasis, travel, pins, rings',
  ]);

  // They also apply without a single maquette, and never to version 1.
  const drawn = steps(Array(4).fill('sede'), () => ({ layout: 'datos', ...one }));
  assert.deepEqual(episodeVariety([scene('s1', drawn)], 2), ['Variedad · demasiados énfasis · 4 de 4 pasos']);
  assert.deepEqual(episodeVariety([scene('s1', steps(five, () => ({ ...three, ...one })))], 1), []);
});
