import { describe, expect, it, vi } from 'vitest';
import { MAX_BACKUP_BYTES, readProfileBackup, saveProfileBackup } from './profileBackup';
import { initialState, PROGRESS_VERSION } from './progressSnapshot';
import { PROFILE_STORAGE_KEY, PROFILE_RESET_STORAGE_KEY, SYNC_STORAGE_KEY } from './storageKeys';

const initial = () => ({ ...initialState(), resetGeneration: 0 });
const wrap = (state: unknown, version = PROGRESS_VERSION) => JSON.stringify({ version, state });
const copy = wrap({ ...initial(), resetGeneration: 1234, xp: 75, srs: {
  card: { due: '2027-01-21', reps: 2, interval: 3, ease: 2.5, lapses: 0 },
} });

function disk(seed: Record<string, string> = {}) {
  const values = new Map(Object.entries(seed));
  return {
    getItem: (key: string) => values.get(key) ?? null,
    setItem: vi.fn((key: string, value: string) => values.set(key, value)),
  };
}

describe('local profile backup', () => {
  it('round-trips an offline backup without replaying its reset marker', () => {
    const storage = disk();
    saveProfileBackup(storage, initial(), true, copy);
    expect(storage.setItem).toHaveBeenCalledTimes(1);
    const persisted = storage.getItem(PROFILE_STORAGE_KEY)!;
    expect(JSON.parse(persisted).state.resetGeneration).toBe(0);
    expect(readProfileBackup(persisted)).toEqual(readProfileBackup(copy));
  });

  it.each([
    [PROFILE_STORAGE_KEY, 'not-json'], [PROFILE_STORAGE_KEY, copy],
    [PROFILE_RESET_STORAGE_KEY, '1234'], [SYNC_STORAGE_KEY, '{"state":{"code":"abc"}}'],
  ])('does not replace existing browser data for %s', (key, value) => {
    const storage = disk({ [key]: value });
    expect(() => saveProfileBackup(storage, initial(), true, copy)).toThrow('not-fresh');
    expect(storage.setItem).not.toHaveBeenCalled();
    expect(storage.getItem(key)).toBe(value);
  });

  it('preserves both legacy dates and independent timestamped exam attempts', () => {
    const result = { track: 'opo', pct: 80, correct: 24, total: 30, domains: {} };
    const exams = ['2026-09-01', '2026-09-01T10:00:00.000Z', '2026-09-01T11:00:00.000Z'].map(date => ({ ...result, date }));
    const raw = wrap({ ...initial(), exams });
    const storage = disk();
    saveProfileBackup(storage, initial(), true, raw);
    expect(readProfileBackup(storage.getItem(PROFILE_STORAGE_KEY)!).exams).toEqual(exams);
  });

  it('blocks disconnected-but-nonempty memory and active sync even without a disk entry', () => {
    const storage = disk();
    expect(() => saveProfileBackup(storage, { ...initial(), xp: 1 }, true, copy)).toThrow('not-fresh');
    expect(() => saveProfileBackup(storage, initial(), false, copy)).toThrow('not-fresh');
    expect(storage.setItem).not.toHaveBeenCalled();
  });

  it('leaves no new profile behind if local storage rejects the write', () => {
    const storage = disk();
    storage.setItem.mockImplementation(() => { throw new Error('quota'); });
    expect(() => saveProfileBackup(storage, initial(), true, copy)).toThrow('quota');
    expect(storage.getItem(PROFILE_STORAGE_KEY)).toBeNull();
  });

  it.each([
    wrap({ ...initial(), xp: -1 }),
    wrap({ ...initial(), srs: { card: { due: '2027-07-14' } } }),
    wrap({ ...initial(), practical: { case: 'not-a-number' } }),
    wrap({ ...initial(), exams: [{ track: 'gcti', date: 'invalid' }] }),
    wrap({ ...initial(), extra: true }),
    wrap(initial(), PROGRESS_VERSION + 1),
  ])('rejects incompatible or incomplete data without writing it', (raw) => {
    const storage = disk();
    expect(() => saveProfileBackup(storage, initial(), true, raw)).toThrow('format');
    expect(storage.setItem).not.toHaveBeenCalled();
  });

  it('bounds UTF-8 bytes, not just character count', () => {
    expect(() => readProfileBackup('á'.repeat(MAX_BACKUP_BYTES / 2 + 1))).toThrow('size');
  });
});
