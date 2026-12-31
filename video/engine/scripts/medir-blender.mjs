#!/usr/bin/env node
// One bounded measurement, including process startup and wait for the shared lock.
// Use new --ensayo IDs. Never clear a production cache to make a run look cold.
import { existsSync, readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { parseArgs } from 'node:util';
import { spawnSync } from 'node:child_process';
import { cpus } from 'node:os';
import { createHash } from 'node:crypto';
import { checkDestination, read, safe } from './lib/studio.mjs';
import { testChanges, proof, deliverySnapshot } from './lib/studio-changes.mjs';
import { studioTools } from './lib/studio-tools.mjs';
import { report, correctionsReport } from './lib/studio-report.mjs';
import { requireQuality as check } from './lib/blender-quality.mjs';

const string = { type: 'string' },
  flag = { type: 'boolean' };
const help =
  'npm run video:bench -- --video <slug> --ensayo <id-nuevo> [--fase producir|voz|alinear|previa|render|pases]\n' +
  '  [--episodio] [--design plan.json] [--threads 7] [--batch 4] [--biblioteca] [--sin-recorte] [--vse|--compacto] [--calientes 1]\n' +
  '  Mide una producción fría y de 1 a 5 repeticiones calientes. Sin publicaciones.\n' +
  '  Sobre un ensayo completo usa --video <slug> --ensayo <id> [--episodio] --cambio tipo[:id]=diseno.json\n' +
  '  Ejemplos de tipo: subtitulos, musica, rotulo:s01 o voz:s01-01. Admite varios --cambio.\n' +
  '  O bien --video <slug> --informe control1,control2,prueba1,prueba2 [--recalculos desdecero1,desdecero2] para comparar mediciones en Markdown.';
const round = (seconds) => Math.round(seconds * 1000) / 1000;
const digest = (file) => createHash('sha256').update(readFileSync(file)).digest('hex');
const total = (a) => a.reduce((x, y) => x + y, 0);

function size(root) {
  return total(
    readdirSync(root, { withFileTypes: true }).map((entry) => {
      const file = join(root, entry.name);
      return entry.isFile() ? statSync(file).size : entry.isDirectory() ? size(file) : 0;
    })
  );
}

function clips(home, stem) {
  const file = join(home, stem + '.json');
  if (!existsSync(file)) return [];
  return read(file).map((source) => {
    const data = read(source + '.ok');
    return {
      scene: source
        .split(/[\\/]/)
        .at(-2)
        .replace(/^(?:previa|video)-/, ''),
      frames: data.frames,
      hash: data.sha256,
      states: data.states,
      originalRenderSeconds: data.renderSeconds,
      encodeSeconds: data.encodeSeconds,
    };
  });
}

function collect(home, elapsed, warm) {
  const status = read(join(home, 'estado.json'));
  check(status.state === 'complete' && safe(status.run), 'No se completó el ensayo');
  const log = join(home, 'logs', status.run);
  const stages = read(join(log, 'fases.json'));
  const book = read(join(home, 'plan.json'));
  const takes = join(log, 'tomas.json');
  const waves = existsSync(takes) ? Object.values(read(takes)) : [];
  const seconds = total(waves.map((t) => t.seconds));
  const stats = readFileSync(join(log, 'tasks.jsonl'), 'utf8')
    .trim()
    .split('\n')
    .filter(Boolean)
    .map((line) => JSON.parse(line))
    // Las imágenes de EEVEE cuentan igual que las de Cycles.
    .map((t) => ({ ...t, task: t.task.replace(/^eevee-/, '') }));
  const poses = stats.filter((t) => t.cached === false && /^(?:completo|region|detalle)-/.test(t.task));
  const control = join(home, 'control.json');
  const acceptance = existsSync(control) ? read(control) : null;
  const media = acceptance?.media;
  const library = join(home, 'maquetas.json');
  const models = existsSync(library)
    ? Object.fromEntries(Object.entries(read(library)).map(([key, v]) => [key, v.key]))
    : {};
  const cycles = stats
    .filter((t) => t.task === 'ciclos')
    .map(({ worker, threads, count, seconds }) => ({ worker, threads, count, seconds }));
  const trial = join(home, '..');
  const result = {
    run: status.run,
    scope: book.scope,
    timelineHash: media?.timelineHash,
    audioSourceHash: media?.audioSourceHash,
    warm,
    wallSeconds: round(elapsed),
    queueSeconds: round(status.queueSeconds),
    netSeconds: round(elapsed - status.queueSeconds),
    workerSeconds: status.seconds,
    sampleGapSeconds: status.sampleGapSeconds ?? 0,
    waitSeconds: status.waitSeconds,
    startSeconds: round(elapsed - status.queueSeconds - status.seconds),
    peakMiB: status.peakMiB,
    peakSingleMiB: status.peakSingleMiB,
    peakCpu: status.peakCpu,
    utilization: status.utilization,
    minAvailableMiB: status.minAvailableMiB,
    peakVolumeDeltaMiB: status.peakDiskMiB,
    filesMiB: round(size(trial) / 2 ** 20),
    processWritesMiB: status.writeMiB,
    built: status.built,
    reused: status.reused,
    requestedThreads: book.threads,
    requestedBatch: book.batch,
    stages,
    machine: status.machine,
    equipment: {
      os: process.platform,
      arch: process.arch,
      cpu: cpus()[0]?.model,
      ramMiB: status.machine.ramMiB,
      logical: status.machine.logical,
      physical: status.machine.physical,
    },
    memoryYields: status.memoryYields ?? 0,
    priorityChanges: status.yieldCount ?? 0,
    cycles,
    models,
    synthesizer: waves[0]?.revision,
    whisper: stats.find((t) => t.task === 'sesion-whisper'),
    actor: stats.find((t) => t.task === 'sesion-norte'),
    source: book.sourceHash,
    design: book.designFile ? digest(book.designFile) : null,
    voiceSeconds: round(seconds),
    wav: Object.fromEntries(waves.map((t) => [t.id, t.sha256])),
    secondsPerVoiceMinute: seconds && !warm ? round((stages.voz.seconds * 60) / seconds) : null,
    sharedLibrary: Boolean(book.sharedLibrary),
    fullFrame: Boolean(book.fullFrame),
    compact: Boolean(book.compact),
    previewPoses: stats.filter((t) => /^previo-/.test(t.task) && t.cached === false).length,
    libraryHits: stats.filter(
      (t) => t.cached && /^(?:norte$|tokens-|biblioteca$|compases$|modelo-|completo-|region-|detalle-|pase-|previo-)/.test(t.task)
    ).length,
    poses: poses.length,
    poseSeconds: round(total(poses.map((t) => t.seconds))),
    byModel: Object.fromEntries(
      [...new Set(poses.map((t) => t.task.split('-')[1]))].map((name) => {
        const images = poses.filter((p) => p.task.split('-')[1] === name);
        const seconds = total(images.map((t) => t.seconds));
        return [name, { count: images.length, seconds: round(seconds), mean: round(seconds / images.length) }];
      })
    ),
    preview: clips(home, 'previa'),
    scenes: clips(home, 'clips'),
    master: media?.renderedHash,
    frames: media?.frames,
    lufs: media?.lufs,
    dbtp: media?.dbtp,
    maxCps: media?.maxCps,
    captions: media?.captions,
    audioKbps: media?.audioKbps,
    labels: acceptance?.frames?.labels,
    transitions: acceptance?.frames?.motion?.changes,
    weak: acceptance?.frames?.motion?.insufficientSignal?.length,
    refined: acceptance?.frames?.motion?.fullResolution?.filter((x) => x.verified).length,
    repeatedGuides: acceptance?.frames?.motion?.fullResolution?.filter((x) => x.samePose).length,
    toolVersions: acceptance?.evidence && {
      blender: acceptance.evidence.blender,
      ffmpeg: acceptance.evidence.ffmpeg,
    },
    qa: acceptance?.technical,
    ...(book.phase === 'producir' ? proof(acceptance, status.run, stats) : {}),
  };
  writeFileSync(join(log, 'medicion.json'), JSON.stringify(result, null, 2) + '\n');
  return result;
}

async function main() {
  const { values: opt } = parseArgs({
    options: {
      video: string,
      ensayo: string,
      informe: string,
      recalculos: string,
      cambio: { type: 'string', multiple: true },
      episodio: flag,
      design: string,
      fase: string,
      threads: string,
      batch: string,
      biblioteca: flag,
      'sin-recorte': flag,
      compacto: flag,
      vse: flag,
      calientes: string,
      help: flag,
    },
  });
  if (opt.help) return console.log(help);
  if (opt.informe != null) {
    const ids = opt.informe.split(',');
    const restarts = opt.recalculos?.split(',') ?? [];
    check(
      safe(opt.video) &&
        [...ids, ...restarts].every(safe) &&
        Object.keys(opt).every((k) => ['video', 'informe', 'recalculos'].includes(k)),
      help
    );
    const { PATHS } = await import('./lib/paths.mjs');
    const folder = join(PATHS.outDir, 'estudio/ensayos');
    const trial = (id) => ({ ...read(join(folder, id, 'mediciones.json')), id });
    const trials = ids.map((id) => ({
      ...trial(id),
      changes: readdirSync(join(folder, id))
        .filter((name) => /^cambio-\d{8}-\d{6}-\d+\.json$/.test(name))
        .sort()
        .map((name) => read(join(folder, id, name))),
    }));
    console.log(report(trials) + correctionsReport(trials, restarts.map(trial)));
    return;
  }
  check(opt.recalculos == null, help);
  const phase = opt.fase || 'producir';
  check(
    safe(opt.video) && safe(opt.ensayo) && ['voz', 'alinear', 'previa', 'render', 'pases', 'producir'].includes(phase),
    help
  );
  const n = Number(opt.calientes ?? 1);
  check(Number.isInteger(n) && n >= 1 && n <= 5, help);
  const { PATHS, REPO_ROOT, ENGINE_DIR } = await import('./lib/paths.mjs');
  const studio = join(PATHS.outDir, 'estudio');
  const trial = join(studio, 'ensayos', opt.ensayo);
  const home = join(trial, opt.episodio ? 'episodio' : 'piloto');
  checkDestination(studio, home);
  const args = [join(ENGINE_DIR, 'scripts/blender.mjs'), '--video', opt.video, phase, '--ensayo', opt.ensayo];
  if (opt.cambio) {
    check(
      Object.keys(opt).every((k) => ['video', 'ensayo', 'episodio', 'cambio'].includes(k)),
      help
    );
    if (opt.episodio) args.push('--episodio');
    await testChanges({
      trial,
      home,
      video: opt.video,
      ffmpeg: studioTools(ENGINE_DIR, REPO_ROOT).ffmpeg,
      changes: opt.cambio,
      execute: (extra, warm = false) => measure([...args, ...extra], warm),
    });
    return;
  }
  check(!existsSync(trial), 'El ensayo ya existe. Para medir en frío usa otro nombre.');
  for (const name of ['design', 'threads', 'batch']) if (opt[name]) args.push('--' + name, opt[name]);
  for (const name of ['episodio', 'biblioteca', 'sin-recorte', 'compacto', 'vse']) if (opt[name]) args.push('--' + name);
  function measure(cmd, warm) {
    const start = performance.now();
    const child = spawnSync(process.execPath, cmd, { cwd: REPO_ROOT, stdio: 'inherit', windowsHide: true });
    const seconds = (performance.now() - start) / 1000;
    if (child.error) throw child.error;
    if (child.status !== 0) {
      process.exitCode = child.status ?? 1;
      throw Error('Falló la producción del ensayo. Comprueba el estado antes de reanudar.');
    }
    return collect(home, seconds, warm);
  }
  const runs = [];
  const save = (snapshot) =>
    writeFileSync(
      join(trial, 'mediciones.json'),
      JSON.stringify({ phase, cache: opt.biblioteca ? 'común (episodio vacío)' : 'aislada', runs, snapshot }, null, 2) +
        '\n'
    );
  for (let i = 0; i <= n; i++) {
    const result = measure(args, i > 0);
    runs.push(result);
    save();
    console.log(
      (i ? 'Caliente ' + i : opt.biblioteca ? 'Solo biblioteca' : 'Fría') +
        ' · ' +
        result.netSeconds +
        ' s sin cola · ' +
        result.built +
        ' nuevos · ' +
        result.reused +
        ' reutilizados'
    );
    if (i) {
      const fingerprint = (r) =>
        JSON.stringify([
          r.design,
          r.source,
          r.models,
          r.equipment,
          r.synthesizer,
          r.toolVersions,
          r.wav,
          r.master,
          r.preview,
          r.scenes,
          r.timelineHash,
          r.audioSourceHash,
        ]);
      check(
        !result.built && result.reused && fingerprint(result) === fingerprint(runs[0]),
        'La repetición no fue idéntica'
      );
    }
  }
  // Separate the verification overhead from every measured duration.
  if (phase === 'producir')
    save(await deliverySnapshot(home, opt.video, studioTools(ENGINE_DIR, REPO_ROOT).ffmpeg, runs.at(-1)));
  console.log(join(trial, 'mediciones.json'));
}
main().catch((e) => {
  console.error('Medición detenida. ' + e.message);
  process.exitCode ||= 1;
});
