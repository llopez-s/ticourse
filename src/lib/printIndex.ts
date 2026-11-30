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

function termRegex(term: string): RegExp | null {
  const vs = variants(term);
  if (!vs.length) return null;
  return new RegExp(`(?<![\\p{L}\\p{N}])(?:${vs.map(escapeRe).join('|')})(?![\\p{L}\\p{N}])`, 'iu');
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
  const entries: IndexEntry[] = [];
  for (const g of glossary) {
    const re = termRegex(g.term);
    if (!re) continue;
    const refs: IndexRef[] = [];
    for (const mod of modules) {
      let heading: string | null = null;
      for (const b of mod.blocks) {
        if (b.t === 'h') heading = b.text;
        if (!SEARCHED.has(b.t)) continue;
        if (re.test(blockText(b))) {
          refs.push({ moduleId: mod.id, lesson: labels.get(mod.id)!, heading });
          break;
        }
      }
    }
    if (refs.length) entries.push({ term: g.term, refs });
  }
  return entries.sort((a, b) => a.term.localeCompare(b.term, 'en', { sensitivity: 'base' }));
}
