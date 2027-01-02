import type { Confirmation } from './notebook';
import { matchesRevision, signature } from './notebook';
import type { Conf, Question, TrackId } from './types';
import { EXAM_DRAFT_PREFIX } from './examDraftStorage';

export { EXAM_DRAFT_PREFIX };

/**
 * A common timed exam in progress (GCTI, Redes y ENS). Kept in its own local,
 * versioned and bounded key, outside the synced profile: reloading or closing
 * the tab must not restart the clock or lose confirmed answers.
 *
 * Only what the learner did is stored: which questions, in which order, and
 * which option they confirmed. Nothing here says whether an answer is right.
 */
const MAX_BYTES = 24_000;

export interface ExamAnswer {
  /** Index into the question's authored choices; -1 when left blank. */
  chosen: number;
  /** When the answer was confirmed. Absent for a blank. */
  time?: number;
  day?: string;
}

export interface ExamDraft {
  v: 1;
  track: TrackId;
  /** Profile reset counter at the start: a reset invalidates the attempt. */
  generation: number;
  n: number;
  minutes: number;
  /** Picks the questions and the order of their options. */
  seed: string;
  started: number;
  /** Absolute end of the attempt. The clock never restarts from `minutes`. */
  deadline: number;
  /** Question id and content signature, in presentation order. */
  revision: [string, number][];
  answers: ExamAnswer[];
  /** Option selected but not yet confirmed on the current question. */
  chosen: number | null;
  conf: Conf;
  /** The tab that last continued the attempt. */
  tab: string;
  /** In memory only, never stored: set for the first write of a new attempt. */
  fresh?: boolean;
}

export type ExamDraftRead =
  | { status: 'none' }
  | { status: 'unavailable' }
  /** Stored by a newer or damaged version: kept as is, never overwritten silently. */
  | { status: 'unreadable'; raw: string }
  | { status: 'ok'; draft: ExamDraft };

type Store = Pick<Storage, 'getItem' | 'setItem' | 'removeItem'>;

function storage(): Store | null {
  try {
    return globalThis.localStorage ?? null;
  } catch {
    return null;
  }
}

const isIndex = (n: unknown) => Number.isSafeInteger(n) && (n as number) >= 0;

function parse(raw: string, track: TrackId): ExamDraft | null {
  if (raw.length > MAX_BYTES) return null;
  const d = JSON.parse(raw) as ExamDraft;
  if (!d || d.v !== 1 || d.track !== track || !isIndex(d.generation) || !isIndex(d.n) || d.n < 1 ||
      !isIndex(d.minutes) || d.minutes < 1 || typeof d.seed !== 'string' || d.seed.length > 100 ||
      !isIndex(d.started) || !isIndex(d.deadline) || d.deadline < d.started ||
      typeof d.tab !== 'string' || d.tab.length > 40 || !['low', 'med', 'high'].includes(d.conf) ||
      !(d.chosen === null || isIndex(d.chosen)) ||
      !Array.isArray(d.revision) || !d.revision.length || d.revision.length > d.n ||
      !d.revision.every(p => Array.isArray(p) && p.length === 2 && typeof p[0] === 'string' && Number.isSafeInteger(p[1])) ||
      !Array.isArray(d.answers) || d.answers.length > d.revision.length ||
      !d.answers.every(a => a && Number.isSafeInteger(a.chosen) && a.chosen >= -1 &&
        (a.time === undefined || isIndex(a.time)) && (a.day === undefined || /^\d{4}-\d\d-\d\d$/.test(a.day))))
    return null;
  return d;
}

export function readExamDraft(track: TrackId, store: Store | null = storage()): ExamDraftRead {
  if (!store) return { status: 'unavailable' };
  let raw: string | null;
  try {
    raw = store.getItem(EXAM_DRAFT_PREFIX + track);
  } catch {
    return { status: 'unavailable' };
  }
  if (raw === null) return { status: 'none' };
  try {
    const draft = parse(raw, track);
    return draft ? { status: 'ok', draft } : { status: 'unreadable', raw };
  } catch {
    return { status: 'unreadable', raw };
  }
}

/** Why a stored attempt can or cannot be continued with today's content. */
export type ExamDraftCheck =
  | { state: 'resumable'; review: { q: Question; chosen: number; ok: boolean; confirmed?: Confirmation }[] }
  | { state: 'expired'; review: { q: Question; chosen: number; ok: boolean; confirmed?: Confirmation }[] }
  /** A lesson or bank update changed one of the questions of the attempt. */
  | { state: 'changed' }
  /** The profile was reset after the attempt started. */
  | { state: 'stale' };

/**
 * Rebuilds the attempt from the questions the same seed draws today. Any
 * difference in ids, wording or answer key makes it non-resumable rather than
 * silently grading against different content.
 */
export function checkExamDraft(draft: ExamDraft, questions: Question[], generation: number, now: number): ExamDraftCheck {
  if (draft.generation !== generation) return { state: 'stale' };
  if (questions.length !== draft.revision.length ||
      !questions.every((q, i) => q.id === draft.revision[i][0] && matchesRevision(q.id, draft.revision[i][1], signature(q))))
    return { state: 'changed' };
  const current = questions[draft.answers.length];
  if (draft.answers.some((a, i) => a.chosen >= questions[i].choices.length) ||
      (draft.chosen !== null && (!current || draft.chosen >= current.choices.length)))
    return { state: 'changed' };
  const review = draft.answers.map((a, i) => ({
    q: questions[i],
    chosen: a.chosen,
    ok: a.chosen === questions[i].answer,
    ...(a.time !== undefined && a.day ? { confirmed: { time: a.time, day: a.day } } : {}),
  }));
  // A finished attempt is removed when it is graded, so a full list here means the
  // tab closed between the last answer and the result: grade it rather than reopen it.
  return { state: now >= draft.deadline || review.length >= questions.length ? 'expired' : 'resumable', review };
}

export type ExamDraftSave = 'saved' | 'failed' | 'taken';

/**
 * Writes the attempt for this tab. Refuses when another tab continued, finished
 * or discarded it in the meantime, so one attempt is never graded twice.
 */
export function saveExamDraft(draft: ExamDraft, store: Store | null = storage()): ExamDraftSave {
  if (!store) return 'failed';
  const key = EXAM_DRAFT_PREFIX + draft.track;
  try {
    const current = readExamDraft(draft.track, store);
    // Never replace a record we could not inspect, even if writes still work.
    if (current.status === 'unavailable') return 'failed';
    if (current.status === 'unreadable') return 'taken';
    if (current.status === 'ok' && (current.draft.seed !== draft.seed || current.draft.tab !== draft.tab)) return 'taken';
    // The first write creates the record; later ones need it to still be there.
    if (current.status === 'none' && !draft.fresh) return 'taken';
    const { fresh: _fresh, ...stored } = draft;
    const next = JSON.stringify(stored);
    if (next.length > MAX_BYTES) return 'failed';
    store.setItem(key, next);
    return 'saved';
  } catch {
    return 'failed';
  }
}

/** Takes the attempt over for this tab; any other tab showing it stops. */
export function claimExamDraft(track: TrackId, tab: string, expected: ExamDraft, store: Store | null = storage()): ExamDraft | null {
  const current = readExamDraft(track, store);
  if (current.status !== 'ok' || !store) return null;
  // The rendered button can lag behind another tab's confirmed answers or a
  // replacement attempt. Refuse that stale snapshot rather than take it over.
  if (JSON.stringify(current.draft) !== JSON.stringify(expected)) return null;
  const draft = { ...current.draft, tab };
  try {
    store.setItem(EXAM_DRAFT_PREFIX + track, JSON.stringify(draft));
    return draft;
  } catch {
    return null;
  }
}

/**
 * True when this tab still owns the attempt: the moment to grade it. A missing
 * record means another tab already finished or discarded it.
 */
export function ownsExamDraft(track: TrackId, seed: string, tab: string, store: Store | null = storage()): boolean {
  const current = readExamDraft(track, store);
  return current.status === 'ok' && current.draft.seed === seed && current.draft.tab === tab;
}

export function clearExamDraft(track: TrackId, store: Store | null = storage()): boolean {
  if (!store) return false;
  try {
    store.removeItem(EXAM_DRAFT_PREFIX + track);
    return true;
  } catch {
    return false;
  }
}

export type ExamDraftClear = 'cleared' | 'changed' | 'failed';

/** The learner confirmed a specific displayed draft. Recheck it before deleting,
 * including unreadable bytes; localStorage is not a cross-tab transaction. */
export function discardExamDraft(track: TrackId, expected: ExamDraftRead, store: Store | null = storage()): ExamDraftClear {
  if (!store || expected.status === 'unavailable') return 'failed';
  const current = readExamDraft(track, store);
  if (current.status === 'unavailable') return 'failed';
  if (expected.status === 'ok' && current.status === 'ok') {
    if (JSON.stringify(expected.draft) !== JSON.stringify(current.draft)) return 'changed';
  } else if (expected.status === 'unreadable' && current.status === 'unreadable') {
    if (expected.raw !== current.raw) return 'changed';
  } else {
    return 'changed';
  }
  return clearExamDraft(track, store) ? 'cleared' : 'failed';
}

/** An explicit discard must refer to the displayed draft and profile. Track
 * observed cross-tab changes too: a browser's localStorage view may lag. */
export interface ExamDiscardIntent {
  expected: ExamDraftRead;
  generation: number;
  storageRevision: number;
}

export function confirmExamDiscard(
  track: TrackId, intent: ExamDiscardIntent, generation: number, storageRevision: number,
  store: Store | null = storage(),
): ExamDraftClear {
  if (intent.generation !== generation || intent.storageRevision !== storageRevision) return 'changed';
  return discardExamDraft(track, intent.expected, store);
}

/** A grade may proceed only after this tab's persisted attempt was removed.
 * A storage failure is distinguishable from another tab taking ownership. */
export function finishExamDraft(track: TrackId, seed: string, tab: string, store: Store | null = storage()): ExamDraftClear {
  if (!store) return 'failed';
  const current = readExamDraft(track, store);
  if (current.status === 'unavailable' || current.status === 'unreadable') return 'failed';
  if (current.status !== 'ok' || current.draft.seed !== seed || current.draft.tab !== tab) return 'changed';
  return clearExamDraft(track, store) ? 'cleared' : 'failed';
}

export const newTabId = () => Math.random().toString(36).slice(2, 12);
