import { afterEach, expect, it, vi } from 'vitest';
import { emptySnapshot, pull, push } from './sync';
import { useStore } from './store';
import { useSyncStore } from './syncStore';
import { syncNow } from './useSync';
import type { ProgressSnapshot } from './types';

vi.mock('./sync', async (importOriginal) => ({
  ...await importOriginal<typeof import('./sync')>(),
  SYNC_URL: 'https://example.test',
  hashCode: async (code: string) => code,
  pull: vi.fn(),
  push: vi.fn(),
}));

afterEach(() => {
  useSyncStore.getState().disconnect();
  useStore.setState(emptySnapshot());
  vi.resetAllMocks();
});

it('keeps a confirmed local reset when a previous pull finishes later', async () => {
  let release!: (remote: ProgressSnapshot) => void;
  vi.mocked(pull).mockReturnValue(new Promise((resolve) => { release = resolve; }));
  useSyncStore.getState().setCode('old');
  const pending = syncNow();
  await vi.waitFor(() => expect(pull).toHaveBeenCalled());
  useStore.getState().resetAll();
  const xp = useStore.getState().xp;
  release({ ...emptySnapshot(), xp: xp + 50 });
  await pending;
  expect(useStore.getState().xp).toBe(xp);
  expect(useSyncStore.getState().code).toBe('');
  expect(useSyncStore.getState().status).toBe('off');
  expect(push).not.toHaveBeenCalled();
});

it('shares the pull when manual and background sync overlap', async () => {
  vi.mocked(pull).mockResolvedValue(null);
  useSyncStore.getState().setCode('shared');
  await Promise.all([syncNow(), syncNow(true)]);
  expect(pull).toHaveBeenCalledTimes(1);
  expect(push).toHaveBeenCalledTimes(1);
  expect(useSyncStore.getState().status).toBe('ok');
});

it('does not alternate writes just because a second device studies ACTIC', async () => {
  const local = { ...emptySnapshot(), track: 'actic' as const };
  useStore.setState(local);
  useSyncStore.getState().setCode('different-tracks');
  vi.mocked(pull).mockResolvedValue({ ...local, track: 'opo' });
  await syncNow();
  expect(push).not.toHaveBeenCalled();
  expect(useStore.getState().track).toBe('actic');
  useStore.setState({ lessons: { ac1m1: true } });
  await syncNow();
  expect(push).toHaveBeenCalledTimes(1);
  expect(vi.mocked(push).mock.calls[0][1].lessons.ac1m1).toBe(true);
});

it('does not merge or push a stale in-memory session after a local profile conflict', async () => {
  const values = new Map<string, string>();
  vi.stubGlobal('localStorage', {
    getItem: (key: string) => values.get(key) ?? null,
    setItem: (key: string, value: string) => { values.set(key, value); },
    removeItem: (key: string) => { values.delete(key); },
  });
  try {
    await useStore.persist.rehydrate();
    useStore.setState({ ...emptySnapshot(), xp: 10 });
    let release!: (remote: ProgressSnapshot) => void;
    vi.mocked(pull).mockReturnValue(new Promise(resolve => { release = resolve; }));
    useSyncStore.getState().setCode('conflict');
    const pending = syncNow();
    await vi.waitFor(() => expect(pull).toHaveBeenCalled());
    const key = 'intelforge-v1';
    const newer = JSON.parse(values.get(key)!);
    newer.state.xp = 100;
    values.set(key, JSON.stringify(newer));
    useStore.setState({ xp: 20 });
    release({ ...emptySnapshot(), xp: 80 });
    await pending;
    expect(useStore.getState().xp).toBe(20);
    expect(JSON.parse(values.get(key)!).state.xp).toBe(100);
    expect(push).not.toHaveBeenCalled();
    await syncNow();
    expect(pull).toHaveBeenCalledTimes(1);
    expect(useSyncStore.getState().status).toBe('error');
  } finally {
    vi.unstubAllGlobals();
    await useStore.persist.rehydrate();
  }
});
