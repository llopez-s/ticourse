import { describe, expect, it } from 'vitest';
import { glossaryMatches } from './glossarySearch';
import { createCourseSearch, projectSearch } from './courseSearch';

const entry = {
  term: 'Registro de actividad', ca: 'Registre d’activitat',
  def: 'Histórico de cambios', sectionId: 's1', aliases: ['diario operativo'],
};

describe('glossary lookup', () => {
  it('finds accent-free and decomposed input without broadening unrelated terms', () => {
    expect(glossaryMatches(entry, ' HISTORICO ')).toBe(true);
    expect(glossaryMatches(entry, 'histo\u0301rico')).toBe(true);
    expect(glossaryMatches(entry, 'registro')).toBe(true);
    expect(glossaryMatches(entry, 'd’activitat')).toBe(true);
    expect(glossaryMatches(entry, 'impuestos')).toBe(false);
  });

  it('finds author-supplied aliases in both glossary and projected course index', () => {
    expect(glossaryMatches(entry, 'diario operativo')).toBe(true);
    const scope = { sections: [], modules: [], labs: [], glossary: [entry] };
    const prebuilt = { name: 'fixture', rows: projectSearch(scope) };
    for (const search of [createCourseSearch(scope), createCourseSearch(prebuilt)]) {
      expect(search('diario operativo')).toEqual([expect.objectContaining({
        kind: 'glossary', title: entry.term, to: '/glossary?q=Registro%20de%20actividad',
      })]);
    }
  });
});
