import { describe, expect, it } from 'vitest';
import { advanceQuizStep, confirmQuizStep, initialQuizStep, skipQuizStep, type QuizStep } from './quizStep';
import type { Question } from './types';

const q = (id: string, answer = 1): Question => ({ id, prompt: id, choices: ['A', 'B', 'C'], answer, explain: '', domain: 'Analysis' });
const first = q('q1'), second = q('q2', 0);
const chosen = (step: QuizStep, answer: number): QuizStep => ({ ...step, chosen: answer, conf: 'high' });
const pristine = initialQuizStep();

describe('quiz step transitions', () => {
  it.each(['quiz', 'boss'] as const)('reveals %s feedback without advancing, then advances and resets the selection', mode => {
    const before = chosen(pristine, 1);
    const correct = confirmQuizStep(before, first, mode, 2)!;
    expect(correct).toEqual({ step: { ...before, combo: 1, submitted: true, review: [{ q: first, chosen: 1, ok: true, confirmed: undefined }] }, finish: false });
    expect(confirmQuizStep(correct.step, first, mode, 2)).toBeNull();
    expect(skipQuizStep(correct.step, first, mode, 2)).toBeNull();
    expect(initialQuizStep(correct.step)).toEqual(correct.step);
    const advanced = advanceQuizStep(correct.step, 2);
    expect(advanced).toEqual({ step: { ...correct.step, idx: 1, chosen: null, conf: 'med', submitted: false }, finish: false });
    const wrong = confirmQuizStep(chosen(advanced.step, 1), second, mode, 2)!;
    expect(wrong.step).toMatchObject({ idx: 1, submitted: true, combo: 0 });
    expect(wrong.finish).toBe(false);
    expect(advanceQuizStep(wrong.step, 2)).toEqual({ step: wrong.step, finish: true });
    expect(pristine).toEqual({ idx: 0, chosen: null, conf: 'med', submitted: false, review: [], combo: 0 });
    expect(before.review).toHaveLength(0);
  });

  it.each(['exam', 'placement'] as const)('advances %s blindly and only finishes on the final confirmation', mode => {
    const timestamp = mode === 'exam' ? { time: 12_345, day: '2026-01-15' } : undefined;
    const response = confirmQuizStep(chosen(pristine, 1), first, mode, 2, timestamp)!;
    expect(response).toEqual({ step: { idx: 1, chosen: null, conf: 'med', submitted: false, combo: 1, review: [{ q: first, chosen: 1, ok: true, confirmed: timestamp }] }, finish: false });
    expect(confirmQuizStep(response.step, second, mode, 2)).toBeNull();
    const last = confirmQuizStep(chosen(response.step, 0), second, mode, 2)!;
    expect(last).toEqual({ step: { idx: 1, chosen: 0, conf: 'high', submitted: false, combo: 2, review: [...response.step.review, { q: second, chosen: 0, ok: true, confirmed: undefined }] }, finish: true });
    expect(response.step.review[0].confirmed).toBe(timestamp);
  });

  it('records an explicit blank without a confirmation, resets combo and does not permit a placement skip', () => {
    const before = { ...chosen(pristine, 1), combo: 3 };
    expect(skipQuizStep(before, first, 'placement', 2)).toBeNull();
    expect(skipQuizStep(before, first, 'exam', 2)).toEqual({
      step: { idx: 1, chosen: null, conf: 'med', submitted: false, combo: 0, review: [{ q: first, chosen: -1, ok: false }] }, finish: false,
    });
    expect(skipQuizStep({ ...before, submitted: true }, first, 'exam', 2)).toBeNull();
    expect(skipQuizStep(before, first, 'exam', 1)).toEqual({ step: { ...before, combo: 0, review: [{ q: first, chosen: -1, ok: false }] }, finish: true });
  });
});
