import { PROFILE_RESET_STORAGE_KEY } from './storageKeys';
import type { Block, TrackId } from './types';

export type Bookmark = {
  lesson: string;
  index: number;
  key: string;
  heading: string;
  generation: number;
};

function fingerprint(block: Block) {
  const text = JSON.stringify(block).normalize().replace(/\s+/g, ' ');
  let hash = 2166136261;
  for (let i = 0; i < text.length; i++) hash = Math.imul(hash ^ text.charCodeAt(i), 16777619);
  return block.t + '-' + (hash >>> 0).toString(36);
}

export function anchors(blocks: Block[], lesson: string, generation: number): Bookmark[] {
  let heading = '';
  return blocks.map((block, index) => {
    const key = fingerprint(block);
    if (block.t === 'h') heading = key;
    return { lesson, index, key, heading, generation };
  });
}

// Keep the closest duplicate within the same subsection. A changed paragraph
// falls back to its heading, never to an unrelated block at the old offset.
export function locate(points: Bookmark[], mark: Bookmark) {
  const closest = (items: Bookmark[]) => items.sort((a, b) =>
    Math.abs(a.index - mark.index) - Math.abs(b.index - mark.index))[0];
  const matches = points.filter(p => p.key === mark.key);
  return closest(matches.filter(p => p.heading === mark.heading))
    ?? closest(matches) ?? closest(points.filter(p => p.key === mark.heading));
}

function storageKey(track: TrackId) {
  return 'alertopolis-reading-v1-' + track;
}

export function bookmarks(track: TrackId, generation: number): Bookmark[] | null {
  try {
    // A suspended document can flush before receiving the reset event.
    if (!Number.isSafeInteger(generation) || generation < 0 ||
      Number(localStorage.getItem(PROFILE_RESET_STORAGE_KEY)) > generation) return null;
    const raw = localStorage.getItem(storageKey(track));
    if (raw === null) return [];
    if (raw.length > 64000) return null;
    const value = JSON.parse(raw);
    if (!Array.isArray(value) || value.length > 150 || !value.every(m =>
      m && typeof m.lesson === 'string' && typeof m.key === 'string' &&
      typeof m.heading === 'string' && Number.isSafeInteger(m.generation) && m.generation >= 0 && m.generation <= generation &&
      Number.isSafeInteger(m.index) && m.index >= 0)) return null;
    return value.filter(m => m.generation === generation);
  } catch { return null; }
}

export function saveReading(track: TrackId, lesson: string, generation: number, mark?: Bookmark) {
  if (mark && (mark.generation !== generation || mark.lesson !== lesson)) return false;
  const list = bookmarks(track, generation);
  if (!list) return false;
  const rest = list.filter(m => m.lesson !== lesson);
  if (mark) rest.unshift(mark);
  try {
    const raw = JSON.stringify(rest.slice(0, 150));
    if (raw.length > 64000) return false;
    localStorage.setItem(storageKey(track), raw);
    return true;
  } catch { return false; }
}
