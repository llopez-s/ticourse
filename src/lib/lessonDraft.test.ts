import { afterEach, expect, it, vi } from 'vitest';
import { lessonDraft, type QuizStep } from './lessonDraft';
import type { Question } from './types';

const q: Question = {id:'s1m1q1', prompt:'Pregunta', choices:['Uno','Dos'], answer:1, explain:'Razón', domain:'Analysis'};
const step: QuizStep = {idx:0, chosen:1, conf:'high', submitted:true, review:[{q,chosen:1,ok:true}],combo:1};
const open = () => lessonDraft('s1m1', 0, [q]);

function setup(raw: string | null = null) {
  const storage = {
    getItem: () => raw,
    setItem: (_: string, value: string) => { raw = value; },
    removeItem: () => { raw = null; },
  };
  vi.stubGlobal('sessionStorage', storage);
  return storage;
}
afterEach(() => vi.unstubAllGlobals());

it('reconstructs grading from original choices, never a saved score', () => {
  setup();
  const draft = open();
  expect(draft.save('seed', {...step, combo:4, review:[{q,chosen:1,ok:false}]})).toBe(true);
  expect(open().initial).toEqual({seed:'seed',step});
  expect(lessonDraft('s1m1',1,[q]).initial).toBeUndefined();
  expect(lessonDraft('s1m1',0,[{...q,choices:['Dos','Uno']}]).initial).toBeUndefined();
  expect(draft.save()).toBe(true);
  expect(open().initial).toBeUndefined();
});

it.each(['{','{"v":2}','x'.repeat(4097)])('protects unreadable drafts %#', raw => {
  const storage = setup(raw);
  expect(open().save('seed',step)).toBe(false);
  expect(storage.getItem()).toBe(raw);
});

it('rejects mismatched confirmation and out-of-range choices', () => {
  setup();
  const draft = open();
  for (const chosen of [0,2,null]) {
    draft.save('seed',{...step, chosen});
    expect(open().blocked).toBe(true);
  }
});

it('clears only its own stale selection if confirmation exceeds quota', () => {
  const storage = setup();
  const draft = open();
  draft.save('seed',{...step,submitted:false,review:[]});
  storage.setItem = () => { throw Error(); };
  expect(draft.save('seed',step)).toBe(false);
  expect(storage.getItem()).toBeNull();
  setup('changed');
  expect(draft.save()).toBe(false);
  expect(sessionStorage.getItem('key')).toBe('changed');
});

it('remains usable without storage', () => {
  vi.stubGlobal('sessionStorage', undefined);
  expect(open().blocked).toBe(true);
  expect(open().save()).toBe(false);
});
