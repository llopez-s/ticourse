import { TRACKS, type TrackMeta } from '../data/tracks';
import { useStore } from './store';

/** The active track's full content, for study pages. */
export function useTrack(): TrackMeta {
  return TRACKS[useStore((state) => state.track)];
}
