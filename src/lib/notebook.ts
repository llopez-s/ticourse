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
  return [...rows].sort(({m:a}, {m:b}) =>
    Number(isReviewDue(b, now, today)) - Number(isReviewDue(a, now, today)) ||
    Number(b.misses >= 2) - Number(a.misses >= 2) ||
    a.attempted - b.attempted);
}

function signature(q: Question) {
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
  ['op5m4q3', [383734704, 1230147514]],
  ['op5m4q4', [-205503354, -2132705481]],
]);

export function matches(m: Mistake, q: Question) {
  if (m.id !== q.id || m.chosen >= q.choices.length) return false;
  const current = signature(q);
  if (m.signature === current) return true;
  const change = wordingChanges.get(q.id);
  return !!change && m.signature === change[0] && current === change[1];
}

export function updateMistake(previous: Mistake | undefined, q: Question, chosen: number, now: number, today: string): Mistake | undefined {
  const prior = previous && matches(previous, q) ? previous : undefined;
  if (chosen !== q.answer) return {
    id: q.id, signature: prior?.signature ?? signature(q), chosen,
    misses: (prior?.misses ?? 0) + Number(chosen >= 0),
    blanks: (prior?.blanks ?? 0) + Number(chosen < 0),
    last: now, attempted: now, immediate: false, schedule: review(undefined, 0, today),
  };
  if (!prior) return;
  const spaced = now - prior.attempted >= 86400000 && today >= prior.schedule.due;
  return {
    ...prior, attempted: now, immediate: !spaced,
    schedule: spaced ? review(prior.schedule, 4, today) : prior.schedule,
  };
}

const key = (track: TrackId) => 'alertopolis-errors-v1-' + track;
const natural = (n: number) => Number.isSafeInteger(n) && n >= 0;

export function notebook(track: TrackId, generation: number): Mistake[] | null {
  try {
    // A newer reset must never look like an empty notebook to a stale writer.
    if (!natural(generation) || Number(localStorage.getItem(PROFILE_RESET_STORAGE_KEY)) > generation) return null;
    const raw = localStorage.getItem(key(track));
    if (raw === null) return [];
    if (raw.length > 200000) return null;
    const value = JSON.parse(raw);
    if (!natural(value.generation) || value.generation > generation || !Array.isArray(value.rows) || value.rows.length > 400 ||
      !value.rows.every((m: Mistake) => typeof m.id === 'string' && Number.isInteger(m.signature) &&
        Number.isSafeInteger(m.chosen) && m.chosen >= -1 && typeof m.immediate === 'boolean' &&
        [m.misses, m.blanks, m.last, m.attempted, m.schedule.reps, m.schedule.interval, m.schedule.lapses].every(natural) &&
        Number.isFinite(m.schedule.ease) && /^\d{4}-\d{2}-\d{2}$/.test(m.schedule.due))) return null;
    return value.generation === generation ? value.rows : [];
  } catch { return null; }
}

function write(track: TrackId, generation: number, rows: Mistake[]) {
  try {
    const raw = JSON.stringify({ generation, rows });
    if (raw.length > 200000) return false;
    localStorage.setItem(key(track), raw);
    return true;
  } catch { return false; }
}

export function reveal(track: TrackId, generation: number, id: string) {
  const rows = notebook(track, generation);
  if (!rows) return false;
  return write(track, generation, rows.map(m => m.id === id ? { ...m, attempted: Date.now() } : m));
}

export function recordMistakes(track: TrackId, generation: number, answers: {q: Question; chosen: number}[]) {
  const rows = notebook(track, generation);
  if (!rows) return false;
  const map = new Map(rows.map(m => [m.id, m]));
  for (const {q, chosen} of answers) {
    const next = updateMistake(map.get(q.id), q, chosen, Date.now(), todayStr());
    if (next) map.set(q.id, next);
  }
  return write(track, generation, [...map.values()].sort((a,b) => b.last - a.last).slice(0,400));
}

export function reviewPath(lessonId: string, target?: Question['reviewTarget']) {
  return '/learn/' + lessonId + (target ? '?block=' + target.block : '');
}
