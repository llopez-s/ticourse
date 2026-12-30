import { shuffle } from '../util';
import type { ActicBook } from './book';
import { fraction, readyToValidate } from './assessment';
import { register, setWork, withPick } from './progress';
import {
  checksFor,
  demonstrated,
  diagnosticAwards,
  openCheck,
  packSlot,
  reaches,
  readSlots,
  resultKey,
  scopeFor,
  testKey,
  type Check,
  type Scope,
  type Slot,
} from './credits';

export interface Question extends Check {
  code: string;
}
export type TestState = 'ready' | 'active' | 'done' | 'locked';
type Shown = ReadonlyMap<string, unknown>;

function questionOf(b: ActicBook, code: string, shown: Shown) {
  const open = shown.has(code) ? undefined : openCheck(b, code);
  return open ? 1 + checksFor(code).findIndex((c) => c.key === open.key) : 0;
}

// Prefer blocks never tried, then those with a second question left. Blocks
// already demonstrated complete the set as correct answers.
function draw(b: ActicBook, s: Scope, shown: Shown): Slot[] {
  const slot = (code: string): Slot => ({ code, question: questionOf(b, code, shown) });
  if (s.missions.length === 1) return s.codes.map(slot);
  const rank = ({ code, question }: Slot) => question || (shown.has(code) ? 3 : 4);
  const byRank = (slots: Slot[]) => slots.sort((x, y) => rank(x) - rank(y));
  const pools = s.missions.map((m) => {
    const codes = m.aims.map((a) => a.code);
    return byRank(shuffle(codes, m.id + '-' + b.revision).map(slot));
  });
  const base = pools.flatMap((pool) => pool.slice(0, 2));
  const rest = byRank(pools.flatMap((pool) => pool.slice(2)));
  const picked = new Set([...base, ...rest].slice(0, s.size).map(({ code }) => code));
  return s.codes.filter((code) => picked.has(code)).map(slot);
}

export function testStatus(b: ActicBook, id: string) {
  const s = scopeFor(id);
  if (!s) return undefined;
  const shown = demonstrated(b);
  const { passed } = diagnosticAwards(b);
  const saved = readSlots(s, b.selections[testKey(id)]);
  const slots = saved ?? draw(b, s, shown);
  const questions: Question[] = slots
    .filter(({ question }) => question)
    .map(({ code, question }) => ({ code, ...checksFor(code)[question - 1] }))
    .filter(({ key }) => !b.work[key]?.checked);
  const hits = slots.filter(({ code }) => shown.has(code)).length;
  const [mark, ...values] = b.selections[resultKey(id)] ?? [];
  const last = readSlots(s, values);
  let state: TestState = 'locked';
  if (s.codes.every((code) => passed.has(code))) state = 'done';
  else if (saved) state = 'active';
  else if (questions.length && reaches(hits + questions.length, slots.length)) state = 'ready';
  return { scope: s, state, slots, questions, hits, last: last && { passed: mark === 1, slots: last } };
}

export function startTest(b: ActicBook, id: string): ActicBook {
  const status = testStatus(b, id);
  return status?.state === 'ready' ? withPick(b, testKey(id), status.slots.map(packSlot)) : b;
}

/** Grade the whole test at once. A blank counts as a miss, but its question
 * stays available. Correct blocks are credited even below the threshold. */
export function submitTest(b: ActicBook, id: string, time = Date.now()): ActicBook {
  const status = testStatus(b, id);
  if (status?.state !== 'active') return b;
  const { questions, slots } = status;
  const scores = new Map<string, number>();
  let next = b;
  for (const { key, task } of questions) {
    const work = b.work[key];
    if (!work || !readyToValidate(task, work.answer)) continue;
    const score = fraction(task, work.answer);
    scores.set(key, score);
    next = setWork(next, key, { ...work, checked: true, checks: 1, solved: score === 1 });
  }
  if (questions.length && !scores.size) return b;
  next = register(
    next,
    questions.map(({ key, code }) => ({
      source: 'diagnosis',
      activity: key,
      code,
      score: scores.get(key) ?? 0,
      helped: false,
    })),
    time,
  );
  const shown = demonstrated(next);
  const hits = slots.filter(({ code }) => shown.has(code)).length;
  const mark = Number(reaches(hits, slots.length));
  const selections = { ...next.selections, [resultKey(id)]: [mark, ...slots.map(packSlot)] };
  delete selections[testKey(id)];
  return { ...next, selections };
}
