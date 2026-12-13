import type { Mistake } from './notebook';
import { PROFILE_RESET_STORAGE_KEY } from './storageKeys';
import type { Question, TrackId } from './types';

type Entry = { m: Mistake; q: Question };
type Review = {
  generation: number;
  items: { id: string; signature: number }[];
  answers: number[];
};
export type Snapshot = { raw: string | null; review?: Review; unavailable?: boolean };
const key = (track: TrackId) => 'alertopolis-review-v1-' + track;
const natural = (n: number) => Number.isSafeInteger(n) && n >= 0;

export function readReview(track: TrackId, generation: number): Snapshot {
  try {
    const raw = localStorage.getItem(key(track));
    if (!natural(generation) || Number(localStorage.getItem(PROFILE_RESET_STORAGE_KEY)) > generation)
      return {raw:null, unavailable:true};
    if (raw === null) return {raw};
    if (raw.length <= 4096) {
      const review: Review = JSON.parse(raw);
      const {items, answers} = review;
      if (natural(review.generation) && review.generation <= generation &&
        Array.isArray(items) && items.length > 0 && items.length <= 10 &&
        items.every(item => typeof item.id === 'string' && Number.isInteger(item.signature)) &&
        new Set(items.map(item => item.id)).size === items.length &&
        Array.isArray(answers) && answers.length <= items.length &&
        answers.every(i => Number.isSafeInteger(i) && i >= -1)) {
        return review.generation === generation ? {raw,review} : {raw};
      }
    }
  } catch { /* Leave unavailable or incompatible data untouched. */ }
  return {raw:null,unavailable:true};
}

// Only restore from the current, signature-checked notebook. Never replay answers.
export function restoreReview<T extends Entry>(saved: Snapshot, rows: T[]) {
  const review = saved.review;
  if (!review) return;
  const items: T[] = [];
  for (const {id,signature} of review.items) {
    const row = rows.find(r => r.m.id === id && r.m.signature === signature);
    if (!row || (review.answers[items.length] ?? -1) >= row.q.choices.length) return;
    items.push(row);
  }
  return {items, answers:review.answers};
}

export function saveReview(track: TrackId, generation: number, previous: Snapshot,
  rows: Entry[], answers: number[]): Snapshot {
  const current = readReview(track,generation);
  if (previous.unavailable || current.unavailable || current.raw !== previous.raw)
    return {raw:null,unavailable:true};
  try {
    if (!rows.length) {
      localStorage.removeItem(key(track));
      return {raw:null};
    }
    const items = rows.map(({m:{id,signature}}) => ({id,signature}));
    const review = {generation, items, answers};
    const raw = JSON.stringify(review);
    if (raw.length <= 4096 && items.length <= 10 && answers.length <= items.length) {
      localStorage.setItem(key(track),raw);
      return {raw,review};
    }
  } catch { /* Keep the running review usable in memory. */ }
  return {raw:null,unavailable:true};
}
