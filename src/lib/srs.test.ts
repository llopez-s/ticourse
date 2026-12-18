import { describe, expect, it } from 'vitest';
import { buildQueue, countQueue, review, reviewHint } from './srs';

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
});
