import { PROFILE_RESET_STORAGE_KEY } from './storageKeys';
import type { CardState, Question, TrackId } from './types';
import { review } from './srs';
import { todayStr } from './util';

export interface Mistake {
  id: string;
  signature: number;
  chosen: number;
  misses: number;
  blanks: number;
  last: number;
  attempted: number;
  immediate: boolean;
  schedule: CardState;
}

export function isReviewDue(m: Mistake, now: number, today: string) {
  return m.schedule.reps < 2 && today >= m.schedule.due && now - m.attempted >= 86400000;
}

// Choose due recall before immediate practice. Within each group, revisit
// recurring errors first, then the least recently attempted questions.
export function reviewQueue<T extends { m: Mistake }>(rows: T[], now: number, today: string) {
  if (rows.length < 32) return [...rows].sort(({m:a}, {m:b}) =>
    Number(isReviewDue(b, now, today)) - Number(isReviewDue(a, now, today)) ||
    Number(b.misses >= 2) - Number(a.misses >= 2) ||
    a.attempted - b.attempted);
  const groups: T[][] = [[], [], [], []];
  for (const row of rows) {
    // The two Boolean priorities form four disjoint buckets, in sort order.
    const group = Number(!isReviewDue(row.m, now, today)) * 2 + Number(!(row.m.misses >= 2));
    groups[group].push(row);
  }
  for (const group of groups) group.sort(({ m: a }, { m: b }) => a.attempted - b.attempted);
  return groups[0].concat(groups[1], groups[2], groups[3]);
}

/** An explicit short notebook session proposed by the dashboard. */
export type PlannedReview = { mode: 'due' | 'practice'; limit: number };

export function plannedReview(params: URLSearchParams): PlannedReview | null {
  const mode = params.get('review');
  const raw = params.get('limit');
  if ((mode !== 'due' && mode !== 'practice') || !raw || !/^[1-9]\d?$/.test(raw)
    || params.getAll('review').length !== 1 || params.getAll('limit').length !== 1) return null;
  const limit = Number(raw);
  if (limit > (mode === 'practice' ? 3 : 10)) return null;
  return { mode, limit };
}

/** Re-evaluate the exact pool when the student opens the plan, not when it was suggested. */
export function plannedReviewQueue<T extends { m: Mistake }>(
  rows: T[], plan: PlannedReview, now: number, today: string,
): T[] {
  return reviewQueue(rows.filter(({m}) => m.schedule.reps < 2
    && isReviewDue(m, now, today) === (plan.mode === 'due')), now, today).slice(0, plan.limit);
}

export function signature(q: Question) {
  let n = 0;
  for (const c of JSON.stringify([q.prompt, q.choices, q.answer])) n = (Math.imul(n, 31) + c.charCodeAt(0)) | 0;
  return n;
}

// Reviewed wording changes that preserve option identity and order. Both signatures
// pin the precise versions, including the prompt, distractors and answer index.
const wordingChanges = new Map<string, [number, number]>([
  ['sp1m7q4', [-58624328, 1279878134]],
  ['sp1m7q6', [-753986897, 632886576]],
  ['sp2m8q3', [1718978176, 1152453378]],
  ['sp4m2q5', [-1332817145, -1738057218]],
  ['sp4m9q6', [1644690296, 1738967130]],
  ['s5m4q9', [1726519192, -1708240334]],
  ['op3m6q3', [333594, 1975858213]],
  ['op5m4q3', [383734704, 1230147514]],
  ['op5m4q4', [-205503354, -2132705481]],
]);

export function matches(m: Mistake, q: Question) {
  if (m.id !== q.id || m.chosen >= q.choices.length) return false;
  return matchesRevision(q.id, m.signature, signature(q));
}

export function matchesRevision(id: string, previous: number, current: number) {
  if (previous === current) return true;
  const change = wordingChanges.get(id);
  return !!change && previous === change[0] && current === change[1];
}

/** Join the current notebook to the immutable question catalogue without
 * displaying retired, reordered or otherwise incompatible corrections. */
export function projectNotebookRows<T extends { q: Question }>(
  list: readonly Mistake[] | null, questions: ReadonlyMap<string, T>,
): (T & { m: Mistake })[] {
  return (list ?? []).flatMap(m => {
    const item = questions.get(m.id);
    return item && matches(m, item.q) ? [{ ...item, m }] : [];
  });
}

// The answer may be committed long before a timed assessment releases its results.
// This timestamp lives only in the open attempt, never in the stored notebook.
export type Confirmation = { time: number; day: string };

export function updateMistake(
  previous: Mistake | undefined, q: Question, chosen: number, now: number, today: string,
  confirmed?: Confirmation,
): Mistake | undefined {
  const prior = previous && matches(previous, q) ? previous : undefined;
  if (chosen !== q.answer) return {
    id: q.id, signature: prior?.signature ?? signature(q), chosen,
    misses: (prior?.misses ?? 0) + Number(chosen >= 0),
    blanks: (prior?.blanks ?? 0) + Number(chosen < 0),
    last: now, attempted: now, immediate: false, schedule: review(undefined, 0, today),
  };
  if (!prior) return;
  const spaced = (confirmed?.time ?? now) - prior.attempted >= 86400000
    && (confirmed?.day ?? today) >= prior.schedule.due;
  return {
    ...prior, attempted: now, immediate: !spaced,
    schedule: spaced ? review(prior.schedule, 4, today) : prior.schedule,
  };
}

const key = (track: TrackId) => 'alertopolis-errors-v1-' + track;
const natural = (n: number) => Number.isSafeInteger(n) && n >= 0;

// At most one bounded draft per track in this tab. The saved source must
// still match byte for byte before a retry can replace it.
type Draft = { generation: number; base: string | null; rows: Mistake[] };
const drafts = new Map<TrackId, Draft>();

export function hasNotebookDraft(track: TrackId, generation: number) {
  return drafts.get(track)?.generation === generation;
}

function read(track: TrackId, generation: number): Draft | null {
  try {
    // A newer reset must never look like an empty notebook to a stale writer.
    if (!natural(generation) || Number(localStorage.getItem(PROFILE_RESET_STORAGE_KEY)) > generation) return null;
    const raw = localStorage.getItem(key(track));
    const draft = drafts.get(track);
    if (draft && draft.generation > generation) return null;
    if (draft && draft.generation === generation) return draft.base === raw ? draft : null;
    if (draft) drafts.delete(track);
    if (raw === null) return {generation,base:raw,rows:[]};
    if (raw.length > 200000) return null;
    const value = JSON.parse(raw);
    if (!natural(value.generation) || value.generation > generation || !Array.isArray(value.rows) || value.rows.length > 400 ||
      !value.rows.every((m: Mistake) => typeof m.id === 'string' && Number.isInteger(m.signature) &&
        Number.isSafeInteger(m.chosen) && m.chosen >= -1 && typeof m.immediate === 'boolean' &&
        [m.misses, m.blanks, m.last, m.attempted, m.schedule.reps, m.schedule.interval, m.schedule.lapses].every(natural) &&
        Number.isFinite(m.schedule.ease) && /^\d{4}-\d{2}-\d{2}$/.test(m.schedule.due))) return null;
    return {generation,base:raw,rows:value.generation === generation ? value.rows : []};
  } catch { return null; }
}

export function notebook(track: TrackId, generation: number): Mistake[] | null {
  return read(track,generation)?.rows ?? null;
}

function write(track: TrackId, draft: Draft) {
  const { generation, rows } = draft;
  const raw = JSON.stringify({ generation, rows });
  if (raw.length > 200000) return false;
  try {
    localStorage.setItem(key(track), raw);
    drafts.delete(track);
    return true;
  } catch {
    // Even when the device is full, an answer just shown must not earn
    // spaced credit on the next attempt in this tab.
    drafts.set(track, draft);
    return false;
  }
}

export function retryNotebook(track: TrackId, generation: number) {
  const draft = read(track, generation);
  return !!draft && drafts.get(track) === draft && write(track, draft);
}

export function reveal(track: TrackId, generation: number, id: string) {
  return markSolutions(track, generation, m => m.id === id);
}

export function revealQuestions(track: TrackId, generation: number, questions: Question[]) {
  return markSolutions(track, generation, m => questions.some(q => q.id === m.id && matches(m, q)));
}

function markSolutions(track: TrackId, generation: number, shown: (m: Mistake) => boolean) {
  const snapshot = read(track, generation);
  if (!snapshot) return false;
  const now = Date.now();
  let changed = false;
  const rows = snapshot.rows.map(m => {
    if (m.attempted >= now || !shown(m)) return m;
    changed = true;
    return { ...m, attempted: now };
  });
  return !changed || write(track, {...snapshot, rows});
}

export function recordMistakes(track: TrackId, generation: number, answers: {q: Question; chosen: number; confirmed?: Confirmation}[]) {
  const snapshot = read(track, generation);
  if (!snapshot) return false;
  const map = new Map(snapshot.rows.map(m => [m.id, m]));
  for (const {q, chosen, confirmed} of answers) {
    const next = updateMistake(map.get(q.id), q, chosen, Date.now(), todayStr(), confirmed);
    if (next) map.set(q.id, next);
  }
  const rows = [...map.values()].sort((a,b) => b.last - a.last).slice(0,400);
  return write(track, {...snapshot, rows});
}

export function reviewPath(lessonId: string, target?: Question['reviewTarget']) {
  return '/learn/' + lessonId + (target ? '?block=' + target.block : '');
}
