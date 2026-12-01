import type { Block } from '../lib/types';
import { md } from '../lib/md';

/** Block types that make no sense on paper (interactive or media). */
const SKIPPED = new Set(['check', 'video', 'links', 'yara-practice', 'suricata-practice']);

const CALLOUT_LABEL: Record<string, string> = {
  tip: 'Tip',
  warn: 'Cuidado',
  example: 'Ejemplo',
  exam: 'Nota de examen',
  story: 'Operación VELVET CICADA',
};

/** Static, print-oriented rendering of a lesson's blocks (no interactivity, no media). */
export default function PrintBlocks({ blocks }: { blocks: Block[] }) {
  return (
    <>
      {blocks.map((b, i) => {
        if (SKIPPED.has(b.t)) return null;
        switch (b.t) {
          case 'p':
            return <p key={i}>{md(b.md)}</p>;
          case 'h':
            return <h3 key={i}>{b.text}</h3>;
          case 'list': {
            const items = b.items.map((it, j) => <li key={j}>{md(it)}</li>);
            return b.ordered ? <ol key={i}>{items}</ol> : <ul key={i}>{items}</ul>;
          }
          case 'table':
            return (
              <table key={i}>
                <thead>
                  <tr>
                    {b.headers.map((h, j) => (
                      <th key={j}>{h}</th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {b.rows.map((row, j) => (
                    <tr key={j}>
                      {row.map((cell, k) => (
                        <td key={k}>{md(cell)}</td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            );
          case 'callout':
            return (
              <div key={i} className="print-callout">
                <strong>{b.title ?? CALLOUT_LABEL[b.kind] ?? b.kind}</strong>
                <p>{md(b.md)}</p>
              </div>
            );
          case 'quote':
            return (
              <blockquote key={i}>
                {md(b.md)}
                {b.by ? <div>— {b.by}</div> : null}
              </blockquote>
            );
          case 'code':
            return (
              <div key={i}>
                {b.title || b.lang ? (
                  <div className="print-code-title">
                    {b.title} {b.lang ? `(${b.lang})` : ''}
                  </div>
                ) : null}
                <pre>
                  <code>{b.text}</code>
                </pre>
              </div>
            );
          default:
            return null;
        }
      })}
    </>
  );
}
