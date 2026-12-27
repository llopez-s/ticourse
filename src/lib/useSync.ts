import { useEffect } from 'react';
import { hasLocalProfileConflict, useStore } from './store';
import { useSyncStore } from './syncStore';
import { hashCode, mergeProgress, pull, push, stableStringify, SYNC_URL } from './sync';
import { createSyncScheduler, type SyncScheduler } from './syncSchedule';
import type { ProgressSnapshot } from './types';

/** Strip the action functions off the store, leaving the persisted snapshot. */
export function snapshot(): ProgressSnapshot {
  const s = useStore.getState();
  return {
    track: s.track,
    xp: s.xp,
    streak: s.streak,
    activity: s.activity,
    lessons: s.lessons,
    quizBest: s.quizBest,
    labs: s.labs,
    bosses: s.bosses,
    exams: s.exams,
    srs: s.srs,
    calibration: s.calibration,
    totals: s.totals,
    achievements: s.achievements,
    exempt: s.exempt,
    placement: s.placement,
    practical: s.practical,
    supuestos: s.supuestos,
    day: s.day,
  };
}

export const syncEnabled = () => SYNC_URL !== '';

interface SyncRequest {
  code: string;
  generation: number;
  done?: Promise<void>;
}

let active: SyncRequest | null = null;
let lastSynced: { code: string; text: string } | null = null;
let scheduler: SyncScheduler | null = null;
const conflictMessage = 'Otra pestaña guardó un progreso distinto. Descarga el progreso local antes de volver a sincronizar.';

async function syncProgress(request: SyncRequest, keepalive: boolean) {
  const { _set } = useSyncStore.getState();
  const isCurrent = () => {
    if (active !== request || useSyncStore.getState().code !== request.code
        || request.generation !== useStore.getState().resetGeneration) return false;
    if (hasLocalProfileConflict()) {
      _set({ status: 'error', error: conflictMessage });
      return false;
    }
    return true;
  };
  scheduler?.markSynced();
  _set({ status: 'syncing', error: null });
  try {
    const hash = await hashCode(request.code);
    if (!isCurrent()) return;
    const remote = await pull(hash);
    if (!isCurrent()) return;
    // Read local progress after the pull so it includes work done while waiting.
    const local = snapshot();
    const merged = remote ? mergeProgress(local, remote) : local;
    const text = stableStringify(merged);
    if (text !== stableStringify(local)) {
      useStore.setState(merged);
      if (hasLocalProfileConflict()) {
        // The local persistence check detected a different browser snapshot
        // during the write. Keep this session's original work for export.
        useStore.setState(local);
        isCurrent();
        return;
      }
    }
    if (!isCurrent()) return;
    // The active route belongs to each device. Two learners' tabs on
    // different itineraries must not alternate writes when progress agrees.
    const shared = remote ? { ...remote, track: local.track } : null;
    if (!shared || text !== stableStringify(shared)) await push(hash, merged, { keepalive });
    if (!isCurrent()) return;
    lastSynced = { code: request.code, text };
    _set({ status: 'ok', lastSyncedAt: new Date().toISOString(), error: null });
    if (text !== stableStringify(snapshot())) scheduler?.request();
  } catch (e) {
    if (!isCurrent()) return;
    lastSynced = null;
    _set({ status: 'error', error: e instanceof Error ? e.message : 'Error de sincronización' });
  } finally {
    if (active === request) active = null;
  }
}

/** Manual, scheduled and tab-hide syncs share one pull/merge/write per connection. */
export function syncNow(keepalive = false): Promise<void> {
  const { code } = useSyncStore.getState();
  if (!code || !syncEnabled()) return Promise.resolve();
  if (hasLocalProfileConflict()) {
    useSyncStore.getState()._set({ status: 'error', error: conflictMessage });
    return Promise.resolve();
  }
  const generation = useStore.getState().resetGeneration;
  if (active?.code === code && active.generation === generation && active.done) return active.done;
  const request: SyncRequest = { code, generation };
  active = request;
  request.done = syncProgress(request, keepalive);
  return request.done;
}

/** Mount once, at the app root. Wires the sync triggers. */
export function useSync(): void {
  const code = useSyncStore((s) => s.code);

  useEffect(() => {
    if (!code || !syncEnabled()) return;
    const own = createSyncScheduler(() => void syncNow());
    scheduler = own;
    void syncNow();

    const unsubscribe = useStore.subscribe(() => own.request());
    const onHide = () => {
      if (document.visibilityState !== 'hidden' || useSyncStore.getState().code !== code) return;
      if (lastSynced?.code === code && lastSynced.text === stableStringify(snapshot())) return;
      // Local storage survives a tab closing mid-request. A blind upload here
      // could permanently replace a second device's newer backup.
      void syncNow(true);
    };
    document.addEventListener('visibilitychange', onHide);
    return () => {
      own.cancel();
      active = null;
      lastSynced = null;
      scheduler = null;
      unsubscribe();
      document.removeEventListener('visibilitychange', onHide);
    };
  }, [code]);
}
