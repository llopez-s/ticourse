import { ACTIC_KEY, initialBook, validBook, type ActicBook } from './book';
import { PROFILE_RESET_STORAGE_KEY } from '../storageKeys';

export type SaveIssue = 'blocked' | 'invalid' | 'conflict' | 'quota';
export interface BookView {
  book: ActicBook;
  issue?: SaveIssue;
}

let cached: BookView | undefined;
// A literal match is safe to reuse, even with multiple tabs. Avoid reparsing
// the whole notebook on every keystroke or each simulated action.
let lastRaw: string | null | undefined;
const listeners = new Set<() => void>();
function notify() {
  for (const listener of listeners) listener();
}
function loadBook(generation: number): BookView {
  let raw: string | null;
  try {
    raw = window.localStorage.getItem(ACTIC_KEY);
  } catch {
    return { book: initialBook(generation), issue: 'blocked' };
  }
  if (cached && !cached.issue && cached.book.generation === generation && lastRaw === raw) return cached;
  lastRaw = raw;
  if (raw === null) return { book: initialBook(generation) };
  try {
    const data: unknown = JSON.parse(raw);
    if (validBook(data)) {
      if (data.generation === generation) return { book: data };
      if (data.generation < generation) return { book: initialBook(generation) };
      return { book: initialBook(generation), issue: 'conflict' };
    }
  } catch {
    /* Leave an unreadable save untouched. */
  }
  return { book: initialBook(generation), issue: 'invalid' };
}
export function readBook(generation: number) {
  if (!cached || cached.book.generation !== generation) cached = loadBook(generation);
  return cached;
}
function storageChanged(event: StorageEvent) {
  if (!cached || (event.key !== ACTIC_KEY && event.key !== null)) return;
  const next = loadBook(cached.book.generation);
  if (cached.issue === 'quota' || cached.issue === 'blocked') {
    cached = { ...cached, issue: 'conflict' };
  } else cached = next;
  notify();
}
export function subscribeBook(listener: () => void) {
  if (!listeners.size) {
    window.addEventListener('storage', storageChanged);
    // Progress might have changed while a different itinerary was active.
    if (cached && !cached.issue) cached = loadBook(cached.book.generation);
  }
  listeners.add(listener);
  return () => {
    listeners.delete(listener);
    if (!listeners.size) window.removeEventListener('storage', storageChanged);
  };
}

/** All interactive updates, including each step attempt, are synchronous.
 * Check the revision first so two windows cannot silently resubmit a draft. */
export function updateBook(generation: number, mutate: (book: ActicBook) => ActicBook) {
  let { book, issue } = readBook(generation);
  if (issue === 'conflict') return false;
  if (!issue || issue === 'quota') {
    try {
      if (Number(window.localStorage.getItem(PROFILE_RESET_STORAGE_KEY) || 0) > generation) {
        cached = { book, issue: 'conflict' };
        notify();
        return false;
      }
      if (issue === 'quota') {
        if (window.localStorage.getItem(ACTIC_KEY) !== lastRaw) {
          cached = { book, issue: 'conflict' };
          notify();
          return false;
        }
      } else {
        const latest = loadBook(generation);
        if (latest !== cached) {
          cached = latest;
          notify();
          return false;
        }
      }
    } catch {
      issue = 'blocked';
    }
  }
  const next = mutate(book);
  if (next === book) return false;
  const committed = { ...next, revision: book.revision + 1 };
  if (!issue || issue === 'quota') {
    try {
      const raw = JSON.stringify(committed);
      window.localStorage.setItem(ACTIC_KEY, raw);
      lastRaw = raw;
      issue = undefined;
    } catch {
      issue = 'quota';
    }
  }
  cached = { book: committed, issue };
  notify();
  return true;
}

export function exportBook(generation: number) {
  const view = readBook(generation);
  if (!view.issue) {
    const current = loadBook(generation);
    if (current !== view) {
      cached = current;
      notify();
    }
  }
  const { active: _onlyHere, ...closed } = readBook(generation).book;
  return closed.revision ? { actic: closed } : {};
}
export function clearBook(generation: number) {
  cached = { book: initialBook(generation) };
  lastRaw = undefined;
  try {
    window.localStorage.removeItem(ACTIC_KEY);
    lastRaw = null;
  } catch {
    /* The generation also invalidates the previous save. */
  }
  notify();
}
