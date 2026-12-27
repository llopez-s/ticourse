import { useSyncExternalStore } from 'react';
import { useStore } from '../store';
import { readBook, subscribeBook, updateBook } from './storage';
import type { ActicBook, Evidence, Exercise, Source } from './book';
import { emptyAnswer } from './assessment';
import { PILOT } from './reservations';
import { targetId, type Aim, type Mission } from '../../data/actic/curriculum';

export function useWorkbook() {
  const gen = useStore((s) => s.resetGeneration);
  return useSyncExternalStore(subscribeBook, () => readBook(gen));
}
export function useBook() {
  return useWorkbook().book;
}
export function write(fn: (book: ActicBook) => ActicBook) {
  return updateBook(useStore.getState().resetGeneration, fn);
}
export const blankWork = (): Exercise => ({
  answer: emptyAnswer(),
  checked: false,
  helped: false,
  checks: 0,
  solved: false,
});
export const setWork = (book: ActicBook, key: string, value: Exercise): ActicBook => ({
  ...book,
  work: { ...book.work, [key]: value },
});
export const withPick = (book: ActicBook, key: string, values: number[]): ActicBook => ({
  ...book,
  selections: { ...book.selections, [key]: values },
});
export const pick = (key: string, ...values: number[]) => write((b) => withPick(b, key, values));
export const pickAt = (key: string, index: number, value: number) =>
  write((b) => {
    const values = [...(b.selections[key] ?? [])];
    while (values.length <= index) values.push(0);
    values[index] = value;
    return withPick(b, key, values);
  });

export interface Observation {
  code: string;
  activity: string;
  source: Source;
  helped: boolean;
  score: number;
}
export function register(book: ActicBook, observations: Observation[], time = Date.now()): ActicBook {
  const evidence = { ...book.evidence };
  for (const { code, source, helped, activity, score } of observations) {
    const id = targetId(source === 'base' ? 2 : 3, code);
    const previous = evidence[id] ?? { count: 0, independent: 0, recent: [] };
    const attempt = previous.count + 1;
    const event: Evidence = { activity, time, score, source, helped, attempt, version: 1 };
    const mastered = !helped && score === 1 && (source === 'solo' || source === 'pilot');
    evidence[id] = {
      count: attempt,
      independent: mastered ? time : previous.independent,
      recent: [...previous.recent.slice(-7), event],
    };
  }
  return { ...book, evidence };
}
export const record = (b: ActicBook, code: string, level: 2 | 3 = 3) => b.evidence[targetId(level, code)];
export const latest = (b: ActicBook, code: string) => record(b, code)?.recent.at(-1);
export function independent(b: ActicBook, aim: Aim) {
  return aim.outcomes.filter((o) => record(b, o.key)?.independent).length;
}
export const accomplished = (b: ActicBook, m: Mission) =>
  m.aims.every((a) => independent(b, a) === a.outcomes.length);
export const missionLink = (m: Mission, aim?: string, mode?: 'guide' | 'solo' | 'demo') =>
  '/learn/' + m.id + (aim ? '?objectiu=' + aim + (mode ? '&pas=' + mode : '') : '');

// A direct link always restores the actual attempt. A recommendation for a
// new case pins the next variant once, so reload or Back cannot skip work.
const sequenceKey = (code: string) => (code === PILOT ? 'pilot-version' : 'case-' + code);
export function nextVariant(book: ActicBook, code: string) {
  const round = book.selections[sequenceKey(code)]?.[0] ?? 0;
  const checked =
    code === PILOT ? book.selections['pilot-2-' + round]?.[6] : book.work['solo-' + code + '-' + round]?.checked;
  return checked ? (round + 1) % 9999 : undefined;
}
export function independentLink(book: ActicBook, m: Mission, code: string) {
  const next = nextVariant(book, code);
  return missionLink(m, code, 'solo') + (next === undefined ? '' : '&cas=' + next);
}
export function selectVariant(book: ActicBook, code: string, requested: string | null) {
  const next = nextVariant(book, code);
  return next !== undefined && requested === String(next) ? withPick(book, sequenceKey(code), [next]) : book;
}
