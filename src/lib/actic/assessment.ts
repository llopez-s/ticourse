/** ACTIC 2026. A row is an independently observable decision. Positions
 * always refer to canonical options, never to the shuffled screen order. */
export const FORMATS = [
  'boolean',
  'single',
  'multiple',
  'group',
  'pair',
  'relation',
  'matrix',
  'gaps',
  'order',
  'steps',
] as const;
export type Format = (typeof FORMATS)[number];
export const NAMES: Record<Format, string> = {
  boolean: 'Cert o fals',
  single: 'Tria simple',
  multiple: 'Tria múltiple',
  group: 'Agrupació',
  pair: 'Aparellament',
  relation: 'Relació simple',
  matrix: 'Relació múltiple',
  gaps: 'Completa els buits',
  order: 'Ordena les accions',
  steps: 'Simulació per passos',
};

export interface Row {
  label: string;
  options: string[];
  correct: number[];
}

export interface Activity {
  indicator: string;
  kind: Format;
  prompt: string;
  why: string;
  rows: Row[];
  /** Only explicitly required precedences count when independent actions can commute. */
  dependencies?: [number, number][];
}

export interface Answer {
  picks: number[][];
  tries: number[];
}
export const emptyAnswer = (): Answer => ({ picks: [], tries: [] });

const choice = ([label, good, ...rest]: string[]): Row => ({ label, options: [good, ...rest], correct: [0] });
export const single = (indicator: string, prompt: string, why: string, ...choices: string[]): Activity => ({
  indicator,
  prompt,
  why,
  kind: 'single',
  rows: [choice(['Tria una resposta', ...choices])],
});
export const truth = (indicator: string, prompt: string, why: string, yes: boolean): Activity => ({
  indicator,
  prompt,
  why,
  kind: 'boolean',
  rows: [{ label: 'Valora l’afirmació', options: ['Cert', 'Fals'], correct: [yes ? 0 : 1] }],
});
export const multi = (indicator: string, prompt: string, why: string, yes: string[], no: string[]): Activity => ({
  indicator,
  prompt,
  why,
  kind: 'multiple',
  rows: [{ label: 'Marca totes les opcions vàlides', options: [...yes, ...no], correct: yes.map((_, i) => i) }],
});
export const match = (
  kind: 'group' | 'pair' | 'relation' | 'matrix',
  indicator: string,
  prompt: string,
  why: string,
  options: string[],
  ...entries: [string, ...number[]][]
): Activity => ({
  indicator,
  prompt,
  why,
  kind,
  rows: entries.map(([label, ...correct]) => ({ label, options, correct })),
});
export const gaps = (indicator: string, prompt: string, why: string, ...parts: string[][]): Activity => ({
  indicator,
  prompt,
  why,
  kind: 'gaps',
  rows: parts.map(choice),
});
export const steps = (indicator: string, prompt: string, why: string, ...parts: string[][]): Activity => ({
  indicator,
  prompt,
  why,
  kind: 'steps',
  rows: parts.map(choice),
});
export const order = (
  indicator: string,
  prompt: string,
  why: string,
  items: string[],
  dependencies?: [number, number][],
): Activity => ({
  indicator,
  prompt,
  why,
  kind: 'order',
  rows: [{ label: 'Seqüència', options: items, correct: items.map((_, i) => i) }],
  dependencies,
});

export function weight(kind: Format) {
  return kind === 'order' || kind === 'steps'
    ? 1.2
    : kind === 'single' || kind === 'multiple' || kind === 'boolean'
      ? 0.8
      : 1;
}

export function sameSet(a: number[], b: number[]) {
  return a.length === b.length && b.every((i) => a.includes(i));
}
export function stepIndex(task: Activity, a: Answer) {
  return task.rows.findIndex(
    (r, i) => (a.tries[i] || 0) < 3 && !((a.tries[i] || 0) > 0 && sameSet(a.picks[i] ?? [], r.correct)),
  );
}
export function tryStep(task: Activity, a: Answer, index: number, picked: number): Answer {
  if (
    task.kind !== 'steps' ||
    index < 0 ||
    stepIndex(task, a) !== index ||
    !Number.isInteger(picked) ||
    !task.rows[index].options[picked]
  )
    return a;
  const tries = [...a.tries],
    picks = [...a.picks];
  tries[index] = (tries[index] || 0) + 1;
  picks[index] = [picked];
  return { tries, picks };
}

export function filled(a?: Answer) {
  return !!a?.picks.some((values) => values?.length);
}
export function readyToValidate(task: Activity, a: Answer): boolean {
  if (task.kind === 'steps') return stepIndex(task, a) < 0;
  if (task.kind === 'order') return a.picks[0]?.length === task.rows[0].options.length;
  return task.rows.every((_, i) => a.picks[i]?.length);
}

function orderScore(task: Activity, answer: number[]) {
  const values = task.rows[0].correct;
  const deps =
    task.dependencies ??
    values.flatMap((first, i) => values.slice(i + 1).map((next) => [first, next] as [number, number]));
  const correct = deps.filter(
    ([first, next]) => answer.includes(first) && answer.indexOf(next) > answer.indexOf(first),
  );
  return deps.length ? correct.length / deps.length : 0;
}

/** Fraction of total points, before the interaction weight. Only the step
 * coefficients are prescribed. The other partial credits are training rubrics. */
export function fraction(task: Activity, a?: Answer) {
  if (!a || !filled(a)) return 0;
  if (task.kind === 'order') return orderScore(task, a.picks[0] ?? []);
  let total = 0;
  for (const [i, row] of task.rows.entries()) {
    const picks = [...new Set(a.picks[i] ?? [])];
    const right = picks.filter((n) => row.correct.includes(n)).length;
    const wrong = picks.length - right;
    if (task.kind === 'steps') {
      if (right === 1 && !wrong) total += [0, 1, 0.5, 0.25][a.tries[i]] ?? 0;
    } else if (task.kind === 'multiple' || task.kind === 'matrix') {
      total += Math.max(
        0,
        right / row.correct.length - wrong / Math.max(1, row.options.length - row.correct.length),
      );
    } else if (sameSet(picks, row.correct)) total++;
  }
  return total / task.rows.length;
}

/** Shared weighted score: callers that also need the raw portion never grade it twice. */
export function activityScore(task: Activity, a?: Answer) {
  const portion = fraction(task, a);
  const maximum = 10 * weight(task.kind);
  return { earned: portion * maximum, maximum, portion };
}
export const points = (task: Activity, a?: Answer) => activityScore(task, a).earned;
/** Compare raw values, tolerating only accumulated floating-point error. */
export const passes = (earned: number, max: number) => max > 0 && earned + 1e-10 >= max * 0.7;
/** Keep the shared profile's pass threshold aligned with the actual ACTIC grading.
 * Only correct the sub-threshold floating-point residue tolerated by passes(). */
export function passAlignedPercentage(earned: number, max: number): number {
  if (max <= 0) return 0;
  const pct = (earned * 100) / max;
  return passes(earned, max) && pct < 70 ? 70 : pct;
}
export const decimal = (n: number) => n.toLocaleString('ca-ES', { maximumFractionDigits: 2 });
export function percentage(earned: number, max: number) {
  if (max <= 0) return '—';
  const pct = (100 * earned) / max;
  if (!passes(earned, max) && pct >= 69.995) return 'Menys del 70 %';
  return decimal(pct) + ' %';
}
