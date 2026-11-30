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

interface TermTest {
  singles: ((t: string) => boolean)[];
  sets: ((t: string) => boolean)[][];
}
const termTests = (term: string, aliases?: string[]): TermTest => {
  const m = termMatchers(term, aliases);
  return { singles: m.singles.map(makeTest), sets: m.sets.map((p) => p.map(makeTest)) };
};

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
  const labels = lessonLabels(modules);
  // Block text and nearest heading are computed once per module, not once per term.
  const prepared = modules.map((mod) => {
    let heading: string | null = null;
    const blocks: { text: string; heading: string | null }[] = [];
    for (const b of mod.blocks) {
      if (b.t === 'h') heading = b.text;
      if (SEARCHED.has(b.t)) blocks.push({ text: blockText(b), heading });
    }
    return { mod, blocks };
  });
  const entries: IndexEntry[] = [];
  for (const g of glossary) {
    const tt = termTests(g.term, g.aliases);
    if (!tt.singles.length && !tt.sets.length) continue;
    const refs: IndexRef[] = [];
    for (const { mod, blocks } of prepared) {
      let hit = blocks.find((b) => tt.singles.some((t) => t(b.text)));
      if (!hit) {
        for (const set of tt.sets) {
          if (set.every((t) => blocks.some((b) => t(b.text)))) {
            hit = blocks.find((b) => set.some((t) => t(b.text)));
            break;
          }
        }
      }
      if (hit) refs.push({ moduleId: mod.id, lesson: labels.get(mod.id)!, heading: hit.heading });
    }
    if (refs.length) entries.push({ term: g.term, refs });
  }
  return entries.sort((a, b) => a.term.localeCompare(b.term, 'en', { sensitivity: 'base' }));
}
