import { expect, it } from 'vitest';
import { checkReferences, type PublishedCourse } from './feedbackReferences';
import { TRACKS } from './tracks';

function sample(): PublishedCourse {
  const modules = Object.values(TRACKS).flatMap(t => t.modules);
  return {
    lessons: modules.map(m => m.id),
    quizzes: modules.filter(m => m.quiz.length).map(m => ({
      lesson: m.id,
      questions: m.quiz.map(({ id, objectiveIds }) => ({ id, objectiveIds })),
    })),
  };
}

it('accepts lessons without quizzes and distinguishes prose goals from missing objectives', () => {
  const { errors, flags } = checkReferences(sample());
  expect(errors).toEqual([]);
  expect(flags).toContainEqual({ lesson: 'op2m4', id: 'op2m4q1', issue: 'lesson goals only, check alignment' });
  expect(flags.some(f => f.lesson === 'sp7m7' && f.issue === 'no explicit objective')).toBe(false);
});

it('detects an absent quiz even when its lesson still exists', () => {
  const data = sample();
  data.quizzes = data.quizzes.filter(q => q.lesson !== 'op2m4');
  expect(checkReferences(data).errors).toEqual([{ lesson: 'op2m4', issue: 'missing quiz chunk' }]);
});

it('detects a broken objective and a replacement without relying on the total count', () => {
  const data = sample();
  const questions = data.quizzes.find(q => q.lesson === 's1m1')!.questions;
  questions[0].objectiveIds = ['GCTI-999'];
  const old = questions[1].id;
  questions[1].id = 's1m1q999';
  const { errors } = checkReferences(data);
  expect(errors).toContainEqual({ lesson: 's1m1', id: old, issue: 'missing question' });
  expect(errors).toContainEqual({ lesson: 's1m1', id: 's1m1q999', issue: 'unexpected question in lesson' });
  expect(errors).toContainEqual({ lesson: 's1m1', id: questions[0].id, target: 'GCTI-999', issue: 'unknown objective for syllabus' });
});

it('checks reverse links and rejects a 701 code in an 801 supplement', () => {
  const data = sample();
  data.lessons = data.lessons.filter(id => id !== 'sp1m1');
  data.quizzes.find(q => q.lesson === 'sp7m7')!.questions[0].objectiveIds = ['1.1'];
  const { errors } = checkReferences(data);
  expect(errors).toContainEqual({ lesson: 'sp1m1', id: '1.1', issue: 'broken objective lesson link' });
  expect(errors.some(e => e.lesson === 'sp7m7' && e.issue === 'unknown objective for syllabus')).toBe(true);
});
