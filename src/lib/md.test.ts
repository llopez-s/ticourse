import { createElement, Fragment, isValidElement, type ReactNode } from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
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

/** Etiquetas y texto, sin atributos: lo que importa aquí es qué queda en negrita, cursiva o código. */
function html(text: string) {
  return renderToStaticMarkup(createElement(Fragment, null, ...md(text))).replace(/ class="[^"]*"/g, '');
}

describe('nested emphasis', () => {
  it('renders italic text inside bold text', () => {
    expect(html('**Por *cookie* insertada:** el ADC')).toBe('<strong>Por <em>cookie</em> insertada:</strong> el ADC');
    expect(html('***Hash* de origen**')).toBe('<strong><em>Hash</em> de origen</strong>');
    expect(html('**valor de *hash***')).toBe('<strong>valor de <em>hash</em></strong>');
  });

  it('renders text that is bold and italic at once', () => {
    expect(html('El ***timeout*** y el **umbral**')).toBe('El <strong><em>timeout</em></strong> y el <strong>umbral</strong>');
  });

  it('renders bold text inside italic text', () => {
    expect(html('*un **RID** libre*')).toBe('<em>un <strong>RID</strong> libre</em>');
  });

  it('leaves masked numbers and wildcards literal', () => {
    for (const text of ['tarjeta ************4417 en pantalla', 'un certificado para *.corp.com']) {
      expect(html(text)).toBe(text);
    }
  });
});

describe('emphasis around code', () => {
  it('renders bold text that starts, ends or is only code', () => {
    expect(html('**`sAMAccountName`:** 20 caracteres')).toBe('<strong><code>sAMAccountName</code>:</strong> 20 caracteres');
    expect(html('**Puerto `443`**')).toBe('<strong>Puerto <code>443</code></strong>');
    expect(html('usa **`nmap`** aquí')).toBe('usa <strong><code>nmap</code></strong> aquí');
  });

  it('keeps the following bold spans in their place', () => {
    expect(html('**Uno:** a. **`dos`:** b `c`. **Tres:** d')).toBe(
      '<strong>Uno:</strong> a. <strong><code>dos</code>:</strong> b <code>c</code>. <strong>Tres:</strong> d',
    );
  });

  it('renders italic text that contains code', () => {
    expect(html('ver *el campo `ttl` del paquete* hoy')).toBe('ver <em>el campo <code>ttl</code> del paquete</em> hoy');
  });

  it('keeps asterisks inside code literal', () => {
    expect(html('**Comodín `*.arcedo.example`** y `**`')).toBe(
      '<strong>Comodín <code>*.arcedo.example</code></strong> y <code>**</code>',
    );
    expect(html('`a**` y `**b`')).toBe('<code>a**</code> y <code>**b</code>');
  });

  it('leaves an unclosed bold marker literal without hiding the code', () => {
    expect(html('**sin cerrar `x`')).toBe('**sin cerrar <code>x</code>');
  });

  it('gives sibling nodes different keys', () => {
    const keys = md('**`a`** `b` **c** *d* **`e`** `f` **g** *h*')
      .flatMap((node) => isValidElement(node) ? [node.key] : []);
    expect(new Set(keys).size).toBe(keys.length);
  });
});
