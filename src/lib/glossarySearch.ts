import type { GlossaryEntry } from './types';

const fold = (value: string) => value.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();

export function glossaryMatches(entry: GlossaryEntry, query: string): boolean {
  const term = fold(query.trim());
  return !term || [entry.term, entry.ca, entry.def, ...(entry.aliases ?? [])]
    .some((value) => value !== undefined && fold(value).includes(term));
}

/** Fold reference text once, then fold only the query as the reader types. */
export function createGlossaryFilter(glossary: GlossaryEntry[]) {
  const rows = glossary.map((entry) => ({
    entry,
    terms: [entry.term, entry.ca, entry.def, ...(entry.aliases ?? [])]
      .filter((value): value is string => value !== undefined).map(fold),
  }));
  return (query: string, section: string | null) => {
    const term = fold(query.trim());
    return rows.filter(({ entry, terms }) =>
      (!section || entry.sectionId === section) && (!term || terms.some((value) => value.includes(term))),
    ).map(({ entry }) => entry);
  };
}
