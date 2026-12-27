import { useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  PLAN_MINUTES, buildPlan, pausedExamClock, readPlanPrefs, writePlanPrefs,
  type PlanKind, type PlanMinutes, type PlanSignals,
} from '../lib/studyPlan';
import type { TrackId } from '../lib/types';
import { EXAM_DRAFT_PREFIX, readExamDraft } from '../lib/examDraft';

function readClock(track: TrackId, generation: number) {
  return pausedExamClock(track === 'secplus' ? null : readExamDraft(track), generation, Date.now());
}

/**
 * «Tengo diez minutos. ¿Qué estudio ahora?» Shows one action first, says why, and
 * lets the learner change the time, skip a step or say they are preparing the exam.
 * Everything comes from what this browser already stores; nothing is sent anywhere.
 */
export default function StudySession({ track, generation, signals, className = '' }: {
  track: TrackId;
  generation: number;
  signals: Omit<PlanSignals, 'budget' | 'examPrep' | 'skipped' | 'examPaused'>;
  className?: string;
}) {
  const [prefs, setPrefs] = useState(readPlanPrefs);
  // Skipping is for this visit only: tomorrow the session starts whole again.
  const [skipped, setSkipped] = useState<PlanKind[]>([]);
  const examPrep = !!prefs.prep[track];
  // A timed exam paused in this browser (GCTI, Redes y ENS): its clock keeps running.
  const [clock, setClock] = useState(() => ({ track, generation, ...readClock(track, generation) }));
  // The old clock belongs to another course or reset generation during a switch.
  const examPaused = clock.track === track && clock.generation === generation ? clock.paused : undefined;
  useEffect(() => {
    if (track === 'secplus') return;
    let timer: ReturnType<typeof setTimeout> | undefined;
    function refresh() {
      clearTimeout(timer);
      const next = readClock(track, generation);
      setClock({ track, generation, ...next });
      if (next.refreshIn !== null) timer = setTimeout(refresh, next.refreshIn);
    }
    const onStorage = (event: StorageEvent) => {
      if (event.key === null || event.key === EXAM_DRAFT_PREFIX + track) refresh();
    };
    refresh();
    // A suspended/backgrounded tab may have skipped its scheduled tick.
    document.addEventListener('visibilitychange', refresh);
    window.addEventListener('pageshow', refresh);
    // Another tab can resume, finish, discard or create an attempt.
    window.addEventListener('storage', onStorage);
    return () => {
      clearTimeout(timer);
      document.removeEventListener('visibilitychange', refresh);
      window.removeEventListener('pageshow', refresh);
      window.removeEventListener('storage', onStorage);
    };
  }, [track, generation]);
  const plan = useMemo(
    () => buildPlan({ ...signals, examPaused, budget: prefs.minutes, examPrep, skipped }),
    [signals, examPaused, prefs.minutes, examPrep, skipped],
  );
  const update = (next: typeof prefs) => {
    setPrefs(next);
    writePlanPrefs(next);
  };
  const setMinutes = (minutes: PlanMinutes) => update({ ...prefs, minutes });
  const [first, ...rest] = plan.steps;
  const skip = (kind: PlanKind) => setSkipped(list => [...list, kind]);
  const chip = 'min-h-11 min-w-11 rounded-lg border px-3 text-sm font-semibold';

  return (
    <section
      aria-labelledby="study-session-title"
      data-study-session={plan.profile}
      className={`rounded-xl border border-cyan-500/40 bg-gradient-to-br from-ink-900 to-cyan-950/40 p-5 ${className}`}
    >
      <div className="flex flex-wrap items-center justify-between gap-x-4 gap-y-2">
        <h2 id="study-session-title" className="font-mono text-[10px] uppercase tracking-[0.25em] text-cyan-400">
          Tu sesión de hoy
        </h2>
        <div role="group" aria-label="Tiempo disponible" className="flex flex-wrap gap-2">
          {PLAN_MINUTES.map(minutes => (
            <button
              key={minutes}
              type="button"
              aria-pressed={prefs.minutes === minutes}
              onClick={() => setMinutes(minutes)}
              className={`${chip} ${prefs.minutes === minutes
                ? 'border-cyan-400 bg-cyan-400 text-ink-950'
                : 'border-ink-600 text-slate-200 hover:bg-ink-800'}`}
            >
              {minutes}<span className="sr-only"> minutos</span><span aria-hidden="true"> min</span>
            </button>
          ))}
        </div>
      </div>

      <p role="status" className="mt-3 text-sm leading-relaxed text-slate-200" data-study-summary>
        {plan.summary}
      </p>

      {first && (
        <div className="mt-3">
          <Link
            to={first.to}
            data-study-primary={first.kind}
            className="group block rounded-lg border border-cyan-400/60 bg-ink-950/60 p-4 hover:border-cyan-300"
          >
            <span className="block text-lg font-bold text-slate-50 group-hover:text-cyan-200">{first.title}</span>
            <span className="mt-1 block text-sm text-slate-300">{first.why}</span>
            <span className="mt-1 block text-xs text-slate-400">Unos {first.minutes} min</span>
          </Link>
          {first.kind !== 'exam-resume' && (
            <button type="button" onClick={() => skip(first.kind)} className="mt-1 min-h-11 text-sm text-cyan-200 underline">
              Ahora no, proponme otra cosa
            </button>
          )}
        </div>
      )}

      {rest.length > 0 && (
        <ol className="mt-2 space-y-2" aria-label="Después">
          {rest.map(step => (
            <li key={step.kind} className="flex flex-wrap items-center justify-between gap-x-3 border-t border-ink-700 pt-2">
              <Link to={step.to} className="min-w-0 flex-1 py-2 text-sm text-slate-100 hover:text-cyan-200">
                <span className="font-semibold">{step.title}</span>
                <span className="text-slate-400"> · unos {step.minutes} min</span>
                <span className="block text-xs text-slate-400">{step.why}</span>
              </Link>
              <button type="button" onClick={() => skip(step.kind)} className="min-h-11 px-2 text-xs text-cyan-200 underline">
                Quitar<span className="sr-only"> «{step.title}» de la sesión</span>
              </button>
            </li>
          ))}
        </ol>
      )}

      {plan.note && <p className="mt-3 border-l-2 border-amber-400 pl-3 text-sm text-slate-200">{plan.note}</p>}

      <div className="mt-3 flex flex-wrap items-center justify-between gap-x-4 gap-y-1 border-t border-ink-700 pt-2">
        <label className="flex min-h-11 items-center gap-2 text-sm text-slate-200">
          <input
            type="checkbox"
            className="h-5 w-5 accent-cyan-400"
            checked={examPrep}
            onChange={event => update({ ...prefs, prep: { ...prefs.prep, [track]: event.target.checked } })}
          />
          Estoy preparando el examen
        </label>
        {skipped.length > 0 && (
          <button type="button" onClick={() => setSkipped([])} className="min-h-11 text-sm text-cyan-200 underline">
            Volver a la propuesta inicial
          </button>
        )}
      </div>
      <p className="text-xs text-slate-400">
        Tiempos orientativos, calculados con lo que hay guardado en este navegador.
      </p>
    </section>
  );
}
