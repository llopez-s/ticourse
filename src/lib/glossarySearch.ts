import type { GlossaryEntry } from './types';

const fold = (value: string) => value.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();

export function glossaryMatches(entry: GlossaryEntry, query: string): boolean {
  const term = fold(query.trim());
  return !term || [entry.term, entry.ca, entry.def, ...(entry.aliases ?? [])]
    .some((value) => value !== undefined && fold(value).includes(term));
}
