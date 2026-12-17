import test from 'node:test';
import assert from 'node:assert/strict';
import { progressSummary } from './studio-status.mjs';
import { report, summarize } from './studio-report.mjs';

function example(id, netSeconds, fullFrame = false) {
  const first = {
    warm: false,
    source: 'guion',
    design: 'plano',
    scope: 'piloto',
    fullFrame,
    sharedLibrary: false,
    requestedThreads: 7,
    requestedBatch: 4,
    frames: 40,
    netSeconds,
    queueSeconds: 10,
    wallSeconds: netSeconds + 10,
    waitSeconds: 1,
    startSeconds: 2,
    peakMiB: 3000,
    peakCpu: 33,
    filesMiB: 60,
    built: 3,
    reused: 4,
    master: fullFrame ? 'control' : 'regiones',
    audioSourceHash: 'mezcla',
    timelineHash: 'cronologia',
    wav: { a: 'voz' },
    stages: { voz: { seconds: 4 }, render: { seconds: 20 } },
    poses: 2,
    poseSeconds: 12,
    secondsPerVoiceMinute: 60,
  };
  return { id, phase: 'producir', runs: [first, { ...first, warm: true, netSeconds: 10, built: 0, reused: 7 }] };
}

test('medians separate each cache condition, warm repeats, queue and operator waits', () => {
  const runs = [example('c1', 140, true), example('r1', 65), example('r2', 55), example('c2', 100, true)];
  const [control, regions] = summarize(runs);
  assert.equal(control.seconds, 120);
  assert.equal(regions.ratio, 2);
  assert.equal(regions.warmSeconds, 10);
  assert.match(report(runs), /2,00×/);
  assert.match(report(runs), /6,000/);
  assert.equal(summarize(runs.slice(0, 3))[1].ratio, undefined);
  for (const sample of runs[1].runs) sample.sharedLibrary = true;
  assert.equal(summarize(runs).length, 3);
  assert.doesNotMatch(report(runs), /2,00×/);
});

test('la media mide primeros intentos sin cola, separa la mediana y muestra también retrocesos', () => {
  const data = [
    example('c1', 100, true),
    example('c2', 100, true),
    example('c3', 160, true),
    example('nuevo1', 60),
    example('nuevo2', 60),
    example('nuevo3', 60),
  ];
  const [a, b] = summarize(data);
  assert.equal(a.meanSeconds, 120);
  assert.equal(a.seconds, 100);
  assert.equal(b.savedSeconds, 60);
  assert.equal(b.savedPct, 50);
  assert.match(report(data), /2 min 00 s \| 1 min 40 s \| 2 min 40 s \| Referencia/);
  assert.match(report(data), /1 min 00 s \| 50,0 \|/);
  assert.match(report(data.reverse()), /−1 min 00 s \| -100,0/);
  assert.equal(summarize(data.slice(0, 4))[1].savedSeconds, undefined);
  data[0].runs[1].netSeconds = Infinity;
  assert.throws(() => report(data), /idéntica/);
});

test('different synthesis, timings or mixes never get a matched speed claim', () => {
  for (const change of [
    { frames: 41 },
    { wav: { a: 'otra' } },
    { audioSourceHash: 'otra' },
    { timelineHash: 'anterior' },
    { scope: 'episodio' },
    { models: { lift: 'revision' } },
    { equipment: { physical: 1 } },
    { toolVersions: { blender: 'otra revisión' } },
    { synthesizer: 'distinto' },
    { source: 'guion2' },
    { design: 'otro' },
  ]) {
    const runs = [example('c1', 90, true), example('c2', 120, true), example('r1', 32), example('r2', 31)];
    for (const sample of runs[2].runs) Object.assign(sample, change);
    assert.equal(summarize(runs)[1].ratio, undefined);
    assert.equal(summarize(runs)[1].savedPct, undefined);
    assert.equal(summarize(runs)[1].savedSeconds, undefined);
  }
});

test('a stale cache, partial run or duplicate ID invalidates a report', () => {
  const run = example('estudio', 100);
  assert.throws(() => report([run, run]), /repetido/);
  run.runs[1].built = 1;
  assert.throws(() => report([run]), /idéntica/);
  run.runs.pop();
  assert.throws(() => report([run]), /incompleto/);
});

test('clip receipts distinguish Cycles, editing, controls and resource consumption', () => {
  const trial = example('estudio', 100);
  for (const x of trial.runs)
    Object.assign(x, {
      cycles: [{ threads: 7 }, { threads: 3 }, { threads: 7 }],
      memoryYields: 1,
      peakSingleMiB: 2750,
      minAvailableMiB: 749,
      processWritesMiB: 1535,
      peakVolumeDeltaMiB: 2630,
      labels: 45,
      transitions: 18,
      weak: 2,
      refined: 1,
      repeatedGuides: 1,
      byModel: { lift: { count: 40, seconds: 66.7, mean: 1.6675 } },
      captions: 10,
      audioKbps: 255.8,
      lufs: -16,
      dbtp: -2.7,
      maxCps: 16.87,
      scenes: [{ scene: 'video-s01', frames: 40, originalRenderSeconds: 4.2, states: 19, encodeSeconds: 2.08 }],
    });
  const out = report([trial]);
  assert.match(out, /2750,0 \| 749 \| 1535,00 \| 2630,00 \| 1 \| 3, 7/);
  assert.match(out, /video-s01 \| 40 \| 19 \| 4,200 \| 105,00 \| 2,080/);
  assert.match(out, /-16,0 \| -2,7 \| 255,8 \| 10 \| 16,87 \| 45 \| 18 \| 2 \| 1 \| 1/);
  assert.match(out, /estudio \| lift \| 40 \| 66,700 \| 1,66[78]/);
});

test('sampled load shows contention without presenting absent measurements as zero', () => {
  const withData = example('observado', 120);
  withData.runs[0].utilization = { samples: 110, meanCpu: 21.3, meanExternalCpu: 49, external75Pct: 20 };
  withData.runs[0].stages.render.utilization = { meanExternalCpu: 69.36 };
  const withoutData = example('previo', 100);
  const out = report([withoutData, withData]);
  assert.match(out, /observado \| 110 \| 21,30 \| 49,00 \| — \| 69,36 \| 20,00/);
  assert.match(out, /previo \| — \| — \| — \| — \| — \| —/);
  assert.doesNotMatch(report([withoutData]), /Externa media/);
});

test('estado distingue la operación de la fase, las esperas y una estimación ausente', () => {
  const s = {
    state: 'running',
    run: 'uno',
    phase: 'producir',
    stage: 'render',
    phasesDone: 7,
    phaseCount: 12,
    total: 11,
    done: 7,
    task: 'Maqueta',
    seconds: 31,
    unitsPerSecond: 2.5,
    operationRemaining: 2,
    stageRemaining: 85,
    etaSeconds: null,
    lockId: 'a',
    lock: { token: 'a', what: 'otro', activity: 'secreto' },
  };
  const text = progressSummary('prueba', s);
  assert.match(text, /7 de 12 fases terminadas/);
  assert.match(text, /7 de 11 \(63,6 %\) · 2,5 unidades\/s/);
  assert.match(text, /00:00:02 .* 00:01:25 .*sin estimación/);
  assert.doesNotMatch(text, /undefined|NaN|otro|secreto/);
  const wait = progressSummary('prueba', { ...s, waitingForMiB: 1800, waitingForThreads: 3, pause: true });
  assert.match(wait, /En espera de 1800 MiB libres y 3 hilos/);
  assert.match(wait, /Pausa solicitada/);
  const one = progressSummary('prueba', {
    ...s,
    threads: 1,
    phaseCount: 1,
    phasesDone: 0,
    waitingForMiB: 2928,
    waitingForThreads: 1,
    built: 1,
    reused: 1,
  });
  assert.match(one, /2928 MiB libres y 1 hilo\n/);
  assert.match(one, /1 hilo disponible para la fase/);
  assert.match(one, /1 reutilizado · 1 nuevo/);
  assert.match(
    progressSummary('prueba', { ...s, state: 'paused', stage: 'render', availableMiB: 2607 }),
    /Última fase · render · 2607 MiB libres al parar/
  );
  assert.doesNotMatch(wait, /unidades\/s|00:00:02/);
  assert.match(progressSummary('prueba', { state: 'sin iniciar', lock: s.lock }), /Sin iniciar\nOcupa el equipo · otro/);
  const paused = progressSummary('prueba', { ...s, state: 'paused', message: 'Memoria insuficiente' });
  assert.match(paused, /Memoria insuficiente\nUsa reanudar/);
  assert.doesNotMatch(paused, /Queda en la operación/);
});

test('una suspensión invalida la comparación, sin descontar tiempo supuesto', () => {
  for (const i of [0, 1]) {
    const trial = example('salto', 26170);
    trial.runs[i].sampleGapSeconds = 26000;
    assert.throws(() => report([trial]), /Muestreo interrumpido/);
    delete trial.runs[i].sampleGapSeconds;
    Object.assign(trial.runs[i], { workerSeconds: 26170, utilization: { samples: 112 } });
    assert.throws(() => summarize([trial]), /Muestreo interrumpido/);
    trial.runs[i].utilization.samples = 24000;
    assert.equal(summarize([trial])[0].seconds, 26170);
  }
  assert.match(
    progressSummary('prueba', { run: 'uno', phase: 'voz', state: 'running', sampleGapSeconds: 90 }),
    /sin muestras/
  );
});
