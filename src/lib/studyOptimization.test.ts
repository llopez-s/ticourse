import { describe, expect, it } from 'vitest';
import { buildQueue, review, reviewHint } from './srs';
import { createGlossaryFilter, glossaryMatches } from './glossarySearch';
import { planScope, sampleScope, type ExamScope } from '../data/examSample';
import type { CardState, Question } from './types';

describe('study optimization parity', () => {
  it('keeps stable due order and the exact new-card quota', () => {
    const ids = ['new-first', 'due-first', 'future', 'due-earlier', 'due-tie', 'new-second'];
    const date = '2026-12-18';
    const card = (due: string): CardState => ({ due, reps: 2, interval: 4, ease: 2.5, lapses: 0 });
    const srs = { 'due-first': card(date), 'due-tie': card(date),
      'due-earlier': card('2026-12-15'), future: card('2026-12-19') };
    expect(buildQueue(srs, ids, date, 1)).toEqual({
      due: ['due-earlier', 'due-first', 'due-tie'], fresh: ['new-first'],
    });
    expect(buildQueue(srs, ids, date, -1).fresh).toEqual([]);
  });

  it('previews exactly the same interval that the full grade applies', () => {
    const date = '2026-12-18';
    for (const card of [undefined, { due: date, reps: 3, interval: 20, ease: 2.3, lapses: 1 }]) {
      for (const grade of [0, 3, 4, 5] as const) {
        const { interval } = review(card, grade, date);
        const label = interval === 0 ? 'esta sesión' : interval === 1 ? 'mañana' : `en ${interval} días`;
        expect(reviewHint(card, grade, date)).toBe(label);
      }
    }
  });

  it('returns the original glossary objects, preserving filters and order', () => {
    const rows = [
      { term: 'Configuración', ca: 'Configuració', sectionId: 's1', def: 'Ajustes', aliases: ['preparación'] },
      { term: 'Diagnóstico', sectionId: 's2', def: 'Configuración y síntomas' },
    ];
    const filter = createGlossaryFilter(rows);
    for (const section of [null, 's1', 's2', 'missing']) {
      for (const q of ['', 'configuracion', 'PREPARACION', 'configuracio', 'xyz']) {
        const expected = rows.filter(row => (!section || section === row.sectionId) && glossaryMatches(row, q));
        const actual = filter(q, section);
        expect(actual).toEqual(expected);
        expect(actual.every((row, i) => row === expected[i])).toBe(true);
      }
    }
  });

  it('keeps bank and lesson pool order within each domain and deterministic draws', () => {
    const q = (id: string, domain: string) => ({ id, domain }) as Question;
    const bank = [q('b1', 'beta'), q('a1', 'alpha'), q('a2', 'alpha')];
    const quiz = [q('a3', 'alpha'), q('b2', 'beta'), q('a4', 'alpha')];
    const scope = {
      domains: ['alpha', 'beta'], domainWeights: { alpha: 50, beta: 50 },
      examBank: bank, modules: [{ sectionId: 's1', quiz }],
    } as unknown as ExamScope;
    const plan = planScope(scope, 6);
    expect(plan.map(p => [p.d, p.bank.map(x => x.id), p.quiz.map(x => x.id), p.take])).toEqual([
      ['alpha', ['a1', 'a2'], ['a3', 'a4'], 4], ['beta', ['b1'], ['b2'], 2],
    ]);
    const draw = sampleScope(scope, 6, 'same');
    expect(sampleScope(scope, 6, 'same')).toEqual(draw);
    expect(draw.every(question => bank.includes(question) || quiz.includes(question))).toBe(true);
  });
});
