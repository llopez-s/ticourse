import { afterEach, expect, it, vi } from 'vitest';
import { parseProfile } from './parseProfile';
import { profileStorage, useProfileIssue } from './profileStorage';
import { initialState, PROGRESS_VERSION } from './progressSnapshot';
import { withStartupProfile } from '../startupProfile';

afterEach(() => {
  vi.unstubAllGlobals();
  useProfileIssue.setState(null);
});

const current = { version: PROGRESS_VERSION, state: { ...initialState(), xp: 117 } };

it.each([0,1,2,3,4,undefined])('reads a historical profile with version %s', version => {
  const profile = { version, state: { xp: 37, quizBest: { s1m1: 86 } } };
  expect(parseProfile(JSON.stringify(profile))?.state).toEqual(profile.state);
  expect(parseProfile(JSON.stringify(current))).toEqual(current);
});

it.each(['{broken', 'null', '[]', ...[
  {version: PROGRESS_VERSION + 1,state: current.state},
  {version: '4',state: current.state},
  {version: 4,state: {track:'unknown'}},
  {version: 4,state: {lessons:[]}},
  {version: 4,state: {exams:[null]}},
  {version: 4,state: {unknownField:true}},
  {version: 4,state: {calibration:{}}},
  {version: 4,state: {day:null}},
].map(x => JSON.stringify(x))])('preserves unreadable profile %# during rendering and study', raw => {
  const local = {getItem:()=>raw, setItem:vi.fn(), removeItem:vi.fn()};
  vi.stubGlobal('localStorage',local);
  const storage = profileStorage();
  expect(withStartupProfile(raw,()=> 'unexpected')).toBeUndefined();
  expect(storage.getItem('profile')).toBeNull();
  expect(useProfileIssue.getState()).toBe('unreadable');
  storage.setItem('profile', current);
  storage.removeItem('profile');
  expect(local.setItem).not.toHaveBeenCalled();
  expect(local.removeItem).not.toHaveBeenCalled();
});

it('does not replace a newer incompatible copy written by another tab', () => {
  const local = {getItem:vi.fn().mockReturnValueOnce(null).mockReturnValue('{"state":{},"version":100}'),setItem:vi.fn()};
  vi.stubGlobal('localStorage',local);
  const storage = profileStorage();
  storage.getItem('profile');
  storage.setItem('profile', current);
  expect(local.setItem).not.toHaveBeenCalled();
  expect(useProfileIssue.getState()).toBe('unreadable');
});

it('does not save a blank session over a profile after a failed initial read', () => {
  const local = {getItem:vi.fn().mockImplementationOnce(()=>{throw Error('disabled')}).mockReturnValue(null),setItem:vi.fn()};
  vi.stubGlobal('localStorage',local);
  const storage = profileStorage();
  expect(storage.getItem('profile')).toBeNull();
  storage.setItem('profile',current);
  expect(local.setItem).not.toHaveBeenCalled();
  expect(useProfileIssue.getState()).toBe('unavailable');
});

it('retries the next full snapshot after quota is restored', () => {
  const local = {getItem:()=>null,setItem:vi.fn().mockImplementationOnce(()=>{throw Error('full')})};
  vi.stubGlobal('localStorage',local);
  const storage = profileStorage();
  storage.getItem('profile');
  storage.setItem('profile',current);
  expect(useProfileIssue.getState()).toBe('unsaved');
  const next = {...current,state:{...current.state,xp:125}};
  storage.setItem('profile',next);
  expect(local.setItem).toHaveBeenLastCalledWith('profile',JSON.stringify(next));
  expect(useProfileIssue.getState()).toBeNull();
});

it('protects another tab’s valid progress and refuses a destructive reset or removal', () => {
  let raw: string | null = JSON.stringify(current);
  const local = {
    getItem: () => raw,
    setItem: vi.fn((_key: string, value: string) => { raw = value; }),
    removeItem: vi.fn(() => { raw = null; }),
  };
  vi.stubGlobal('localStorage', local);
  const a = profileStorage(), b = profileStorage();
  a.getItem('profile');
  b.getItem('profile');
  const first = { ...current, state: { ...current.state, xp: 167, lessons: { op1m1: true } } };
  const second = { ...current, state: { ...current.state, xp: 167, lessons: { op1m2: true } } };
  a.setItem('profile', first);
  b.setItem('profile', second);
  expect(raw).toBe(JSON.stringify(first));
  expect(useProfileIssue.getState()).toBe('conflict');
  expect(b.commitReset('profile', { ...current, state: initialState() })).toBe(false);
  b.removeItem('profile');
  expect(local.removeItem).not.toHaveBeenCalled();
  expect(raw).toBe(JSON.stringify(first));
  // A deliberate reload/rehydrate may adopt the preserved snapshot.
  expect(b.getItem('profile')).toEqual(first);
  expect(useProfileIssue.getState()).toBeNull();
});

it('checks the saved snapshot before a reset even if no earlier write noticed the conflict', () => {
  let raw: string | null = JSON.stringify(current);
  const local = { getItem: () => raw, setItem: vi.fn((_key: string, value: string) => { raw = value; }) };
  vi.stubGlobal('localStorage', local);
  const storage = profileStorage();
  storage.getItem('profile');
  const newer = JSON.stringify({ ...current, state: { ...current.state, xp: 222 } });
  raw = newer;
  expect(storage.commitReset('profile', { ...current, state: initialState() })).toBe(false);
  expect(local.setItem).not.toHaveBeenCalled();
  expect(raw).toBe(newer);
  expect(useProfileIssue.getState()).toBe('conflict');
});

it('does not resurrect a removed profile and accepts an already-identical snapshot', () => {
  let raw: string | null = JSON.stringify(current);
  const local = { getItem: () => raw, setItem: vi.fn((_key: string, value: string) => { raw = value; }) };
  vi.stubGlobal('localStorage', local);
  const storage = profileStorage();
  storage.getItem('profile');
  const newer = { ...current, state: { ...current.state, xp: 222 } };
  raw = JSON.stringify(newer);
  storage.setItem('profile', newer);
  expect(local.setItem).not.toHaveBeenCalled();
  expect(useProfileIssue.getState()).toBeNull();
  raw = null;
  storage.setItem('profile', current);
  expect(raw).toBeNull();
  expect(useProfileIssue.getState()).toBe('conflict');
});

it('commits a deliberate reset only while the base matches', () => {
  let raw: string | null = JSON.stringify(current);
  const local = { getItem: () => raw, setItem: vi.fn((_key: string, value: string) => { raw = value; }) };
  vi.stubGlobal('localStorage', local);
  const storage = profileStorage();
  storage.getItem('profile');
  const reset = { ...current, state: { ...initialState(), resetGeneration: 1 } };
  expect(storage.commitReset('profile', reset)).toBe(true);
  expect(raw).toBe(JSON.stringify(reset));
  expect(storage.isCurrent('profile')).toBe(true);
  storage.setItem('profile', reset);
  expect(local.setItem).toHaveBeenCalledTimes(1);
});

it('distinguishes external unreadable replacement from initial unreadable storage for cloud recovery', () => {
  let raw: string | null = JSON.stringify(current);
  const local = { getItem: () => raw, setItem: vi.fn((_key: string, value: string) => { raw = value; }) };
  vi.stubGlobal('localStorage', local);
  const storage = profileStorage();
  storage.getItem('profile');
  raw = 'external unreadable copy';
  expect(storage.hasConflict('profile')).toBe(true);
  expect(useProfileIssue.getState()).toBe('unreadable');
  raw = JSON.stringify({ ...current, state: { ...current.state, xp: 222 } });
  // An external protected copy stays protected until a deliberate rehydrate.
  expect(storage.hasConflict('profile')).toBe(true);
  storage.setItem('profile', current);
  expect(local.setItem).not.toHaveBeenCalled();
  raw = 'initial unreadable copy';
  const initial = profileStorage();
  expect(initial.getItem('profile')).toBeNull();
  expect(initial.hasConflict('profile')).toBe(false);
});
