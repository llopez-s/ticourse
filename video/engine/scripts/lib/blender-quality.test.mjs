import assert from 'node:assert/strict';
import test from 'node:test';
import { checkCaptions, checkDecode, checkFastStart, checkMedia, checkSync, checkTimeline, checkTranscript } from './blender-quality.mjs';

function example() {
  const manifest = { slug: 'mini', output: 'mini', profile: 'caso-yt', track: 'opo', lesson: 'op1m1' };
  const production = { ...manifest, clarity: true, music: 'pista.mp3', locucion: { id: 'norte', idioma: 'es-ES' } };
  const story = { scenes: [] };
  const narration = { segments: [] };
  const t = { fps: 30, durationInFrames: 7200, draft: false, scenes: [], segments: [], captions: [], questions: [], cues: {} };
  for (let i = 0; i < 3; i++) {
    const id = 's' + i, from = i * 2400, revealAt = 'ok-' + i, trapAt = 'error-' + i;
    const question = { options: ['A', 'B', 'C', 'D'], answer: 0, trap: 2, why: 'Es A', trapWhy: 'Se confunde con C', revealAt, trapAt };
    story.scenes.push({ id, requiredCues: [revealAt, trapAt] });
    t.scenes.push({ id, from, end: from + 2400, durationInFrames: 2400 });
    t.questions.push({ ...structuredClone(question), from, count: from + 75 });
    t.cues[revealAt] = from + 225;
    t.cues[trapAt] = from + 255;
    narration.segments.push({ id, scene: id, text: '<curious> ¿[IP|i pe]?', question },
      { id: id + 'b', scene: id, text: '{' + revealAt + '}A. {' + trapAt + '}Descarta C.' });
    for (const [k, text, start] of [[id, '¿IP?', from], [id + 'b', 'A. Descarta C.', from + 225]]) {
      const wordFrames = k === id ? [start, start + 60] : [start, start + 30, start + 45, start + 60];
      t.segments.push({ id: k, text, from: start, audioFrames: 60, wordFrames });
      t.captions.push({ a: start, b: start + 60, text });
    }
  }
  return { production, narration, t, check: () => checkTimeline(manifest, production, story, narration, t) };
}

test('la entrega se deriva del perfil, las escenas y el texto visible, sin fijar las cifras de NTP', () => {
  assert.deepEqual(example().check(), { questionFrames: [0, 2400, 4800], maxCps: 7 });
});

for (const [reason, change, error] of [
  ['borrador', ({ t }) => { t.draft = true; }, /montaje final/],
  ['pista equivocada', ({ production }) => { production.track = 'gcti'; }, /track/],
  ['voz sin identificar', ({ production }) => { delete production.locucion; }, /voz real/],
  ['hueco en el montaje', ({ t }) => t.scenes[1].from++, /continuidad/],
  ['marca ausente', ({ t }) => { delete t.cues['ok-0']; }, /Marca/],
  ['marca desincronizada', ({ t }) => t.cues['error-0']++, /palabra/],
  ['palabra de duración cero', ({ t }) => { t.segments[1].wordFrames[1] = 225; }, /sin duración/],
  ['subtítulo tardío', ({ t }) => { t.captions[1].a += 5; }, /cuatro fotogramas/],
  ['palabra perdida', ({ t }) => { t.segments[0].text = '¿I?'; }, /guion/],
  ['respuesta distinta', ({ t }) => t.questions[0].answer++, /solución/],
  ['cuenta demasiado corta', ({ t }) => t.questions[0].count++, /Cuenta/],
  ['respuesta en subtítulos antes de tiempo', ({ t }) => t.captions[1].a--, /cuenta atrás/],
  ['lectura rápida', ({ narration, t }) => {
    const text = '¿Qué duración tiene esta respuesta?';
    narration.segments[0].text = t.segments[0].text = t.captions[0].text = text;
    t.segments[0].wordFrames = [0, 10, 20, 30, 40, 60];
  }, /17 caracteres/],
  ['entrada demasiado corta', ({ t }) => { t.captions[0].b = 41; }, /fuera de/],
  ['texto que excede dos líneas', ({ t }) => { t.captions[1].text = 'A.\nDescarta\nC.'; }, /2 × 42/],
]) test('se detiene ante ' + reason, () => {
  const data = example();
  change(data);
  assert.throws(data.check, error);
});

test('VTT y SRT deben coincidir con el fotograma y el texto, también en Windows', () => {
  const expected = [{ a: 10, b: 70, text: 'Una\nfrase.' }];
  const vtt = '\uFEFFWEBVTT\r\n\r\n00:00:00.333 --> 00:00:02.333\r\nUna\r\nfrase.\r\n';
  const srt = '1\n00:00:00,333 --> 00:00:02,333\nUna\nfrase.';
  checkCaptions(vtt, expected, 'VTT', true);
  checkCaptions(srt, expected, 'SRT');
  for (const bad of [srt.replace('Una', 'Otra'), srt.replace('02,333', '02,367'), srt + '\n\n' + srt]) {
    assert.throws(() => checkCaptions(bad, expected, 'MP4'), /MP4/);
  }
  assert.throws(() => checkCaptions(vtt.slice(2), expected, 'VTT', true), /WEBVTT/);
});

test('la transcripción permite otros títulos pero conserva las opciones y su orden', () => {
  const { t } = example();
  const txt = 'Pregunta\n¿IP?\nA. A\nB. B\nC. C\nD. D\nA. Descarta C.\n'.repeat(3);
  checkTranscript(txt, t);
  assert.throws(() => checkTranscript(txt.replace('B. B', 'B. C'), t), /transcripción/);
});

test('una mezcla con la misma duración puede haberse desplazado o perdido el sonido', () => {
  const wave = Int16Array.from({ length: 48000 }, (_, i) => 15000 * Math.sin(i * i / 8300));
  const shift = n => Int16Array.from(wave, (_, i) => wave[i - n] ?? 0);
  assert.equal(checkSync(wave, wave, 1).lagSamples, 0);
  assert.equal(checkSync(wave, shift(48), 1).lagSamples, 48);
  assert.throws(() => checkSync(wave, shift(49), 1), /Desajuste/);
  assert.throws(() => checkSync(wave, new Int16Array(wave.length), 1), /silencio/);
});

test('faststart requiere moov antes de los datos aunque otro bloque contenga la misma palabra', () => {
  const check = hex => {
    const data = Buffer.from(hex, 'hex');
    checkFastStart(offset => data.subarray(offset, offset + 16));
  };
  const free = '0000000c667265656d6f6f76', moov = '000000086d6f6f76', mdat = '000000086d646174';
  check(free + moov + mdat);
  check('00000001667265650000000000000010' + moov + mdat);
  assert.throws(() => check(free + mdat + moov), /faststart/);
  assert.throws(() => check('0000000166726565'), /incompleta/);
  assert.throws(() => check('0000000066726565'), /inválido/);
  assert.throws(() => check(free), /Falta la cabecera/);
});

test('un capítulo de pregunta requiere un acceso real y los fotogramas pueden usar B-frames', () => {
  const props = { start_time: '0', duration: '1', tags: { language: 'spa' } };
  const video = { ...props, codec_type: 'video', codec_name: 'h264', width: 1920, height: 1080, pix_fmt: 'yuv420p',
    color_space: 'bt709', color_transfer: 'bt709', color_primaries: 'bt709', nb_frames: '30', avg_frame_rate: '30/1', r_frame_rate: '30/1' };
  const audio = { ...props, codec_type: 'audio', codec_name: 'aac', sample_rate: '48000', channels: 2, bit_rate: '255103' };
  const sub = { ...props, codec_type: 'subtitle', codec_name: 'mov_text', disposition: { default: 0, forced: 0 } };
  const chapters = [{ start_time: '0', end_time: '0.5', tags: { title: 'Inicio' } },
    { start_time: '0.5', end_time: '1', tags: { title: 'Pregunta' } }];
  const packets = Array.from({ length: 30 }, (_, i) => ({ pts_time: i / 30, dts_time: (i - 2) / 30, flags: i % 15 ? '' : 'K' }));
  [packets[1].pts_time, packets[2].pts_time] = [packets[2].pts_time, packets[1].pts_time];
  const check = () => checkMedia({ streams: [video, audio, sub], chapters }, packets,
    { durationInFrames: 30, scenes: [{ from: 0 }, { from: 15 }] }, [15]);
  assert.equal(check()[1].frame, 15);
  audio.bit_rate = 'N/A';
  assert.throws(check, /tasa de bits/);
  audio.bit_rate = '255103';
  sub.disposition.forced = 1;
  assert.throws(check, /opcional/);
  sub.disposition.forced = 0;
  audio.duration = '0.9';
  assert.throws(check, /duración/);
  audio.duration = '1';
  packets[15].flags = '';
  assert.throws(check, /fotograma clave/);
  packets[6].pts_time = packets[7].pts_time;
  assert.throws(check, /PTS/);
});

test('el control depende de la decodificación completa y de las mediciones del AAC', () => {
  const progress = 'frame=15\nframe=30\nprogress=end\n';
  const log = 'Summary:\n I: -16.0 LUFS\n True peak:\n Peak: -4.4 dBFS';
  assert.deepEqual(checkDecode(progress, log, 30), { frames: 30, lufs: -16, dbtp: -4.4 });
  assert.throws(() => checkDecode(progress, log, 31), /incompleta/);
  assert.throws(() => checkDecode(progress, 'black_start:0.1\n' + log, 30), /negra/);
  assert.throws(() => checkDecode(progress, '', 30), /ebur128/);
  assert.throws(() => checkDecode(progress, log.replace('-16.0', '-16.5'), 30), /LUFS/);
  assert.throws(() => checkDecode(progress, log.replace('-4.4', '-1.4'), 30), /dBTP/);
});

test('la segunda voz se coteja con el mensaje antes de la respuesta, también en subtítulos', () => {
  const { narration, t, check } = example();
  const id = 's2c', from = 5200;
  narration.adversaryVoice = { voice:'sapi/Microsoft Pablo' };
  const intercept = { text:'Mensaje de prueba.', holdMs:3500 };
  narration.segments.push({ id, scene:'s2', text:'Respuesta.', intercept });
  const voice = { id:id+'-intercept', text:intercept.text, from:5204, audioFrames:60, wordFrames:[5204,5224,5244,5264] };
  const card = { ...intercept, id, from, durationInFrames:105, voice };
  t.intercepts = [card];
  t.segments.push({ id, text:'Respuesta.', from:5305, audioFrames:60, wordFrames:[5305,5365] });
  t.captions.push({ a:5204,b:5264,text:voice.text },{ a:5305,b:5365,text:'Respuesta.' });
  check();
  const transcript = t.segments.flatMap(s=>s.id===id?[card.text,s.text]:
    t.questions.some(q=>q.from===s.from)?[s.text,'A. A B. B C. C D. D']:[s.text]).join(' ');
  checkTranscript(transcript,t);
  assert.throws(()=>checkTranscript(transcript.replace(card.text,''),t),/transcripción/);
  card.from++;
  assert.throws(check,/fuera de orden/);
  card.from--;
  voice.audioFrames=110;
  assert.throws(check,/desincronizada/);
  voice.audioFrames=60;
  t.captions.splice(-2,1);
  assert.throws(check,/guion completo/);
});

test('la revelación del diseño manda sobre la del guion sin invalidar la entrega', () => {
  const { narration, t, check } = example();
  narration.segments[0].question.reveal = { motion: { clip: 'abre' } };
  t.questions[0].reveal = { still: true, stillWhy: 'La respuesta se lee sobre la maqueta' };
  check();
  t.questions[0].why = 'Otra';
  assert.throws(check, /Pregunta, solución/);
});

test('la cuenta atrás se redondea como al montar la línea de tiempo', () => {
  // alignment.timeline: round(5150 * 0.03) = round(154.5) = 154, to the even neighbour.
  const { narration, t, check } = example();
  narration.segments[0].question.countdownMs = 5150;
  t.questions[0].countdownMs = 5150;
  t.questions[0].count = t.cues['ok-0'] - 154;
  check();
  t.questions[0].count += 2;
  assert.throws(check, /Cuenta atrás/);
});
