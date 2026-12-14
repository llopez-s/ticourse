import { parseTrackId } from '../data/trackIds';
import { initialState, PROGRESS_VERSION } from './progressSnapshot';
import type { ProgressSnapshot } from './types';

export type Saved = Partial<ProgressSnapshot> & { resetGeneration?: number };

const record = (v: unknown): v is Record<string, unknown> =>
  !!v && typeof v === 'object' && !Array.isArray(v);

// Legacy profiles can omit fields. Reject unknown versions, broken containers
// and unexpected top-level keys rather than replacing them with defaults.
export function parseProfile(raw: string) {
  try {
    const value = JSON.parse(raw);
    if (!record(value) || !record(value.state)) return;
    const { state, version } = value;
    if (version !== undefined && (typeof version !== 'number' ||
      !Number.isSafeInteger(version) || version < 0 || version > PROGRESS_VERSION)) return;
    const defaults: Record<string, unknown> = { ...initialState(), resetGeneration: 0 };
    for (const [k,v] of Object.entries(state)) {
      if (!Object.hasOwn(defaults,k)) return;
      const expected = defaults[k];
      if (Array.isArray(expected)) {
        if (!Array.isArray(v) || !v.every(record)) return;
      } else if (record(expected)) {
        if (!record(v)) return;
      } else if (typeof v !== typeof expected) return;
    }
    const saved = state as Saved;
    if (saved.track !== undefined && !parseTrackId(saved.track)) return;
    if (saved.resetGeneration !== undefined && (!Number.isSafeInteger(saved.resetGeneration) || saved.resetGeneration < 0)) return;
    if (saved.day && !Array.isArray(saved.day.questsAwarded)) return;
    if (saved.calibration && ![saved.calibration.low, saved.calibration.med, saved.calibration.high].every(record)) return;
    return { state: saved, version };
  } catch { return; }
}
