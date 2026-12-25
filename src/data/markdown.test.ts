import { createElement, Fragment } from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { describe, expect, it } from 'vitest';
import { md } from '../lib/md';
import type { Block, Question } from '../lib/types';
import { ALL_MODULES, ALL_QUESTIONS } from './course';
import { loadSupuesto, SUPUESTO_IDS } from './supuestos';

/** Texto que ve quien estudia, sin lo que lleva asteriscos de verdad: el código y los números enmascarados. */
function visibleProse(text: string) {
  return renderToStaticMarkup(createElement(Fragment, null, ...md(text)))
    .replace(/<code[^>]*>.*?<\/code>/gs, '')
    .replace(/<[^>]+>/g, '')
    .replace(/\*{4,}\d+/g, '');
}

/** Una marca sin interpretar va pegada a una palabra o es doble; un comodín como «*.example.com» no. */
const RAW_MARKER = /\*\*|\*\p{L}|\p{L}\*/u;

function blockTexts(b: Block): string[] {
  switch (b.t) {
    case 'p':
    case 'quote':
    case 'callout':
      return [b.md];
    case 'list':
      return b.items;
    case 'table':
      return b.rows.flat();
    case 'check':
      return [b.q.q, ...b.q.choices];
    default:
      return [];
  }
}

const questionTexts = (q: Question) => [q.prompt, ...q.choices, q.explain, ...(q.choiceExplanations ?? [])];

/** Campos de un supuesto que la interfaz pinta con md(). */
const CASE_FIELDS = new Set(['context', 'carry', 'prompt', 'model', 'explain']);

function caseTexts(value: unknown, field = ''): string[] {
  if (typeof value === 'string') return CASE_FIELDS.has(field) ? [value] : [];
  if (Array.isArray(value)) return value.flatMap((item) => caseTexts(item, field));
  if (value && typeof value === 'object') return Object.entries(value).flatMap(([key, item]) => caseTexts(item, key));
  return [];
}

describe('markdown in the catalog', () => {
  it('never shows bold or italic markers to the reader', async () => {
    const cases = await Promise.all(SUPUESTO_IDS.map(async (id) => ({ id, texts: caseTexts(await loadSupuesto(id)) })));
    expect(cases.every(({ texts }) => texts.length > 0)).toBe(true);
    const texts = [
      ...cases.flatMap(({ id, texts }) => texts.map((text) => ({ id, text }))),
      ...ALL_MODULES.flatMap((m) => m.blocks.flatMap(blockTexts).map((text) => ({ id: m.id, text }))),
      ...ALL_QUESTIONS.flatMap((q) => questionTexts(q).map((text) => ({ id: q.id, text }))),
    ];
    const visible = texts
      .filter(({ text }) => text.includes('*') && RAW_MARKER.test(visibleProse(text)))
      .map(({ id, text }) => `${id}: ${text.slice(0, 120)}`);
    expect(visible).toEqual([]);
  });
});
