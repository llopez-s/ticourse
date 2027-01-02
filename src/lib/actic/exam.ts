import type { ActicBook, ExamCore, ExamDraft, Finished, Form } from './book';
import {
  type Activity,
  type Answer,
  type Format,
  FORMATS,
  emptyAnswer,
  filled,
  readyToValidate,
  activityScore,
} from './assessment';
import { shuffle } from '../util';

export type Bank = Readonly<Record<string, Activity>>;
export const areas = [1, 2, 3, 4, 5];
export const quota = (kind: Format) => (kind === 'single' || kind === 'multiple' ? 2 : 1);
export const TOTAL = 60;
export const MAX_POINTS = 570;
export const endAt = (d: ExamCore) => d.started + d.minutes * 60000;

// Each stable edition fixes a family to one item ID. Never reuse a released
// ID for a different exercise. The form order and the UI have independent seeds.
export function bankOf(prefix: string, items: readonly Activity[]): Bank {
  return Object.fromEntries(items.map((item, k) => [prefix + '-' + k, item]));
}
export function fits(id: string, form: Form) {
  return form === 'extra' ? /^[XYZ]-/.test(id) : id.startsWith(form + '-');
}
const bucketKey = (area: number, kind: Format) => area + ':' + kind;

// Validation and selection share one ordered partition. Each exercise belongs
// to exactly one area/format; no repeated scans or substitution across quotas.
function quotaBuckets(bank: Bank, ids: string[], copies: number) {
  if (ids.length !== copies * TOTAL || new Set(ids).size !== ids.length) return null;
  const buckets = new Map<string, string[]>();
  for (const id of ids) {
    const task = bank[id];
    const area = task && areas.find((n) => task.indicator.startsWith(n + '.'));
    if (!area || !FORMATS.includes(task.kind)) return null;
    const key = bucketKey(area, task.kind);
    const part = buckets.get(key);
    if (part) part.push(id);
    else buckets.set(key, [id]);
  }
  return areas.every((area) => FORMATS.every((kind) =>
    buckets.get(bucketKey(area, kind))?.length === copies * quota(kind),
  )) ? buckets : null;
}
export function completeSet(bank: Bank, form: Form, ids: string[]) {
  return ids.every((id) => fits(id, form)) && quotaBuckets(bank, ids, 1) !== null;
}
export function draw(bank: Bank, form: Form, history: readonly Finished[], seed: string) {
  const available = Object.keys(bank).filter((id) => fits(id, form));
  const copies = form === 'extra' ? 3 : 1;
  if (available.length !== copies * TOTAL) return null;
  const seen = new Map<string, number>();
  history.forEach((result, i) => result.ids.forEach((id) => seen.set(id, i + 1)));
  const items = shuffle(available, seed + '-pool').sort((a, b) => (seen.get(a) ?? 0) - (seen.get(b) ?? 0));
  const buckets = quotaBuckets(bank, items, copies);
  if (!buckets) return null;
  const ids = shuffle(
    areas.flatMap((area) =>
      FORMATS.flatMap((kind) => buckets.get(bucketKey(area, kind))!.slice(0, quota(kind))),
    ),
    seed + '-order',
  );
  if (!completeSet(bank, form, ids)) return null;
  return { ids, repeated: ids.filter((id) => seen.has(id)).length };
}

export function startDraft(
  bank: Bank,
  form: Form,
  history: Finished[],
  id: string,
  minutes: 100 | 125,
  now: number,
): ExamDraft | null {
  const pick = draw(bank, form, history, id);
  if (!pick || history.some((h) => h.id === id)) return null;
  return {
    edition: 1,
    form,
    id,
    minutes,
    started: now,
    ids: pick.ids,
    cursor: 0,
    edit: emptyAnswer(),
    saved: {},
    flagged: [],
    validated: [],
  };
}
export const dirty = (d: ExamDraft) =>
  JSON.stringify(d.edit) !== JSON.stringify(d.saved[d.cursor] ?? emptyAnswer());
export type Interaction =
  | { type: 'edit'; answer: Answer }
  | { type: 'flag' }
  | { type: 'validate' }
  | { type: 'move'; index: number }
  | { type: 'finish' }
  | { type: 'tick' };
export type Change = { draft: ExamDraft; end?: Finished['end'] };

function save(d: ExamDraft) {
  return { ...d, saved: { ...d.saved, [d.cursor]: d.edit } };
}
/** A page turn registers the current answer without validating it. Simulated
 * actions are already executed when clicked and never wait for navigation. */
export function interact(bank: Bank, d: ExamDraft, event: Interaction, now: number): Change {
  if (now >= endAt(d)) return { draft: d, end: 'timeout' };
  const i = d.cursor;
  const task = bank[d.ids[i]];
  switch (event.type) {
    case 'tick':
      return { draft: d };
    case 'flag':
      return {
        draft: { ...d, flagged: d.flagged.includes(i) ? d.flagged.filter((k) => k !== i) : [...d.flagged, i] },
      };
    case 'edit': {
      const changed = { ...d, edit: event.answer, validated: d.validated.filter((k) => k !== i) };
      return { draft: task.kind === 'steps' ? save(changed) : changed };
    }
    case 'finish':
      return { draft: save(d), end: 'manual' };
    case 'move': {
      if (!Number.isInteger(event.index) || event.index < 0 || event.index >= d.ids.length || i === event.index)
        return { draft: d };
      const saved = save(d);
      return { draft: { ...saved, cursor: event.index, edit: saved.saved[event.index] ?? emptyAnswer() } };
    }
    case 'validate': {
      if (!readyToValidate(task, d.edit)) return { draft: d };
      const validated = [...new Set([...d.validated, i])];
      const saved = { ...save(d), validated };
      if (validated.length === d.ids.length) return { draft: saved, end: 'validated' };
      const target = d.ids.findIndex((_, k) => k > i && !validated.includes(k));
      const cursor = target >= 0 ? target : d.ids.findIndex((_, k) => !validated.includes(k));
      return { draft: { ...saved, cursor, edit: saved.saved[cursor] ?? emptyAnswer() } };
    }
  }
}

export function grade(bank: Bank, d: ExamCore) {
  const results = d.ids.map((id, i) => {
    const task = bank[id],
      a = d.saved[i];
    return {
      i,
      id,
      task,
      answer: a,
      area: Number(task.indicator[0]),
      ...activityScore(task, a),
      blank: !filled(a),
    };
  });
  const sections = areas.map((area) => {
    const rows = results.filter((item) => item.area === area);
    return {
      area,
      earned: rows.reduce((s, r) => s + r.earned, 0),
      maximum: rows.reduce((s, r) => s + r.maximum, 0),
      perfect: rows.filter((r) => r.portion === 1).length,
      total: rows.length,
    };
  });
  const earned = sections.reduce((s, row) => s + row.earned, 0);
  return {
    earned,
    sections,
    results,
    blank: results.filter((r) => r.blank).length,
    perfect: results.filter((r) => r.portion === 1).length,
  };
}
/** One graded closure feeds the saved history and its shared summary/evidence.
 * Returning no transition leaves an already closed or different attempt intact. */
export function finish(b: ActicBook, bank: Bank, d: ExamDraft, end: Finished['end'], now: number) {
  if (b.active?.id !== d.id || b.history.some((h) => h.id === d.id)) return null;
  const grading = grade(bank, d);
  const { cursor: _cursor, edit: _edit, validated: _validated, flagged: _flagged, ...core } = d;
  const { active: _active, ...rest } = b;
  const finished: Finished = {
    ...core,
    end,
    closed: Math.max(d.started, Math.min(now, endAt(d))),
    points: grading.earned,
  };
  const book: ActicBook = { ...rest, history: [...rest.history, finished] };
  return { book, finished, grading };
}
