import type { DayState, ProgressSnapshot, TrackId } from './types';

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

/** Fresh independent containers; callers choose the local day or wire sentinel. */
export function makeProgressSnapshot(track: TrackId, date: string): ProgressSnapshot {
  return {
    track,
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
    day: freshDay(date),
  };
}

/** Explicit ordered allowlist shared by local persistence, export and cloud sync. */
export function projectProgress(s: ProgressSnapshot): ProgressSnapshot {
  return {
    track: s.track,
    xp: s.xp,
    streak: s.streak,
    activity: s.activity,
    lessons: s.lessons,
    quizBest: s.quizBest,
    labs: s.labs,
    bosses: s.bosses,
    exams: s.exams,
    srs: s.srs,
    calibration: s.calibration,
    totals: s.totals,
    achievements: s.achievements,
    exempt: s.exempt,
    placement: s.placement,
    practical: s.practical,
    supuestos: s.supuestos,
    day: s.day,
  };
}
