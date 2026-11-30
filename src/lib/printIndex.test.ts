import { describe, expect, it } from 'vitest';
import { buildIndex } from './printIndex';
import type { Block, GlossaryEntry, Module } from './types';

const mod = (id: string, blocks: Block[], sectionId = 's1'): Module => ({
  id, sectionId, title: id, minutes: 5, objectives: [], blocks, quiz: [],
});
const g = (term: string): GlossaryEntry => ({ term, def: 'x', sectionId: 's1' });

describe('buildIndex', () => {
  it('finds a term case-insensitively as a whole word and cites the nearest heading above it', () => {
    const m = mod('s1m1', [
      { t: 'h', text: 'Niveles' },
      { t: 'p', md: 'The tactical level is about IOCs.' },
    ]);
    const idx = buildIndex([m], [g('Tactical'), g('tact')]);
    expect(idx).toHaveLength(1);
    expect(idx[0].refs).toEqual([{ moduleId: 's1m1', lesson: 'S1·L1', heading: 'Niveles' }]);
  });
  it('matches either the term before the parenthesis or the acronym inside it', () => {
    const m = mod('s1m1', [{ t: 'p', md: 'Use TLP here.' }]);
    const m2 = mod('s1m2', [{ t: 'p', md: 'The Traffic Light Protocol limits sharing.' }]);
    const [e] = buildIndex([m, m2], [g('TLP (Traffic Light Protocol)')]);
    expect(e.refs.map((r) => r.lesson)).toEqual(['S1·L1', 'S1·L2']);
  });
  it('lists one ref per lesson and drops terms with no hit', () => {
    const m = mod('s1m1', [
      { t: 'p', md: 'Diamond one.' },
      { t: 'h', text: 'Otra' },
      { t: 'p', md: 'Diamond two.' },
    ]);
    const idx = buildIndex([m], [g('Diamond'), g('Kill Chain')]);
    expect(idx.map((e) => e.term)).toEqual(['Diamond']);
    expect(idx[0].refs).toHaveLength(1);
    expect(idx[0].refs[0].heading).toBeNull();
  });
  it('ignores check, code and video blocks', () => {
    const m = mod('s1m1', [
      { t: 'code', text: 'Diamond' },
      { t: 'check', q: { id: 'q', q: 'Diamond?', choices: ['a', 'b'], answer: 0, explain: 'Diamond' } as never },
      { t: 'video', title: 'Diamond' } as never,
    ]);
    expect(buildIndex([m], [g('Diamond')])).toEqual([]);
  });
  it('sorts alphabetically', () => {
    const m = mod('s1m1', [{ t: 'p', md: 'zeta alpha' }]);
    expect(buildIndex([m], [g('zeta'), g('alpha')]).map((e) => e.term)).toEqual(['alpha', 'zeta']);
  });
  it('matches short acronyms case-sensitively but long forms case-insensitively', () => {
    const m = mod('s1m1', [{ t: 'p', md: 'Hay que ir al sitio.' }]);
    const m2 = mod('s1m2', [{ t: 'p', md: 'Una IR rápida; incident response manda.' }]);
    const [e] = buildIndex([m, m2], [g('IR (Incident Response)')]);
    expect(e.refs.map((r) => r.moduleId)).toEqual(['s1m2']);
  });
  it('escapes regex characters and finds hits inside heading blocks', () => {
    const m = mod('s1m1', [{ t: 'h', text: 'APT28+29 (2016) en detalle' }]);
    const [e] = buildIndex([m], [g('APT28+29 (2016)')]);
    expect(e.refs[0]).toMatchObject({ moduleId: 's1m1', heading: 'APT28+29 (2016) en detalle' });
  });
});
