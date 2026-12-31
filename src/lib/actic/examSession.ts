import { DISTRICTS } from '../../data/actic/curriculum';
import type { ExamDraft, Finished, Form } from './book';
import { bankOf, finish, interact, MAX_POINTS, type grade, type Bank, type Interaction } from './exam';
import { fullySolved, grantProven } from './credits';
import { register, write } from './progress';
import { useStore } from '../store';
import type { ExamResult } from '../types';
import { passAlignedPercentage } from './assessment';

// No timed material in the SPA entry point or in ordinary lesson/search data.
export async function fetchBank(form: Form): Promise<Bank> {
  if (form === 'A') return bankOf('A', (await import('../../data/actic/exams/examA')).default);
  if (form === 'B') return bankOf('B', (await import('../../data/actic/exams/examB')).default);
  const [x, y, z] = await Promise.all([
    import('../../data/actic/exams/examX'),
    import('../../data/actic/exams/examY'),
    import('../../data/actic/exams/examZ'),
  ]);
  return { ...bankOf('X', x.default), ...bankOf('Y', y.default), ...bankOf('Z', z.default) };
}
function sharedResult(d: ExamDraft, g: ReturnType<typeof grade>): ExamResult {
  return {
    track: 'actic',
    date: new Date(d.started).toISOString(),
    pct: passAlignedPercentage(g.earned, MAX_POINTS),
    correct: g.perfect,
    total: d.ids.length,
    blank: g.blank,
    wrong: d.ids.length - g.perfect - g.blank,
    domains: Object.fromEntries(
      g.sections.map((s) => [DISTRICTS[s.area - 1].domain, { n: s.total, c: s.perfect }]),
    ),
  };
}

export function dispatchExam(bank: Bank, visible: ExamDraft, event: Interaction, now = Date.now()) {
  let summary: ExamResult | undefined;
  let result: Finished | undefined;
  const updated = write((b) => {
    // A click from an older tab must not become an answer for a new question.
    if (!b.active || b.active !== visible) return b;
    const { draft, end } = interact(bank, b.active, event, now);
    if (!end) return draft === b.active ? b : { ...b, active: draft };
    const completion = finish(b, bank, draft, end, now);
    if (!completion) return b;
    const { book: next, finished, grading } = completion;
    summary = sharedResult(draft, grading);
    result = finished;
    // Opening and leaving an empty form provides no evidence of ability.
    if (grading.blank === draft.ids.length) return next;
    // Keep only the objective and error magnitude in the learning planner.
    // If more than one activity targets the same skill, keep the lowest mark.
    const subjects = new Map<string, number>();
    for (const { task, portion } of grading.results) {
      subjects.set(task.indicator, Math.min(subjects.get(task.indicator) ?? 1, portion));
    }
    return register(
      grantProven(next, fullySolved(grading.results), 'exam'),
      [...subjects].map(([code, score]) => ({
        source: 'exam',
        activity: 'exam-' + draft.id,
        code,
        score,
        helped: false,
      })),
      now,
    );
  });
  if (updated && summary) useStore.getState().recordExam(summary);
  return result;
}
