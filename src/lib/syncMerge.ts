import { dayDiff } from './util';
import type { CardState, Conf, ExemptEntry, PlacementResult, ProgressSnapshot, SupuestoBest } from './types';

const keysOf = <T>(a: Record<string, T>, b: Record<string, T>) =>
  Array.from(new Set([...Object.keys(a), ...Object.keys(b)]));

/** Union of two boolean maps: present-and-true on either side wins. */
function unionFlags(
  a: Record<string, boolean>,
  b: Record<string, boolean>,
): Record<string, boolean> {
  const out: Record<string, boolean> = {};
  for (const k of keysOf(a, b)) if (a[k] || b[k]) out[k] = true;
  return out;
}

/** Union of two numeric maps, keeping the larger value per key. */
function maxNumbers(
  a: Record<string, number>,
  b: Record<string, number>,
): Record<string, number> {
  const out: Record<string, number> = {};
  for (const k of keysOf(a, b)) out[k] = Math.max(a[k] ?? 0, b[k] ?? 0);
  return out;
}

/**
 * The better of two supuesto results: higher grade, then higher auto score,
 * then later `at`, then higher `version`. A total order on the fields, so the
 * choice does not depend on argument order (commutative) and merging a value
 * with itself returns it (idempotent).
 */
function betterBest(x: SupuestoBest | undefined, y: SupuestoBest | undefined) {
  if (!x || !y) return x ?? y;
  if (x.grade !== y.grade) return x.grade > y.grade ? x : y;
  if (x.auto !== y.auto) return x.auto > y.auto ? x : y;
  if (x.at !== y.at) return x.at > y.at ? x : y;
  return x.version >= y.version ? x : y;
}

/** Per supuesto id and per mode (practice / exam), keep the best result. */
function mergeSupuestos(
  a: ProgressSnapshot['supuestos'],
  b: ProgressSnapshot['supuestos'],
): ProgressSnapshot['supuestos'] {
  const out: ProgressSnapshot['supuestos'] = {};
  for (const k of keysOf(a, b)) {
    const entry: { practice?: SupuestoBest; exam?: SupuestoBest } = {};
    const practice = betterBest(a[k]?.practice, b[k]?.practice);
    const exam = betterBest(a[k]?.exam, b[k]?.exam);
    if (practice) entry.practice = { ...practice };
    if (exam) entry.exam = { ...exam };
    out[k] = entry;
  }
  return out;
}

/** '' sorts before any 'YYYY-MM-DD', so a null lastDay is treated as oldest. */
const dayKey = (d: string | null) => d ?? '';

function mergeStreak(
  a: ProgressSnapshot,
  b: ProgressSnapshot,
): ProgressSnapshot['streak'] {
  const best = Math.max(a.streak.best, b.streak.best, a.streak.current, b.streak.current);
  const ka = dayKey(a.streak.lastDay);
  const kb = dayKey(b.streak.lastDay);
  if (ka === kb) {
    // same day on both sides: keep the strongest state
    return {
      current: Math.max(a.streak.current, b.streak.current),
      best,
      lastDay: a.streak.lastDay,
      freezes: Math.max(a.streak.freezes, b.streak.freezes),
    };
  }
  // Different days: the later-dated side is "live", but it is NOT automatically
  // better informed. A device that has been offline for a week sees a gap on
  // its next study day and resets `current` to 1 with today's date; taking it
  // wholesale would destroy a 57-day streak still recorded on the other
  // device. So when the two days are contiguous, carry the stale streak
  // forward one day instead of dropping it. `dayDiff` is pure (it reads no
  // clock), which is what keeps this merge deterministic and commutative.
  const [live, stale] = ka > kb ? [a.streak, b.streak] : [b.streak, a.streak];
  const gap = stale.lastDay && live.lastDay ? dayDiff(stale.lastDay, live.lastDay) : Infinity;
  const carried = gap === 1 ? stale.current + 1 : 0;
  const current = Math.max(live.current, carried);
  return { ...live, best: Math.max(best, current), current };
}

/** Identity of a stored exam attempt; ExamResult has no id field. */
const examKey = (e: ProgressSnapshot['exams'][number]) =>
  `${e.date}|${e.track}|${e.pct}|${e.correct}|${e.total}`;

/** Content-only order for colliding exams; wrong/blank arrived on 2026-11-30. */
const examTieBreak = (e: ProgressSnapshot['exams'][number]) =>
  JSON.stringify(e.domains) + `|${e.wrong ?? ''}|${e.blank ?? ''}|${e.penalty ?? ''}`;

function mergeExams(
  a: ProgressSnapshot,
  b: ProgressSnapshot,
): ProgressSnapshot['exams'] {
  const byKey = new Map<string, ProgressSnapshot['exams'][number]>();
  for (const e of [...a.exams, ...b.exams]) {
    const key = examKey(e);
    const existing = byKey.get(key);
    if (!existing) {
      byKey.set(key, e);
      continue;
    }
    // Two exams can collide on examKey (it deliberately excludes `domains`)
    // while carrying different per-domain breakdowns — e.g. two 30-question
    // exams on the same day both scoring 24/30. The survivor must be decided
    // from the entries' own content, never from which snapshot is `a` vs
    // `b`, or mergeProgress(a, b) and mergeProgress(b, a) could disagree.
    if (examTieBreak(e) < examTieBreak(existing)) {
      byKey.set(key, e);
    }
  }
  return Array.from(byKey.values()).sort((x, y) =>
    x.date === y.date ? examKey(x).localeCompare(examKey(y)) : x.date < y.date ? -1 : 1,
  );
}

/**
 * Pick the surviving exemption entry. The order is total and decided purely by
 * content, which is what keeps mergeProgress commutative: later `at` wins;
 * on a tie `revoked` wins (a stale device must never re-grant); then the higher
 * score; then the lexicographically smaller `via`.
 */
function laterEntry(x: ExemptEntry, y: ExemptEntry): ExemptEntry {
  if (x.at !== y.at) return x.at > y.at ? x : y;
  if (x.status !== y.status) return x.status === 'revoked' ? x : y;
  if (x.score !== y.score) return x.score > y.score ? x : y;
  return x.via <= y.via ? x : y;
}

function mergeExempt(
  a: ProgressSnapshot,
  b: ProgressSnapshot,
): ProgressSnapshot['exempt'] {
  const ae = a.exempt ?? {};
  const be = b.exempt ?? {};
  const out: ProgressSnapshot['exempt'] = {};
  for (const k of keysOf(ae, be)) {
    const x = ae[k];
    const y = be[k];
    out[k] = x && y ? { ...laterEntry(x, y) } : { ...(x ?? y) };
  }
  return out;
}

const placementKey = (p: PlacementResult) =>
  `${p.date}|${p.blockId}|${p.pct}|${p.correct}|${p.total}`;

function mergePlacement(
  a: ProgressSnapshot,
  b: ProgressSnapshot,
): PlacementResult[] {
  const byKey = new Map<string, PlacementResult>();
  for (const p of [...(a.placement ?? []), ...(b.placement ?? [])]) {
    const key = placementKey(p);
    const existing = byKey.get(key);
    if (!existing) {
      byKey.set(key, p);
      continue;
    }
    // placementKey leaves out `track`, `sectionId` and `passed`; all three are
    // functions of `blockId` and `pct`, so today a collision means the entries
    // are identical and last-write is harmless. Decide it from content anyway,
    // exactly as mergeExams does: commutativity is the load-bearing property
    // of this whole module and it should hold by construction, not by luck.
    if (JSON.stringify(p) < JSON.stringify(existing)) {
      byKey.set(key, p);
    }
  }
  return Array.from(byKey.values()).sort((x, y) =>
    x.date === y.date
      ? placementKey(x).localeCompare(placementKey(y))
      : x.date < y.date
        ? -1
        : 1,
  );
}

/**
 * A lapse starts a new review sequence. Within the same sequence, prefer
 * the more established schedule, with content-based ties in either order.
 */
function betterCard(x: CardState, y: CardState): CardState {
  // A lapse resets reps and interval. The pre-lapse schedule on another
  // device must not undo the learner's subsequent "Again" review.
  if (x.lapses !== y.lapses) return x.lapses > y.lapses ? x : y;
  if (x.reps !== y.reps) return x.reps > y.reps ? x : y;
  if (x.interval !== y.interval) return x.interval > y.interval ? x : y;
  if (x.due !== y.due) return x.due > y.due ? x : y;
  return x.ease >= y.ease ? x : y;
}

function mergeSrs(
  a: ProgressSnapshot,
  b: ProgressSnapshot,
): ProgressSnapshot['srs'] {
  const out: ProgressSnapshot['srs'] = {};
  for (const k of keysOf(a.srs, b.srs)) {
    const x = a.srs[k];
    const y = b.srs[k];
    out[k] = x && y ? { ...betterCard(x, y) } : { ...(x ?? y) };
  }
  return out;
}

function mergeDay(
  a: ProgressSnapshot,
  b: ProgressSnapshot,
): ProgressSnapshot['day'] {
  if (a.day.date !== b.day.date) return a.day.date > b.day.date ? a.day : b.day;
  return {
    date: a.day.date,
    lessons: Math.max(a.day.lessons, b.day.lessons),
    questions: Math.max(a.day.questions, b.day.questions),
    correct: Math.max(a.day.correct, b.day.correct),
    cards: Math.max(a.day.cards, b.day.cards),
    labs: Math.max(a.day.labs, b.day.labs),
    highConfCorrect: Math.max(a.day.highConfCorrect, b.day.highConfCorrect),
    xpEarned: Math.max(a.day.xpEarned, b.day.xpEarned),
    newCards: Math.max(a.day.newCards, b.day.newCards),
    questsAwarded: Array.from(
      new Set([...a.day.questsAwarded, ...b.day.questsAwarded]),
    ).sort(),
  };
}

/**
 * Merge two progress snapshots. Commutative and idempotent: merge order never
 * matters and repeating a sync changes nothing.
 *
 * Completion flags and high scores accumulate. Flashcards carry their latest
 * lapse sequence, and exemptions carry their most recent grant or revocation.
 *
 * That last-write-wins on `exempt` trusts each device's own clock: a device
 * whose clock runs fast stamps a later `at` than reality, so a grant it holds
 * can survive — and so resurrect — a revocation made afterwards on a correct
 * clock. This is inherent to LWW without a server timestamp or a vector clock,
 * and it is the same trust `todayStr()` already places in the local clock for
 * streaks and SRS due dates. The blast radius is one section's theory being
 * marked convalidated again, which the learner can revoke a second time.
 *
 * `a` is treated as the local snapshot: its `track` (a UI preference, not
 * progress) is preserved.
 */
export function mergeProgress(
  a: ProgressSnapshot,
  b: ProgressSnapshot,
): ProgressSnapshot {
  const achievements: Record<string, string> = {};
  for (const k of keysOf(a.achievements, b.achievements)) {
    const x = a.achievements[k];
    const y = b.achievements[k];
    // earliest unlock wins — an achievement cannot be un-earned
    achievements[k] = x && y ? (x < y ? x : y) : (x ?? y);
  }

  const calibration = {} as ProgressSnapshot['calibration'];
  for (const level of ['low', 'med', 'high'] as Conf[]) {
    const x = a.calibration[level];
    const y = b.calibration[level];
    // take one side wholesale: field-wise maxima could yield c > n
    calibration[level] =
      y.n > x.n || (y.n === x.n && y.c > x.c) ? { ...y } : { ...x };
  }

  return {
    track: a.track,
    xp: Math.max(a.xp, b.xp),
    streak: mergeStreak(a, b),
    activity: maxNumbers(a.activity, b.activity),
    lessons: unionFlags(a.lessons, b.lessons),
    quizBest: maxNumbers(a.quizBest, b.quizBest),
    labs: unionFlags(a.labs, b.labs),
    bosses: maxNumbers(a.bosses, b.bosses),
    exams: mergeExams(a, b),
    srs: mergeSrs(a, b),
    calibration,
    totals: {
      questions: Math.max(a.totals.questions, b.totals.questions),
      correct: Math.max(a.totals.correct, b.totals.correct),
      cards: Math.max(a.totals.cards, b.totals.cards),
      maxCombo: Math.max(a.totals.maxCombo, b.totals.maxCombo),
      highConfCorrect: Math.max(a.totals.highConfCorrect, b.totals.highConfCorrect),
      perfectQuizzes: Math.max(a.totals.perfectQuizzes, b.totals.perfectQuizzes),
      questsDone: Math.max(a.totals.questsDone, b.totals.questsDone),
      checkpoints: Math.max(a.totals.checkpoints, b.totals.checkpoints),
    },
    achievements,
    exempt: mergeExempt(a, b),
    placement: mergePlacement(a, b),
    practical: maxNumbers(a.practical ?? {}, b.practical ?? {}),
    supuestos: mergeSupuestos(a.supuestos ?? {}, b.supuestos ?? {}),
    day: mergeDay(a, b),
  };
}
