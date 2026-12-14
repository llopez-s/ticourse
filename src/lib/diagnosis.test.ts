import { describe, expect, it } from 'vitest';
import { describeEvidence, diagnose, evidenceAction } from './diagnosis';
import type { Mistake } from './notebook';

const mistake = (id: string, reps: number, misses = 1): Mistake => ({
  id, signature: 1, chosen: 0, misses, blanks: 0, last: 0, attempted: 0, immediate: false,
  schedule: { reps, ease: 2.5, interval: 1, due: '2026-12-01' } as Mistake['schedule'],
});
const lessons = [
  { id: 's1m1', hasQuiz: true, done: true, best: 60 },
  { id: 's1m2', hasQuiz: true, done: true, best: 100 },
  { id: 's1m3', hasQuiz: true, done: true },
  { id: 's1m4', hasQuiz: true, done: false },
  { id: 's1m5', hasQuiz: true, done: true, best: 70 },
];

describe('evidence per lesson', () => {
  const notebook = [mistake('s1m1q2', 0, 2), mistake('s1m1q5', 1), mistake('s1m5q1', 2), mistake('s1m10q1', 0)];
  const rows = diagnose(lessons, notebook, m => m.id === 's1m1q2');
  const by = Object.fromEntries(rows.map(r => [r.id, r]));

  it('separates no data, unchecked reading, a single sitting, open mistakes and recalled ones', () => {
    expect(rows.map(r => r.state)).toEqual(['open', 'single', 'unchecked', 'none', 'consolidated']);
  });

  it('counts only that lesson\'s questions (s1m1 is not s1m10)', () => {
    expect(by.s1m1).toMatchObject({ open: 2, due: 1, recurring: 1, consolidated: 0 });
  });

  it('a perfect quiz is still one observation, never called mastery', () => {
    expect(describeEvidence(by.s1m2)).toMatch(/una sola comprobación/);
    expect(rows.map(describeEvidence).join(' ')).not.toMatch(/%|domin/i);
  });

  it('proposes an action only where there is something to do', () => {
    expect(evidenceAction(by.s1m1, true)).toEqual({ to: '/errors?due=1', label: 'Repasar en el cuaderno' });
    expect(evidenceAction(by.s1m3, true)?.to).toBe('/quiz/s1m3');
    expect(evidenceAction(by.s1m3, false)).toBeNull();
    expect(evidenceAction(by.s1m2, true)).toBeNull();
  });

  it('works without a notebook', () => {
    expect(diagnose(lessons, null, () => false).map(r => r.state)).toEqual(['single', 'single', 'unchecked', 'none', 'single']);
  });
});
