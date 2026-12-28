import type { LabMeta } from '../data/labs';
import { blockText } from './lessonText';
import type { GlossaryEntry, Module, SectionMeta } from './types';

export interface SearchScope {
  sections: SectionMeta[];
  modules: Module[];
  labs: LabMeta[];
  glossary: GlossaryEntry[];
}

export interface CourseSearchResult {
  kind: 'lesson' | 'lab' | 'glossary' | 'section';
  key: string;
  title: string;
  section: string;
  excerpt: string;
  to: string;
  score: number;
}

interface SearchField {
  text: string;
  normalized: string;
  weight: number;
  to?: string;
}

type SearchItem = Omit<CourseSearchResult, 'score' | 'excerpt'>;

interface IndexedItem {
  item: SearchItem;
  fields: SearchField[];
  searchableText: string;
  excerptText: string;
}

const normalize = (value: string) =>
  value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLocaleLowerCase();

const clean = (value: string) => value.replace(/[*`_]/g, '').replace(/\s+/g, ' ').trim();

function excerpt(text: string, normalized: string, terms: string[]): string {
  let first = Infinity;
  for (const term of terms) {
    const at = normalized.indexOf(term);
    if (at >= 0 && at < first) first = at;
  }
  if (first === Infinity) return text.slice(0, 160) + (text.length > 160 ? '…' : '');
  const start = Math.max(0, first - 48);
  const end = Math.min(text.length, first + 112);
  return `${start > 0 ? '…' : ''}${text.slice(start, end).trim()}${end < text.length ? '…' : ''}`;
}

function indexField(text: string, weight: number, to?: string): SearchField {
  return { text, normalized: normalize(text), weight, to };
}

function indexItem(item: SearchItem, fields: SearchField[], excerptText: string): IndexedItem {
  return {
    item,
    fields,
    // Terms contain no whitespace, so a space keeps matches inside individual fields.
    searchableText: fields.map((field) => field.normalized).join(' '),
    excerptText,
  };
}

function buildIndex(scope: SearchScope): IndexedItem[] {
  const sectionLabels = new Map(scope.sections.map((section) => [section.id, `S${section.num} · ${section.short}`]));
  const items: IndexedItem[] = [];

  for (const section of scope.sections) {
    items.push(indexItem({
      kind: 'section', key: section.id, title: section.title, section: `S${section.num}`,
      to: `/section/${section.id}`,
    }, [
      indexField(`${section.title} ${section.short}`, 8),
      indexField(section.subtitle, 3),
    ], section.subtitle));
  }

  for (const mod of scope.modules) {
    const to = `/learn/${mod.id}`;
    items.push(indexItem({
      kind: 'lesson', key: mod.id, title: mod.title, section: sectionLabels.get(mod.sectionId) ?? '', to,
    }, [
      indexField(mod.title, 10),
      ...mod.objectives.map((text) => indexField(text, 5)),
      ...mod.blocks.map((block, index) => indexField(
        blockText(block), block.t === 'h' ? 6 : 3, `${to}?block=${index}`,
      )),
    ], mod.objectives[0] ?? mod.title));
  }

  for (const lab of scope.labs) {
    items.push(indexItem({
      kind: 'lab', key: lab.id, title: lab.title, section: sectionLabels.get(lab.sectionId) ?? '',
      to: `/lab/${lab.id}`,
    }, [
      indexField(lab.title, 8),
      indexField(`${lab.brief} ${lab.mission?.briefing ?? ''}`, 3),
    ], lab.brief));
  }

  for (const entry of scope.glossary) {
    items.push(indexItem({
      kind: 'glossary', key: `${entry.sectionId}-${entry.term}`, title: entry.term,
      section: sectionLabels.get(entry.sectionId) ?? '', to: `/glossary?q=${encodeURIComponent(entry.term)}`,
    }, [
      indexField([entry.term, entry.ca, ...(entry.aliases ?? [])].filter(Boolean).join(' '), 9),
      indexField(entry.def, 3),
    ], entry.def));
  }

  return items;
}

function countHits(text: string, terms: string[]): number {
  let hits = 0;
  for (const term of terms) {
    if (text.includes(term)) hits++;
  }
  return hits;
}

const kindOrder = { lesson: 0, section: 1, lab: 2, glossary: 3 };

export function projectSearch(scope: SearchScope) {
  return buildIndex(scope).map(({ item, fields, excerptText }) => ({
    item, excerptText, fields: fields.map(({ text, weight, to }) => ({ text, weight, to })),
  }));
}

export type SearchData = { name: string; rows: ReturnType<typeof projectSearch> };

/** Prepare this track on its first non-empty search and reuse it for subsequent queries. */
export function createCourseSearch(scope: SearchScope | SearchData) {
  let index: IndexedItem[] | undefined;
  let previous: { terms: string[]; matches: IndexedItem[] } | undefined;
  const excerpts = new Map<string, { text: string; normalized: string }>();

  // Build each row once. A query arriving early completes the same index
  // synchronously, so it always searches the full track in the original order.
  const partial: IndexedItem[] = [];
  function prepare(budget = Infinity) {
    if (index) return true;
    if (!('rows' in scope)) {
      index = buildIndex(scope);
      return true;
    }
    const stop = performance.now() + budget;
    while (partial.length < scope.rows.length) {
      const { item, fields, excerptText } = scope.rows[partial.length];
      partial.push(indexItem(item, fields.map(f => indexField(f.text, f.weight, f.to)), excerptText));
      if (budget !== Infinity && performance.now() >= stop) return false;
    }
    index = partial;
    return true;
  }

  function search(query: string): CourseSearchResult[] {
    const terms = [...new Set(normalize(query).trim().split(/\s+/).filter(Boolean))];
    if (terms.length === 0) return [];

    prepare();
    // A longer term can only match items that matched the substring already typed.
    const candidates = previous?.terms.every((part) => terms.some((term) => term.includes(part)))
      ? previous.matches
      : index!;
    const matches: IndexedItem[] = [];
    const results: CourseSearchResult[] = [];
    for (const candidate of candidates) {
      const { item, fields, searchableText, excerptText } = candidate;
      if (!terms.every((term) => searchableText.includes(term))) continue;
      matches.push(candidate);

      const titleHits = countHits(fields[0].normalized, terms);
      let best = 0;
      let bestScore = titleHits * fields[0].weight;
      for (let i = 1; i < fields.length; i++) {
        const { normalized, weight } = fields[i];
        // An equally ranked field keeps the earlier block or objective.
        if (weight * terms.length <= bestScore) continue;
        const score = countHits(normalized, terms) * weight;
        if (score > bestScore) {
          best = i;
          bestScore = score;
        }
      }

      const field = fields[best];
      // A lab's second field includes the mission briefing as well as the short brief.
      // Center the excerpt on terms matched by that field but missing from the brief.
      let labTerms: string[] | undefined;
      if (item.kind === 'lab' && best > 0) {
        const brief = normalize(excerptText);
        labTerms = terms.filter((term) =>
          !brief.includes(term) && field.normalized.includes(term)
        );
      }
      const rawExcerpt = (item.kind === 'lesson' && best > 0) || labTerms?.length
        ? field.text : excerptText;
      let prepared = excerpts.get(rawExcerpt);
      if (!prepared) {
        const text = clean(rawExcerpt);
        prepared = { text, normalized: normalize(text) };
        excerpts.set(rawExcerpt, prepared);
      }
      results.push({
        ...item,
        excerpt: excerpt(prepared.text, prepared.normalized, labTerms?.length ? labTerms : terms),
        to: field.to ?? item.to,
        score: bestScore + titleHits * 3,
      });
    }

    previous = { terms, matches };
    return results.sort((a, b) => b.score - a.score || kindOrder[a.kind] - kindOrder[b.kind] || a.title.localeCompare(b.title));
  }
  return Object.assign(search, { prepare });
}

/** Search only the chosen track's study material, with one result per item. */
export function searchCourse(scope: SearchScope, query: string): CourseSearchResult[] {
  return createCourseSearch(scope)(query);
}