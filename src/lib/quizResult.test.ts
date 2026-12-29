import { describe, expect, it } from 'vitest';
import { buildQuizResult, completeQuizReview, type QuizResult } from './quizResult';
import type { Domain, Question } from './types';

const domains: Domain[] = ['Requirements', 'Analysis', 'Dissemination'];

const question = (i: number): Question => ({
  id: 'q' + i, prompt: 'Question ' + i, choices: ['a', 'b', 'c'],
  answer: 0, explain: '', domain: domains[i % domains.length],
});

describe('quiz result aggregation', () => {
  it('retains the review order, confirmation references and domain counts', () => {
    const confirmed = { time: 1798416000123, day: '2026-12-27' };
    const review: QuizResult['review'] = [
      { q: question(2), chosen: 1, ok: false },
      { q: question(0), chosen: 0, ok: true, confirmed },
      { q: question(1), chosen: -1, ok: false },
      { q: question(3), chosen: 0, ok: true },
      { q: question(4), chosen: 0, ok: true },
    ];
    const result = buildQuizResult(review, 5, 1 / 3);
    expect(Object.keys(result)).toEqual([
      'total', 'correct', 'wrong', 'blank', 'points', 'pct', 'maxCombo', 'domains', 'review',
    ]);
    expect(result).toEqual({
      total: 5, correct: 3, wrong: 1, blank: 1, points: 3 - 1 / 3, pct: 53,
      maxCombo: 2,
      domains: {
        Dissemination: { n: 1, c: 0 },
        Requirements: { n: 2, c: 2 },
        Analysis: { n: 2, c: 1 },
      },
      review,
    });
    expect(Object.keys(result.domains)).toEqual(['Dissemination', 'Requirements', 'Analysis']);
    expect(result.review).toBe(review);
    expect(result.review[1].confirmed).toBe(confirmed);
  });

  it('keeps confirmed answers and explicit blanks before appending unreached questions', () => {
    const questions = [question(0), question(1), question(2), question(3)];
    const retained: QuizResult['review'] = [
      { q: questions[0], chosen: 0, ok: true, confirmed: { time: 123, day: '2026-01-15' } },
      { q: questions[2], chosen: -1, ok: false },
    ];
    const full = completeQuizReview(questions, retained);
    expect(full).toEqual([...retained,
      { q: questions[1], chosen: -1, ok: false }, { q: questions[3], chosen: -1, ok: false },
    ]);
    expect(full[0]).toBe(retained[0]);
    expect(full[1]).toBe(retained[1]);
    expect(buildQuizResult(full, questions.length, 1 / 3)).toMatchObject({ correct: 1, blank: 3, wrong: 0, points: 1, pct: 25 });
  });

  it('uses the supplied total, an optional penalty and a zero score floor', () => {
    const review: QuizResult['review'] = [
      { q: question(0), chosen: 0, ok: true },
      { q: question(1), chosen: 1, ok: false },
    ];
    expect(buildQuizResult(review, 4).pct).toBe(25);
    expect(buildQuizResult(review, 4, 1).points).toBe(0);
    expect(buildQuizResult([{ q: question(0), chosen: 1, ok: false }], 1, 1 / 3).points).toBe(0);
    expect(buildQuizResult([], 0)).toEqual({
      total: 0, correct: 0, wrong: 0, blank: 0, points: 0, pct: 0, maxCombo: 0,
      domains: {}, review: [],
    });
  });
});
