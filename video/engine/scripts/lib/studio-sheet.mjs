// Keep the human checklist private. Never reuse editorial approval or overwrite a reviewer's notes.
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join, relative, sep } from 'node:path';
import { checkDestination, read, safe } from './studio.mjs';
import { requireQuality as check } from './blender-quality.mjs';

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

export function fillSheet({ template, control, review, script, takes, diction, stats, day }) {
  const { media: m, run, project: p, scope } = control;
  const manifest = script.manifest;
  const voice = Object.values(takes)[0];
  const pending = Object.keys(control.voiceAlerts);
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
      control.evidence.blender + ' · CPU · Norte, ' + voice.threads + ' hilos, límite de lote ' + voice.batchLimit + '.',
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
      (pending.length ? 'Pendientes en ' + pending.join(', ') : 'Sin alertas automáticas') +
      '. Faltan la escucha completa y el contraste de niveles.',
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
    .replace('Copia esta ficha en la carpeta local de entrega. ', '')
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
  const text = fillSheet({
    template,
    control,
    review,
    script: read(sources.script),
    takes: read(sources.takes),
    diction,
    stats,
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
