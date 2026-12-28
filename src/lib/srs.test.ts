import { describe, expect, it } from 'vitest';
import { buildQueue, cardsForSession, currentRecallCard, countQueue, countQueueForBadge, plannedCardSession, retainEligibleCards, review, reviewHint } from './srs';

describe('repaso de tarjetas', () => {
  const today = '2026-12-31';
  const grades = [0, 3, 4, 5] as const;

  it('anticipa las cuatro opciones en una carta nueva', () => {
    expect(grades.map(g => reviewHint(undefined, g, today)))
      .toEqual(['esta sesión', 'mañana', 'mañana', 'en 3 días']);
    expect(review(undefined, 5, today).due).toBe('2027-01-03');
  });

  it('calcula intervalos de repaso sin modificar el progreso', () => {
    const card = Object.freeze(review(undefined, 5, '2026-12-28'));
    expect(grades.map(g => reviewHint(card, g, today)))
      .toEqual(['esta sesión', 'en 4 días', 'en 8 días', 'en 10 días']);
    expect(card.interval).toBe(3);
  });

  it('mantiene los reintentos aunque no queden cartas nuevas y respeta el orden en empates', () => {
    const retry = review(undefined, 0, today);
    const later = review(undefined, 4, today);
    expect(buildQueue({ a: retry, b: retry, c: later }, ['b', 'c', 'a', 'd'], today, 0))
      .toEqual({ due: ['b', 'a'], fresh: [] });
  });
  it('resolves planned card subsets without changing normal sessions or stale queue boundaries', () => {
    const queue = { due: ['a', 'b', 'c'], fresh: ['x', 'y'] };
    const plan = (s: string) => plannedCardSession(new URLSearchParams(s));
    expect(cardsForSession(queue, plan('session=due&limit=2'))).toEqual(['a', 'b']);
    expect(cardsForSession(queue, plan('session=fresh&limit=5'))).toEqual(['x', 'y']);
    expect(cardsForSession({ due: [], fresh: ['x'] }, plan('session=due&limit=2'))).toEqual([]);
    expect(cardsForSession({ due: ['a'], fresh: [] }, plan('session=fresh&limit=2'))).toEqual([]);
    for (const invalid of ['', 'session=other&limit=2', 'session=due&limit=0', 'session=due&limit=1.5',
      'session=due&limit=41', 'session=fresh&limit=11', 'session=due&limit=04', 'session=due&limit=2&limit=3']) {
      expect(plan(invalid)).toBeNull();
      expect(cardsForSession(queue, plan(invalid))).toEqual(['a', 'b', 'c', 'x', 'y']);
    }
    expect(queue).toEqual({ due: ['a', 'b', 'c'], fresh: ['x', 'y'] });
  });

  it('counts due and fresh cards without changing daily cap or date boundaries', () => {
    const srs = {
      old: review(undefined, 0, '2026-12-30'),
      retry: review(undefined, 0, today),
      later: review(undefined, 4, today),
      otherTrack: review(undefined, 0, today),
    };
    const ids = ['fresh-a', 'later', 'old', 'retry', 'fresh-b'];
    expect(countQueue(srs, ids, today, 1)).toEqual({ due: 2, fresh: 1 });
    expect(countQueue(srs, ids, today, -1)).toEqual({ due: 2, fresh: 0 });
    expect(countQueue(srs, ids, '2027-01-01', 10)).toEqual({ due: 3, fresh: 2 });
    expect(countQueue(srs, [], today, 10)).toEqual({ due: 0, fresh: 0 });
  });
  it('shares immutable badge counts without keeping stale profile, track, date or quota values', () => {
    const ids = ['a', 'b', 'c'];
    const secondTrack = ['a', 'd'];
    const srs = { a: review(undefined, 4, today) };
    const first = countQueueForBadge(srs, ids, today, 1);
    expect(first).toEqual(countQueue(srs, ids, today, 1));
    expect(countQueueForBadge(srs, ids, today, 1)).toBe(first);
    expect(Object.isFrozen(first)).toBe(true);
    const other = countQueueForBadge(srs, secondTrack, today, 1);
    expect(other).toEqual(countQueue(srs, secondTrack, today, 1));
    expect(countQueueForBadge(srs, ids, today, 1)).toBe(first);
    expect(countQueueForBadge(srs, ids, '2027-01-01', 1)).toEqual({ due: 1, fresh: 1 });
    expect(countQueueForBadge(srs, ids, today, 0)).toEqual({ due: 0, fresh: 0 });
    const updated = { ...srs, b: review(undefined, 0, today) };
    expect(countQueueForBadge(updated, ids, today, 1)).toEqual({ due: 1, fresh: 1 });
    const reset = {};
    expect(countQueueForBadge(reset, ids, today, 10)).toEqual({ due: 0, fresh: 3 });
  });
});

describe('dynamic recall card identity', () => {
  it('reveals only the current card that was explicitly opened', () => {
    expect(currentRecallCard(['a', 'b'], '', 'a')).toEqual({ id: 'a', shown: true });
    expect(currentRecallCard(['b'], '', 'a')).toEqual({ id: 'b', shown: false });
    expect(currentRecallCard(['a', 'b'], 'a', 'a')).toEqual({ id: 'b', shown: false });
    expect(currentRecallCard(['a'], 'a', null)).toEqual({ id: 'a', shown: false });
    expect(currentRecallCard([], '', 'a')).toEqual({ id: undefined, shown: false });
  });
});


describe('started sessions after synced progress', () => {
  it('keeps the original order and limit, dropping completed cards and over-quota fresh ones', () => {
    const today = '2026-12-28';
    const ids = ['new-first', 'completed', 'retry', 'new-second', 'due'];
    const srs = {
      completed: review(undefined, 4, today),
      retry: review(undefined, 0, today),
      due: review(undefined, 4, '2026-12-27'),
    };
    expect(retainEligibleCards(ids, srs, today, 1)).toEqual(['new-first', 'retry', 'due']);
    expect(retainEligibleCards(ids, srs, today, 0)).toEqual(['retry', 'due']);
    const unchanged = ['retry', 'due', 'new-first'];
    expect(retainEligibleCards(unchanged, srs, today, 1)).toBe(unchanged);
    expect(ids).toEqual(['new-first', 'completed', 'retry', 'new-second', 'due']);
  });
});
