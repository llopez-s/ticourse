import type { TrackId } from '../lib/types';

export const DEFAULT_TRACK: TrackId = 'gcti';
export const TRACK_IDS: readonly TrackId[] = [DEFAULT_TRACK, 'secplus', 'opo', 'actic'];

export function parseTrackId(value: string | undefined): TrackId | undefined {
  return TRACK_IDS.find((id) => id === value);
}

export function trackByKey(current: TrackId, key: string): TrackId | undefined {
  const index = TRACK_IDS.indexOf(current);
  const count = TRACK_IDS.length;
  switch (key) {
    case 'ArrowLeft': return TRACK_IDS[(index + count - 1) % count];
    case 'ArrowRight': return TRACK_IDS[(index + 1) % count];
    case 'Home': return TRACK_IDS[0];
    case 'End': return TRACK_IDS[count - 1];
    default: return undefined;
  }
}
