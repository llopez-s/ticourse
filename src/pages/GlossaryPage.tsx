import { useEffect, useMemo, useState } from 'react';
import { useNavigationType, useSearchParams } from 'react-router-dom';
import { isOptionalSection, sectionById } from '../data/courseProgress';
import type { GlossaryEntry } from '../lib/types';
import StudyAidsGate from '../components/StudyAidsGate';
import { PageTitle } from '../components/Bits';
import { useTrackCatalog } from '../components/Layout';
import { APP_NAME } from '../lib/brand';

export default function GlossaryPage() {
  const track = useTrackCatalog();
  return (
    <StudyAidsGate track={track.id} title="📖 Glosario · Índice">
      {(aids) => <GlossaryView glossary={aids.GLOSSARY} />}
    </StudyAidsGate>
  );
}

function GlossaryView({ glossary }: { glossary: GlossaryEntry[] }) {
  const [params, setParams] = useSearchParams();
  const action = useNavigationType();
  const query = params.get('q') ?? '';
  const [inputValue, setInputValue] = useState(query);
  const [filter, setFilter] = useState<string | null>(null);
  const track = useTrackCatalog();

  // Preserve keystrokes while the router applies URL replacements in a transition.
  // Links and browser history still supply the query when navigating to this page.
  useEffect(() => {
    if (action !== 'REPLACE') setInputValue(query);
  }, [action, query]);

  const updateQuery = (value: string) => {
    setInputValue(value);
    setParams(value ? { q: value } : {}, { replace: true });
  };

  const sorted = useMemo(
    () => [...glossary].sort((a, b) => a.term.localeCompare(b.term)),
    [glossary],
  );
  const entries = useMemo(() => {
    const q = query.trim().toLowerCase();
    return sorted.filter(
      (e) =>
        (!filter || e.sectionId === filter) &&
        (!q ||
          e.term.toLowerCase().includes(q) ||
          (e.ca ?? '').toLowerCase().includes(q) ||
          e.def.toLowerCase().includes(q)),
    );
  }, [query, filter, sorted]);

  // A keystroke updates inputValue before the router commits the query.
  // Keep the existing tree for that render, including the complete print index.
  const cards = useMemo(() => entries.map((e) => {
    const sec = sectionById(e.sectionId);
    return (
      <div
        key={e.term}
        className="rounded-lg border border-ink-700 bg-ink-900 px-4 py-2.5 [overflow-wrap:anywhere] print:break-inside-avoid print:rounded-none print:border-x-0 print:border-t-0 print:px-0"
      >
        <div className="flex flex-wrap items-baseline gap-2">
          <span className="font-semibold text-cyan-300 print:text-black">
            {e.term}
          </span>
          {e.ca ? (
            <span lang="ca" className="text-xs text-slate-400 print:text-black">
              cat. {e.ca}
            </span>
          ) : null}
          <span className="ml-auto shrink-0 font-mono text-[10px] text-slate-500">
            S{sec?.num}
          </span>
        </div>
        <p className="mt-0.5 text-sm leading-relaxed text-slate-300">
          {e.def}
        </p>
      </div>
    );
  }), [entries]);

  return (
    <div className="print-area">
      <div className="no-print">
        <PageTitle
          kicker="Índice open-book"
          title="📖 Glosario · Índice"
          sub={
            track.id === 'gcti'
              ? 'Términos en inglés (como el examen) con definición breve. Es tu semilla de índice GIAC: imprímelo y complétalo con referencias a tus materiales.'
              : track.id === 'opo'
              ? 'Términos con definición breve y su equivalente en catalán (cat.), por si tu examen es en esa lengua. También puedes buscar por el término catalán.'
              : 'Términos en inglés (como el examen) con definición breve. El Security+ es closed-book: usa esta lista como chequeo rápido de vocabulario antes de cada simulacro.'
          }
        />
        <div className="mb-4 flex flex-wrap items-center gap-2">
          <input
            value={inputValue}
            onChange={(event) => updateQuery(event.currentTarget.value)}
            placeholder="Buscar término…"
            aria-label="Buscar término en el glosario"
            className="w-56 min-w-0 max-w-full rounded-lg border border-ink-600 bg-ink-900 px-3 py-2 text-sm text-slate-200 placeholder-slate-400 outline-none focus:border-cyan-400"
          />
          <button
            aria-pressed={filter === null}
            onClick={() => setFilter(null)}
            className={`rounded-full px-3 py-1.5 text-xs font-semibold ${!filter ? 'bg-cyan-500 text-ink-950' : 'bg-ink-800 text-slate-400 hover:bg-ink-700'}`}
          >
            Todas
          </button>
          {track.sections
            .filter((s) => s.boss !== null || isOptionalSection(s.id))
            .map((s) => (
              <button
                key={s.id}
                aria-pressed={filter === s.id}
                onClick={() => setFilter(filter === s.id ? null : s.id)}
                className={`rounded-full px-3 py-1.5 text-xs font-semibold ${filter === s.id ? 'bg-cyan-500 text-ink-950' : 'bg-ink-800 text-slate-400 hover:bg-ink-700'}`}
              >
                S{s.num}
              </button>
            ))}
          <button
            onClick={() => window.print()}
            className="ml-auto rounded-lg border border-emerald-500/50 px-3 py-1.5 text-xs font-bold text-emerald-300 hover:bg-emerald-950/40"
          >
            🖨️ Imprimir índice
          </button>
        </div>
        <div role="status" className="mb-4 text-xs text-slate-400">
          {entries.length} {entries.length === 1 ? 'término' : 'términos'}
        </div>
      </div>

      {/* print header */}
      <div className="mb-4 hidden print:block">
        <h1 className="text-xl font-bold">
          Índice — {APP_NAME} · {track.name} (material no oficial)
        </h1>
      </div>

      {entries.length === 0 && (
        <p className="no-print text-sm text-slate-300">
          No hay términos que coincidan. Prueba otra búsqueda o cambia la sección.
        </p>
      )}
      <div className="space-y-2">
        {cards}
      </div>
    </div>
  );
}
