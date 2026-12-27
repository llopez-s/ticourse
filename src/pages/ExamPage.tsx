import { useCallback, useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react';
import { guardExamHistory } from '../lib/examHistory';
import { Navigate, useLocation } from 'react-router-dom';
import { useStore } from '../lib/store';
import { sampleScope } from '../data/examSample';
import QuizEngine, { type QuizResult } from '../components/QuizEngine';
import { penaltyLabel } from '../lib/examScore';
import { Bar, PageTitle, Panel } from '../components/Bits';
import { lazy } from 'react';
import loaders from 'virtual:course-exam-loaders';
import type { ExamScope } from '../data/examSample';
import type { QuizStep } from '../lib/lessonDraft';
import { signature } from '../lib/notebook';
import {
  EXAM_DRAFT_PREFIX, checkExamDraft, claimExamDraft, discardExamDraft, finishExamDraft, newTabId, readExamDraft,
  saveExamDraft, type ExamDraft, type ExamDraftCheck, type ExamDraftRead,
} from '../lib/examDraft';

type Config = { n: number; minutes: number };

// Older attempts recorded only a day. Keep that representation while showing
// the local start time for new ISO-timestamped attempts.
const examDate = (date: string) => typeof date === 'string' && date.includes('T') && Number.isFinite(Date.parse(date))
  ? new Date(date).toLocaleString('es-ES', { dateStyle: 'short', timeStyle: 'short' })
  : date;

const pages = new Map(Object.entries(loaders).map(([id, load]) => [
  id, lazy(async () => {
    const { default: track } = await load();
    return { default: () => <Exam track={track} /> };
  }),
]));

export default function ExamPage() {
  const id = useStore(s => s.track);
  if (id === 'secplus') return <Navigate to="/security/study?view=exam" replace />;
  const Page = pages.get(id)!;
  return <Page />;
}

type Active = {
  config: Config;
  seed: string;
  started: number;
  deadline: number;
  resume?: QuizStep;
};

function Exam({ track }: { track: ExamScope }) {
  const recordExam = useStore((s) => s.recordExam);
  const allExams = useStore((s) => s.exams);
  const generation = useStore((s) => s.resetGeneration);
  const exams = allExams.filter((e) => e.track === track.id);
  const passPct = track.exam.passPct;
  const penalty = track.exam.penalty;
  const [tab] = useState(newTabId);
  const [active, setActive] = useState<Active | null>(null);
  const [attempt, setAttempt] = useState(0);
  // What this browser holds for the track: read again when another tab changes it.
  const [stored, setStored] = useState(() => readExamDraft(track.id));
  const [notice, setNotice] = useState<'taken' | 'failed' | 'discard-changed' | 'discard-failed' | null>(null);
  // Set once the attempt has reached local storage; until then leaving still loses it.
  const [persisted, setPersisted] = useState(false);
  const created = useRef(false);
  const config = active?.config ?? null;

  const location = useLocation();
  useLayoutEffect(() => {
    if (config) return guardExamHistory();
  }, [config, location.key]);

  const seed = active?.seed ?? '';
  const questions = useMemo(
    () => (active ? sampleScope(track, active.config.n, active.seed) : []),
    [active, track],
  );

  // Another tab continued, graded or discarded the attempt: stop this copy at once.
  useEffect(() => {
    const onStorage = (event: StorageEvent) => {
      if (event.key !== null && event.key !== EXAM_DRAFT_PREFIX + track.id) return;
      const now = readExamDraft(track.id);
      setStored(now);
      if (created.current && (now.status === 'unavailable' || now.status === 'unreadable')) {
        setPersisted(false);
        setNotice('failed');
        return;
      }
      setActive(current => {
        if (!current || !created.current) return current;
        if (now.status === 'ok' && now.draft.seed === current.seed && now.draft.tab === tab) return current;
        setNotice('taken');
        return null;
      });
    };
    window.addEventListener('storage', onStorage);
    return () => window.removeEventListener('storage', onStorage);
  }, [track.id, tab]);

  function start(next: Config) {
    // A result can stay open while another tab starts a new attempt.
    const current = readExamDraft(track.id);
    setStored(current);
    if (current.status === 'ok' || current.status === 'unreadable') {
      setNotice(null);
      setActive(null);
      return;
    }
    const started = Date.now();
    created.current = false;
    setPersisted(false);
    setNotice(null);
    setAttempt((a) => a + 1);
    // One seed per attempt: it picks the questions and the order of their options,
    // so a retry never shows the same options in the same places.
    setActive({ config: next, seed: `exam-${attempt + 1}-${started}`, started, deadline: started + next.minutes * 60_000 });
  }

  const save = useCallback((step: QuizStep) => {
    if (!active) return;
    const result = saveExamDraft({
      v: 1, track: track.id, generation, n: active.config.n, minutes: active.config.minutes,
      seed: active.seed, started: active.started, deadline: active.deadline,
      revision: questions.map(q => [q.id, signature(q)]),
      answers: step.review.map(r => ({
        chosen: r.chosen, ...(r.confirmed ? { time: r.confirmed.time, day: r.confirmed.day } : {}),
      })),
      chosen: step.chosen, conf: step.conf, tab, fresh: !created.current,
    });
    if (result === 'saved') {
      created.current = true;
      setPersisted(true);
      setNotice(null);
    } else if (result === 'taken' && created.current) {
      const current = readExamDraft(track.id);
      setStored(current);
      if (current.status === 'unavailable' || current.status === 'unreadable') {
        setPersisted(false);
        setNotice('failed');
      } else {
        setNotice('taken');
        setActive(null);
      }
    } else {
      // Full, blocked or occupied storage: the attempt goes on, unprotected, and says so.
      setPersisted(false);
      setNotice('failed');
    }
  }, [active, questions, track.id, generation, tab]);

  // Do not grade a persisted attempt until its removal succeeds. A failed
  // removal keeps the final answers frozen for an explicit retry.
  const claimFinish = useCallback((): boolean | 'retry' => {
    if (!active) return false;
    if (created.current) {
      const result = finishExamDraft(track.id, active.seed, tab);
      if (result === 'failed') {
        setPersisted(false);
        return 'retry';
      }
      if (result === 'changed') {
        setNotice('taken');
        setActive(null);
        setStored(readExamDraft(track.id));
        return false;
      }
    }
    // A completed result is no longer the owner of a pending draft.
    created.current = false;
    setStored({ status: 'none' });
    return true;
  }, [active, track.id, tab]);

  function resume(draft: ExamDraft, check: Extract<ExamDraftCheck, { review: unknown }>) {
    const mine = claimExamDraft(track.id, tab, draft);
    if (!mine) {
      setStored(readExamDraft(track.id));
      return;
    }
    let combo = 0;
    for (const r of check.review) combo = r.ok ? combo + 1 : 0;
    created.current = true;
    setPersisted(true);
    setNotice(null);
    setAttempt((a) => a + 1);
    setActive({
      config: { n: mine.n, minutes: mine.minutes }, seed: mine.seed, started: mine.started,
      // Time that ran out while away is graded on opening, with the answers confirmed so far.
      deadline: check.state === 'expired' ? Math.min(mine.deadline, Date.now()) : mine.deadline,
      resume: { idx: check.review.length, chosen: mine.chosen, conf: mine.conf, submitted: false, review: check.review, combo },
    });
  }

  const removeDisplayed = useCallback((expected: ExamDraftRead) => {
    const result = discardExamDraft(track.id, expected);
    if (result !== 'failed') setStored(readExamDraft(track.id));
    setNotice(result === 'cleared' ? null : result === 'changed' ? 'discard-changed' : 'discard-failed');
  }, [track.id]);

  function discard() {
    if (!window.confirm('¿Descartar este intento? Se borrarán sus respuestas y no se guardará ninguna nota.')) return;
    removeDisplayed(stored);
  }

  if (config && questions.length === 0) {
    return (
      <Panel>
        <div className="text-sm font-bold text-slate-100">
          Aún no hay preguntas suficientes en este track
        </div>
        <p className="mt-1 text-xs text-slate-400">
          El simulacro se construye con las preguntas de las lecciones
          disponibles. Vuelve cuando haya más contenido publicado.
        </p>
        <button
          onClick={() => setActive(null)}
          className="mt-3 rounded-lg border border-ink-600 px-4 py-2 text-sm font-semibold text-slate-200 hover:bg-ink-800"
        >
          ← Volver
        </button>
      </Panel>
    );
  }

  if (config) {
    return (
      <div>
        <PageTitle
          kicker={`Examen de práctica · ${track.name}`}
          title={`⏱️ ${track.exam.name}`}
          sub={`${questions.length} preguntas · ${config.minutes} minutos · sin feedback hasta el final, como el examen real.${
            penalty
              ? ` Cada fallo resta ${penaltyLabel(penalty)} de acierto; si dudas, puedes dejarla en blanco.`
              : ''
          } Objetivo: ≥${passPct}%.`}
        />
        {notice === 'failed' && (
          <p role="status" className="mb-4 border-l-2 border-amber-400 pl-3 text-sm leading-relaxed text-amber-100">
            No se puede guardar este intento en el navegador. Conserva esta pestaña abierta: si recargas
            o la cierras, puedes perder las respuestas que aún no se han guardado.
          </p>
        )}
        <QuizEngine
          key={attempt}
          questions={questions}
          mode="exam"
          reviewTrack={track.id}
          timeLimitSec={config.minutes * 60}
          deadlineAt={active!.deadline}
          resume={active!.resume}
          onStep={save}
          claimFinish={claimFinish}
          persisted={persisted}
          attemptSeed={seed}
          penalty={penalty}
          passPct={passPct}
          onFinish={(r) =>
            recordExam({
              date: new Date(active!.started).toISOString(),
              track: track.id,
              pct: r.pct,
              correct: r.correct,
              total: r.total,
              domains: r.domains,
              wrong: r.wrong,
              blank: r.blank,
              ...(penalty ? { penalty } : {}),
            })
          }
          onRetry={() => start(config)}
          resultExtra={(r: QuizResult) => (
            <Panel className="mb-4">
              <div className="mb-3 text-sm font-bold text-slate-100">
                Aciertos por dominio{penalty ? ' antes de restar los fallos' : ''}
              </div>
              <div className="space-y-2">
                {Object.entries(r.domains).map(([d, v]) => {
                  const p = Math.round((v.c / v.n) * 100);
                  return (
                    <div key={d}>
                      <div className="mb-0.5 flex justify-between text-xs">
                        <span className="text-slate-300">{d}</span>
                        <span className="font-mono text-slate-400">
                          {v.c}/{v.n} · {p}%
                        </span>
                      </div>
                      <Bar
                        value={p}
                        color={
                          p >= passPct
                            ? 'bg-emerald-400'
                            : p >= 50
                              ? 'bg-amber-400'
                              : 'bg-rose-400'
                        }
                      />
                    </div>
                  );
                })}
              </div>
              <button
                onClick={() => setActive(null)}
                className="mt-4 rounded-lg border border-ink-600 px-4 py-2 text-sm font-semibold text-slate-200 hover:bg-ink-800"
              >
                ← Volver al inicio del examen
              </button>
            </Panel>
          )}
        />
      </div>
    );
  }

  return (
    <div>
      <PageTitle
        kicker={track.name}
        title="⏱️ Examen de práctica"
        sub={`${track.exam.realFormat} Tu confianza se sigue registrando para la calibración.`}
      />

      {notice === 'taken' && (
        <p role="status" className="mb-4 border-l-2 border-amber-400 pl-3 text-sm leading-relaxed text-amber-100">
          Este intento continuó, se entregó o se descartó en otra pestaña. Aquí no se ha guardado ninguna nota.
        </p>
      )}
      {notice === 'discard-changed' && (
        <p role="status" className="mb-4 text-amber-100">El intento guardado cambió. No se ha descartado.</p>
      )}
      {notice === 'discard-failed' && (
        <p role="alert" className="mb-4 text-amber-100">No se pudo descartar el intento. Sigue guardado en este navegador.</p>
      )}
      <PausedExam
        track={track} stored={stored} generation={generation}
        onResume={resume} onDiscard={discard} onClearStale={removeDisplayed}
      />
      <p id="exam-interruption" className="mb-4 border-l-2 border-amber-400 pl-3 text-sm leading-relaxed text-slate-200">
        <strong>El reloj es tiempo real.</strong> Si recargas, cierras la pestaña o cambias de itinerario,
        el intento se conserva en este navegador con sus respuestas y podrás continuarlo, pero el tiempo
        sigue corriendo. La nota y los errores se guardan solo al finalizar.
      </p>
      <div className="mb-6 grid gap-3 sm:grid-cols-2">
        <button
          aria-describedby="exam-interruption"
          disabled={stored.status === 'ok' || stored.status === 'unreadable'}
          onClick={() => start(track.exam.sprint)}
          className="rounded-2xl border border-ink-600 bg-ink-900 p-6 text-left transition-colors hover:border-cyan-400 disabled:cursor-not-allowed disabled:opacity-50"
        >
          <div className="text-lg font-bold text-slate-50">🏃 Sprint</div>
          <div className="mt-1 text-sm text-slate-400">
            {track.exam.sprint.n} preguntas · {track.exam.sprint.minutes} minutos
          </div>
          <div className="mt-2 text-xs text-slate-500">
            Muestreo por dominio. Ideal para diagnóstico rápido.
          </div>
        </button>
        <button
          aria-describedby="exam-interruption"
          disabled={stored.status === 'ok' || stored.status === 'unreadable'}
          onClick={() => start(track.exam.full)}
          className="rounded-2xl border border-cyan-500/40 bg-gradient-to-br from-ink-900 to-cyan-950/30 p-6 text-left transition-colors hover:border-cyan-400 disabled:cursor-not-allowed disabled:opacity-50"
        >
          <div className="text-lg font-bold text-slate-50">🎓 Simulacro completo</div>
          <div className="mt-1 text-sm text-slate-400">
            {track.exam.full.n} preguntas · {track.exam.full.minutes} minutos
          </div>
          <div className="mt-2 text-xs text-slate-500">
            Pesos por dominio y ritmo del examen real.
          </div>
        </button>
      </div>

      <Panel>
        <div className="mb-3 text-sm font-bold text-slate-100">
          📜 Historial de exámenes
        </div>
        {exams.length === 0 ? (
          <p className="text-sm text-slate-500">
            Aún no has hecho ningún simulacro. El primero marca tu línea base —
            no esperes a "estar lista".
          </p>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="text-left text-xs text-slate-500">
                  <th className="py-1 pr-4">Fecha</th>
                  <th className="py-1 pr-4">Resultado</th>
                  <th className="py-1 pr-4">Preguntas</th>
                  <th className="py-1">Dominio más flojo</th>
                </tr>
              </thead>
              <tbody>
                {[...exams].reverse().map((e, i) => {
                  const worst = Object.entries(e.domains).sort(
                    (a, b) => a[1].c / a[1].n - b[1].c / b[1].n,
                  )[0];
                  return (
                    <tr key={i} className="border-t border-ink-700">
                      <td className="py-2 pr-4 font-mono text-xs text-slate-400">
                        {examDate(e.date)}
                      </td>
                      <td
                        className={`py-2 pr-4 font-bold ${
                          e.pct >= passPct ? 'text-emerald-400' : 'text-amber-400'
                        }`}
                      >
                        {e.pct}%
                      </td>
                      <td className="py-2 pr-4 text-slate-400">
                        {e.correct}/{e.total}
                        {e.penalty && e.wrong !== undefined
                          ? ` · ${e.wrong} ${e.wrong === 1 ? 'fallo' : 'fallos'} · ${e.blank ?? 0} en blanco`
                          : ''}
                      </td>
                      <td className="py-2 text-xs text-slate-400">
                        {worst ? worst[0] : '—'}
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        )}
      </Panel>
    </div>
  );
}

const action = 'min-h-11 rounded-lg px-4 py-2 text-sm font-semibold';

/** The attempt this browser holds for the track, and the two conscious choices: continue or discard. */
function PausedExam({ track, stored, generation, onResume, onDiscard, onClearStale }: {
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
