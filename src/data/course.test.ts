import { describe, expect, it } from 'vitest';
import quizLoaders from 'virtual:course-quiz-loaders';
import lessonLoaders from 'virtual:course-lesson-loaders';
import {
  ALL_MODULES,
  ALL_QUESTIONS,
  SECTIONS,
  examReadiness,
  labsOf,
  modulesOf,
  modulesOfTrack,
  nextLessonAfter,
  nextModule,
  placementBlockById,
  placementBlocks,
  questionsOf,
  sampleExam,
  sectionMastery,
  sectionsOf,
  supuestosOf,
  supuestoMetaById,
  trackOf,
} from './course';
import { COURSE_CATALOG } from './courseCatalog';
import { loadBossQuestions } from './courseBoss';
import * as catalog from './courseProgress';
import { LABS } from './labs';
import { TRACKS, TRACK_IDS } from './tracks';

const unique = (ids: string[]) => new Set(ids).size === ids.length;

describe('ids', () => {
  it('are globally unique', () => {
    expect(unique(SECTIONS.map((s) => s.id))).toBe(true);
    expect(unique(ALL_MODULES.map((m) => m.id))).toBe(true);
    expect(unique(ALL_QUESTIONS.map((q) => q.id))).toBe(true);
    expect(unique(LABS.map((l) => l.id))).toBe(true);
    expect(
      unique(TRACK_IDS.flatMap((t) => TRACKS[t].flashcards.map((c) => c.id))),
    ).toBe(true);
  });
});

describe('course catalog', () => {
  it('preserves the data and ordering used by overview routes', () => {
    for (const track of TRACK_IDS) {
      expect(catalog.sectionsOf(track)).toEqual(sectionsOf(track));
      expect(placementBlocks(track)).toEqual(TRACKS[track].placement);
      expect(COURSE_CATALOG[track].placement.map(({ id }) => id))
        .toEqual(placementBlocks(track).map(({ id }) => id));
      for (const meta of TRACKS[track].supuestos) {
        expect(catalog.supuestoMetaById(meta.id)).toEqual(supuestoMetaById(meta.id));
      }

      for (const section of sectionsOf(track)) {
        expect(catalog.sectionById(section.id)).toEqual(section);
        expect(catalog.modulesOf(section.id)).toEqual(modulesOf(section.id).map(
          ({ id, sectionId, title, minutes, quiz }) => ({ id, sectionId, title, minutes, hasQuiz: quiz.length > 0 }),
        ));
        expect(catalog.labsOf(section.id)).toEqual(labsOf(section.id).map(
          ({ id, sectionId, title, icon, minutes, xp, mission }) => ({
            id, sectionId, title, icon, minutes, xp, ...(mission && { mission: { n: mission.n } }),
          }),
        ));
        expect(catalog.supuestosOf(section.id)).toEqual(supuestosOf(section.id));
      }
    }

    expect(catalog.sectionById('missing-section')).toBeUndefined();
    expect(catalog.supuestoMetaById('missing-case')).toBeUndefined();
    expect(catalog.modulesOf('missing-section')).toEqual([]);
    expect(catalog.labsOf('missing-section')).toEqual([]);
  });
});

describe('lesson chunks', () => {
  it('provides a loader for every catalog lesson', () => {
    expect(Object.keys(lessonLoaders)).toEqual(ALL_MODULES.map((mod) => mod.id));
  });

  it.each(['s1m1', 'sp1m1', 'op1m1', 'sp7m1'])('preserves the projected content of %s', async (id) => {
    const mod = ALL_MODULES.find((lesson) => lesson.id === id)!;
    const { default: content } = await lessonLoaders[id]();
    expect(content.objectives).toEqual(mod.objectives);
    expect(content.blocks).toEqual(mod.blocks);
    expect(content).not.toHaveProperty('quiz');
    if (id === 'sp1m1') {
      expect(content.study?.application?.length).toBeGreaterThan(0);
      expect(Object.keys(content.study?.videos ?? {})).not.toHaveLength(0);
    } else if (id === 'sp7m1') {
      expect(content.study?.application).toEqual([]);
    } else {
      expect(content.study).toBeUndefined();
    }
  });

  it('preserves lesson order and optional-section navigation', () => {
    for (const track of TRACK_IDS) {
      for (const mod of modulesOfTrack(track)) {
        const metadata = catalog.moduleById(mod.id)!;
        expect(catalog.nextLessonAfter(track, metadata)?.id).toBe(nextLessonAfter(track, mod)?.id);
      }
    }
  });
});

describe('track scoping', () => {
  it('maps sections to tracks', () => {
    expect(trackOf('s1')).toBe('gcti');
    expect(trackOf('sp1')).toBe('secplus');
    expect(trackOf('nope')).toBe('gcti');
    expect(sectionsOf('secplus').map((s) => s.id)).toEqual([
      'sp1',
      'sp2',
      'sp3',
      'sp4',
      'sp5',
      'sp6',
      'sp7',
    ]);
    expect(modulesOfTrack('gcti').every((m) => /^s\d/.test(m.id))).toBe(true);
    expect(modulesOfTrack('secplus').every((m) => m.id.startsWith('sp'))).toBe(
      true,
    );
  });

  it('nextModule respects the track', () => {
    const s = { lessons: { s1m1: true }, exempt: {} };
    expect(nextModule('gcti', s)?.id).toBe('s1m2');
    expect(
      nextModule('secplus', { lessons: {}, exempt: {} })?.id.startsWith('sp'),
    ).toBe(true);
  });

  it('examReadiness ignores sections without modules', () => {
    const empty = { lessons: {}, quizBest: {}, labs: {}, bosses: {}, exempt: {} };
    expect(examReadiness('gcti', empty)).toBe(0);
    // Master every Security+ section that has modules; empty ones must not
    // drag the mean down.
    const spMods = modulesOfTrack('secplus');
    const withContent = new Set(spMods.map((m) => m.sectionId));
    const done = {
      lessons: Object.fromEntries(spMods.map((m) => [m.id, true])),
      quizBest: Object.fromEntries(spMods.map((m) => [m.id, 100])),
      labs: Object.fromEntries(
        LABS.filter((l) => withContent.has(l.sectionId)).map((l) => [l.id, true]),
      ),
      bosses: Object.fromEntries([...withContent].map((id) => [id, 100])),
      exempt: {},
    };
    expect(examReadiness('secplus', done)).toBe(100);
  });
});

describe('sampleExam', () => {
  it('returns n questions weighted by domain for gcti', () => {
    const qs = sampleExam('gcti', 25, 'seed');
    expect(qs).toHaveLength(25);
    for (const d of TRACKS.gcti.domains) {
      expect(qs.filter((q) => q.domain === d)).toHaveLength(5);
    }
  });

  it('skips empty domains and caps at what exists', () => {
    const qs = sampleExam('secplus', 30, 'seed');
    const available = modulesOfTrack('secplus').flatMap((m) => m.quiz).length;
    expect(qs.length).toBe(Math.min(30, available));
    expect(qs.every((q) => TRACKS.secplus.domains.includes(q.domain))).toBe(
      true,
    );
    expect(new Set(qs.map((q) => q.id)).size).toBe(qs.length);
  });

  it('redistributes shortfall when a domain is short', () => {
    // 50 GCTI questions with equal weights → 10 per domain; every domain has ≥10
    const qs = sampleExam('gcti', 50, 'seed2');
    expect(qs).toHaveLength(50);
  });

  it('draws the reserved bank before the lesson quizzes', () => {
    const bank = new Set((TRACKS.gcti.examBank ?? []).map((q) => q.id));
    expect(bank.size).toBeGreaterThan(0);
    const quizIds = new Set(modulesOfTrack('gcti').flatMap((m) => m.quiz.map((q) => q.id)));
    // The bank is only worth having if none of it is in a lesson quiz.
    expect([...bank].filter((id) => quizIds.has(id))).toEqual([]);
    // 25 questions, 5 per domain: the GCTI bank has more than 5 per domain.
    const qs = sampleExam('gcti', 25, 'bank');
    expect(qs.every((q) => bank.has(q.id))).toBe(true);
    // A full mock tops up from the quizzes once a domain's bank runs out.
    const big = sampleExam('gcti', 100, 'bank');
    expect(big).toHaveLength(100);
    expect(new Set(big.map((q) => q.id)).size).toBe(100);
    expect(big.some((q) => quizIds.has(q.id))).toBe(true);
  });

  it('opo: mixes every block and returns unique ids', () => {
    const t = TRACKS.opo;
    const qs = sampleExam('opo', t.exam.full.n, 'opo');
    expect(qs).toHaveLength(t.exam.full.n);
    expect(new Set(qs.map((q) => q.id)).size).toBe(qs.length);
    for (const d of t.domains) expect(qs.some((q) => q.domain === d), d).toBe(true);
  });

  it('is deterministic for a seed', () => {
    expect(sampleExam('gcti', 10, 'x').map((q) => q.id)).toEqual(
      sampleExam('gcti', 10, 'x').map((q) => q.id),
    );
  });
});

const emptyProg = {
  lessons: {} as Record<string, boolean>,
  quizBest: {} as Record<string, number>,
  labs: {} as Record<string, boolean>,
  bosses: {} as Record<string, number>,
  exempt: {} as Record<string, import('../lib/types').ExemptEntry>,
};

describe('placement lookups', () => {
  it('every placement block points at a real section of its own track', () => {
    for (const t of TRACK_IDS) {
      for (const b of placementBlocks(t)) {
        expect(trackOf(b.sectionId), b.id).toBe(t);
        expect(placementBlockById(b.id), b.id).toBe(b);
      }
    }
  });

  it('returns undefined for an unknown block', () => {
    expect(placementBlockById('pl-nope')).toBeUndefined();
  });
});

describe('mastery with exemptions', () => {
  const ids = modulesOfTrack('secplus')
    .filter((m) => m.sectionId === 'sp1')
    .map((m) => m.id);

  const exemptAll = (score: number) => {
    const exempt: Record<string, import('../lib/types').ExemptEntry> = {};
    for (const id of ids) {
      exempt[id] = { status: 'exempt', at: '2026-09-05T10:00:00.000Z', via: 'pl-sp1', score };
    }
    return { ...emptyProg, exempt };
  };

  it('a fully exempted section scores above nothing and below full mastery', () => {
    const before = sectionMastery('sp1', emptyProg);
    const after = sectionMastery('sp1', exemptAll(83));
    expect(before).toBe(0);
    expect(after).toBeGreaterThan(before);
    expect(after).toBeLessThan(100);
  });

  it('credits the quiz with the block score, not with 100', () => {
    expect(sectionMastery('sp1', exemptAll(100))).toBeGreaterThan(
      sectionMastery('sp1', exemptAll(83)),
    );
  });

  it('a real quiz score beats a lower exemption instead of being dragged down', () => {
    const quizBest: Record<string, number> = {};
    for (const id of ids) quizBest[id] = 100;
    // 100% quizzes under an 83% exemption must score exactly as 100% quizzes
    // do: sectionMastery takes the max, so convalidating never demotes work
    // the learner genuinely earned.
    expect(sectionMastery('sp1', { ...exemptAll(83), quizBest })).toBe(
      sectionMastery('sp1', { ...exemptAll(100), quizBest }),
    );
  });

  it('a revoked exemption counts for nothing', () => {
    const revoked = exemptAll(83);
    for (const id of ids) revoked.exempt[id].status = 'revoked';
    expect(sectionMastery('sp1', revoked)).toBe(0);
  });
});

describe('nextModule skips convalidated theory', () => {
  it('lands on the first module that is neither studied nor exempt', () => {
    const ids = modulesOfTrack('secplus').map((m) => m.id);
    const s = {
      lessons: { [ids[0]]: true },
      exempt: {
        [ids[1]]: {
          status: 'exempt' as const,
          at: '2026-09-05T10:00:00.000Z',
          via: 'pl-sp1',
          score: 90,
        },
      },
    };
    expect(nextModule('secplus', s)?.id).toBe(ids[2]);
  });
});

describe('quiz chunks', () => {
  it('only exposes modules with a quiz', () => {
    expect(Object.keys(quizLoaders).sort()).toEqual(ALL_MODULES.filter(m => m.quiz.length).map(m => m.id).sort());
  });
  it.each(['s1m1', 'op1m1', 'sp1m1', 'sp7m1'])('preserves %s including explanations', async id => {
    expect((await quizLoaders[id]()).default).toEqual(ALL_MODULES.find(m => m.id === id)?.quiz);
  });
});

// Bosses reuse lesson chunks; preserve exact order and the full question data.
it('loads only the ordered quiz pool for each non-ACTIC boss section', async () => {
  for (const section of SECTIONS.filter((s) => s.boss && s.track !== 'actic')) {
    expect(await loadBossQuestions(section.id)).toEqual(questionsOf(section.id));
  }
  expect(await loadBossQuestions('missing-section')).toEqual([]);
});
