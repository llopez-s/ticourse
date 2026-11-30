import type { LessonExpansion } from '../../practical/shared';
import { expandLesson } from '../../practical/shared';
import type { Module } from '../../../lib/types';
import { SP1_ACRONYM_CARDS, SP1_ACRONYM_EXPANSIONS, SP1_ACRONYM_GLOSSARY } from './sp1';
import { SP2_ACRONYM_CARDS, SP2_ACRONYM_EXPANSIONS, SP2_ACRONYM_GLOSSARY } from './sp2';
import { SP3_ACRONYM_CARDS, SP3_ACRONYM_EXPANSIONS, SP3_ACRONYM_GLOSSARY } from './sp3';
import { SP4_ACRONYM_CARDS, SP4_ACRONYM_EXPANSIONS, SP4_ACRONYM_GLOSSARY } from './sp4';
import { SP5_ACRONYM_CARDS, SP5_ACRONYM_EXPANSIONS, SP5_ACRONYM_GLOSSARY } from './sp5';

/**
 * Cobertura de la lista oficial de siglas SY0-701 (`../../secplus-acronyms.ts`). Igual que la ampliación
 * práctica, solo añade bloques al final de cada lección: ids, quizzes y enlaces ?block= no cambian.
 */
export const ACRONYM_EXPANSIONS: Record<string, LessonExpansion> = {
  ...SP1_ACRONYM_EXPANSIONS, ...SP2_ACRONYM_EXPANSIONS, ...SP3_ACRONYM_EXPANSIONS,
  ...SP4_ACRONYM_EXPANSIONS, ...SP5_ACRONYM_EXPANSIONS,
};
export const ACRONYM_CARDS = [...SP1_ACRONYM_CARDS, ...SP2_ACRONYM_CARDS, ...SP3_ACRONYM_CARDS, ...SP4_ACRONYM_CARDS, ...SP5_ACRONYM_CARDS];
export const ACRONYM_GLOSSARY = [...SP1_ACRONYM_GLOSSARY, ...SP2_ACRONYM_GLOSSARY, ...SP3_ACRONYM_GLOSSARY, ...SP4_ACRONYM_GLOSSARY, ...SP5_ACRONYM_GLOSSARY];
export const withAcronymExpansion = (mod: Module) => expandLesson(mod, ACRONYM_EXPANSIONS);
