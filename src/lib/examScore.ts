/**
 * Net score of a mock exam with negative marking. Each wrong answer takes away
 * `penalty` of a right one; blank answers neither add nor subtract. The score
 * never goes below zero, as in the selection tests that use this rule.
 */
export function netScore(
  correct: number,
  wrong: number,
  total: number,
  penalty = 0,
): { points: number; pct: number } {
  if (total <= 0) return { points: 0, pct: 0 };
  const points = Math.max(0, correct - wrong * penalty);
  return { points, pct: Math.round((points / total) * 100) };
}

/** Preserve the original question numbers when reviewing only missed items. */
export function reviewRows<T extends { ok: boolean }>(answers: readonly T[], missedOnly: boolean) {
  return answers
    .map((answer, index) => ({ answer, number: index + 1 }))
    .filter(({ answer }) => !missedOnly || !answer.ok);
}

/** «un tercio», «un cuarto»… for the usual penalties; the decimal otherwise. */
export function penaltyLabel(p: number): string {
  const names: [number, string][] = [[1 / 2, 'media'], [1 / 3, 'un tercio'], [1 / 4, 'un cuarto'], [1 / 5, 'un quinto']];
  const hit = names.find(([v]) => Math.abs(v - p) < 1e-9);
  return hit ? hit[1] : fmtPoints(p);
}

/** Points shown to the learner: two decimals at most, no trailing zeros. */
export const fmtPoints = (p: number) =>
  Number.isInteger(p) ? String(p) : p.toFixed(2).replace(/0+$/, '').replace('.', ',');
