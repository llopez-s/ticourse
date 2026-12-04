import type { GlossaryEntry, Module } from './types';
import { blockText } from './lessonText';

export interface IndexRef {
  moduleId: string;
  /** «S1·L3» */
  lesson: string;
  heading: string | null;
}
export interface IndexEntry {
  term: string;
  refs: IndexRef[];
}

const SEARCHED = new Set(['p', 'h', 'list', 'table', 'callout', 'quote']);

const escapeRe = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

/** Short all-caps acronyms (IR, TIP, PE) match case-sensitively, so «ir» in Spanish prose is not a hit. */
const isAcronym = (v: string) => v.length <= 4 && v === v.toUpperCase() && v !== v.toLowerCase();

/** One token with at least two capitals («TLP», «pDNS», «CEO»), optionally with a number («ICD 203», «JP 2-0»). */
/** An acronym on its own, without a number: the only shape a parenthesis can have to count as an expansion. */
const ACRONYM_TOKEN = /^(?=(?:.*[A-Z]){2})[A-Za-z0-9+&]{2,10}$/;
const ACRONYM_LIKE = /^(?=(?:.*[A-Z]){2})[A-Za-z0-9+&]{2,10}(?: [\d][\d.-]*)?$/;
/** Product names in parentheses qualify a term, they are not its acronym. */
const QUALIFIERS = new Set(['MISP', 'YARA', 'Maltego', 'STIX', 'TAXII']);

/** «A / B / C» and «A → B → C» are lists of parts. */
const splitParts = (s: string) =>
  s.split(/\s+\/\s+|\s*→\s*/).map((v) => v.trim()).filter(Boolean);

interface Matchers {
  /** Any one of these in a block is a hit. */
  singles: string[];
  /** Every part of a set must appear in the lesson (generic words like «Data» are not a hit alone). */
  sets: string[][];
}

/**
 * «TLP (Traffic Light Protocol)» matches «TLP» and «Traffic Light Protocol» (an acronym and its expansion).
 * Any other parenthesis is a qualifier («Timely (ICD 203)», «Offense (Sliding Scale)»): only the head is matched,
 * so the qualifier alone never produces a hit.
 */
function termMatchers(term: string, aliases: string[] = []): Matchers {
  const m = term.match(/^(.*?)\s*\(([^)]+)\)\s*(.*)$/);
  const out: Matchers = { singles: [], sets: [] };
  const addHead = (head: string) => {
    const parts = splitParts(head);
    if (parts.length > 1) {
      // Lists of acronyms (COMINT / ELINT / FISINT) are each distinctive; lists of words are only a hit together.
      if (parts.every((p) => ACRONYM_LIKE.test(p))) out.singles.push(...parts);
      else out.sets.push(parts);
    } else if (parts.length === 1) out.singles.push(parts[0]);
  };
  if (!m) addHead(term);
  else {
    const head = (m[1] + (m[3] ? ` ${m[3]}` : '')).trim();
    const inner = m[2].trim();
    const headParts = splitParts(m[1]);
    const acronymSide = headParts.every((p) => ACRONYM_LIKE.test(p)) || ACRONYM_TOKEN.test(inner);
    addHead(head);
    if (acronymSide && !QUALIFIERS.has(inner)) {
      addHead(inner);
      if (m[3]) addHead(`${inner} ${m[3]}`);
    }
  }
  for (const a of aliases) addHead(a);
  out.singles = out.singles.filter((v) => v.length >= 2);
  out.sets = out.sets.map((p) => p.filter((v) => v.length >= 2)).filter((p) => p.length);
  return out;
}

const makeTest = (v: string) => {
  const re = new RegExp(`(?<![\\p{L}\\p{N}])${escapeRe(v)}(?![\\p{L}\\p{N}])`, isAcronym(v) ? 'u' : 'iu');
  return (text: string) => re.test(text);
};

// Unicode case-insensitive ASCII letters include K and ſ.
const ANCHOR_WORD = /[a-z0-9]+/giu;
const anchorKey = (word: string) => word.toLowerCase().replace(/ſ/g, 's');

function selectAnchor(literal: string): string {
  let anchor = '';
  for (const word of literal.match(ANCHOR_WORD) ?? []) {
    if (word.length > anchor.length) anchor = word;
  }
  return anchorKey(anchor);
}

/** Lesson label «S{n}·L{pos}»: section number from the id, position among its lessons in `modules`. */
export function lessonLabels(modules: Module[]): Map<string, string> {
  const pos = new Map<string, number>();
  const out = new Map<string, string>();
  for (const m of modules) {
    const n = (pos.get(m.sectionId) ?? 0) + 1;
    pos.set(m.sectionId, n);
    out.set(m.id, `S${m.sectionId.replace(/\D/g, '') || '?'}·L${n}`);
  }
  return out;
}

/** Alphabetical term index: where each glossary term appears in the lessons' prose. */
export function buildIndex(modules: Module[], glossary: GlossaryEntry[]): IndexEntry[] {
  interface Location {
    text: string;
    heading: string | null;
    moduleIndex: number;
    sequence: number;
  }
  const terms = glossary.map(({ term, aliases }) => ({ term, ...termMatchers(term, aliases) }));
  if (!modules.length || !terms.some(({ singles, sets }) => singles.length || sets.length)) return [];
  const labels = lessonLabels(modules);
  const anchors = new Map<string, string>();
  const postings = new Map<string, Location[]>();
  for (const { singles, sets } of terms) {
    for (const literal of [...singles, ...sets.flat()]) {
      if (anchors.has(literal)) continue;
      const anchor = selectAnchor(literal);
      anchors.set(literal, anchor);
      if (anchor && !postings.has(anchor)) postings.set(anchor, []);
    }
  }
  // An ASCII run in a matching literal must occur as a whole ASCII run in the
  // block. Keep the original regexp to handle its full literal and boundaries.
  const scan = postings.size
    ? new RegExp('(?<![a-z0-9])(?:' + [...postings.keys()].join('|') + ')(?![a-z0-9])', 'giu')
    : null;
  const all: Location[] = [];
  modules.forEach((mod, moduleIndex) => {
    let heading: string | null = null;
    for (const b of mod.blocks) {
      if (b.t === 'h') heading = b.text;
      if (!SEARCHED.has(b.t)) continue;
      const location = { text: blockText(b), heading, moduleIndex, sequence: all.length };
      all.push(location);
      for (const word of (scan && location.text.match(scan)) ?? []) {
        const occurrences = postings.get(anchorKey(word))!;
        if (occurrences[occurrences.length - 1] !== location) occurrences.push(location);
      }
    }
  });
  const matcherCache = new Map<string, Map<number, Location>>();
  function firstMatches(literal: string): Map<number, Location> {
    let matches = matcherCache.get(literal);
    if (matches) return matches;
    matches = new Map();
    matcherCache.set(literal, matches);
    const test = makeTest(literal);
    const anchor = anchors.get(literal)!;
    const candidates = anchor ? postings.get(anchor)! : all;
    for (const location of candidates) {
      if (!matches.has(location.moduleIndex) && test(location.text)) matches.set(location.moduleIndex, location);
    }
    return matches;
  }
  const entries: IndexEntry[] = [];
  for (const { term, singles, sets } of terms) {
    const hits = new Map<number, Location>();
    for (const literal of singles) {
      for (const [moduleIndex, location] of firstMatches(literal)) {
        const previous = hits.get(moduleIndex);
        if (!previous || location.sequence < previous.sequence) hits.set(moduleIndex, location);
      }
    }
    // Singles take precedence. Then the first complete set supplies the heading
    // of its earliest matching block, even when its parts span the lesson.
    for (const set of sets) {
      const [first, ...rest] = set.map(firstMatches);
      for (const [moduleIndex, firstLocation] of first) {
        if (hits.has(moduleIndex)) continue;
        let earliest = firstLocation;
        let complete = true;
        for (const matches of rest) {
          const location = matches.get(moduleIndex);
          if (!location) {
            complete = false;
            break;
          }
          if (location.sequence < earliest.sequence) earliest = location;
        }
        if (complete) hits.set(moduleIndex, earliest);
      }
    }
    if (!hits.size) continue;
    const refs = Array.from(hits.entries()).sort(([a], [b]) => a - b).map(([moduleIndex, hit]) => {
      const { id } = modules[moduleIndex];
      return { moduleId: id, lesson: labels.get(id)!, heading: hit.heading };
    });
    entries.push({ term, refs });
  }
  return entries.sort((a, b) => a.term.localeCompare(b.term, 'en', { sensitivity: 'base' }));
}
