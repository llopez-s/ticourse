// Keep the human checklist private. Never reuse editorial approval or overwrite a reviewer's notes.
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join, relative, sep } from 'node:path';
import { checkDestination, read, safe } from './studio.mjs';
import { requireQuality as check } from './blender-quality.mjs';
import { varietyFigures, varietyWarnings } from './studio-plan.mjs';
import { voiceName } from './studio-voice.mjs';

const plain = (value) =>
  String(value ?? 'pendiente')
    .replace(/[\r\n|]/g, ' ')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;');
const local = (from, to) => relative(from, to).split(sep).map(encodeURIComponent).join('/');

const number = (value, places = 3) =>
  Number.isFinite(value)
    ? new Intl.NumberFormat('es-ES', { maximumFractionDigits: places, useGrouping: false }).format(value)
    : 'pendiente';
const counted = (n, one, many) => n + ' ' + (n === 1 ? one : many);
function motionTable(motion) {
  const rows = motion?.samples?.filter((r) => r.fading || r.support === null);
  if (!rows?.length) return [];
  const key = (r) => [r.frame, r.model, r.pose].join(':');
  const native = new Map((motion.fullResolution ?? []).map((r) => [key(r), r]));
  return [
    '### Cambios de pose con poca señal a 480 px',
    '',
    'Los fotogramas se numeran desde cero. El porcentaje mide los píxeles activos que cambian en el sentido esperado. Confirma la intención de cada pausa.',
    '',
    '| Fotograma | Maqueta y pose | Medición a 1080p | Observación visual |',
    '| ---: | --- | --- | --- |',
    ...rows.map((r) => {
      const match = native.get(key(r));
      const info = r.fading
        ? 'Entrada gradual. Revisar'
        : match?.verified
          ? match.pixels + ' píxeles · ' + number(match.support * 100, 2) + ' %'
          : match?.samePose
            ? 'Guías iguales. Revisar pausa'
            : 'Señal insuficiente. Revisar';
      return '| ' + r.frame + ' | ' + plain(r.model) + ' · ' + r.pose + ' | ' + info + ' | |';
    }),
    '',
  ];
}

// The stillness row only warns. It stays «pendiente» while a span over 10 s lies outside the exempt ones,
// except on a version 1 master: measured too, but only informative (it has no directed motion).
export function stillnessRow(stillness) {
  if (!stillness?.summary) return 'Sin medición de quietud. Vuelve a ejecutar qa.';
  const { pct, longest, overTen } = stillness.summary;
  const ntp = stillness.reference?.ntp;
  const text =
    number(pct, 1) +
    ' % quieto · tramo más largo ' +
    number(longest, 1) +
    ' s · ' +
    counted(stillness.compositions, 'composición distinta', 'composiciones distintas') +
    (ntp ? ' · NTP ' + number(ntp.pct, 1) + ' % / ' + number(ntp.longest, 1) + ' s' : '');
  const spans = counted(
    overTen?.length ?? 0,
    'tramo de más de 10 s fuera de lo exento',
    'tramos de más de 10 s fuera de lo exento'
  );
  if (stillness.informative) return 'Informativo (versión 1) · ' + text + ' · ' + spans + '.';
  return stillness.pending
    ? 'Pendiente · ' + text + ' · ' + spans + '. Justifícalo o corrígelo.'
    : text + '. Sin tramos de más de 10 s fuera de lo exento.';
}

/** What acento.json measured, and who heard the rest. `null` when it belongs to another version of the voice. */
export function accentRow(accent) {
  if (!accent) return 'Sin medición de acento de esta versión. Vuelve a ejecutar alinear.';
  const rows = Object.entries(accent);
  const sum = (key) => rows.reduce((n, [, r]) => n + (r[key]?.length ?? r[key] ?? 0), 0);
  const ids = (list) => (list.length ? list.map(([uid]) => uid).join(', ') : 'ninguna');
  return (
    sum('judged') +
    ' ces y zetas medidas de ' +
    sum('letters') +
    ' · ' +
    sum('seseo') +
    ' con seseo · dudosas en ' +
    ids(rows.filter(([, r]) => r.doubtful?.length)) +
    ' · tomas sin medir: ' +
    ids(rows.filter(([, r]) => !r.judged))
  );
}

/** Answers saved with «dudas --respuestas». They only count for the exact WAV that this master uses. */
export function heardRow(pending, takes, answers = {}) {
  const now = Object.entries(answers).filter(([uid, r]) => takes[uid]?.sha256 === r.sha256);
  const said = (what) => now.filter(([, r]) => r.decision === what).map(([uid]) => uid);
  const left = pending.filter((uid) => !now.some(([id]) => id === uid));
  return [
    counted(pending.length, 'toma con alerta', 'tomas con alerta'),
    'con «vale» de una persona: ' + (said('vale').join(', ') || 'ninguna'),
    'por repetir: ' + (said('repetir').join(', ') || 'ninguna'),
    'sin escuchar: ' + (left.join(', ') || 'ninguna'),
  ].join(' · ');
}

function varietyRows(scenes, version) {
  if (version < 2) return ['No aplica a un diseño de la versión 1.', 'No aplica a un diseño de la versión 1.'];
  const { models, wanted, steps, moving, warnings } = varietyFigures(scenes);
  const all = [...varietyWarnings(scenes, version), ...warnings];
  const still = scenes.flatMap((s) => (s.art?.beats ?? []).filter((b) => b.still)).length;
  return [
    (all.length ? all.join('; ') + '. Anotar el motivo de cada uno' : 'Ningún aviso') +
      ' · ' +
      counted(still, 'imagen marcada como tal', 'imágenes marcadas como tales') +
      '.',
    counted(models, 'maqueta distinta', 'maquetas distintas') +
      ', mínimo ' +
      wanted +
      ' · ' +
      moving +
      ' de ' +
      steps +
      ' pasos con acción 3D. Anotar cuántas maquetas son nuevas.',
  ];
}

export function fillSheet({ template, control, review, script, takes, diction, stats, day, accent, answers, version = 1 }) {
  const { media: m, run, project: p, scope } = control;
  const manifest = script.manifest;
  const voice = Object.values(takes)[0];
  const pending = Object.keys(control.voiceAlerts);
  const [variety, models] = varietyRows(script.scenes, version);
  const moods = Object.entries(takes).filter(([, t]) => t.emocion);
  const fields = {
    'Episodio, pista, lección y perfil': [script.title, m.slug, manifest.track, manifest.lesson, manifest.profile].join(
      ' · '
    ),
    'Versión del guion, fecha y fuentes contrastadas':
      script.sourceHash + ' · Anotar la fecha y las fuentes contrastadas.',
    'Encargo y alcance de producción, subida e integración':
      scope + ' local. Sin subida ni integración desde el estudio.',
    'Voz real, procedencia, versión, léxico y referencia':
      [m.voice, voice.modelo, voice.lang, voice.reference].join(' · ') +
      (moods.length ? ' · Emociones: ' + moods.map(([uid, t]) => uid + ' ' + t.emocion).join(', ') : '') +
      ' · Revisar el léxico y las intervenciones secundarias.',
    'Blender, escenas, música, créditos y licencias':
      control.evidence.blender +
      ' · ' +
      counted(script.scenes.length, 'escena', 'escenas') +
      ' · ' +
      script.music +
      ' · Cotejar créditos y licencia.',
    'Fecha de revisión, responsable y SHA-256 del MP4':
      day + ' UTC · prueba automática · ' + m.renderedHash + ' · Anotar responsable y fecha de revisión humana.',
    'Versión de Blender, CPU o GPU, hilos y lote de voz':
      control.evidence.blender + ' · CPU · ' + voiceName(m.voice) + ', ' + voice.threads + ' hilos, límite de lote ' + voice.batchLimit + '.',
    'Trabajo en frío, en caliente, espera por memoria y cola':
      'Ejecución ' +
      run +
      ' · ' +
      number(stats.seconds) +
      ' s de cálculo y esperas, ' +
      number(stats.waitSeconds) +
      ' s de espera por recursos y ' +
      number(stats.queueSeconds) +
      ' s en cola. Indicar el estado inicial de la caché.',
    'Pico de memoria y almacenamiento, reutilización y correcciones':
      number(stats.peakMiB) +
      ' MiB de RAM · ' +
      number(stats.writeMiB) +
      ' MiB escritos · ' +
      stats.reused +
      ' reutilizados, ' +
      stats.built +
      ' nuevos. Anotar los cambios.',
    'Alertas de voz revisadas, comparación a igual sonoridad y dispositivo de escucha':
      heardRow(pending, takes, answers) + '. Faltan la escucha completa y el contraste de niveles.',
    'Acento: ces y zetas medidas y con seseo (`acento.json`), tomas «sin medir» y quién las escuchó': accentRow(accent),
    'Variedad: avisos «Variedad · …» de `validar` (ninguno, o el motivo de cada uno), imágenes marcadas como tales':
      variety,
    'Maquetas distintas y mínimo pedido, cuántas son nuevas y pasos con acción 3D, frente a NTP (14 maquetas en 5:18)':
      models,
    'Fotogramas de lectura, pausas, capítulos y reapertura del editable y del visor':
      counted(p.samples.length, 'render reabierto', 'renders reabiertos') +
      ', ' +
      counted(m.chapters.length, 'capítulo', 'capítulos') +
      ', ' +
      counted(review.practiceCount, 'pregunta ensayada', 'preguntas ensayadas') +
      '. Anchos ' +
      review.widths.join(' y ') +
      ' px con subtítulos.',
    'Quietud: % quieto, tramo más largo, composiciones distintas, frente a NTP 43 % / 14,3 s': stillnessRow(
      control.frames?.stillness
    ),
  };
  const rendered = template
    .replace('Copia esta ficha en la carpeta local de entrega. Si `revisar` ya la ha creado, completa esa y no abras otra. ', '')
    .split('\n')
    .map((line) => {
      const row = line.match(/^\|\s*([^|]+?)\s*\|\s*\|\s*$/);
      return row && Object.hasOwn(fields, row[1]) ? '| ' + row[1] + ' | ' + plain(fields[row[1]]) + ' |' : line;
    })
    .join('\n');
  const facts = [
    '## Evidencia de esta copia',
    '',
    'Comprobación automática. El navegador reprodujo el archivo en silencio. La ficha queda pendiente de revisión humana.',
    '',
    '- ' +
      m.frames +
      ' fotogramas a 30 fps. ' +
      m.captions +
      ' subtítulos, máximo de ' +
      number(m.maxCps) +
      ' caracteres/s y ' +
      counted(review.maxLines, 'línea', 'líneas') +
      '.',
    '- AAC a ' +
      number(m.audioKbps) +
      ' kb/s. ' +
      number(m.lufs) +
      ' LUFS y ' +
      number(m.dbtp) +
      ' dBTP en el archivo decodificado.',
    '- Desfase con el WAV en muestras a 48 kHz · ' +
      m.sync.map((r) => r.seconds + ' s → ' + r.lagSamples).join(' · ') +
      '.',
    '- Navegador ' +
      plain(review.browser) +
      ' · ' +
      review.cues +
      ' subtítulos observados y ' +
      counted(review.dropped, 'descarte', 'descartes') +
      ' de presentación.',
    '- [Control de esta versión](control.json), [reproducción](reproduccion.json) y [análisis de voz](diccion.json).',
    ...(/^[a-f0-9]{20}$/.test(review.readings?.id ?? '')
      ? [
          '- [Lectura de los ' +
            review.readings.blocks +
            ' bloques a 480 y 800 px](../../lecturas/' +
            review.readings.id +
            '/index.html).',
        ]
      : []),
    '',
    ...motionTable(control.frames?.motion),
    ...(control.evidence.listening
      ? [
          '### Pasajes para cotejar la voz, la mezcla WAV y el AAC',
          '',
          'El fotograma final de cada intervalo queda excluido. La sonoridad de voz se mide duplicando el canal mono, antes de añadir la música y los efectos.',
          '',
          '| Pasaje | Fotogramas | Tiempo de inicio y fin (s) | Voz (LUFS) | Observación de escucha |',
          '| --- | ---: | ---: | ---: | --- |',
          ...control.evidence.listening.points.map(
            (p) =>
              '| ' +
              plain(p.label) +
              ' | ' +
              p.start +
              '–' +
              p.end +
              ' | ' +
              number(p.start / 30) +
              '–' +
              number(p.end / 30) +
              ' | ' +
              (p.lufs == null ? '—' : number(p.lufs)) +
              ' | |'
          ),
          '',
          '### Dicción',
          '',
        ]
      : []),
    '| Toma | Alertas pendientes de escucha | Inicio aproximado del ASR → inicio ajustado en la toma (s) |',
    '| --- | --- | --- |',
    ...Object.entries(diction).map(
      ([id, t]) =>
        '| ' +
        plain(id) +
        ' | ' +
        plain(t.flags.join(', ') || 'Sin aviso') +
        ' | ' +
        plain(t.adjustedStarts?.map((x) => x.word + ' ' + number(x.raw) + ' → ' + number(x.onset)).join(', ') || '—') +
        ' |'
    ),
  ];
  return rendered.trimEnd() + '\n\n' + facts.join('\n') + '\n';
}

export async function saveReview({ root, home, folder, review, hash }) {
  const control = read(join(home, 'control.json'));
  check(
    control.technical === 'verificado' &&
      safe(control.run) &&
      control.scope === control.media.scope &&
      review.complete &&
      !review.preview &&
      review.ended &&
      review.extracted &&
      review.audioMuted &&
      review.sha256 === control.media.renderedHash &&
      /^[a-f0-9]{64}$/.test(review.sha256),
    'La ficha necesita una reproducción completa del mismo máster'
  );
  if (!control.evidence) return null; // Previous versions can be viewed, or inspected again via qa.
  const log = join(home, 'logs', control.run);
  const delivery = join(home, 'entrega/blender');
  const dir = join(folder, 'fichas', control.run + '-' + review.sha256.slice(0, 12));
  checkDestination(home, dir);
  const sources = {
    script: join(delivery, 'guion.json'),
    score: join(delivery, 'montaje.json'),
    diction: join(log, 'diccion.json'),
    takes: join(log, 'tomas.json'),
  };
  for (const [k, file] of Object.entries(sources)) {
    check((await hash(file)) === control.evidence[k], 'Material posterior al control. Vuelve a ejecutar qa · ' + k);
  }
  const stats = read(join(log, 'resumen.json'));
  check(stats.run === control.run && stats.state === 'complete', 'Falta el cierre de la ejecución verificada');
  const docs = join(root, 'video/engine/docs');
  const template = readFileSync(join(docs, 'ficha-calidad.md'), 'utf8').replace(
    /\]\((produccion-blender\.md|estudio-local\.md)/g,
    (_, name) => '](' + local(dir, join(docs, name))
  );
  const diction = read(sources.diction);
  // The accent has no hash of its own: it is written together with the diction, so both must be of this version.
  const beside = (name) => (existsSync(join(home, name)) ? read(join(home, name)) : undefined);
  const live = join(home, 'diccion.json');
  const sameVoice = existsSync(live) && (await hash(live)) === control.evidence.diction;
  const text = fillSheet({
    template,
    control,
    review,
    script: read(sources.script),
    takes: read(sources.takes),
    diction,
    stats,
    accent: sameVoice ? beside('acento.json') : undefined,
    answers: beside('escucha.json'),
    version: beside('plan.json')?.designVersion ?? 1,
    day: new Date().toISOString().slice(0, 10),
  });
  mkdirSync(dir, { recursive: true });
  for (const [name, value] of Object.entries({
    'control.json': control,
    'diccion.json': diction,
    'reproduccion.json': review,
    'ficha-calidad.md': text,
  })) {
    const file = join(dir, name);
    if (!existsSync(file))
      writeFileSync(file, typeof value === 'string' ? value : JSON.stringify(value, null, 2) + '\n', { flag: 'wx' });
  }
  return join(dir, 'ficha-calidad.md');
}
