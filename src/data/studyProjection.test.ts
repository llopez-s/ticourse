import { expect, it } from 'vitest';
import exam from 'virtual:course-exam-loaders';
import search from 'virtual:course-search-loaders';
import { TRACKS, TRACK_IDS } from './tracks';
import { sampleExam } from './course';
import { planScope, sampleScope } from './examSample';
import { createCourseSearch } from '../lib/courseSearch';

it.each(TRACK_IDS)('preserves ranked results and block links for %s', async id => {
  const full = createCourseSearch(TRACKS[id]);
  const projected = createCourseSearch((await search[id]()).default);
  for (const q of ['red', 'redes', 'risk', 'DNS', 'análisis', 'seguridad', 'de red', 'zzzxxyy'])
    expect(projected(q)).toEqual(full(q));
});

it.each(['opo', 'gcti'] as const)('preserves the complete draws for %s', async id => {
  const scope = (await exam[id]()).default;
  for (const n of [scope.exam.sprint.n, scope.exam.full.n])
    for (const seed of ['first', 'retry'])
      expect(sampleScope(scope, n, seed)).toEqual(sampleExam(id, n, seed));
  expect(Object.keys(exam).sort()).toEqual(['gcti', 'opo']);
});

it.each(['opo','gcti'] as const)('ships only the lesson pools used in a real %s draw', async id => {
  const scope = (await exam[id]()).default;
  const full = TRACKS[id];
  const sizes = [scope.exam.sprint.n, scope.exam.full.n];
  const needed = new Set(sizes.flatMap(n=>planScope(full,n))
    .filter(p=>p.take>p.bank.length).map(p=>p.d));
  const lessonQuestions = scope.modules.flatMap(m=>m.quiz);
  expect(lessonQuestions).toEqual(full.modules.flatMap(m=>m.quiz).filter(q=>needed.has(q.domain)));
  expect(scope.examBank).toEqual(full.examBank);
  expect(lessonQuestions.length).toBeLessThan(full.modules.flatMap(m=>m.quiz).length);
  for (const n of sizes) {
    const distribution = (t: typeof scope) => planScope(t,n).map(p=>[p.d,p.capacity,p.take]);
    expect(distribution(scope)).toEqual(distribution(full));
  }
});
