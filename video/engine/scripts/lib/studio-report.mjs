// Compare finished runs in memory. Do not execute a renderer or touch a delivery.
import { checkCorrection } from './studio-changes.mjs';
import { isDeepStrictEqual } from 'node:util';
import { requireQuality as check } from './blender-quality.mjs';

const median = (values) => {
  const x = [...values].sort((a, b) => a - b);
  return (x[Math.floor((x.length - 1) / 2)] + x[Math.floor(x.length / 2)]) / 2;
};
const n = (x, precision = 2) => (Number.isFinite(x) ? x.toFixed(precision).replace('.', ',') : '—');
const meanSeconds = (runs) => runs.reduce((seconds, run) => seconds + run.netSeconds, 0) / runs.length;
function duration(value) {
  if (!Number.isFinite(value)) return '—';
  const rounded = Math.round(Math.abs(value));
  return (
    (value < 0 && rounded ? '−' : '') + Math.floor(rounded / 60) + ' min ' + String(rounded % 60).padStart(2, '0') + ' s'
  );
}
const short = (r) => r.master?.slice(0, 12) ?? '—';

function variant(r) {
  return [
    r.sharedLibrary ? 'Común' : 'Aislada',
    r.fullFrame ? 'cuadro completo' : 'regiones permitidas',
    r.compact ? 'compacto' : 'VSE',
    (r.requestedThreads || 'auto') + ' hilos',
    'lote ' + (r.requestedBatch || 'auto'),
  ].join(' · ');
}

// The voice might differ even with the same seed. Avoid inferring a speedup
// from unequal work or a run that did not actually reuse its prior outputs.
function equivalent(a, b) {
  return [
    'scope',
    'source',
    'design',
    'equipment',
    'toolVersions',
    'models',
    'synthesizer',
    'wav',
    'frames',
    'voiceSeconds',
    'timelineHash',
    'audioSourceHash',
  ].every((k) => isDeepStrictEqual(a[k], b[k]));
}

function requireContinuous(runs, id) {
  for (const run of runs) {
    // Older logs have sample counts but no largest-interval field. Treat a severe
    // lack of coverage as inconclusive too. Never subtract assumed sleep time.
    const sparse = run.workerSeconds > 60 && run.utilization?.samples < run.workerSeconds / 3;
    check(!run.sampleGapSeconds && !sparse, 'Muestreo interrumpido · repite la medición en otro ensayo · ' + id);
  }
}

export function summarize(trials) {
  check(trials.length, 'Se necesita un ensayo');
  const groups = new Map();
  const ids = new Set();
  const first = trials[0].runs[0];
  const phase = trials[0].phase;
  check(first && /^[a-z]+$/.test(phase), 'Falta la fase o el primer ensayo');
  for (const trial of trials) {
    const { id, runs } = trial;
    check(!ids.has(id) && /^[a-z0-9_-]+$/i.test(id), 'Ensayo repetido o no válido');
    ids.add(id);
    check(
      trial.phase === phase && runs.length >= 2 && runs[0].warm === false,
      'Fase distinta o ensayo incompleto · ' + id
    );
    requireContinuous(runs, id);
    const cold = runs[0],
      name = variant(cold);
    check(
      cold.source && Number.isFinite(cold.netSeconds) && cold.netSeconds > 0,
      'Falta la referencia de tiempo · ' + id
    );
    const group = groups.get(name) ?? { name, cold: [], warm: [], same: true };
    group.same &&= equivalent(cold, first);
    group.cold.push(cold);
    for (const run of runs.slice(1)) {
      check(
        run.warm &&
          Number.isFinite(run.netSeconds) &&
          run.netSeconds > 0 &&
          run.reused > 0 &&
          run.built === 0 &&
          variant(run) === name &&
          equivalent(run, cold) &&
          run.master === cold.master &&
          isDeepStrictEqual(run.scenes, cold.scenes) &&
          isDeepStrictEqual(run.preview, cold.preview),
        'La repetición no fue idéntica · ' + id
      );
      group.warm.push(run);
    }
    groups.set(name, group);
  }
  const numbers = [...groups.values()].map((g) => ({
    name: g.name,
    count: g.cold.length,
    repeated: g.warm.length,
    same: g.same,
    meanSeconds: meanSeconds(g.cold),
    minSeconds: Math.min(...g.cold.map((r) => r.netSeconds)),
    maxSeconds: Math.max(...g.cold.map((r) => r.netSeconds)),
    seconds: median(g.cold.map((r) => r.netSeconds)),
    warmSeconds: median(g.warm.map((r) => r.netSeconds)),
    peak: Math.max(...g.cold.map((r) => r.peakMiB)),
  }));
  const base = numbers[0];
  for (const row of numbers) {
    if (row.same && base.same && row.count > 1 && base.count > 1) {
      row.ratio = base.seconds / row.seconds;
      row.savedSeconds = base.meanSeconds - row.meanSeconds;
      row.savedPct = (100 * row.savedSeconds) / base.meanSeconds;
    }
  }
  return numbers;
}

export function report(trials) {
  const summary = summarize(trials);
  const marker = trials[0].phase;
  const lines = [
    '# Comparación del estudio · ' + marker,
    '',
    'Segundos de reloj. El tiempo neto excluye la cola e incluye el arranque y la espera por recursos.',
    'La primera configuración es la referencia. Los cocientes usan la mediana de primeros intentos completos.',
    'Se omiten el cociente y el ahorro si falta repetición o difieren el equipo, las versiones registradas, las maquetas, las fuentes, el diseño, la voz, los tiempos o la mezcla.',
    'Comprueba por separado la equivalencia visual, la dicción y las condiciones del equipo.',
    '',
    '| Configuración | Ensayos | Primera (s) | Repeticiones | Caliente (s) | Pico (MiB) | Factor |',
    '| --- | ---: | ---: | ---: | ---: | ---: | ---: |',
  ];
  for (const row of summary) {
    lines.push(
      '| ' +
        [
          row.name,
          row.count,
          n(row.seconds),
          row.repeated,
          n(row.warmSeconds),
          n(row.peak, 1),
          row.ratio ? n(row.ratio) + '×' : '—',
        ].join(' | ') +
        ' |'
    );
  }
  lines.push(
    '',
    '## Tiempo medio de la primera ejecución',
    '',
    'Media aritmética y extremos del tiempo neto. El ahorro es la diferencia frente a la media de la primera configuración. Los valores negativos indican tiempo adicional.',
    'Se excluyen las repeticiones en caliente, la escritura del guion, la dirección y la revisión humana. Los resultados corresponden al material medido.',
    '',
    '| Configuración | Media | Mínimo | Máximo | Ahorro medio | Ahorro (%) |',
    '| --- | ---: | ---: | ---: | ---: | ---: |',
    ...summary.map(
      (row, i) =>
        '| ' +
        [
          row.name,
          duration(row.meanSeconds),
          duration(row.minSeconds),
          duration(row.maxSeconds),
          i ? duration(row.savedSeconds) : 'Referencia',
          i ? n(row.savedPct, 1) : '—',
        ].join(' | ') +
        ' |'
    ),
    '',
    '## Ejecuciones',
    '',
    '| Ensayo | Paso | Reloj (s) | Cola | Neto | Arranque | Recursos | CPU máx. (%) | RAM máx. (MiB) | Archivos (MiB) | Nuevos | Reutilizados | SHA del MP4 |',
    '| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |'
  );
  for (const { id, runs } of trials) {
    for (const [i, r] of runs.entries()) {
      lines.push(
        '| ' +
          [
            id,
            i ? 'Caliente ' + i : r.sharedLibrary ? 'Biblioteca' : 'Fría',
            n(r.wallSeconds),
            n(r.queueSeconds),
            n(r.netSeconds),
            n(r.startSeconds),
            n(r.waitSeconds),
            n(r.peakCpu, 1),
            n(r.peakMiB, 1),
            n(r.filesMiB, 1),
            r.built,
            r.reused,
            short(r),
          ].join(' | ') +
          ' |'
      );
    }
  }
  const phases = [...new Set(trials.flatMap((t) => Object.keys(t.runs[0].stages)))];
  lines.push(
    '',
    '## Primer recorrido por fase (s)',
    '',
    '| Ensayo | ' + phases.join(' | ') + ' | Voz por minuto | Poses nuevas | Cycles por pose |',
    '| --- |' + ' ---: |'.repeat(phases.length + 3)
  );
  for (const {
    id,
    runs: [r],
  } of trials) {
    lines.push(
      '| ' +
        [
          id,
          ...phases.map((p) => n(r.stages[p]?.seconds)),
          n(r.secondsPerVoiceMinute),
          r.poses,
          n(r.poses ? r.poseSeconds / r.poses : null, 3),
        ].join(' | ') +
        ' |'
    );
  }
  lines.push(
    '',
    '## Recursos de la primera ejecución',
    '',
    '| Ensayo | Mayor proceso (MiB) | RAM libre mín. (MiB) | Escritura (MiB) | Descenso máx. de espacio libre (MiB) | Cesiones por RAM | Hilos de Cycles |',
    '| --- | ---: | ---: | ---: | ---: | ---: | --- |'
  );
  for (const {
    id,
    runs: [r],
  } of trials) {
    const threads = [...new Set((r.cycles ?? []).map((c) => c.threads))].sort((a, b) => a - b);
    lines.push(
      '| ' +
        [
          id,
          n(r.peakSingleMiB, 1),
          n(r.minAvailableMiB, 0),
          n(r.processWritesMiB),
          n(r.peakVolumeDeltaMiB),
          n(r.memoryYields, 0),
          threads.join(', ') || '—',
        ].join(' | ') +
        ' |'
    );
  }
  if (trials.some((t) => t.runs[0].utilization?.samples)) {
    lines.push(
      '',
      '## Carga de CPU de la primera ejecución',
      '',
      'Porcentajes sobre todo el equipo. La CPU externa se estima restando la carga del árbol de cálculo a la del sistema. La última columna indica la proporción de intervalos con al menos un 75 % de CPU externa. Los procesos breves pueden caer entre lecturas.',
      '',
      '| Ensayo | Intervalos | CPU media (%) | Externa media (%) | Externa en voz (%) | Externa en render (%) | Intervalos con CPU externa ≥ 75 % |',
      '| --- | ---: | ---: | ---: | ---: | ---: | ---: |'
    );
    for (const {
      id,
      runs: [r],
    } of trials) {
      const usage = r.utilization;
      lines.push(
        '| ' +
          [
            id,
            n(usage?.samples, 0),
            n(usage?.meanCpu),
            n(usage?.meanExternalCpu),
            n(r.stages.voz?.utilization?.meanExternalCpu),
            n(r.stages.render?.utilization?.meanExternalCpu),
            n(usage?.external75Pct),
          ].join(' | ') +
          ' |'
      );
    }
  }
  const models = trials.flatMap(({ id, runs: [r] }) =>
    Object.entries(r.byModel ?? {}).map(([name, info]) => ({ id, name, ...info }))
  );
  if (models.length) {
    lines.push(
      '',
      '## Pases nuevos de Cycles por maqueta',
      '',
      '| Ensayo | Maqueta | Poses de calidad final | Total (s) | s por pose |',
      '| --- | --- | ---: | ---: | ---: |'
    );
    for (const m of models) {
      lines.push(
        '| ' +
          [m.id, String(m.name).replace(/[|\r\n]/g, ' '), n(m.count, 0), n(m.seconds, 3), n(m.mean, 3)].join(' | ') +
          ' |'
      );
    }
    lines.push(
      '',
      'Se suman los tiempos de render de los recibos nuevos. Las poses recuperadas y las imágenes de la previa quedan fuera.'
    );
  }
  const clips = trials.flatMap(({ id, runs: [r] }) =>
    [
      ['Previa', r.preview],
      ['Final', r.scenes],
    ].flatMap(([kind, rows]) => (rows ?? []).map((clip) => ({ id, kind, clip })))
  );
  if (clips.length) {
    lines.push(
      '',
      '## Montaje por escena en la primera ejecución',
      '',
      '| Ensayo | Copia | Clip | Fotogramas | Estados | Segundos | ms por fotograma | Codificación incluida (s) |',
      '| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |'
    );
    for (const { id, kind, clip } of clips) {
      lines.push(
        '| ' +
          [
            id,
            kind,
            String(clip.scene).replace(/[|\r\n]/g, ' '),
            n(clip.frames, 0),
            n(clip.states, 0),
            n(clip.originalRenderSeconds, 3),
            n((1000 * clip.originalRenderSeconds) / clip.frames),
            n(clip.encodeSeconds, 3),
          ].join(' | ') +
          ' |'
      );
    }
    lines.push(
      '',
      'Los tiempos de clip provienen de los recibos de producción, sin los pases de Cycles. El VSE nativo incluye la codificación sin cronometrarla por separado. El modo compacto registra también sus estados y la codificación de cada escena.'
    );
  }
  const masters = trials.filter((t) => t.runs[0].master);
  if (masters.length) {
    lines.push(
      '',
      '## Controles de los másteres',
      '',
      '| Ensayo | Fotogramas | LUFS | dBTP | AAC (kb/s) | Subtítulos | Máx. caracteres/s | Rótulos | Cambios de pose | Señal baja a 480 px | Confirmados a 1080p | Guías iguales |',
      '| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |'
    );
    for (const {
      id,
      runs: [r],
    } of masters)
      lines.push(
        '| ' +
          [
            id,
            n(r.frames, 0),
            n(r.lufs, 1),
            n(r.dbtp, 1),
            n(r.audioKbps, 1),
            n(r.captions, 0),
            n(r.maxCps),
            n(r.labels, 0),
            n(r.transitions, 0),
            n(r.weak, 0),
            n(r.refined, 0),
            n(r.repeatedGuides, 0),
          ].join(' | ') +
          ' |'
      );
  }
  lines.push(
    '',
    'Los archivos reflejan el tamaño acumulado de cada ensayo. El pico de RAM es el máximo muestreado del árbol de procesos de cálculo. La CPU se expresa sobre el total del equipo. El descenso de espacio libre también refleja las escrituras de otras aplicaciones.'
  );
  return lines.join('\n');
}

// A different design can change the duration, the spoken words or both. Compare each
// incremental result only to fresh runs of that *edited* design with identical outputs.
function matchedEdit(a, b) {
  return (
    variant(a.run) === variant(b.run) &&
    equivalent(a.run, b.run) &&
    ['video', 'audio', 'captions', 'stems'].every((k) => a.snapshot[k] && isDeepStrictEqual(a.snapshot[k], b.snapshot[k]))
  );
}

export function correctionsReport(trials, restarts = []) {
  const inputs = trials.flatMap((trial) => (trial.changes ?? []).map((change) => ({ trial, change })));
  if (!inputs.length && !restarts.length) return '';
  const ids = new Set(trials.map((t) => t.id));
  check(inputs.length, 'No hay correcciones de referencia');
  const cold = restarts.map((t) => {
    check(
      !ids.has(t.id) && t.phase === 'producir' && t.snapshot,
      'El recálculo debe ser una producción independiente con pistas verificadas'
    );
    ids.add(t.id);
    summarize([t]);
    const run = t.runs[0];
    check(
      run.built > 0 &&
        run.design === t.snapshot.design &&
        run.source === t.snapshot.source &&
        isDeepStrictEqual(run.wav, t.snapshot.wav),
      'Falta el diseño o el audio del recálculo · ' + t.id
    );
    return { id: t.id, run, snapshot: t.snapshot };
  });
  const lines = [
    '',
    '## Correcciones en ensayos terminados',
    '',
    'Tiempo neto de la producción modificada y de la vuelta al original. Se contrastan las pistas de imagen y sonido del MP4, el SRT, las tomas y las escenas. Un cambio con cero resultados nuevos ya estaba en caché.',
    '',
    '| Ensayo | Cambio | Diseño | Tiempo (s) | Nuevos | Reutilizados | Pistas cambiadas | Vuelta (s) |',
    '| --- | --- | --- | ---: | ---: | ---: | --- | ---: |',
  ];
  const groups = [];
  for (const { trial, change } of inputs) {
    const { type, id, before, after, edit, initial, restore } = change;
    const base = trial.runs[0];
    const delta = checkCorrection(before, after, change);
    requireContinuous([initial, edit, restore], trial.id);
    check(
      trial.phase === 'producir' &&
        initial.master === base.master &&
        restore.master === base.master &&
        [initial, restore].every((r) => !r.built && r.reused > 0 && equivalent(base, r)) &&
        before.design === base.design &&
        before.source === base.source &&
        edit.design === after.design &&
        edit.source === after.source &&
        isDeepStrictEqual(edit.wav, after.wav) &&
        edit.netSeconds > 0 &&
        edit.built === after.created.length &&
        variant(edit) === variant(base) &&
        (!trial.snapshot || isDeepStrictEqual(trial.snapshot, before)) &&
        isDeepStrictEqual(change.difference, delta),
      'Prueba de corrección incoherente · ' + trial.id
    );
    const media = [delta.video && 'vídeo', delta.audio && 'audio', delta.captions && 'SRT'].filter(Boolean).join(', ');
    const title =
      { subtitulos: 'Subtítulos', rotulo: 'Rótulo', voz: 'Toma', musica: 'Música' }[type] +
      (id ? ' · ' + String(id).replace(/[|\r\n]/g, ' ') : '');
    const hash = edit.design.slice(0, 12);
    lines.push(
      '| ' +
        [trial.id, title, hash, n(edit.netSeconds), edit.built, edit.reused, media, n(restore.netSeconds)].join(' | ') +
        ' |'
    );
    if (!edit.built) continue;
    const item = { id: trial.id, run: edit, snapshot: after };
    let group = groups.find((g) => g.title === title && equivalent(g.base, base) && matchedEdit(g.sample, item));
    if (!group) {
      group = { title, hash, base, sample: item, edits: new Map() };
      groups.push(group);
    }
    if (!group.edits.has(trial.id)) group.edits.set(trial.id, edit.netSeconds);
  }
  if (cold.length) {
    lines.push(
      '',
      '### Corrección y producción desde cero del mismo resultado',
      '',
      'Cada fila exige la misma configuración de caché y el mismo contenido final. Se usa el primer cambio con trabajo nuevo por ensayo. Solo se indica el factor con dos ensayos independientes por lado como mínimo.',
      '',
      '| Cambio | Diseño | Ensayos editados | Recálculos coincidentes | Edición (s) | Desde cero (s) | Factor |',
      '| --- | --- | --- | --- | ---: | ---: | ---: |'
    );
    const used = new Set();
    for (const g of groups) {
      const pairs = cold.filter((r) => matchedEdit(g.sample, r));
      for (const row of pairs) used.add(row.id);
      const a = median([...g.edits.values()]);
      const b = pairs.length ? median(pairs.map((x) => x.run.netSeconds)) : null;
      const ratio = g.edits.size >= 2 && pairs.length >= 2 ? n(b / a) + '×' : '—';
      lines.push(
        '| ' +
          [
            g.title,
            g.hash,
            [...g.edits.keys()].join(', '),
            pairs.map((r) => r.id).join(', ') || '—',
            n(a),
            n(b),
            ratio,
          ].join(' | ') +
          ' |'
      );
    }
    const ignored = cold.map((t) => t.id).filter((k) => !used.has(k));
    if (ignored.length) lines.push('', 'Recálculos sin pareja equivalente · ' + ignored.join(', ') + '.');
  }
  return lines.join('\n') + '\n';
}
