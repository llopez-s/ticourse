import { describe, expect, it } from 'vitest';
import A from './examA';
import B from './examB';
import X from './examX';
import Y from './examY';
import Z from './examZ';
import {
  bankOf,
  completeSet,
  draw,
  finish,
  grade,
  interact,
  startDraft,
  type Bank,
} from '../../../lib/actic/exam';
import { FORMATS, fraction, readyToValidate, type Activity, type Answer } from '../../../lib/actic/assessment';
import { initialBook, validBook, type Form } from '../../../lib/actic/book';
import { MISSIONS } from '../curriculum';
import { loadStations } from '../cases';
import { DIAGNOSIS } from '../diagnosis';
import { EXTENDED_DIAGNOSIS } from '../extendedDiagnosis';
import { SECOND_CHECKS } from '../secondChecks';
import { CHALLENGES } from '../challenges';
import { ACTIC_MODULES } from '../track';
import { materials } from '../materials';
import { SUPPORT } from '../support';

const lots = { A, B, X, Y, Z };
const bank: Bank = Object.assign({}, ...Object.entries(lots).map(([id, tasks]) => bankOf(id, tasks)));
const all = Object.values(bank);
const prompts = all.map((t) => t.prompt);
const aims = MISSIONS.flatMap((m) => m.aims.map((a) => a.code));
const ideal = (t: Activity): Answer => ({
  picks: t.rows.map((r) => r.correct),
  tries: t.kind === 'steps' ? t.rows.map(() => 1) : [],
});
const normalized = (text: string) =>
  text
    .toLocaleLowerCase('ca')
    .normalize('NFD')
    .replace(/[^a-z]+/g, ' ')
    .trim();

describe('Banc reservat de l’ACTIC avançat', () => {
  it('cobreix els 70 indicadors i ofereix cinc lots equilibrats', () => {
    expect(all.length).toBe(300);
    expect(new Set(all.map((t) => t.indicator))).toEqual(new Set(aims));
    for (const lot of Object.values(lots)) {
      expect(lot).toHaveLength(60);
      for (const d of ['1', '2', '3', '4', '5']) {
        const section = lot.filter((t) => t.indicator.startsWith(d + '.'));
        expect(section.length).toBe(12);
        expect(FORMATS.map((k) => section.filter((t) => t.kind === k).length)).toEqual([
          1, 2, 2, 1, 1, 1, 1, 1, 1, 1,
        ]);
      }
    }
  });
  it('separa enunciats i explicacions dels exemples, la cerca, el reforç i els reptes', async () => {
    expect(new Set(prompts.map(normalized)).size).toBe(300);
    expect(new Set(all.map((t) => normalized(t.why))).size).toBe(300);
    const cases = await Promise.all(Object.values(loadStations).map((get) => get()));
    const publicContent = JSON.stringify([
      [DIAGNOSIS, EXTENDED_DIAGNOSIS, SECOND_CHECKS],
      [CHALLENGES, ACTIC_MODULES, materials, SUPPORT, cases],
    ]);
    const exposed = all.filter(
      (t) => publicContent.includes(JSON.stringify(t.prompt)) || publicContent.includes(JSON.stringify(t.why)),
    );
    expect(exposed).toEqual([]);
    for (const text of [...prompts, ...all.map((t) => t.why)]) {
      expect(text).not.toMatch(/[~|]|\bundefined\b/);
      expect(text.length).toBeGreaterThan(30);
    }
  });
  it('dona crèdit complet a les solucions i comprova totes les adreces de resposta', () => {
    for (const [id, t] of Object.entries(bank)) {
      expect(fraction(t, ideal(t)), id).toBe(1);
      expect(readyToValidate(t, ideal(t)), id).toBe(true);
      expect(fraction(t, { picks: [], tries: [] })).toBe(0);
      for (const row of t.rows) {
        expect(row.label.trim().length).toBeGreaterThan(0);
        expect(new Set(row.options).size, id).toBe(row.options.length);
        expect(row.options.length).toBeGreaterThan(1);
        expect(
          row.options.every((o) => o.trim() && o === o.trim()),
          id,
        ).toBe(true);
        expect(row.correct.length).toBeGreaterThan(0);
        expect(new Set(row.correct).size, id).toEqual(row.correct.length);
        expect(
          row.correct.every((i) => Number.isInteger(i) && i >= 0 && i < row.options.length),
          id,
        ).toBe(true);
        if (t.kind === 'multiple') expect(row.correct.length).toBeLessThan(row.options.length);
      }
      if (t.kind === 'pair') expect(new Set(t.rows.flatMap((r) => r.correct)).size).toBe(t.rows.length);
      if (t.kind === 'order' && t.dependencies) {
        expect(new Set(t.dependencies.flat()).size, id).toBe(t.rows[0].options.length);
      }
    }
  });
  it('fa cinc proves senceres sense reciclar casos i avisa de les repeticions següents', () => {
    let book = initialBook();
    let time = 10_000;
    for (const form of ['A', 'B', 'extra', 'extra', 'extra'] as Form[]) {
      const seed = 'test-' + time;
      const next = draw(bank, form, book.history, seed)!;
      expect(next.repeated).toBe(0);
      expect(completeSet(bank, form, next.ids)).toBe(true);
      let d = startDraft(bank, form, book.history, seed, 100, time)!;
      for (let i = 0; i < 60; i++) {
        const question = bank[d.ids[i]];
        d = interact(bank, d, { type: 'edit', answer: ideal(question) }, ++time).draft;
        const update = interact(bank, d, { type: 'validate' }, ++time);
        expect(update.end).toBe(i === 59 ? 'validated' : undefined);
        d = update.draft;
      }
      const totals = grade(bank, d);
      expect(totals.earned).toEqual(570);
      expect(totals.sections.map((s) => s.earned)).toEqual([114, 114, 114, 114, 114]);
      book = finish({ ...book, active: d }, bank, d, 'validated', ++time)!.book;
      expect(validBook(JSON.parse(JSON.stringify(book)))).toBe(true);
    }
    expect(new Set(book.history.flatMap((h) => h.ids)).size).toBe(300);
    for (const form of ['A', 'B', 'extra'] as Form[])
      expect(draw(bank, form, book.history, 'again')?.repeated).toBe(60);
    const broken = { ...bank };
    delete broken['Y-31'];
    expect(draw(broken, 'extra', [], 'incomplet')).toBeNull();
  });
  it('contrasta la puntuació ponderada amb dos conjunts de 42 encerts', () => {
    const d = startDraft(bank, 'B', [], 'pondera', 100, 1_000)!;
    // Compute the reference independently of the evaluation weights.
    const expected = (a: Activity) =>
      ['boolean', 'single', 'multiple'].includes(a.kind) ? 8 : ['steps', 'order'].includes(a.kind) ? 12 : 10;
    const order = d.ids
      .map((id, i) => ({ i, task: bank[id] }))
      .sort((a, b) => expected(a.task) - expected(b.task));
    for (const [idx, total] of [370, 426].entries()) {
      const subset = idx ? order.slice(-42) : order.slice(0, 42);
      expect(subset.reduce((s, t) => s + expected(t.task), 0)).toBe(total);
      const saved = Object.fromEntries(subset.map(({ i, task }) => [i, ideal(task)]));
      expect(grade(bank, { ...d, saved })).toMatchObject({ earned: total, perfect: 42, blank: 18 });
    }
  });
});
