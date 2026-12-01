import { describe, expect, it } from 'vitest';
import { sampleExam } from '../../course';
import { TRACKS } from '../../tracks';
import { OPO_BANK } from '.';

const opo = TRACKS.opo;
const norm = (s: string) => s.toLowerCase().replace(/\s+/g, ' ').trim();
const SECTION_DOMAIN: Record<string, string> = Object.fromEntries(
  opo.sections.map((s) => [s.id, s.domain as string]),
);
const BLOCKS = opo.sections.map((s) => s.id);
/** «Señale la incorrecta»: el enunciado pide la opción falsa. */
const NEGATIVE = /\b(incorrecta|falsa|no es correcta|no es cierta)\b/i;
const sectionOf = (id: string) => /^ob-(op[1-6])-\d{3}$/.exec(id)?.[1] ?? '';

describe('opo exam bank', () => {
  it('mock: full 100 q / 120 min, sprint 40 q / 45 min, penalty 1/3', () => {
    expect(opo.exam.full).toEqual({ n: 100, minutes: 120 });
    expect(opo.exam.sprint).toEqual({ n: 40, minutes: 45 });
    expect(opo.exam.penalty).toBeCloseTo(1 / 3);
    expect(opo.examBank).toBe(OPO_BANK);
  });

  it('ids follow ob-opN-NNN, are contiguous per block and unique', () => {
    const ids = OPO_BANK.map((q) => q.id);
    expect(new Set(ids).size).toBe(ids.length);
    for (const b of BLOCKS) {
      const mine = ids.filter((id) => sectionOf(id) === b);
      expect(mine, b).toEqual(
        mine.map((_, i) => `ob-${b}-${String(i + 1).padStart(3, '0')}`),
      );
    }
    for (const id of ids) expect(sectionOf(id), id).not.toBe('');
  });

  it.each(BLOCKS)('%s has at least 40 bank questions in its own domain', (b) => {
    const mine = OPO_BANK.filter((q) => sectionOf(q.id) === b);
    expect(mine.length).toBeGreaterThanOrEqual(40);
    for (const q of mine) expect(q.domain, q.id).toBe(SECTION_DOMAIN[b]);
  });

  it('every question is well formed', () => {
    for (const q of OPO_BANK) {
      expect(q.choices, q.id).toHaveLength(4);
      expect(new Set(q.choices.map(norm)).size, q.id).toBe(4);
      expect(q.answer, q.id).toBeGreaterThanOrEqual(0);
      expect(q.answer, q.id).toBeLessThan(4);
      expect(q.cognitiveLevel, q.id).toBeTruthy();
      expect(q.explain.split(/\s+/).length, q.id).toBeGreaterThanOrEqual(15);
    }
  });

  it('never repeats a lesson quiz or checkpoint question', () => {
    const quiz = opo.modules.flatMap((m) => m.quiz);
    const checks = opo.modules.flatMap((m) =>
      m.blocks.flatMap((b) => (b.t === 'check' ? [b.q.q] : [])),
    );
    const ids = new Set(quiz.map((q) => q.id));
    const prompts = new Set([...quiz.map((q) => q.prompt), ...checks].map(norm));
    const bankPrompts = OPO_BANK.map((q) => norm(q.prompt));
    expect(new Set(bankPrompts).size, 'duplicate prompts inside the bank').toBe(bankPrompts.length);
    for (const q of OPO_BANK) {
      expect(ids.has(q.id), q.id).toBe(false);
      expect(prompts.has(norm(q.prompt)), q.id).toBe(false);
    }
  });

  it.each(BLOCKS)('%s: at least a quarter are «señale la incorrecta»', (b) => {
    const mine = OPO_BANK.filter((q) => sectionOf(q.id) === b);
    const neg = mine.filter((q) => NEGATIVE.test(q.prompt)).length;
    expect(neg).toBeGreaterThanOrEqual(Math.ceil(mine.length / 4));
  });

  it.each(BLOCKS)('%s: keys are spread and rarely the unique longest option', (b) => {
    const mine = OPO_BANK.filter((q) => sectionOf(q.id) === b);
    const pos = [0, 0, 0, 0];
    let longest = 0;
    for (const q of mine) {
      pos[q.answer as number] += 1;
      const lens = q.choices.map((c) => c.length);
      const max = Math.max(...lens);
      if (lens[q.answer as number] === max && lens.filter((l) => l === max).length === 1) longest += 1;
    }
    for (const n of pos) expect(n, `${b} key positions ${pos}`).toBeGreaterThanOrEqual(Math.floor(mine.length * 0.15));
    expect(longest, `${b} key is the unique longest option`).toBeLessThanOrEqual(Math.floor(mine.length * 0.25));
  });

  it('never refers to an option by its position (the mock shuffles them)', () => {
    const POSITIONAL =
      /\b(primera|segunda|tercera|cuarta|última|ultima)s?\s+(opci[oó]n|respuesta|alternativa)|\bopci[oó]n\s+[A-D]\b|\b(la|las)\s+(dos|tres)\s+primeras\b|\bes\s+falsa\s+la\s+(primera|segunda|tercera|cuarta|última)\b|\(\s*[A-D]\s*\)|\b[A-D]\)/;
    for (const q of OPO_BANK) {
      expect(POSITIONAL.test(q.explain), `${q.id} explain: ${q.explain}`).toBe(false);
      expect(POSITIONAL.test(q.prompt), `${q.id} prompt`).toBe(false);
    }
  });

  it('a full mock is drawn only from the reserved bank', () => {
    for (const seed of ['a', 'b', 'c']) {
      const qs = sampleExam('opo', opo.exam.full.n, seed);
      expect(qs).toHaveLength(100);
      expect(new Set(qs.map((q) => q.id)).size).toBe(100);
      for (const q of qs) expect(q.id, seed).toMatch(/^ob-op[1-6]-/);
    }
  });
});
