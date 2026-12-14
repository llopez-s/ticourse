import { useLayoutEffect, useMemo, useState } from 'react';
import { guardExamHistory } from '../lib/examHistory';
import { Navigate, useLocation } from 'react-router-dom';
import { useStore } from '../lib/store';
import { sampleScope } from '../data/examSample';
import QuizEngine, { type QuizResult } from '../components/QuizEngine';
import { todayStr } from '../lib/util';
import { penaltyLabel } from '../lib/examScore';
import { Bar, PageTitle, Panel } from '../components/Bits';
import { lazy } from 'react';
import loaders from 'virtual:course-exam-loaders';
import type { ExamScope } from '../data/examSample';

type Config = { n: number; minutes: number };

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

function Exam({ track }: { track: ExamScope }) {
  const recordExam = useStore((s) => s.recordExam);
  const allExams = useStore((s) => s.exams);
  const exams = allExams.filter((e) => e.track === track.id);
  const passPct = track.exam.passPct;
  const penalty = track.exam.penalty;
  const [config, setConfig] = useState<Config | null>(null);
  const [attempt, setAttempt] = useState(0);

  const location = useLocation();
  useLayoutEffect(() => {
    if (config) return guardExamHistory();
  }, [config, location.key]);

  // One seed per attempt: it picks the questions and the order of their options,
  // so a retry never shows the same options in the same places.
  const seed = useMemo(() => `exam-${attempt}-${Date.now()}`, [attempt]);
  const questions = useMemo(
    () => (config ? sampleScope(track, config.n, seed) : []),
    [config, seed, track],
  );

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
          onClick={() => setConfig(null)}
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
        <QuizEngine
          key={attempt}
          questions={questions}
          mode="exam"
          reviewTrack={track.id}
          timeLimitSec={config.minutes * 60}
          attemptSeed={seed}
          penalty={penalty}
          passPct={passPct}
          onFinish={(r) =>
            recordExam({
              date: todayStr(),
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
          onRetry={() => setAttempt((a) => a + 1)}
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
                onClick={() => setConfig(null)}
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

      <p id="exam-interruption" className="mb-4 border-l-2 border-amber-400 pl-3 text-sm leading-relaxed text-slate-200">
        <strong>Reserva tiempo para terminar.</strong> Si sales, cambias de itinerario o recargas,
        perderás el intento. Las respuestas confirmadas cuentan como actividad, pero solo al finalizar
        se guardan la nota y los errores.
      </p>
      <div className="mb-6 grid gap-3 sm:grid-cols-2">
        <button
          aria-describedby="exam-interruption"
          onClick={() => {
            setAttempt((a) => a + 1);
            setConfig(track.exam.sprint);
          }}
          className="rounded-2xl border border-ink-600 bg-ink-900 p-6 text-left transition-colors hover:border-cyan-400"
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
          onClick={() => {
            setAttempt((a) => a + 1);
            setConfig(track.exam.full);
          }}
          className="rounded-2xl border border-cyan-500/40 bg-gradient-to-br from-ink-900 to-cyan-950/30 p-6 text-left transition-colors hover:border-cyan-400"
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
                        {e.date}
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
