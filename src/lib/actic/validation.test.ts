import { describe, expect, it, vi } from 'vitest';
import { DISTRICTS, MISSIONS, missionFor } from '../../data/actic/curriculum';
import { initialBook, validBook, type ActicBook } from './book';
import { fraction, truth, single, type Activity } from './assessment';
import {
  checksFor,
  diagnosticAwards,
  fullySolved,
  grantProven,
  itinerary,
  nextExtendedCheck,
  openCheck,
  scopeFor,
  setCredit,
} from './credits';
import { queue } from './plan';
import { register, setWork } from './progress';
import { startTest, submitTest, testStatus } from './validation';

vi.mock('../store', () => ({ useStore: vi.fn() }));

const right = (task: Activity) => ({ picks: task.rows.map((r) => r.correct), tries: [] });
function wrong(task: Activity) {
  // Drop one correct choice, reverse a sequence or pick another option.
  const picks = task.rows.map((r) =>
    task.kind === 'order'
      ? [...r.correct].reverse()
      : [r.options.findIndex((_, i) => !r.correct.includes(i))],
  );
  const answer = { picks, tries: [] };
  expect(fraction(task, answer)).toBeLessThan(1);
  return answer;
}
function close(book: ActicBook, code: string, good: boolean): ActicBook {
  const check = openCheck(book, code)!;
  const answer = good ? right(check.task) : wrong(check.task);
  return setWork(book, check.key, { answer, checked: true, checks: 1, helped: false, solved: good });
}
// Answer the first `hits` questions well and the rest badly, or leave them blank.
function sit(book: ActicBook, id: string, hits: number, blank = false, time = 1000): ActicBook {
  let b = startTest(book, id);
  testStatus(b, id)!.questions.forEach(({ key, task }, i) => {
    if (i >= hits && blank) return;
    const answer = i < hits ? right(task) : wrong(task);
    b = setWork(b, key, { answer, checked: false, checks: 0, helped: false, solved: false });
  });
  return submitTest(b, id, time);
}
const mission = (id: string) => MISSIONS.find((m) => m.id === id)!;
const codes = (id: string) => mission(id).aims.map((a) => a.code);

describe('Segona oportunitat', () => {
  it('ofereix una pregunta diferent després d’un error i cap més després de dos', () => {
    for (const code of MISSIONS.flatMap((m) => m.aims.map((a) => a.code))) {
      const checks = checksFor(code);
      expect(checks.map((c) => c.task.indicator)).toEqual([code, code]);
      expect(checks[0].task.prompt).not.toBe(checks[1].task.prompt);
    }
    const missed = close(initialBook(), '1.1.3', false);
    expect(diagnosticAwards(missed).passed.size).toBe(0);
    expect(openCheck(missed, '1.1.3')?.key).toBe('retry-1.1.3');
    const passed = close(missed, '1.1.3', true);
    expect([...diagnosticAwards(passed).credits]).toEqual(['1.1.3']);
    expect(itinerary(passed).saved).toBe(30);
    expect(validBook(passed)).toBe(true);
    expect(openCheck(close(missed, '1.1.3', false), '1.1.3')).toBeUndefined();
  });
});

describe('Prova per missió', () => {
  it('demana el 80 % d’encerts complets segons el nombre de blocs', () => {
    const minimum: Record<number, number> = { 2: 2, 3: 3, 4: 4, 5: 4, 6: 5 };
    for (const m of MISSIONS) {
      const n = m.aims.length;
      const need = minimum[n];
      const enough = sit(initialBook(), m.id, need);
      const short = sit(initialBook(), m.id, need - 1);
      expect(itinerary(enough).missions[m.id], m.id).toBe(0);
      expect(itinerary(enough).covered.has(m.id)).toBe(true);
      expect(itinerary(enough).credits.size).toBe(n);
      expect(itinerary(short).covered.has(m.id)).toBe(false);
      // A block shown to be mastered still counts, as in the diagnostic.
      expect(itinerary(short).credits.size).toBe(need - 1);
      expect(validBook(enough)).toBe(true);
    }
    expect(MISSIONS.filter((m) => m.aims.length > 4).map((m) => m.code)).toEqual(['1.3', '3.4', '5.1', '5.2']);
  });

  it('compta els blocs ja demostrats sense tornar-los a preguntar', () => {
    let b = close(initialBook(), '1.3.2', true);
    b = close(b, '1.3.3', true);
    const status = testStatus(b, 'ac1m3')!;
    expect(status.state).toBe('ready');
    expect(status.questions.map((q) => q.task.indicator)).toEqual(['1.3.4', '1.3.6', '1.3.7']);
    const done = sit(b, 'ac1m3', 2);
    expect(itinerary(done).covered.has('ac1m3')).toBe(true);
    expect(testStatus(done, 'ac1m3')!.state).toBe('done');
    expect(startTest(done, 'ac1m3')).toBe(done);
  });

  it('no repeteix cap pregunta contestada i es tanca quan ja no es pot arribar al llindar', () => {
    const first = sit(initialBook(), 'ac1m1', 3);
    const again = testStatus(first, 'ac1m1')!;
    expect(again.state).toBe('ready');
    expect(again.questions.map((q) => q.key)).toEqual(['retry-1.1.6']);
    const second = sit(first, 'ac1m1', 0);
    expect(testStatus(second, 'ac1m1')!.state).toBe('locked');
    expect(startTest(second, 'ac1m1')).toBe(second);
    expect(itinerary(sit(first, 'ac1m1', 1)).covered.has('ac1m1')).toBe(true);
  });

  it('una resposta en blanc compta com a error però no gasta la pregunta', () => {
    const b = sit(initialBook(), 'ac1m1', 3, true);
    expect(itinerary(b).covered.has('ac1m1')).toBe(false);
    expect(b.work['extra-1.1.6']?.checked).toBeFalsy();
    expect(openCheck(b, '1.1.6')?.key).toBe('extra-1.1.6');
    const empty = startTest(initialBook(), 'ac1m1');
    expect(submitTest(empty, 'ac1m1', 5)).toBe(empty);
  });

  it('conserva els esborranys i les preguntes en reprendre', () => {
    let b = startTest(initialBook(), 'ac1m1');
    const [q] = testStatus(b, 'ac1m1')!.questions;
    b = setWork(b, q.key, { answer: right(q.task), checked: false, checks: 0, helped: false, solved: false });
    b = JSON.parse(JSON.stringify(b));
    expect(validBook(b)).toBe(true);
    const status = testStatus(b, 'ac1m1')!;
    expect(status.state).toBe('active');
    expect(status.questions[0].key).toBe(q.key);
    expect(status.questions).toHaveLength(4);
    expect(startTest(b, 'ac1m1')).toBe(b);
    expect(diagnosticAwards(b).passed.size).toBe(0);
  });

  it('convalida el bloc fallat d’una prova superada i el proposa per repassar', () => {
    const b = sit(initialBook(), 'ac1m3', 4);
    const { passed, origins } = diagnosticAwards(b);
    expect(passed.has('1.3.7')).toBe(true);
    expect(origins.get('1.3.7')).toBe('test');
    expect(origins.get('1.3.2')).toBe('diagnosis');
    expect(queue(b, 2000).filter((t) => t.code?.startsWith('1.3.'))).toMatchObject([
      { code: '1.3.7', kind: 'review' },
    ]);
    const back = setCredit(b, '1.3.7', false);
    expect(itinerary(back).pending.has('1.3.7')).toBe(true);
    expect(itinerary(back).covered.has('ac1m3')).toBe(false);
    expect(itinerary(setCredit(back, '1.3.7', true)).covered.has('ac1m3')).toBe(true);
  });

  it('no es refia d’una marca restaurada sense les respostes que la justifiquen', () => {
    const fake = { ...initialBook(), selections: { 'resultat-ac1m1': [1, 1111, 1113, 1115, 1116] } };
    expect(validBook(fake)).toBe(true);
    expect(diagnosticAwards(fake).passed.size).toBe(0);
    let few = close(initialBook(), '1.1.1', true);
    few = { ...few, selections: { 'resultat-ac1': [1, 1111], 'resultat-ac1m1': [1, 1111] } };
    expect([...diagnosticAwards(few).passed]).toEqual(['1.1.1']);
    expect(testStatus({ ...few, selections: { 'prova-ac1': [1, 2, 3] } }, 'ac1')!.state).toBe('ready');
    expect(testStatus(few, 'desconeguda')).toBeUndefined();
  });
});

describe('Prova per districte', () => {
  it('pregunta deu blocs, dos o més de cada missió, i demana vuit encerts', () => {
    for (const d of DISTRICTS) {
      const status = testStatus(startTest(initialBook(), d.id), d.id)!;
      const asked = status.questions.map((q) => q.task.indicator);
      expect(new Set(asked).size).toBe(10);
      const own = MISSIONS.filter((m) => m.sectionId === d.id);
      for (const m of own) expect(asked.filter((c) => missionFor(c) === m).length).toBeGreaterThanOrEqual(2);
      const pass = sit(initialBook(), d.id, 8);
      const miss = sit(initialBook(), d.id, 7);
      expect(own.every((m) => itinerary(pass).covered.has(m.id))).toBe(true);
      expect(itinerary(pass).credits.size).toBe(scopeFor(d.id)!.codes.length);
      expect(itinerary(miss).credits.size).toBe(7);
      expect(validBook(pass)).toBe(true);
    }
  });

  it('un segon intent fa servir preguntes que no s’han contestat', () => {
    const b = sit(initialBook(), 'ac5', 5);
    const used = new Set(Object.keys(b.work));
    const next = testStatus(startTest(b, 'ac5'), 'ac5')!;
    expect(next.questions.length).toBeGreaterThan(0);
    expect(next.questions.some((q) => used.has(q.key))).toBe(false);
  });
});

describe('Simulacres i reptes', () => {
  const choice = single('1.1.1', 'enunciat', 'motiu', 'a', 'b');
  const yes = truth('1.1.1', 'enunciat', 'motiu', true);

  it('demana totes les activitats del bloc correctes i no n’hi ha prou amb cert o fals', () => {
    expect(fullySolved([{ task: choice, portion: 1 }])).toEqual(['1.1.1']);
    expect(fullySolved([{ task: yes, portion: 1 }])).toEqual([]);
    expect(fullySolved([{ task: yes, portion: 1 }, { task: choice, portion: 1 }])).toEqual(['1.1.1']);
    expect(fullySolved([{ task: yes, portion: 0 }, { task: choice, portion: 1 }])).toEqual([]);
  });

  it('convalida el bloc, n’indica l’origen i conserva l’encert encara que hi hagi activitat posterior', () => {
    let b = grantProven(initialBook(), ['1.1.1'], 'exam');
    b = grantProven(b, ['1.1.1', '1.1.3'], 'challenge');
    expect(grantProven(b, ['1.1.3'], 'exam')).toBe(b);
    const { origins } = diagnosticAwards(b);
    expect(Object.fromEntries(origins)).toEqual({ '1.1.1': 'exam', '1.1.3': 'challenge' });
    for (let i = 0; i < 12; i++)
      b = register(b, [{ code: '1.1.1', source: 'exam', activity: 'e' + i, helped: false, score: 0 }], i);
    expect(itinerary(b).credits.has('1.1.1')).toBe(true);
    expect(validBook(b)).toBe(true);
    // Counts towards the mission test too.
    expect(testStatus(b, 'ac1m1')!.questions).toHaveLength(2);
  });

  it('un encert posterior al simulacre substitueix els errors de pràctica anteriors', () => {
    const goal = mission('ac1m1').aims[0].outcomes[0].key;
    let b = register(
      initialBook(),
      [{ code: goal, source: 'solo', activity: 'cas', helped: false, score: 0 }],
      100,
    );
    expect(queue(b, 150)[0].code).toBe('1.1.1');
    b = register(b, [{ code: '1.1.1', source: 'exam', activity: 'e', helped: false, score: 1 }], 200);
    b = grantProven(b, ['1.1.1'], 'exam');
    expect(queue(b, 250).some((t) => t.code === '1.1.1')).toBe(false);
  });

  it('l’ampliació de la diagnosi salta els blocs ja demostrats per una altra via', () => {
    const next = nextExtendedCheck(initialBook())!.indicator;
    const b = grantProven(initialBook(), [next], 'exam');
    expect(nextExtendedCheck(b)!.indicator).not.toBe(next);
    expect(codes('ac1m1')).toContain(next);
  });
});
