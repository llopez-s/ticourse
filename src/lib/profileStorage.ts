import type { PersistStorage } from 'zustand/middleware';
import { create } from 'zustand';
import { parseProfile, type Saved } from './parseProfile';

type Issue = 'unreadable' | 'unavailable' | 'unsaved' | 'conflict' | null;
export const useProfileIssue = create<Issue>(() => null);

/** Local optimistic protection, not an atomic transaction across browser tabs.
 * Never overwrite a different valid snapshot; keep unsaved study in memory for export. */
export function profileStorage(): PersistStorage<Saved> & {
  commitReset: (name: string, value: Parameters<PersistStorage<Saved>['setItem']>[1]) => boolean;
  isCurrent: (name: string) => boolean;
  hasConflict: (name: string) => boolean;
} {
  let last: string | null = null;
  let protectedCopy = false;
  // A changed external copy is distinct from an initially unreadable disk:
  // the former must also stop automatic cloud merges into this memory copy.
  let externalConflict = false;
  function protect(reason: Issue, external = false) {
    protectedCopy = true;
    externalConflict = external;
    useProfileIssue.setState(reason);
    return null;
  }
  function check(name: string, proposed?: string): boolean {
    if (protectedCopy) return false;
    const current = localStorage.getItem(name);
    if (current === last) return true;
    if (proposed !== undefined && current === proposed) {
      // Both tabs already hold the same snapshot; no progress is being replaced.
      last = current;
      return true;
    }
    protect(current !== null && !parseProfile(current) ? 'unreadable' : 'conflict', true);
    return false;
  }
  function write(name: string, value: Parameters<PersistStorage<Saved>['setItem']>[1]): boolean {
    if (protectedCopy) return false;
    try {
      const raw = JSON.stringify(value);
      if (!check(name, raw)) return false;
      if (raw !== last) localStorage.setItem(name, raw);
      last = raw;
      useProfileIssue.setState(null);
      return true;
    } catch {
      // Quota recovery may retry the whole snapshot, but only on the same base.
      useProfileIssue.setState('unsaved');
      return false;
    }
  }
  return {
    getItem(name) {
      try {
        last = localStorage.getItem(name);
        const value = last === null ? null : parseProfile(last);
        if (value === undefined) return protect('unreadable');
        protectedCopy = false;
        externalConflict = false;
        useProfileIssue.setState(null);
        return value;
      } catch { return protect('unavailable'); }
    },
    setItem(name, value) { write(name, value); },
    removeItem(name) {
      if (protectedCopy) return;
      try {
        if (!check(name)) return;
        localStorage.removeItem(name);
        last = null;
        useProfileIssue.setState(null);
      } catch { useProfileIssue.setState('unsaved'); }
    },
    // Explicit reset commits the primary profile first, before any ancillary
    // workbook or reset marker is cleared. A conflict or failed write stops it.
    commitReset: write,
    isCurrent(name) {
      try { return check(name); }
      catch { protect('unavailable'); return false; }
    },
    hasConflict(name) {
      // A transient read failure alone is not proof of another valid copy.
      try { check(name); } catch { /* Existing unavailable-storage fallback. */ }
      return externalConflict;
    },
  };
}
