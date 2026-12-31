#!/usr/bin/env node
// The only write is the temporary heavy-job lock. See ../docs/produccion-blender.md.
import { spawnSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { closeSync, createReadStream, openSync, readFileSync, readSync } from 'node:fs';
import { basename, join, resolve } from 'node:path';
import { parseArgs } from 'node:util';
import { acquireHeavyLock } from './lib/heavy-lock.mjs';
import { findFfmpeg, nodeFs } from './lib/produce.mjs';
import { safe, selectSources } from './lib/studio.mjs';
import { profileFor } from './lib/profiles.mjs';
import { VOICES } from './lib/studio-voice.mjs';
import {
  checkCaptions, checkDecode, checkFastStart, checkMedia, checkSync, checkTimeline, checkTranscript, requireQuality,
} from './lib/blender-quality.mjs';

const usage = 'node video/engine/scripts/qa-blender.mjs --voz <carpeta del perfil> | --video <slug> [--guion | --studio piloto|episodio [--design plan.json] [--ensayo nombre]]';
const text = file => readFileSync(file, 'utf8').replace(/^\uFEFF/, '');
const json = file => JSON.parse(text(file));

async function digest(file) {
  const hash = createHash('sha256');
  for await (const chunk of createReadStream(file)) hash.update(chunk);
  return hash.digest('hex');
}

// Pin the designed voice itself, independently of whatever profile the operator supplies.
async function checkVoice(folder) {
  const id = basename(resolve(folder));
  const voice = Object.values(VOICES.voices).find((v) => v.id === id);
  requireQuality(voice, 'Voz sin registrar en studio/voces.json: ' + id);
  const profile = json(join(folder, 'perfil.json'));
  requireQuality(profile.id === id && profile.vozSintetica === true && profile.idioma === 'es-ES'
    && profile.transcripcion === voice.phrase && text(join(folder, 'referencia.txt')).trim() === voice.phrase,
  'El perfil o la transcripción no corresponden a ' + voice.name);
  for (const [file, hash] of Object.entries(voice.sha256))
    requireQuality(await digest(join(folder, file)) === hash, 'Referencia de ' + voice.name + ' distinta: ' + file);
  return { id: profile.id, idioma: profile.idioma, referencia: 'WAV, transcripción y códigos verificados' };
}

function run(binary, args, encoding = 'utf8') {
  const result = spawnSync(binary, ['-hide_banner', ...args], {
    windowsHide: true, encoding, maxBuffer: 16 * 1024 * 1024,
  });
  const hint = 'Configura FFMPEG con ebur128, blackdetect y SRT, y FFPROBE con ffprobe.';
  if (result.error) throw new Error(result.error.message + '\n' + hint);
  if (result.status !== 0) throw new Error(result.stderr.slice(-1000) + '\n' + hint);
  return result;
}

// Decode once per source. Trim by sample, including AAC priming, before concatenating windows.
function audioWindows(ffmpeg, input, points) {
  const size = 3 * 48000;
  const graph = ['[0:a:0]asplit=' + points.length + points.map((_, i) => '[s' + i + ']').join('')];
  for (const [i, seconds] of points.entries()) {
    const start = seconds * 48000;
    graph.push('[s' + i + ']atrim=start_sample=' + start + ':end_sample=' + (start + size) + ',asetpts=PTS-STARTPTS[w' + i + ']');
  }
  graph.push(points.map((_, i) => '[w' + i + ']').join('') + 'concat=n=' + points.length + ':v=0:a=1[out]');
  const { stdout } = run(ffmpeg, [
    '-v', 'error', '-nostdin', '-xerror', '-threads', '1', '-i', input,
    '-filter_complex_threads', '1', '-filter_complex', graph.join(';'), '-map', '[out]',
    '-ac', '1', '-ar', '48000', '-f', 's16le', '-',
  ], 'buffer');
  requireQuality(stdout.byteLength === 2 * points.length * size, 'Ventanas de audio incompletas');
  const data = new Int16Array(stdout.buffer, stdout.byteOffset, stdout.byteLength / 2);
  return points.map((_, i) => data.subarray(i * size, (i + 1) * size));
}

async function checkVideo(slug, scriptOnly, studio, design, ensayo) {
  const { PATHS, REPO_ROOT, ENGINE_DIR } = await import('./lib/paths.mjs');
  const { manifest } = PATHS;
  const work = join(PATHS.outDir, 'estudio', ...(ensayo ? ['ensayos', ensayo] : []), studio || '');
  const outDir = studio ? join(work, 'entrega') : PATHS.outDir;
  const video = studio ? join(outDir, manifest.output + '.mp4') : PATHS.video;
  requireQuality(manifest.slug === slug && (studio || manifest.profile.endsWith('-yt')), 'Se necesita un vídeo de lección con perfil de YouTube');
  const { analyzeNarration, loadSources, reportOrThrow } = await import('./lib/narration.mjs');
  const sources = loadSources(PATHS);
  const script = analyzeNarration(sources, { ...profileFor(manifest.profile), track: manifest.track });
  reportOrThrow(script);
  if (scriptOnly) {
    return {
      slug, frozen: manifest.frozen ?? null, warnings: script.warnings,
      takes: script.segments.map(({ id, scene, parsed, pauseMs, question }) => ({
        id, scene, display: parsed.display, spoken: parsed.spoken, directions: parsed.directions,
        cues: parsed.cues, pauseMs, countdownMs: question?.countdownMs,
      })),
    };
  }
  const base = join(outDir, 'blender');
  const file = suffix => join(outDir, manifest.output + suffix);
  const production = json(join(base, 'produccion.json'));
  const timelineFile = join(base, 'timeline.json');
  const timeline = json(timelineFile);
  let ids;
  if (studio) {
    requireQuality(production.scope === studio, 'No coincide el alcance de la entrega local');
    if (studio === 'piloto') {
      const chosen = json(design || join(ENGINE_DIR, 'studio/episodes', slug + '.json'));
      requireQuality(chosen.slug === slug && chosen.pilot?.length, 'Falta el diseño del piloto');
      ids = chosen.pilot;
    }
  }
  const { storyboard, narration } = selectSources(sources.storyboard, sources.narration, ids);
  const { questionFrames, maxCps } = checkTimeline(manifest, production, storyboard, narration, timeline, { pilot: ids });
  checkTranscript(text(file('-transcript.txt')), timeline);
  checkCaptions(text(file('-captions.vtt')), timeline.captions, 'WebVTT', true);
  checkCaptions(text(file('-captions.srt')), timeline.captions, 'SRT');

  const fd = openSync(video, 'r');
  try {
    const header = Buffer.alloc(16);
    checkFastStart(offset => header.subarray(0, readSync(fd, header, 0, header.length, offset)));
  } finally {
    closeSync(fd);
  }
  const ffprobe = process.env.FFPROBE || findFfmpeg(REPO_ROOT, process.platform, nodeFs)?.ffprobe || 'ffprobe';
  const ffmpeg = process.env.FFMPEG || 'ffmpeg';
  const probe = (...args) => JSON.parse(run(ffprobe, ['-v', 'error', ...args, '-of', 'json', video]).stdout);
  const metadata = probe('-show_streams', '-show_chapters');
  const { packets } = probe('-select_streams', 'v:0', '-show_packets', '-show_entries', 'packet=pts_time,dts_time,flags');
  const chapters = checkMedia(metadata, packets, timeline, questionFrames);
  const mix = join(base, 'media', 'audio', 'Mezcla.wav');
  const seconds = timeline.durationInFrames / timeline.fps;
  const wav = JSON.parse(run(ffprobe, ['-v', 'error', '-show_streams', '-of', 'json', mix]).stdout).streams[0];
  requireQuality(wav.channels === 2 && Number(wav.sample_rate) === 48000 && Math.abs(Number(wav.duration) - seconds) < 0.001,
    'Mezcla.wav debe cubrir todo el montaje en estéreo a 48 kHz');
  const subs = run(ffmpeg, ['-v', 'error', '-nostdin', '-xerror', '-i', video, '-map', '0:s:0', '-c:s', 'srt', '-f', 'srt', '-']);
  checkCaptions(subs.stdout, timeline.captions, 'Pista del MP4');
  const last = Math.floor(seconds) - 3;
  const points = [...new Set([...chapters.map(c => Math.max(0, Math.min(last, c.start + 1))), Math.max(0, last - 4)])];
  const sync = [];
  for (let i = 0; i < points.length; i += 32) {
    const starts = points.slice(i, i + 32);
    const reference = audioWindows(ffmpeg, mix, starts);
    const decoded = audioWindows(ffmpeg, video, starts);
    sync.push(...starts.map((at, index) => checkSync(reference[index], decoded[index], at)));
  }

  const result = run(ffmpeg, [
    '-loglevel', 'info', '-nostdin', '-xerror', '-nostats', '-progress', 'pipe:1',
    '-threads', '3', '-filter_threads', '2', '-i', video, '-map', '0:v:0', '-map', '0:a:0',
    '-fps_mode', 'passthrough', '-vf', 'blackdetect=d=0:pic_th=0.99:pix_th=0.02',
    '-af', 'ebur128=peak=true:framelog=verbose', '-f', 'null', '-',
  ]);
  const decoded = checkDecode(result.stdout, result.stderr, timeline.durationInFrames);
  return {
    slug, scope: studio, control: 'MP4 y subtítulos verificados. Falta la revisión editorial, de escucha y de portabilidad.',
    ...decoded, seconds, voice: production.locucion.id, faststart: true, sync,
    audioKbps: Number(metadata.streams.find(s => s.codec_type === 'audio').bit_rate) / 1000,
    questions: questionFrames.length, captions: timeline.captions.length, maxCps, chapters,
    timelineHash: await digest(timelineFile), audioSourceHash: await digest(mix),
    renderedHash: await digest(video),
  };
}

try {
  const { values: { video, voz, guion, studio, design, ensayo, help } } = parseArgs({ options: {
    studio: { type: 'string' }, design: { type: 'string' }, ensayo: { type: 'string' },
    video: { type: 'string' }, voz: { type: 'string' }, guion: { type: 'boolean' }, help: { type: 'boolean' },
  } });
  if (help) console.log(usage);
  else {
    requireQuality(Boolean(video) !== Boolean(voz) && (!guion || video), usage);
    requireQuality(!studio || (['piloto', 'episodio'].includes(studio) && video && !guion), usage);
    requireQuality((!ensayo || studio && safe(ensayo)) && (!design || studio === 'piloto'), usage);
    const release = video && !guion ? acquireHeavyLock('qa-blender ' + video, { log: { log: console.error } }) : () => {};
    try {
      console.log(JSON.stringify(voz ? await checkVoice(voz) : await checkVideo(video, guion, studio, design, ensayo), null, 2));
    } finally {
      release();
    }
  }
} catch (error) {
  console.error('Control detenido. ' + error.message);
  process.exitCode = 1;
}
