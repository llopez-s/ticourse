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
