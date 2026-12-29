import type { Confirmation } from './notebook';
import type { QuizResult } from './quizResult';
import type { Conf, Question } from './types';

export type QuizMode = 'quiz' | 'boss' | 'exam' | 'placement';

/** One persisted step, changed atomically: a confirmed answer and its index,
 * confidence, feedback and combo must always describe the same question. */
export interface QuizStep {
  idx: number;
  chosen: number | null;
  conf: Conf;
  submitted: boolean;
  review: QuizResult['review'];
  combo: number;
}

export function initialQuizStep(resume?: QuizStep): QuizStep {
  return {
    idx: resume?.idx ?? 0,
    chosen: resume?.chosen ?? null,
    conf: resume?.conf ?? 'med',
    submitted: resume?.submitted ?? false,
    review: resume?.review ?? [],
    combo: resume?.combo ?? 0,
  };
}

type Transition = { step: QuizStep; finish: boolean };

/** Used after feedback and between questions in blind assessments. */
export function advanceQuizStep(step: QuizStep, total: number): Transition {
  if (step.idx + 1 >= total) return { step, finish: true };
  return {
    step: { ...step, idx: step.idx + 1, chosen: null, conf: 'med', submitted: false },
    finish: false,
  };
}

function commitAnswer(step: QuizStep, answer: QuizResult['review'][number], mode: QuizMode, total: number): Transition {
  const next = { ...step, review: [...step.review, answer], combo: answer.ok ? step.combo + 1 : 0 };
  // Quizzes and bosses reveal the answer before the learner advances; exams
  // and placements keep the feedback and score hidden until the whole attempt ends.
  return mode === 'quiz' || mode === 'boss'
    ? { step: { ...next, submitted: true }, finish: false }
    : advanceQuizStep(next, total);
}

export function confirmQuizStep(
  step: QuizStep, q: Question, mode: QuizMode, total: number, confirmed?: Confirmation,
): Transition | null {
  if (step.chosen === null || step.submitted) return null;
  return commitAnswer(step, { q, chosen: step.chosen, ok: step.chosen === q.answer, confirmed }, mode, total);
}

/** A skipped answer is a real decision in a timed exam, without XP or a
 * confirmation timestamp for recall. The UI controls when skipping is offered. */
export function skipQuizStep(step: QuizStep, q: Question, mode: QuizMode, total: number): Transition | null {
  if (mode !== 'exam' || step.submitted) return null;
  return commitAnswer(step, { q, chosen: -1, ok: false }, mode, total);
}
