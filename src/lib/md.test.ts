import { isValidElement, type ReactNode } from 'react';
import { describe, expect, it } from 'vitest';
import { md } from './md';

function snapshot(nodes: ReactNode[]) {
  return nodes.map((node) => isValidElement<{ className: string; children: ReactNode }>(node)
    ? [node.type, node.key, node.props.className, node.props.children]
    : node);
}

describe('markdown-lite delimiter fast paths', () => {
  it('keeps plain text intact and omits only the empty string', () => {
    for (const text of ['hola', ' ', 'a\nb', 'Acció & <text>', '👋🏽']) {
      expect(md(text)).toEqual([text]);
    }
    expect(md('')).toEqual([]);
  });

  it('keeps the existing element keys, styles and literal code text', () => {
    expect(snapshot(md('A **bold** *em* with `code *raw*` done'))).toEqual([
      'A ',
      ['strong', 'b0-1', 'font-semibold text-slate-50', 'bold'],
      ' ',
      ['em', 'i2-1', 'text-slate-300', 'em'],
      ' with ',
      ['code', 'c0-1', 'rounded bg-ink-800 px-1.5 py-0.5 font-mono text-[0.85em] text-cyan-300', 'code *raw*'],
      ' done',
    ]);
    expect(snapshot(md('*èmfasi*'))).toEqual([
      ['em', 'i0-1', 'text-slate-300', 'èmfasi'],
    ]);
    expect(snapshot(md('`a`*b*'))).toEqual([
      ['code', 'c0-1', 'rounded bg-ink-800 px-1.5 py-0.5 font-mono text-[0.85em] text-cyan-300', 'a'],
      ['em', 'i200-1', 'text-slate-300', 'b'],
    ]);
  });

  it('preserves the literal treatment of unmatched delimiters', () => {
    for (const text of ['`', '``', '`unfinished', '**', '*unfinished', 'hello **', 'two ** stars']) {
      expect(md(text)).toEqual([text]);
    }
  });
});
