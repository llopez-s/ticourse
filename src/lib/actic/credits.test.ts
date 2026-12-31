import { describe, expect, it, vi } from 'vitest';
import { DIAGNOSIS } from '../../data/actic/diagnosis';
import { MISSIONS } from '../../data/actic/curriculum';
import { EXTENDED_DIAGNOSIS } from '../../data/actic/extendedDiagnosis';
import { initialBook, validBook, type ActicBook } from './book';
import { type Activity } from './assessment';
import { allocation, duration, WEEKS } from '../../data/actic/calendar';
import { diagnosticKey, itinerary, setCredit, courseWeeks, nextBlock, startBlock } from './credits';
import { queue, suggest } from './plan';
import { register, accomplished, independent } from './progress';

// An existing v1 workbook saved by the initial diagnostic, before credits existed.
function correct(i: number, book: ActicBook = initialBook()): ActicBook {
  const task = DIAGNOSIS[i];
  const answer = { picks: task.rows.map((row) => row.correct), tries: [] };
  return {
    ...book,
    work: {
      ...book.work,
      ['diag-' + i]: { answer, checked: true, checks: 1, solved: true, helped: false },
    },
  };
}

vi.mock('../store', () => ({ useStore: vi.fn() }));

function answerTask(task: Activity, book = initialBook()) {
  const answer = { picks: task.rows.map((r) => r.correct), tries: [] };
  return {
    ...book,
    work: {
      ...book.work,
      [diagnosticKey(task)]: { answer, solved: true, checked: true, checks: 1, helped: false },
    },
  };
}

describe('Convalidacions de la diagnosi ACTIC', () => {
  it('un encert previ convalida només el bloc avaluat i rebaixa el temps de la seva missió', () => {
    const plan = itinerary(correct(0));
    expect([...plan.credits]).toEqual(['1.1.3']);
    expect(plan.missions.ac1m1).toBe(90);
    expect(plan.saved).toBe(30);
    expect(plan.total).toBe(3570);
  });

  it('demana una resposta completa comprovada al primer intent sense pistes, també en restaurar el perfil', () => {
    const b = correct(1);
    const original = b.work['diag-1'];
    const partial = { ...original.answer, picks: [[1], ...original.answer.picks.slice(1)] };
    for (const change of [
      { checked: false },
      { helped: true },
      { checks: 2 },
      { solved: false },
      { answer: partial },
    ]) {
      const altered = { ...b, work: { 'diag-1': { ...original, ...change } } };
      expect(itinerary(altered).total).toBe(3600);
    }
    expect(itinerary(initialBook()).saved).toBe(0);
  });

  it('permet acreditar els 70 blocs sense repetir-los i conserva 24 hores per a la resta del curs', () => {
    let b = initialBook();
    for (let i = 0; i < DIAGNOSIS.length; i++) b = correct(i, b);
    expect(itinerary(b).saved).toBe(460);
    expect(EXTENDED_DIAGNOSIS).toHaveLength(55);
    const tasks = [...DIAGNOSIS, ...EXTENDED_DIAGNOSIS];
    expect(new Set(tasks.map((t) => t.indicator))).toEqual(
      new Set(MISSIONS.flatMap((m) => m.aims.map((a) => a.code))),
    );
    expect(new Set(tasks.map((t) => t.prompt)).size).toBe(70);
    for (const task of EXTENDED_DIAGNOSIS) {
      expect(task.rows.length).toBeGreaterThan(0);
      for (const row of task.rows) {
        expect(new Set(row.options).size).toBe(row.options.length);
        expect(row.correct.every((k) => !!row.options[k])).toBe(true);
      }
      const answer = { picks: task.rows.map((r) => r.correct), tries: [] };
      b.work[diagnosticKey(task)] = { answer, solved: true, checked: true, checks: 1, helped: false };
    }
    const plan = itinerary(b);
    expect(plan.credits.size).toBe(70);
    expect(plan.saved).toBe(2160);
    expect(plan.total).toBe(1440);
    expect(Object.values(plan.missions).every((n) => n === 0)).toBe(true);
    expect(validBook(b)).toBe(true);
  });

  it('calcula el pla de pràctica sense tornar a recórrer la cobertura de totes les missions', () => {
    const book = initialBook();
    let evidenceReads = 0;
    const measured = {
      ...book,
      evidence: new Proxy(book.evidence, {
        get(target, key, receiver) {
          evidenceReads++;
          return Reflect.get(target, key, receiver);
        },
      }),
    };
    const aims = MISSIONS.flatMap((m) => m.aims);
    const outcomes = aims.reduce((sum, a) => sum + a.outcomes.length, 0);
    const expected = queue(book, 1000);
    expect(queue(measured, 1000)).toEqual(expected);
    // Each candidate consults independent completion, latest evidence and the block's signals.
    // Deriving diagnostic credits must not scan the outcome evidence a second time.
    expect(evidenceReads).toBeLessThanOrEqual(2 * outcomes + aims.length);
  });

  it('salta el bloc convalidat, permet reincorporar-lo i no perd els errors posteriors del simulacre', () => {
    const b = correct(0);
    const code = DIAGNOSIS[0].indicator;
    expect(suggest(b, 30).map((t) => t.code)).not.toContain(code);
    expect(queue(b).some((t) => t.code === code)).toBe(false);
    const manual = setCredit(b, code, false);
    expect(itinerary(manual).total).toBe(3600);
    expect(queue(manual).some((t) => t.code === code)).toBe(true);
    const restored = setCredit(manual, code, true);
    expect(itinerary(restored).total).toBe(3570);
    expect(setCredit(restored, code, true)).toBe(restored);
    expect(setCredit(restored, '1.1.1', true)).toBe(restored);
    expect(validBook(restored)).toBe(true);
    const error = register(restored, [{ source: 'exam', code, activity: 'A-0', score: 0.5, helped: false }]);
    expect(suggest(error, 10)[0]).toMatchObject({ code, kind: 'review' });
    expect(itinerary(error).saved).toBe(30);
  });

  it('respecta la diagnosi més recent i només recupera errors posteriors en un bloc convalidat', () => {
    const code = DIAGNOSIS[0].indicator;
    const goal = MISSIONS[0].aims.find((a) => a.code === code)!.outcomes[0].key;
    const mistake = { code: goal, source: 'solo' as const, helped: false, activity: 'cas', score: 0 };
    const previous = register(initialBook(), [mistake], 100);
    const passed = register(
      correct(0, previous),
      [{ code, source: 'diagnosis', helped: false, activity: 'diag-0', score: 1 }],
      200,
    );
    expect(queue(passed, 250).some((t) => t.code === code)).toBe(false);
    const later = register(passed, [mistake], 300);
    expect(suggest(later, 10, 0, 350)[0]).toMatchObject({ code, kind: 'review' });
    expect(itinerary(later).credits.has(code)).toBe(true);
    const repaired = register(later, [{ ...mistake, score: 1 }], 400);
    expect(queue(repaired, 450).some((t) => t.code === code)).toBe(false);
  });

  it('compacta les setmanes a cinc hores sense perdre minuts ni dividir els simulacres', () => {
    expect(courseWeeks(itinerary(initialBook()))).toEqual(WEEKS);
    let b = initialBook();
    for (const [i, task] of [...DIAGNOSIS, ...EXTENDED_DIAGNOSIS].entries()) {
      b = answerTask(task, b);
      const plan = itinerary(b);
      const weeks = courseWeeks(plan);
      expect(weeks.length).toBe(Math.ceil(plan.total / 300));
      expect(weeks.every(([, main, review]) => main + review > 0 && main + review <= 300)).toBe(true);
      expect(weeks.reduce((sum, [, main, review]) => sum + main + review, 0)).toBe(plan.total);
      expect(weeks.reduce((sum, [, , review]) => sum + review, 0)).toBe(480);
      expect(weeks.slice(-2)).toEqual(WEEKS.slice(-2));
      if (i === 14) expect(weeks.length).toBe(11);
      for (const [id, minutes] of Object.entries(plan.missions)) {
        const times = allocation(id, minutes);
        expect(times.every((n) => Number.isInteger(n) && n >= 0)).toBe(true);
        expect(times.reduce((s, n) => s + n, 0)).toBe(minutes);
      }
    }
    const final = courseWeeks(itinerary(b));
    expect(final).toHaveLength(5);
    expect(final.map(([title]) => title).join(' ')).not.toContain('1.1 ·');
    expect(duration(0)).toBe('0 min');
  });

  it('combina pràctica i convalidació sense inventar resolucions autònomes ni desfer la feina ja feta', () => {
    const m = MISSIONS[0];
    const b = correct(0);
    expect(nextBlock(itinerary(b), m, m.aims[0])?.code).toBe('1.1.5');
    expect(itinerary(b).covered.has(m.id)).toBe(false);
    const mixed = register(
      b,
      m.aims
        .filter((a) => a.code !== '1.1.3')
        .flatMap((a) =>
          a.outcomes.map((o) => ({
            code: o.key,
            source: 'solo' as const,
            helped: false,
            activity: 'prova',
            score: 1,
          })),
        ),
    );
    expect(itinerary(mixed).covered.has(m.id)).toBe(true);
    expect(accomplished(mixed, m)).toBe(false);
    expect(independent(mixed, m.aims[1])).toBe(0);
    const undone = setCredit(mixed, '1.1.3', false);
    expect(itinerary(undone).covered.has(m.id)).toBe(false);
    expect(startBlock(itinerary(undone), m, m.aims.length - 1)).toBe(1);
    expect(undone.evidence).toEqual(mixed.evidence);
    expect(itinerary(undone, { [m.id]: true }).covered.has(m.id)).toBe(true);
    const pilot = correct(2);
    expect(startBlock(itinerary(pilot), MISSIONS[2], 0)).toBe(1);
    expect(startBlock(itinerary(pilot), MISSIONS[2], 3)).toBe(3);
  });
});
