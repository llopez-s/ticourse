import { DEFAULT_TRACK } from '../data/trackIds';
import type { ExamResult, ProgressSnapshot } from './types';
import { makeProgressSnapshot } from './progressShape';
import { todayStr } from './util';

export { freshDay } from './progressShape';

export const PROGRESS_VERSION = 4;

export function initialState(): ProgressSnapshot {
  return makeProgressSnapshot(DEFAULT_TRACK, todayStr());
}

/**
 * Persist migrations, applied cumulatively so an old blob passes through every
 * step. v1 (single GCTI track) → v2: add the active `track` and stamp every
 * stored exam. v2 → v3: add the placement test's `exempt` and `placement`.
 * v3 → v4: add `practical` (practical XP) and `supuestos` (best grades).
 */
export function migrateProgress(
  persisted: unknown,
  version: number,
): Partial<ProgressSnapshot> {
  let p = (persisted ?? {}) as Partial<ProgressSnapshot> & {
    exams?: Partial<ExamResult>[];
  };
  if (version < 2) {
    p = {
      ...p,
      track: 'gcti',
      exams: (p.exams ?? []).map((e) => ({ ...e, track: 'gcti' }) as ExamResult),
    };
  }
  if (version < 3) {
    p = { ...p, exempt: p.exempt ?? {}, placement: p.placement ?? [] };
  }
  if (version < 4) {
    p = { ...p, practical: p.practical ?? {}, supuestos: p.supuestos ?? {} };
  }
  return p;
}
