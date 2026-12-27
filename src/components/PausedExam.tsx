import { useEffect, useMemo, useState } from 'react';
import { sampleScope, type ExamScope } from '../data/examSample';
import { checkExamDraft, type ExamDraft, type ExamDraftCheck, type ExamDraftRead } from '../lib/examDraft';
import { Panel } from './Bits';

const action = 'min-h-11 rounded-lg px-4 py-2 text-sm font-semibold';

/** The attempt this browser holds for the track, and the two conscious choices: continue or discard. */
export default function PausedExam({ track, stored, generation, onResume, onDiscard, onClearStale }: {
  track: ExamScope;
  stored: ExamDraftRead;
  generation: number;
  onResume: (draft: ExamDraft, check: Extract<ExamDraftCheck, { review: unknown }>) => void;
  onDiscard: () => void;
  onClearStale: (expected: ExamDraftRead) => void;
}) {
  const draft = stored.status === 'ok' ? stored.draft : null;
  const [now, setNow] = useState(Date.now);
  useEffect(() => {
    if (!draft) return;
    let timer: ReturnType<typeof setTimeout>;
    function refresh() {
      clearTimeout(timer);
      const current = Date.now();
      setNow(current);
      const left = draft!.deadline - current;
      if (left > 0) timer = setTimeout(refresh, (left - 1) % 60_000 + 1);
    }
    refresh();
    document.addEventListener('visibilitychange', refresh);
    window.addEventListener('pageshow', refresh);
    return () => {
      clearTimeout(timer);
      document.removeEventListener('visibilitychange', refresh);
      window.removeEventListener('pageshow', refresh);
    };
  }, [draft]);
  const expiredAt = draft && now >= draft.deadline ? draft.deadline : 0;
  const check = useMemo(
    () => draft && checkExamDraft(draft, sampleScope(track, draft.n, draft.seed), generation, expiredAt),
    [draft, track, generation, expiredAt],
  );
  // Started before a profile reset: it belongs to progress that no longer exists.
  useEffect(() => {
    if (check?.state === 'stale') onClearStale(stored);
  }, [check, stored, onClearStale]);
  if (stored.status === 'unreadable') {
    return (
      <Panel className="mb-4 border-amber-500/40">
        <h2 className="text-sm font-bold text-slate-100">Hay un intento guardado que esta versión no puede leer</h2>
        <p className="mt-1 text-sm text-slate-300">
          No se ha modificado. Para empezar otro examen en este itinerario, descártalo.
        </p>
        <button onClick={onDiscard} className={`${action} mt-3 border border-ink-600 text-slate-200 hover:bg-ink-800`}>
          Descartar intento
        </button>
      </Panel>
    );
  }
  if (!draft || !check) return null;
  if (check.state === 'stale') return (
    <Panel className="mb-4 border-amber-500/40">
      <h2 className="text-sm font-bold text-slate-100">Intento de un perfil anterior</h2>
      <p className="mt-1 text-sm text-slate-300">El progreso se reinició. Este intento no se puntuará.</p>
      <button onClick={onDiscard} className={`${action} mt-3 border border-ink-600 text-slate-200 hover:bg-ink-800`}>Descartar intento</button>
    </Panel>
  );
  const total = draft.revision.length;
  if (check.state === 'changed') {
    return (
      <Panel className="mb-4 border-amber-500/40">
        <h2 className="text-sm font-bold text-slate-100">El examen que dejaste a medias ya no se puede continuar</h2>
        <p className="mt-1 text-sm text-slate-300">
          Una actualización del curso cambió alguna de sus preguntas. Corregirlo con el contenido nuevo no
          sería fiable, así que no se ha puntuado. Descártalo para empezar otro.
        </p>
        <button onClick={onDiscard} className={`${action} mt-3 border border-ink-600 text-slate-200 hover:bg-ink-800`}>
          Descartar intento
        </button>
      </Panel>
    );
  }
  const answered = check.review.length;
  const expired = check.state === 'expired';
  const minutesLeft = Math.max(1, Math.ceil((draft.deadline - now) / 60_000));
  return (
    <Panel className="mb-4 border-cyan-500/50">
      <h2 className="text-sm font-bold text-slate-100">
        {expired ? 'Se agotó el tiempo de tu examen' : 'Tienes un examen a medias'}
      </h2>
      <p className="mt-1 text-sm text-slate-300" data-paused-exam>
        {draft.n === track.exam.full.n ? 'Simulacro completo' : 'Sprint'} · {answered} de {total} preguntas
        respondidas.{' '}
        {expired
          ? 'Se corregirá con las respuestas que confirmaste; el resto cuenta como en blanco.'
          : `Quedan unos ${minutesLeft} min: el reloj no se ha detenido mientras estabas fuera.`}
      </p>
      <div className="mt-3 flex flex-wrap gap-2">
        <button onClick={() => onResume(draft, check)} className={`${action} bg-cyan-400 text-ink-950 hover:bg-cyan-300`}>
          {expired ? 'Corregir y ver el resultado' : `Continuar en la pregunta ${Math.min(answered + 1, total)}`}
        </button>
        <button onClick={onDiscard} className={`${action} border border-ink-600 text-slate-200 hover:bg-ink-800`}>
          Descartar sin nota
        </button>
      </div>
    </Panel>
  );
}
