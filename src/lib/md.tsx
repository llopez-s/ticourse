import type { ReactNode } from 'react';

const CODE = '`[^`]+`';
const PLAIN = '[^*`]';
const BOLD = `\\*\\*(?:${CODE}|${PLAIN})+\\*\\*`;
const ITALIC = `\\*(?:${CODE}|${PLAIN})+\\*`;
/** Code, bold or italic, whichever starts first. Emphasis may hold code and the other emphasis; asterisks in code are literal. */
const SPANS = new RegExp(
  `${CODE}|\\*\\*((?:${CODE}|${ITALIC}|${PLAIN})+)\\*\\*|\\*((?:${CODE}|${BOLD}|${PLAIN})+)\\*`,
  'g',
);

/**
 * Markdown-lite inline renderer: **bold**, `code`, *italic*.
 * Lesson prose is short paragraphs; no block-level parsing needed here.
 */
export function md(text: string): ReactNode[] {
  if (!text.includes('*')) return parseCode(text, 0);
  // Emphasis with something inside is taken out first: splitting by code would separate its two markers.
  const out: ReactNode[] = [];
  let done = 0;
  let segment = 0;
  for (const match of text.matchAll(SPANS)) {
    const [span, bold, italic] = match;
    const inner = bold ?? italic;
    if (!inner || !/[`*]/.test(inner)) continue;
    out.push(...parseCode(text.slice(done, match.index), segment));
    out.push(
      bold === undefined ? (
        <em key={`e${segment}`} className="text-slate-300">
          {md(inner)}
        </em>
      ) : (
        <strong key={`s${segment}`} className="font-semibold text-slate-50">
          {md(inner)}
        </strong>
      ),
    );
    done = match.index + span.length;
    segment += 1;
  }
  out.push(...parseCode(text.slice(done), segment));
  return out;
}

function parseCode(text: string, keyBase: number): ReactNode[] {
  // A missing delimiter means a single split part at index 0. Keep its key base.
  if (!text.includes('`')) return parseBold(text, keyBase * 100);
  const out: ReactNode[] = [];
  const parts = text.split(/`([^`]+)`/g);
  parts.forEach((part, i) => {
    if (i % 2 === 1) {
      out.push(
        <code
          key={`c${keyBase}-${i}`}
          className="rounded bg-ink-800 px-1.5 py-0.5 font-mono text-[0.85em] text-cyan-300"
        >
          {part}
        </code>,
      );
    } else {
      out.push(...parseBold(part, keyBase * 100 + i));
    }
  });
  return out;
}

function parseBold(text: string, keyBase: number): ReactNode[] {
  if (!text.includes('**')) return parseItalic(text, keyBase * 100);
  const out: ReactNode[] = [];
  const parts = text.split(/\*\*([^*]+)\*\*/g);
  parts.forEach((part, i) => {
    if (i % 2 === 1) {
      out.push(
        <strong key={`b${keyBase}-${i}`} className="font-semibold text-slate-50">
          {part}
        </strong>,
      );
    } else {
      out.push(...parseItalic(part, keyBase * 100 + i));
    }
  });
  return out;
}

function parseItalic(text: string, keyBase: number): ReactNode[] {
  if (!text.includes('*')) return text ? [text] : [];
  const out: ReactNode[] = [];
  const parts = text.split(/\*([^*]+)\*/g);
  parts.forEach((part, i) => {
    if (i % 2 === 1) {
      out.push(
        <em key={`i${keyBase}-${i}`} className="text-slate-300">
          {part}
        </em>,
      );
    } else if (part !== '') {
      out.push(part);
    }
  });
  return out;
}
