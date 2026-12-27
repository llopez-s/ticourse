import { PROFILE_RESET_STORAGE_KEY, PROFILE_STORAGE_KEY, SYNC_STORAGE_KEY } from './storageKeys';
import { TRACK_IDS } from '../data/trackIds';
import { initialState, PROGRESS_VERSION } from './progressSnapshot';
import type { ProgressSnapshot } from './types';

import { text, count, flag, list, map, shape, range, day, stamp, type Check } from './backupSchema';
import { ACTIC_KEY, validClosedBook, type ActicBook } from './actic/book';
export const MAX_BACKUP_BYTES = 2 * 1024 * 1024;
const track: Check = (v) => TRACK_IDS.some((id) => id === v);
const numbers = (keys: string[]) => Object.fromEntries(keys.map((key) => [key, count]));
const pc = range(0, 100);
const breakdown = (v: unknown) => shape({ n: count, c: count })(v)
  && (v as { c: number; n: number }).c <= (v as { c: number; n: number }).n;
const best = shape({ grade: range(0, 10), auto: range(0, 10), at: stamp, version: count });
const baseline = initialState();
const valid = shape({
  resetGeneration: count, track, xp: range(0, Number.MAX_SAFE_INTEGER),
  streak: shape({ ...numbers(['current', 'best', 'freezes']), lastDay: (v) => v === null || day(v) }),
  activity: map(range(0, Number.MAX_SAFE_INTEGER), day),
  lessons: map(flag), labs: map(flag), quizBest: map(pc), bosses: map(pc),
  exams: list(shape({ track, date: stamp, pct: range(-100, 100), correct: count, total: count, domains: map(breakdown) },
    { wrong: count, blank: count, penalty: range(0, 1) })),
  srs: map(shape({ reps: count, lapses: count, interval: count, ease: range(1, 10), due: day })),
  calibration: shape({ low: breakdown, med: breakdown, high: breakdown }),
  totals: shape(numbers(Object.keys(baseline.totals))),
  achievements: map(stamp),
  exempt: map(shape({ status: (v) => v === 'exempt' || v === 'revoked', at: stamp, via: text, score: pc })),
  placement: list(shape({ track, date: stamp, blockId: text, sectionId: text, correct: count, total: count, pct: pc, passed: flag })),
  practical: map(range(0, Number.MAX_SAFE_INTEGER)),
  supuestos: map(shape({}, { practice: best, exam: best })),
  day: shape({
    ...numbers(['lessons', 'questions', 'correct', 'cards', 'labs', 'highConfCorrect', 'newCards']),
    xpEarned: range(0, Number.MAX_SAFE_INTEGER), date: day, questsAwarded: list(text),
  }),
});
const envelope = shape({ version: (v) => v === PROGRESS_VERSION, state: valid }, { actic: validClosedBook });

/** Validate explicit downloads without changing the existing local or cloud readers. */
export function readProfileBackup(raw: string): ProgressSnapshot {
  if (raw.length > MAX_BACKUP_BYTES || new TextEncoder().encode(raw).length > MAX_BACKUP_BYTES) {
    throw new Error('size');
  }
  const parsed: unknown = JSON.parse(raw);
  if (!envelope(parsed)) throw new Error('format');
  const { resetGeneration: _ignored, ...progress } =
    (parsed as { state: ProgressSnapshot & { resetGeneration: number } }).state;
  return progress;
}

/** Preserve every existing profile, even a damaged or apparently empty save. */
export function saveProfileBackup(
  storage: Pick<Storage, 'getItem' | 'setItem'> & Partial<Pick<Storage, 'removeItem'>>,
  current: ProgressSnapshot & { resetGeneration: number },
  disconnected: boolean,
  raw: string,
) {
  const snapshot = readProfileBackup(raw);
  const { resetGeneration, ...currentProgress } = current;
  const empty = baseline;
  if (!disconnected || resetGeneration !== 0
    || JSON.stringify({ ...currentProgress, track: empty.track, day: { ...currentProgress.day, date: empty.day.date } }) !== JSON.stringify(empty)
    || [PROFILE_STORAGE_KEY, PROFILE_RESET_STORAGE_KEY, SYNC_STORAGE_KEY, ACTIC_KEY].some((key) => storage.getItem(key) !== null)) {
    throw new Error('not-fresh');
  }
  const { actic } = JSON.parse(raw) as { actic?: ActicBook };
  if (actic) storage.setItem(ACTIC_KEY, JSON.stringify({ ...actic, generation: 0 }));
  try {
    storage.setItem(PROFILE_STORAGE_KEY, JSON.stringify({
      version: PROGRESS_VERSION, state: { ...snapshot, resetGeneration: 0 },
    }));
  } catch (error) {
    if (actic) storage.removeItem?.(ACTIC_KEY);
    throw error;
  }
}
