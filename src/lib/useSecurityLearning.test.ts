import { afterEach, expect, it, vi } from 'vitest';
import { freshLearning } from './securityLearning';
import { createLearningStore } from './useSecurityLearning';

afterEach(() => vi.unstubAllGlobals());

function setup(raw: string | null = JSON.stringify(freshLearning())) {
    const disk = { raw, full: false, blocked: false,
        getItem() {
            if (this.blocked) throw new Error('blocked');
            return this.raw;
        },
        setItem(_: string, value: string) {
            if (this.full) throw new Error('full');
            this.raw = value;
        },
    };
    vi.stubGlobal('localStorage', disk);
    const store = createLearningStore();
    const update = store.getState().update;
    const select = (choice: string) => update(s => ({ ...s, drafts: { ...s.drafts, q: [choice] } }));
    return { disk, store, select, update };
}

it('keeps unsaved edits across a second change and retries the complete workbook', () => {
    const { disk, store, select, update } = setup(null);
    select('one');
    disk.full = true;
    select('two');
    update(s => ({ ...s, completed: ['lesson'] }));
    expect(store.getState().snapshot.drafts.q).toEqual(['two']);
    expect(store.getState().error).toContain('espacio');
    expect(JSON.parse(disk.raw!).drafts.q).toEqual(['one']);
    disk.full = false;
    update(s => s);
    expect(JSON.parse(disk.raw!)).toMatchObject({ drafts: { q: ['two'] }, completed: ['lesson'] });
    expect(store.getState().error).toBe('');
});

it.each(['', '{', '{"version":2}', '{"version":1,"seen":[]}'])('preserves unreadable initial data (%s)', raw => {
    const { disk, store, select } = setup(raw);
    select('two');
    expect(disk.raw).toBe(raw);
    expect(store.getState().error).toContain('leer');
});

it('does not replace another tab or a cleared workbook on retry', () => {
    for (const raw of [null, JSON.stringify({...freshLearning(), completed: ['other']})]) {
        const { disk, store, select, update } = setup();
        disk.full = true;
        select('two');
        disk.raw = raw;
        store.getState().refresh();
        disk.full = false;
        update(s => s);
        expect(disk.raw).toBe(raw);
        expect(store.getState().snapshot.drafts.q).toEqual(['two']);
        expect(store.getState().error).toContain('cambiado');
    }
});

it('accepts a valid change before a pending write and recovers after temporary read failure', () => {
    const { disk, store, select, update } = setup();
    disk.raw = JSON.stringify({...freshLearning(), completed: ['other']});
    store.getState().refresh();
    disk.blocked = true;
    select('three');
    expect(store.getState().error).toContain('leer');
    disk.blocked = false;
    update(s => s);
    expect(JSON.parse(disk.raw!)).toMatchObject({ completed: ['other'], drafts: {q: ['three']} });
});
