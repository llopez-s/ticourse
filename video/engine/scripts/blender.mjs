#!/usr/bin/env node
// Local production only. No network, publishing or recording paths.
import { existsSync, mkdirSync, readFileSync, renameSync, writeFileSync, unlinkSync } from 'node:fs';
import { join, resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { parseArgs } from 'node:util';
import { acquireHeavyLock, HEAVY_LOCK_FILE } from './lib/heavy-lock.mjs';
import { profileFor, trackNotice } from './lib/profiles.mjs';
import { progressSummary } from './lib/studio-status.mjs';
import { detour, parsePhase, pausedMessage, resumed } from './lib/studio-resume.mjs';
import { directionSheet } from './lib/studio-plan.mjs';
import { studioTools } from './lib/studio-tools.mjs';
import { voiceFolder, voiceFor } from './lib/studio-voice.mjs';
import { checkDestination, partialDestination, plan, preflight, read, safe } from './lib/studio.mjs';

const engine = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const root = resolve(engine, '../..');
const string = { type: 'string' },
  flag = { type: 'boolean' };
const phases = [
  'validar',
  'preparar',
  'voz',
  'escuchar',
  'alinear',
  'dudas',
  'maquetas',
  'pases',
  'comparar',
  'bocetos',
  'previa',
  'subtitulos',
  'mezcla',
  'montar',
  'render',
  'exportar',
  'editable',
  'qa',
  'producir',
  'revisar',
  'estado',
  'pausa',
  'reanudar',
  'doctor',
];
const usage =
  'node video/engine/scripts/blender.mjs siguiente [--pista opo|gcti|secplus]\n' +
  'node video/engine/scripts/blender.mjs --video <slug> [' +
  phases.join('|') +
  ']\n' +
  '  [--episodio] [--scene <id>] [--take <id>] [--design plan.json] [--contra tomas.json (al escuchar)] [--respuestas archivo.txt (con dudas)] [--threads N] [--batch N]\n  [--ensayo <id> [--biblioteca]] [--sin-recorte] [--hitos] [--todas|--proponer|--regiones archivo.json (al comparar)] [--compacto|--vse] [--previa] [--detalle (al revisar)] [--resumen (con estado)] [--rehacer <id de YouTube> (corregir un vídeo subido)]\n' +
  '  Tras una pausa, reanudar sigue donde estaba y reanudar <fase> hace antes esa fase.\n  Por defecto produce el piloto local. Nunca sube ni publica. Ver docs/produccion-blender.md.';

function write(file, data) {
  const temp = file + '.' + process.pid + '.tmp';
  writeFileSync(temp, JSON.stringify(data, null, 2) + '\n');
  renameSync(temp, file);
}

function suggested(sources, manifest) {
  const rows = sources.narration.segments;
  const dense = [...rows].filter((t) => !t.question).sort((a, b) => b.text.length - a.text.length)[0];
  const scenes = new Set([rows[0].scene, dense?.scene, rows.find((t) => t.question)?.scene]);
  return {
    version: 1,
    slug: manifest.slug,
    title: sources.storyboard.title,
    pilot: rows.filter((t) => scenes.has(t.scene)).map((t) => t.id),
    scenes: {},
  };
}

async function main() {
  const began = performance.now();
  const { values: opt, positionals } = parseArgs({
    allowPositionals: true,
    options: {
      video: string,
      pista: string,
      episodio: flag,
      scene: string,
      take: string,
      design: string,
      contra: string,
      respuestas: string,
      batch: string,
      threads: string,
      help: flag,
      ensayo: string,
      biblioteca: flag,
      'sin-recorte': flag,
      hitos: flag,
      todas: flag,
      proponer: flag,
      regiones: string,
      compacto: flag,
      vse: flag,
      previa: flag,
      detalle: flag,
      resumen: flag,
      rehacer: string,
    },
  });
  if (opt.help) return console.log(usage);
  if (positionals[0] === 'siguiente') {
    if (positionals.length !== 1 || Object.keys(opt).some((k) => k !== 'pista')) throw Error(usage);
    const { nextScript } = await import('./lib/studio-next.mjs');
    return console.log(JSON.stringify(nextScript(root, opt.pista), null, 2));
  }
  if (opt.pista !== undefined) throw Error('Usa --pista con siguiente');
  const slug = opt.video;
  const scope = opt.episodio ? 'episodio' : 'piloto';
  const asked = parsePhase(positionals, phases);
  if (!safe(slug) || !asked) throw Error(usage);
  const { phase, resume } = asked;
  for (const [k, max] of [
    ['batch', 8],
    ['threads', 64],
  ]) {
    if (opt[k] && (!/^[1-9]\d*$/.test(opt[k]) || Number(opt[k]) > max)) throw Error(k + ' fuera de rango');
  }
  if (opt.take && !['voz', 'escuchar', 'alinear', 'validar'].includes(phase))
    throw Error('Usa --take con voz, escuchar, alinear o validar');
  if (
    opt.scene &&
    !(phase === 'revisar' && opt.previa) &&
    ![
      'voz',
      'escuchar',
      'alinear',
      'validar',
      'maquetas',
      'pases',
      'comparar',
      'bocetos',
      'previa',
      'montar',
      'render',
    ].includes(phase)
  ) {
    throw Error('Usa --scene con una fase individual');
  }
  const { PATHS, readManifest } = await import('./lib/paths.mjs');

  const studio = join(PATHS.outDir, 'estudio');
  if (opt.ensayo && !safe(opt.ensayo)) throw Error('Nombre de ensayo no válido');
  if (opt.biblioteca && !opt.ensayo) throw Error('Usa --biblioteca con --ensayo: un episodio ya usa la biblioteca común.');
  if (opt.contra && phase !== 'escuchar') throw Error('Usa --contra con escuchar');
  if (opt.respuestas && phase !== 'dudas') throw Error('Usa --respuestas con dudas');
  if (opt.vse && opt.compacto) throw Error('Elige --vse o --compacto');
  if (opt.resumen && phase !== 'estado') throw Error('Usa --resumen con estado');
  if (opt.detalle && phase !== 'revisar') throw Error('Usa --detalle con revisar');
  if (opt.previa && phase !== 'revisar') throw Error('Usa --previa con revisar');
  if ((opt.todas || opt.proponer || opt.regiones) && phase !== 'comparar')
    throw Error('Usa --todas, --proponer o --regiones con comparar');
  if (opt.regiones && opt.proponer) throw Error('Primero propón un perfil y luego compruébalo con --regiones');
  if (opt.hitos && phase !== 'pases') throw Error('Usa --hitos con pases');
  const work =
    phase === 'doctor'
      ? join(engine, '.cache/diagnostico-estudio')
      : opt.ensayo
        ? join(studio, 'ensayos', opt.ensayo, scope)
        : join(studio, scope);
  if (!['doctor', 'validar', 'estado'].includes(phase)) checkDestination(studio, work);
  if (phase === 'revisar') {
    const args = ['--video', slug];
    if (opt.episodio) args.push('--episodio');
    if (opt.previa) args.push('--previa');
    if (opt.scene) args.push('--scene', opt.scene);
    if (opt.detalle) args.push('--detalle');
    if (opt.ensayo) args.push('--ensayo', opt.ensayo);
    if (opt.rehacer) args.push('--rehacer', opt.rehacer);
    const result = spawnSync(process.execPath, [join(engine, 'scripts/revisar-blender.mjs'), ...args], {
      stdio: 'inherit',
      windowsHide: true,
    });
    if (result.error) throw result.error;
    process.exitCode = result.status ?? 1;
    return;
  }
  const pause = join(work, 'pausa');
  const status = join(work, 'estado.json');
  const job = join(work, 'solicitud.json');
  const tools = studioTools(engine, root);
  if (phase === 'estado') {
    const result = existsSync(status) ? read(status) : { state: 'sin iniciar' };
    if (existsSync(HEAVY_LOCK_FILE)) {
      try {
        result.lock = read(HEAVY_LOCK_FILE);
      } catch {
        result.lock = 'adquiriendo';
      }
    }
    if (result.state === 'running') {
      try {
        process.kill(result.pid, 0);
      } catch (e) {
        if (e.code === 'ESRCH') result.state = 'interrumpida';
      }
    }
    result.pause = existsSync(pause);
    return console.log(
      opt.resumen
        ? progressSummary([slug, scope, opt.ensayo].filter(Boolean).join(' · '), result)
        : JSON.stringify(result, null, 2)
    );
  }
  if (phase === 'pausa') {
    if (!existsSync(job) || !existsSync(status) || read(status).state !== 'running')
      throw Error('No hay trabajo en curso');
    write(pause, { requested: new Date().toISOString() });
    return console.log('Pausa solicitada. Se termina la unidad en curso y se libera el equipo.');
  }
  const queue = performance.now();
  const release =
    phase === 'validar' ? () => {} : acquireHeavyLock('Blender · ' + slug + ' · ' + scope, { env: {}, activity: status });
  try {
    const acquired = performance.now();
    const manifest = readManifest(slug);
    tools.profile = voiceFolder(engine, voiceFor(manifest));
    const stored = existsSync(job) ? read(job) : undefined;
    if (!['validar', 'doctor'].includes(phase) && !resume && existsSync(pause)) throw Error(pausedMessage(stored, phase));
    const origin = !['doctor', 'validar'].includes(phase) ? preflight(root, slug, { replacing: opt.rehacer }) : undefined;
    const { analyzeNarration, loadSources, reportOrThrow } = await import('./lib/narration.mjs');
    const sources = loadSources(PATHS);
    const shared = read(join(engine, 'studio/lexicon.json'));
    for (const [key, value] of Object.entries(shared)) {
      if (!Object.hasOwn(sources.lexicon, key) && sources.narrationText.includes(key)) sources.lexicon[key] = value;
    }
    const script = analyzeNarration(sources, { ...profileFor(manifest.profile), track: manifest.track });
    reportOrThrow(script, { warn: () => {} });
    // Without a pause, `reanudar <fase>` is that phase alone: a finished request lends it nothing.
    const old = resume && (phase === 'reanudar' || existsSync(pause)) ? resumed(stored, phase) : {};
    const sharedDesign = join(engine, 'studio/episodes', slug + '.json');
    const localDesign = join(work, 'diseno-sugerido.json');
    const designFile = opt.design
      ? resolve(opt.design)
      : (old.designFile ?? (existsSync(sharedDesign) ? sharedDesign : localDesign));
    const createDraft = !opt.design && !old.designFile && !existsSync(designFile);
    const design = createDraft ? suggested(sources, manifest) : read(designFile);
    const args = {
      phase: phase === 'reanudar' ? old.phase : phase,
      scope,
      scene: opt.scene ?? old.scene,
      take: opt.take ?? old.take,
      threads: Number(opt.threads || old.threads || 0),
      batch: Number(opt.batch || old.batch || 0),
      sharedLibrary: opt.biblioteca ?? old.sharedLibrary ?? false,
      compareTakes: opt.contra ? resolve(opt.contra) : old.compareTakes,
      designFile,
      fullFrame: opt['sin-recorte'] ?? old.fullFrame,
      anchors: opt.hitos ?? old.anchors,
      allPoses: Boolean(opt.todas || opt.proponer || opt.regiones || old.allPoses),
      candidateFile: opt.regiones ? resolve(opt.regiones) : old.candidateFile,
      propose: opt.proponer ?? old.propose,
      compact: opt.vse ? false : (opt.compacto ?? old.compact ?? false),
    };
    if (!phases.includes(args.phase) || ['estado', 'reanudar', 'pausa', 'revisar'].includes(args.phase))
      throw Error('Solicitud inválida');
    const partial = partialDestination(work, args);
    if (partial) checkDestination(studio, partial);
    const request = plan({ manifest, sources, script, design, ...args });
    request.notice = trackNotice(manifest.track, manifest.profile, manifest.simulationLabel);
    if (phase === 'validar') return console.log(JSON.stringify(request, null, 2));
    if (!['doctor', 'preparar', 'maquetas', 'pases', 'comparar'].includes(args.phase)) {
      const verify = spawnSync(process.execPath, [join(engine, 'scripts/qa-blender.mjs'), '--voz', tools.profile], {
        encoding: 'utf8',
        windowsHide: true,
      });
      if (verify.status !== 0) throw verify.error || Error(verify.stderr);
    }
    request.origin = origin;
    request.queueSeconds = (acquired - queue) / 1000;
    request.setupSeconds = (performance.now() - began) / 1000 - request.queueSeconds;
    if (phase !== 'doctor') checkDestination(studio, work);
    mkdirSync(work, { recursive: true });
    const aside = detour(work);
    if (resume) aside.begin(phase);
    else if (phase === 'doctor' && existsSync(pause)) unlinkSync(pause);
    if (!['doctor', 'preparar'].includes(phase)) write(job, args);
    if (phase !== 'doctor' && createDraft)
      writeFileSync(localDesign, JSON.stringify(design, null, 2) + '\n', { flag: 'wx' });
    if (args.phase === 'preparar') {
      const sheet = join(work, 'desglose-generado.md');
      writeFileSync(sheet, directionSheet(request), 'utf8');
      console.log('Diseño · ' + designFile + '\nDesglose · ' + sheet);
    }
    const input = JSON.stringify({
      ...request,
      ...args,
      // Only this run: a stored request must never answer again for new takes.
      answers: opt.respuestas ? readFileSync(resolve(opt.respuestas), 'utf8') : undefined,
      engine,
      work,
      partial,
      tools,
      node: process.execPath,
      lockId: release.lockId,
    });
    const result = spawnSync(tools.python, ['-B', '-u', join(engine, 'studio/run.py')], {
      stdio: ['pipe', 'inherit', 'inherit'],
      input,
      cwd: root,
      windowsHide: true,
      env: {
        ...process.env,
        PYTHONUTF8: '1',
        PYTHONDONTWRITEBYTECODE: '1',
        OPENBLAS_NUM_THREADS: '1',
        MKL_NUM_THREADS: '1',
        OMP_NUM_THREADS: '1',
        TOKENIZERS_PARALLELISM: 'false',
        HF_HUB_OFFLINE: '1',
        NUMBA_CACHE_DIR: join(engine, '.cache/studio-numba'),
        FFMPEG: tools.ffmpeg,
        FFPROBE: tools.ffprobe,
      },
    });
    if (result.error) throw result.error;
    process.exitCode = result.status ?? 1;
    const pending = result.status === 0 && phase !== 'doctor' ? aside.end(args.phase) : null;
    if (pending) console.log(pending);
  } finally {
    release();
  }
}
main().catch((e) => {
  console.error('Estudio detenido. ' + e.message);
  process.exitCode = 1;
});
