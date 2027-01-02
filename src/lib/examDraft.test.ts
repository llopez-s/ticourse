import { describe, expect, it } from 'vitest';
import {
  EXAM_DRAFT_PREFIX, checkExamDraft, claimExamDraft, clearExamDraft, confirmExamDiscard, discardExamDraft, finishExamDraft, ownsExamDraft, readExamDraft,
  saveExamDraft, type ExamDraft,
} from './examDraft';
import { signature } from './notebook';
import type { Question } from './types';

function memory() {
  const data = new Map<string, string>();
  const store = {
    data,
    limit: Infinity,
    getItem: (k: string) => data.get(k) ?? null,
    setItem: (k: string, v: string) => {
      if (v.length > store.limit) throw new DOMException('full', 'QuotaExceededError');
      data.set(k, v);
    },
    removeItem: (k: string) => void data.delete(k),
  };
  return store;
}

const question = (i: number): Question => ({
  id: `op1m1q${i}`, prompt: `¿Pregunta ${i}?`, choices: ['uno', 'dos', 'tres', 'cuatro'], answer: i % 4,
  explain: 'Porque sí.', domain: 'Redes de comunicaciones',
});
const QUESTIONS = [1, 2, 3, 4, 5].map(question);

const draft = (over: Partial<ExamDraft> = {}): ExamDraft => ({
  v: 1, track: 'opo', generation: 0, n: 5, minutes: 10, seed: 'exam-0-1000', started: 1000, deadline: 601_000,
  revision: QUESTIONS.map(q => [q.id, signature(q)]), answers: [], chosen: null, conf: 'med', tab: 'tab-a', ...over,
});

describe('exam draft', () => {
  it('stores a new attempt and reads it back without the in-memory flag', () => {
    const store = memory();
    expect(readExamDraft('opo', store)).toEqual({ status: 'none' });
    expect(saveExamDraft(draft({ fresh: true }), store)).toBe('saved');
    const read = readExamDraft('opo', store);
    expect(read).toEqual({ status: 'ok', draft: draft() });
    expect(store.data.get(EXAM_DRAFT_PREFIX + 'opo')).not.toContain('fresh');
  });

  it('never stores whether an answer is right', () => {
    const store = memory();
    saveExamDraft(draft({ fresh: true, answers: [{ chosen: 1, time: 2000, day: '2026-12-14' }] }), store);
    const raw = store.data.get(EXAM_DRAFT_PREFIX + 'opo')!;
    expect(raw).not.toMatch(/"ok"|"answer"|explain|Porque/);
  });

  it('keeps the absolute deadline, so a reload cannot restart the clock', () => {
    const store = memory();
    saveExamDraft(draft({ fresh: true }), store);
    saveExamDraft(draft({ answers: [{ chosen: 0, time: 5000, day: '2026-12-14' }] }), store);
    const read = readExamDraft('opo', store);
    expect(read.status === 'ok' && read.draft.deadline).toBe(601_000);
    const check = checkExamDraft((read as { draft: ExamDraft }).draft, QUESTIONS, 0, 300_000);
    expect(check.state).toBe('resumable');
  });

  it('rebuilds confirmed answers, blanks and the moment of each confirmation', () => {
    const d = draft({ answers: [{ chosen: 1, time: 2000, day: '2026-12-14' }, { chosen: -1 }, { chosen: 0, time: 4000, day: '2026-12-14' }], chosen: 2 });
    const check = checkExamDraft(d, QUESTIONS, 0, 5000);
    expect(check.state).toBe('resumable');
    if (check.state !== 'resumable') return;
    expect(check.review.map(r => [r.q.id, r.chosen, r.ok])).toEqual([
      ['op1m1q1', 1, true], ['op1m1q2', -1, false], ['op1m1q3', 0, false],
    ]);
    expect(check.review[0].confirmed).toEqual({ time: 2000, day: '2026-12-14' });
    expect(check.review[1].confirmed).toBeUndefined();
  });

  it('reports an attempt whose time ran out while the learner was away', () => {
    const d = draft({ answers: [{ chosen: 1, time: 2000, day: '2026-12-14' }] });
    expect(checkExamDraft(d, QUESTIONS, 0, 601_000).state).toBe('expired');
    expect(checkExamDraft(d, QUESTIONS, 0, 600_999).state).toBe('resumable');
  });

  it('grades instead of reopening when every question was already answered', () => {
    const d = draft({ answers: QUESTIONS.map(() => ({ chosen: 0, time: 2000, day: '2026-12-14' })) });
    expect(checkExamDraft(d, QUESTIONS, 0, 3000).state).toBe('expired');
  });

  it('refuses to continue when an update changed a question, its key or the selection', () => {
    const reworded = QUESTIONS.map((q, i) => i === 2 ? { ...q, choices: ['uno', 'dos', 'tres', 'otra'] } : q);
    expect(checkExamDraft(draft(), reworded, 0, 2000).state).toBe('changed');
    const rekeyed = QUESTIONS.map((q, i) => i === 0 ? { ...q, answer: 3 } : q);
    expect(checkExamDraft(draft(), rekeyed, 0, 2000).state).toBe('changed');
    expect(checkExamDraft(draft(), QUESTIONS.slice(0, 4), 0, 2000).state).toBe('changed');
    expect(checkExamDraft(draft(), [...QUESTIONS].reverse(), 0, 2000).state).toBe('changed');
    expect(checkExamDraft(draft({ chosen: 7 }), QUESTIONS, 0, 2000).state).toBe('changed');
  });

  it('accepts a change that only rewrites an explanation', () => {
    const explained = QUESTIONS.map(q => ({ ...q, explain: 'Otra redacción.', choiceExplanations: ['a', 'b', 'c', 'd'] }));
    expect(checkExamDraft(draft(), explained, 0, 2000).state).toBe('resumable');
  });

  it('drops an attempt that started before a profile reset', () => {
    expect(checkExamDraft(draft(), QUESTIONS, 1, 2000).state).toBe('stale');
  });

  it('leaves damaged or newer data in place instead of treating it as empty', () => {
    const store = memory();
    for (const raw of ['{', '{"v":2}', JSON.stringify({ ...draft(), track: 'gcti' }), JSON.stringify({ ...draft(), deadline: 5 }),
      JSON.stringify({ ...draft(), answers: [{ chosen: -2 }] }), 'x'.repeat(30_000)]) {
      store.data.set(EXAM_DRAFT_PREFIX + 'opo', raw);
      expect(readExamDraft('opo', store), raw.slice(0, 20)).toEqual({ status: 'unreadable', raw });
      expect(saveExamDraft(draft({ fresh: true }), store)).toBe('taken');
      expect(store.data.get(EXAM_DRAFT_PREFIX + 'opo')).toBe(raw);
    }
  });

  it('lets only one tab continue and grade the attempt', () => {
    const store = memory();
    saveExamDraft(draft({ fresh: true }), store);
    // a second tab resumes it
    const taken = claimExamDraft('opo', 'tab-b', draft(), store)!;
    expect(taken.tab).toBe('tab-b');
    expect(ownsExamDraft('opo', taken.seed, 'tab-b', store)).toBe(true);
    // the first tab can no longer write or grade
    expect(saveExamDraft(draft({ answers: [{ chosen: 0, time: 3000, day: '2026-12-14' }] }), store)).toBe('taken');
    expect(ownsExamDraft('opo', 'exam-0-1000', 'tab-a', store)).toBe(false);
    // the second tab finishes: the record disappears and nobody can grade it again
    expect(saveExamDraft({ ...taken, answers: [{ chosen: 1, time: 4000, day: '2026-12-14' }] }, store)).toBe('saved');
    expect(clearExamDraft('opo', store)).toBe(true);
    expect(ownsExamDraft('opo', taken.seed, 'tab-b', store)).toBe(false);
    expect(saveExamDraft({ ...taken, answers: [] }, store)).toBe('taken');
    expect(readExamDraft('opo', store)).toEqual({ status: 'none' });
  });

  it('invalidates an explicit discard after a cross-tab change even when local storage still shows the old bytes', () => {
    const store = memory();
    saveExamDraft(draft({ fresh: true }), store);
    const expected = readExamDraft('opo', store);
    const once = { expected, generation: 0, storageRevision: 4 };
    const raw = store.data.get(EXAM_DRAFT_PREFIX + 'opo');
    expect(confirmExamDiscard('opo', once, 0, 5, store)).toBe('changed');
    expect(confirmExamDiscard('opo', once, 1, 4, store)).toBe('changed');
    expect(store.data.get(EXAM_DRAFT_PREFIX + 'opo')).toBe(raw);
    // The exact re-read still protects a newer row if the storage event has
    // not arrived yet, and a fresh unchanged intent still clears normally.
    saveExamDraft(draft({ answers: [{ chosen: 2, time: 2000, day: '2026-01-15' }] }), store);
    expect(confirmExamDiscard('opo', once, 0, 4, store)).toBe('changed');
    const fresh = { expected: readExamDraft('opo', store), generation: 0, storageRevision: 5 };
    expect(confirmExamDiscard('opo', fresh, 0, 5, store)).toBe('cleared');
    expect(readExamDraft('opo', store)).toEqual({ status: 'none' });
  });

  it('refuses to claim a rendered snapshot after confirmation or replacement in another tab', () => {
    const store = memory();
    saveExamDraft(draft({ fresh: true }), store);
    const displayed = draft();
    for (const later of [
      draft({ answers: [{ chosen: 2, time: 3000, day: '2026-12-27' }] }),
      draft({ chosen: 1 }),
      draft({ conf: 'high' }),
      draft({ tab: 'tab-b' }),
      draft({ seed: 'exam-1-9000', tab: 'tab-b', started: 9000, deadline: 609_000 }),
    ]) {
      store.data.set(EXAM_DRAFT_PREFIX + 'opo', JSON.stringify(later));
      const before = store.data.get(EXAM_DRAFT_PREFIX + 'opo');
      expect(claimExamDraft('opo', 'tab-c', displayed, store)).toBeNull();
      expect(store.data.get(EXAM_DRAFT_PREFIX + 'opo')).toBe(before);
      const refreshed = claimExamDraft('opo', 'tab-c', later, store)!;
      expect(refreshed).toEqual({ ...later, tab: 'tab-c' });
    }
  });

  it('never overwrites the last good attempt if reading fails but writing still works', () => {
    const store = memory();
    saveExamDraft(draft({ fresh: true, answers: [{ chosen: 1 }] }), store);
    const before = store.data.get(EXAM_DRAFT_PREFIX + 'opo');
    let writes = 0;
    const partial = {
      ...store,
      getItem: () => { throw new Error('read unavailable'); },
      setItem: (key: string, value: string) => { writes++; store.setItem(key, value); },
    };
    expect(saveExamDraft(draft({ fresh: true, seed: 'exam-new' }), partial)).toBe('failed');
    expect(writes).toBe(0);
    expect(store.data.get(EXAM_DRAFT_PREFIX + 'opo')).toBe(before);
  });

  it('does not let a stale tab overwrite a newer attempt of the same track', () => {
    const store = memory();
    saveExamDraft(draft({ fresh: true, seed: 'exam-1-9000', tab: 'tab-b' }), store);
    expect(saveExamDraft(draft({ answers: [{ chosen: 0 }] }), store)).toBe('taken');
    expect((readExamDraft('opo', store) as { draft: ExamDraft }).draft.seed).toBe('exam-1-9000');
  });

  it('keeps tracks apart', () => {
    const store = memory();
    saveExamDraft(draft({ fresh: true }), store);
    expect(readExamDraft('gcti', store)).toEqual({ status: 'none' });
    clearExamDraft('gcti', store);
    expect(readExamDraft('opo', store).status).toBe('ok');
  });

  it('reports full or missing storage and keeps the last good copy', () => {
    const store = memory();
    expect(saveExamDraft(draft({ fresh: true }), store)).toBe('saved');
    const before = store.data.get(EXAM_DRAFT_PREFIX + 'opo')!;
    store.limit = before.length + 5;
    expect(saveExamDraft(draft({ answers: [{ chosen: 0, time: 3000, day: '2026-12-14' }] }), store)).toBe('failed');
    expect(store.data.get(EXAM_DRAFT_PREFIX + 'opo')).toBe(before);
    expect(saveExamDraft(draft({ fresh: true }), null)).toBe('failed');
    expect(readExamDraft('opo', null)).toEqual({ status: 'unavailable' });
    const broken = { getItem: () => { throw new Error('denied'); }, setItem: () => {}, removeItem: () => {} };
    expect(readExamDraft('opo', broken)).toEqual({ status: 'unavailable' });
  });

  it('does not claim a grade when removing the stored draft fails', () => {
    const store = memory();
    saveExamDraft(draft({ fresh: true }), store);
    const raw = store.data.get(EXAM_DRAFT_PREFIX + 'opo');
    const failing = { ...store, removeItem: () => { throw new Error('removal unavailable'); } };
    expect(finishExamDraft('opo', 'exam-0-1000', 'tab-a', failing)).toBe('failed');
    expect(store.data.get(EXAM_DRAFT_PREFIX + 'opo')).toBe(raw);
    expect(finishExamDraft('opo', 'exam-0-1000', 'tab-b', store)).toBe('changed');
    expect(finishExamDraft('opo', 'exam-0-1000', 'tab-a', store)).toBe('cleared');
    expect(finishExamDraft('opo', 'exam-0-1000', 'tab-a', store)).toBe('changed');
  });

  it('does not discard a replacement or newer confirmed answers after the dialog', () => {
    const store = memory();
    saveExamDraft(draft({ fresh: true }), store);
    const displayed = readExamDraft('opo', store);
    for (const later of [draft({ answers: [{ chosen: 2 }] }), draft({ seed: 'new-attempt', tab: 'tab-b' })]) {
      const raw = JSON.stringify(later);
      store.data.set(EXAM_DRAFT_PREFIX + 'opo', raw);
      expect(discardExamDraft('opo', displayed, store)).toBe('changed');
      expect(store.data.get(EXAM_DRAFT_PREFIX + 'opo')).toBe(raw);
    }
    const refreshed = readExamDraft('opo', store);
    expect(discardExamDraft('opo', refreshed, store)).toBe('cleared');
  });

  it('preserves unreadable replacements and reports failed discard', () => {
    const store = memory();
    store.data.set(EXAM_DRAFT_PREFIX + 'opo', 'old damaged copy');
    const displayed = readExamDraft('opo', store);
    store.data.set(EXAM_DRAFT_PREFIX + 'opo', 'new damaged copy');
    expect(discardExamDraft('opo', displayed, store)).toBe('changed');
    const refreshed = readExamDraft('opo', store);
    const failing = { ...store, removeItem: () => { throw new Error('removal unavailable'); } };
    expect(discardExamDraft('opo', refreshed, failing)).toBe('failed');
    expect(store.data.get(EXAM_DRAFT_PREFIX + 'opo')).toBe('new damaged copy');
    expect(discardExamDraft('opo', refreshed, store)).toBe('cleared');
  });
});
