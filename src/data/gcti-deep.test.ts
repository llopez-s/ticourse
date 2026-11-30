import { describe, expect, it } from 'vitest';
import { sampleExam } from './course';
import { GCTI_BASE_MODULES, TRACKS } from './tracks';
import { GCTI_BANK, GCTI_DEEPENED } from './gcti-bank';
import { GCTI_OBJECTIVES } from './gcti-objectives';
import { lessonWords } from '../lib/lessonText';
import { buildIndex } from '../lib/printIndex';

const norm = (s: string) => s.toLowerCase().replace(/\s+/g, ' ').trim();
const SECTION_DOMAIN: Record<string, string> = Object.fromEntries(TRACKS.gcti.sections.map((x) => [x.id, x.domain as string]));
const objectiveIds = new Set(GCTI_OBJECTIVES.map((o) => o.id));

describe('GCTI depth engine', () => {
  it('full mock is 82 questions in 180 minutes', () => {
    expect(TRACKS.gcti.exam.full).toEqual({ n: 82, minutes: 180 });
    const qs = sampleExam('gcti', 82, 'deep');
    expect(qs).toHaveLength(82);
    expect(new Set(qs.map((q) => q.id)).size).toBe(82);
  });

  it('examBank = placement + GCTI_BANK', () => {
    expect(TRACKS.gcti.examBank).toHaveLength(60 + GCTI_BANK.length);
  });

  it('there are nine objectives', () => {
    expect(GCTI_OBJECTIVES.map((o) => o.id)).toEqual(
      Array.from({ length: 9 }, (_, i) => `GCTI-${i + 1}`),
    );
  });

  it('bank ids follow gb-sN-NNN, are unique and never appear in a quiz', () => {
    const ids = GCTI_BANK.map((q) => q.id);
    for (const id of ids) expect(id).toMatch(/^gb-s[1-5]-\d{3}$/);
    expect(new Set(ids).size).toBe(ids.length);
    const quiz = TRACKS.gcti.modules.flatMap((m) => m.quiz);
    const placement = TRACKS.gcti.placement.flatMap((b) => b.questions);
    const quizIds = new Set([...quiz, ...placement].map((q) => q.id));
    const quizPrompts = new Set([...quiz, ...placement].map((q) => norm(q.prompt)));
    const bankPrompts = GCTI_BANK.map((q) => norm(q.prompt));
    expect(new Set(bankPrompts).size, 'duplicate prompts inside the bank').toBe(bankPrompts.length);
    for (const q of GCTI_BANK) {
      expect(quizIds.has(q.id), q.id).toBe(false);
      expect(quizPrompts.has(norm(q.prompt)), q.id).toBe(false);
    }
  });

  it('bank questions carry cognitiveLevel and GCTI objectiveIds, domain = their section domain', () => {
    for (const q of GCTI_BANK) {
      expect(q.cognitiveLevel, q.id).toBeTruthy();
      expect(q.objectiveIds?.length, q.id).toBeGreaterThan(0);
      for (const o of q.objectiveIds ?? []) expect(objectiveIds.has(o as never), `${q.id} ${o}`).toBe(true);
      const sid = /^gb-(s[1-5])-/.exec(q.id)?.[1] ?? '';
      expect(q.domain, q.id).toBe(SECTION_DOMAIN[sid]);
    }
  });

  // describe.each over an empty list is an error in vitest.
  if (GCTI_DEEPENED.length === 0) {
    it.skip('per-section depth rules (no section is deepened yet)', () => {});
  } else {
    describe.each(GCTI_DEEPENED)('deepened section %s', (sid) => {
      it('the section exists and its lessons are found', () => {
        expect(TRACKS.gcti.modules.some((x) => x.sectionId === sid), sid).toBe(true);
        expect(GCTI_BASE_MODULES.filter((x) => x.sectionId === sid).length, sid).toBeGreaterThanOrEqual(1);
        if (/^s[1-5]$/.test(sid)) {
          expect(GCTI_BASE_MODULES.filter((x) => x.sectionId === sid).length).toBeGreaterThanOrEqual(5);
        }
      });

      it('every lesson has ≥ 1800 base words', () => {
        for (const m of GCTI_BASE_MODULES.filter((x) => x.sectionId === sid)) {
          expect(lessonWords(m), m.id).toBeGreaterThanOrEqual(1800);
        }
      });

      it('quiz has 10–12 questions, all tagged, ≥ 60 % apply/analyze', () => {
        for (const m of TRACKS.gcti.modules.filter((x) => x.sectionId === sid)) {
          expect(m.quiz.length, m.id).toBeGreaterThanOrEqual(10);
          expect(m.quiz.length, m.id).toBeLessThanOrEqual(12);
          for (const q of m.quiz) {
            expect(q.cognitiveLevel, q.id).toBeTruthy();
            expect(q.objectiveIds?.length, q.id).toBeGreaterThan(0);
          }
          const high = m.quiz.filter((q) => q.cognitiveLevel !== 'understand').length;
          expect(high / m.quiz.length, m.id).toBeGreaterThanOrEqual(0.6);
        }
      });

      it('every glossary term of the section has an index reference inside the section', () => {
        const mods = TRACKS.gcti.modules.filter((x) => x.sectionId === sid);
        const indexed = new Set(buildIndex(mods, TRACKS.gcti.glossary).map((e) => e.term));
        const missing = TRACKS.gcti.glossary.filter((g) => g.sectionId === sid && !indexed.has(g.term)).map((g) => g.term);
        expect(missing, `terms of ${sid} not found in its lessons`).toEqual([]);
      });

      it('bank has ≥ 40 questions for the section', () => {
        expect(GCTI_BANK.filter((q) => q.id.startsWith(`gb-${sid}-`)).length).toBeGreaterThanOrEqual(40);
      });
    });
  }

  it.skipIf(GCTI_DEEPENED.length < 5)('when all five sections are deepened, every objective has ≥ 15 bank questions', () => {
    for (const o of GCTI_OBJECTIVES) {
      const n = GCTI_BANK.filter((q) => q.objectiveIds?.includes(o.id)).length;
      expect(n, o.id).toBeGreaterThanOrEqual(15);
    }
  });
});
