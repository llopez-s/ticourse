import type { Flashcard, GlossaryEntry } from '../../lib/types';
import { PRACTICAL_CARDS, PRACTICAL_GLOSSARY } from '../practical/study-aids';
import { SP7_FLASHCARDS, SP7_GLOSSARY } from '../secplus/sp7-cards';
import { SP_FLASHCARDS } from '../secplus/flashcards';
import { SP_GLOSSARY } from '../secplus/glossary';
import { ACRONYM_CARDS, ACRONYM_GLOSSARY } from '../secplus/acronyms';

export const FLASHCARDS: Flashcard[] = [...SP_FLASHCARDS, ...PRACTICAL_CARDS.secplus, ...ACRONYM_CARDS, ...SP7_FLASHCARDS];
export const GLOSSARY: GlossaryEntry[] = [...SP_GLOSSARY, ...PRACTICAL_GLOSSARY.secplus, ...ACRONYM_GLOSSARY, ...SP7_GLOSSARY];
