import { parseProfile } from './lib/parseProfile';
import { parseTrackId } from './data/trackIds';
import { initialState, migrateProgress, PROGRESS_VERSION } from './lib/progressSnapshot';
import { restoreLearning, type LearningSnapshot } from './lib/securityLearning';
import { readProfileResetNotice } from './lib/storageKeys';
import type { Store } from './lib/store';
import type { ProgressSnapshot } from './lib/types';

type StartupProgress = ProgressSnapshot & Pick<Store, 'setTrack'>;
let current: StartupProgress | undefined;

export function withStartupProfile(raw: string, render: () => string): string | undefined {
  const saved = parseProfile(raw);
  if (!saved) return;
  const { state, version } = saved;
  const { resetGeneration } = state as { resetGeneration?: number };
  const reset = Number(readProfileResetNotice());
  if (Number.isSafeInteger(reset) && reset > (resetGeneration ?? 0)) return;
  const progress = {
    ...initialState(),
    ...(typeof version === 'number' && version !== PROGRESS_VERSION ? migrateProgress(state, version) : state),
    // Startup rendering is read-only. Track switches are handed to the app by the bootstrap.
    setTrack() {},
  };
  // ACTIC has its own adaptive dashboard. Avoid a transient dashboard in Spanish.
  if (!parseTrackId(progress.track) || progress.track === 'actic') return;
  current = progress;
  try {
    return render();
  } finally {
    current = undefined;
  }
}

// The startup bundle resolves the dashboard's store reads to this snapshot.
export function useStore(): StartupProgress;
export function useStore<T>(select: (state: StartupProgress) => T): T;
export function useStore<T>(select?: (state: StartupProgress) => T) {
  if (!current) throw new Error('Dashboard startup profile is unavailable');
  return select ? select(current) : current;
}

export function useSecurityLearning<T>(select: (state: { snapshot: LearningSnapshot }) => T): T {
  return select({ snapshot: restoreLearning() });
}
