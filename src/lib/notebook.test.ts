import { PROFILE_RESET_STORAGE_KEY } from './storageKeys';
import { expect, it, vi, afterEach } from 'vitest';
import { retryNotebook, hasNotebookDraft, isReviewDue, reviewQueue, plannedReview, plannedReviewQueue, matches, projectNotebookRows, notebook, reveal, revealQuestions, recordMistakes, updateMistake } from './notebook';
import type { Question } from './types';

const q: Question = {id:'s1m1q1', prompt:'Pregunta', choices:['Uno','Dos'], answer:1, explain:'Razón', domain:'Analysis'};
afterEach(() => vi.unstubAllGlobals());

it('tracks original indices and distinguishes blanks from recurring mistakes', () => {
  const miss = updateMistake(undefined, q, 0, 0, '2026-01-01');
  const blank = updateMistake(miss, q, -1, 1, '2026-01-01');
  expect(blank).toMatchObject({ chosen:-1, misses:1, blanks:1 });
  expect(updateMistake(blank, q, 0, 2, '2026-01-01')).toMatchObject({ misses:2, chosen:0 });
  expect(matches(blank!, {...q, choices:['Dos','Uno'], answer:0})).toBe(false);
  expect(updateMistake(undefined, q, 1, 0, '2026-01-01')).toBeUndefined();
});

it('does not count answers after seeing the solution or across midnight without 24 hours', () => {
  const day = 86400000;
  const miss = updateMistake(undefined, q, 0, 0, '2026-01-01');
  const now = updateMistake(miss, q, 1, 1000, '2026-01-02');
  expect(now?.schedule.reps).toBe(0);
  const once = updateMistake(now, q, 1, day+1000, '2026-01-03');
  expect(once?.schedule.reps).toBe(1);
  const again = updateMistake(once, q, 1, 2*day+1000, '2026-01-04');
  expect(again?.schedule.reps).toBe(2);
  expect(updateMistake(again, q, 0, 3*day, '2026-01-05')?.schedule.reps).toBe(0);
});

it('bounds storage, separates profiles and does not touch progress', () => {
  const data = new Map<string,string>();
  vi.stubGlobal('localStorage',{getItem:(k:string)=>data.get(k)??null,setItem:data.set.bind(data)});
  expect(recordMistakes('gcti',0,Array.from({length:420},(_,i)=>({q:{...q,id:String(i)},chosen:0})))).toBe(true);
  expect(notebook('gcti',0)).toHaveLength(400);
  expect(notebook('opo',0)).toEqual([]);
  expect(notebook('gcti',1)).toEqual([]);
  expect(data.size).toBe(1);
});

it('does not replace corrupt records', () => {
  const setItem=vi.fn();
  vi.stubGlobal('localStorage',{getItem:()=>'{',setItem});
  expect(recordMistakes('opo',0,[{q,chosen:0}])).toBe(false);
  expect(setItem).not.toHaveBeenCalled();
});

it('a solution shown today invalidates immediate recall even after several days', () => {
  const values = new Map<string,string>();
  vi.stubGlobal('localStorage',{getItem:(k:string)=>values.get(k)??null,setItem:values.set.bind(values)});
  vi.useFakeTimers();
  try {
    vi.setSystemTime(new Date('2026-01-01T10:00:00Z'));
    recordMistakes('gcti',0,[{q,chosen:0}]);
    vi.setSystemTime(new Date('2026-01-05T10:00:00Z'));
    reveal('gcti',0,q.id);
    recordMistakes('gcti',0,[{q,chosen:1}]);
    expect(notebook('gcti',0)?.[0].schedule.reps).toBe(0);
  } finally { vi.useRealTimers(); }
});

it('prioritizes due recall and recurrent errors without reordering history', () => {
  const day = 86400000;
  const miss = updateMistake(undefined, q, 0, 0, '2026-01-01')!;
  const recent = {m:{...miss,attempted:day+1,misses:4}};
  const older = {m:miss};
  const repeated = {m:{...miss,attempted:day,misses:2}};
  const history = [recent,older,repeated];
  expect(reviewQueue(history, 2*day, '2026-01-03')).toEqual([repeated,older,recent]);
  expect(history).toEqual([recent,older,repeated]);
  expect(isReviewDue(recent.m, 2*day, '2026-01-03')).toBe(false);
  expect(isReviewDue({...miss,schedule:{...miss.schedule,reps:2}}, 2*day, '2026-01-03')).toBe(false);
  expect(isReviewDue({...miss,schedule:{...miss.schedule,due:'2026-01-04'}}, 2*day, '2026-01-03')).toBe(false);
});

it('selects only the live promised notebook pool and count without changing review order', () => {
  const day = 86400000;
  const miss = updateMistake(undefined, q, 0, 0, '2026-01-01')!;
  const recent = {m:{...miss,id:'recent',attempted:day+1,misses:4}};
  const older = {m:{...miss,id:'older'}};
  const repeated = {m:{...miss,id:'repeated',attempted:day,misses:2}};
  const solved = {m:{...miss,id:'solved',schedule:{...miss.schedule,reps:2}}};
  const rows = [recent,older,repeated,solved];
  expect(plannedReviewQueue(rows, {mode:'due',limit:1},2*day,'2026-01-03')).toEqual([repeated]);
  expect(plannedReviewQueue(rows, {mode:'due',limit:10},2*day,'2026-01-03')).toEqual([repeated,older]);
  expect(plannedReviewQueue(rows, {mode:'practice',limit:3},2*day,'2026-01-03')).toEqual([recent]);
  expect(plannedReviewQueue([recent], {mode:'due',limit:2},2*day,'2026-01-03')).toEqual([]);
  expect(plannedReviewQueue([older], {mode:'practice',limit:2},2*day,'2026-01-03')).toEqual([]);
  expect(rows).toEqual([recent,older,repeated,solved]);
  for (const bad of ['', 'due=1', 'review=due&limit=0', 'review=due&limit=11', 'review=practice&limit=4',
    'review=practice&limit=1.5', 'review=due&limit=2&limit=3', 'review=other&limit=1'])
    expect(plannedReview(new URLSearchParams(bad))).toBeNull();
});

it('rejects stale answers and reveals even before the tab processes a reset event', () => {
  const data = new Map<string,string>();
  vi.stubGlobal('localStorage',{getItem:(k:string)=>data.get(k)??null,setItem:data.set.bind(data)});
  expect(recordMistakes('gcti',2,[{q,chosen:0}])).toBe(true);
  const saved = new Map(data);
  expect(recordMistakes('gcti',1,[{q,chosen:-1}])).toBe(false);
  expect(reveal('gcti',1,q.id)).toBe(false);
  expect(data).toEqual(saved);
  data.set(PROFILE_RESET_STORAGE_KEY,'3');
  expect(recordMistakes('opo',2,[{q,chosen:0}])).toBe(false);
  expect(notebook('gcti',3)).toEqual([]);
  expect(recordMistakes('gcti',3,[{q,chosen:-1}])).toBe(true);
  expect(notebook('gcti',3)?.[0]).toMatchObject({blanks:1,misses:0});
});

function quota() {
  const values = new Map<string,string>();
  let full = false;
  vi.stubGlobal('localStorage', {
    getItem: (key:string) => values.get(key) ?? null,
    setItem(key:string, value:string) {
      if (full) throw new DOMException('Full', 'QuotaExceededError');
      values.set(key, value);
    },
  });
  return {values, fill: () => { full = true; }, restore: () => { full = false; }};
}

it('does not consolidate a just-revealed solution if the reveal failed to persist', () => {
  const disk = quota();
  vi.useFakeTimers();
  try {
    vi.setSystemTime(new Date('2026-01-01T10:00:00Z'));
    recordMistakes('opo',0,[{q,chosen:0}]);
    vi.setSystemTime(new Date('2026-01-03T10:00:00Z'));
    recordMistakes('opo',0,[{q,chosen:1}]);
    const prior = new Map(disk.values);
    vi.setSystemTime(new Date('2026-01-06T10:00:00Z'));
    disk.fill();
    expect(reveal('opo',0,q.id)).toBe(false);
    expect(disk.values).toEqual(prior);
    expect(hasNotebookDraft('opo',0)).toBe(true);
    expect(isReviewDue(notebook('opo',0)![0],Date.now(),'2026-01-06')).toBe(false);
    expect(retryNotebook('opo',0)).toBe(false);
    disk.restore();
    expect(recordMistakes('opo',0,[{q,chosen:1}])).toBe(true);
    expect(hasNotebookDraft('opo',0)).toBe(false);
    expect(notebook('opo',0)?.[0]).toMatchObject({immediate:true,schedule:{reps:1}});
    vi.setSystemTime(new Date('2026-01-07T10:00:00Z'));
    recordMistakes('opo',0,[{q,chosen:1}]);
    expect(notebook('opo',0)?.[0]).toMatchObject({immediate:false,schedule:{reps:2}});
  } finally { vi.useRealTimers(); }
});

it('retries the bounded draft once without replaying mistakes or changing another track', () => {
  const disk = quota();
  disk.fill();
  expect(recordMistakes('secplus',0,[{q,chosen:0},{q,chosen:-1}])).toBe(false);
  expect(notebook('secplus',0)?.[0]).toMatchObject({misses:1,blanks:1,chosen:-1});
  expect(notebook('opo',0)).toEqual([]);
  expect(disk.values.size).toBe(0);
  disk.restore();
  expect(retryNotebook('secplus',0)).toBe(true);
  expect(retryNotebook('secplus',0)).toBe(false);
  expect(notebook('secplus',0)?.[0]).toMatchObject({misses:1,blanks:1});
  expect(disk.values.size).toBe(1);
});

it('protects another tab and discards a draft across a profile reset', () => {
  const disk = quota();
  disk.fill();
  recordMistakes('gcti',0,[{q,chosen:0}]);
  const remote = JSON.stringify({generation:0,rows:[]});
  disk.values.set('alertopolis-errors-v1-gcti',remote);
  disk.restore();
  expect(retryNotebook('gcti',0)).toBe(false);
  expect(recordMistakes('gcti',0,[{q,chosen:-1}])).toBe(false);
  expect(disk.values.get('alertopolis-errors-v1-gcti')).toBe(remote);
  disk.values.set(PROFILE_RESET_STORAGE_KEY,'1');
  expect(retryNotebook('gcti',0)).toBe(false);
  expect(notebook('gcti',1)).toEqual([]);
  expect(hasNotebookDraft('gcti',0)).toBe(false);
});

it('postpones only matching visible solutions without regrading or backdating', () => {
  const values = new Map<string,string>();
  const setItem = vi.fn((k:string,v:string) => values.set(k,v));
  vi.stubGlobal('localStorage',{getItem:(k:string)=>values.get(k)??null,setItem});
  const other = {...q, id:'s1m1q2'};
  vi.useFakeTimers();
  try {
    vi.setSystemTime(new Date('2026-03-01T10:00:00Z'));
    recordMistakes('secplus',0,[{q,chosen:0},{q:other,chosen:-1}]);
    const [first, second] = notebook('secplus',0)!;
    vi.setSystemTime(new Date('2026-03-05T10:00:00Z'));
    revealQuestions('secplus',0,[{...q,answer:0}]);
    expect(setItem).toHaveBeenCalledTimes(1);
    revealQuestions('secplus',0,[q]);
    const now = Date.now();
    const seen = {...first,attempted:now};
    expect(notebook('secplus',0)).toEqual([seen,second]);
    expect(updateMistake(seen,q,1,now+86400000-1,'2026-03-06')?.immediate).toBe(true);
    expect(updateMistake(seen,q,1,now+86400000,'2026-03-06')?.schedule.reps).toBe(1);
    vi.setSystemTime(now-60000);
    revealQuestions('secplus',0,[q]);
    expect(setItem).toHaveBeenCalledTimes(2);
    expect(notebook('secplus',0)).toEqual([seen,second]);
  } finally { vi.useRealTimers(); }
});

it('uses the time and local date of the confirmed answer for delayed exam credit', () => {
  const start = Date.UTC(2026, 3, 5, 23, 45);
  const end = start + 30 * 60000;
  const day = 86400000;
  const confirmed = { time: start, day: '2026-04-05' };
  const miss = updateMistake(undefined, q, 0, start - day + 1, '2026-04-04')!;
  const early = updateMistake(miss, q, 1, end, '2026-04-06', confirmed)!;
  expect(early).toEqual({ ...miss, attempted: end, immediate: true });
  const due = { ...miss, attempted: start - day };
  const onTime = updateMistake(due, q, 1, end, '2026-04-06', confirmed)!;
  expect(onTime.schedule.reps).toBe(1);
  expect(onTime.attempted).toBe(end);
  const tomorrow = { ...due, schedule: { ...due.schedule, due: '2026-04-06' } };
  expect(updateMistake(tomorrow, q, 1, end, '2026-04-06', confirmed)?.immediate).toBe(true);
});

it('keeps exam confirmation times out of storage and preserves omissions and errors', () => {
  const values = new Map<string,string>();
  vi.stubGlobal('localStorage', { getItem:(k:string)=>values.get(k)??null, setItem:values.set.bind(values) });
  const other = { ...q, id: 's1m1q2' };
  const confirmed = { time: Date.now() - 60000, day: '2026-04-05' };
  recordMistakes('gcti', 0, [{ q, chosen: 0, confirmed }, { q: other, chosen: -1 }]);
  const rows = notebook('gcti', 0)!;
  expect(rows.find(m=>m.id===q.id)).toMatchObject({ misses: 1, blanks: 0, chosen: 0 });
  expect(rows.find(m=>m.id===other.id)).toMatchObject({ misses: 0, blanks: 1, chosen: -1 });
  expect([...values.values()][0]).not.toContain('confirmed');
});

it('keeps short and large review queues equivalent, including stable ties and original row references', () => {
  const day = 86400000;
  const now = 2 * day;
  const today = '2026-01-03';
  const miss = updateMistake(undefined, q, 0, 0, '2026-01-01')!;
  for (const size of [0, 3, 31, 32, 100, 400]) {
    const rows = Array.from({ length: size }, (_, i) => ({
      index: i,
      m: {
        ...miss,
        misses: i % 4,
        attempted: [0, day, day + 1][i % 3],
        schedule: { ...miss.schedule, reps: i % 3, due: i % 5 === 0 ? '2026-01-04' : today },
      },
    }));
    const history = rows.slice();
    Object.freeze(rows);
    const expected = [...rows].sort(({ m: a }, { m: b }) =>
      Number(isReviewDue(b, now, today)) - Number(isReviewDue(a, now, today)) ||
      Number(b.misses >= 2) - Number(a.misses >= 2) ||
      a.attempted - b.attempted);
    const actual = reviewQueue(rows, now, today);
    expect(actual).toEqual(expected);
    expect(actual.every((row, i) => row === expected[i])).toBe(true);
    expect(rows).toEqual(history);
    expect(actual).not.toBe(rows);
  }
});

it('projects compatible notebook rows from each current list and catalogue, preserving their order and references', () => {
  const first = { ...q, id: 'synthetic-first' };
  const last = { ...q, id: 'synthetic-last' };
  const retired = { ...q, id: 'synthetic-retired' };
  const make = (question: Question) => updateMistake(undefined, question, 0, 0, '2026-01-01')!;
  const a = make(first);
  const b = make(last);
  const stale = { ...a, signature: a.signature + 1 };
  const invalid = { ...a, chosen: first.choices.length };
  const list = Object.freeze([b, make(retired), stale, a, invalid]);
  const firstItem: Readonly<{ q: Question; lesson: string; section: string }> =
    Object.freeze({ q: first, lesson: 'first', section: 'synthetic' });
  const lastItem = Object.freeze({ q: last, lesson: 'last', section: 'synthetic' });
  const questions = new Map([[first.id, firstItem], [last.id, lastItem]]);
  const rows = projectNotebookRows(list, questions);
  expect(rows).toEqual([{ ...lastItem, m: b }, { ...firstItem, m: a }]);
  expect(rows[0].m).toBe(b);
  expect(rows[1].q).toBe(first);
  expect(projectNotebookRows(null, questions)).toEqual([]);
  const changed = { ...a, misses: 9 };
  expect(projectNotebookRows([changed], questions)[0].m).toBe(changed);
  const refreshed = new Map(questions);
  refreshed.set(first.id, { ...firstItem, q: { ...first, prompt: 'Revised synthetic text' } });
  expect(projectNotebookRows(list, refreshed).map(row => row.m)).toEqual([b]);
  expect(projectNotebookRows(list, questions)).toEqual(rows);
});
