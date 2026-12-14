import { afterEach, expect, it, vi } from 'vitest';
import { lastQuestion, rememberQuestion } from './assessmentPosition';
import type { AssessmentForm, LearningAttempt } from './securityLearning';

const form = { id: 'form-A', revision: 'r1', items: [{id:'first'}, {id:'second'}] } as AssessmentForm;
const attempt = { formId: form.id, revision: form.revision, id:'a', deadline: Date.now()+600000 } as LearningAttempt;
function storage(initial: string | null = null) {
    const data = new Map<string,string>();
    vi.stubGlobal('localStorage', {
        getItem: (key:string) => data.get(key) ?? initial,
        setItem: (key:string, value:string) => data.set(key, value),
    });
    return data;
}
afterEach(() => vi.unstubAllGlobals());

it('tracks stable item IDs across reordering and falls back on removal', () => {
    const data = storage();
    expect(rememberQuestion(form, attempt, 1)).toBe(true);
    expect(lastQuestion(form, attempt)).toBe(1);
    expect(lastQuestion({...form,items:[form.items[0],...form.items]}, attempt)).toBe(2);
    expect(lastQuestion({...form,items:[...form.items].reverse()}, attempt)).toBe(0);
    expect(lastQuestion({...form,items:[form.items[0]]}, attempt)).toBe(0);
    expect(rememberQuestion(form, attempt, 0)).toBe(true);
    expect(lastQuestion(form, attempt)).toBe(0);
    expect(data.size).toBe(1);
});

it('isolates forms, attempts, revisions and finished reviews', () => {
    const data = storage();
    rememberQuestion(form, attempt, 1);
    for (const change of [{id:'b'},{revision:'r2'},{finishedAt:1},{deadline:1}]) {
        expect(lastQuestion(form, {...attempt,...change})).toBe(0);
    }
    const other = {...form,id:'form-B'};
    rememberQuestion(other,{...attempt,formId:other.id},0);
    expect(rememberQuestion(form,{...attempt,finishedAt:1},0)).toBe(false);
    expect(lastQuestion(form,attempt)).toBe(1);
    expect(data.size).toBe(2);
});

it.each(['{','{"version":2}','x'.repeat(1025)])('keeps an incompatible position untouched', raw => {
    const data = storage(raw);
    expect(lastQuestion(form,attempt)).toBe(0);
    expect(rememberQuestion(form,attempt,1)).toBe(false);
    expect(data.size).toBe(0);
});

it('lets the learner navigate when browser storage is blocked', () => {
    vi.stubGlobal('localStorage', { getItem: () => { throw new Error('blocked'); } });
    expect(lastQuestion(form,attempt)).toBe(0);
    expect(rememberQuestion(form,attempt,1)).toBe(false);
});
