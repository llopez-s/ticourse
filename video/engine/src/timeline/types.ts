/**
 * Contract between the Node timeline builder (scripts/build-timeline.mjs) and
 * the Remotion composition. Every frame number is ABSOLUTE (video frame) unless
 * a field says otherwise. The builder is the only writer of timeline.json.
 */

/** Scene ids come from each video's storyboard.json (e.g. "s01-hook"). */
export type SceneId = string;

/** 1-based; the ceiling depends on the video's profile (see scripts/lib/profiles.mjs). */
export type ChapterNumber = number;

/** One display token (word + attached punctuation) with its spoken interval. */
export interface TimedWord {
  text: string;
  /** First frame the word is being spoken. */
  from: number;
  /** Frame after the last spoken frame (exclusive). Always > from. */
  to: number;
}

export interface TimedSegment {
  id: string;
  scene: SceneId;
  /** Display text (what captions and the transcript show). */
  text: string;
  /** Frame at which this segment's audio starts. */
  from: number;
  /** Length of the audio in frames (ceil). */
  audioFrames: number;
  /** audioFrames + the pause (and any think hold) that follows it. */
  durationInFrames: number;
  /** Path relative to the Remotion public dir, e.g. "voice/s01-01.mp3"; null in estimate mode. */
  audio: string | null;
  words: TimedWord[];
}

/** One caption page: 1–2 lines, each line a list of timed display tokens. */
export interface CaptionPage {
  from: number;
  /** Exclusive. */
  to: number;
  lines: TimedWord[][];
}

export interface SceneTiming {
  id: SceneId;
  chapter: ChapterNumber;
  chapterTitle: string;
  title: string;
  /** Nominal start. The scene's visuals begin TRANSITION_FRAMES earlier (except the first). */
  from: number;
  /** Nominal length: from this scene's start to the next scene's start. */
  durationInFrames: number;
}

export interface CuePoint {
  scene: SceneId;
  id: string;
  frame: number;
}

export interface ExamCue {
  scene: SceneId;
  from: number;
  durationInFrames: number;
  /** Exam objective shown on the card, e.g. "4.4" (SY0-701) or a GCTI domain ("Intrusion Analysis"). */
  objective: string;
  /** Exam named on the badge; absent means "SY0-701" (Security+ timelines predate it). */
  badge?: string;
  text: string;
}

export interface ThinkPrompt {
  scene: SceneId;
  from: number;
  durationInFrames: number;
  q: string;
}

/** One sound effect (build-timeline, from scripts/lib/sfx.mjs). */
export interface SfxCue {
  from: number;
  /** Library name, e.g. "glitch". */
  sound: string;
  /** Path in the video's public dir, e.g. "sfx/glitch.mp3". */
  src: string;
  /** How long it plays (cuts a loop such as typing). */
  durationInFrames: number;
  /** Linear mix volume, 0–1 (the voices play at 1). */
  volume: number;
}

/** A message from the section's adversary: shown on screen, voiced when the video has adversaryVoice. */
export interface InterceptCue {
  scene: SceneId;
  /** First frame of the silent lead before the answering segment's audio. */
  from: number;
  /** Until the answering segment's pause ends. */
  durationInFrames: number;
  /** The section adversary from video.json, e.g. "SILENT PAGER". */
  adversary: string;
  text: string;
  /** The adversary's voice, e.g. "voice/s03-04-intercept.mp3" — only when narration.json has adversaryVoice. */
  audio?: string;
  /** Frame the voice starts (the message starts typing). */
  audioFrom?: number;
  /** Length of the voice in frames. */
  audioFrames?: number;
}

/** An on-screen exam question (caso profiles): the card enters with the voice, counts down in silence, then reveals. */
export interface QuestionCue {
  scene: SceneId;
  segment: string;
  /** Start of the question segment: the card enters with the voice. */
  from: number;
  /** Until the end of its scene. */
  durationInFrames: number;
  /** First silent frame after the segment's audio. */
  countdownFrom: number;
  countdownFrames: number;
  revealFrame: number;
  trapFrame: number;
  objective: string;
  /** Exam named on the badge; absent means "SY0-701", as on ExamCue. */
  badge?: string;
  /** Optional label under the panel, above the veil (e.g. «pregunta tipo test · ejemplo»). */
  tag?: string;
  scenario: string;
  q: string;
  options: [string, string, string, string];
  answer: 0 | 1 | 2 | 3;
  trap: 0 | 1 | 2 | 3;
  why: string;
  trapWhy: string;
}

export interface Timeline {
  /** Opt-in presentation for new lessons, set in video.json before recording. */
  clarity?: boolean;
  mode: 'audio' | 'estimate';
  /** sha256 of narration.json + lexicon.json + storyboard.json used to build this file. */
  sourceHash: string;
  fps: number;
  width: number;
  height: number;
  durationInFrames: number;
  voice: string;
  scenes: SceneTiming[];
  segments: TimedSegment[];
  captions: CaptionPage[];
  cues: CuePoint[];
  exam: ExamCue[];
  think: ThinkPrompt[];
  /** Present only when the video has intercepted messages. */
  intercept?: InterceptCue[];
  /** Present only when the narration has exam questions. */
  questions?: QuestionCue[];
  /** Present only when narration.json has "sfx". */
  sfx?: SfxCue[];
  /** Present (false) only when captions are not burned in: YouTube videos, which carry the VTT instead. */
  captionsOnScreen?: false;
  /** Present only when video.json has "simulationLabel": replaces the corner tag's default text (a video of real cases). */
  simulationLabel?: string;
}

/** What every scene component receives. All frames are LOCAL to the scene's Sequence. */
export interface SceneProps {
  /** Local length of the scene's Sequence, including the enter overlap. */
  durationInFrames: number;
  /** Frames of overlap with the previous scene at the start (0 for the first scene). */
  enterFrames: number;
  /** Local frame at which cue `id` fires. Throws on an unknown id so typos fail fast. */
  cue: (id: string) => number;
  /** This scene's narration segments in local frames. */
  segments: { id: string; from: number; to: number }[];
}
