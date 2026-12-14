import type { Module } from '../../lib/types';
import type { ReviewOverlay } from './types';
import { GCTI_S1_REVIEW } from './gcti-s1';
import { GCTI_S2_REVIEW } from './gcti-s2';
import { GCTI_S3_REVIEW } from './gcti-s3';
import { GCTI_S4_REVIEW } from './gcti-s4';
import { GCTI_S5_REVIEW } from './gcti-s5';
import { OPO_A_REVIEW } from './opo-a';
import { OPO_B_REVIEW } from './opo-b';

export const GCTI_REVIEW: ReviewOverlay = {
  ...GCTI_S1_REVIEW, ...GCTI_S2_REVIEW, ...GCTI_S3_REVIEW, ...GCTI_S4_REVIEW, ...GCTI_S5_REVIEW,
};
export const OPO_REVIEW: ReviewOverlay = { ...OPO_A_REVIEW, ...OPO_B_REVIEW };

/**
 * Adds what a question lacks and never replaces what its lesson file already says.
 * The heading is looked up by its text, so moving blocks inside a lesson cannot
 * leave a link pointing at the wrong place: a heading that is gone gives no link,
 * and `questionReview.test.ts` reports it.
 */
export const withQuestionReview = (overlay: ReviewOverlay) => (m: Module): Module => {
  if (!m.quiz.some(q => overlay[q.id])) return m;
  return {
    ...m,
    quiz: m.quiz.map(q => {
      const r = overlay[q.id];
      if (!r) return q;
      const block = r.heading && !q.reviewTarget
        ? m.blocks.findIndex(b => b.t === 'h' && b.text === r.heading)
        : -1;
      return {
        ...q,
        ...(r.why && !q.choiceExplanations ? { choiceExplanations: r.why } : {}),
        ...(r.objectives && !q.objectiveIds?.length ? { objectiveIds: r.objectives } : {}),
        ...(block >= 0 ? { reviewTarget: { block, label: r.heading!, video: 'lesson' as const } } : {}),
      };
    }),
  };
};
