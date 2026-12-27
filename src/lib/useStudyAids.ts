import { useEffect, useState } from 'react';
import type { Flashcard, GlossaryEntry, TrackId } from './types';

export interface StudyAids { FLASHCARDS: Flashcard[]; GLOSSARY: GlossaryEntry[] }

// One chunk per itinerary: the cards and glossary pages only download the one on screen.
const LOADERS: Record<TrackId, () => Promise<StudyAids>> = {
  gcti: () => import('../data/study-aids/gcti'),
  secplus: () => import('../data/study-aids/secplus'),
  opo: () => import('../data/study-aids/opo'),
  actic: () => import('../data/study-aids/actic'),
};
const loaded: Partial<Record<TrackId, StudyAids>> = {};

/** The itinerary's cards and glossary, or null while they download. A failed download throws
 *  during render, so the route's error boundary offers to retry. */
export function useStudyAids(track: TrackId): StudyAids | null {
  const [, refresh] = useState(0);
  const [failure, setFailure] = useState<unknown>(null);
  useEffect(() => {
    if (loaded[track]) return;
    let live = true;
    LOADERS[track]().then(
      (aids) => { loaded[track] = aids; if (live) refresh((n) => n + 1); },
      (error) => { if (live) setFailure(error ?? new Error('study aids failed to load')); },
    );
    return () => { live = false; };
  }, [track]);
  if (failure) throw failure;
  return loaded[track] ?? null;
}
