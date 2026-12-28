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

  it('shows the matching text when a result was found in the additional lab briefing', () => {
    const scope = {
      sections: [], modules: [], glossary: [],
      labs: [{
        id: 'practice', sectionId: 's1', title: 'Practice', icon: 'book', minutes: 5, xp: 1,
        kind: 'order' as const, brief: 'A short introduction.',
        mission: { n: 1, briefing: 'A synthetic exercise about planets and telescopes.' },
      }],
    };
    for (const search of [createCourseSearch(scope), createCourseSearch({ name: 'synthetic', rows: projectSearch(scope) })]) {
      expect(search('telescopes')).toEqual([expect.objectContaining({
        key: 'practice', to: '/lab/practice', score: 3,
        excerpt: '…duction. A synthetic exercise about planets and telescopes.',
      })]);
      expect(search('introduction')).toEqual([expect.objectContaining({
        key: 'practice', to: '/lab/practice', score: 3, excerpt: 'A short introduction.',
      })]);
      expect(search('practice')).toEqual([expect.objectContaining({
        key: 'practice', to: '/lab/practice', score: 11, excerpt: 'A short introduction.',
      })]);
    }
  });

  it('centers a long lab excerpt on the missing briefing match, not an earlier brief term', () => {
    const scope = {
      sections: [], modules: [], glossary: [],
      labs: [{
        id: 'practice', sectionId: 's1', title: 'Practice', icon: 'book', minutes: 5, xp: 1,
        kind: 'order' as const, brief: 'A short simple introduction.',
        mission: { n: 1, briefing: 'Ordinary background. '.repeat(20) + 'This part is about telescopes.' },
      }],
    };
    for (const search of [createCourseSearch(scope), createCourseSearch({ name: 'synthetic', rows: projectSearch(scope) })]) {
      const [combined] = search('short telescopes');
      expect(combined).toMatchObject({ to: '/lab/practice', score: 6 });
      expect(combined.excerpt).toContain('telescopes');
      expect(combined.excerpt.startsWith('…')).toBe(true);
      // The title-only word cannot justify substituting the combined lab field.
      expect(search('practice short simple introduction')).toEqual([expect.objectContaining({
        to: '/lab/practice', score: 12, excerpt: 'A short simple introduction.',
      })]);
    }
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
