import { describe, expect, it } from 'vitest';
import { freshDay, makeProgressSnapshot, projectProgress } from './progressShape';
import { freshDay as legacyFreshDay, initialState } from './progressSnapshot';
import { emptySnapshot } from './syncSnapshot';

const fields = [
  'track', 'xp', 'streak', 'activity', 'lessons', 'quizBest', 'labs', 'bosses',
  'exams', 'srs', 'calibration', 'totals', 'achievements', 'exempt', 'placement',
  'practical', 'supuestos', 'day',
] as const;

describe('shared progress shape', () => {
  it('uses the requested track and day without changing the wire sentinel', () => {
    const local = makeProgressSnapshot('opo', '2026-12-28');
    expect(local.track).toBe('opo');
    expect(local.day).toEqual(freshDay('2026-12-28'));
    expect(legacyFreshDay).toBe(freshDay);
    expect(emptySnapshot()).toEqual(makeProgressSnapshot('gcti', '1970-01-01'));
    const initial = initialState();
    expect(initial).toEqual(makeProgressSnapshot(initial.track, initial.day.date));
  });

  it('allocates fresh nested containers on every default construction', () => {
    const a = makeProgressSnapshot('gcti', '2026-12-28');
    const b = makeProgressSnapshot('gcti', '2026-12-28');
    for (const key of fields) {
      if (typeof a[key] === 'object') expect(a[key]).not.toBe(b[key]);
    }
    for (const key of ['low', 'med', 'high'] as const) {
      expect(a.calibration[key]).not.toBe(b.calibration[key]);
    }
    expect(a.day.questsAwarded).not.toBe(b.day.questsAwarded);
    a.exams.push({ track: 'gcti', date: '2026-12-28', pct: 100, correct: 1, total: 1, domains: {} });
    a.day.questsAwarded.push('q');
    expect(b.exams).toEqual([]);
    expect(b.day.questsAwarded).toEqual([]);
  });

  it('projects only the ordered cloud fields while retaining shallow references', () => {
    const source = {
      ...makeProgressSnapshot('actic', '2026-12-28'),
      resetGeneration: 17,
      xp: 75,
      action: () => undefined,
      transient: 'omit',
    };
    source.srs.card = { due: '2027-01-21', reps: 2, interval: 3, ease: 2.5, lapses: 0 };
    const projected = projectProgress(source);
    expect(Object.keys(projected)).toEqual(fields);
    for (const key of fields) expect(projected[key]).toBe(source[key]);
    expect(projected).not.toHaveProperty('resetGeneration');
    expect(projected).not.toHaveProperty('action');
    expect(projected).not.toHaveProperty('transient');
    const local = { resetGeneration: source.resetGeneration, ...projected };
    expect(Object.keys(local)).toEqual(['resetGeneration', ...fields]);
    expect(JSON.stringify(projected)).toBe(JSON.stringify(Object.fromEntries(
      fields.map(key => [key, source[key]]),
    )));
  });
});
