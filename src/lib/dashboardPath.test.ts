import { describe, expect, it } from 'vitest';
import type { CatalogModule } from '../data/courseCatalog';
import { isOptionalSection } from '../data/examSections';
import { summarizeStudyPath } from './dashboardPath';
import { exemptActive, isDone } from './placement';
import { buildPlan } from './studyPlan';
import type { ProgressSnapshot } from './types';

const module = (id: string, sectionId = 's1', hasQuiz = true): CatalogModule =>
  ({ id, sectionId, title: id, minutes: 8, hasQuiz });
type StudyProgress = Pick<ProgressSnapshot, 'lessons' | 'exempt' | 'quizBest'>;
const grant = { status: 'exempt' as const, score: 90, via: 'fixture', at: '2026-12-01T10:00:00Z' };

describe('Dashboard study-path summary', () => {
  it('counts genuine reading before exemptions and keeps route and lowest-mark tie order', () => {
    const modules = [
      module('optional', 'sp7'),
      module('read'),
      module('convalidated'),
      module('no-quiz', 's1', false),
      module('unread'),
      module('untested'),
      module('revoked'),
      module('at-target'),
    ];
    const state: StudyProgress = {
      lessons: { read: true, 'no-quiz': true, untested: true, 'at-target': true },
      exempt: { read: grant, convalidated: grant, revoked: { ...grant, status: 'revoked' } },
      quizBest: { optional: 10, read: 40, convalidated: 40, 'no-quiz': 20, unread: 10, 'at-target': 80 },
    };
    expect(summarizeStudyPath(modules, state)).toEqual({
      total: 7,
      read: 4,
      exempt: 1,
      next: modules[4],
      untested: modules[5],
      weakest: { module: modules[1], best: 40 },
    });
  });

  it('gives the planner the new score even when the weakest lesson ID remains the same', () => {
    const modules = [module('same'), module('next')];
    const state: StudyProgress = { lessons: { same: true }, exempt: {}, quizBest: { same: 40 } };
    const plan = (progress: StudyProgress) => {
      const { weakest } = summarizeStudyPath(modules, progress);
      return buildPlan({
        budget: 10, examPrep: true, dueMistakes: 0, pendingMistakes: 0,
        cardsDue: 0, cardsFresh: 0, daysAway: null, lessonsDone: 1,
        lesson: { id: 'next', title: 'next', minutes: 8 },
        practice: weakest && { id: weakest.module.id, title: weakest.module.title, questions: 10, best: weakest.best },
      }).steps[0];
    };
    expect(plan(state)).toMatchObject({ kind: 'practice', to: '/quiz/same' });
    expect(plan(state).why).toContain('40 %');
    expect(plan({ ...state, quizBest: { same: 60 } })).toMatchObject({
      kind: 'practice', to: '/quiz/same', why: expect.stringContaining('60 %'),
    });
  });

  it('matches the previous ordered multi-pass definition with one ID read per main-path module', () => {
    const modules = Array.from({ length: 128 }, (_, i) =>
      module('m' + i, i % 9 === 0 ? 'sp7' : 's1', i % 5 !== 0));
    for (let trial = 0; trial < 64; trial++) {
      const state: StudyProgress = { lessons: {}, exempt: {}, quizBest: {} };
      for (let i = 0; i < modules.length; i++) {
        const { id } = modules[i];
        if ((i + trial) % 4 === 0) state.lessons[id] = true;
        if ((i * 3 + trial) % 5 === 0) state.exempt[id] = grant;
        if ((i + trial) % 7 === 0) state.exempt[id] = { ...grant, status: 'revoked' };
        if ((i * 7 + trial) % 3 !== 0) state.quizBest[id] = (i * 11 + trial * 13) % 101;
      }
      const main = modules.filter(m => !isOptionalSection(m.sectionId));
      const done = main.filter(m => isDone(state, m.id));
      const weakest = done.filter(m => m.hasQuiz && state.quizBest[m.id] !== undefined && state.quizBest[m.id] < 80)
        .sort((a, b) => state.quizBest[a.id] - state.quizBest[b.id])[0];
      const expected = {
        total: main.length,
        read: main.filter(m => state.lessons[m.id]).length,
        exempt: main.filter(m => !state.lessons[m.id] && exemptActive(state, m.id)).length,
        next: main.find(m => !isDone(state, m.id)),
        untested: done.find(m => m.hasQuiz && state.quizBest[m.id] === undefined),
        weakest: weakest && { module: weakest, best: state.quizBest[weakest.id] },
      };
      expect(summarizeStudyPath(modules, state)).toEqual(expected);
      let reads = 0;
      const observed = modules.map(m => ({ ...m, get id() { reads++; return m.id; } }));
      summarizeStudyPath(observed, state);
      expect(reads).toBe(main.length);
    }
  });
});
