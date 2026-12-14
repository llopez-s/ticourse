import type { Conf, Question } from './types';
import { matchesRevision, signature, type Confirmation } from './notebook';
import { shuffle } from './util';

export interface QuizStep {
  idx: number;
  chosen: number | null;
  conf: Conf;
  submitted: boolean;
  review: { q: Question; chosen: number; ok: boolean; confirmed?: Confirmation }[];
  combo: number;
}

const valid = (q: Question, i: number) => Number.isInteger(i) && i >= 0 && i < q.choices.length;

// Lesson IDs are namespaced by track. A separate tab session keeps drafts out
// of the profile and never needs to merge two concurrent attempts.
export function lessonDraft(id: string, generation: number, bank: Question[]) {
  const key = 'alertopolis:quiz:v1:' + id;
  const revision = bank.map(q => [q.id, signature(q)] as const);
  let previous: string | null = null;
  let initial: { seed: string; step: QuizStep } | undefined;
  let blocked = false;
  function read() {
    previous = sessionStorage.getItem(key);
    if (previous === null) return;
    if (previous.length > 4096) throw Error();
    const d = JSON.parse(previous);
    if (d.v !== 1 || !Number.isSafeInteger(d.generation) || d.generation < 0 || d.generation > generation) throw Error();
    if (d.generation !== generation) return;
    if (!Array.isArray(d.revision)) throw Error();
    if (d.revision.length !== revision.length || !revision.every(([qid, current], i) => {
      const pair = d.revision[i];
      return Array.isArray(pair) && pair.length === 2 && pair[0] === qid && matchesRevision(qid, pair[1], current);
    })) return;
    const { seed, answers, chosen, conf, submitted } = d;
    if (typeof seed !== 'string' || seed.length > 100 || !Array.isArray(answers) ||
        typeof submitted !== 'boolean' || !['low', 'med', 'high'].includes(conf)) throw Error();
    const questions = shuffle(bank, seed);
    const idx = answers.length - Number(submitted);
    if (!questions[idx] || (chosen !== null && !valid(questions[idx], chosen)) ||
        (submitted && answers[idx] !== chosen)) throw Error();
    let combo = 0;
    const review = answers.map((choice, i) => {
      const q = questions[i];
      if (!valid(q, choice)) throw Error();
      const ok = choice === q.answer;
      combo = ok ? combo + 1 : 0;
      return { q, ok, chosen: choice };
    });
    initial = { seed, step: { idx, chosen, conf, submitted, review, combo } };
  }
  try { read(); } catch { blocked = true; }

  function save(seed?: string, step?: QuizStep) {
    if (blocked) return false;
    try {
      if (sessionStorage.getItem(key) !== previous) return false;
      const next = step ? JSON.stringify({
        v: 1, generation, revision, seed, answers: step.review.map(r => r.chosen),
        chosen: step.chosen, conf: step.conf, submitted: step.submitted,
      }) : null;
      if (next === previous) return true;
      if (next === null) sessionStorage.removeItem(key);
      else {
        if (next.length > 4096) throw Error();
        sessionStorage.setItem(key, next);
      }
      previous = next;
      return true;
    } catch {
      // A stale pre-submit selection would let a reload credit the answer twice.
      try {
        if (previous !== null && sessionStorage.getItem(key) === previous) {
          sessionStorage.removeItem(key);
          previous = null;
        }
      } catch { /* The warning stays visible if storage is inaccessible. */ }
      return false;
    }
  }
  return { initial, blocked, save };
}
