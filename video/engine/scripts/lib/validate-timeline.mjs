// Structural check of a Timeline object against src/timeline/types.ts.
// Keys must match exactly (no missing, no extra) and every frame is an integer.

const SHAPES = {
  Timeline: ['mode', 'sourceHash', 'fps', 'width', 'height', 'durationInFrames', 'voice', 'scenes', 'segments', 'captions', 'cues', 'exam', 'think'],
  SceneTiming: ['id', 'chapter', 'chapterTitle', 'title', 'from', 'durationInFrames'],
  TimedSegment: ['id', 'scene', 'text', 'from', 'audioFrames', 'durationInFrames', 'audio', 'words'],
  TimedWord: ['text', 'from', 'to'],
  CaptionPage: ['from', 'to', 'lines'],
  CuePoint: ['scene', 'id', 'frame'],
  ExamCue: ['scene', 'from', 'durationInFrames', 'objective', 'text'],
  ThinkPrompt: ['scene', 'from', 'durationInFrames', 'q'],
  InterceptCue: ['scene', 'from', 'durationInFrames', 'adversary', 'text'],
  QuestionCue: ['scene', 'segment', 'from', 'durationInFrames', 'countdownFrom', 'countdownFrames', 'revealFrame', 'trapFrame', 'objective', 'scenario', 'q', 'options', 'answer', 'trap', 'why', 'trapWhy'],
  SfxCue: ['from', 'sound', 'src', 'durationInFrames', 'volume'],
};

/** Keys a shape may carry in addition to SHAPES (only written when non-empty). */
const OPTIONAL = {
  Timeline: ['intercept', 'questions', 'sfx', 'captionsOnScreen', 'simulationLabel', 'clarity'],
  InterceptCue: ['audio', 'audioFrom', 'audioFrames'],
  ExamCue: ['badge'],
  QuestionCue: ['badge', 'tag'],
};

/**
 * @param {object} t timeline
 * @param {{sceneIds?: string[], maxChapters?: number}} [opts] allowed scene ids (the storyboard's; any id
 *   when omitted) and the chapter ceiling of the video's profile (default 5)
 * @returns {string[]} errors (empty when valid)
 */
export function validateTimeline(t, opts = {}) {
  const sceneIds = opts.sceneIds ? new Set(opts.sceneIds) : null;
  const maxChapters = opts.maxChapters ?? 5;
  const errors = [];
  const keys = (obj, shape, where) => {
    if (obj === null || typeof obj !== 'object' || Array.isArray(obj)) {
      errors.push(`${where}: expected an object`);
      return false;
    }
    const want = SHAPES[shape];
    const have = Object.keys(obj);
    const missing = want.filter((k) => !have.includes(k));
    const extra = have.filter((k) => !want.includes(k) && !(OPTIONAL[shape] ?? []).includes(k));
    if (missing.length) errors.push(`${where}: missing ${missing.join(', ')}`);
    if (extra.length) errors.push(`${where}: unexpected ${extra.join(', ')}`);
    return !missing.length;
  };
  const int = (v, where, min = 0) => {
    if (!Number.isInteger(v) || v < min) errors.push(`${where}: expected an integer >= ${min}, got ${JSON.stringify(v)}`);
  };
  const str = (v, where, nonEmpty = true) => {
    if (typeof v !== 'string' || (nonEmpty && !v)) errors.push(`${where}: expected a${nonEmpty ? ' non-empty' : ''} string`);
  };
  const word = (w, where) => {
    if (!keys(w, 'TimedWord', where)) return;
    str(w.text, `${where}.text`);
    int(w.from, `${where}.from`);
    int(w.to, `${where}.to`);
    if (w.to <= w.from) errors.push(`${where}: to (${w.to}) must be > from (${w.from})`);
  };

  if (!keys(t, 'Timeline', 'timeline')) return errors;
  if (t.mode !== 'audio' && t.mode !== 'estimate') errors.push(`timeline.mode: must be "audio" or "estimate"`);
  str(t.sourceHash, 'timeline.sourceHash');
  int(t.fps, 'timeline.fps', 1);
  int(t.width, 'timeline.width', 1);
  int(t.height, 'timeline.height', 1);
  int(t.durationInFrames, 'timeline.durationInFrames', 1);
  str(t.voice, 'timeline.voice');
  for (const k of ['scenes', 'segments', 'captions', 'cues', 'exam', 'think']) {
    if (!Array.isArray(t[k])) errors.push(`timeline.${k}: expected an array`);
  }
  if (errors.length) return errors;

  const total = t.durationInFrames;
  let prevEnd = 0;
  t.scenes.forEach((s, k) => {
    const where = `scenes[${k}]`;
    if (!keys(s, 'SceneTiming', where)) return;
    if (typeof s.id !== 'string' || (sceneIds && !sceneIds.has(s.id))) errors.push(`${where}.id: unknown scene ${JSON.stringify(s.id)}`);
    if (!Number.isInteger(s.chapter) || s.chapter < 1 || s.chapter > maxChapters) errors.push(`${where}.chapter: must be 1..${maxChapters}`);
    str(s.chapterTitle, `${where}.chapterTitle`);
    str(s.title, `${where}.title`);
    int(s.from, `${where}.from`);
    int(s.durationInFrames, `${where}.durationInFrames`, 1);
    if (s.from !== prevEnd) errors.push(`${where}: starts at ${s.from}, previous scene ends at ${prevEnd}`);
    prevEnd = s.from + s.durationInFrames;
  });
  if (prevEnd !== total) errors.push(`scenes end at ${prevEnd} but durationInFrames is ${total}`);
  const sceneOf = new Map(t.scenes.map((s) => [s.id, s]));

  let prevSegEnd = 0;
  t.segments.forEach((seg, k) => {
    const where = `segments[${k}] ${seg?.id ?? ''}`;
    if (!keys(seg, 'TimedSegment', where)) return;
    str(seg.id, `${where}.id`);
    if (!sceneOf.has(seg.scene)) errors.push(`${where}.scene: not in scenes`);
    str(seg.text, `${where}.text`);
    int(seg.from, `${where}.from`);
    int(seg.audioFrames, `${where}.audioFrames`, 1);
    int(seg.durationInFrames, `${where}.durationInFrames`, 1);
    if (seg.durationInFrames < seg.audioFrames) errors.push(`${where}: durationInFrames < audioFrames`);
    if (seg.audio !== null && (typeof seg.audio !== 'string' || !/^voice\/[\w-]+\.mp3$/.test(seg.audio))) errors.push(`${where}.audio: expected null or "voice/<id>.mp3"`);
    if (t.mode === 'audio' && seg.audio === null) errors.push(`${where}.audio: null in audio mode`);
    if (t.mode === 'estimate' && seg.audio !== null) errors.push(`${where}.audio: must be null in estimate mode`);
    if (seg.from < prevSegEnd) errors.push(`${where}: overlaps the previous segment`);
    prevSegEnd = seg.from + seg.durationInFrames;
    const sc = sceneOf.get(seg.scene);
    if (sc && (seg.from < sc.from || prevSegEnd > sc.from + sc.durationInFrames)) errors.push(`${where}: outside its scene`);
    if (!Array.isArray(seg.words) || !seg.words.length) errors.push(`${where}.words: expected a non-empty array`);
    else {
      let prevFrom = -1;
      seg.words.forEach((w, q) => {
        word(w, `${where}.words[${q}]`);
        if (w.from < prevFrom) errors.push(`${where}.words[${q}]: starts before the previous word`);
        prevFrom = w.from;
        if (w.from < seg.from || w.from > seg.from + seg.durationInFrames) errors.push(`${where}.words[${q}]: outside its segment`);
      });
      if (seg.words.map((w) => w.text).join(' ') !== seg.text) errors.push(`${where}: words do not spell the segment text`);
    }
  });

  let prevPageTo = 0;
  t.captions.forEach((page, k) => {
    const where = `captions[${k}]`;
    if (!keys(page, 'CaptionPage', where)) return;
    int(page.from, `${where}.from`);
    int(page.to, `${where}.to`);
    if (page.to <= page.from) errors.push(`${where}: to must be > from`);
    if (page.from < prevPageTo) errors.push(`${where}: overlaps the previous page`);
    if (page.to > total) errors.push(`${where}: ends after the video`);
    prevPageTo = page.to;
    if (!Array.isArray(page.lines) || page.lines.length < 1 || page.lines.length > 2) errors.push(`${where}.lines: expected 1 or 2 lines`);
    else page.lines.forEach((line, q) => (Array.isArray(line) && line.length ? line.forEach((w, r) => word(w, `${where}.lines[${q}][${r}]`)) : errors.push(`${where}.lines[${q}]: empty line`)));
  });

  t.cues.forEach((c, k) => {
    const where = `cues[${k}]`;
    if (!keys(c, 'CuePoint', where)) return;
    if (!sceneOf.has(c.scene)) errors.push(`${where}.scene: not in scenes`);
    str(c.id, `${where}.id`);
    int(c.frame, `${where}.frame`);
    const sc = sceneOf.get(c.scene);
    if (sc && (c.frame < sc.from || c.frame >= sc.from + sc.durationInFrames)) errors.push(`${where} ${c.id}: frame ${c.frame} outside its scene`);
  });
  const ids = t.cues.map((c) => `${c.scene}/${c.id}`);
  if (new Set(ids).size !== ids.length) errors.push('cues: duplicate scene/id pair');

  t.exam.forEach((e, k) => {
    const where = `exam[${k}]`;
    if (!keys(e, 'ExamCue', where)) return;
    if (!sceneOf.has(e.scene)) errors.push(`${where}.scene: not in scenes`);
    int(e.from, `${where}.from`);
    int(e.durationInFrames, `${where}.durationInFrames`, 1);
    str(e.objective, `${where}.objective`);
    str(e.text, `${where}.text`);
    if (e.badge !== undefined) str(e.badge, `${where}.badge`);
  });
  t.think.forEach((p, k) => {
    const where = `think[${k}]`;
    if (!keys(p, 'ThinkPrompt', where)) return;
    if (!sceneOf.has(p.scene)) errors.push(`${where}.scene: not in scenes`);
    int(p.from, `${where}.from`);
    int(p.durationInFrames, `${where}.durationInFrames`, 1);
    str(p.q, `${where}.q`);
  });
  if (t.intercept !== undefined) {
    if (!Array.isArray(t.intercept) || !t.intercept.length) errors.push('timeline.intercept: when present, a non-empty array');
    else {
      t.intercept.forEach((x, k) => {
        const where = `intercept[${k}]`;
        if (!keys(x, 'InterceptCue', where)) return;
        if (!sceneOf.has(x.scene)) errors.push(`${where}.scene: not in scenes`);
        int(x.from, `${where}.from`);
        int(x.durationInFrames, `${where}.durationInFrames`, 1);
        str(x.adversary, `${where}.adversary`);
        str(x.text, `${where}.text`);
        const voiced = ['audio', 'audioFrom', 'audioFrames'].filter((k) => k in x);
        if (voiced.length && voiced.length < 3) errors.push(`${where}: audio, audioFrom and audioFrames go together`);
        if (voiced.length === 3) {
          str(x.audio, `${where}.audio`);
          int(x.audioFrom, `${where}.audioFrom`, x.from);
          int(x.audioFrames, `${where}.audioFrames`, 1);
        }
        const sc = sceneOf.get(x.scene);
        if (sc && (x.from < sc.from || x.from + x.durationInFrames > sc.from + sc.durationInFrames)) errors.push(`${where}: outside its scene`);
      });
    }
  }
  if (t.questions !== undefined) {
    if (!Array.isArray(t.questions) || !t.questions.length) errors.push('timeline.questions: when present, a non-empty array');
    else {
      const segOf = new Map(t.segments.map((x) => [x.id, x]));
      const perScene = new Set();
      t.questions.forEach((x, k) => {
        const where = `questions[${k}]`;
        if (!keys(x, 'QuestionCue', where)) return;
        const sc = sceneOf.get(x.scene);
        if (!sc) errors.push(`${where}.scene: not in scenes`);
        if (perScene.has(x.scene)) errors.push(`${where}: a second question in ${x.scene} (max 1 per scene)`);
        perScene.add(x.scene);
        const seg = segOf.get(x.segment);
        if (!seg || seg.scene !== x.scene) errors.push(`${where}.segment: not a segment of ${x.scene}`);
        int(x.from, `${where}.from`);
        int(x.durationInFrames, `${where}.durationInFrames`, 1);
        int(x.countdownFrom, `${where}.countdownFrom`);
        int(x.countdownFrames, `${where}.countdownFrames`, 1);
        int(x.revealFrame, `${where}.revealFrame`);
        int(x.trapFrame, `${where}.trapFrame`);
        for (const f of ['objective', 'scenario', 'q', 'why', 'trapWhy']) str(x[f], `${where}.${f}`);
        if (x.badge !== undefined) str(x.badge, `${where}.badge`);
        if (x.tag !== undefined) str(x.tag, `${where}.tag`);
        if (!Array.isArray(x.options) || x.options.length !== 4 || x.options.some((o) => typeof o !== 'string' || !o)) errors.push(`${where}.options: expected exactly four non-empty strings`);
        const idx = (v) => Number.isInteger(v) && v >= 0 && v <= 3;
        if (!idx(x.answer)) errors.push(`${where}.answer: expected an index from 0 to 3`);
        if (!idx(x.trap)) errors.push(`${where}.trap: expected an index from 0 to 3`);
        else if (x.trap === x.answer) errors.push(`${where}.trap: must differ from answer`);
        if (!sc) return;
        const end = sc.from + sc.durationInFrames;
        if (x.from < sc.from || x.from + x.durationInFrames > end) errors.push(`${where}: outside its scene`);
        if (seg && seg.scene === x.scene && x.countdownFrom < seg.from + seg.audioFrames) errors.push(`${where}.countdownFrom: before its segment's audio ends`);
        if (x.countdownFrom + x.countdownFrames > end) errors.push(`${where}: the countdown leaves its scene`);
        if (x.revealFrame < sc.from || x.revealFrame >= end) errors.push(`${where}.revealFrame: ${x.revealFrame} outside its scene`);
        else if (x.revealFrame < x.countdownFrom + x.countdownFrames) errors.push(`${where}: reveals before its countdown ends`);
        if (x.trapFrame < x.revealFrame) errors.push(`${where}.trapFrame: before revealFrame`);
        else if (x.trapFrame >= end) errors.push(`${where}.trapFrame: ${x.trapFrame} outside its scene`);
      });
    }
  }
  if (t.captionsOnScreen !== undefined && t.captionsOnScreen !== false) errors.push('timeline.captionsOnScreen: when present, false');
  if (t.clarity !== undefined && t.clarity !== true) errors.push('timeline.clarity: when present, true');
  if (t.simulationLabel !== undefined && (typeof t.simulationLabel !== 'string' || !t.simulationLabel.trim())) errors.push('timeline.simulationLabel: when present, a non-empty string');
  if (t.sfx !== undefined) {
    if (!Array.isArray(t.sfx) || !t.sfx.length) errors.push('timeline.sfx: when present, a non-empty array');
    else {
      t.sfx.forEach((s, k) => {
        const where = `sfx[${k}]`;
        if (!keys(s, 'SfxCue', where)) return;
        int(s.from, `${where}.from`);
        str(s.sound, `${where}.sound`);
        if (typeof s.src !== 'string' || !s.src.startsWith('sfx/')) errors.push(`${where}.src: expected "sfx/<file>"`);
        int(s.durationInFrames, `${where}.durationInFrames`, 1);
        if (typeof s.volume !== 'number' || !(s.volume > 0 && s.volume <= 1)) errors.push(`${where}.volume: expected a number in (0, 1]`);
      });
    }
  }
  return errors;
}
