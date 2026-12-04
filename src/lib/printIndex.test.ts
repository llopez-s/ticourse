import { describe, expect, it } from 'vitest';
import { createElement } from 'react';
import { renderToString } from 'react-dom/server';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { buildIndex } from './printIndex';
import PrintSectionPage from '../pages/PrintSectionPage';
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

describe('term index: qualifiers, lists and aliases', () => {
  it('a parenthesised qualifier is not an alias: «Timely (ICD 203)» does not hit a block that only says ICD 203', () => {
    const m = mod('s1m1', [{ t: 'p', md: 'ICD 203 sets the standards.' }]);
    const m2 = mod('s1m2', [{ t: 'p', md: 'A timely product reaches the reader.' }]);
    const idx = buildIndex([m, m2], [g('Timely (ICD 203)'), g('Offense (Sliding Scale)'), g('Distribution level (MISP)')]);
    expect(idx.map((e) => e.term)).toEqual(['Timely (ICD 203)']);
    expect(idx[0].refs.map((r) => r.moduleId)).toEqual(['s1m2']);
  });
  it('a product name in parentheses qualifies, an acronym expands', () => {
    const m = mod('s1m1', [{ t: 'p', md: 'MISP syncs events.' }]);
    expect(buildIndex([m], [g('Distribution level (MISP)')])).toEqual([]);
    const m2 = mod('s1m2', [{ t: 'p', md: 'The CEO decides.' }, { t: 'p', md: 'Chief Executive Officer too.' }]);
    expect(buildIndex([m2], [g('CEO (Chief Executive Officer)')])[0].refs).toHaveLength(1);
  });
  it('splits «/» and «→» lists: words need every part in the lesson, acronyms any part', () => {
    const only = mod('s1m1', [{ t: 'p', md: 'Data is everywhere.' }]);
    const all = mod('s1m2', [{ t: 'p', md: 'Data, information and intelligence differ.' }]);
    const [e] = buildIndex([only, all], [g('Data / Information / Intelligence')]);
    expect(e.refs.map((r) => r.moduleId)).toEqual(['s1m2']);
    const sig = mod('s1m3', [{ t: 'p', md: 'ELINT intercepts radar.' }]);
    expect(buildIndex([sig], [g('COMINT / ELINT / FISINT')])).toHaveLength(1);
    const flow = mod('s1m4', [{ t: 'p', md: 'Revealed, then matured, then utilized.' }]);
    expect(buildIndex([flow], [g('Revealed → matured → utilized')])).toHaveLength(1);
  });
  it('uses glossary aliases', () => {
    const m = mod('s1m1', [{ t: 'p', md: 'La ventaja del defensor es el terreno.' }]);
    expect(buildIndex([m], [g("Defender's advantage")])).toEqual([]);
    const [e] = buildIndex([m], [{ ...g("Defender's advantage"), aliases: ['ventaja del defensor'] }]);
    expect(e.refs[0].moduleId).toBe('s1m1');
  });
  it('keeps Unicode case folding and whole-word boundaries through the anchor scan', () => {
    const m = mod('s1m1', [
      { t: 'h', text: 'Substring' },
      { t: 'p', md: 'ékey, ſcalex, and αδέλτα.' },
      { t: 'h', text: 'Whole term' },
      { t: 'p', md: 'Key, ſcale, and ΔΈΛΤΑ.' },
    ]);
    const index = buildIndex([m], [g('key'), g('scale'), g('δέλτα')]);
    expect(index).toHaveLength(3);
    expect(index.map((entry) => entry.refs[0].heading)).toEqual([
      'Whole term', 'Whole term', 'Whole term',
    ]);
  });
  it('prefers a single alias even when a grouped term appears under an earlier heading', () => {
    const m = mod('s1m1', [
      { t: 'h', text: 'First' },
      { t: 'p', md: 'Start with data.' },
      { t: 'h', text: 'Second' },
      { t: 'p', md: 'Use it to produce insight.' },
      { t: 'h', text: 'Third' },
      { t: 'p', md: 'Document the evidence.' },
    ]);
    const term = g('Data / insight');
    expect(buildIndex([m], [term])[0].refs[0].heading).toBe('First');
    expect(buildIndex([m], [{ ...term, aliases: ['Evidence'] }])[0].refs[0].heading).toBe('Third');
  });
});

describe('/print/index route', () => {
  const render = (path: string, route: string, indexOnly = false) =>
    renderToString(
      createElement(
        MemoryRouter,
        { initialEntries: [path] },
        createElement(Routes, null, createElement(Route, { path: route, element: createElement(PrintSectionPage, { indexOnly }) })),
      ),
    );
  it('the static route renders the whole-track index, not «Sección no encontrada»', () => {
    const html = render('/print/index', '/print/index', true);
    expect(html).toContain('Índice de términos · GCTI');
    expect(html).not.toContain('Sección no encontrada');
  });
  it('/print/:sectionId still renders a section, and a non-GCTI section is not found', () => {
    expect(render('/print/s1', '/print/:sectionId')).toMatch(/Sección\s*(<!-- -->)?\s*1/);
    expect(render('/print/sp1', '/print/:sectionId')).toContain('Sección no encontrada');
  });
});
