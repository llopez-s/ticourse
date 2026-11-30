import type { Question } from '../../lib/types';

// Reserved exam questions for the GCTI mock: never shown in a lesson quiz.
// Each deepened section adds `...SN_BANK` from `./sN` here and its id to
// GCTI_DEEPENED. This file must not import tracks.ts (tracks.ts imports it).
export const GCTI_BANK: Question[] = [];

/** Section ids whose lessons, quiz and bank already meet the depth rules. */
export const GCTI_DEEPENED: string[] = [];
