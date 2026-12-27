import type { Flashcard, GlossaryEntry, TrackId } from '../lib/types';
import * as gcti from './study-aids/gcti';
import * as secplus from './study-aids/secplus';
import * as opo from './study-aids/opo';

import * as actic from './study-aids/actic';

// The whole registry, for the itinerary catalogue and the tests. The review pages load one
// itinerary at a time through lib/useStudyAids instead.
export const FLASHCARDS_BY_TRACK: Record<TrackId, Flashcard[]> = {
  gcti: gcti.FLASHCARDS, secplus: secplus.FLASHCARDS, opo: opo.FLASHCARDS, actic: actic.FLASHCARDS,
};

export const GLOSSARY_BY_TRACK: Record<TrackId, GlossaryEntry[]> = {
  gcti: gcti.GLOSSARY, secplus: secplus.GLOSSARY, opo: opo.GLOSSARY, actic: actic.GLOSSARY,
};
