import type { Flashcard, GlossaryEntry, TrackId } from '../lib/types';
import { FLASHCARDS as GCTI_FLASHCARDS } from './flashcards';
import { GLOSSARY as GCTI_GLOSSARY } from './glossary';
import { PRACTICAL_CARDS, PRACTICAL_GLOSSARY } from './practical/study-aids';
import { SP7_FLASHCARDS, SP7_GLOSSARY } from './secplus/sp7-cards';
import { SP_FLASHCARDS } from './secplus/flashcards';
import { SP_GLOSSARY } from './secplus/glossary';
import { OP1_FLASHCARDS, OP1_GLOSSARY } from './opo/op1-cards';
import { OP2_FLASHCARDS, OP2_GLOSSARY } from './opo/op2-cards';
import { OP3_FLASHCARDS, OP3_GLOSSARY } from './opo/op3-cards';
import { OP4_FLASHCARDS, OP4_GLOSSARY } from './opo/op4-cards';
import { OP5_FLASHCARDS, OP5_GLOSSARY } from './opo/op5-cards';
import { OP6_FLASHCARDS, OP6_GLOSSARY } from './opo/op6-cards';
import { ACRONYM_CARDS, ACRONYM_GLOSSARY } from './secplus/acronyms';

// Review pages load these collections without pulling in the lesson and exam registry.
export const FLASHCARDS_BY_TRACK: Record<TrackId, Flashcard[]> = {
  gcti: [...GCTI_FLASHCARDS, ...PRACTICAL_CARDS.gcti],
  secplus: [...SP_FLASHCARDS, ...PRACTICAL_CARDS.secplus, ...ACRONYM_CARDS, ...SP7_FLASHCARDS],
  opo: [...OP1_FLASHCARDS, ...OP2_FLASHCARDS, ...OP3_FLASHCARDS, ...OP4_FLASHCARDS, ...OP5_FLASHCARDS, ...OP6_FLASHCARDS],
};

export const GLOSSARY_BY_TRACK: Record<TrackId, GlossaryEntry[]> = {
  gcti: [...GCTI_GLOSSARY, ...PRACTICAL_GLOSSARY.gcti],
  secplus: [...SP_GLOSSARY, ...PRACTICAL_GLOSSARY.secplus, ...ACRONYM_GLOSSARY, ...SP7_GLOSSARY],
  opo: [...OP1_GLOSSARY, ...OP2_GLOSSARY, ...OP3_GLOSSARY, ...OP4_GLOSSARY, ...OP5_GLOSSARY, ...OP6_GLOSSARY],
};
