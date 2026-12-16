#!/usr/bin/env node
// The only write is the temporary heavy-job lock. See ../docs/produccion-blender.md.
import { spawnSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { closeSync, createReadStream, openSync, readFileSync, readSync } from 'node:fs';
import { join } from 'node:path';
import { parseArgs } from 'node:util';
import { acquireHeavyLock } from './lib/heavy-lock.mjs';
import { findFfmpeg, nodeFs } from './lib/produce.mjs';
import { profileFor } from './lib/profiles.mjs';
import {
  checkCaptions, checkDecode, checkFastStart, checkMedia, checkSync, checkTimeline, checkTranscript, requireQuality,
} from './lib/blender-quality.mjs';

const usage = 'node video/engine/scripts/qa-blender.mjs --norte <carpeta del perfil> | --video <slug> [--guion]';
const text = file => readFileSync(file, 'utf8').replace(/^\uFEFF/, '');
const json = file => JSON.parse(text(file));

async function digest(file) {
  const hash = createHash('sha256');
  for await (const chunk of createReadStream(file)) hash.update(chunk);
  return hash.digest('hex');
}

// Pin the designed voice itself, independently of whatever profile the operator supplies.
async function checkNorte(folder) {
  const profile = json(join(folder, 'perfil.json'));
  const phrase = '¿Os habéis fijado en el reloj de la plaza? Son las cinco y diez.';
  requireQuality(profile.id === 'qwc-norte-plaza' && profile.vozSintetica === true && profile.idioma === 'es-ES'
    && profile.transcripcion === phrase && text(join(folder, 'referencia.txt')).trim() === phrase,
  'El perfil o la transcripción no corresponden a Norte');
  for (const [file, hash] of [
    ['referencia.wav', 'e561939b1b03787f4fc593828120a87c588b9166f4e4a753d885562da6be744c'],
    ['referencia.npy', '1da5255ab7902bc175fcba9004f05bdb23d06776f7565419dc28e53a500ed0bf'],
  ]) requireQuality(await digest(join(folder, file)) === hash, 'Referencia de Norte distinta: ' + file);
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

function audioWindow(ffmpeg, input, seconds) {
  const { stdout } = run(ffmpeg, [
    '-v', 'error', '-nostdin', '-xerror', '-ss', String(seconds), '-i', input, '-map', '0:a:0',
    '-t', '3', '-ac', '1', '-ar', '48000', '-f', 's16le', '-',
  ], 'buffer');
  return new Int16Array(stdout.buffer, stdout.byteOffset, stdout.byteLength / 2);
}

async function checkVideo(slug, scriptOnly) {
  const { PATHS, REPO_ROOT } = await import('./lib/paths.mjs');
  const { manifest, outDir, video } = PATHS;
  requireQuality(manifest.slug === slug && manifest.profile.endsWith('-yt'), 'Se necesita un vídeo de lección con perfil de YouTube');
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
  const { questionFrames, maxCps } = checkTimeline(manifest, production, sources.storyboard, sources.narration, timeline);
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
  const points = new Set([...chapters.map(c => c.start + 1), Math.floor(seconds) - 7]);
  const sync = [...points].map(at => checkSync(audioWindow(ffmpeg, mix, at), audioWindow(ffmpeg, video, at), at));

  const result = run(ffmpeg, [
    '-loglevel', 'info', '-nostdin', '-xerror', '-nostats', '-progress', 'pipe:1',
    '-threads', '3', '-filter_threads', '2', '-i', video, '-map', '0:v:0', '-map', '0:a:0',
    '-fps_mode', 'passthrough', '-vf', 'blackdetect=d=0:pic_th=0.99:pix_th=0.02',
    '-af', 'ebur128=peak=true:framelog=verbose', '-f', 'null', '-',
  ]);
  const decoded = checkDecode(result.stdout, result.stderr, timeline.durationInFrames);
  return {
    slug, control: 'MP4 y subtítulos verificados. Falta la revisión editorial, de escucha y de portabilidad.',
    ...decoded, seconds, voice: production.locucion.id, faststart: true, sync,
    audioKbps: Number(metadata.streams.find(s => s.codec_type === 'audio').bit_rate) / 1000,
    questions: questionFrames.length, captions: timeline.captions.length, maxCps, chapters,
    timelineHash: await digest(timelineFile), audioSourceHash: await digest(mix),
    renderedHash: await digest(video),
  };
}

try {
  const { values: { video, norte, guion, help } } = parseArgs({ options: {
    video: { type: 'string' }, norte: { type: 'string' }, guion: { type: 'boolean' }, help: { type: 'boolean' },
  } });
  if (help) console.log(usage);
  else {
    requireQuality(Boolean(video) !== Boolean(norte) && (!guion || video), usage);
    const release = video && !guion ? acquireHeavyLock('qa-blender ' + video, { log: { log: console.error } }) : () => {};
    try {
      console.log(JSON.stringify(norte ? await checkNorte(norte) : await checkVideo(video, guion), null, 2));
    } finally {
      release();
    }
  }
} catch (error) {
  console.error('Control detenido. ' + error.message);
  process.exitCode = 1;
}
