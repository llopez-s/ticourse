import type { CardState, DayState, Grade } from './types';
import { addDays } from './util';

function nextInterval(cs: CardState | undefined, grade: Grade): number {
  if (grade === 0) return 0;
  if (!cs || cs.reps === 0) return grade === 5 ? 3 : 1;
  const mult = grade === 3 ? 1.2 : grade === 4 ? cs.ease : cs.ease * 1.3;
  return Math.max(cs.interval + 1, Math.round(cs.interval * mult));
}

/**
 * Simplified SM-2 spaced repetition.
 * Grades: 0 = Again, 3 = Hard, 4 = Good, 5 = Easy.
 */
export function review(
  cs: CardState | undefined,
  grade: Grade,
  today: string,
): CardState {
  const c: CardState = cs
    ? { ...cs }
    : { ease: 2.5, interval: 0, due: today, reps: 0, lapses: 0 };

  if (grade === 0) {
    if (c.reps > 0) c.lapses += 1;
    c.reps = 0;
    c.interval = 0;
    c.ease = Math.max(1.3, c.ease - 0.2);
    c.due = today; // stays in today's queue
    return c;
  }

  c.interval = nextInterval(c, grade);
  if (grade === 3) c.ease = Math.max(1.3, c.ease - 0.15);
  if (grade === 5) c.ease = Math.min(3.0, c.ease + 0.1);
  c.reps += 1;
  c.due = addDays(today, c.interval);
  return c;
}

/** Preview the same interval that gradeCard will save. */
export function reviewHint(cs: CardState | undefined, grade: Grade, _today: string): string {
  const interval = nextInterval(cs, grade);
  if (interval === 0) return 'esta sesión';
  return interval === 1 ? 'mañana' : `en ${interval} días`;
}

/** New cards introduced per day, Anki-style */
export const NEW_PER_DAY = 10;

export function remainingNewCards(day: DayState, today: string): number {
  return Math.max(0, NEW_PER_DAY - (day.date === today ? day.newCards : 0));
}

/** The live eligibility rule applies both when showing a queue and when grading. */
export function canReviewCard(card: CardState | undefined, today: string, newRemaining: number): boolean {
  return card ? card.due <= today : Math.trunc(newRemaining) > 0;
}

/** Preserve a started session's order and limit, but drop entries made unavailable
 * by a new day or synced progress. Due retries never consume the fresh quota. */
export function retainEligibleCards(
  ids: string[], srs: Record<string, CardState>, today: string, newRemaining: number,
): string[] {
  const available = ids.filter(id => {
    const card = srs[id];
    if (!canReviewCard(card, today, newRemaining)) return false;
    if (!card) newRemaining--;
    return true;
  });
  return available.length === ids.length ? ids : available;
}

/** A card is "mature" once its interval reaches 21 days (Anki convention). */
export const isMature = (cs: CardState | undefined) =>
  !!cs && cs.interval >= 21;

export interface Queue {
  due: string[]; // learned cards whose due date has arrived
  fresh: string[]; // never-seen cards (limited per day)
}

export function buildQueue(
  srs: Record<string, CardState>,
  allIds: string[],
  today: string,
  newRemaining: number,
): Queue {
  const due: string[] = [];
  const fresh: string[] = [];
  const limit = Math.max(0, Math.trunc(newRemaining));
  for (const id of allIds) {
    const card = srs[id];
    if (!canReviewCard(card, today, limit - fresh.length)) continue;
    if (card) due.push(id);
    else fresh.push(id);
  }
  due.sort((a, b) => srs[a].due.localeCompare(srs[b].due));
  return { due, fresh };
}

/** Dynamic recall sessions must bind a revealed answer to its own card.
 * Queue updates can replace the current card without a grading click. */
export function currentRecallCard(ids: string[], later: string, revealedFor: string | null) {
  const id = ids.find(candidate => candidate !== later) ?? ids[0];
  return { id, shown: id !== undefined && id === revealedFor };
}

/** An optional, short session selected explicitly by the dashboard plan. */
export type PlannedCardSession = { mode: 'due' | 'fresh'; limit: number };

export function plannedCardSession(params: URLSearchParams): PlannedCardSession | null {
  const mode = params.get('session');
  const raw = params.get('limit');
  if ((mode !== 'due' && mode !== 'fresh') || !raw || !/^[1-9]\d?$/.test(raw)
    || params.getAll('session').length !== 1 || params.getAll('limit').length !== 1) return null;
  const limit = Number(raw);
  if (limit > (mode === 'fresh' ? NEW_PER_DAY : 40)) return null;
  return { mode, limit };
}

/** Resolve from the live queue, preserving due order and the daily fresh quota. */
export function cardsForSession(queue: Queue, planned: PlannedCardSession | null): string[] {
  return planned ? queue[planned.mode].slice(0, planned.limit) : [...queue.due, ...queue.fresh];
}

/** Badge counts do not need the review queue's arrays or its due-date sort. */
export function countQueue(
  srs: Record<string, CardState>,
  allIds: string[],
  today: string,
  newRemaining: number,
): { due: number; fresh: number } {
  let due = 0;
  let fresh = 0;
  const freshLimit = Math.trunc(Math.max(0, newRemaining));
  for (const id of allIds) {
    const card = srs[id];
    if (!canReviewCard(card, today, freshLimit - fresh)) continue;
    if (card) due++;
    else fresh++;
  }
  return { due, fresh };
}

/**
 * The dashboard and its top bar read the same badge counts. Both inputs are
 * immutable references from the profile store and static course catalog.
 * Share their count across renders, but invalidate on a new date, daily quota,
 * card state or track. Weak keys do not retain obsolete profiles or catalogs.
 */
const badgeCounts = new WeakMap<Record<string, CardState>, WeakMap<string[], {
  today: string;
  newRemaining: number;
  counts: Readonly<{ due: number; fresh: number }>;
}>>();

export function countQueueForBadge(
  srs: Record<string, CardState>,
  allIds: string[],
  today: string,
  newRemaining: number,
): Readonly<{ due: number; fresh: number }> {
  let byTrack = badgeCounts.get(srs);
  if (!byTrack) {
    byTrack = new WeakMap();
    badgeCounts.set(srs, byTrack);
  }
  const cached = byTrack.get(allIds);
  if (cached?.today === today && Object.is(cached.newRemaining, newRemaining)) {
    return cached.counts;
  }
  const counts = Object.freeze(countQueue(srs, allIds, today, newRemaining));
  byTrack.set(allIds, { today, newRemaining, counts });
  return counts;
}
