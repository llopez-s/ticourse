import { describe, expect, it } from 'vitest';
import { TRACKS } from '../data/tracks';
import { createCourseSearch, searchCourse, projectSearch } from './courseSearch';

describe('course search', () => {
  it('reuses the index while matching across fields and preserving the first tied block', () => {
    const search = createCourseSearch({
      sections: [], labs: [], glossary: [],
      modules: [{
        id: 'networks', sectionId: 's1', title: 'Networks', minutes: 5, quiz: [],
        objectives: ['Routing'],
        blocks: [{ t: 'p', md: 'The first switch.' }, { t: 'p', md: 'The second switch.' }],
      }],
    });

    expect(search('routing switch')).toEqual([expect.objectContaining({
      to: '/learn/networks', excerpt: 'Routing', score: 5,
    })]);
    expect(search('switch')).toEqual([expect.objectContaining({
      to: '/learn/networks?block=0', excerpt: 'The first switch.', score: 3,
    })]);
    expect(search('routingswitch')).toEqual([]);
  });

  it('finds lesson prose and tables, linking to the matching block', () => {
    const prose = searchCourse(TRACKS.gcti, 'Sherman Kent');
    expect(prose.find((result) => result.key === 's1m1')?.to).toMatch(/^\/learn\/s1m1\?block=\d+$/);

    const table = searchCourse(TRACKS.gcti, '141.98.6.10');
    expect(table.find((result) => result.key === 's1m1')?.to).toMatch(/^\/learn\/s1m1\?block=\d+$/);
  });

  it('ignores case and accents and requires every search word', () => {
    const results = searchCourse(TRACKS.gcti, 'ANALISIS inteligencia');
    expect(results.length).toBeGreaterThan(0);
    expect(searchCourse(TRACKS.gcti, 'Sherman banana')).toEqual([]);
  });

  it('keeps results inside the selected track', () => {
    const results = searchCourse(TRACKS.secplus, 'compensating');
    expect(results.length).toBeGreaterThan(0);
    expect(results.every((result) => !result.key.startsWith('s1m'))).toBe(true);
    expect(results.some((result) => result.kind === 'glossary')).toBe(true);
  });

  it('finds Catalan glossary terms and links to their entry', () => {
    const results = searchCourse(TRACKS.opo, 'commutador');
    expect(results).toContainEqual(expect.objectContaining({
      kind: 'glossary', title: 'Conmutador (switch)',
      to: '/glossary?q=Conmutador%20(switch)',
    }));
  });
});

it.each(['opo', 'secplus', 'gcti'] as const)('searches every row during incremental preparation in %s', track => {
  const data = { name: track, rows: projectSearch(TRACKS[track]) };
  const expected = createCourseSearch(data);
  const partial = createCourseSearch(data);
  const warm = createCourseSearch(data);
  expect(partial.prepare(0)).toBe(false);
  expect(warm.prepare()).toBe(true);
  for (const q of ['DNS', 'DN', 'cifrado', 'análisis', 'analysis', 'TCP/IP', 'acceso remoto', 'zzz-no-match', 'DNS']) {
    const results = expected(q);
    expect(partial(q)).toEqual(results);
    expect(warm(q)).toEqual(results);
  }
  expect(partial.prepare(0)).toBe(true);
});
