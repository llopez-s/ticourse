import type { Answer } from './assessment';
import { type Check, count, flag, map, shape, range } from '../backupSchema';

// One local profile per browser in Alertópolis. The reset generation prevents a
// tab whose previous user has signed out from bringing back their workbook.
export const ACTIC_KEY = 'alertopolis:actic:v1';
export type Source = 'guide' | 'solo' | 'base' | 'diagnosis' | 'exam' | 'challenge' | 'pilot' | 'file';
export interface Evidence {
  source: Source;
  activity: string;
  attempt: number;
  time: number;
  score: number;
  helped: boolean;
  version: 1;
}
export interface RecordOfWork {
  count: number;
  // Independent success is durable even after consulting a demonstration.
  independent: number;
  recent: Evidence[];
}
export interface Exercise {
  answer: Answer;
  checked: boolean;
  helped: boolean;
  checks: number;
  solved: boolean;
}
export type Form = 'A' | 'B' | 'extra';
export interface ExamCore {
  edition: 1;
  id: string;
  form: Form;
  ids: string[];
  started: number;
  minutes: 100 | 125;
  saved: Record<number, Answer>;
}
export interface ExamDraft extends ExamCore {
  cursor: number;
  edit: Answer;
  validated: number[];
  flagged: number[];
}
export interface Finished extends ExamCore {
  end: 'timeout' | 'validated' | 'manual';
  closed: number;
  points: number;
}
export interface ActicBook {
  v: 1;
  generation: number;
  revision: number;
  evidence: Record<string, RecordOfWork>;
  work: Record<string, Exercise>;
  // Codes and bounded integer selections only. Never store uploaded work,
  // personal details, free-form diagnoses or reasons for adjusted timing.
  selections: Record<string, number[]>;
  history: Finished[];
  active?: ExamDraft;
}

export const initialBook = (generation = 0): ActicBook => ({
  v: 1,
  generation,
  revision: 0,
  evidence: {},
  work: {},
  selections: {},
  history: [],
});
const one: Check = (v) => v === 1;
const inside =
  (...keys: string[]): Check =>
  (v) =>
    typeof v === 'string' && keys.includes(v);
const index =
  (n: number): Check =>
  (v) =>
    count(v) && Number(v) < n;
const list =
  (n: number, valid: Check): Check =>
  (v) =>
    Array.isArray(v) && v.length <= n && v.every(valid);
const choices =
  (n: number): Check =>
  (v) =>
    list(n, index(n))(v) && new Set(v as number[]).size === (v as number[]).length;
const key: Check = (v) => typeof v === 'string' && /^[a-z0-9][a-z0-9:.-]{0,89}$/i.test(v);
const code: Check = (v) =>
  typeof v === 'string' && /^ACTIC-2026\/N[23]\/[1-5]\.[1-5]\.[1-9]\d?(?:\.[1-9]\d?)?$/.test(v);
const time: Check = (v) => count(v) && Number(v) <= 8640000000000000;
const evidence = shape({
  version: one,
  time,
  source: inside('guide', 'solo', 'base', 'diagnosis', 'exam', 'challenge', 'pilot', 'file'),
  activity: key,
  attempt: count,
  score: range(0, 1),
  helped: flag,
});
const answer = shape({ picks: list(32, choices(32)), tries: list(32, index(4)) });
const exercise = shape({ answer, checked: flag, helped: flag, checks: count, solved: flag });
const itemKey: Check = (v) => typeof v === 'string' && /^[ABXYZ]-(?:[0-9]|[1-5][0-9])$/.test(v);
const common = {
  edition: one,
  id: key,
  form: inside('A', 'B', 'extra'),
  started: time,
  ids: list(60, itemKey),
  minutes: (v: unknown) => v === 100 || v === 125,
  saved: map(answer, (k) => typeof k === 'string' && /^(?:[0-9]|[1-5][0-9])$/.test(k)),
};
function exam(extra: Record<string, Check>): Check {
  const valid = shape({ ...common, ...extra });
  return (value) => {
    if (!valid(value)) return false;
    const { ids, form } = value as ExamCore;
    if (ids.length !== 60 || new Set(ids).size !== 60) return false;
    // Edition 1 has five groups of twelve places. Even without downloading
    // the exercises, an import can reject an unbalanced mix of extra forms.
    const counts = new Array<number>(60).fill(0);
    for (const id of ids) {
      const n = Number(id.slice(2)),
        k = n % 12;
      counts[k === 2 || k === 4 ? n - 1 : n]++;
    }
    return (
      counts.every((n, i) => n === [1, 2, 0, 2, 0, 1, 1, 1, 1, 1, 1, 1][i % 12]) &&
      ids.every((id) => (form === 'extra' ? 'XYZ'.includes(id[0]) : id[0] === form))
    );
  };
}
const draft = exam({ cursor: index(60), edit: answer, validated: choices(60), flagged: choices(60) });
const result = exam({ closed: time, end: inside('timeout', 'validated', 'manual'), points: range(0, 570) });
const closed = {
  v: one,
  generation: count,
  revision: count,
  evidence: map(shape({ count, independent: time, recent: list(8, evidence) }), code),
  work: map(exercise, key),
  selections: map(list(96, index(100000)), key),
  history: list(5000, result),
};
function distinctResults(v: ActicBook) {
  const seen = new Set(v.history.map((row) => row.id));
  if (seen.size !== v.history.length || (v.active && seen.has(v.active.id))) return false;
  if (v.history.some((row) => row.closed < row.started || row.closed > row.started + row.minutes * 60000))
    return false;
  if (v.active?.validated.some((i) => !v.active?.saved[i]?.picks.length)) return false;
  for (const [id, rec] of Object.entries(v.evidence)) {
    const base = id.startsWith('ACTIC-2026/N2/');
    const outcome = id.split('.').length === 4;
    if (!rec.recent.length || rec.recent.length > rec.count || ((base || !outcome) && rec.independent))
      return false;
    if (
      rec.recent.some(
        (e, i) =>
          e.attempt !== rec.count - rec.recent.length + i + 1 ||
          base !== (e.source === 'base') ||
          outcome !== ['pilot', 'solo', 'guide'].includes(e.source) ||
          (['base', 'guide', 'file'].includes(e.source) && !e.helped),
      )
    )
      return false;
  }
  return true;
}
const checkClosed = shape(closed);
const checkLocal = shape(closed, { active: draft });
export function validClosedBook(value: unknown): value is ActicBook {
  return checkClosed(value) && distinctResults(value as ActicBook);
}
export function validBook(value: unknown): value is ActicBook {
  return checkLocal(value) && distinctResults(value as ActicBook);
}
