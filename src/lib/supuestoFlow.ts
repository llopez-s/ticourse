// Practical-case ("supuesto") page flow: pure state transitions over a SupuestoRun.
import type { Supuesto, SupuestoMeta, SupuestoMode } from './supuesto';
import { visibleDocs, type SupuestoRun } from './supuestoGrade';

/**
 * Submits the current phase: adds it to `submitted` and moves to the next one,
 * or sets `finishedAt` when it was the last. A phase already submitted, or a
 * finished run, is returned unchanged.
 */
export function submitPhase(s: Supuesto, run: SupuestoRun, now: Date = new Date()): SupuestoRun {
  const phase = s.phases[run.phaseIndex];
  if (!phase || run.finishedAt !== undefined || run.submitted.includes(phase.id)) return run;
  const submitted = [...run.submitted, phase.id];
  const next = run.mode === 'practice' ? { ...run, reviewingPhase: phase.id } : run;
  const last = run.phaseIndex >= s.phases.length - 1;
  return last
    ? { ...next, submitted, finishedAt: now.toISOString() }
    : { ...next, submitted, phaseIndex: run.phaseIndex + 1 };
}

/** Records that a task's hint was seen (once). Exam mode has no hints. */
export function applyHint(run: SupuestoRun, taskId: string): SupuestoRun {
  if (run.mode === 'exam' || run.hints.includes(taskId)) return run;
  return { ...run, hints: [...run.hints, taskId] };
}

/** There is at least one written task and the self-assessment is not closed. */
export function needsSelfAssessment(s: Supuesto, run: SupuestoRun): boolean {
  return !run.selfDone && s.phases.some((p) => p.tasks.some((t) => t.kind === 'written'));
}

export const workspaceIdentity = (s: SupuestoMeta, mode: SupuestoMode): string =>
  `supuesto/${s.id}/${mode}/v${s.version}`;

/** Documents that became visible when the current phase opened. */
export function newDocIds(s: Supuesto, run: SupuestoRun): string[] {
  if (run.phaseIndex === 0) return [];
  const prevPhase = s.phases[run.phaseIndex - 1].id;
  const before = visibleDocs(s, {
    ...run,
    phaseIndex: run.phaseIndex - 1,
    submitted: run.submitted.filter((id) => id !== prevPhase),
  }).map((d) => d.id);
  return visibleDocs(s, run).map((d) => d.id).filter((id) => !before.includes(id));
}

// Validate the local draft before rendering a phase or letting it update a score.
export function acceptsCaseRun(s: Supuesto, mode: SupuestoMode, value: unknown): boolean {
  if (value === undefined) return true; // new attempt, before the first answer
  const record = (v: unknown): v is Record<string, unknown> =>
    !!v && typeof v === 'object' && !Array.isArray(v) && !(v instanceof Set);
  const strings = (v: unknown): v is string[] => Array.isArray(v) && v.every(x => typeof x === 'string');
  const date = (v: unknown) => typeof v === 'string' && Number.isFinite(Date.parse(v));
  if (!record(value) || value.mode !== mode || !date(value.startedAt)) return false;
  const { phaseIndex, submitted, finishedAt, answers, hints, self, selfDone, recorded } = value;
  const finished = finishedAt !== undefined;
  return typeof phaseIndex === 'number' && Number.isInteger(phaseIndex) && !!s.phases[phaseIndex]
    && (!finished || (date(finishedAt) && phaseIndex === s.phases.length - 1))
    && strings(submitted) && submitted.length === phaseIndex + Number(finished)
    && submitted.every((id, i) => s.phases[i].id === id)
    && strings(hints) && record(self) && Object.values(self).every(strings)
    && typeof selfDone === 'boolean' && typeof recorded === 'boolean'
    && (finished || (!selfDone && !recorded))
    && record(answers) && Object.values(answers).every(a =>
      typeof a === 'string' || (typeof a === 'number' && Number.isFinite(a)) || strings(a)
      || (record(a) && Object.values(a).every(x => typeof x === 'string')));
}

// Old workbooks without a marker keep the phase they originally resumed on.
export function reviewIndex(s: Supuesto, run: SupuestoRun): number | null {
  if (run.mode !== 'practice' || !run.reviewingPhase || run.selfDone || run.recorded) return null;
  const index = run.finishedAt === undefined ? run.phaseIndex - 1 : s.phases.length - 1;
  return s.phases[index]?.id === run.reviewingPhase && run.submitted.at(-1) === run.reviewingPhase
    ? index : null;
}

export function closeReview(run: SupuestoRun): SupuestoRun {
  if (!run.reviewingPhase) return run;
  const { reviewingPhase: _reviewingPhase, ...next } = run;
  return next;
}
