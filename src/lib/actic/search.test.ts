import { describe, expect, it } from 'vitest';
import { MISSIONS, type Mission } from '../../data/actic/curriculum';
import { GLOSSARY } from '../../data/study-aids/actic';
import type { GlossaryEntry } from '../types';
import { selectActicSearch } from './search';

const mission: Mission = {
  id: 'm1',
  sectionId: 'ac1',
  code: '1',
  title: 'Catàleg',
  minutes: 30,
  goal: 'Objectiu general',
  base: 'Fonts',
  transfer: 'Revisió',
  file: 'fitxa',
  simulation: 'prova',
  aims: [
    {
      code: '1.1',
      title: 'Tria',
      page: 43,
      outcomes: [
        { key: 'a', type: 'P', action: 'PRIMERA acció' },
        { key: 'b', type: 'C', action: 'Segona acció', ai: true },
      ],
    },
  ],
};
const another: Mission = {
  ...mission,
  id: 'm2',
  sectionId: 'ac2',
  title: 'Dades',
  aims: [{ ...mission.aims[0], code: '2.1', title: 'Arxiu' }],
};
const missions = [mission, another] as const;
const entries: readonly GlossaryEntry[] = [
  { term: 'Zeta', def: 'Fonts', sectionId: 'ac1' },
  { term: 'Àlfa', def: 'Arxiu', sectionId: 'ac2', ca: 'Exclusiu', aliases: ['Sinònim'] },
  { term: 'Beta', def: 'Fonts', sectionId: 'ac1' },
];

describe('ACTIC search', () => {
  it('uses Catalan case/diacritic normalization and AND matching across fields', () => {
    const result = selectActicSearch(missions, entries, '  CATA\u0300LEG   fonts ', '', false);
    expect(result.targets.map(({ m, a }) => [m.id, a.code])).toEqual([['m1', '1.1']]);
    expect(result.terms).toEqual([]);
    expect(selectActicSearch(missions, entries, 'A\u0300LFA arxiu', '', true).terms).toEqual([entries[1]]);
    expect(selectActicSearch(missions, entries, 'exclusiu', '', true).terms).toEqual([]);
    expect(selectActicSearch(missions, entries, 'sinonim', '', true).terms).toEqual([]);
  });

  it('preserves mission order, Catalan glossary sorting, original references and fresh arrays', () => {
    const before = JSON.stringify([missions, entries]);
    const result = selectActicSearch(missions, entries, ' \t ', '', false);
    const repeated = selectActicSearch(missions, entries, '', '', false);
    expect(result.terms).toEqual([entries[1], entries[2], entries[0]]);
    expect(result.terms[0]).toBe(entries[1]);
    expect(result.targets.map(({ m }) => m.id)).toEqual(['m1', 'm2']);
    expect(result.targets[0].m).toBe(mission);
    expect(result.targets[0].a).toBe(mission.aims[0]);
    expect(result.targets[1].a).toBe(another.aims[0]);
    expect(result.terms).not.toBe(repeated.terms);
    expect(result.targets).not.toBe(repeated.targets);
    expect(result.targets[0]).not.toBe(repeated.targets[0]);
    expect(JSON.stringify([missions, entries])).toBe(before);
  });

  it('filters both kinds of result by area and suppresses targets in glossary mode', () => {
    const result = selectActicSearch(missions, entries, '', 'ac1', false);
    expect(result.targets.map(({ m }) => m.id)).toEqual(['m1']);
    expect(result.terms).toEqual([entries[2], entries[0]]);
    const glossary = selectActicSearch(missions, entries, '', 'ac2', true);
    expect(glossary.targets).toEqual([]);
    expect(glossary.terms).toEqual([entries[1]]);
    const missingArea = selectActicSearch(missions, entries, '', 'missing', false);
    expect(missingArea.terms).toEqual([]);
    expect(missingArea.targets).toEqual([]);
    const missingQuery = selectActicSearch(missions, entries, 'no hi és', '', false);
    expect(missingQuery.terms).toEqual([]);
    expect(missingQuery.targets).toEqual([]);
  });

  it('matches AI flags and keeps the first matching raw action or the mission goal', () => {
    const ai = selectActicSearch([mission], entries, 'IA', '', false);
    expect(ai.targets).toHaveLength(1);
    expect(mission.aims[0].outcomes.find((o) => ai.match(o.action))?.action ?? mission.goal).toBe(mission.goal);
    const actions = selectActicSearch([mission], entries, 'ACCIO', '', false);
    expect(mission.aims[0].outcomes.find((o) => actions.match(o.action))?.action).toBe('PRIMERA acció');
    const split = selectActicSearch([mission], entries, 'primera segona', '', false);
    expect(split.targets).toHaveLength(1);
    expect(mission.aims[0].outcomes.find((o) => split.match(o.action))?.action ?? mission.goal).toBe(mission.goal);
  });

  it('finds the real ACTIC objective code and accented glossary term', () => {
    const objective = selectActicSearch(MISSIONS, GLOSSARY, '1.3.2', '', false);
    expect(objective.targets.map(({ a }) => a.code)).toEqual(['1.3.2']);
    const glossary = selectActicSearch(MISSIONS, GLOSSARY, 'CERCA REPRODUIBLE', '', true);
    expect(glossary.terms.map((t) => t.term)).toEqual(['Cerca reproduïble']);
    expect(glossary.targets).toEqual([]);
  });
});
