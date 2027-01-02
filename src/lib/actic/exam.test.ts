import { describe, it, expect } from 'vitest';
import { createHash } from 'node:crypto';
import { bankOf, completeSet, draw, startDraft, interact, endAt, grade, finish, MAX_POINTS, type Bank } from './exam';
import { emptyAnswer, tryStep, passes, passAlignedPercentage, type Activity } from './assessment';
import { initialBook, validBook, validClosedBook, type ActicBook, type ExamDraft, type Finished } from './book';
import sample from '../../data/actic/exams/examA';

// A tiny control fixture with the same interaction quotas as the full bank.
const items: Activity[] = [1, 2, 3, 4, 5].flatMap((area) =>
  sample.slice(0, 12).map((t) => ({ ...t, indicator: area + t.indicator.slice(1) })),
);
const bank: Bank = Object.assign({}, ...['A', 'B', 'X', 'Y', 'Z'].map((prefix) => bankOf(prefix, items)));
const draft = () => startDraft(bank, 'A', [], 'control', 100, 1_000)!;
const perfect = (d: ExamDraft, i: number) => ({
  picks: bank[d.ids[i]].rows.map((r) => r.correct),
  tries: bank[d.ids[i]].rows.map(() => 1),
});
describe('Temporitzador i registre', () => {
  it('distingeix els canvis pendents dels registres i tanca una sola vegada', () => {
    let d = draft();
    const pos = d.ids.findIndex((id) => bank[id].kind === 'single');
    d = interact(bank, d, { type: 'move', index: pos }, 2000).draft;
    d = interact(bank, d, { type: 'edit', answer: perfect(d, pos) }, 3000).draft;
    expect(grade(bank, d).earned).toBe(0);
    d = interact(bank, d, { type: 'move', index: (pos + 1) % 60 }, 4000).draft;
    d = interact(bank, d, { type: 'move', index: pos }, 5000).draft;
    d = interact(bank, d, { type: 'edit', answer: emptyAnswer() }, 6000).draft;
    const event = interact(bank, JSON.parse(JSON.stringify(d)), { type: 'finish' }, endAt(d));
    expect(event.end).toBe('timeout');
    const completion = finish({ ...initialBook(), active: d }, bank, event.draft, event.end!, endAt(d) + 99999)!;
    const { book: result, finished, grading } = completion;
    expect(result.history[0]).toBe(finished);
    expect(finished.points).toBe(8);
    expect(finished.points).toBe(grading.earned);
    expect(finished.closed).toBe(endAt(d));
    expect(finish(result, bank, d, 'manual', 7000)).toBeNull();
    expect(validClosedBook(result)).toBe(true);
  });
  it('conserva intents de simulació, marca, ordre i límit ampliat', () => {
    let d = startDraft(bank, 'B', [], 'b', 125, 1000)!;
    const pos = d.ids.findIndex((id) => bank[id].kind === 'steps');
    const task = bank[d.ids[pos]];
    d = interact(bank, d, { type: 'move', index: pos }, 2000).draft;
    d = interact(bank, d, { type: 'flag' }, 2001).draft;
    for (let i = 0; i < 2; i++)
      d = interact(bank, d, { type: 'edit', answer: tryStep(task, d.edit, 0, 1) }, 2002 + i).draft;
    const fromDisk: ActicBook = JSON.parse(JSON.stringify({ ...initialBook(), active: d }));
    expect(validBook(fromDisk)).toBe(true);
    expect(validClosedBook(fromDisk)).toBe(false);
    expect(endAt(fromDisk.active!)).toBe(7501000);
    expect(fromDisk.active?.flagged).toEqual([pos]);
    expect(fromDisk.active?.saved[pos].tries).toEqual([2]);
    expect(fromDisk.active?.ids).toEqual(d.ids);
  });
  it('tanca en validar-ho tot, inclosa la darrera resposta', () => {
    let d = draft();
    for (let i = 0; i < 60; i++) {
      d = interact(bank, d, { type: 'edit', answer: perfect(d, i) }, 2000).draft;
      const next = interact(bank, d, { type: 'validate' }, 2001);
      d = next.draft;
      expect(next.end).toBe(i === 59 ? 'validated' : undefined);
    }
    expect(grade(bank, d).earned).toBe(570);
    expect(grade(bank, d).perfect).toBe(60);
  });
  it('permet canviar una resposta validada i registrar la pantalla en acabar manualment', () => {
    let d = draft();
    const pos = d.ids.findIndex((id) => bank[id].kind === 'boolean');
    d = interact(bank, d, { type: 'move', index: pos }, 2000).draft;
    d = interact(bank, d, { type: 'edit', answer: perfect(d, pos) }, 2001).draft;
    d = interact(bank, d, { type: 'validate' }, 2002).draft;
    expect(d.validated).toContain(pos);
    d = interact(bank, d, { type: 'move', index: pos }, 2003).draft;
    d = interact(bank, d, { type: 'edit', answer: emptyAnswer() }, 2004).draft;
    expect(d.validated).not.toContain(pos);
    const result = interact(bank, d, { type: 'finish' }, 2005);
    expect(result.end).toBe('manual');
    expect(grade(bank, result.draft).blank).toBe(60);
  });
  it('no omple quotes amb altres bancs i avisa de les repeticions', () => {
    const history: Finished[] = [];
    for (const [i, form] of (['A', 'B', 'extra', 'extra', 'extra'] as const).entries()) {
      const seed = 'intent-' + i;
      const pick = draw(bank, form, history, seed)!;
      expect(pick.repeated).toBe(0);
      const d = startDraft(bank, form, history, seed, 100, 1000)!;
      expect(d.ids).toEqual(pick.ids);
      history.push(finish({ ...initialBook(), active: d }, bank, d, 'manual', 1200)!.finished);
    }
    expect(new Set(history.flatMap((h) => h.ids)).size).toBe(300);
    expect(draw(bank, 'extra', history, 'nou')?.repeated).toBe(60);
    expect(draw(bank, 'B', history, 'nou')?.repeated).toBe(60);
    const short = { ...bank };
    delete short['X-1'];
    expect(draw(short, 'extra', [], 'nou')).toBeNull();
    delete short['A-2'];
    expect(startDraft(short, 'A', [], 'a', 100, 1)).toBeNull();
  });

  it('manté l’ordre exacte de la selecció sembrada i rebutja quotes mal classificades', () => {
    // Frozen from the pre-refactor draw: grouping by quota must preserve the
    // original globally shuffled order, including ties in the unseen pool.
    const selected = draw(bank, 'extra', [], 'snapshot-20261229')!;
    expect(selected.repeated).toBe(0);
    expect(createHash('sha256').update(selected.ids.join('|')).digest('hex')).toBe('b0fd2656cbcedfd1ef9e1a938bc13a2d8bfcd1783d136033794b36a003667220');
    const badArea = { ...bank, 'X-31': { ...bank['X-31'], indicator: '9.1.1' } };
    const badFormat = { ...bank, 'X-31': { ...bank['X-31'], kind: 'single' as const } };
    expect(draw(badArea, 'extra', [], 'bad')).toBeNull();
    expect(draw(badFormat, 'extra', [], 'bad')).toBeNull();
    expect(completeSet(bank, 'extra', [...selected.ids.slice(0, -1), selected.ids[0]])).toBe(false);
  });

  it('conserva l’aprovat exacte al 70 % en el resultat del perfil', () => {
    const realBank = bankOf('A', sample);
    const d = startDraft(realBank, 'A', [], 'threshold-2', 100, 1000)!;
    const saved: ExamDraft['saved'] = {
      0: {"picks":[[0],[0]],"tries":[1,1]},
      3: {"picks":[[0]],"tries":[]},
      9: {"picks":[[0],[0]],"tries":[]},
      11: {"picks":[[0]],"tries":[]},
      14: {"picks":[[0],[2]],"tries":[]},
      20: {"picks":[[0],[0],[0]],"tries":[1,1,1]},
      21: {"picks":[[1]],"tries":[]},
      22: {"picks":[[0]],"tries":[]},
      28: {"picks":[[0],[0],[0]],"tries":[3,3,3]},
      35: {"picks":[[0,1],[1]],"tries":[]},
      39: {"picks":[[2]],"tries":[]},
      46: {"picks":[[0],[1]],"tries":[]},
      51: {"picks":[[0]],"tries":[]},
      59: {"picks":[[0,1],[1,2],[0]],"tries":[]},
    };
    for (const i of [17, 24, 25, 26, 27, 29, 31, 52, 55, 56, 57]) saved[i] = emptyAnswer();
    for (const i of [1, 2, 4, 5, 6, 7, 8, 10, 12, 13, 15, 16, 18, 19, 23, 30, 32, 33, 34, 36, 37, 38, 40, 41, 42, 43, 44, 45, 47, 48, 49, 50, 53, 54, 58]) {
      const task = realBank[d.ids[i]];
      saved[i] = { picks: task.rows.map(r => r.correct), tries: task.rows.map(() => 1) };
    }
    const earned = grade(realBank, { ...d, saved }).earned;
    // The exact mathematical result is 399/570; decimal sums can fall a few ulps short.
    expect(earned).toBeCloseTo(399, 10);
    expect(passes(earned, MAX_POINTS)).toBe(true);
    expect(passAlignedPercentage(earned, MAX_POINTS)).toBe(70);
    expect(passAlignedPercentage(398.99, MAX_POINTS)).toBeLessThan(70);
    expect(passAlignedPercentage(400, MAX_POINTS)).toBe((400 * 100) / MAX_POINTS);
    expect(passAlignedPercentage(399, MAX_POINTS)).toBe(70);
  });
});
