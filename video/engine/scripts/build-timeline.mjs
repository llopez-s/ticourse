#!/usr/bin/env node
// Builds video/<slug>/src/timeline.json (the only input the Remotion composition reads) and
// the plain-text transcript, from storyboard.json + narration.json + lexicon.json
// and — in audio mode — the synthesised voice (tts/<id>.json + public/voice/<id>.mp3).
//
//   node video/engine/scripts/build-timeline.mjs --video <slug>            # audio mode (needs audio.mjs first)
//   node video/engine/scripts/build-timeline.mjs --video <slug> --estimate # no audio: 2.5 words/s estimate
//
// The profile (length window, style counts, chapter ceiling) and the transcript's
// disclaimer come from video/<slug>/video.json; the transcript title is storyboard.title.
//
// Test overrides: --storyboard --narration --lexicon --tts-dir --voice-dir --out --transcript
// Voice overrides (must match what tts.py used): --voice --rate --pitch
// Audio trimming: each clip ends at its last word + --tail-ms (default 250); --full-audio keeps
// the ~1 s of silence edge-tts appends to every file.
import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs';
import path from 'node:path';
import { parseArgs } from 'node:util';
import { alignSpokenTokens, displayTimes, normalizeToken } from './lib/align.mjs';
import { paginate } from './lib/captions.mjs';
import { adversaryClipId, adversaryConfig, adversaryKey, hashKeys } from './lib/adversary.mjs';
import { analyzeNarration, isElevenLabsVoice, loadSources, parseJsonText, reportOrThrow, sourceHash, spokenForVoice, ttsKey } from './lib/narration.mjs';
import { AUDIO_CMD, MANIFEST, PATHS, SFX_DIR, VIDEO, isMainModule } from './lib/paths.mjs';
import { examBadgeFor, interceptsFor, profileFor, questionLabel, trackNotice } from './lib/profiles.mjs';
import { probeDurationsMs, writeFileAtomic } from './lib/remotion.mjs';
import { INTERCEPT_TIMING, placeSfx, readSfxLibrary, sfxMapErrors, syncSfxFiles, voicedHoldFrames } from './lib/sfx.mjs';
import { validateTimeline } from './lib/validate-timeline.mjs';

export const TIMING = Object.freeze({
  firstLead: 45, // frames before the first scene's first segment
  lead: 12, // frames before every other scene's first segment
  sceneTail: 20, // frames after a scene's last segment (must stay >= TRANSITION_FRAMES)
  endHold: 75, // frames after the last scene (end card)
  transitionFrames: 15, // TRANSITION_FRAMES in src/timeline/load.ts
  thinkOffset: 4,
  estimateWordsPerSec: 2.5,
  speechTailMs: 250,
  probeToleranceMs: 150,
  examGap: 30,
  minWordFrames: 2,
  cueSpacing: 30,
});

const ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X'];
/** Disclaimer line of the active video's transcript (depends on its track). */
export const TRANSCRIPT_NOTICE = trackNotice(MANIFEST.track, MANIFEST.profile, MANIFEST.simulationLabel);
/** Credit line added to the transcript when the narration is voiced by ElevenLabs. */
export const ELEVENLABS_CREDIT = 'Voz: ElevenLabs (elevenlabs.io)';

const mmss = (frames, fps) => {
  const s = Math.floor(frames / fps);
  return `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`;
};

/** Pretty JSON with flat objects (words, cues…) kept on one line. */
/**
 * How long a clip plays: to its last word + `tailMs`, or, for a recording that measured where its voice really
 * stops (`speechEndMs`, import-recording), to the later of the two + `tailMs` — never past the clip itself.
 */
export function playbackMs({ probeMs, lastEnd, speechEndMs, tailMs, fullAudio = false }) {
  if (fullAudio) return probeMs;
  return Math.min(probeMs, Math.max(lastEnd, speechEndMs ?? 0) + tailMs);
}

/** How exam cards are timed: on their cue, or once the sentence holding it has been heard (narration.json "examTiming"). */
export const EXAM_TIMINGS = Object.freeze(['cue', 'sentence-end']);
/** The -yt profiles want the title cue (the topic and the promise) inside the first seconds. */
export const TITLE_MAX_SEC = 12;
/** Seconds the explanations of an exam question stay on screen after its trap is marked. */
export const QUESTION_EXPLAIN_MIN_SEC = 3;

/** Shortest exam.holdSec narration.json accepts (the -yt profiles also want 4 s of screen time for a think prompt). */
export const EXAM_HOLD_MIN_SEC = 4;

/**
 * What to tell when an exam card (`e`, frames) does not fit in its scene (`s`): the longest holdSec that does fit from
 * the card's own start, to one decimal rounded down (V43: 14491–14641 in a scene ending at 14634 at 30 fps fits 4.7 s).
 */
export function examFitAdvice(e, s, fps) {
  if (e.from < s.from) return 'the card starts before its scene: use a later "at" cue';
  const sceneEnd = s.from + s.durationInFrames;
  const fitSec = Math.floor(((sceneEnd - e.from) / fps) * 10 + 1e-9) / 10;
  if (fitSec < EXAM_HOLD_MIN_SEC) {
    return `only ${fitSec.toFixed(1)} s are left in the scene from this cue and holdSec cannot be under ${EXAM_HOLD_MIN_SEC} s (the -yt profiles warn below ${EXAM_HOLD_MIN_SEC} s): use an earlier "at" cue`;
  }
  return `lengthen the last segment's pauseAfterMs (it changes neither what is said nor the card), use an earlier "at" cue, or set a shorter holdSec: it fits up to ${fitSec.toFixed(1)} s from this cue (the -yt profiles warn below ${EXAM_HOLD_MIN_SEC} s)`;
}

/** Frame at which the sentence holding `cueId` (without one, the card segment's first sentence) has been heard. */
function sentenceEndFrame(sceneSegs, timelineSegments, examSeg, cueId) {
  const owner = (cueId && sceneSegs.find((x) => x.parsed.cues.some((c) => c.id === cueId))) || examSeg;
  const { words } = timelineSegments.find((x) => x.id === owner.id);
  const start = (cueId && owner.parsed.cues.find((c) => c.id === cueId)?.displayIndex) || 0;
  for (let k = Math.min(start, words.length - 1); k < words.length; k++) {
    if (/[.!?…]["»)]*$/.test(words[k].text)) return words[k].to;
  }
  return words[words.length - 1].to;
}

export function formatJson(value, indent = '') {
  const flat = (v) => v === null || typeof v !== 'object';
  if (flat(value)) return JSON.stringify(value);
  const items = Array.isArray(value) ? value : Object.values(value);
  if (items.every(flat)) return JSON.stringify(value);
  const inner = `${indent}  `;
  if (Array.isArray(value)) return `[\n${value.map((v) => inner + formatJson(v, inner)).join(',\n')}\n${indent}]`;
  return `{\n${Object.entries(value)
    .map(([k, v]) => `${inner}${JSON.stringify(k)}: ${formatJson(v, inner)}`)
    .join(',\n')}\n${indent}}`;
}

/** Reads and checks tts/<id>.json + voice/<id>.mp3 for every segment (audio mode). */
async function loadAudio(segments, voice, opts, errors, warnings) {
  const entries = [];
  for (const seg of segments) {
    const jsonPath = path.join(opts.ttsDir, `${seg.id}.json`);
    const mp3Path = path.join(opts.voiceDir, `${seg.id}.mp3`);
    if (!existsSync(jsonPath)) {
      errors.push(`${seg.id}: no TTS data at ${jsonPath} — run: ${AUDIO_CMD}`);
      continue;
    }
    const tts = parseJsonText(readFileSync(jsonPath, 'utf8'), jsonPath);
    const spoken = spokenForVoice(voice.voice, seg.parsed);
    const want = ttsKey(voice.voice, voice.rate, voice.pitch, spoken);
    if (tts.key !== want) {
      const why = [];
      if (tts.voice !== voice.voice) why.push(`voice ${tts.voice} vs ${voice.voice}`);
      if (tts.rate !== voice.rate) why.push(`rate ${tts.rate} vs ${voice.rate}`);
      if (tts.pitch !== voice.pitch) why.push(`pitch ${tts.pitch} vs ${voice.pitch}`);
      if (tts.spoken !== spoken) why.push('spoken text changed');
      errors.push(`${seg.id}: TTS is stale (${why.join('; ') || 'key mismatch'}) — run: ${AUDIO_CMD}`);
      continue;
    }
    if (!existsSync(mp3Path)) {
      errors.push(`${seg.id}: missing ${mp3Path}`);
      continue;
    }
    const bytes = statSync(mp3Path).size;
    if (bytes !== tts.bytes) {
      errors.push(`${seg.id}: ${mp3Path} has ${bytes} bytes, tts json says ${tts.bytes} — re-run audio.mjs with --force --only ${seg.id}`);
      continue;
    }
    if (!Array.isArray(tts.words) || !tts.words.length) {
      errors.push(`${seg.id}: tts json has no word boundaries`);
      continue;
    }
    entries.push({ seg, tts, mp3Path, bytes });
  }
  if (errors.length) return null;

  const probed = await probeDurationsMs(
    entries.map((e) => e.mp3Path),
    { cachePath: path.join(PATHS.outDir, '.ffprobe-cache.json') },
  );
  const audio = new Map();
  const trailing = [];
  for (const { seg, tts, mp3Path, bytes } of entries) {
    const probeMs = probed.get(mp3Path);
    // CBR MP3: edge-tts writes 48 kbps (6000 bytes/s); other providers record their bitrate.
    const cbrMs = (bytes * 8) / (tts.bitrateKbps ?? 48);
    const lastEnd = Math.max(...tts.words.map((w) => w.offsetMs + w.durationMs));
    if (Math.abs(probeMs - cbrMs) > TIMING.probeToleranceMs) {
      errors.push(`${seg.id}: ffprobe says ${probeMs.toFixed(0)} ms, the file size says ${cbrMs.toFixed(0)} ms`);
      continue;
    }
    if (lastEnd > probeMs + TIMING.probeToleranceMs) {
      errors.push(`${seg.id}: last word ends at ${lastEnd.toFixed(0)} ms, after the audio (${probeMs.toFixed(0)} ms)`);
      continue;
    }
    trailing.push(probeMs - lastEnd);
    const durationMs = playbackMs({ probeMs, lastEnd, speechEndMs: tts.speechEndMs, tailMs: opts.tailMs, fullAudio: opts.fullAudio });
    const spokenTimes = alignSpokenTokens(seg.parsed.spokenTokens, tts.words, { totalMs: lastEnd });
    const content = seg.parsed.spokenTokens.filter((t) => normalizeToken(t)).length;
    const unmatched = spokenTimes.filter((t, k) => !t.matched && normalizeToken(seg.parsed.spokenTokens[k])).length;
    if (content && unmatched / content > 0.15) {
      warnings.push(`${seg.id}: ${unmatched}/${content} spoken words had no matching boundary (times interpolated)`);
    }
    audio.set(seg.id, { durationMs, words: displayTimes(seg.parsed.displayTokens, spokenTimes), probeMs });
  }
  if (trailing.length) {
    const avg = trailing.reduce((a, b) => a + b, 0) / trailing.length;
    audio.trailingNote = `${entries[0]?.tts.provider ?? 'edge-tts'} trailing silence: avg ${avg.toFixed(0)} ms per clip — ${opts.fullAudio ? 'kept (--full-audio)' : `trimmed to last word + ${opts.tailMs} ms`}`;
  }
  return audio;
}

/** The adversary's voiced clips (tts-adversary.mjs), checked against the text and settings: seg id -> {audio, durationMs}. */
export function loadAdversary(segments, config, opts, errors) {
  const clips = new Map();
  const cmd = `node video/engine/scripts/tts-adversary.mjs --video ${VIDEO}`;
  for (const seg of segments.filter((s) => s.intercept)) {
    const id = adversaryClipId(seg.id);
    const jsonPath = path.join(opts.ttsDir, `${id}.json`);
    const mp3Path = path.join(opts.voiceDir, `${id}.mp3`);
    if (!existsSync(jsonPath) || !existsSync(mp3Path)) {
      errors.push(`${seg.id}: no adversary voice (${id}) — run: ${cmd}`);
      continue;
    }
    const rec = parseJsonText(readFileSync(jsonPath, 'utf8'), jsonPath);
    if (rec.key !== adversaryKey(config, seg.intercept.text)) errors.push(`${seg.id}: the adversary voice is stale — run: ${cmd}`);
    else if (statSync(mp3Path).size !== rec.bytes) errors.push(`${seg.id}: ${mp3Path} does not match its record — run: ${cmd} --force`);
    else clips.set(seg.id, { audio: `voice/${id}.mp3`, durationMs: rec.durationMs });
  }
  return clips;
}

/** Estimate mode: 2.5 display words per second, words spread by character share. */
function estimateAudio(segments) {
  const audio = new Map();
  for (const seg of segments) {
    const tokens = seg.parsed.displayTokens;
    const durationMs = (tokens.length / TIMING.estimateWordsPerSec) * 1000;
    const weights = tokens.map((t) => Math.max(1, t.text.length));
    const total = weights.reduce((a, b) => a + b, 0);
    let acc = 0;
    const words = weights.map((w) => {
      const startMs = (durationMs * acc) / total;
      acc += w;
      return { startMs, endMs: (durationMs * acc) / total };
    });
    audio.set(seg.id, { durationMs, words });
  }
  return audio;
}

export async function buildTimeline(options = {}) {
  const opts = {
    estimate: false,
    storyboard: PATHS.storyboard,
    narration: PATHS.narration,
    lexicon: PATHS.lexicon,
    ttsDir: PATHS.ttsDir,
    voiceDir: PATHS.voiceDir,
    sfxDir: SFX_DIR,
    publicSfxDir: PATHS.publicSfxDir,
    out: PATHS.timeline,
    transcript: PATHS.transcript,
    profile: MANIFEST.profile,
    track: MANIFEST.track,
    adversary: MANIFEST.adversary ?? null,
    examBadge: MANIFEST.examBadge ?? null,
    simulationLabel: MANIFEST.simulationLabel ?? null,
    clarity: MANIFEST.clarity ?? false,
    mix: MANIFEST.mix,
    fullAudio: false,
    tailMs: TIMING.speechTailMs,
    write: true,
    log: console,
    ...options,
  };
  const log = opts.log;
  if (TIMING.sceneTail < TIMING.transitionFrames) throw new Error('sceneTail must be >= TRANSITION_FRAMES');

  const profile = profileFor(opts.profile);
  const examBadge = examBadgeFor(opts.track, opts.examBadge);
  const sources = loadSources(opts);
  const analysis = analyzeNarration(sources, { ...profile, intercepts: interceptsFor(profile, Boolean(opts.adversary)), track: opts.track });
  if (sources.lexiconMissing) analysis.warnings.push(`no lexicon at ${opts.lexicon} — acronyms will be read as written`);
  reportOrThrow(analysis, log);
  const { storyboard } = sources;
  const voice = {
    voice: opts.voice ?? analysis.voice.voice,
    rate: opts.rate ?? analysis.voice.rate,
    pitch: opts.pitch ?? analysis.voice.pitch,
  };
  const fps = storyboard.fps ?? 30;
  const toFrames = (ms) => Math.round((ms * fps) / 1000);

  const errors = [];
  const warnings = [];
  const mode = opts.estimate ? 'estimate' : 'audio';
  const examTiming = sources.narration.examTiming ?? 'cue';
  if (!EXAM_TIMINGS.includes(examTiming)) {
    errors.push(`narration.json "examTiming" must be one of ${EXAM_TIMINGS.join(', ')} (got ${JSON.stringify(examTiming)})`);
  }
  const audio = opts.estimate ? estimateAudio(analysis.segments) : await loadAudio(analysis.segments, voice, opts, errors, warnings);
  if (errors.length) reportOrThrow({ errors, warnings }, log);

  const adversaryVoice = sources.narration.adversaryVoice ? adversaryConfig(sources.narration.adversaryVoice) : null;
  // opts.adversaryClips is a test-only override (like --tts-dir/--voice-dir): it replaces loadAdversary's real
  // Windows/SAPI-backed lookup with a fixed Map, so a test can exercise voicedHoldFrames growing the lead
  // without a real adversary clip on disk.
  const adversary = opts.adversaryClips ?? (mode === 'audio' && adversaryVoice ? loadAdversary(analysis.segments, adversaryVoice, opts, errors) : new Map());
  if (errors.length) reportOrThrow({ errors, warnings }, log);

  // Timing
  const chapters = new Map((storyboard.chapters ?? []).map((c) => [c.n, c.title]));
  const scenes = [];
  const segments = [];
  const cues = [];
  const exam = [];
  const think = [];
  const intercept = [];
  const questions = [];
  const segmentStarts = [];
  const allWords = [];
  const examSources = [];
  const questionSources = [];
  let t = 0;
  analysis.scenes.forEach(({ scene, segments: segs }, sceneIdx) => {
    const sceneFrom = t;
    t += sceneIdx === 0 ? TIMING.firstLead : TIMING.lead;
    const sceneCues = new Map();
    for (const seg of segs) {
      // An intercepted message types out during a silent lead; the segment's audio (the answer) starts after it.
      const leadFrom = t;
      const voiced = adversary.get(seg.id);
      const voiceFrames = voiced ? Math.ceil((voiced.durationMs * fps) / 1000) : 0;
      if (seg.intercept) t += voiced ? voicedHoldFrames(toFrames(seg.intercept.holdMs), voiceFrames) : toFrames(seg.intercept.holdMs);
      const a = audio.get(seg.id);
      const from = t;
      const audioFrames = Math.max(1, Math.ceil((a.durationMs * fps) / 1000));
      const pause = toFrames(seg.pauseMs);
      const thinkFrames = seg.think ? toFrames(seg.think.holdMs) : 0;
      if (seg.think && thinkFrames <= TIMING.thinkOffset) errors.push(`${seg.id}: think.holdMs too short`);
      const words = seg.parsed.displayTokens.map((tok, k) => {
        const wFrom = from + toFrames(a.words[k].startMs);
        const wTo = Math.max(from + toFrames(a.words[k].endMs), wFrom + TIMING.minWordFrames);
        if (!Number.isFinite(wFrom) || !Number.isFinite(wTo)) errors.push(`${seg.id}: word ${k} ("${tok.text}") is not timed`);
        return { text: tok.text, from: wFrom, to: wTo };
      });
      segmentStarts.push(allWords.length);
      allWords.push(...words);
      for (const cue of seg.parsed.cues) {
        const frame = cue.displayIndex < words.length ? words[cue.displayIndex].from : from + audioFrames;
        sceneCues.set(cue.id, frame);
        cues.push({ scene: scene.id, id: cue.id, frame });
      }
      // The question's countdown is silence after the audio, held like a think prompt.
      const countdownFrames = seg.question ? toFrames(seg.question.countdownMs) : 0;
      const durationInFrames = audioFrames + pause + thinkFrames + countdownFrames;
      segments.push({
        id: seg.id,
        scene: scene.id,
        text: seg.parsed.display,
        from,
        audioFrames,
        durationInFrames,
        audio: mode === 'audio' ? `voice/${seg.id}.mp3` : null,
        words,
      });
      if (seg.exam) examSources.push({ seg, from });
      if (seg.question) questionSources.push({ seg, from, audioFrames, countdownFrames });
      if (seg.think) {
        think.push({
          scene: scene.id,
          from: from + audioFrames + TIMING.thinkOffset,
          durationInFrames: thinkFrames - TIMING.thinkOffset,
          q: seg.think.q,
        });
      }
      if (seg.intercept) {
        intercept.push({
          scene: scene.id,
          from: leadFrom,
          durationInFrames: from + audioFrames + pause - leadFrom,
          adversary: opts.adversary,
          text: seg.intercept.text,
          ...(voiced ? { audio: voiced.audio, audioFrom: leadFrom + INTERCEPT_TIMING.typeStart, audioFrames: voiceFrames } : {}),
        });
      }
      t += durationInFrames;
    }
    for (const { seg, from } of examSources.filter((e) => e.seg.scene === scene.id)) {
      const holdFrames = Math.round(seg.exam.holdSec * fps);
      const cueFrame = seg.exam.at ? sceneCues.get(seg.exam.at) : from;
      // "sentence-end": the card waits until the sentence that holds its cue has been heard (the example
      // first, then the rule), pulled back if it would leave the scene, but never before its cue.
      const cardFrom =
        examTiming === 'sentence-end'
          ? Math.max(cueFrame, Math.min(sentenceEndFrame(segs, segments, seg, seg.exam.at), t + TIMING.sceneTail - holdFrames - 1))
          : cueFrame;
      exam.push({
        scene: scene.id,
        from: cardFrom,
        durationInFrames: holdFrames,
        objective: seg.exam.objective,
        text: seg.exam.text,
        // Security+ cards keep the implicit SY0-701 badge, so their timelines stay byte-identical.
        ...(examBadge ? { badge: examBadge } : {}),
      });
    }
    t += TIMING.sceneTail;
    for (const { seg, from, audioFrames, countdownFrames } of questionSources.filter((x) => x.seg.scene === scene.id)) {
      const q = seg.question;
      const frameOf = (cueId) => {
        const frame = sceneCues.get(cueId);
        if (frame === undefined) errors.push(`${seg.id}: question cue {${cueId}} is not timed`);
        return frame;
      };
      questions.push({
        scene: scene.id,
        segment: seg.id,
        from,
        durationInFrames: t - from,
        countdownFrom: from + audioFrames,
        countdownFrames,
        revealFrame: frameOf(q.revealAt),
        trapFrame: frameOf(q.trapAt),
        objective: q.objective,
        // Same rule as the exam cards: Security+ keeps the implicit SY0-701 badge.
        ...(examBadge ? { badge: examBadge } : {}),
        // The label under the panel; absent in every video that does not ask for one.
        ...(q.tag ? { tag: q.tag } : {}),
        scenario: q.scenario,
        q: q.q,
        options: q.options,
        answer: q.answer,
        trap: q.trap,
        why: q.why,
        trapWhy: q.trapWhy,
      });
    }
    scenes.push({
      id: scene.id,
      chapter: scene.chapter,
      chapterTitle: chapters.get(scene.chapter),
      title: scene.title,
      from: sceneFrom,
      durationInFrames: t - sceneFrom,
    });
  });
  // The end hold belongs to the last scene, so its Sequence (and end card) stays mounted to the end.
  t += TIMING.endHold;
  scenes[scenes.length - 1].durationInFrames = t - scenes[scenes.length - 1].from;
  const durationInFrames = t;

  // Timing validations
  const sceneOf = new Map(scenes.map((s) => [s.id, s]));
  exam.sort((x, y) => x.from - y.from);
  exam.forEach((e, k) => {
    const s = sceneOf.get(e.scene);
    if (e.from < s.from || e.from + e.durationInFrames > s.from + s.durationInFrames) {
      errors.push(`exam card in ${e.scene} (${e.from}–${e.from + e.durationInFrames}) leaves its scene (${s.from}–${s.from + s.durationInFrames}): ${examFitAdvice(e, s, fps)}`);
    }
    const asked = questions.find((x) => x.scene === e.scene);
    if (asked && e.from < asked.trapFrame) {
      errors.push(`exam card in ${e.scene} enters before its question's trap is marked: use a later "at" cue`);
    }
    const prev = exam[k - 1];
    if (prev && e.from - (prev.from + prev.durationInFrames) < TIMING.examGap) {
      errors.push(`exam cards in ${prev.scene} and ${e.scene} are less than ${TIMING.examGap} frames apart`);
    }
  });
  for (const s of scenes) {
    const sc = cues.filter((c) => c.scene === s.id).sort((x, y) => x.frame - y.frame);
    for (let k = 1; k < sc.length; k += 1) {
      if (sc[k].frame - sc[k - 1].frame < TIMING.cueSpacing) {
        warnings.push(`${s.id}: cues {${sc[k - 1].id}} and {${sc[k].id}} are only ${sc[k].frame - sc[k - 1].frame} frames apart (aim for >= ${TIMING.cueSpacing})`);
      }
    }
  }
  // The explanations of the answer and the trap are read after the marks appear: leave them time on screen.
  for (const q of questions) {
    const left = q.from + q.durationInFrames - q.trapFrame;
    if (left < QUESTION_EXPLAIN_MIN_SEC * fps) {
      warnings.push(`${q.scene}: the question's explanations stay on screen only ${(left / fps).toFixed(1)} s after the trap is marked (aim for ${QUESTION_EXPLAIN_MIN_SEC} s)`);
    }
  }
  const totalSec = durationInFrames / fps;
  if (totalSec < profile.minTotalSec || totalSec > profile.maxTotalSec) {
    warnings.push(
      `total length ${mmss(durationInFrames, fps)} (${totalSec.toFixed(1)} s) is outside the "${opts.profile}" window ${mmss(profile.minTotalSec * fps, fps)}–${mmss(profile.maxTotalSec * fps, fps)}`,
    );
  }
  if (intercept.length && !opts.adversary) errors.push('the narration has intercepted messages but video.json has no "adversary"');
  if (profile.chispa) {
    // Review of 2026-09-29: say what the viewer will learn, and name the topic, in the first seconds.
    const title = cues.find((c) => c.id === 'title');
    if (title && title.frame / fps > TITLE_MAX_SEC) {
      warnings.push(`title cue at ${(title.frame / fps).toFixed(1)} s, after the first ${TITLE_MAX_SEC} s: say early what the viewer will learn and name the topic`);
    }
  }

  const captions = paginate(allWords, segmentStarts);

  let hash;
  if (mode === 'audio') {
    const keys = hashKeys({
      segments: analysis.segments,
      adversaryVoice,
      narrationKey: (seg) => ttsKey(voice.voice, voice.rate, voice.pitch, spokenForVoice(voice.voice, seg.parsed)),
      adversaryKeyOf: (seg) => adversaryKey(adversaryVoice, seg.intercept.text),
    });
    hash = sourceHash(sources, keys);
  } else {
    hash = sourceHash(sources);
  }

  let sfx = [];
  let sfxLibrary = null;
  if (sources.narration.sfx !== undefined) {
    try {
      sfxLibrary = readSfxLibrary(opts.sfxDir);
      const mapErrors = sfxMapErrors(sources.narration.sfx, cues, sfxLibrary, opts.sfxDir);
      errors.push(...mapErrors);
      if (!mapErrors.length) {
        sfx = placeSfx({ scenes, cues, exam, intercept, map: sources.narration.sfx, library: sfxLibrary, fps, transitionFrames: TIMING.transitionFrames, gainDb: Number.isFinite(opts.mix?.sfxDb) ? opts.mix.sfxDb : opts.clarity ? -2.2 : 0 });
      }
    } catch (err) {
      errors.push(err.message);
    }
  }

  const timeline = {
    mode,
    sourceHash: hash,
    ...(opts.clarity ? { clarity: true } : {}),
    fps,
    width: storyboard.width ?? 1920,
    height: storyboard.height ?? 1080,
    durationInFrames,
    voice: mode === 'audio' ? voice.voice : 'none',
    scenes,
    segments,
    captions,
    cues,
    exam,
    think,
    ...(intercept.length ? { intercept } : {}),
    ...(questions.length ? { questions } : {}),
    ...(sfx.length ? { sfx } : {}),
    // Written only when off, so the timelines of the videos that burn captions in stay byte-identical.
    ...(profile.captionsOnScreen === false ? { captionsOnScreen: false } : {}),
    // Same rule: only a video that overrides the corner tag (video.json "simulationLabel") carries it.
    ...(opts.simulationLabel ? { simulationLabel: opts.simulationLabel } : {}),
  };
  errors.push(...validateTimeline(timeline, { sceneIds: opts.sceneIds ?? storyboard.scenes.map((s) => s.id), maxChapters: profile.maxChapters }));
  if ((storyboard.chapters ?? []).length > profile.maxChapters) errors.push(`storyboard has ${storyboard.chapters.length} chapters; the "${opts.profile}" profile allows ${profile.maxChapters}`);
  reportOrThrow({ errors, warnings }, log);

  const transcript = buildTranscript(timeline, { title: storyboard.title, notice: trackNotice(opts.track, opts.profile, opts.simulationLabel) });
  const vtt = buildVtt(timeline);
  if (opts.write) {
    writeFileAtomic(opts.out, `${formatJson(timeline)}\n`);
    writeFileAtomic(opts.transcript, transcript);
    writeFileAtomic(captionsPathFor(opts.transcript), vtt);
    // Runs whenever narration.json has "sfx", even {} or a map that places nothing, so a library
    // regeneration or a removed mapping still cleans out video/<slug>/public/sfx/ (§4.4).
    if (sources.narration.sfx !== undefined) syncSfxFiles(sfx, sfxLibrary, opts.sfxDir, opts.publicSfxDir);
  }
  return { timeline, transcript, vtt, analysis, trailingNote: audio.trailingNote ?? null };
}

/** The WebVTT file lives next to the transcript (so test overrides redirect both). */
export function captionsPathFor(transcriptPath) {
  return /-transcript\.txt$/.test(transcriptPath)
    ? transcriptPath.replace(/-transcript\.txt$/, '-captions.vtt')
    : `${transcriptPath}.vtt`;
}

function vttTimestamp(frame, fps) {
  const ms = Math.round((frame * 1000) / fps);
  const h = Math.floor(ms / 3_600_000);
  const m = Math.floor((ms % 3_600_000) / 60_000);
  const s = Math.floor((ms % 60_000) / 1000);
  const pad = (n, w = 2) => String(n).padStart(w, '0');
  return `${pad(h)}:${pad(m)}:${pad(s)}.${pad(ms % 1000, 3)}`;
}

/**
 * WebVTT captions for the lesson player (<track> + the caption strip under the
 * video), one cue per burned-in caption page so both always show the same text.
 */
export function buildVtt(timeline) {
  const entries = timeline.captions.map((page) => ({
    from: page.from,
    to: page.to,
    text: page.lines.map((line) => line.map((w) => w.text).join(' ')).join('\n'),
  }));
  // An exam question shows its four options while the countdown runs: one cue each, merged in start order
  // (Array.sort is stable, so a page and an options cue starting together keep the page first).
  for (const q of timeline.questions ?? []) {
    entries.push({ from: q.countdownFrom, to: q.countdownFrom + q.countdownFrames, text: q.options.map((o, k) => `${'ABCD'[k]}) ${o}`).join('\n') });
  }
  entries.sort((x, y) => x.from - y.from);
  const cues = entries.map((e, k) => `${k + 1}\n${vttTimestamp(e.from, timeline.fps)} --> ${vttTimestamp(e.to, timeline.fps)}\n${e.text}`);
  return `WEBVTT\n\n${cues.join('\n\n')}\n`;
}

/** The segment of the question's scene that is playing when its answer is revealed (the scene's last one if none is). */
function revealSegmentOf(timeline, q) {
  const segs = timeline.segments.filter((x) => x.scene === q.scene);
  return segs.find((x) => x.from <= q.revealFrame && q.revealFrame < x.from + x.durationInFrames) ?? segs.at(-1);
}

export function buildTranscript(timeline, { title, notice = TRANSCRIPT_NOTICE }) {
  const lines = [title, notice, ...(isElevenLabsVoice(timeline.voice) ? [ELEVENLABS_CREDIT] : []), ''];
  timeline.scenes.forEach((s, k) => {
    const pieces = [];
    for (const seg of timeline.segments.filter((x) => x.scene === s.id)) {
      for (const i of (timeline.intercept ?? []).filter((x) => x.scene === s.id && x.from <= seg.from && seg.from < x.from + x.durationInFrames)) {
        pieces.push(`[Mensaje interceptado · ${i.adversary}] «${i.text}»`);
      }
      pieces.push(seg.text);
      // An exam question: its text after the segment that asks it, the answer and the trap after the one that reveals it.
      for (const q of (timeline.questions ?? []).filter((x) => x.scene === s.id)) {
        if (q.segment === seg.id) {
          pieces.push(`[${questionLabel(MANIFEST.track)} · ${q.badge ?? 'SY0-701'} ${q.objective}] ${q.scenario} ${q.q} ${q.options.map((o, j) => `${'ABCD'[j]}) ${o}`).join(' ')}`);
        }
        if (revealSegmentOf(timeline, q)?.id === seg.id) {
          pieces.push(`Correcta: ${'ABCD'[q.answer]} — ${q.why}. Trampa: ${'ABCD'[q.trap]} — ${q.trapWhy}.`);
        }
      }
    }
    const text = pieces.join(' ');
    lines.push(`[${mmss(s.from, timeline.fps)}] ${ROMAN[s.chapter]} · ${s.chapterTitle} — ${s.title}`);
    lines.push(text);
    if (k < timeline.scenes.length - 1) lines.push('');
  });
  return `${lines.join('\n')}\n`;
}

export function sceneTable(timeline, analysis) {
  const fps = timeline.fps;
  const rows = [['escena', 'inicio', 'dur s', 'obj s', 'Δ s', 'palabras', 'segs']];
  let words = 0;
  let budget = 0;
  for (const s of timeline.scenes) {
    const sb = analysis.scenes.find((x) => x.scene.id === s.id);
    const w = timeline.segments.filter((seg) => seg.scene === s.id).reduce((a, seg) => a + seg.words.length, 0);
    words += w;
    budget += sb.scene.wordBudget ?? 0;
    const dur = s.durationInFrames / fps;
    const target = sb.scene.targetSec ?? 0;
    rows.push([
      s.id,
      mmss(s.from, fps),
      dur.toFixed(1),
      String(target),
      `${dur - target >= 0 ? '+' : ''}${(dur - target).toFixed(1)}`,
      `${w}/${sb.scene.wordBudget ?? '?'}`,
      String(sb.segments.length),
    ]);
  }
  const total = timeline.durationInFrames / fps;
  rows.push(['TOTAL', mmss(timeline.durationInFrames, fps), total.toFixed(1), '', '', `${words}/${budget}`, String(timeline.segments.length)]);
  const widths = rows[0].map((_, c) => Math.max(...rows.map((r) => r[c].length)));
  return rows.map((r) => r.map((cell, c) => (c === 0 ? cell.padEnd(widths[c]) : cell.padStart(widths[c]))).join('  ')).join('\n');
}

async function main() {
  const { values } = parseArgs({
    options: {
      estimate: { type: 'boolean', default: false },
      storyboard: { type: 'string' },
      narration: { type: 'string' },
      lexicon: { type: 'string' },
      'tts-dir': { type: 'string' },
      'voice-dir': { type: 'string' },
      out: { type: 'string' },
      transcript: { type: 'string' },
      voice: { type: 'string' },
      rate: { type: 'string' },
      pitch: { type: 'string' },
      'full-audio': { type: 'boolean', default: false },
      'tail-ms': { type: 'string' },
      check: { type: 'boolean', default: false },
      video: { type: 'string' },
    },
    allowPositionals: false,
  });
  const abs = (p) => (p ? path.resolve(p) : undefined);
  const opts = Object.fromEntries(
    Object.entries({
      estimate: values.estimate,
      storyboard: abs(values.storyboard),
      narration: abs(values.narration),
      lexicon: abs(values.lexicon),
      ttsDir: abs(values['tts-dir']),
      voiceDir: abs(values['voice-dir']),
      out: abs(values.out),
      transcript: abs(values.transcript),
      voice: values.voice,
      rate: values.rate,
      pitch: values.pitch,
      fullAudio: values['full-audio'],
      tailMs: values['tail-ms'] !== undefined ? Number(values['tail-ms']) : undefined,
      write: !values.check,
    }).filter(([, v]) => v !== undefined),
  );
  const { timeline, analysis, trailingNote } = await buildTimeline(opts);
  console.log(sceneTable(timeline, analysis));
  if (trailingNote) console.log(trailingNote);
  console.log(
    `${timeline.mode} · ${timeline.segments.length} segmentos · ${timeline.captions.length} páginas de subtítulos · ${timeline.cues.length} cues · ${timeline.exam.length} tarjetas de examen · ${timeline.think.length} pausas para pensar${timeline.questions?.length ? ` · ${timeline.questions.length} preguntas de examen` : ''}`,
  );
  if (opts.write !== false) {
    console.log(`timeline   -> ${opts.out ?? PATHS.timeline}`);
    console.log(`transcript -> ${opts.transcript ?? PATHS.transcript}`);
    console.log(`captions   -> ${captionsPathFor(opts.transcript ?? PATHS.transcript)}`);
  } else {
    console.log('--check: nothing written');
  }
  const stale = existsSync(opts.ttsDir ?? PATHS.ttsDir)
    ? readdirSync(opts.ttsDir ?? PATHS.ttsDir).filter((f) => f.endsWith('.json') && !f.endsWith('-intercept.json') && !timeline.segments.some((s) => `${s.id}.json` === f))
    : [];
  if (!opts.estimate && stale.length) console.warn(`  aviso: TTS files for segments no longer in narration.json: ${stale.join(', ')}`);
}

if (isMainModule(import.meta.url)) {
  main().catch((err) => {
    console.error(`build-timeline: ${err.validation ? '' : 'error: '}${err.message}`);
    if (!err.validation && process.env.DEBUG) console.error(err.stack);
    process.exit(1);
  });
}
