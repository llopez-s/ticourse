// Read-only acceptance checks for finished lessons. Frames are zero-based, end exclusive.
import { isDeepStrictEqual } from 'node:util';
import { profileFor } from './profiles.mjs';
import { parseSegmentText } from './text.mjs';

export const FPS = 30;

export function requireQuality(condition, message) {
  if (!condition) throw new Error(message);
}

const frame = Number.isSafeInteger;
const words = text => text.trim().replace(/\s+/g, ' ');

// The timeline is built in Python, whose round() sends a half to the even neighbour (154.5 → 154).
function framesOf(ms) {
  const value = Number((ms * FPS / 1000).toFixed(6));
  const floor = Math.floor(value);
  return value - floor === 0.5 ? floor + floor % 2 : Math.round(value);
}

// `question.reveal` is left out of the comparison: the design of the take overrides the narration's.
export function checkTimeline(manifest, production, story, narration, timeline, { pilot } = {}) {
  const profile = profileFor(manifest.profile);
  const { scenes, segments, cues, captions, questions, durationInFrames: total } = timeline;
  for (const key of ['slug', 'output', 'profile', 'track', 'lesson']) {
    requireQuality(production[key] === manifest[key], 'La producción no coincide con video.json en ' + key);
  }
  requireQuality(production.clarity === true && production.music?.trim(), 'Falta claridad o música de biblioteca');
  requireQuality(production.locucion?.idioma === 'es-ES' && production.locucion.id?.trim(), 'Identifica la voz real es-ES en produccion.json');
  requireQuality(timeline.draft === false && timeline.fps === FPS && frame(total), 'Hace falta el montaje final a 30 fps');
  if (pilot) {
    requireQuality(production.scope === 'piloto' && Array.isArray(pilot) && pilot.length && total >= FPS * 3
      && isDeepStrictEqual(pilot, production.selected) && isDeepStrictEqual(pilot, segments.map(s => s.id)),
    'El piloto no coincide con la selección del diseño');
  } else requireQuality(total >= profile.minTotalSec * FPS && total <= profile.maxTotalSec * FPS, 'Duración fuera del perfil');
  requireQuality(scenes.length === story.scenes.length && scenes.at(-1)?.end === total, 'Faltan escenas o el final no coincide');
  const inside = (n, scene) => frame(n) && n >= scene.from && n < scene.end;
  const byId = new Map();
  for (const [i, scene] of scenes.entries()) {
    const source = story.scenes[i];
    requireQuality(scene.id === source.id && !byId.has(scene.id) && scene.from === (scenes[i - 1]?.end ?? 0)
      && frame(scene.end) && scene.end > scene.from && scene.end - scene.from === scene.durationInFrames,
    'Corte sin continuidad en ' + source.id);
    for (const key of source.requiredCues) requireQuality(inside(cues[key], scene), 'Marca ausente o fuera de escena: ' + key);
    byId.set(scene.id, scene);
  }

  requireQuality(segments.length === narration.segments.length && segments.length > 0, 'Número de tomas distinto al guion');
  const questionFrames = [];
  const wordTimes = [];
  const spoken = [];
  const cards = timeline.intercepts ?? [];
  let cardIndex = 0;
  function verifyWords(take, expected) {
    const times = take.wordFrames;
    requireQuality(times?.length === expected + 1 && times[0] === take.from
      && times.at(-1) === take.from + take.audioFrames, 'Faltan tiempos de palabra o límites de la toma: ' + take.id);
    for (let k = 1; k < times.length; k++) {
      requireQuality(frame(times[k]) && times[k] > times[k - 1], 'Palabra sin duración en ' + take.id + ', posición ' + k);
      wordTimes.push([times[k - 1], times[k]]);
    }
    spoken.push(take.text);
  }
  let previousEnd = 0;
  for (const [i, take] of segments.entries()) {
    const { id, scene, text, question, intercept } = narration.segments[i];
    const parsed = parseSegmentText(text);
    const shot = byId.get(scene);
    const end = take.from + take.audioFrames;
    requireQuality(take.id === id && words(take.text) === parsed.display, 'Toma distinta al guion: ' + id);
    requireQuality(shot && inside(take.from, shot) && take.from >= previousEnd
      && frame(take.audioFrames) && take.audioFrames > 0 && end <= shot.end, 'Toma solapada o fuera de escena: ' + id);
    if (intercept) {
      const card = cards[cardIndex++];
      requireQuality(card?.id === id && words(card.text) === words(intercept.text)
        && inside(card.from, shot) && card.from >= previousEnd
        && card.from + card.durationInFrames === take.from
        && card.durationInFrames >= framesOf(intercept.holdMs)
        && Boolean(card.voice) === Boolean(narration.adversaryVoice), 'Mensaje de simulación fuera de orden: ' + id);
      if (card.voice) {
        const v = card.voice;
        requireQuality(v.id === id + '-intercept' && words(v.text) === words(intercept.text)
          && v.from === card.from + 4 && frame(v.audioFrames) && v.audioFrames > 0
          && v.from + v.audioFrames + 10 <= take.from, 'Voz del mensaje desincronizada: ' + id);
        verifyWords(v, words(v.text).split(' ').length);
      }
    }
    previousEnd = end;
    const times = take.wordFrames;
    verifyWords(take, parsed.displayTokens.length);
    for (const { id: key, displayIndex } of parsed.cues) {
      requireQuality(cues[key] === times[displayIndex], 'Marca fuera de su palabra: ' + key);
    }
    if (!question) continue;
    const q = questions[questionFrames.length];
    const reveal = cues[question.revealAt];
    const countdown = question.countdownMs ?? 5000;
    requireQuality(q?.from === take.from && Object.entries(question).every(([k, v]) => k === 'reveal' || isDeepStrictEqual(q[k], v))
      && q.options.length === 4 && q.answer !== q.trap && q.options[q.answer] && q.options[q.trap] && q.why && q.trapWhy,
    'Pregunta, solución o distractor incoherentes: ' + id);
    requireQuality(countdown >= 5000 && frame(q.count) && q.count >= end
      && reveal === q.count + framesOf(countdown) && inside(reveal, shot)
      && segments[i + 1]?.from >= reveal && cues[q.trapAt ?? q.revealAt] >= reveal,
    'Cuenta atrás incompleta o respuesta adelantada: ' + id);
    questionFrames.push(shot.from);
  }
  requireQuality(questions.length === questionFrames.length && (pilot || questions.length >= profile.examQuestions[0]
    && questions.length <= profile.examQuestions[1]), 'Número de preguntas distinto al guion o al perfil');
  requireQuality(cardIndex === cards.length, 'Mensaje ajeno al guion');
  requireQuality(words(captions.map(c => c.text).join(' ')) === words(spoken.join(' ')),
    'Los subtítulos no reproducen el guion completo');
  let maxCps = 0;
  let wordIndex = 0;
  for (const [i, { a, b, text }] of captions.entries()) {
    const label = 'Subtítulo ' + (i + 1);
    requireQuality(frame(a) && frame(b) && a >= (captions[i - 1]?.b ?? 0) && b <= total && b - a >= 42 && b - a <= 186,
      label + ' solapado, fuera de tiempo o fuera de 1,4–6,2 s');
    const lines = text.split('\n');
    requireQuality(lines.length <= 2 && lines.every(l => l.trim() && [...l].length <= 42), label + ' supera 2 × 42 caracteres o está vacío');
    const cps = [...text].length * FPS / (b - a);
    requireQuality(cps <= 17, label + ' supera 17 caracteres/s');
    const first = wordTimes[wordIndex][0];
    wordIndex += words(text).split(' ').length;
    const last = wordTimes[wordIndex - 1][1];
    requireQuality(Math.abs(a - first) <= 4 && Math.abs(b - last) <= 4, label + ' separado de la voz más de cuatro fotogramas');
    maxCps = Math.max(maxCps, cps);
  }
  for (const q of questions) {
    const reveal = cues[q.revealAt];
    requireQuality(!captions.some(c => c.a < reveal && c.b > q.count), 'Subtítulos durante la cuenta atrás: ' + q.revealAt);
  }
  return { questionFrames, maxCps: Number(maxCps.toFixed(2)) };
}

// Match the actual narration and the options in reading order. Headings and credits can differ.
export function checkTranscript(source, timeline) {
  const transcript = words(source);
  let cursor = 0;
  function match(text, id) {
    const index = transcript.indexOf(words(text), cursor);
    requireQuality(index >= 0, 'Falta texto o se alteró el orden en la transcripción: ' + id);
    cursor = index + words(text).length;
  }
  for (const segment of timeline.segments) {
    const card = timeline.intercepts?.find(c => c.id === segment.id);
    if (card) match(card.text, card.id);
    match(segment.text, segment.id);
    const question = timeline.questions.find(q => q.from === segment.from);
    question?.options.forEach((option, i) => match('ABCD'[i] + '. ' + option, segment.id));
  }
}

// The local export uses plain WebVTT and numbered SRT without styling.
export function checkCaptions(source, expected, label, vtt = false) {
  const blocks = source.replace(/^\uFEFF/, '').replace(/\r\n/g, '\n').trim().split(/\n{2,}/);
  if (vtt) requireQuality(blocks.shift() === 'WEBVTT', label + ' sin cabecera WEBVTT');
  requireQuality(blocks.length === expected.length && blocks.length > 0, label + ' tiene otro número de entradas');
  for (const [i, block] of blocks.entries()) {
    const lines = block.split('\n');
    const error = label + ' no coincide con el montaje en la entrada ' + (i + 1);
    if (!vtt) requireQuality(lines.shift() === String(i + 1), error);
    const times = lines.shift().split(' --> ');
    const cue = expected[i];
    requireQuality(times.length === 2 && lines.join('\n') === cue.text, error);
    times.forEach((time, j) => {
      const match = /^(\d{2}):([0-5]\d):([0-5]\d)([.,])(\d{3})$/.exec(time);
      requireQuality(match && match[4] === (vtt ? '.' : ','), error);
      const ms = (Number(match[1]) * 3600 + Number(match[2]) * 60 + Number(match[3])) * 1000 + Number(match[5]);
      requireQuality(Math.abs(ms - (j ? cue.b : cue.a) * 1000 / FPS) <= 1, error);
    });
  }
}

// Walk top-level boxes only. A title containing "moov" is not a movie header.
export function checkFastStart(readHeader) {
  for (let offset = 0; ; ) {
    const header = readHeader(offset);
    requireQuality(header.length >= 8, 'Falta la cabecera de reproducción del MP4');
    const type = header.toString('ascii', 4, 8);
    requireQuality(type !== 'mdat', 'El MP4 necesita faststart para iniciar la reproducción sin descargarlo entero');
    let size = header.readUInt32BE();
    const extended = size === 1;
    if (extended) {
      requireQuality(header.length >= 16, 'Cabecera MP4 extendida incompleta');
      size = Number(header.readBigUInt64BE(8));
    }
    requireQuality(size >= (extended ? 16 : 8) && Number.isSafeInteger(offset + size), 'Tamaño de bloque MP4 inválido');
    if (type === 'moov') return;
    offset += size;
  }
}

export function checkMedia({ streams, chapters }, packets, timeline, questionFrames) {
  const { durationInFrames: total, scenes } = timeline;
  const one = type => {
    const list = streams.filter(s => s.codec_type === type);
    requireQuality(list.length === 1, 'Se espera una pista de tipo ' + type);
    return list[0];
  };
  const video = one('video'), audio = one('audio'), sub = one('subtitle');
  requireQuality(video.codec_name === 'h264' && video.width === 1920 && video.height === 1080 && video.pix_fmt === 'yuv420p'
    && video.avg_frame_rate === '30/1' && video.r_frame_rate === '30/1' && Number(video.nb_frames) === total
    && [video.color_space, video.color_transfer, video.color_primaries].every(c => c === 'bt709'),
  'Se requiere H.264 1920 × 1080, 30 fps constantes, yuv420p, Rec. 709 y todos los fotogramas');
  requireQuality(audio.codec_name === 'aac' && Number(audio.sample_rate) === 48000 && audio.channels === 2
    && audio.tags?.language === 'spa', 'Se requiere AAC estéreo a 48 kHz en español');
  requireQuality(Number.isFinite(Number(audio.bit_rate)) && Number(audio.bit_rate) > 0, 'Falta la tasa de bits del AAC');
  requireQuality(sub.codec_name === 'mov_text' && sub.tags?.language === 'spa' && sub.disposition?.default === 0
    && sub.disposition.forced === 0, 'Se requiere una pista de subtítulos en español opcional');
  for (const track of [video, audio]) {
    requireQuality(Math.abs(Number(track.start_time)) < 0.0005 && Math.abs(Number(track.duration) - total / FPS) < 0.023,
      'Inicio o duración incorrectos en ' + track.codec_type);
  }
  const pts = packets.map(p => Number(p.pts_time)).sort((a, b) => a - b);
  requireQuality(pts.length === total && pts.every((p, i) => Math.abs(p - i / FPS) < 0.0001)
    && packets.every((p, i) => !i || Number(p.dts_time) > Number(packets[i - 1].dts_time)), 'Discontinuidad en PTS o DTS');
  const keys = new Set(packets.filter(p => p.flags.includes('K')).map(p => Math.round(Number(p.pts_time) * FPS)));
  const starts = new Set(scenes.map(s => s.from));
  let next = 0;
  const result = chapters.map(({ start_time, end_time, tags }) => {
    const start = Math.round(start_time * FPS), end = Math.round(end_time * FPS);
    requireQuality(start === next && end > start && starts.has(start) && keys.has(start) && tags?.title?.trim()
      && Math.abs(start / FPS - start_time) < 0.0015 && Math.abs(end / FPS - end_time) < 0.0015,
    'Capítulo sin título, corte o fotograma clave en ' + start_time + ' s');
    next = end;
    return { title: tags.title, start: Math.floor(start / FPS), frame: start };
  });
  requireQuality(next === total && questionFrames.every(f => result.some(c => c.frame === f)), 'Faltan capítulos del vídeo o de las preguntas');
  return result;
}

export function checkDecode(progress, log, frames) {
  const last = [...progress.matchAll(/^frame=(\d+)/gm)].at(-1);
  requireQuality(Number(last?.[1]) === frames && progress.includes('progress=end'), 'Decodificación incompleta');
  const black = log.match(/black_start:\s*[\d.]+/);
  requireQuality(!black, 'Imagen negra detectada en ' + black?.[0]);
  const summary = log.split('Summary:').at(-1);
  const lufs = Number(summary.match(/\bI:\s*(-?[\d.]+)\s+LUFS/)?.[1]);
  const dbtp = Number(summary.match(/True peak:\s*Peak:\s*(-?[\d.]+)\s+dBFS/)?.[1]);
  requireQuality(Number.isFinite(lufs) && Number.isFinite(dbtp), 'FFmpeg no entregó las mediciones de ebur128 con pico real');
  requireQuality(lufs >= -16.4 && lufs <= -15.6 && dbtp <= -1.5, 'Mezcla fuera de rango: ' + lufs + ' LUFS, ' + dbtp + ' dBTP');
  return { frames, lufs, dbtp };
}

// Compare 48 kHz mono windows. Search beyond the allowed ±1 ms to reject a shifted mix.
export function checkSync(reference, decoded, seconds) {
  const label = ' a los ' + seconds + ' s';
  requireQuality(reference.length === decoded.length && reference.length >= 48000, 'Ventana de audio incompleta' + label);
  let x2 = 0, y2 = 0;
  for (let i = 0; i < reference.length; i++) {
    x2 += reference[i] * reference[i];
    y2 += decoded[i] * decoded[i];
  }
  const scale = Math.sqrt(x2 * y2);
  requireQuality(scale > 0, 'No se puede medir sincronía en silencio' + label);
  let lagSamples = 0, best = -Infinity;
  for (let lag = -96; lag <= 96; lag++) {
    let dot = 0;
    const end = Math.min(reference.length, reference.length - lag);
    for (let i = Math.max(0, -lag); i < end; i++) dot += reference[i] * decoded[i + lag];
    if (dot > best) {
      best = dot;
      lagSamples = lag;
    }
  }
  const correlation = best / scale;
  requireQuality(Math.abs(lagSamples) <= 48 && correlation > 0.98,
    'Desajuste WAV/AAC' + label + ' (' + lagSamples + ' muestras, correlación ' + correlation.toFixed(5) + ')');
  return { seconds, lagSamples, correlation: Number(correlation.toFixed(6)) };
}
