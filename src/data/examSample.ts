import type { TrackMeta } from './tracks';
import type { Question } from '../lib/types';
import { sample, shuffle } from '../lib/util';
import { isOptionalSection } from './examSections';

export type ExamScope = Pick<TrackMeta, 'name' | 'id' | 'exam' | 'examBank' | 'domains' | 'domainWeights'> & {
  // The rounding tie-breaker uses the size of the original pool, including
  // lesson questions that the reserved bank makes unnecessary for the draw.
  quizCounts?: Record<string, number>;
  modules: Pick<TrackMeta['modules'][number], 'sectionId' | 'quiz'>[];
};

export function planScope(t: ExamScope, n: number) {
  // Optional sections (the SY0-801 novelties) have their own quizzes but sit
  // outside the exam the track prepares for, so they never reach the mock.
  const quiz = new Map<string, Question[]>();
  const bank = new Map<string, Question[]>();
  const add = (index: Map<string, Question[]>, q: Question) => {
    const group = index.get(q.domain);
    if (group) group.push(q);
    else index.set(q.domain, [q]);
  };
  for (const m of t.modules) {
    if (!isOptionalSection(m.sectionId)) for (const q of m.quiz) add(quiz, q);
  }
  for (const q of t.examBank ?? []) add(bank, q);
  const pools = t.domains
    .map((d) => ({
      d,
      bank: bank.get(d) ?? [],
      quiz: quiz.get(d) ?? [],
    }))
    .map((p) => ({ ...p, capacity: p.bank.length + (t.quizCounts?.[p.d] ?? p.quiz.length) }))
    .filter((p) => p.capacity > 0);
  if (pools.length === 0) return [];
  const w = (d: string) => t.domainWeights[d] ?? 0;
  const totalW = pools.reduce((acc, p) => acc + w(p.d), 0);
  const take = pools.map((p) =>
    Math.min(p.capacity, Math.round((n * w(p.d)) / totalW)),
  );
  let assigned = take.reduce((a, b) => a + b, 0);
  while (assigned < n) {
    let best = -1;
    let spare = 0;
    pools.forEach((p, i) => {
      const sp = p.capacity - take[i];
      if (sp > spare) {
        spare = sp;
        best = i;
      }
    });
    if (best < 0) break;
    take[best] += 1;
    assigned += 1;
  }
  while (assigned > n) {
    let best = 0;
    take.forEach((c, i) => {
      if (c > take[best]) best = i;
    });
    take[best] -= 1;
    assigned -= 1;
  }
  return pools.map((pool, i) => ({...pool, take: take[i]}));
}

export function sampleScope(t: ExamScope, n: number, seed: string): Question[] {
  const picked = planScope(t, n).flatMap((p) => {
    const fromBank = sample(p.bank, Math.min(p.take, p.bank.length), `${seed}-${p.d}`);
    const rest = p.take - fromBank.length;
    if (rest > p.quiz.length) throw new Error('Missing quiz pool for ' + p.d);
    return rest > 0 ? [...fromBank, ...sample(p.quiz, rest, `${seed}-${p.d}-quiz`)] : fromBank;
  });
  return shuffle(picked, seed);
}
