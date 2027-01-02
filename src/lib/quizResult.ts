import type { Question } from './types';
import type { Confirmation } from './notebook';
import { netScore } from './examScore';

export interface QuizResult {
  total: number;
  correct: number;
  /** Net percentage: with a penalty, wrong answers already subtract here. */
  pct: number;
  wrong: number;
  blank: number;
  /** Net points (correct − wrong × penalty, never below 0). */
  points: number;
  maxCombo: number;
  domains: Record<string, { n: number; c: number }>;
  /** chosen = -1 for a question left blank or not reached before time ran out. */
  review: { q: Question; chosen: number; ok: boolean; confirmed?: Confirmation }[];
}

/** Complete the review without penalising questions not reached by the deadline.
 * Retain confirmed answers (including explicit blanks) in their original order. */
export function completeQuizReview(questions: Question[], rev: QuizResult['review']): QuizResult['review'] {
  const answeredIds = new Set(rev.map((r) => r.q.id));
  return [...rev, ...questions.filter((q) => !answeredIds.has(q.id)).map((q) => ({ q, chosen: -1, ok: false }))];
}

export function buildQuizResult(rev: QuizResult['review'], total: number, penalty?: number): QuizResult {
  const domains: QuizResult['domains'] = {};
  let streak = 0;
  let maxCombo = 0;
  for (const r of rev) {
    streak = r.ok ? streak + 1 : 0;
    maxCombo = Math.max(maxCombo, streak);
    const d = (domains[r.q.domain] ??= { n: 0, c: 0 });
    d.n += 1;
    if (r.ok) d.c += 1;
  }
  const correct = rev.filter((r) => r.ok).length;
  const blank = rev.filter((r) => r.chosen < 0).length;
  const wrong = rev.length - correct - blank;
  const { points, pct } = netScore(correct, wrong, total, penalty ?? 0);
  return {
    total,
    correct,
    wrong,
    blank,
    points,
    pct,
    maxCombo,
    domains,
    review: rev,
  };
}
