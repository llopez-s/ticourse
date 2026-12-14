/**
 * Review data kept beside the lessons: it adds explanations, objectives and a
 * lesson heading to a question without touching its prompt, options, key or id.
 */
export type QuestionReview = {
  /** One explanation per option, in the original option order. */
  why?: string[];
  /** Objective ids of the question's own track. */
  objectives?: string[];
  /** Exact text of the lesson heading to reread; resolved to a block when the track is built. */
  heading?: string;
};

export type ReviewOverlay = Record<string, QuestionReview>;
