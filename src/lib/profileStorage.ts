import type { PersistStorage } from 'zustand/middleware';
import { create } from 'zustand';
import { parseProfile, type Saved } from './parseProfile';

type Issue = 'unreadable' | 'unavailable' | 'unsaved' | null;
export const useProfileIssue = create<Issue>(() => null);

export function profileStorage(): PersistStorage<Saved> {
  let last: string | null = null;
  let protectedCopy = false;
  function protect(reason: Issue) {
    protectedCopy = true;
    useProfileIssue.setState(reason);
    return null;
  }
  return {
    getItem(name) {
      try {
        last = localStorage.getItem(name);
        const value = last === null ? null : parseProfile(last);
        if (value === undefined) return protect('unreadable');
        protectedCopy = false;
        useProfileIssue.setState(null);
        return value;
      } catch { return protect('unavailable'); }
    },
    setItem(name, value) {
      if (protectedCopy) return;
      try {
        const current = localStorage.getItem(name);
        if (current !== null && current !== last && !parseProfile(current)) {
          protect('unreadable');
          return;
        }
        const raw = JSON.stringify(value);
        localStorage.setItem(name, raw);
        last = raw;
        useProfileIssue.setState(null);
      } catch {
        // A failed write must never interrupt the current question. Retry
        // on the next change with the whole in-memory progress snapshot.
        useProfileIssue.setState('unsaved');
      }
    },
    removeItem(name) {
      if (protectedCopy) return;
      try { localStorage.removeItem(name); }
      catch { useProfileIssue.setState('unsaved'); }
    },
  };
}
