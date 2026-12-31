import type { PlacementBlock, TrackId } from '../lib/types';
import { GCTI_PLACEMENT } from './placement-gcti';
import { SP_PLACEMENT } from './secplus/placement';
import { TRACK_IDS } from './trackIds';

// The level test route only needs its own authored blocks, not all tracks'
// lessons, labs, glossary and exam banks. Keep this table shared with TRACKS.
const blocksByTrack: Record<TrackId, PlacementBlock[]> = {
  gcti: GCTI_PLACEMENT,
  secplus: SP_PLACEMENT,
  opo: [],
  actic: [],
};
export const placementBlocks = (track: TrackId) => blocksByTrack[track];
const blocksById = new Map(TRACK_IDS.flatMap((track) => placementBlocks(track).map((block) => [block.id, block] as const)));
export const placementBlockById = (id: string) => blocksById.get(id);
