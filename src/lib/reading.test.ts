import { PROFILE_RESET_STORAGE_KEY } from './storageKeys';
import { afterEach, expect, it, vi } from 'vitest';
import { anchors, bookmarks, locate, saveReading } from './reading';

const h = { t: 'h', text: 'Intro' } as const;
const p = { t: 'p', md: 'Texto' } as const;
const mark = anchors([h, p], 's1m1', 0)[1];
afterEach(() => vi.unstubAllGlobals());

it('follows moved blocks and falls back only to a known heading', () => {
  expect(locate(anchors([p, h, p], 's1m1', 0), mark)?.index).toBe(2);
  expect(locate(anchors([h], 's1m1', 0), mark)?.index).toBe(0);
  expect(locate([], mark)).toBeUndefined();
});

it('isolates lessons, tracks and profile resets', () => {
  const values = new Map<string, string>();
  vi.stubGlobal('localStorage', { getItem: (k: string) => values.get(k) ?? null, setItem: values.set.bind(values) });
  saveReading('gcti', mark.lesson, 0, mark);
  saveReading('gcti', 's1m2', 0, { ...mark, lesson: 's1m2' });
  expect(bookmarks('gcti', 0)).toHaveLength(2);
  expect(bookmarks('opo', 0)).toEqual([]);
  expect(bookmarks('gcti', 1)).toEqual([]);
  saveReading('gcti', 's1m2', 0);
  expect(bookmarks('gcti', 0)).toEqual([mark]);
});

it.each(['{', '{}', '[null]', 'null'])('leaves incompatible storage intact (%s)', raw => {
  const setItem = vi.fn();
  vi.stubGlobal('localStorage', { getItem: () => raw, setItem });
  expect(saveReading('opo', mark.lesson, 0, mark)).toBe(false);
  expect(setItem).not.toHaveBeenCalled();
});

it('handles disabled and full storage', () => {
  const fail = () => { throw Error(); };
  for (const getItem of [fail, () => null]) {
    vi.stubGlobal('localStorage', { getItem, setItem: fail });
    expect(saveReading('opo', mark.lesson, 0, mark)).toBe(false);
  }
});

it('protects new bookmarks from a late pagehide or start-over after reset', () => {
  const values = new Map<string, string>();
  vi.stubGlobal('localStorage', { getItem: (k: string) => values.get(k) ?? null, setItem: values.set.bind(values) });
  const next = { ...mark, generation: 2 };
  expect(saveReading('gcti', mark.lesson, 2, next)).toBe(true);
  expect(saveReading('gcti', mark.lesson, 0, mark)).toBe(false);
  expect(saveReading('gcti', mark.lesson, 0)).toBe(false);
  expect(saveReading('gcti', mark.lesson, 2, mark)).toBe(false);
  expect(bookmarks('gcti', 2)).toEqual([next]);
  values.set(PROFILE_RESET_STORAGE_KEY, '3');
  expect(saveReading('opo', mark.lesson, 2, next)).toBe(false);
  expect(bookmarks('gcti', 3)).toEqual([]);
  expect(saveReading('gcti', mark.lesson, 3, {...mark,generation:3})).toBe(true);
});
