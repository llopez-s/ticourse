// Absolute paths used by every script. Everything is resolved from this file's
// location, so the scripts work from any cwd and paths with spaces are safe.
//
// The engine serves several videos, one folder each under video/<slug>/ with a
// video.json manifest. The active video comes from `--video <slug>` (or
// `--video=<slug>`) on the command line, else $VIDEO, else "siem".
import { existsSync, readFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { profileFor } from './profiles.mjs';

export const SCRIPTS_DIR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const ENGINE_DIR = path.resolve(SCRIPTS_DIR, '..');
export const VIDEOS_DIR = path.resolve(ENGINE_DIR, '..');
export const REPO_ROOT = path.resolve(VIDEOS_DIR, '..');

/** The generated sound-effect library (scripts/sfx_generate.py): <name>.mp3 + sfx.json. */
export const SFX_DIR = path.join(ENGINE_DIR, 'sfx');

export const DEFAULT_VIDEO = 'siem';

/** Slug named by --video / --video=… in argv, else $VIDEO, else DEFAULT_VIDEO. */
export function videoSlugFrom(argv = process.argv, env = process.env) {
  for (let k = 0; k < argv.length; k += 1) {
    if (argv[k] === '--video' && argv[k + 1]) return argv[k + 1];
    if (argv[k].startsWith('--video=')) return argv[k].slice('--video='.length);
  }
  return env.VIDEO || DEFAULT_VIDEO;
}

const MANIFEST_KEYS = ['slug', 'output', 'composition', 'poster', 'profile', 'track'];

/** Optional video.json keys and the shape their value must have. */
export const OPTIONAL_MANIFEST_KEYS = Object.freeze({
  /** Section adversary whose intercepted messages the video shows (e.g. "SILENT PAGER"). */
  adversary: /^[A-Z][A-Z ]{1,30}[A-Z]$/,
  /** Lesson the video belongs to (module id, e.g. "sp4m7" or "s3m3"): the app lesson that embeds it. */
  lesson: /^(sp?|op)\d+m\d+$/,
  /** Place among the videos of its lesson, when a topic was split («2» = second part). The studio makes them in order. */
  part: /^[1-9]$/,
  /** Engine of the 3D images in the Blender studio. Absent = Cycles. EEVEE is about three times faster; a video never mixes both. */
  renderer: /^(cycles|eevee)$/,
  /** Synthetic voice of the Blender studio (key of studio/voces.json). Absent = the usual one, or the one it was made with. */
  narrator: /^[a-z]+$/,
  /** Library track under the mastered mix (a file in video/engine/music/library/, listed in music/LICENSES.md). */
  music: /^[^/\\]+\.(mp3|wav|flac)$/i,
  /**
   * Day the script was frozen (YYYY-MM-DD): both reviews applied and canon-check read. Until then the
   * recording sheet comes out as a draft, so the narrator never records a script that may still change.
   */
  frozen: /^\d{4}-\d{2}-\d{2}$/,
  /**
   * YouTube title before « | <track label>», for when storyboard.title would push the whole title past
   * YouTube's 100 characters (V21). The video itself keeps the storyboard's title.
   */
  youtubeTitle: /^[^|\n]{5,80}$/,
  /** Exam named on the exam cards' badge when it is not the track's (the SY0-801 novelties: "SY0-801 · borrador"). */
  examBadge: /^[^\n]{1,30}$/,
  /**
   * Text of the corner tag (and of the transcript/description header) when «Simulación educativa · datos ficticios»
   * would be false because the video tells real cases (G06). Absent = the default tag. At most 40 characters so
   * it fits next to the chapter rail.
   */
  simulationLabel: /^[^\n]{1,40}$/,
});

/** Checks a parsed video.json; throws on the first problem. */
export function checkManifest(manifest, file, slug) {
  for (const key of MANIFEST_KEYS) {
    if (typeof manifest[key] !== 'string' || !manifest[key]) throw new Error(`${file}: "${key}" must be a non-empty string`);
  }
  for (const [key, pattern] of Object.entries(OPTIONAL_MANIFEST_KEYS)) {
    if (manifest[key] !== undefined && (typeof manifest[key] !== 'string' || !pattern.test(manifest[key]))) {
      throw new Error(`${file}: "${key}" must match ${pattern}`);
    }
  }
  if (manifest.clarity !== undefined && typeof manifest.clarity !== 'boolean') {
    throw new Error(`${file}: "clarity" must be a boolean`);
  }
  // YouTube topic tags (youtube-meta.mjs): they replace the lexicon terms, which are pronunciation keys, not topics.
  if (manifest.tags !== undefined) {
    const ok = Array.isArray(manifest.tags) && manifest.tags.every((t) => typeof t === 'string' && t.trim() && t.length <= 60 && !t.includes(','));
    if (!ok) throw new Error(`${file}: "tags" must be a list of non-empty strings of at most 60 characters, without commas`);
  }
  if (manifest.slug !== slug) throw new Error(`${file}: slug "${manifest.slug}" does not match its folder "${slug}"`);
  return manifest;
}

/** Reads and checks video/<slug>/video.json. */
export function readManifest(slug) {
  if (!/^[a-z0-9][a-z0-9-]*$/.test(slug)) throw new Error(`invalid video slug ${JSON.stringify(slug)}`);
  const file = path.join(VIDEOS_DIR, slug, 'video.json');
  if (!existsSync(file)) throw new Error(`no video.json for "${slug}" (expected ${file})`);
  return checkManifest(JSON.parse(readFileSync(file, 'utf8').replace(/^\uFEFF/, '')), file, slug);
}

/** Where the rendered MP4 goes: the app's public/videos (committed) or, for YouTube, the video's out/ (ignored). */
export function mp4PathFor(manifest, dir, publicVideos) {
  return profileFor(manifest.profile).host === 'youtube'
    ? path.join(dir, 'out', `${manifest.output}.mp4`)
    : path.join(publicVideos, `${manifest.output}.mp4`);
}

/** Every path one video's pipeline reads or writes. */
export function videoPaths(slug) {
  const manifest = readManifest(slug);
  const dir = path.join(VIDEOS_DIR, slug);
  const publicVideos = path.join(REPO_ROOT, 'public', 'videos');
  return {
    slug,
    manifest,
    dir,
    storyboard: path.join(dir, 'storyboard.json'),
    narration: path.join(dir, 'narration.json'),
    lexicon: path.join(dir, 'lexicon.json'),
    timeline: path.join(dir, 'src', 'timeline.json'),
    entry: path.join(dir, 'src', 'index.ts'),
    publicDir: path.join(dir, 'public'),
    voiceDir: path.join(dir, 'public', 'voice'),
    publicSfxDir: path.join(dir, 'public', 'sfx'),
    ttsDir: path.join(dir, 'tts'),
    outDir: path.join(dir, 'out'),
    ttsInput: path.join(dir, 'out', 'tts-input.json'),
    auditionDir: path.join(dir, '.audition'),
    transcript: path.join(publicVideos, `${manifest.output}-transcript.txt`),
    captions: path.join(publicVideos, `${manifest.output}-captions.vtt`),
    video: mp4PathFor(manifest, dir, publicVideos),
    poster: path.join(publicVideos, `${manifest.output}-poster.png`),
    draft: path.join(dir, 'out', 'draft.mp4'),
    qaDir: path.join(dir, 'out', 'qa'),
    remotionCli: path.join(REPO_ROOT, 'node_modules', '@remotion', 'cli', 'remotion-cli.js'),
    ttsPy: path.join(SCRIPTS_DIR, 'tts.py'),
  };
}

/** The video this process works on. */
export const VIDEO = videoSlugFrom();
export const PATHS = videoPaths(VIDEO);
export const MANIFEST = PATHS.manifest;
export const VIDEO_DIR = PATHS.dir;

/** Composition ids registered in the video's src/Root.tsx. */
export const COMPOSITION = MANIFEST.composition;
export const POSTER_STILL = MANIFEST.poster;

/** Shell hint for messages: the command that rebuilds this video's audio. */
export const AUDIO_CMD = `node video/engine/scripts/audio.mjs --video ${VIDEO}`;

/** True when the module at `metaUrl` is the script node was started with. */
export function isMainModule(metaUrl) {
  if (!process.argv[1]) return false;
  const norm = (p) => (process.platform === 'win32' ? path.resolve(p).toLowerCase() : path.resolve(p));
  return norm(process.argv[1]) === norm(fileURLToPath(metaUrl));
}
