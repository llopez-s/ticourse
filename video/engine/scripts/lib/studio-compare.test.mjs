import test from 'node:test';
import assert from 'node:assert/strict';
import {
  comparisonPoints,
  sampleSeconds,
  makeComparison,
  pairedTakes,
  listeningSources,
  stillnessPanel,
} from './studio-compare.mjs';
import { mkdtempSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { join, resolve, dirname, basename } from 'node:path';
import { tmpdir } from 'node:os';

const timeline = {
  scenes: [{ from: 0 }, { from: 260 }],
  durationInFrames: 3150,
  questions: [{ from: 1650 }, { from: 2100 }],
};
const frames = {
  moves: [
    [13, 18, 'a'],
    [440, 480, 'b'],
  ],
};
const score = { scenes: [{ beats: [] }, { beats: [{ a: 120, starts: { top: 1 } }], exam: [{ a: 700 }] }] };

test('comparison aligns actions and questions in frame units rather than chapter numbers', () => {
  const points = comparisonPoints(timeline, frames, score);
  assert.deepEqual(
    points.map((p) => p.local),
    [0, 14.9, 32, 54.6, 69.6, 93.5]
  );
  assert.deepEqual(
    points.map((p) => p.ntp),
    [0, 108.3, 128.53, 165.93, 248.43, 283.9]
  );
  const short = comparisonPoints(
    { scenes: [{ from: 0 }], durationInFrames: 99, questions: [] },
    { moves: [] },
    { scenes: [{ beats: [] }] }
  );
  assert.deepEqual(
    short.map((p) => p.label),
    ['Apertura', 'Cierre']
  );
  assert.ok(short.every((p) => p.local >= 0 && p.local < 3.3));
});

test('missing reference never makes a delivery depend on another production or a network request', async (t) => {
  const root = mkdtempSync(join(tmpdir(), 'sala-revision-'));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const home = join(root, 'trabajo'),
    folder = join(home, 'revision');
  const files = join(home, 'entrega/blender');
  mkdirSync(files, { recursive: true });
  mkdirSync(folder);
  writeFileSync(join(files, 'montaje.json'), JSON.stringify(score));
  writeFileSync(join(files, 'guion.json'), JSON.stringify({ title: 'Vídeo </script> del día' }));
  writeFileSync(
    join(home, 'control.json'),
    JSON.stringify({ media: { renderedHash: 'abc' }, frames, voiceAlerts: {}, scope: 'piloto', run: 'prueba' })
  );
  writeFileSync(join(home, 'entrega/test-captions.vtt'), 'WEBVTT\n\n');
  const request = { root, home, folder, slug: 'test', timeline, review: { sha256: 'abc' } };
  const output = await makeComparison(request);
  assert.equal(output.localReference, false);
  const html = readFileSync(output.file, 'utf8');
  assert.doesNotMatch(html, /Vídeo <\/script>|%%DATA%%/);
  assert.match(html, /\.\.\/entrega\/test\.mp4/);
  assert.ok(!html.includes(root));
  await assert.rejects(makeComparison({ ...request, review: { sha256: 'cambio' } }), /máster/);
});

test('el panel de quietud solo se ofrece con una medición completa y rutas propias', () => {
  const stillness = {
    summary: { pct: 12.5, longest: 11, exemptPct: 3, overTen: [[0, 11]] },
    reference: { ntp: { pct: 43, longest: 14.3 } },
    compositions: 2,
    duration: 90,
    pending: true,
    spans: [[0, 11]],
    exempt: [],
    band: 'quietud/banda.png',
    sheet: 'quietud/hoja.jpg',
  };
  const options = { logs: join('home', 'logs', 'r1'), local: (p) => p.split(/[\\/]/).join('/'), exists: () => true };
  const panel = stillnessPanel({ stillness }, options);
  assert.equal(panel.band, 'home/logs/r1/quietud/banda.png');
  assert.equal(panel.pending, true);
  assert.equal(panel.sheet, 'home/logs/r1/quietud/hoja.jpg');
  assert.equal(panel.informative, false);
  const old = stillnessPanel({ stillness: { ...stillness, pending: false, informative: true } }, options);
  assert.equal(old.informative, true);
  assert.equal(old.pending, false);
  // C7: «quieto» lists only what no exempt span covers, cut at its edges, like the band and the summary.
  const cut = stillnessPanel(
    { stillness: { ...stillness, spans: [[0, 11], [20, 26], [30, 34], [40, 45]], exempt: [[22, 24], [29, 35], [44, 50]] } },
    options
  );
  assert.deepEqual(cut.quiet, [[20, 22], [24, 26], [40, 44]]);
  assert.equal(panel.quiet.length, 0); // the 11 s span is over ten: it is listed as such, not as «quieto»
  assert.equal(stillnessPanel({}, options), null);
  assert.equal(stillnessPanel({ stillness: { error: 'x', pending: false } }, options), null);
  assert.equal(stillnessPanel({ stillness: { ...stillness, band: '../fuera.png' } }, options), null);
  assert.equal(stillnessPanel({ stillness }, { ...options, exists: () => false }), null);
  assert.equal(stillnessPanel({ stillness: { ...stillness, sheet: 'otra.jpg' } }, options).sheet, null);
});

test('a late summary card and a dense calculation get their own cues', () => {
  const points = comparisonPoints(timeline, frames, {
    scenes: [
      { beats: [] },
      { beats: [{ a: 1280, starts: { line: 2, top: 3, detail: 4 } }], exam: [{ a: 300 }, { a: 2650 }] },
    ],
  });
  assert.equal(points.find((p) => p.label === 'Cifras').local, 51.333);
  assert.equal(points.at(-1).local, 97.233);
});

test('solo ofrece pares completos, con los WAV medidos y la misma sonoridad', async (t) => {
  const dir = mkdtempSync(join(tmpdir(), 'sala-audicion-'));
  t.after(() => {
    if (dirname(resolve(dir)) === resolve(tmpdir()) && basename(dir).startsWith('sala-audicion-'))
      rmSync(dir, { recursive: true, force: true });
  });
  const selected = { frase: { sha256: 'escogida' } };
  const records = {
    frase: [
      { source: 'original', letter: 'A', lufs: -18, sha256: 'uno' },
      { source: 'escogida', letter: 'B', lufs: -18, sha256: 'dos' },
    ],
  };
  const eligible = () => pairedTakes(selected, records, dir, (file) => readFileSync(file, 'utf8'));
  writeFileSync(join(dir, 'frase-A.wav'), 'uno');
  assert.equal(await eligible(), false);
  writeFileSync(join(dir, 'frase-B.wav'), 'dos');
  assert.equal(await eligible(), true);
  records.frase[0].lufs = -17;
  assert.equal(await eligible(), false);
  records.frase[0].lufs = -18;
  writeFileSync(join(dir, 'frase-B.wav'), 'otra');
  assert.equal(await eligible(), false);
});

test('only the two validated stems and in-range segments can join the program comparison', async () => {
  const request = {
    evidence: { listening: { voice: 'Voz.wav', mix: 'Mezcla.wav', points: [{ label: 'Suave', start: 1, end: 60 }] } },
    frames: 60,
    delivered: 'entrega',
    hash: (p) => basename(p),
    local: (p) => basename(p),
  };
  assert.deepEqual((await listeningSources(request)).points, request.evidence.listening.points);
  await assert.rejects(listeningSources({ ...request, frames: 59 }), /fuera/);
  await assert.rejects(listeningSources({ ...request, hash: () => 'otra pista' }), /pistas/);
  assert.equal(await listeningSources({}), null);
});

test('las dos capturas de la acción se mantienen dentro del mismo instante y del propio archivo', () => {
  const action = { label: 'Acción', ntp: 108.3, local: 14.9 };
  assert.ok(Math.abs(sampleSeconds(action, 'ntp', 200) - 108.4) < 1e-6);
  assert.equal(sampleSeconds(action, 'local', 150), 15);
  assert.equal(sampleSeconds({ ...action, label: 'Apertura', local: 0 }, 'local', 150), 2);
  assert.equal(sampleSeconds({ ...action, label: 'Cierre' }, 'local', 15), 15 - 1 / 30);
});

test('las imágenes de cálculo esperan a la última cifra pero los botones vuelven al principio', () => {
  const points = comparisonPoints(timeline, frames, {
    scenes: [
      { beats: [] },
      {
        beats: [
          { a: 100, b: 300, starts: { top: 115, bottom: 242 } },
          { a: 300, b: 495, starts: { a: 301, b: 380, c: 490 } },
        ],
        exam: [{ a: 100 }],
      },
    ],
  });
  const first = points.find((p) => p.label === 'Explicación'),
    second = points.find((p) => p.label === 'Cifras');
  assert.equal(first.local, 12);
  assert.equal(sampleSeconds(first, 'local', 200), 17.533);
  assert.equal(sampleSeconds(first, 'ntp', 200), 130.53);
  assert.equal(sampleSeconds(second, 'local', 200), 25.133);
});
