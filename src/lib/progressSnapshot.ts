import { DEFAULT_TRACK } from '../data/trackIds';
import type { DayState, ExamResult, ProgressSnapshot } from './types';
import { todayStr } from './util';

export const PROGRESS_VERSION = 4;

export function freshDay(date: string): DayState {
  return {
    date,
    lessons: 0,
    questions: 0,
    correct: 0,
    cards: 0,
    labs: 0,
    highConfCorrect: 0,
    xpEarned: 0,
    newCards: 0,
    questsAwarded: [],
  };
}

export function initialState(): ProgressSnapshot {
  return {
    track: DEFAULT_TRACK,
    xp: 0,
    streak: { current: 0, best: 0, lastDay: null, freezes: 1 },
    activity: {},
    lessons: {},
    quizBest: {},
    labs: {},
    bosses: {},
    exams: [],
    srs: {},
    calibration: {
      low: { n: 0, c: 0 },
      med: { n: 0, c: 0 },
      high: { n: 0, c: 0 },
    },
    totals: {
      questions: 0,
      correct: 0,
      cards: 0,
      maxCombo: 0,
      highConfCorrect: 0,
      perfectQuizzes: 0,
      questsDone: 0,
      checkpoints: 0,
    },
    achievements: {},
    exempt: {},
    placement: [],
    practical: {},
    supuestos: {},
    day: freshDay(todayStr()),
  };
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
