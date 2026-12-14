import type { Mistake } from './notebook';

/**
 * What the stored evidence allows us to say about one lesson, and nothing more.
 * It is a reading of existing data (quiz marks, notebook), not a new score:
 * it never changes progress, readiness or XP, and has no storage of its own.
 */
export type EvidenceState =
  /** Nothing answered yet: we cannot say anything. */
  | 'none'
  /** Read or convalidated, never checked with questions. */
  | 'unchecked'
  /** Questions missed and not yet recalled on two separate days. */
  | 'open'
  /** One quiz sitting, nothing pending: a single observation. */
  | 'single'
  /** Past mistakes recalled on separate days, nothing pending. */
  | 'consolidated';

export interface LessonEvidence {
  id: string;
  state: EvidenceState;
  /** Best quiz mark as already stored, or undefined when never taken. */
  best?: number;
  open: number;
  due: number;
  recurring: number;
  consolidated: number;
}

export interface LessonInput { id: string; hasQuiz: boolean; done: boolean; best?: number }

const lessonOf = (questionId: string) => questionId.replace(/q\d+$/, '');

export function diagnose(
  lessons: readonly LessonInput[],
  mistakes: readonly Mistake[] | null,
  isDue: (m: Mistake) => boolean,
): LessonEvidence[] {
  const byLesson = new Map<string, Mistake[]>();
  for (const m of mistakes ?? []) {
    const id = lessonOf(m.id);
    byLesson.set(id, [...(byLesson.get(id) ?? []), m]);
  }
  return lessons.map(lesson => {
    const rows = byLesson.get(lesson.id) ?? [];
    const pending = rows.filter(m => m.schedule.reps < 2);
    const open = pending.length;
    const consolidated = rows.length - open;
    const state: EvidenceState = open > 0 ? 'open'
      : consolidated > 0 ? 'consolidated'
        : lesson.best !== undefined ? 'single'
          : lesson.done ? 'unchecked' : 'none';
    return {
      id: lesson.id, state, best: lesson.best, open, consolidated,
      due: pending.filter(isDue).length,
      recurring: pending.filter(m => m.misses >= 2).length,
    };
  });
}

const n = (count: number, one: string, many: string) => `${count} ${count === 1 ? one : many}`;

/** One plain sentence per lesson. Counts only: no percentage of «mastery» is ever inferred. */
export function describeEvidence(e: LessonEvidence): string {
  switch (e.state) {
    case 'none': return 'Sin datos todavía.';
    case 'unchecked': return 'Leída, sin comprobar con preguntas.';
    case 'open': return `${n(e.open, 'pregunta fallada', 'preguntas falladas')} por consolidar`
      + (e.recurring ? `, ${n(e.recurring, 'repetida', 'repetidas')} más de una vez` : '')
      + (e.due ? `; ${e.due === 1 ? 'toca' : 'tocan'} hoy ${e.due}` : '') + '.';
    case 'single': return 'Un quiz hecho y nada pendiente: una sola comprobación, aún no dice si lo recordarás.';
    case 'consolidated': return `${n(e.consolidated, 'fallo recordado', 'fallos recordados')} en días distintos y nada pendiente.`;
  }
}

export const EVIDENCE_LABEL: Record<EvidenceState, string> = {
  none: 'Sin datos',
  unchecked: 'Sin comprobar',
  open: 'Por consolidar',
  single: 'Una comprobación',
  consolidated: 'Recordado',
};

/** Where to go next for that lesson, if anything is worth doing. */
export function evidenceAction(e: LessonEvidence, hasQuiz: boolean): { to: string; label: string } | null {
  if (e.state === 'open') return { to: e.due ? '/errors?due=1' : '/errors', label: 'Repasar en el cuaderno' };
  if (e.state === 'unchecked' && hasQuiz) return { to: `/quiz/${e.id}`, label: 'Hacer el quiz' };
  if (e.state === 'none') return { to: `/learn/${e.id}`, label: 'Abrir la lección' };
  return null;
}
