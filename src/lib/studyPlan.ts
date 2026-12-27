import type { ExamDraftRead } from './examDraft';

/**
 * «Tengo diez minutos. ¿Qué estudio ahora?» A pure function from what the app
 * already knows locally (reading marks, notebook, card queue, paused attempts)
 * to a short ordered session. No network, no tracking, no new formula: it only
 * decides what to show first. Minutes are rough estimates and are labelled so.
 */
export const PLAN_MINUTES = [5, 10, 20, 30] as const;
export type PlanMinutes = (typeof PLAN_MINUTES)[number];

export type PlanKind =
  | 'exam-resume' | 'series' | 'review' | 'cards' | 'lesson' | 'quiz' | 'practice' | 'exam' | 'new-cards';

export interface PlanSignals {
  budget: PlanMinutes;
  /** The learner said they are preparing for the exam: practice before new reading. */
  examPrep?: boolean;
  /** Steps the learner dismissed in this visit. */
  skipped?: readonly PlanKind[];
  /** A timed exam paused in this browser; its clock keeps running. */
  examPaused?: { minutesLeft: number; answered: number; total: number };
  /** A notebook review series left half-way. */
  series?: { left: number };
  /** Notebook questions whose spaced review is due today. */
  dueMistakes: number;
  /** Other notebook questions not yet consolidated (answered or missed recently). */
  pendingMistakes: number;
  cardsDue: number;
  cardsFresh: number;
  /** Next unread lesson of the main path, if any. */
  lesson?: { id: string; title: string; minutes: number; resumeAt?: number; blocks?: number };
  /** A lesson read whose quiz has no mark yet. */
  quiz?: { id: string; title: string; questions: number };
  /** The read lesson with the lowest quiz mark below the target. */
  practice?: { id: string; title: string; questions: number; best: number };
  /** Short timed exam of the track. */
  sprint?: { minutes: number; n: number };
  /** Whole days since the last recorded activity; null for a new learner. */
  daysAway: number | null;
  /** Lessons read or convalidated so far. */
  lessonsDone: number;
}

/** Snapshot used by the dashboard without loading an exam bank. Wake only when
 * the displayed whole minute changes, or at expiry; a completed attempt
 * already points to correction and needs no clock. */
export function pausedExamClock(read: ExamDraftRead | null, generation: number, now: number): {
  paused: PlanSignals['examPaused']; refreshIn: number | null;
} {
  if (read?.status !== 'ok' || read.draft.generation !== generation)
    return { paused: undefined, refreshIn: null };
  const draft = read.draft;
  const left = Math.max(0, draft.deadline - now);
  const answered = draft.answers.length;
  const total = draft.revision.length;
  return {
    paused: { minutesLeft: Math.ceil(left / 60_000), answered, total },
    refreshIn: left > 0 && answered < total ? (left - 1) % 60_000 + 1 : null,
  };
}

export interface PlanStep {
  kind: PlanKind;
  /** Rough estimate. */
  minutes: number;
  to: string;
  title: string;
  /** One short sentence: why this, now. */
  why: string;
}

export interface StudyPlan {
  steps: PlanStep[];
  /** Sum of the estimates; may be below the budget when little is pending. */
  minutes: number;
  /** One sentence the learner can read at a glance. */
  summary: string;
  /** Shown when the backlog was trimmed on purpose. */
  note?: string;
  profile: 'new' | 'returning' | 'long-absence' | 'finished' | 'exam-prep' | 'paused-exam';
}

const QUESTION_MIN = 1.5;
const CARD_MIN = 0.4;
/** After this many days away the session shrinks the backlog instead of showing all of it. */
export const LONG_ABSENCE_DAYS = 14;

const plural = (n: number, one: string, many: string) => `${n} ${n === 1 ? one : many}`;
const ceil = (n: number) => Math.max(1, Math.ceil(n));

function join(parts: string[]) {
  if (parts.length <= 1) return parts.join('');
  return `${parts.slice(0, -1).join(', ')} y ${parts[parts.length - 1]}`;
}

export function buildPlan(sig: PlanSignals): StudyPlan {
  const skipped = new Set(sig.skipped ?? []);
  const budget = sig.budget;
  const longAbsence = sig.daysAway !== null && sig.daysAway >= LONG_ABSENCE_DAYS;
  const finished = !sig.lesson;
  const steps: PlanStep[] = [];
  const phrases: string[] = [];
  let left: number = budget;
  const add = (step: PlanStep, phrase: string) => {
    steps.push(step);
    phrases.push(phrase);
    left -= step.minutes;
  };
  const one = budget === 5;
  const room = () => !(one && steps.length) && left >= 2;

  // A running clock beats everything else: nothing below can be recovered later.
  if (sig.examPaused && !skipped.has('exam-resume')) {
    const p = sig.examPaused;
    if (p.minutesLeft <= 0 || p.answered >= p.total) {
      const completed = p.answered >= p.total;
      const why = completed
        ? 'Confirmaste todas las respuestas: abre el examen para corregir y ver el resultado.'
        : 'Se agotó el tiempo: abre el examen para corregir las respuestas guardadas y ver el resultado.';
      return {
        steps: [{ kind: 'exam-resume', minutes: 1, to: '/exam', title: 'Corregir y ver el resultado', why }],
        minutes: 1, profile: 'paused-exam', summary: why,
      };
    }
    const minutes = Math.min(p.minutesLeft, budget);
    const step: PlanStep = {
      kind: 'exam-resume', minutes, to: '/exam',
      title: `Continuar el examen · pregunta ${Math.min(p.answered + 1, p.total)} de ${p.total}`,
      why: `Su reloj sigue corriendo: quedan unos ${p.minutesLeft} min.`,
    };
    return {
      steps: [step], minutes, profile: 'paused-exam',
      summary: `Tienes un examen a medias y su reloj no se detiene. Te quedan unos ${p.minutesLeft} min para terminarlo.`,
    };
  }

  // 1. Retrieval that is due: short, and it loses value if postponed.
  const reviewShare = one ? 1 : sig.examPrep || finished ? 0.5 : 0.4;
  if (sig.series && sig.series.left > 0 && !skipped.has('series') && room()) {
    const n = sig.series.left;
    add({
      kind: 'series', minutes: Math.min(ceil(n * QUESTION_MIN), Math.max(2, left)), to: '/errors?resume=1',
      title: `Terminar el repaso empezado · ${plural(n, 'pregunta', 'preguntas')}`,
      why: 'Lo dejaste a medias y sigue guardado en este navegador.',
    }, `termina el repaso que dejaste a medias (${plural(n, 'pregunta', 'preguntas')})`);
  } else if (sig.dueMistakes > 0 && !skipped.has('review') && room()) {
    const cap = longAbsence ? 3 : 10;
    const n = Math.max(1, Math.min(sig.dueMistakes, cap, Math.floor((budget * reviewShare) / QUESTION_MIN)));
    const more = sig.dueMistakes - n;
    add({
      kind: 'review', minutes: ceil(n * QUESTION_MIN), to: `/errors?due=1&review=due&limit=${n}`,
      title: `Repasar ${plural(n, 'error', 'errores')} que ${n === 1 ? 'toca' : 'tocan'} hoy`,
      why: (n === 1 ? 'Ha pasado al menos un día desde que la fallaste: es el momento de comprobar si la recuerdas.'
        : 'Ha pasado al menos un día desde que las fallaste: es el momento de comprobar si las recuerdas.')
        + (more > 0 ? ` Quedan ${more} más para otro rato.` : ''),
    }, `repasa ${plural(n, 'error', 'errores')} del cuaderno`);
  }

  // 2. Cards that are due: quick, and the schedule assumes they are seen today.
  if (sig.cardsDue > 0 && !skipped.has('cards') && room()) {
    const share = one ? 1 : finished || sig.examPrep ? 0.3 : 0.2;
    const cap = longAbsence ? 15 : 40;
    const n = Math.max(1, Math.min(sig.cardsDue, cap, Math.floor(Math.min(budget * share, left) / CARD_MIN)));
    const more = sig.cardsDue - n;
    add({
      kind: 'cards', minutes: ceil(n * CARD_MIN), to: `/cards?session=due&limit=${n}`,
      title: `Repasar ${plural(n, 'tarjeta', 'tarjetas')}`,
      why: `Vencen hoy según tu repaso espaciado.${more > 0 ? ` Hay ${more} más; no hace falta hacerlas todas de una vez.` : ''}`,
    }, `repasa ${plural(n, 'tarjeta', 'tarjetas')}`);
  }

  // 3. A quiz never taken checks the last reading while it is fresh.
  const wantsQuiz = sig.quiz && !skipped.has('quiz') && (sig.examPrep || finished || budget >= 20);
  if (wantsQuiz && sig.quiz && room() && left >= Math.min(5, sig.quiz.questions)) {
    add({
      kind: 'quiz', minutes: Math.min(ceil(sig.quiz.questions), Math.max(5, Math.floor(left))), to: `/quiz/${sig.quiz.id}`,
      title: `Hacer el quiz de «${sig.quiz.title}»`,
      why: 'Leíste la lección y aún no has comprobado qué recuerdas de ella.',
    }, `haz el quiz de «${sig.quiz.title}»`);
  }

  // 4. Exam preparation, or nothing left to read: practise the weakest quiz, then the short mock.
  if ((sig.examPrep || finished) && sig.practice && !skipped.has('practice') && room() && left >= 5) {
    add({
      kind: 'practice', minutes: Math.min(ceil(sig.practice.questions), Math.max(5, Math.floor(left))), to: `/quiz/${sig.practice.id}`,
      title: `Repetir el quiz de «${sig.practice.title}»`,
      why: `Es tu nota más baja (${sig.practice.best} %). Repetirlo pasado un tiempo enseña más que releer.`,
    }, `repite el quiz de «${sig.practice.title}»`);
  }
  let note: string | undefined;
  if ((sig.examPrep || finished) && sig.sprint && !skipped.has('exam')) {
    if (left >= sig.sprint.minutes && !one) {
      add({
        kind: 'exam', minutes: sig.sprint.minutes, to: '/exam',
        title: `Simulacro corto · ${sig.sprint.n} preguntas`,
        why: 'Sin soluciones hasta el final, como el examen real. Si lo interrumpes, se conserva con su reloj.',
      }, `haz el simulacro corto (${sig.sprint.minutes} min)`);
    } else if (!steps.length) {
      // Nothing else pending: say so instead of inventing filler.
      add({
        kind: 'exam', minutes: sig.sprint.minutes, to: '/exam',
        title: `Simulacro corto · ${sig.sprint.n} preguntas`,
        why: `Dura ${sig.sprint.minutes} min, más de lo que tienes ahora; no hay repasos pendientes para hoy.`,
      }, `cuando tengas ${sig.sprint.minutes} min, haz el simulacro corto`);
    } else note = `El simulacro corto dura ${sig.sprint.minutes} min: resérvalo para un rato más largo.`;
  }

  // 5. New material with whatever time is left.
  if (sig.lesson && !skipped.has('lesson') && room()) {
    const l = sig.lesson;
    const fraction = l.resumeAt !== undefined && l.blocks ? Math.min(0.95, l.resumeAt / l.blocks) : 0;
    const remaining = ceil(l.minutes * (1 - fraction));
    const minutes = Math.max(2, Math.min(remaining, Math.floor(left)));
    const partial = minutes < remaining;
    const resumed = l.resumeAt !== undefined;
    add({
      kind: 'lesson', minutes, to: `/learn/${l.id}${resumed ? '?resume' : ''}`,
      title: `${resumed ? 'Seguir con' : sig.lessonsDone ? 'Leer' : 'Empezar por'} «${l.title}»`,
      why: resumed
        ? `Retomas donde lo dejaste${partial ? `; quedan unos ${remaining} min y tu sitio se guarda solo` : ''}.`
        : partial ? `La lección entera son unos ${l.minutes} min: avanza lo que puedas, tu sitio se guarda solo.`
          : sig.lessonsDone ? 'Es la siguiente lección del recorrido.' : 'Es la primera lección del recorrido.',
    }, `${resumed ? 'sigue con' : 'lee'} «${l.title}»${partial ? ` (${minutes} min)` : ''}`);
  }

  // 6. Still nothing: the non-urgent pool.
  if (!steps.length && sig.pendingMistakes > 0 && !skipped.has('review')) {
    const n = Math.min(sig.pendingMistakes, 3);
    add({
      kind: 'review', minutes: ceil(n * QUESTION_MIN), to: `/errors?review=practice&limit=${n}`,
      title: `Practicar ${plural(n, 'pregunta', 'preguntas')} del cuaderno`,
      why: 'No vence hoy; es práctica inmediata y no cuenta todavía como recuerdo demostrado.',
    }, `practica ${plural(n, 'pregunta', 'preguntas')} del cuaderno`);
  }
  if (!steps.length && sig.cardsFresh > 0 && !skipped.has('new-cards')) {
    const n = Math.min(sig.cardsFresh, Math.max(3, Math.floor(budget / 2)));
    add({
      kind: 'new-cards', minutes: ceil(n * CARD_MIN * 2), to: `/cards?session=fresh&limit=${n}`,
      title: `Aprender ${plural(n, 'tarjeta nueva', 'tarjetas nuevas')}`,
      why: 'No tienes nada pendiente para hoy; las tarjetas nuevas son opcionales.',
    }, `aprende ${plural(n, 'tarjeta nueva', 'tarjetas nuevas')}`);
  }

  const profile: StudyPlan['profile'] = sig.examPrep ? 'exam-prep'
    : sig.daysAway === null && !sig.lessonsDone ? 'new'
      : longAbsence ? 'long-absence' : finished ? 'finished' : 'returning';
  if (longAbsence && (sig.dueMistakes > 3 || sig.cardsDue > 15))
    note = `Llevas ${sig.daysAway} días fuera. No hace falta ponerse al día de golpe: la sesión recorta los repasos acumulados y el resto espera.`;
  const minutes = steps.reduce((sum, step) => sum + step.minutes, 0);
  const lead = `Tienes ${budget} minutos.`;
  const body = join(phrases);
  const summary = !steps.length
    ? `${lead} No hay nada pendiente para hoy: puedes dejarlo aquí o explorar una sección.`
    : `${lead} ${body.charAt(0).toUpperCase()}${body.slice(1)}.`;
  return { steps, minutes, summary, note, profile };
}

// ---------------------------------------------------------------- preferences
// Local, versioned and tiny. Never synced: it is a display choice, not progress.
export const PLAN_PREFS_KEY = 'alertopolis:plan:v1';
export interface PlanPrefs { minutes: PlanMinutes; prep: Record<string, boolean> }
const DEFAULT_PREFS: PlanPrefs = { minutes: 10, prep: {} };

export function readPlanPrefs(store: Pick<Storage, 'getItem'> | null = safeStorage()): PlanPrefs {
  try {
    const raw = store?.getItem(PLAN_PREFS_KEY);
    if (!raw || raw.length > 300) return DEFAULT_PREFS;
    const d = JSON.parse(raw);
    if (d?.v !== 1 || !PLAN_MINUTES.includes(d.minutes)) return DEFAULT_PREFS;
    const prep: Record<string, boolean> = {};
    for (const track of ['gcti', 'secplus', 'opo', 'actic']) if (d.prep?.[track] === true) prep[track] = true;
    return { minutes: d.minutes, prep };
  } catch {
    return DEFAULT_PREFS;
  }
}

export function writePlanPrefs(prefs: PlanPrefs, store: Pick<Storage, 'setItem'> | null = safeStorage()): boolean {
  try {
    if (!store) return false;
    store.setItem(PLAN_PREFS_KEY, JSON.stringify({ v: 1, minutes: prefs.minutes, prep: prefs.prep }));
    return true;
  } catch {
    return false;
  }
}

function safeStorage(): Storage | null {
  try {
    return globalThis.localStorage ?? null;
  } catch {
    return null;
  }
}
