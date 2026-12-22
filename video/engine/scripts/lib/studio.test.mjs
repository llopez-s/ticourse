import test from 'node:test';
import assert from 'node:assert/strict';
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
    attempt: () => preflight(root, 'prueba', { probe, batch: (_, refs) => refs.map((r) => r + ' missing').join('\n') }),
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

test('plan rechaza version 3', () => {
  const req = production();
  assert.throws(
    () => plan({ ...req, design: { ...req.design, version: 3 } }),
    /El plan de planos no corresponde al guion/
  );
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
  const ask = (emocion) => plan({ ...req, design: { ...req.design, takes: { 's1-a': { seed: 5, emocion } } } });
  const original = JSON.stringify(plan({ ...req, design: { ...req.design, takes: { 's1-a': { seed: 5 } } } }));
  assert.ok(!original.includes('emocion'));
  assert.equal(JSON.stringify(ask('neutra')), original);
  const listed = JSON.parse(readFileSync(new URL('../../studio/emociones.json', import.meta.url), 'utf8'));
  assert.deepEqual(Object.keys(listed), ['intriga', 'sorpresa', 'calidez', 'alegria']);
  for (const name of Object.keys(listed)) {
    const p = ask(name);
    assert.equal(p.scenes[0].takes[0].emocion, name);
    assert.equal(p.sourceHash, JSON.parse(original).sourceHash);
    assert.match(directionSheet(p), new RegExp('Emoción de Norte · ' + name));
  }
  assert.doesNotMatch(directionSheet(ask('neutra')), /Emoción de Norte/);
  for (const bad of ['enfado', 'Intriga', 'toString', '', null, 3, ['intriga']])
    assert.throws(() => ask(bad), /Emoción desconocida · s1-a · .*sorpresa/);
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
  assert.match(text, /Lectura de Norte · Un ejemplo para Norte/);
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
    at: 'marca',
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
  assert.throws(() => only(nameless), /rótulo/);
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
    display: 'La sede trabaja El cortafuegos corta una conexión El aviso llega en setenta y dos horas',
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
  const at = (beats, version) => ({
    ...cfg,
    design: { ...cfg.design, version, scenes: { s1: { model: 'portal', beats } } },
  });
  const warned = (beats, version = 2) => plan(at(beats, version)).warnings.filter((w) => w.startsWith('Variedad'));
  const still = { at: 'marca', big: 'Un reloj' };
  const moving = { at: 'marca', big: 'Un reloj', motion: 'connect', layout: 'protagonista' };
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
  const only = (beat) => plan({ ...req, design: { ...req.design, scenes: { s1: { beats: [{ at: 'marca', big: 'Un dato', ...beat }] } } } });
  const figure = { kind: 'cifra', from: 0, to: 72, unit: 'horas', word: 'frase' };
  const rows = [{ label: 'A', value: 1, word: 'frase' }, { label: 'B', value: 2, word: 'corta' }];
  const steps = [{ label: 'Aviso', when: 'hoy', word: 'frase' }, { label: 'Informe', when: 'mañana', word: 'corta' }];
  const good = [
    { layout: 'datos', data: figure },
    { style: 'cifra', data: figure },
    { layout: 'datos', data: { kind: 'barras', unit: 'h', rows } },
    { layout: 'datos', data: { kind: 'linea', items: steps } },
    { transition: 'cortina' },
    { shots: [{ anchor: 'CPD', zoom: 1.8, word: 'frase' }, { whole: true, word: 'corta' }] },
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
    { shots: [{ whole: true, word: 'ausente' }] },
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
