import type { Question } from '../lib/types';
import { GCTI_OBJECTIVES } from './gcti-objectives';
import { SECURITY_OBJECTIVES } from './security/objectives';
import { TRACKS } from './tracks';

type Item = Pick<Question, 'id' | 'objectiveIds'>;
export type PublishedCourse = {
  lessons: string[];
  quizzes: { lesson: string; questions: Item[] }[];
};

type Finding = { lesson: string; issue: string; id?: string; target?: string };

// Compare the output to the same revision of the curriculum. Counts alone miss
// a replaced item, a moved question or an objective from a different syllabus.
export function checkReferences(published: PublishedCourse) {
  const errors: Finding[] = [];
  const flags: Finding[] = [];
  const tracks = Object.values(TRACKS);
  const modules = new Map(tracks.flatMap(track => track.modules.map(m => [m.id, m] as const)));
  const lessons = new Set<string>();
  for (const lesson of published.lessons) {
    if (lessons.has(lesson)) errors.push({ lesson, issue: 'duplicate lesson chunk' });
    if (!modules.has(lesson)) errors.push({ lesson, issue: 'unknown lesson' });
    lessons.add(lesson);
  }
  const banks = new Map<string, Item[]>();
  for (const { lesson, questions } of published.quizzes) {
    if (banks.has(lesson)) errors.push({ lesson, issue: 'duplicate quiz chunk' });
    if (!modules.get(lesson)?.quiz.length) errors.push({ lesson, issue: 'unexpected quiz' });
    banks.set(lesson, questions);
  }

  for (const { id, lessons: related } of SECURITY_OBJECTIVES) {
    for (const lesson of related) {
      if (!TRACKS.secplus.modules.some(m => m.id === lesson) || !lessons.has(lesson)) {
        errors.push({ lesson, id, issue: 'broken objective lesson link' });
      }
    }
  }

  for (const track of tracks) {
    const sections = new Set(track.sections.map(s => s.id));
    const objectives = track.id === 'gcti' ? GCTI_OBJECTIVES : SECURITY_OBJECTIVES;
    for (const { id: lesson, sectionId, quiz, objectives: goals } of track.modules) {
      if (!sections.has(sectionId)) errors.push({ lesson, issue: 'unknown section', target: sectionId });
      if (!lessons.has(lesson)) errors.push({ lesson, issue: 'missing lesson chunk' });
      if (!quiz.length) continue;
      const questions = banks.get(lesson);
      if (!questions) {
        errors.push({ lesson, issue: 'missing quiz chunk' });
        continue;
      }
      const expected = new Map(quiz.map(q => [q.id, q]));
      const actual = new Set(questions.map(q => q.id));
      for (const id of expected.keys()) {
        if (!actual.has(id)) errors.push({ lesson, id, issue: 'missing question' });
      }
      for (const { id, objectiveIds = [] } of questions) {
        const original = expected.get(id);
        if (!original) errors.push({ lesson, id, issue: 'unexpected question in lesson' });
        if (original && JSON.stringify(original.objectiveIds ?? []) !== JSON.stringify(objectiveIds)) {
          errors.push({ lesson, id, issue: 'changed objective links' });
        }
        // Redes and the optional 801 lessons use prose goals, not 701 codes.
        const usesCodes = track.id === 'gcti' || (track.id === 'secplus' && sectionId !== 'sp7');
        if (!objectiveIds.length) {
          if (usesCodes || !goals.some(goal => goal.trim())) {
            flags.push({ lesson, id, issue: 'no explicit objective' });
          } else {
            flags.push({ lesson, id, issue: 'lesson goals only, check alignment' });
          }
        }
        for (const target of objectiveIds) {
          if (!usesCodes || !objectives.some(o => o.id === target)) {
            errors.push({ lesson, id, target, issue: 'unknown objective for syllabus' });
          } else if (track.id === 'secplus' &&
            !SECURITY_OBJECTIVES.some(o => o.id === target && o.lessons.includes(lesson))) {
            flags.push({ lesson, id, target, issue: 'objective mapped to another lesson' });
          }
        }
      }
    }
  }
  return { errors, flags };
}
