import type { QuizStep } from '../lib/lessonDraft';
import { recordMistakes, reviewPath, revealQuestions, type Confirmation } from '../lib/notebook';
import { useCallback, useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react';
import type { ReactNode } from 'react';
import type { Conf, Question, TrackId } from '../lib/types';
import { CONF_LABEL, STAKES } from '../lib/xp';
import { choiceOrder, todayStr } from '../lib/util';
import { fmtPoints, netScore, penaltyLabel, reviewRows } from '../lib/examScore';
import { useStore } from '../lib/store';
import { Bar } from './Bits';
import { md } from '../lib/md';
import { Link } from 'react-router-dom';
import { VIDEO_INVENTORY } from '../data/security/video-inventory';

const questionLang = (q: Question) => q.id.startsWith('op') ? 'es' : 'en';

export interface QuizResult {
  total: number;
  correct: number;
  /** Net percentage: with a penalty, wrong answers already subtract here. */
  pct: number;
  wrong: number;
  blank: number;
  /** Net points (correct − wrong × penalty, never below 0). */
  points: number;
  maxCombo: number;
  domains: Record<string, { n: number; c: number }>;
  /** chosen = -1 for a question left blank or not reached before time ran out. */
  review: { q: Question; chosen: number; ok: boolean; confirmed?: Confirmation }[];
}

interface Props {
  reviewTrack?: TrackId;
  resume?: QuizStep;
  onStep?: (step: QuizStep) => void;
  questions: Question[];
  mode: 'quiz' | 'boss' | 'exam' | 'placement';
  adversary?: string;
  timeLimitSec?: number;
  /** A resumed exam keeps its original end: the clock never restarts from timeLimitSec. */
  deadlineAt?: number;
  /**
   * Called right before an attempt is graded. False means another tab owns it.
   * 'retry' freezes confirmed answers until persistence permits finalization.
   */
  claimFinish?: () => boolean | 'retry';
  /** The attempt is stored locally, so leaving the page no longer loses it. */
  persisted?: boolean;
  /** Quiz and exam attempts keep one order from the prompt through review. */
  attemptSeed?: string;
  /** Exam mode only: points lost per wrong answer; enables «Dejar en blanco». */
  penalty?: number;
  /** Pass mark for the result banner (default 80, the lesson-quiz target). */
  passPct?: number;
  onFinish: (r: QuizResult) => void;
  onRetry?: () => void;
  resultExtra?: (r: QuizResult) => ReactNode;
}

const fmtTime = (s: number) =>
  `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;

export default function QuizEngine({
  reviewTrack, resume, onStep,
  questions,
  mode,
  adversary,
  timeLimitSec,
  deadlineAt,
  claimFinish,
  persisted,
  attemptSeed,
  penalty,
  passPct = 80,
  onFinish,
  onRetry,
  resultExtra,
}: Props) {
  const [saveFailed, setSaveFailed] = useState(false);
  const [missedOnly, setMissedOnly] = useState(false);
  const recordAnswer = useStore((s) => s.recordAnswer);
  const [generationAtMount] = useState(() => useStore.getState().resetGeneration);
  const generation = useStore((s) => s.resetGeneration);
  const stale = generation !== generationAtMount;
  const isCurrentAttempt = () => useStore.getState().resetGeneration === generationAtMount;

  const [idx, setIdx] = useState(resume?.idx ?? 0);
  const [chosen, setChosen] = useState<number | null>(resume?.chosen ?? null);
  const [conf, setConf] = useState<Conf>(resume?.conf ?? 'med');
  const [submitted, setSubmitted] = useState(resume?.submitted ?? false);
  const [lastDelta, setLastDelta] = useState<number | null>(null);
  const [combo, setCombo] = useState(resume?.combo ?? 0);
  const [review, setReview] = useState<QuizResult['review']>(resume?.review ?? []);
  const [result, setResult] = useState<QuizResult | null>(null);
  const [deadline] = useState(() => deadlineAt ?? (timeLimitSec ? Date.now() + timeLimitSec * 1000 : null));
  const [timeLeft, setTimeLeft] = useState(() =>
    deadlineAt ? Math.max(0, Math.ceil((deadlineAt - Date.now()) / 1000)) : timeLimitSec ?? 0);
  const finishedRef = useRef(false);
  const pendingFinishRef = useRef<QuizResult['review'] | null>(null);
  const [pendingFinish, setPendingFinish] = useState<QuizResult['review'] | null>(null);
  const prompt = useRef<HTMLParagraphElement>(null);
  const feedback = useRef<HTMLDivElement>(null);
  const resultHeading = useRef<HTMLHeadingElement>(null);
  const placement = mode === 'placement';
  const immediateFeedback = mode === 'quiz' || mode === 'boss';
  const pendingAnswers = useRef<{ ok: boolean; conf: Conf; combo: number }[]>([]);

  useLayoutEffect(() => {
    if (onStep && !result && !finishedRef.current &&
        useStore.getState().resetGeneration === generationAtMount)
      onStep({ idx, chosen: pendingFinish ? null : chosen, conf, submitted, review: pendingFinish ?? review, combo });
  }, [onStep, idx, chosen, conf, submitted, review, combo, result, pendingFinish, generationAtMount]);

  const q = questions[idx];
  // A restored correction is a new exposure, never another graded answer.
  const recoveredAnswer = resume?.submitted && submitted && idx === resume.idx;
  useLayoutEffect(() => {
    if (!reviewTrack || mode !== 'quiz' || !submitted || result) return;
    const shown = () => {
      if (!document.hidden && !revealQuestions(reviewTrack, generationAtMount, [q]))
        setSaveFailed(true);
    };
    if (recoveredAnswer) shown();
    document.addEventListener('visibilitychange', shown);
    return () => document.removeEventListener('visibilitychange', shown);
  }, [reviewTrack, mode, submitted, result, recoveredAnswer, generationAtMount, q]);

  // A paused attempt can span days. Only solutions brought into view in the
  // final review should postpone recall, not every earlier answer in the quiz.
  const solutions = useRef<HTMLDivElement>(null);
  useLayoutEffect(() => {
    if (!reviewTrack || !result || !solutions.current || typeof IntersectionObserver === 'undefined') return;
    const visible = new Set<string>();
    // Batch scrolling through a long exam. Flush before leaving, including
    // transitions to the notebook that read local storage on their first render.
    const pending = new Set<string>();
    let timer: number | undefined;
    const flush = () => {
      clearTimeout(timer);
      timer = undefined;
      if (!pending.size) return;
      const seen = questions.filter(question => pending.has(question.id));
      pending.clear();
      if (!revealQuestions(reviewTrack, generationAtMount, seen)) setSaveFailed(true);
    };
    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) {
        const id = (entry.target as HTMLElement).dataset.solution!;
        if (entry.isIntersecting && entry.intersectionRatio >= 0.5) {
          visible.add(id);
          if (!document.hidden) pending.add(id);
        } else visible.delete(id);
      }
      if (pending.size && timer === undefined) timer = window.setTimeout(flush, 250);
    }, { threshold: 0.5 });
    solutions.current.querySelectorAll('[data-solution]').forEach(node => observer.observe(node));
    const onReturn = () => {
      if (!document.hidden) visible.forEach(id => pending.add(id));
      flush();
    };
    window.addEventListener('pagehide', flush);
    document.addEventListener('click', flush, true);
    document.addEventListener('visibilitychange', onReturn);
    return () => {
      observer.disconnect();
      window.removeEventListener('pagehide', flush);
      document.removeEventListener('click', flush, true);
      flush();
      document.removeEventListener('visibilitychange', onReturn);
    };
  }, [reviewTrack, mode, result, questions, missedOnly, generationAtMount]);

  // XP, achievements and the combo counter would reveal correct answers during
  // a blind assessment. Credit submitted answers when the attempt ends or exits.
  const creditAnswers = useCallback(() => {
    if (useStore.getState().resetGeneration !== generationAtMount) {
      pendingAnswers.current.length = 0;
      return;
    }
    for (const answer of pendingAnswers.current.splice(0)) {
      recordAnswer(answer.ok, answer.conf, { combo: answer.combo, stakes: false, calibrated: !placement, xp: !placement });
    }
  }, [recordAnswer, placement, generationAtMount]);

  useEffect(() => {
    const onPageHide = (event: PageTransitionEvent) => { if (!event.persisted) creditAnswers(); };
    window.addEventListener('pagehide', onPageHide);
    return () => {
      window.removeEventListener('pagehide', onPageHide);
      creditAnswers();
    };
  }, [creditAnswers]);

  // stable per-attempt choice shuffles
  const choiceOrders = useMemo(
    () =>
      new Map(
        questions.map((q) => [
          q.id,
          choiceOrder(q, attemptSeed || `${questions.length}-${mode}`),
        ]),
      ),
    [questions, mode, attemptSeed],
  );

  const total = questions.length;
  const correctCount = review.filter((r) => r.ok).length;
  const allowedWrong = total - Math.ceil(total * 0.8);

  function buildResult(rev: QuizResult['review']): QuizResult {
    const domains: QuizResult['domains'] = {};
    let streak = 0;
    let maxCombo = 0;
    for (const r of rev) {
      streak = r.ok ? streak + 1 : 0;
      maxCombo = Math.max(maxCombo, streak);
      const d = (domains[r.q.domain] ??= { n: 0, c: 0 });
      d.n += 1;
      if (r.ok) d.c += 1;
    }
    const correct = rev.filter((r) => r.ok).length;
    const blank = rev.filter((r) => r.chosen < 0).length;
    const wrong = rev.length - correct - blank;
    const { points, pct } = netScore(correct, wrong, total, penalty ?? 0);
    return {
      total,
      correct,
      wrong,
      blank,
      points,
      pct,
      maxCombo,
      domains,
      review: rev,
    };
  }

  function finish(rev: QuizResult['review']) {
    if (finishedRef.current || useStore.getState().resetGeneration !== generationAtMount) return;
    const frozen = pendingFinishRef.current ?? rev;
    finishedRef.current = true;
    const claim = claimFinish?.();
    if (claim === 'retry') {
      finishedRef.current = false;
      pendingFinishRef.current = frozen;
      setPendingFinish(frozen);
      return;
    }
    if (claim === false) return;
    pendingFinishRef.current = null;
    setPendingFinish(null);
    creditAnswers();
    // unanswered questions score nothing: blank (no penalty) and not correct
    const answeredIds = new Set(frozen.map((r) => r.q.id));
    const full = [
      ...frozen,
      ...questions
        .filter((qq) => !answeredIds.has(qq.id))
        .map((qq) => ({ q: qq, chosen: -1, ok: false })),
    ];
    const r = buildResult(full);
    if (mode === 'exam' && !recordMistakes(reviewTrack ?? useStore.getState().track, generationAtMount, full)) setSaveFailed(true);
    setResult(r);
    onFinish(r);
  }

  // Protect work in common timed exams once a response exists. Independent
  // Security+ forms have their own persistence and never mount this guard.
  const unsavedExam = mode === 'exam' && !result && (chosen !== null || review.length > 0);
  useEffect(() => {
    if (!unsavedExam || stale) return;
    const warn = (event: BeforeUnloadEvent) => {
      if (finishedRef.current || persisted) return;
      event.preventDefault();
      event.returnValue = true;
    };
    window.addEventListener('beforeunload', warn);
    return () => window.removeEventListener('beforeunload', warn);
  }, [unsavedExam, persisted, stale]);

  // countdown timer
  useEffect(() => {
    if (deadline === null || result || stale || pendingFinish) return;
    const tick = () => setTimeLeft(Math.max(0, Math.ceil((deadline - Date.now()) / 1000)));
    const h = setInterval(tick, 1000);
    document.addEventListener('visibilitychange', tick);
    return () => {
      clearInterval(h);
      document.removeEventListener('visibilitychange', tick);
    };
  }, [deadline, result, stale, pendingFinish]);

  useEffect(() => {
    if (timeLimitSec && timeLeft === 0 && !result && !pendingFinishRef.current) finish(review);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [timeLeft]);

  useLayoutEffect(() => {
    if (result) resultHeading.current?.focus();
    else if (submitted || idx > 0) {
      // The sticky header and the former submit position can hide part of the text.
      const target = submitted ? feedback.current : prompt.current;
      target?.focus({ preventScroll: true });
      const reveal = () => target?.scrollIntoView({ block: 'start', behavior: 'instant' });
      // PageContent resets the scroll after child layout effects on route entry.
      if (resume && idx === resume.idx && submitted === resume.submitted) {
        const frame = requestAnimationFrame(reveal);
        return () => cancelAnimationFrame(frame);
      }
      reveal();
    }
  }, [idx, submitted, result, resume]);

  // A reset in another tab invalidates this attempt, including its answer
  // and result callbacks. Reopen from the panel to start a fresh session.
  if (stale) return (
    <div role="alert" className="space-y-3 rounded-xl border border-amber-500 p-4 text-slate-200">
      <p>Este intento pertenece a un perfil anterior. El progreso se reinició y no se guardarán más respuestas.</p>
      <Link to="/" className="block min-h-11 text-cyan-300 underline">Volver al panel</Link>
    </div>
  );
  if (pendingFinish) return (
    <div role="alert" data-unsaved-exam={!persisted || undefined} data-saved-exam={persisted || undefined}
      className="space-y-3 rounded-xl border border-amber-500 p-4 text-slate-200">
      <h2 className="font-bold">No se ha podido finalizar el intento guardado.</h2>
      <p>Las respuestas confirmadas quedan cerradas. No se ha guardado la nota; conserva esta pestaña abierta y reintenta finalizar.</p>
      <button type="button" className="min-h-11 rounded-lg bg-cyan-400 px-4 py-2 font-semibold text-ink-950"
        onClick={() => finish(pendingFinish)}>Reintentar finalizar</button>
    </div>
  );
  if (!q && !result) return null;

  // ------------------------------------------------------------------ result
  if (result) {
    const rows = reviewRows(result.review, missedOnly);
    const passed = result.pct >= passPct;
    const penalised = mode === 'exam' && !!penalty;
    return (
      <div className="animate-pop-in" data-quiz-result>
        <div
          className={`mb-6 rounded-2xl border p-6 text-center ${
            passed
              ? 'border-emerald-500/50 bg-emerald-950/30'
              : 'border-rose-500/50 bg-rose-950/30'
          }`}
        >
          <h2 ref={resultHeading} tabIndex={-1} className="scroll-mt-32 text-5xl font-black text-slate-50">
            <span className="sr-only">Resultado </span>{result.pct}%
          </h2>
          <div className="mt-1 text-sm text-slate-300">
            {mode === 'exam' ? (
              <>
                {result.correct} {result.correct === 1 ? 'acierto' : 'aciertos'} ·{' '}
                {result.wrong} {result.wrong === 1 ? 'fallo' : 'fallos'} · {result.blank} en blanco ·{' '}
                {penalised ? (
                  <>nota neta {fmtPoints(result.points)}/{result.total}</>
                ) : (
                  <span className="whitespace-nowrap">combo máx 🔥{result.maxCombo}</span>
                )}
              </>
            ) : (
              <>
                {result.correct}/{result.total} correctas · combo máx 🔥{result.maxCombo}
              </>
            )}
          </div>
          {mode === 'exam' && (
            <p className="mt-2 text-sm text-slate-300">
              {result.blank > 0 && 'Las preguntas que no llegaste a contestar también cuentan como blancas. '}
              Los XP te ayudan a subir de nivel y no cambian la nota.
            </p>
          )}
          {penalised && (
            <div className="mt-1 text-xs text-slate-400">
              Cada fallo resta {penaltyLabel(penalty!)} de acierto. Las preguntas en blanco no suman ni
              restan.
            </div>
          )}
          <div
            className={`mt-2 font-semibold ${passed ? 'text-emerald-300' : 'text-rose-300'}`}
          >
            {mode === 'boss'
              ? passed
                ? `⚔️ ${adversary ?? 'El adversario'} ha caído`
                : `${adversary ?? 'El adversario'} resiste — necesitas ≥${passPct}%`
              : passed
                ? '¡Superado!'
                : `Sigue practicando — objetivo ≥${passPct}%`}
          </div>
        </div>

        {(mode === 'quiz' || mode === 'exam') && (
          <div className="my-4">
            {saveFailed && <p role="status">No se pudo guardar el intento en el cuaderno local.</p>}
            <Link to="/errors" className="text-cyan-300 underline">Abrir cuaderno de errores</Link>
            {mode === 'exam' && <p className="mt-2 text-sm text-slate-300">
              Puedes practicar ahora. Para que un acierto cuente como espaciado, espera al menos 24 horas desde que viste la solución y respeta la fecha de repaso del cuaderno.
            </p>}
          </div>
        )}
        {resultExtra?.(result)}

        <div className="mb-4 flex flex-wrap gap-2">
          {onRetry && (
            <button
              onClick={() => { if (isCurrentAttempt()) onRetry(); }}
              className="rounded-lg bg-cyan-500 px-4 py-2 text-sm font-semibold text-ink-950 hover:bg-cyan-400"
            >
              ↻ Reintentar
            </button>
          )}
        </div>

        <h3 className="mb-3 text-sm font-bold uppercase tracking-wider text-slate-400">
          Revisión
        </h3>
        {result.correct > 0 && result.correct < result.total && (
          <div className="mb-3 flex flex-wrap items-center justify-between gap-x-3 text-sm">
            <label className="flex min-h-11 cursor-pointer items-center gap-2 text-cyan-200">
              <input
                type="checkbox"
                className="size-5 accent-cyan-400"
                checked={missedOnly}
                onChange={(event) => setMissedOnly(event.target.checked)}
              />
              Solo fallos y preguntas en blanco
            </label>
            <span role="status" className="text-slate-300">
              {rows.length} de {result.total} preguntas
            </span>
          </div>
        )}
        <div className="space-y-3" ref={solutions}>
          {rows.map(({ answer: r, number }) => (
            <div
              key={r.q.id}
              className={`rounded-xl border p-4 [overflow-wrap:anywhere] ${
                r.ok
                  ? 'border-emerald-500/20 bg-ink-900'
                  : 'border-rose-500/30 bg-ink-900'
              }`}
            >
              <div className="mb-1 text-sm font-medium text-slate-200">
                <span className="mr-2 font-mono text-xs text-slate-300">Pregunta {number}</span>
                <span aria-hidden="true">{r.ok ? '✅' : r.chosen < 0 ? '⚪' : '❌'}</span>{' '}
                <span className="sr-only">{r.ok ? 'Acierto' : r.chosen < 0 ? 'En blanco' : 'Fallo'}. </span>
                <span lang={questionLang(r.q)}>{md(r.q.prompt)}</span>
              </div>
              {!r.ok && (
                <div className="text-xs text-rose-300">
                  Tu respuesta:{' '}
                  {r.chosen >= 0 ? <span lang={questionLang(r.q)}>{md(r.q.choices[r.chosen])}</span> : '(en blanco)'}
                </div>
              )}
              <div className="text-xs text-emerald-300" data-solution={reviewTrack ? r.q.id : undefined}>
                Correcta: <span lang={questionLang(r.q)}>{md(r.q.choices[r.q.answer])}</span>
              </div>
              <div className="mt-1 text-xs leading-relaxed text-slate-400">
                <span lang={questionLang(r.q)}>{md(r.q.explain)}</span>
              </div>
              {r.q.choiceExplanations ? (
                <details className="mt-2 text-xs text-slate-300">
                  <summary className="min-h-11 cursor-pointer py-3 text-cyan-300">
                    Comparar todas las opciones
                  </summary>
                  <ul lang={questionLang(r.q)} className="space-y-2">
                    {choiceOrders.get(r.q.id)!.map(i => (
                      <li key={i}><strong>{md(r.q.choices[i])}:</strong> {md(r.q.choiceExplanations![i])}</li>
                    ))}
                  </ul>
                </details>
              ) : null}
              {!placement && /q\d+$/.test(r.q.id) && (
                <ReviewLinks lessonId={r.q.id.replace(/q\d+$/, '')} target={r.q.reviewTarget} objectives={r.q.objectiveIds} number={number} />
              )}
            </div>
          ))}
        </div>
      </div>
    );
  }

  // ---------------------------------------------------------------- question
  const order = choiceOrders.get(q.id)!;
  const expired = () => {
    if (pendingFinishRef.current) return true;
    if (deadline === null || Date.now() < deadline) return false;
    finish(review);
    return true;
  };

  const submit = () => {
    if (!isCurrentAttempt() || chosen === null || submitted || expired()) return;
    const ok = chosen === q.answer;
    const newCombo = ok ? combo + 1 : 0;
    setCombo(newCombo);
    if (immediateFeedback) setLastDelta(recordAnswer(ok, conf, { combo: newCombo }));
    else pendingAnswers.current.push({ ok, conf, combo: newCombo });
    if (mode === 'quiz' && useStore.getState().resetGeneration === generationAtMount)
      setSaveFailed(!recordMistakes(reviewTrack ?? useStore.getState().track, generationAtMount, [{ q, chosen }]));
    const confirmed = mode === 'exam' ? { time: Date.now(), day: todayStr() } : undefined;
    const rev = [...review, { q, chosen, ok, confirmed }];
    setReview(rev);
    if (mode === 'exam' || placement) {
      // no per-question reveal: the whole review comes at the end
      if (idx + 1 >= total) finish(rev);
      else {
        setIdx(idx + 1);
        setChosen(null);
        setConf('med');
      }
    } else {
      setSubmitted(true);
    }
  };

  // Exam with negative marking: leaving a question blank is a real decision.
  const leaveBlank = () => {
    if (!isCurrentAttempt() || submitted || mode !== 'exam' || expired()) return;
    const rev = [...review, { q, chosen: -1, ok: false }];
    setReview(rev);
    setCombo(0);
    if (idx + 1 >= total) finish(rev);
    else {
      setIdx(idx + 1);
      setChosen(null);
      setConf('med');
    }
  };

  const next = () => {
    if (!isCurrentAttempt()) return;
    if (idx + 1 >= total) {
      finish(review);
    } else {
      setIdx(idx + 1);
      setChosen(null);
      setConf('med');
      setSubmitted(false);
      setLastDelta(null);
    }
  };

  return (
    <div data-unsaved-exam={(unsavedExam && !persisted) || undefined} data-saved-exam={(mode === 'exam' && !result && persisted) || undefined}>
      {saveFailed && <p role="status">No se pudo guardar el intento en el cuaderno local.</p>}
      {/* status bar */}
      <div className="mb-4 flex flex-wrap items-center gap-3">
        <span className="font-mono text-xs text-slate-400">
          {idx + 1}/{total}
        </span>
        <div className="min-w-24 flex-1">
          <Bar value={(idx / total) * 100} />
        </div>
        {immediateFeedback && combo >= 2 && (
          <span className="animate-pop-in rounded-full bg-amber-950 px-2.5 py-1 text-xs font-bold text-amber-300">
            🔥 x{combo}
          </span>
        )}
        {timeLimitSec ? (
          <span
            className={`rounded-full border px-2.5 py-1 font-mono text-xs font-bold ${
              timeLeft < 60
                ? 'border-rose-500/50 bg-rose-950 text-rose-300'
                : 'border-ink-600 bg-ink-800 text-slate-300'
            }`}
          >
            ⏱ {fmtTime(timeLeft)}
          </span>
        ) : null}
      </div>

      {/* boss HP */}
      {mode === 'boss' && (
        <div className="animate-boss-glow mb-4 rounded-xl border border-rose-500/40 bg-ink-900 p-3">
          <div className="mb-1 flex items-center justify-between text-xs">
            <span className="font-mono font-bold tracking-wider text-rose-300">
              ☠️ {adversary}
            </span>
            <span className="text-slate-400">
              Fallos: {review.filter((r) => !r.ok).length}/{allowedWrong}{' '}
              permitidos
            </span>
          </div>
          <Bar
            value={100 * (1 - correctCount / total)}
            color="bg-rose-500"
            className="h-3"
          />
        </div>
      )}

      <div className="rounded-2xl border border-ink-700 bg-ink-900 p-5 [overflow-wrap:anywhere]">
        <div className="mb-1 font-mono text-[10px] uppercase tracking-[0.2em] text-slate-500">
          {q.domain}
        </div>
        <p ref={prompt} tabIndex={-1} lang={questionLang(q)} className="mb-4 scroll-mt-32 font-medium leading-relaxed text-slate-100">
          {md(q.prompt)}
        </p>

        <div role="group" aria-label="Opciones de respuesta" className="flex flex-col gap-2">
          {order.map((origIdx) => {
            const c = q.choices[origIdx];
            let cls =
              'rounded-lg border px-3 py-2.5 text-left text-sm transition-colors ';
            if (!submitted) {
              cls +=
                chosen === origIdx
                  ? 'border-cyan-400 bg-cyan-950/40 text-slate-100'
                  : 'border-ink-600 bg-ink-850 text-slate-300 hover:border-ink-500 hover:bg-ink-800';
            } else if (origIdx === q.answer) {
              cls += 'border-emerald-500 bg-emerald-950/40 text-emerald-200';
            } else if (origIdx === chosen) {
              cls += 'border-rose-500 bg-rose-950/40 text-rose-200 animate-shake';
            } else {
              cls += 'border-ink-700 bg-ink-900 text-slate-500';
            }
            return (
              <button
                key={origIdx}
                lang={questionLang(q)}
                className={cls}
                disabled={submitted}
                aria-pressed={chosen === origIdx}
                onClick={() => setChosen(origIdx)}
              >
                {md(c)}
              </button>
            );
          })}
        </div>

        {/* confidence bet */}
        {!submitted && !placement && (
          <fieldset className="mt-5 min-w-0" aria-describedby="confidence-help">
            <legend className="text-sm font-semibold text-slate-200">
              ¿Cuánta confianza tienes en tu respuesta?
            </legend>
            <p id="confidence-help" className="mb-2 mt-1 text-xs leading-relaxed text-slate-300">
              {immediateFeedback
                ? 'Elige de menor a mayor confianza. XP base por acierto y por fallo.'
                : 'De menor a mayor confianza. La elección no cambia la nota ni los XP.'}
            </p>
            <div className="flex flex-wrap gap-2">
              {(['low', 'med', 'high'] as Conf[]).map((c) => (
                <button
                  key={c}
                  aria-pressed={conf === c}
                  onClick={() => setConf(c)}
                  className={`min-h-11 rounded-lg border px-3 py-2 text-xs font-semibold transition-colors ${
                    conf === c
                      ? c === 'high'
                        ? 'border-fuchsia-400 bg-fuchsia-950/50 text-fuchsia-200'
                        : c === 'med'
                          ? 'border-cyan-400 bg-cyan-950/50 text-cyan-200'
                          : 'border-slate-400 bg-ink-700 text-slate-200'
                      : 'border-ink-600 bg-ink-850 text-slate-400 hover:bg-ink-800'
                  }`}
                >
                  <span lang="en">{CONF_LABEL[c]}</span>
                  {immediateFeedback && (
                    <>
                      <span aria-hidden="true" className="ml-1.5 font-mono">
                        +{STAKES[c].win}/{STAKES[c].lose ? `−${STAKES[c].lose}` : 0}
                      </span>
                      <span className="sr-only">
                        {' '}Ganas {STAKES[c].win} XP al acertar. {STAKES[c].lose
                          ? `Pierdes ${STAKES[c].lose} XP al fallar.`
                          : 'No pierdes XP al fallar.'}
                      </span>
                    </>
                  )}
                </button>
              ))}
            </div>
          </fieldset>
        )}

        {/* reveal */}
        {submitted && (
          <div
            ref={feedback}
            tabIndex={-1}
            role="group"
            aria-labelledby="answer-verdict"
            aria-describedby={recoveredAnswer ? 'recall-notice answer-reason' : 'answer-reason'}
            className={`scroll-mt-32 animate-pop-in mt-4 rounded-lg border px-4 py-3 text-sm ${
              chosen === q.answer
                ? 'border-emerald-500/40 bg-emerald-950/30'
                : 'border-rose-500/40 bg-rose-950/30'
            }`}
          >
            <div id="answer-verdict" className="mb-1 flex items-center gap-2 font-semibold text-slate-100">
              {chosen === q.answer ? '✓ Correcto' : '✗ Incorrecto'}
              {lastDelta !== null && lastDelta !== 0 && (
                <span
                  className={`font-mono text-xs ${lastDelta > 0 ? 'text-emerald-400' : 'text-rose-400'}`}
                >
                  {lastDelta > 0 ? `+${lastDelta}` : lastDelta} XP
                </span>
              )}
            </div>
            {recoveredAnswer && <div id="recall-notice" className="mb-2 text-slate-200">
              Has vuelto a ver la solución. Si la pregunta está pendiente en el cuaderno, espera al menos 24 horas y respeta la fecha de repaso para que el acierto cuente como espaciado.
            </div>}
            <div id="answer-reason">
              {chosen !== q.answer && (
                <p className="mb-2 text-emerald-200">Correcta: <span lang={questionLang(q)}>{md(q.choices[q.answer])}</span></p>
              )}
              {/* The reason this option fails is most useful at the moment of the mistake. */}
              {chosen !== null && chosen !== q.answer && q.choiceExplanations?.[chosen] && (
                <p lang={questionLang(q)} className="mb-2 leading-relaxed text-slate-200" data-chosen-reason>
                  <span lang="es" className="font-semibold text-rose-200">Tu respuesta: </span>{md(q.choiceExplanations[chosen])}
                </p>
              )}
              <p lang={questionLang(q)} className="leading-relaxed text-slate-300">{md(q.explain)}</p>
            </div>
          </div>
        )}

        <div className="mt-5 flex justify-end gap-2">
          {!submitted && mode === 'exam' && penalty ? (
            <button
              onClick={leaveBlank}
              className="rounded-lg border border-ink-600 px-4 py-2 text-sm font-semibold text-slate-300 transition-colors hover:bg-ink-800"
            >
              Dejar en blanco
            </button>
          ) : null}
          {!submitted ? (
            <button
              onClick={submit}
              disabled={chosen === null}
              className="rounded-lg bg-cyan-500 px-5 py-2 text-sm font-bold text-ink-950 transition-colors hover:bg-cyan-400 disabled:cursor-not-allowed disabled:bg-ink-700 disabled:text-slate-500"
            >
              {(mode === 'exam' || placement) && idx + 1 >= total
                ? 'Terminar'
                : 'Responder'}
            </button>
          ) : (
            <button
              onClick={next}
              className="rounded-lg bg-slate-200 px-5 py-2 text-sm font-bold text-ink-950 transition-colors hover:bg-white"
            >
              {idx + 1 >= total ? 'Ver resultado' : 'Siguiente →'}
            </button>
          )}
        </div>
      </div>
    </div>
  );
}

function ReviewLinks({ lessonId, target, objectives, number }: {
  target?: Question['reviewTarget'];
  lessonId: string;
  objectives?: readonly string[];
  number: number;
}) {
  const videos = VIDEO_INVENTORY.filter(v => v.status === 'integrated' && v.lessonId === lessonId &&
    (!target || target.video === 'lesson' || target.videoId === v.id));
  const style = 'inline-flex min-h-11 max-w-full items-center text-cyan-300 underline';
  return (
    <div className="mt-3 flex flex-wrap gap-x-3 gap-y-1 text-xs">
      {/* A new tab keeps this correction exactly where it is while the lesson is reread. */}
      <Link className={style} to={reviewPath(lessonId, target)} target="_blank" rel="noopener">
        {target ? 'Repasar · ' + target.label : objectives ? 'Repasar objetivo ' + objectives.join(', ') : 'Repasar la lección'}
        {target && objectives && <span className="ml-1"> (objetivo {objectives.join(', ')})</span>}
        <span aria-hidden="true" className="ml-1">↗</span>
        <span className="sr-only"> de la pregunta {number}, se abre en otra pestaña</span>
      </Link>
      {videos.map(v => (
        <Link key={v.id} className={style} to={`/learn/${lessonId}?video=${v.id}&start=0`}>
          {target?.videoId ? 'Ver vídeo' : 'Ver vídeo de la lección'} · {v.title}
        </Link>
      ))}
    </div>
  );
}
