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

/** «TLP (Traffic Light Protocol)» matches «TLP» and «Traffic Light Protocol». */
function variants(term: string): string[] {
  const m = term.match(/^(.*?)\s*\(([^)]+)\)\s*$/);
  const list = m ? [m[1], m[2]] : [term];
  return list.map((v) => v.trim()).filter((v) => v.length >= 2);
}

/** Short all-caps acronyms (IR, TIP, PE) match case-sensitively, so «ir» in Spanish prose is not a hit. */
const isAcronym = (v: string) => v.length <= 4 && v === v.toUpperCase() && v !== v.toLowerCase();

function termTests(term: string): ((text: string) => boolean)[] {
  return variants(term).map((v) => {
    const re = new RegExp(`(?<![\\p{L}\\p{N}])${escapeRe(v)}(?![\\p{L}\\p{N}])`, isAcronym(v) ? 'u' : 'iu');
    return (text: string) => re.test(text);
  });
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
    const tests = termTests(g.term);
    if (!tests.length) continue;
    const refs: IndexRef[] = [];
    for (const { mod, blocks } of prepared) {
      const hit = blocks.find((b) => tests.some((t) => t(b.text)));
      if (hit) refs.push({ moduleId: mod.id, lesson: labels.get(mod.id)!, heading: hit.heading });
    }
    if (refs.length) entries.push({ term: g.term, refs });
  }
  return entries.sort((a, b) => a.term.localeCompare(b.term, 'en', { sensitivity: 'base' }));
}
