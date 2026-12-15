import type { Flashcard, GlossaryEntry } from '../../lib/types';
import { OP1_FLASHCARDS, OP1_GLOSSARY } from '../opo/op1-cards';
import { OP2_FLASHCARDS, OP2_GLOSSARY } from '../opo/op2-cards';
import { OP3_FLASHCARDS, OP3_GLOSSARY } from '../opo/op3-cards';
import { OP4_FLASHCARDS, OP4_GLOSSARY } from '../opo/op4-cards';
import { OP5_FLASHCARDS, OP5_GLOSSARY } from '../opo/op5-cards';
import { OP6_FLASHCARDS, OP6_GLOSSARY } from '../opo/op6-cards';

export const FLASHCARDS: Flashcard[] = [...OP1_FLASHCARDS, ...OP2_FLASHCARDS, ...OP3_FLASHCARDS, ...OP4_FLASHCARDS, ...OP5_FLASHCARDS, ...OP6_FLASHCARDS];
export const GLOSSARY: GlossaryEntry[] = [...OP1_GLOSSARY, ...OP2_GLOSSARY, ...OP3_GLOSSARY, ...OP4_GLOSSARY, ...OP5_GLOSSARY, ...OP6_GLOSSARY];
