import test from 'node:test';
import { strict as assert } from 'node:assert';
import { mkdtempSync, mkdirSync, readFileSync, rmSync, writeFileSync, existsSync } from 'node:fs';
import { join, dirname, basename, resolve } from 'node:path';
import { tmpdir } from 'node:os';
import { createHash } from 'node:crypto';
import { accentRow, heardRow, saveReview, stillnessRow } from './studio-sheet.mjs';

const hash = (file) => createHash('sha256').update(readFileSync(file)).digest('hex');
function setup(t) {
  const home = mkdtempSync(join(tmpdir(), 'ficha-estudio-'));
  t.after(() => {
    if (dirname(resolve(home)) === resolve(tmpdir()) && basename(home).startsWith('ficha-estudio-'))
      rmSync(home, { recursive: true, force: true });
  });
  const put = (name, data) => {
    const path = join(home, name);
    mkdirSync(dirname(path), { recursive: true });
    writeFileSync(path, JSON.stringify(data));
    return hash(path);
  };
  const id = 'a'.repeat(64);
  const review = {
    complete: true,
    ended: true,
    extracted: true,
    sha256: id,
    browser: 'prueba',
    audioMuted: true,
    maxLines: 2,
    cues: 5,
    dropped: 0,
    practiceCount: 1,
    widths: [800, 480],
  };
  const run = '20261105-101010-42',
    log = 'logs/' + run + '/';
  const control = {
    scope: 'piloto',
    technical: 'verificado',
    run,
    project: { samples: [0, 1, 2] },
    frames: {
      motion: {
        samples: [
          { frame: 26, pose: 1, model: 'lift', support: null },
          { frame: 36, pose: 2, model: 'lift', support: null },
          { frame: 36, pose: 5, model: 'portal', support: null, fading: true },
          { frame: 42, pose: 6, model: 'portal', support: null },
          { frame: 52, pose: 8, model: 'portal', support: 0.73 },
        ],
        fullResolution: [
          { frame: 26, pose: 1, model: 'lift', verified: true, pixels: 850, support: 0.9976 },
          { frame: 36, pose: 2, model: 'lift', verified: false, samePose: true },
        ],
      },
    },
    voiceAlerts: { hola: ['escucha'] },
    media: {
      slug: 'prueba',
      scope: 'piloto',
      renderedHash: id,
      voice: 'Norte',
      frames: 329,
      captions: 5,
      maxCps: 15,
      chapters: [{ start: 0 }],
      audioKbps: 254.9,
      lufs: -16,
      dbtp: -2.3,
      sync: [{ seconds: 9, lagSamples: 1 }],
    },
    evidence: {
      listening: { points: [{ label: 'Suave', start: 30, end: 120, lufs: -21.3 }] },
      blender: 'Blender 5.3.1',
      script: put('entrega/blender/guion.json', {
        title: 'Lección | <hola>',
        sourceHash: 'xyz',
        music: 'música local',
        scenes: [{}],
        manifest: { track: 'opo', lesson: 'op4m1', profile: 'curso' },
      }),
      score: put('entrega/blender/montaje.json', {}),
      diction: put(log + 'diccion.json', {
        hola: { flags: ['escucha'], adjustedStarts: [{ word: 'y', raw: 1, onset: 1.6 }] },
      }),
      takes: put(log + 'tomas.json', {
        hola: { modelo: 'Qwen3-TTS', lang: 'es-ES', reference: 'hash', threads: 4, batchLimit: 4 },
      }),
    },
  };
  put(log + 'resumen.json', {
    run,
    state: 'complete',
    seconds: 10,
    queueSeconds: 249.7003774,
    waitSeconds: 0,
    peakMiB: 14,
    writeMiB: 20,
    reused: 4,
    built: 5,
  });
  put('control.json', control);
  return { home, folder: join(home, 'revision'), root: process.cwd(), review, hash };
}
test('la ficha separa comprobaciones y aprobación y nunca sustituye notas humanas', async (t) => {
  const args = setup(t);
  const file = await saveReview(args);
  const draft = readFileSync(file, 'utf8');
  assert.match(draft, /Lección\s+&lt;hola&gt;/);
  assert.match(draft, /Qwen3-TTS/);
  assert.match(draft, /Suave \| 30–120 \| 1–4 \| -21,3/);
  assert.match(draft, /lift · 1 \| 850 píxeles · 99,76 %/);
  assert.match(draft, /lift · 2 \| Guías iguales/);
  assert.match(draft, /portal · 5 \| Entrada gradual/);
  assert.match(draft, /portal · 6 \| Señal insuficiente/);
  assert.doesNotMatch(draft, /portal · 8/);
  assert.match(draft, /254,9 kb\/s/);
  assert.match(draft, /y 1 → 1,6/);
  assert.match(draft, /1 capítulo, 1 pregunta ensayada/);
  assert.match(draft, /249,7 s en cola/);
  assert.match(draft, /1 escena · música/);
  assert.match(draft, /Acento:[^|]*\| Sin medición de acento/);
  assert.match(draft, /Variedad:[^|]*\| No aplica/);
  assert.match(draft, /sin escuchar: hola/);
  assert.match(draft, /Decisión de entrega\*\* · Pendiente/);
  assert.match(draft, /Quietud: % quieto[^|]*\| Sin medición de quietud/);
  assert.doesNotMatch(draft, /\[x\]|undefined|NaN|\| <hola>/);
  assert.ok(existsSync(join(dirname(file), 'reproduccion.json')));
  writeFileSync(file, 'Notas de escucha');
  assert.equal(await saveReview(args), file);
  assert.equal(readFileSync(file, 'utf8'), 'Notas de escucha');
});
test('la quietud avisa en la ficha y queda pendiente con un tramo de más de 10 s sin exentar', () => {
  assert.match(stillnessRow(undefined), /Sin medición de quietud/);
  const base = {
    summary: { pct: 12.5, longest: 8, exemptPct: 3, overTen: [] },
    reference: { ntp: { pct: 43, longest: 14.3 }, campus: { pct: 94, longest: 23.2 } },
    compositions: 3,
    pending: false,
  };
  const ok = stillnessRow(base);
  assert.match(ok, /^12,5 % quieto · tramo más largo 8 s · 3 composiciones distintas · NTP 43 % \/ 14,3 s\./);
  assert.doesNotMatch(ok, /Pendiente/);
  const late = stillnessRow({ ...base, pending: true, summary: { ...base.summary, longest: 12, overTen: [[0, 12]] } });
  assert.match(late, /^Pendiente · 12,5 % quieto · tramo más largo 12 s/);
  assert.match(late, /1 tramo de más de 10 s fuera de lo exento/);
  // A version 1 master is measured but only informs: never «Pendiente», even with a long span.
  const old = stillnessRow({ ...base, informative: true, summary: { ...base.summary, longest: 12, overTen: [[0, 12]] } });
  assert.match(old, /^Informativo \(versión 1\) · 12,5 % quieto/);
  assert.match(old, /1 tramo de más de 10 s fuera de lo exento/);
  assert.doesNotMatch(old, /Pendiente|Justifícalo/);
});
test('la ficha no se emite para una previa, otro SHA o una reproducción a medias', async (t) => {
  const args = setup(t);
  for (const delta of [{ preview: true }, { ended: false }, { complete: false }, { sha256: 'otro' }]) {
    await assert.rejects(saveReview({ ...args, review: { ...args.review, ...delta } }), /reproducción/);
  }
  writeFileSync(join(args.home, 'entrega/blender/montaje.json'), '{"changed":true}');
  await assert.rejects(saveReview(args), /posterior/);
  assert.ok(!existsSync(args.folder));
});
test('la ficha cuenta el acento medido y nombra lo que falta por oír', () => {
  const row = accentRow({
    a: { letters: 3, judged: 2, seseo: [], doubtful: [{ word: 'hacia' }], weak: [] },
    b: { letters: 0, judged: 0, seseo: [], doubtful: [], weak: [] },
  });
  assert.equal(row, '2 ces y zetas medidas de 3 · 0 con seseo · dudosas en a · tomas sin medir: b');
});
test('un «vale» solo cuenta para la toma exacta de este máster', () => {
  const takes = { a: { sha256: '1' }, b: { sha256: '2' }, c: { sha256: '3' } };
  const answers = {
    a: { sha256: '1', decision: 'vale' },
    b: { sha256: 'antigua', decision: 'vale' },
    c: { sha256: '3', decision: 'repetir' },
  };
  assert.equal(
    heardRow(['a', 'b', 'c'], takes, answers),
    '3 tomas con alerta · con «vale» de una persona: a · por repetir: c · sin escuchar: b'
  );
});
