import { describe, expect, it } from 'vitest';
import { millisecondsUntilNextDay, todayStr } from './util';

describe('local study day rollover', () => {
  it('wakes at the next local midnight, including year boundaries', () => {
    const before = new Date(2026, 11, 31, 23, 59, 59, 900);
    expect(todayStr(before)).toBe('2026-12-31');
    expect(millisecondsUntilNextDay(before)).toBe(100);
    expect(todayStr(new Date(before.getTime() + 100))).toBe('2027-01-01');
  });
  it('uses the next calendar midnight rather than assuming a day lasts 24 hours', () => {
    for (const day of [new Date(2026, 2, 29, 0), new Date(2026, 9, 25, 0)]) {
      const expected = new Date(day.getFullYear(), day.getMonth(), day.getDate() + 1);
      expect(day.getTime() + millisecondsUntilNextDay(day)).toBe(expected.getTime());
    }
  });
});
