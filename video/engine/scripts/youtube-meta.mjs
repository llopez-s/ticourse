#!/usr/bin/env node
// Writes video/<slug>/out/youtube.md for a video whose profile goes to YouTube: title,
// description (hook, chapters, voice credit, disclaimer, hashtags), tags and the
// files to upload. No links: YouTube does not allow external links in the Alertópolis channel's
// descriptions (it dropped the lesson link from V1, V3 and V4 on publishing). Needs an audio-mode
// timeline (run audio.mjs, then render.mjs, first).
//
//   node video/engine/scripts/youtube-meta.mjs --video <slug>
import { existsSync, readFileSync, statSync } from 'node:fs';
import path from 'node:path';
import { parseArgs } from 'node:util';
import { ELEVENLABS_CREDIT, captionsPathFor } from './build-timeline.mjs';
import { loadSources, parseJsonText } from './lib/narration.mjs';
import { MANIFEST, PATHS, isMainModule } from './lib/paths.mjs';
import { YOUTUBE_PROFILES, profileFor, trackNotice } from './lib/profiles.mjs';
import { writeFileAtomic } from './lib/remotion.mjs';

export const TITLE_MAX = 100;
export const TAGS_MAX_CHARS = 500;
export const THUMB_MAX_BYTES = 2 * 1024 * 1024;
export const CHATTERBOX_CREDIT = 'Voz: Chatterbox, de Resemble AI (licencia MIT)';
const TRACK_LABEL = { secplus: 'Security+ SY0-701 en español', gcti: 'GIAC GCTI en español', opo: 'Redes para oposiciones TIC' };
const TRACK_TAGS = {
  secplus: ['Security+', 'SY0-701', 'CompTIA Security+ en español', 'ciberseguridad', 'blue team', 'Alertópolis'],
  gcti: ['GCTI', 'threat intelligence', 'inteligencia de amenazas', 'ciberseguridad', 'FOR578', 'Alertópolis'],
  opo: ['redes', 'oposiciones TIC', 'redes de comunicaciones', 'administración pública', 'informática', 'Alertópolis'],
};
export const HASHTAGS = {
  secplus: '#SecurityPlus #Ciberseguridad #Alertópolis',
  gcti: '#ThreatIntelligence #Ciberseguridad #Alertópolis',
  opo: '#Redes #OposicionesTIC #Alertópolis',
};
const PLAYLIST_LABEL = { secplus: 'Security+ SY0-701', gcti: 'GCTI', opo: 'Redes y ENS' };

/** Short name of the track's playlist, for the upload sheet. */
export function playlistLabel(track) {
  if (!PLAYLIST_LABEL[track]) throw new Error(`unknown track "${track}" (known: ${Object.keys(PLAYLIST_LABEL).join(', ')})`);
  return PLAYLIST_LABEL[track];
}
/** A lexicon key usable as a tag: no markup, no single letters (spec §6.2). */
const LEXICON_TAG = /^[\p{L}\p{N}][\p{L}\p{N}+.\-]*$/u;

const stamp = (frame, fps) => {
  const s = Math.floor(frame / fps);
  return `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`;
};

export function youtubeTitle(title, track) {
  return `${title} | ${TRACK_LABEL[track]}`;
}

/** YouTube chapters, one per scene: the first at 00:00, at least 3, each at least 10 s long. */
export function youtubeChapters(timeline) {
  const errors = [];
  const lines = timeline.scenes.map((s) => `${stamp(s.from, timeline.fps)} ${s.title}`);
  if (timeline.scenes[0]?.from !== 0) errors.push('the first chapter must start at 00:00');
  if (timeline.scenes.length < 3) errors.push(`YouTube needs at least 3 chapters (have ${timeline.scenes.length})`);
  for (const s of timeline.scenes) {
    const sec = s.durationInFrames / timeline.fps;
    if (sec < 10) errors.push(`${s.id} lasts ${sec.toFixed(1)} s (a YouTube chapter needs 10 s)`);
  }
  return { lines, errors };
}

export function voiceCredit(voice) {
  if (voice.startsWith('elevenlabs/')) return ELEVENLABS_CREDIT;
  if (voice.startsWith('chatterbox/')) return CHATTERBOX_CREDIT;
  return null;
}

/**
 * Length YouTube Studio actually charges against the 500-char tag budget: `tags.join(',')`, plus 2
 * extra characters for every tag containing a space, because Studio wraps those in quotes.
 */
export function tagsLength(tags) {
  const quoting = tags.reduce((n, tag) => n + (tag.includes(' ') ? 2 : 0), 0);
  return tags.join(',').length + quoting;
}

/**
 * Track/exam tags (spec §6.2), then the video's own topic tags (video.json "tags") or, without them, its lexicon
 * terms; deduplicated in that order and fit to the 500-char budget.
 */
export function youtubeTags(timeline, track, lexiconTerms = [], topics = null) {
  const fixed = [...new Set([...TRACK_TAGS[track], ...timeline.exam.map((e) => (track === 'secplus' ? `objetivo ${e.objective}` : e.objective))])];
  const seen = new Set(fixed);
  const extra = [];
  const candidates = topics ? topics.map((t) => t.trim()) : lexiconTerms.filter((t) => t.length >= 2 && LEXICON_TAG.test(t));
  for (const term of candidates) {
    if (term && !seen.has(term)) {
      seen.add(term);
      extra.push(term);
    }
  }
  const tags = [...fixed, ...extra];
  while (tags.length > fixed.length && tagsLength(tags) > TAGS_MAX_CHARS) tags.pop();
  return tags;
}

export function youtubeDescription({ timeline, track, notice, credits = [] }) {
  const hook = timeline.segments.slice(0, 2).map((s) => s.text).join(' ');
  const credit = voiceCredit(timeline.voice);
  return [
    hook,
    '',
    'Capítulos',
    ...youtubeChapters(timeline).lines,
    '',
    ...(credit ? [credit] : []),
    // video.json "credits": extra credit lines of this video (e.g. AI-generated illustrations)
    ...credits,
    notice,
    '',
    HASHTAGS[track],
    '',
  ].join('\n');
}

/**
 * Everything YouTube gets for the current --video: title, description, tags and the files to upload. Throws with
 * the list of problems (estimate-mode timeline, title too long, missing poster or captions…). youtube.md and
 * youtube-upload.mjs both use it, so what is uploaded is what youtube.md shows.
 */
export function buildYoutubeMeta() {
  const errors = [];
  if (profileFor(MANIFEST.profile).host !== 'youtube') errors.push(`profile "${MANIFEST.profile}" is not a YouTube profile (${YOUTUBE_PROFILES.join(' / ')})`);
  const timeline = parseJsonText(readFileSync(PATHS.timeline, 'utf8'), PATHS.timeline);
  if (timeline.mode !== 'audio') errors.push('timeline.json is in estimate mode — run audio.mjs first');
  const storyboard = parseJsonText(readFileSync(PATHS.storyboard, 'utf8'), PATHS.storyboard);
  const title = youtubeTitle(MANIFEST.youtubeTitle ?? storyboard.title, MANIFEST.track);
  if (title.length > TITLE_MAX) errors.push(`title is ${title.length} characters (YouTube max ${TITLE_MAX}): shorten storyboard.title or set a shorter video.json "youtubeTitle"`);
  errors.push(...youtubeChapters(timeline).errors);
  const { lexicon } = loadSources({ storyboard: PATHS.storyboard, narration: PATHS.narration, lexicon: PATHS.lexicon });
  const tags = youtubeTags(timeline, MANIFEST.track, Object.keys(lexicon), MANIFEST.tags ?? null);
  if (tagsLength(tags) > TAGS_MAX_CHARS) errors.push(`tags take ${tagsLength(tags)} characters, quoted (max ${TAGS_MAX_CHARS})`);
  if (!existsSync(PATHS.poster)) errors.push(`no poster at ${PATHS.poster} — run render.mjs`);
  else if (statSync(PATHS.poster).size > THUMB_MAX_BYTES) errors.push(`poster is over 2 MB, YouTube's thumbnail limit`);
  const captions = captionsPathFor(PATHS.transcript);
  if (!existsSync(captions)) errors.push(`no captions at ${captions}`);
  if (errors.length) throw new Error(`${errors.length} problem(s):\n${errors.map((e) => `  - ${e}`).join('\n')}`);

  const notice = trackNotice(MANIFEST.track, MANIFEST.profile, MANIFEST.simulationLabel);
  const description = youtubeDescription({ timeline, track: MANIFEST.track, notice, credits: MANIFEST.credits ?? [] });
  return { slug: MANIFEST.slug, track: MANIFEST.track, title, description, tags, files: { video: PATHS.video, captions, poster: PATHS.poster } };
}

function main() {
  parseArgs({ options: { video: { type: 'string' } } });
  const { title, description, tags, files } = buildYoutubeMeta();
  const captions = files.captions;
  const out = path.join(PATHS.outDir, 'youtube.md');
  writeFileAtomic(
    out,
    [
      `# YouTube · ${MANIFEST.slug}`,
      '',
      '## Título',
      '',
      title,
      '',
      '## Descripción',
      '',
      '```text',
      description.trimEnd(),
      '```',
      '',
      '## Etiquetas',
      '',
      tags.join(', '),
      '',
      '## Archivos',
      '',
      `- Vídeo: ${PATHS.video}${existsSync(PATHS.video) ? '' : ' (todavía no renderizado)'}`,
      `- Subtítulos (español): ${captions}`,
      `- Miniatura: ${PATHS.poster}`,
      '',
      '## Ajustes',
      '',
      '- Visibilidad: pública (se publica solo con el OK de Lidia).',
      '- Audiencia: «No, no es contenido creado para niños».',
      '- Sin enlaces externos en la descripción: YouTube no los permite en este canal.',
      `- Lista: ${playlistLabel(MANIFEST.track)}.`,
      '',
    ].join('\n'),
  );
  console.log(`youtube.md -> ${out}`);
}

if (isMainModule(import.meta.url)) {
  try {
    main();
  } catch (error) {
    console.error(`youtube-meta: ${error.message}`);
    process.exit(1);
  }
}
