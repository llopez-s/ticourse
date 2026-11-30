import type { Block, Module } from './types';

/** Plain searchable text of a block (used by the course search and the word counts). */
export function blockText(block: Block): string {
  switch (block.t) {
    case 'links':
      return `${block.title} ${block.items.map((item) => item.label).join(' ')}`;
    case 'yara-practice':
      return 'Práctica complementaria de escritura libre YARA con corpus sintético e inerte';
    case 'suricata-practice':
      return 'Laboratorio complementario de reglas Suricata: misiones sobre una captura sintética, IDS, IPS, drop, pass y EVE';
    case 'p':
    case 'quote':
    case 'callout':
      return `${block.t === 'callout' ? block.title ?? '' : ''} ${block.md}`;
    case 'h':
      return block.text;
    case 'list':
      return block.items.join(' ');
    case 'table':
      return [...block.headers, ...block.rows.flat()].join(' ');
    case 'code':
      return `${block.title ?? ''} ${block.lang ?? ''} ${block.text}`;
    case 'video':
      return block.title;
    case 'check':
      return `${block.q.q} ${block.q.explain ?? ''}`;
  }
}

const COUNTED = new Set(['p', 'h', 'list', 'table', 'callout', 'quote']);

/** Words of the prose blocks only (p, h, list, table, callout, quote). */
export function lessonWords(mod: Module): number {
  return mod.blocks
    .filter((b) => COUNTED.has(b.t))
    .map(blockText)
    .join(' ')
    .replace(/[*`_#|]/g, ' ')
    .split(/\s+/)
    .filter(Boolean).length;
}
