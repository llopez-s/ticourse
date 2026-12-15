import type { Flashcard, GlossaryEntry } from '../../lib/types';
import { FLASHCARDS as GCTI_FLASHCARDS } from '../flashcards';
import { GLOSSARY as GCTI_GLOSSARY } from '../glossary';
import { PRACTICAL_CARDS, PRACTICAL_GLOSSARY } from '../practical/study-aids';

export const FLASHCARDS: Flashcard[] = [...GCTI_FLASHCARDS, ...PRACTICAL_CARDS.gcti];
export const GLOSSARY: GlossaryEntry[] = [...GCTI_GLOSSARY, ...PRACTICAL_GLOSSARY.gcti];
