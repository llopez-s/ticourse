import { beforeAll, describe, expect, it } from 'vitest';
import exam from 'virtual:course-exam-loaders';
import search from 'virtual:course-search-loaders';
import { TRACKS, TRACK_IDS } from './tracks';
import { sampleExam } from './course';
import { planScope, sampleScope } from './examSample';
import { createCourseSearch } from '../lib/courseSearch';

describe.each(TRACK_IDS)('search projection for %s', (id) => {
  let full: ReturnType<typeof createCourseSearch>;
  let projected: ReturnType<typeof createCourseSearch>;
  beforeAll(async () => {
    full = createCourseSearch(TRACKS[id]);
    projected = createCourseSearch((await search[id]()).default);
  });

  const queries = ['red', 'redes', 'risk', 'DNS', 'análisis', 'seguridad', 'de red', 'zzzxxyy'];
  if (id === 'actic') queries.push('reserves', 'dades', 'préstec', 'autoria', '1.3.2');
  it.each(queries)('preserves ranked results and block links for %s', (q) => {
    const matches = projected(q);
    expect(matches).toEqual(full(q));
    if (id === 'actic' && q === 'reserves') {
      expect(matches.some((m) => m.to.startsWith('/learn/ac1m3'))).toBe(true);
    }
  });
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
