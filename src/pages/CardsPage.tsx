import type { KeyboardEvent } from 'react';
import { useLayoutEffect, useMemo, useRef, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { useStore } from '../lib/store';
import { buildQueue, cardsForSession, currentRecallCard, isMature, NEW_PER_DAY, plannedCardSession, remainingNewCards, retainEligibleCards, reviewHint, type PlannedCardSession } from '../lib/srs';
import { useStudyDate } from '../lib/useStudyDate';
import type { Grade } from '../lib/types';
import { sectionById } from '../data/courseProgress';
import type { Flashcard, TrackId } from '../lib/types';
import StudyAidsGate from '../components/StudyAidsGate';
import { PageTitle, Panel, StatBox } from '../components/Bits';

const GRADE_BTNS: { g: Grade; label: string; cls: string }[] = [
  { g: 0, label: 'Otra vez', cls: 'border-rose-500/50 text-rose-300 hover:bg-rose-950/40' },
  { g: 3, label: 'Difícil', cls: 'border-amber-500/50 text-amber-300 hover:bg-amber-950/40' },
  { g: 4, label: 'Bien', cls: 'border-cyan-500/50 text-cyan-300 hover:bg-cyan-950/40' },
  { g: 5, label: 'Fácil', cls: 'border-emerald-500/50 text-emerald-300 hover:bg-emerald-950/40' },
];

// A display choice, not progress: local, tiny, never synced.
function plainKey(event: KeyboardEvent): boolean {
  return !event.defaultPrevented && !event.repeat && !event.nativeEvent.isComposing
    && !event.ctrlKey && !event.altKey && !event.metaKey && !event.shiftKey;
}

const EXPLAIN_KEY = 'alertopolis:cards:v1:explain';

export default function CardsPage() {
  const trackId = useStore((s) => s.track);
  const [params] = useSearchParams();
  const planned = plannedCardSession(params);
  return (
    <StudyAidsGate track={trackId} title="🃏 Flashcards">
      {(aids) => <CardsView key={`${trackId}:${planned?.mode ?? 'all'}:${planned?.limit ?? ''}`} trackId={trackId} cards={aids.FLASHCARDS} planned={planned} />}
    </StudyAidsGate>
  );
}

function CardsView({ trackId, cards, planned }: { trackId: TrackId; cards: Flashcard[]; planned: PlannedCardSession | null }) {
  const srs = useStore((s) => s.srs);
  const day = useStore((s) => s.day);
  const gradeCard = useStore((s) => s.gradeCard);
  const today = useStudyDate();

  const [queue, setQueue] = useState<string[] | null>(null);
  const [revealedFor, setRevealedFor] = useState<string | null>(null);
  const [done, setDone] = useState(0);
  // Session-only: which cards needed a second try, for the closing summary.
  const [again, setAgain] = useState<string[]>([]);
  // Same queue and same scheduling; only the instruction before the answer changes.
  const [explain, setExplain] = useState(() => { try { return localStorage.getItem(EXPLAIN_KEY) === '1'; } catch { return false; } });

  const prompt = useRef<HTMLHeadingElement>(null);
  const answer = useRef<HTMLParagraphElement>(null);
  const startButton = useRef<HTMLButtonElement>(null);
  const emptyHeading = useRef<HTMLHeadingElement>(null);
  const wasStudying = useRef(false);
  const remaining = remainingNewCards(day, today);
  const activeQueue = useMemo(() => queue && retainEligibleCards(queue, srs, today, remaining),
    [queue, srs, today, remaining]);
  const { id: currentId, shown: revealed } = currentRecallCard(activeQueue ?? [], '', revealedFor);

  useLayoutEffect(() => {
    if (activeQueue !== queue) setQueue(activeQueue);
    if (revealedFor !== null && revealedFor !== currentId) setRevealedFor(null);
  }, [activeQueue, queue, revealedFor, currentId]);

  useLayoutEffect(() => {
    if (queue) {
      (revealed ? answer : prompt).current?.focus();
    } else if (wasStudying.current) {
      (startButton.current ?? emptyHeading.current)?.focus();
    }
    wasStudying.current = Boolean(queue);
  }, [queue, revealed]);

  const cardById = useMemo(
    () => new Map(cards.map((c) => [c.id, c])),
    [cards],
  );

  // ---------------------------------------------------------------- session
  if (activeQueue) {
    if (!currentId) {
      return (
        <div className="mx-auto max-w-lg text-center">
          <div className="animate-pop-in rounded-2xl border border-emerald-500/40 bg-emerald-950/20 p-10">
            <div className="text-5xl">🎉</div>
            <h1 ref={prompt} tabIndex={-1} className="scroll-mt-40 mt-3 text-xl font-bold text-slate-50">
              Sesión completada
            </h1>
            <p className="mt-2 text-sm text-slate-400">
              Has hecho {done} repasos. Las próximas fechas dependen de cómo has valorado cada carta.
            </p>
            {again.length > 0 && (
              <div className="mt-3 text-left text-sm text-slate-300" data-cards-again>
                <p>{again.length === 1 ? 'Una carta necesitó' : `${again.length} cartas necesitaron`} más de un intento. Volverán pronto:</p>
                <ul className="mt-1 list-disc pl-5">
                  {again.slice(0, 5).map(id => <li key={id}>{cardById.get(id)?.front}</li>)}
                </ul>
                {again.length > 5 && <p className="mt-1 text-xs text-slate-400">y {again.length - 5} más.</p>}
              </div>
            )}
            <button
              onClick={() => setQueue(null)}
              className="mt-5 rounded-lg bg-emerald-500 px-5 py-2 text-sm font-bold text-ink-950 hover:bg-emerald-400"
            >
              ← Volver
            </button>
          </div>
        </div>
      );
    }
    const card = cardById.get(currentId)!;
    const cs = srs[currentId];
    const sec = sectionById(card.sectionId);

    const grade = (g: Grade) => {
      const accepted = gradeCard(currentId, g);
      if (accepted && g === 0) setAgain(list => list.includes(currentId) ? list : [...list, currentId]);
      setQueue((q) => {
        if (!q) return q;
        const rest = q.filter(id => id !== currentId);
        return accepted && g === 0 ? [...rest, currentId] : rest; // "again" re-queues today
      });
      if (accepted) setDone((d) => d + 1);
      setRevealedFor(null);
    };

    return (
      <div className="mx-auto max-w-xl">
        <div className="mb-4 flex items-center justify-between text-xs text-slate-400">
          <span className="font-mono">
            Quedan {activeQueue.length} · hechas {done}
          </span>
          <span>
            {sec?.icon} S{sec?.num}
            {cs ? ` · intervalo ${cs.interval}d` : ' · 🆕 nueva'}
          </span>
        </div>

        <div className="rounded-2xl border border-ink-600 bg-ink-900 p-5 sm:p-8">
          <div className="mb-2 font-mono text-[10px] uppercase tracking-[0.25em] text-slate-400">
            Pregunta
          </div>
          <h1 ref={prompt} tabIndex={-1} aria-describedby={!revealed ? 'cards-keyboard' : undefined}
            aria-keyshortcuts={!revealed ? 'Enter Space' : undefined}
            onKeyDown={(event) => {
              if (revealed || !plainKey(event) || (event.key !== 'Enter' && event.key !== ' ')) return;
              event.preventDefault();
              setRevealedFor(currentId);
            }}
            lang={trackId === 'opo' ? 'es' : 'en'}
            className={`scroll-mt-40 break-words text-lg font-medium leading-relaxed text-slate-100 ${
              revealed ? '' : 'min-h-28'
            }`}
          >
            {card.front}
          </h1>
          {revealed && (
            <div className="mt-5 animate-pop-in border-t border-ink-600 pt-5">
              <div className="mb-2 font-mono text-[10px] uppercase tracking-[0.25em] text-cyan-400">
                Respuesta
              </div>
              <p ref={answer} tabIndex={-1} aria-describedby="cards-keyboard" aria-keyshortcuts="1 2 3 4"
                onKeyDown={(event) => {
                  if (!plainKey(event) || !/^[1-4]$/.test(event.key)) return;
                  event.preventDefault();
                  grade(GRADE_BTNS[Number(event.key) - 1].g);
                }}
                lang={trackId === 'opo' ? 'es' : 'en'} className="scroll-mt-40 break-words text-lg font-medium leading-relaxed text-cyan-100">
                {card.back}
              </p>
            </div>
          )}

          {!revealed && explain && (
            <p className="mb-3 border-l-2 border-cyan-400 pl-3 text-sm text-slate-200" data-cards-explain>
              Antes de mirar: dilo con tus palabras, pon un ejemplo y piensa con qué se suele confundir.
            </p>
          )}
          {!revealed ? (
            <button
              onClick={() => setRevealedFor(currentId)}
              className="mt-6 w-full rounded-xl bg-cyan-500 py-3 text-sm font-bold text-ink-950 hover:bg-cyan-400"
            >
              Mostrar respuesta
            </button>
          ) : (
            <fieldset className="mt-6 grid min-w-0 grid-cols-2 gap-2 sm:grid-cols-4">
              <legend className="mb-3 text-sm text-slate-300">¿Cómo te ha ido? Elige cuándo volver a repasar.</legend>
              {GRADE_BTNS.map((b, index) => (
                <button
                  key={b.g}
                  onClick={() => grade(b.g)}
                  className={`min-h-11 rounded-xl border bg-ink-850 py-2.5 text-sm font-bold transition-colors ${b.cls}`}
                >
                  {b.label} <kbd aria-hidden="true" className="text-xs opacity-70">{index + 1}</kbd>
                  <span className="block text-xs font-medium">{reviewHint(cs, b.g, today)}</span>
                </button>
              ))}
            </fieldset>
          )}
          <p id="cards-keyboard" className="mt-3 text-xs text-slate-400">
            {revealed ? 'Con el foco en la respuesta, elige una valoración con 1, 2, 3 o 4.'
              : 'Con el foco en la pregunta, pulsa Intro o Espacio para ver la respuesta.'}
          </p>
        </div>
        <button
          onClick={() => setQueue(null)}
          className="mt-4 min-h-11 px-2 text-sm text-slate-300 hover:text-slate-100"
        >
          ← Salir de la sesión
        </button>
      </div>
    );
  }

  // -------------------------------------------------------------------- hub
  const pending = buildQueue(
    srs,
    cards.map((c) => c.id),
    today,
    remaining,
  );
  const ids = new Set(cards.map((c) => c.id));
  const matureCount = Object.entries(srs).filter(
    ([id, c]) => ids.has(id) && isMature(c),
  ).length;
  const learnedCount = Object.keys(srs).filter((id) => ids.has(id)).length;

  const sessionCards = cardsForSession(pending, planned);
  const start = () => {
    setQueue(sessionCards);
    setDone(0);
    setAgain([]);
    setRevealedFor(null);
  };

  const total = sessionCards.length;
  return (
    <div>
      <PageTitle
        kicker="Spaced repetition"
        title="🃏 Flashcards"
        sub={`Intenta recordar la respuesta antes de verla. Cada día puedes estudiar hasta ${NEW_PER_DAY} cartas nuevas entre todos los cursos y repasar las pendientes.${trackId === 'opo' ? '' : ' En inglés, como el examen.'}`}
      />

      <div className="mb-5 grid grid-cols-2 gap-3 sm:grid-cols-4">
        <StatBox icon="📥" value={pending.due.length} label="Para repasar hoy" />
        <StatBox
          icon="🆕"
          value={pending.fresh.length}
          label="Nuevas disponibles"
        />
        <StatBox
          icon="📚"
          value={`${learnedCount}/${cards.length}`}
          label="En aprendizaje"
        />
        <StatBox icon="🧠" value={matureCount} label="Maduras (≥21d)" />
      </div>

      <label className="mb-4 flex min-h-11 items-center gap-2 text-sm text-slate-200">
        <input
          type="checkbox" className="h-5 w-5 accent-cyan-400" checked={explain}
          onChange={e => { setExplain(e.target.checked); try { localStorage.setItem(EXPLAIN_KEY, e.target.checked ? '1' : '0'); } catch { /* display choice only */ } }}
        />
        Modo comprensión: explicar y poner un ejemplo antes de ver la respuesta
      </label>

      {planned && <div className="mb-4 space-y-2 rounded-xl border border-cyan-700 p-3 text-sm text-slate-200">
        <p role="status">Tramo del plan de hoy · {planned.mode === 'due' ? 'repasos pendientes' : 'tarjetas nuevas'} · hasta {planned.limit} {planned.limit === 1 ? 'carta' : 'cartas'}. Las demás quedan para otro rato. «Otra vez» vuelve a poner esa carta en la serie.</p>
        <Link to="/cards" className="inline-block min-h-11 py-2 text-cyan-300 underline">Ver todas las tarjetas disponibles</Link>
      </div>}

      {total > 0 ? (
        <button
          ref={startButton}
          onClick={start}
          className="w-full rounded-2xl border border-cyan-500/40 bg-gradient-to-br from-ink-900 to-cyan-950/40 p-8 text-center transition-colors hover:border-cyan-400"
        >
          <div className="text-3xl">⚡</div>
          <div className="mt-2 text-lg font-bold text-slate-50">
            Empezar sesión · {total} {total === 1 ? 'carta' : 'cartas'}
          </div>
          <div className="mt-1 text-xs text-slate-400">
            +2 XP por carta · cuenta para las misiones diarias
          </div>
        </button>
      ) : (
        <Panel className="text-center">
          <div className="text-3xl">😌</div>
          <h2 ref={emptyHeading} tabIndex={-1} className="mt-2 font-bold text-slate-100">
            {planned ? 'No quedan cartas para este tramo' : 'Nada pendiente por hoy'}
          </h2>
          <p className="mt-1 text-sm text-slate-400">
            {planned ? 'Puedes consultar el resto de tarjetas disponibles desde el enlace del plan.'
              : 'Vuelve mañana — la constancia diaria es lo que fija la memoria a largo plazo (y tu racha 🔥).'}
          </p>
        </Panel>
      )}
    </div>
  );
}
