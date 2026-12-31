// What a finished studio episode needs to reach YouTube and its lesson. Pure pieces: no network, nothing written here.
import { createHash } from 'node:crypto';
import { existsSync, readFileSync } from 'node:fs';
import { basename, join } from 'node:path';
import { read } from './studio.mjs';
import { requireQuality as check } from './blender-quality.mjs';

export const NORTE_CREDIT =
  'Locución sintética en español de España con la voz Norte, creada con Qwen3-TTS de Qwen Team.';
export const PENDING = 'PENDIENTE';
const WORDS = ['ninguna', 'una', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez'];

const lf = (text) => text.replace(/\r\n/g, '\n');
export const sha256 = (data) => createHash('sha256').update(data).digest('hex');

/** The delivery that `revisar` accepted, with the hash of the MP4 checked again. */
export function verifiedDelivery(episode, slug) {
  const file = join(episode, 'control.json');
  check(existsSync(file), 'Falta control.json. Termina «producir» y «revisar» del episodio');
  const control = read(file);
  check(
    control.technical === 'verificado' && control.scope === 'episodio' && control.media.slug === slug,
    'El control no es el de un episodio verificado'
  );
  const at = (name) => join(episode, 'entrega', name);
  const files = {
    video: at(slug + '.mp4'),
    vtt: at(slug + '-captions.vtt'),
    poster: at(slug + '-poster.png'),
    transcript: at(slug + '-transcript.txt'),
  };
  for (const path of Object.values(files)) check(existsSync(path), 'Falta ' + path);
  const sha = sha256(readFileSync(files.video));
  check(sha === control.media.renderedHash, 'El MP4 no es el revisado · ' + sha);
  for (const path of [files.vtt, files.transcript]) {
    const name = basename(path);
    const expected = control.study?.files?.[name];
    check(!expected || sha256(readFileSync(path)) === expected, 'Ese archivo no es el de la entrega revisada · ' + name);
  }
  const script = read(at('blender/guion.json'));
  const questions = script.scenes.flatMap((s) => s.takes).filter((t) => t.question).length;
  return { control, files, sha, script, questions };
}

const stamp = (s) => `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(Math.floor(s) % 60).padStart(2, '0')}`;
export const chapterLines = (chapters) => chapters.map((c) => `${stamp(c.start)} ${c.title}`).join('\n');

const musicCredit = (file) => {
  const [title, author] = file.replace(/\.[^.]+$/, '').split(' - ');
  return `Música «${title}»` + (author ? `, de ${author}.` : '.');
};

/** First draft of ficha-subida.md. Only the summary is left to write: the rest comes from the episode. */
export function uploadSheet({ title, youtubeTitle, chapters, questions, music, notice, hashtags, tags, playlist }) {
  const asked = WORDS[questions] ?? questions;
  return `# YouTube · ${title}

## Título

${youtubeTitle}

## Descripción

${PENDING}: el caso en dos o tres frases y lo que se aprende con él.

${questions ? `Hay ${asked} ${questions === 1 ? 'pregunta' : 'preguntas'} tipo test. Pausa el vídeo para resolver${questions === 1 ? 'la' : 'las'} a tu ritmo.\n\n` : ''}Capítulos
${chapterLines(chapters)}

${NORTE_CREDIT}
Maquetas y animación 3D realizadas en Blender con asistencia de IA.
${musicCredit(music)}

${notice}

${hashtags}

## Etiquetas

${tags.join(', ')}

## Ajustes

- Canal Alertópolis. Visibilidad privada para revisión.
- Lista «${playlist}».
- Voz sintética declarada. Audio y subtítulos en español.
- Vídeo: ${PENDING}
`;
}

/** Chapters and version of this delivery in a sheet that may already have a person's text. */
export function refreshSheet(text, chapters, delivery) {
  const md = lf(text);
  check(/\nCapítulos\n[\s\S]*?\n\n/.test(md) && /\n- Vídeo[^\n]*/.test(md), 'A la ficha de subida le faltan los capítulos o la línea «- Vídeo»');
  return md
    .replace(/\nCapítulos\n[\s\S]*?\n\n/, () => `\nCapítulos\n${chapterLines(chapters)}\n\n`)
    .replace(/\n- Vídeo[^\n]*/, () => `\n- Vídeo${delivery}`);
}

export function readSheet(text) {
  const md = lf(text);
  const section = (name) => {
    const found = md.split(`\n## ${name}\n`)[1];
    check(found !== undefined, 'A la ficha de subida le falta el apartado ' + name);
    return found.split('\n## ')[0].trim();
  };
  return {
    title: section('Título'),
    description: section('Descripción'),
    tags: section('Etiquetas')
      .split(',')
      .map((t) => t.trim())
      .filter(Boolean),
  };
}

/** YouTube's limits and the house rules, all the problems at once. */
export function uploadProblems(meta, chapters, seconds, { titleMax, tagsMax, tagsLength }) {
  const out = [];
  if (!meta.title || meta.title.length > titleMax) out.push(`título de ${meta.title.length} caracteres, máximo ${titleMax}`);
  if (Buffer.byteLength(meta.description) > 5000) out.push('descripción de más de 5000 bytes');
  if (/https?:\/\/|www\./i.test(meta.description)) out.push('la descripción lleva un enlace');
  if (/[<>]/.test(meta.title + meta.description)) out.push('YouTube no admite < ni >');
  if ((meta.title + meta.description + meta.tags).includes(PENDING)) out.push('queda texto pendiente de escribir');
  if (tagsLength(meta.tags) > tagsMax) out.push(`etiquetas de ${tagsLength(meta.tags)} caracteres, máximo ${tagsMax}`);
  if (!(meta.description + '\n\n').includes(`Capítulos\n${chapterLines(chapters)}\n\n`))
    out.push('los capítulos no son los de la entrega: repite --preparar');
  if (chapters.length < 3 || Math.floor(chapters[0].start) !== 0) out.push('YouTube pide tres capítulos y que el primero empiece en 00:00');
  const ends = [...chapters.slice(1).map((c) => c.start), seconds];
  for (const [i, c] of chapters.entries()) if (ends[i] - c.start < 10) out.push('capítulo de menos de 10 s: ' + c.title);
  return out;
}

/** The transcript of the web says where it comes from, and sets the options of each question apart. */
export function publicTranscript(text, { title, context, notice, questions }) {
  const source = lf(text);
  const head = `${title}\nAlertópolis\n\n`;
  check(source.startsWith(head), 'La transcripción no empieza como se espera');
  let found = 0;
  const body = source.slice(head.length).replace(/\n(A\. .*(?:\n[B-F]\. .*)+)\n/g, (_, options) => {
    found += 1;
    return `\n\n${options.replace(/^/gm, '  ')}\n\n`;
  });
  check(found === questions, `La transcripción trae ${found} preguntas y el guion ${questions}`);
  return `${title}\nAlertópolis · ${context}\n${notice}\n${NORTE_CREDIT}\n\n${body.replace(/^\n+/, '')}`;
}

const quote = (text) => `'${text.replaceAll('\\', '\\\\').replaceAll("'", "\\'")}'`;

/**
 * Lesson source with the video and its chapters at the end of the blocks. `first` puts them before the videos the
 * lesson already has: a first part made after the second one is still watched first.
 */
export function insertVideo(source, { lesson, slug, title, youtube, first, helper }) {
  check(!source.includes(`videos/${slug}-`), 'La lección ya tiene este vídeo');
  let text = lf(source);
  const at = text.search(new RegExp(`\\n *id: '${lesson}',\\n *sectionId: `));
  check(at >= 0, 'No encuentro la lección ' + lesson);
  const end = /\n( *)\],\n+\1quiz: \[/.exec(text.slice(at));
  check(end, 'No encuentro el final de los bloques de ' + lesson);
  const pad = end[1] + '  ';
  const region = text.slice(at, at + end.index);
  check(region.match(/\n *sectionId: /g).length === 1, 'El final de los bloques es de otra lección');
  const video = new RegExp(`\\n${pad}\\{\\s*t: 'video',`).exec(region);
  const block = `
${pad}{
${pad}  t: 'video',
${pad}  title: ${quote(title)},
${pad}  youtube: ${quote(youtube)},
${pad}  poster: 'videos/${slug}-poster.png',
${pad}  transcript: 'videos/${slug}-transcript.txt',
${pad}},
${pad}chapterLinks('${slug}', '${lesson}'),`;
  const place = at + (first && video ? video.index : end.index);
  text = text.slice(0, place) + block + text.slice(place);
  if (!/import \{[^}]*\bchapterLinks\b/.test(text)) {
    const line = /^import [^\n]*;\n/m.exec(text);
    check(line, 'La lección no tiene importaciones de una línea');
    const after = line.index + line[0].length;
    text = `${text.slice(0, after)}import { chapterLinks } from '${helper}';\n${text.slice(after)}`;
  }
  return text;
}

/** Entry of produced-videos.json. `assets` maps each public path to its bytes. */
export function producedEntry({ slug, track, lesson, title, youtube, control, assets, day }) {
  const { media } = control;
  const path = (end) => `videos/${slug}-${end}`;
  return {
    id: slug,
    track,
    lessonId: lesson,
    title,
    status: 'integrated',
    role: 'principal',
    youtube,
    poster: path('poster.png'),
    transcript: path('transcript.txt'),
    captions: path('captions.vtt'),
    durationSeconds: Math.ceil(media.seconds),
    verifiedAgainst: path('captions.vtt'),
    evidence: 'src/data/security/produced-videos.json',
    chapters: media.chapters.map((c) => ({ title: c.title, start: Math.floor(c.start) })),
    production: {
      reviewed: day,
      project: `video/${slug}/video.json`,
      renderer: 'Blender',
      timelineHash: media.timelineHash,
      audioSourceHash: media.audioSourceHash,
      renderedFiles: [slug + '.mp4'],
      renderedHash: media.renderedHash,
      publicationRegistered: true,
      assets: Object.fromEntries(Object.entries(assets).map(([name, data]) => [name, sha256(data)])),
      assetHashFormat: 'lf-text-v1',
    },
  };
}
