import type { Question } from '../../lib/types';
import { S1_BANK } from './s1';

// Reserved exam questions for the GCTI mock: never shown in a lesson quiz.
// Each deepened section adds `...SN_BANK` from `./sN` here and its id to
// GCTI_DEEPENED. This file must not import tracks.ts (tracks.ts imports it).
export const GCTI_BANK: Question[] = [...S1_BANK];

/** Section ids whose lessons, quiz and bank already meet the depth rules. */
export const GCTI_DEEPENED: string[] = ['s1'];
