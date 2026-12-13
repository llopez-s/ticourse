import { describe, expect, it } from 'vitest';
import { fmtPoints, netScore, penaltyLabel, reviewRows } from './examScore';
import { shuffle } from './util';

describe('reviewRows', () => {
  const correct = { ok: true, chosen: 2 };
  const blank = { ok: false, chosen: -1 };
  const wrong = { ok: false, chosen: 0 };

  it('keeps blanks and mistakes in their original positions without changing the full review', () => {
    const answers = [correct, blank, correct, wrong];
    expect(reviewRows(answers, true)).toEqual([
      { number: 2, answer: blank },
      { number: 4, answer: wrong },
    ]);
    expect(reviewRows(answers, false).map(row => row.answer)).toEqual([correct, blank, correct, wrong]);
  });

  it('has nothing to revisit on a perfect attempt', () => {
    expect(reviewRows([correct], true)).toEqual([]);
  });
});

describe('netScore', () => {
  it('without a penalty is the plain percentage', () => {
    expect(netScore(30, 10, 40)).toEqual({ points: 30, pct: 75 });
  });

  it('subtracts a third per wrong answer and nothing for blanks', () => {
    // 30 right, 6 wrong, 4 blank out of 40 → 30 − 2 = 28 → 70 %
    expect(netScore(30, 6, 40, 1 / 3)).toEqual({ points: 28, pct: 70 });
  });

  it('never goes below zero', () => {
    expect(netScore(2, 30, 40, 1 / 3)).toEqual({ points: 0, pct: 0 });
  });

  it('guessing at random is worth nothing on average with four options', () => {
    // 40 guesses: expected 10 right, 30 wrong → 10 − 10 = 0
    expect(netScore(10, 30, 40, 1 / 3).points).toBeCloseTo(0);
  });

  it('formats fractional points the Spanish way', () => {
    expect(fmtPoints(28)).toBe('28');
    expect(fmtPoints(27 + 2 / 3)).toBe('27,67');
    expect(fmtPoints(1 / 3)).toBe('0,33');
    expect(penaltyLabel(1 / 3)).toBe('un tercio');
    expect(penaltyLabel(0.3)).toBe('0,3');
  });
});

describe('per-attempt choice order', () => {
  it('two attempt seeds give different orders for most questions', () => {
    const ids = Array.from({ length: 40 }, (_, i) => `q${i}`);
    const order = (seed: string) => ids.map((id) => shuffle([0, 1, 2, 3], `${id}-${seed}`).join(''));
    const a = order('exam-1-1000');
    const b = order('exam-2-2000');
    const same = a.filter((x, i) => x === b[i]).length;
    expect(same).toBeLessThan(15);
  });
});
