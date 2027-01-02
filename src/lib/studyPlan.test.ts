import { describe, expect, it } from 'vitest';
import { PLAN_MINUTES, PLAN_PREFS_KEY, buildPlan, readPlanPrefs, writePlanPrefs, type PlanSignals } from './studyPlan';
import { pausedExamClock } from './examDraftClock';
import { cardsForSession, plannedCardSession } from './srs';
import { plannedReview } from './notebook';
import type { ExamDraft, ExamDraftRead } from './examDraft';

const base: PlanSignals = {
  budget: 10, dueMistakes: 0, pendingMistakes: 0, cardsDue: 0, cardsFresh: 10, daysAway: 1, lessonsDone: 4,
  lesson: { id: 'op1m5', title: 'WAN y wifi', minutes: 25 },
  sprint: { minutes: 45, n: 40 },
};
const kinds = (sig: Partial<PlanSignals>) => buildPlan({ ...base, ...sig }).steps.map(s => s.kind);

describe('study plan', () => {
  it('new learner: one clear first step and nothing else competing', () => {
    const plan = buildPlan({ ...base, daysAway: null, lessonsDone: 0, lesson: { id: 's1m1', title: 'Del dato al juicio', minutes: 30 } });
    expect(plan.profile).toBe('new');
    expect(plan.steps.map(s => s.kind)).toEqual(['lesson']);
    expect(plan.steps[0].title).toBe('Empezar por «Del dato al juicio»');
    expect(plan.steps[0].to).toBe('/learn/s1m1');
    expect(plan.steps[0].minutes).toBe(10);
    expect(plan.steps[0].why).toContain('tu sitio se guarda solo');
    expect(plan.summary).toBe('Tienes 10 minutos. Lee «Del dato al juicio» (10 min).');
  });

  it('next-day learner: due errors first, then cards, then the interrupted reading', () => {
    const plan = buildPlan({
      ...base, dueMistakes: 2, cardsDue: 8,
      lesson: { id: 'op1m5', title: 'WAN y wifi', minutes: 25, resumeAt: 20, blocks: 40 },
    });
    expect(plan.profile).toBe('returning');
    expect(plan.steps.map(s => [s.kind, s.to])).toEqual([
      ['review', '/errors?due=1&review=due&limit=2'], ['cards', '/cards?session=due&limit=5'], ['lesson', '/learn/op1m5?resume'],
    ]);
    expect(plan.minutes).toBeLessThanOrEqual(10);
    expect(plan.summary).toBe('Tienes 10 minutos. Repasa 2 errores del cuaderno, repasa 5 tarjetas y sigue con «WAN y wifi» (5 min).');
    expect(plan.steps[1].why).toContain('Hay 3 más');
  });

  it('after a month away: trims the backlog and says so', () => {
    const plan = buildPlan({ ...base, budget: 30, daysAway: 31, dueMistakes: 24, cardsDue: 140 });
    expect(plan.profile).toBe('long-absence');
    const [review, cards, lesson] = plan.steps;
    expect(review.title).toBe('Repasar 3 errores que tocan hoy');
    expect(review.why).toContain('Quedan 21 más');
    expect(cards.title).toBe('Repasar 15 tarjetas');
    expect(lesson.kind).toBe('lesson');
    expect(plan.note).toContain('31 días');
    expect(plan.note).toContain('No hace falta ponerse al día de golpe');
  });

  it('many pending questions: the session stays inside the time available', () => {
    for (const budget of PLAN_MINUTES) {
      const plan = buildPlan({ ...base, budget, dueMistakes: 60, pendingMistakes: 90, cardsDue: 0 });
      expect(plan.steps[0].kind).toBe('review');
      expect(plan.minutes, String(budget)).toBeLessThanOrEqual(budget);
      // Five minutes hold a single activity, so the review may take all of them.
      expect(plan.steps[0].minutes).toBeLessThanOrEqual(budget === 5 ? 5 : Math.ceil(budget * 0.5) + 1);
    }
  });

  it('keeps the card step inside the time left after a resumed review', () => {
    const short = buildPlan({ ...base, budget: 10, examPrep: true, series: { left: 5 }, cardsDue: 10 });
    expect(short.steps.map(step => [step.kind, step.minutes])).toEqual([['series', 8], ['cards', 2]]);
    expect(short.steps[1].title).toBe('Repasar 5 tarjetas');
    expect(short.minutes).toBe(10);

    const longer = buildPlan({ ...base, budget: 20, examPrep: true, series: { left: 10 }, cardsDue: 20 });
    expect(longer.steps.map(step => [step.kind, step.minutes])).toEqual([['series', 15], ['cards', 5]]);
    expect(longer.steps[1].title).toBe('Repasar 12 tarjetas');
    expect(longer.minutes).toBe(20);
  });

  it('piled-up cards: capped, with the rest left for later', () => {
    const plan = buildPlan({ ...base, budget: 20, cardsDue: 300 });
    expect(plan.steps[0]).toMatchObject({ kind: 'cards', title: 'Repasar 10 tarjetas', minutes: 4 });
    expect(plan.steps[1].kind).toBe('lesson');
    expect(plan.steps[0].why).toContain('no hace falta hacerlas todas de una vez');
  });

  it('carries short card counts and due/new intent through the actual cards route', () => {
    const plan = buildPlan({ ...base, budget: 20, cardsDue: 300 });
    const params = new URL(plan.steps[0].to, 'https://example.test').searchParams;
    const queue = { due: Array.from({ length: 300 }, (_, i) => 'd' + i), fresh: ['f1', 'f2'] };
    expect(cardsForSession(queue, plannedCardSession(params))).toEqual(queue.due.slice(0, 10));
    const fresh = buildPlan({ ...base, budget: 10, lesson: undefined, sprint: undefined });
    expect(fresh.steps[0].to).toBe('/cards?session=fresh&limit=5');
    expect(cardsForSession(queue, plannedCardSession(new URL(fresh.steps[0].to, 'https://example.test').searchParams)))
      .toEqual(queue.fresh);
  });

  it('convalidated lessons: goes on with the first lesson not covered', () => {
    const plan = buildPlan({ ...base, lessonsDone: 9, daysAway: 0, lesson: { id: 'sp2m1', title: 'Actores de amenaza', minutes: 20 } });
    expect(plan.steps[0]).toMatchObject({ kind: 'lesson', to: '/learn/sp2m1', title: 'Leer «Actores de amenaza»' });
  });

  it('whole path read: practice replaces reading', () => {
    const done = { ...base, lesson: undefined, lessonsDone: 33, practice: { id: 'op4m4', title: 'Comprobaciones de salud', questions: 8, best: 62 } };
    const short = buildPlan({ ...done, budget: 10 });
    expect(short.profile).toBe('finished');
    expect(short.steps.map(s => s.kind)).toEqual(['practice']);
    expect(short.steps[0].why).toContain('62 %');
    expect(short.note).toContain('45 min');
    const nothing = buildPlan({ ...done, practice: undefined, budget: 20 });
    expect(nothing.steps.map(s => s.kind)).toEqual(['exam']);
    expect(nothing.steps[0].why).toContain('más de lo que tienes ahora');
    // GCTI's sprint fits in 30 minutes
    const fits = buildPlan({ ...done, practice: undefined, budget: 30, sprint: { minutes: 30, n: 25 } });
    expect(fits.steps.map(s => s.kind)).toEqual(['exam']);
    expect(fits.steps[0].why).toContain('se conserva con su reloj');
  });

  it('switching tracks: each plan only depends on the signals passed for that track', () => {
    const gcti = buildPlan({ ...base, lesson: { id: 's2m1', title: 'Kill Chain', minutes: 30 }, dueMistakes: 1 });
    const opo = buildPlan({ ...base, lesson: { id: 'op6m2', title: 'Categorización', minutes: 30 }, cardsDue: 4 });
    expect(gcti.steps.map(s => s.to)).toEqual(['/errors?due=1&review=due&limit=1', '/learn/s2m1']);
    expect(opo.steps.map(s => s.to)).toEqual(['/cards?session=due&limit=4', '/learn/op6m2']);
  });

  it('five minutes: exactly one activity', () => {
    expect(kinds({ budget: 5, dueMistakes: 6, cardsDue: 30 })).toEqual(['review']);
    expect(kinds({ budget: 5, cardsDue: 30 })).toEqual(['cards']);
    expect(kinds({ budget: 5 })).toEqual(['lesson']);
    expect(kinds({ budget: 5, series: { left: 2 }, dueMistakes: 6 })).toEqual(['series']);
    const plan = buildPlan({ ...base, budget: 5, dueMistakes: 6 });
    expect(plan.steps[0].title).toBe('Repasar 3 errores que tocan hoy');
    expect(plan.minutes).toBeLessThanOrEqual(5);
  });

  it('preparing for the exam: recall and weak quizzes before new reading', () => {
    const plan = buildPlan({
      ...base, budget: 30, examPrep: true, dueMistakes: 4, cardsDue: 12,
      quiz: { id: 'op1m4', title: 'Encaminamiento', questions: 8 },
      practice: { id: 'op1m2', title: 'Subredes', questions: 8, best: 50 },
    });
    expect(plan.profile).toBe('exam-prep');
    expect(plan.steps.map(s => s.kind)).toEqual(['review', 'cards', 'quiz', 'practice', 'lesson']);
    expect(plan.minutes).toBeLessThanOrEqual(30);
    expect(plan.note).toContain('45 min');
  });

  it('a paused exam goes first because its clock is running', () => {
    const plan = buildPlan({ ...base, dueMistakes: 9, cardsDue: 9, examPaused: { minutesLeft: 17, answered: 12, total: 40 } });
    expect(plan.profile).toBe('paused-exam');
    expect(plan.steps).toHaveLength(1);
    expect(plan.steps[0]).toMatchObject({ kind: 'exam-resume', to: '/exam', title: 'Continuar el examen · pregunta 13 de 40' });
    expect(plan.summary).toContain('17 min');
  });

  it('offers the result instead of a zero-minute continuation when the exam has expired', () => {
    const plan = buildPlan({ ...base, examPaused: { minutesLeft: 0, answered: 6, total: 40 } });
    expect(plan.steps).toHaveLength(1);
    expect(plan.steps[0]).toMatchObject({ kind: 'exam-resume', minutes: 1, to: '/exam', title: 'Corregir y ver el resultado' });
    expect(plan.summary).toContain('Se agotó el tiempo');
  });

  it('offers correction when all answers were confirmed before closing the exam', () => {
    const plan = buildPlan({ ...base, examPaused: { minutesLeft: 17, answered: 40, total: 40 } });
    expect(plan.steps).toHaveLength(1);
    expect(plan.steps[0]).toMatchObject({ kind: 'exam-resume', minutes: 1, to: '/exam', title: 'Corregir y ver el resultado' });
    expect(plan.summary).toContain('Confirmaste todas las respuestas');
  });

  it('updates the resumed exam at each real minute and switches to correction at its absolute deadline', () => {
    const draft: ExamDraft = {
      v: 1, track: 'opo', generation: 1, n: 2, minutes: 2, seed: 'clock', started: 1000, deadline: 121_000,
      revision: [['q1', 1], ['q2', 2]], answers: [{ chosen: 0 }], chosen: null, conf: 'med', tab: 'tab',
    };
    const read: ExamDraftRead = { status: 'ok', draft };
    const before = JSON.stringify(draft);
    for (const [now, minutes, refreshIn] of [[1000, 2, 60_000], [60_999, 2, 1], [61_000, 1, 60_000], [120_999, 1, 1], [121_000, 0, null], [250_000, 0, null]] as const) {
      const current = pausedExamClock(read, 1, now);
      expect(current).toEqual({ paused: { minutesLeft: minutes, answered: 1, total: 2 }, refreshIn });
      const step = buildPlan({ ...base, examPaused: current.paused }).steps[0];
      expect(step.title).toBe(minutes > 0 ? 'Continuar el examen · pregunta 2 de 2' : 'Corregir y ver el resultado');
    }
    expect(JSON.stringify(draft)).toBe(before);
    expect(pausedExamClock(read, 2, 1000)).toEqual({ paused: undefined, refreshIn: null });
    for (const missing of [null, { status: 'none' }, { status: 'unreadable', raw: 'damaged' }, { status: 'unavailable' }] as const)
      expect(pausedExamClock(missing, 1, 1000)).toEqual({ paused: undefined, refreshIn: null });
    const completed = pausedExamClock({ status: 'ok', draft: { ...draft, answers: [{ chosen: 0 }, { chosen: -1 }] } }, 1, 1000);
    expect(completed.refreshIn).toBeNull();
    expect(buildPlan({ ...base, examPaused: completed.paused }).steps[0].title).toBe('Corregir y ver el resultado');
  });

  it('skipping a step brings up the next one and never the skipped one', () => {
    const sig = { dueMistakes: 2, cardsDue: 8 };
    expect(kinds(sig)).toEqual(['review', 'cards', 'lesson']);
    expect(kinds({ ...sig, skipped: ['review'] })).toEqual(['cards', 'lesson']);
    expect(kinds({ ...sig, skipped: ['review', 'cards', 'lesson'] })).toEqual(['new-cards']);
    expect(kinds({ ...sig, cardsFresh: 0, skipped: ['review', 'cards', 'lesson'] })).toEqual([]);
    expect(buildPlan({ ...base, cardsFresh: 0, skipped: ['lesson'] }).summary).toContain('No hay nada pendiente para hoy');
  });

  it('falls back to immediate notebook practice and labels it as such', () => {
    const plan = buildPlan({ ...base, lesson: undefined, sprint: undefined, pendingMistakes: 5 });
    expect(plan.steps[0]).toMatchObject({ kind: 'review', to: '/errors?review=practice&limit=3' });
    expect(plan.steps[0].why).toContain('no cuenta todavía como recuerdo demostrado');
  });

  it('hands off the exact notebook count and scope instead of defaulting to a fixed-size batch', () => {
    const plan = buildPlan({ ...base, budget: 10, dueMistakes: 20 });
    const parsed = plannedReview(new URL(plan.steps[0].to, 'https://example.test').searchParams);
    expect(parsed).toEqual({ mode: 'due', limit: 2 });
    const practice = buildPlan({ ...base, lesson: undefined, sprint: undefined, pendingMistakes: 1 });
    expect(plannedReview(new URL(practice.steps[0].to, 'https://example.test').searchParams))
      .toEqual({ mode: 'practice', limit: 1 });
  });

  it('every step explains itself and has a destination', () => {
    for (const budget of PLAN_MINUTES) for (const examPrep of [false, true]) {
      const plan = buildPlan({
        ...base, budget, examPrep, series: { left: 2 }, dueMistakes: 5, cardsDue: 20,
        quiz: { id: 'a', title: 'A', questions: 8 }, practice: { id: 'b', title: 'B', questions: 10, best: 40 },
      });
      expect(plan.steps.length).toBeGreaterThan(0);
      for (const step of plan.steps) {
        expect(step.why.length).toBeGreaterThan(20);
        expect(step.to).toMatch(/^\//);
        expect(step.minutes).toBeGreaterThan(0);
      }
      expect(new Set(plan.steps.map(s => s.kind)).size).toBe(plan.steps.length);
      expect(plan.summary.startsWith(`Tienes ${budget} minutos.`)).toBe(true);
    }
  });

  it('remembers the time available locally and ignores damaged preferences', () => {
    const data = new Map<string, string>();
    const store = { getItem: (k: string) => data.get(k) ?? null, setItem: (k: string, v: string) => void data.set(k, v) };
    expect(readPlanPrefs(store)).toEqual({ minutes: 10, prep: {} });
    expect(writePlanPrefs({ minutes: 20, prep: { opo: true } }, store)).toBe(true);
    expect(readPlanPrefs(store)).toEqual({ minutes: 20, prep: { opo: true } });
    for (const raw of ['{', '{"v":2,"minutes":20}', '{"v":1,"minutes":7}', 'x'.repeat(400)]) {
      data.set(PLAN_PREFS_KEY, raw);
      expect(readPlanPrefs(store)).toEqual({ minutes: 10, prep: {} });
    }
    expect(readPlanPrefs(null)).toEqual({ minutes: 10, prep: {} });
    expect(writePlanPrefs({ minutes: 5, prep: {} }, null)).toBe(false);
    expect(writePlanPrefs({ minutes: 5, prep: {} }, { setItem: () => { throw new Error('full'); } })).toBe(false);
  });
});
