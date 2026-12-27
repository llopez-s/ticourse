import { describe, it, expect } from 'vitest';
import { bankOf, draw, startDraft, interact, endAt, grade, finish, type Bank } from './exam';
import { emptyAnswer, tryStep, type Activity } from './assessment';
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
    const result = finish({ ...initialBook(), active: d }, bank, event.draft, event.end!, endAt(d) + 99999);
    expect(result.history[0].points).toBe(8);
    expect(result.history[0].closed).toBe(endAt(d));
    expect(finish(result, bank, d, 'manual', 7000)).toBe(result);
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
      history.push(finish({ ...initialBook(), active: d }, bank, d, 'manual', 1200).history[0]);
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
});
