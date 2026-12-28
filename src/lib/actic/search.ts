import type { Mission } from '../../data/actic/curriculum';
import type { GlossaryEntry } from '../types';

const norm = (s: string) =>
  s
    .toLocaleLowerCase('ca')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .trim();

/** Project the ACTIC search results without changing the order or identity of source records. */
export function selectActicSearch(
  missions: readonly Mission[],
  entries: readonly GlossaryEntry[],
  q: string,
  area: string,
  glossary: boolean,
) {
  const match = (s: string) =>
    norm(q)
      .split(/\s+/)
      .every((word) => norm(s).includes(word));
  const terms = entries.filter((t) => (!area || t.sectionId === area) && match(t.term + ' ' + t.def)).sort(
    (a, b) => a.term.localeCompare(b.term, 'ca'),
  );
  const targets = glossary
    ? []
    : missions.filter((m) => !area || area === m.sectionId)
        .flatMap((m) => m.aims.map((a) => ({ m, a })))
        .filter(({ m, a }) =>
          match(
            [
              m.title,
              m.goal,
              m.base,
              m.transfer,
              a.code,
              a.title,
              ...a.outcomes.map((o) => o.action + (o.ai ? ' IA' : '')),
            ].join(' '),
          ),
        );
  return { terms, targets, match };
}
