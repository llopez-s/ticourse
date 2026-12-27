import { afterEach, describe, it, expect, vi } from 'vitest';
import { missionFor } from '../../data/actic/curriculum';
import { readProfileBackup, saveProfileBackup } from '../profileBackup';
import { initialState, PROGRESS_VERSION } from '../progressSnapshot';
import { PROFILE_STORAGE_KEY, PROFILE_RESET_STORAGE_KEY } from '../storageKeys';
import { readSnapshot, SYNC_SCHEMA } from '../syncSnapshot';
import { mergeProgress } from '../syncMerge';
import { ACTIC_KEY, initialBook, validBook, validClosedBook, type ActicBook, type ExamDraft } from './book';
import {
  blankWork,
  register,
  record,
  independentLink,
  selectVariant,
  setWork,
  withPick,
  type Observation,
} from './progress';
import { readBook, clearBook, updateBook, subscribeBook, exportBook } from './storage';
import { queue, suggest } from './plan';

vi.mock('../store', () => ({ useStore: vi.fn() }));
const day = 86400000;
const observe = (
  code: string,
  source: Observation['source'] = 'diagnosis',
  score = 0,
  helped = false,
): Observation => ({ code, activity: 'prova', source, score, helped });
const fail = (code: string) => register(initialBook(), [observe(code)], day);
const testDraft = (): ExamDraft => ({
  edition: 1,
  form: 'A',
  id: 'a',
  minutes: 100,
  started: day,
  ids: Array.from({ length: 60 }, (_, i) => 'A-' + i),
  saved: {},
  edit: { picks: [], tries: [] },
  validated: [],
  flagged: [],
  cursor: 0,
});
describe('Recomanacions del pla personal', () => {
  it('distingeix dos perfils i permet ometre la diagnosi o canviar la proposta', () => {
    const a = fail('1.3.2'),
      b = fail('4.2.7');
    expect(suggest(a, 10)[0].code).toBe('1.3.2');
    expect(suggest(b, 10)[0].code).toBe('4.2.7');
    expect(suggest(b, 10, 1)[0].code).not.toBe('4.2.7');
    const tasks = suggest(initialBook(), 30);
    expect(tasks).toHaveLength(3);
    expect(tasks[0].to).toContain('pas=guide');
    expect(suggest(a, 5)[0].minutes).toBe(5);
    expect(suggest(register(a, [observe('4.2.7')]), 30).map((t) => t.priority)).toEqual([1, 4, 1]);
  });
  it('l’autoavaluació i el reforç de nivell 2 no acrediten domini ni esborren un error de prova', () => {
    const code = '1.3.2';
    const b = register(initialBook(), [observe(code, 'base', 1, true), observe(code, 'file', 1, true)], day);
    expect(suggest(b, 10)[0].to).toContain('pas=solo');
    expect(record(b, code, 2)?.independent).toBe(0);
    expect(record(b, code)?.independent).toBe(0);
    const c = register(b, [observe(code, 'exam', 0.5), observe(code, 'file', 1, true)], day * 2);
    expect(suggest(c, 10)[0].why).toContain('simulacre');
    expect(validBook(c)).toBe(true);
  });
  it('fixa un cas nou després d’una pista sense avançar de nou en recarregar', () => {
    const code = '1.1.1',
      mission = missionFor(code);
    const a = register(initialBook(), [observe(code + '.1', 'solo', 1, true)], day);
    const b = setWork(a, 'solo-' + code + '-0', { ...blankWork(), checked: true, helped: true });
    expect(independentLink(a, mission, code)).not.toContain('cas=');
    expect(suggest(b, 20)[0].to).toBe(independentLink(b, mission, code));
    expect(independentLink(b, mission, code)).toContain('&cas=1');
    expect(selectVariant(b, code, '5')).toBe(b);
    const next = selectVariant(b, code, '1');
    expect(next.selections['case-' + code]).toEqual([1]);
    expect(selectVariant(next, code, '1')).toBe(next);
    const sheet = withPick(a, 'pilot-2-0', [0, 0, 0, 0, 0, 0, 1]);
    expect(independentLink(sheet, missionFor('1.3'), '1.3.2')).toContain('&cas=1');
  });
  it('programa els repassos a 2, 7 i 21 dies i conserva les vuit observacions més recents', () => {
    const code = '1.1.1',
      a = missionFor(code).aims[0];
    const seen = (b: ActicBook, now: number) => queue(b, now).find((t) => t.code === code);
    let b = initialBook(),
      now = day;
    for (const interval of [2, 7, 21, 21, 21, 21, 21, 21, 21, 21]) {
      b = register(
        b,
        a.outcomes.map((o) => observe(o.key, 'solo', 1)),
        now,
      );
      now += interval * day;
      expect(seen(b, now - 1)).toBeUndefined();
      expect(seen(b, now)?.priority).toBe(2);
    }
    const log = record(b, code + '.1')!;
    expect(log.count).toBe(10);
    expect(log.recent.map((v) => v.attempt)).toEqual([3, 4, 5, 6, 7, 8, 9, 10]);
    expect(validClosedBook(b)).toBe(true);
  });
  it('prioritza la prova en curs i el tancament d’una prova vençuda', () => {
    const b = { ...fail('1.3.2'), active: testDraft() };
    expect(suggest(b, 5, 0, day + 60000)).toMatchObject([{ kind: 'exam-resume', minutes: 99 }]);
    expect(suggest(b, 5, 0, day * 2)[0]).toMatchObject({ to: '/exam', minutes: 0 });
  });
});

function setup() {
  const data = new Map<string, string>();
  const localStorage = {
    getItem: vi.fn((key: string) => data.get(key) ?? null),
    setItem: vi.fn((key: string, value: string) => {
      data.set(key, value);
    }),
    removeItem: (key: string) => {
      data.delete(key);
    },
  };
  vi.stubGlobal('window', { localStorage, addEventListener: vi.fn(), removeEventListener: vi.fn() });
  clearBook(0);
  return localStorage;
}
afterEach(() => vi.unstubAllGlobals());
const change = (val: number) => (b: ActicBook) => withPick(b, 'test', [val]);
const current = () => ({ ...initialState(), resetGeneration: 0 });
const backup = (actic?: unknown) =>
  JSON.stringify({ version: PROGRESS_VERSION, state: { ...current(), track: 'actic' }, actic });
describe('Persistència i còpia', () => {
  it('conserva el darrer estat desat quan falta espai i torna a escriure quan es recupera', () => {
    const disk = setup();
    expect(updateBook(0, change(1))).toBe(true);
    const raw = disk.getItem(ACTIC_KEY);
    disk.setItem.mockImplementationOnce(() => {
      throw Error('quota');
    });
    expect(updateBook(0, change(2))).toBe(true);
    expect(disk.getItem(ACTIC_KEY)).toBe(raw);
    expect(readBook(0).issue).toBe('quota');
    expect(exportBook(0).actic?.selections.test).toEqual([2]);
    expect(updateBook(0, (b) => withPick(b, 'extra', [3]))).toBe(true);
    expect(readBook(0).issue).toBeUndefined();
    expect(JSON.parse(disk.getItem(ACTIC_KEY)!).selections).toEqual({ test: [2], extra: [3] });
  });
  it('evita que un esborrany pendent sobreescrigui una altra pestanya o un perfil reiniciat', () => {
    const disk = setup();
    updateBook(0, change(1));
    disk.setItem(ACTIC_KEY, JSON.stringify({ ...initialBook(), revision: 2 }));
    expect(updateBook(0, change(3))).toBe(false);
    expect(readBook(0).book.revision).toBe(2);
    disk.setItem(ACTIC_KEY, JSON.stringify({ ...initialBook(), revision: 4 }));
    const unsubscribe = subscribeBook(vi.fn());
    expect(readBook(0).book.revision).toBe(4);
    unsubscribe();
    disk.setItem(ACTIC_KEY, JSON.stringify({ ...initialBook(), revision: 5 }));
    expect(exportBook(0).actic?.revision).toBe(5);
    disk.setItem.mockImplementationOnce(() => {
      throw Error('quota');
    });
    updateBook(0, change(9));
    disk.setItem(ACTIC_KEY, JSON.stringify({ ...initialBook(), revision: 7 }));
    expect(updateBook(0, change(8))).toBe(false);
    expect(readBook(0).issue).toBe('conflict');
    expect(JSON.parse(disk.getItem(ACTIC_KEY)!).revision).toBe(7);
    clearBook(0);
    disk.setItem(PROFILE_RESET_STORAGE_KEY, '80');
    expect(updateBook(0, change(11))).toBe(false);
    expect(readBook(80).book).toEqual(initialBook(80));
  });
  it('manté intacte una dada il·legible i admet treball temporal sense accés al navegador', () => {
    const disk = setup();
    disk.setItem(ACTIC_KEY, '?');
    expect(updateBook(0, change(1))).toBe(false);
    expect(readBook(0).issue).toBe('invalid');
    updateBook(0, change(2));
    expect(disk.getItem(ACTIC_KEY)).toBe('?');
    disk.getItem.mockImplementation(() => {
      throw Error('denied');
    });
    expect(readBook(2).issue).toBe('blocked');
    updateBook(2, change(9));
    expect(exportBook(2).actic?.selections.test).toEqual([9]);
  });
  it('admet una còpia anterior, exclou la prova en curs i restaura només en un perfil buit', () => {
    const disk = setup();
    expect(readProfileBackup(backup()).track).toBe('actic');
    updateBook(0, (b) => ({ ...b, active: testDraft(), selections: { test: [1] } }));
    const { actic } = exportBook(0);
    expect(actic).not.toHaveProperty('active');
    expect(() => readProfileBackup(backup(readBook(0).book))).toThrow('format');
    const raw = backup({ ...actic, generation: 92 });
    expect(() => saveProfileBackup(disk, current(), true, raw)).toThrow('not-fresh');
    clearBook(0);
    saveProfileBackup(disk, current(), true, raw);
    expect(JSON.parse(disk.getItem(ACTIC_KEY)!)).toEqual(actic);
    expect(readProfileBackup(disk.getItem(PROFILE_STORAGE_KEY)!).track).toBe('actic');
  });
  it('desfà la primera escriptura si falla la segona en importar', () => {
    const disk = setup();
    const write = disk.setItem.getMockImplementation()!;
    disk.setItem.mockImplementationOnce(write).mockImplementationOnce(() => {
      throw Error('quota');
    });
    expect(() => saveProfileBackup(disk, current(), true, backup(fail('1.1.1')))).toThrow('quota');
    expect(disk.getItem(ACTIC_KEY)).toBeNull();
    expect(disk.getItem(PROFILE_STORAGE_KEY)).toBeNull();
  });
  it('rebutja edicions desconegudes, incoherències i duplicats de resultats', () => {
    const base = fail('1.1.1');
    expect(() => readProfileBackup(backup({ ...base, v: 9 }))).toThrow('format');
    const rec = record(base, '1.1.1')!;
    rec.recent[0].attempt = 4;
    expect(validBook(base)).toBe(false);
    const { validated, flagged, edit, cursor, ...core } = testDraft();
    const result = { ...core, points: 0, end: 'manual', closed: day };
    const test = (...history: unknown[]) => validClosedBook({ ...initialBook(), history });
    expect(test(result)).toBe(true);
    expect(test(result, result)).toBe(false);
    expect(test({ ...result, closed: day - 1 })).toBe(false);
    expect(test({ ...result, form: 'extra', ids: result.ids.map((_, i) => (i === 0 ? 'Y-1' : 'X-' + i)) })).toBe(
      false,
    );
    expect(
      validBook({ ...initialBook(), active: { ...core, validated: [...validated, 0], flagged, edit, cursor } }),
    ).toBe(false);
  });
  it('repeteix la fusió dels camps comuns sense duplicar proves ni introduir la llibreta local', () => {
    const progress = initialState();
    const d = readSnapshot({
      v: SYNC_SCHEMA,
      data: {
        ...progress,
        track: 'actic',
        xp: 85,
        lessons: { ac1m1: true },
        exams: [
          {
            track: 'actic',
            date: new Date(day).toISOString(),
            pct: 72,
            correct: 40,
            total: 60,
            domains: { a1: { n: 12, c: 8 } },
          },
        ],
      },
    });
    const other = { ...progress, lessons: { op3m4: true } };
    const once = mergeProgress(other, d);
    const twice = mergeProgress(once, d);
    expect(twice).toEqual(once);
    expect(twice.exams).toHaveLength(1);
    expect(twice.lessons).toEqual({ ac1m1: true, op3m4: true });
    expect(twice.xp).toBe(85);
    expect(twice.track).toBe(other.track);
    expect(twice).not.toHaveProperty('actic');
  });
});
