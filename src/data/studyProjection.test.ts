import { expect, it } from 'vitest';
import exam from 'virtual:course-exam-loaders';
import search from 'virtual:course-search-loaders';
import { TRACKS, TRACK_IDS } from './tracks';
import { sampleExam } from './course';
import { sampleScope } from './examSample';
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
