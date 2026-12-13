import type { TrackMeta } from './tracks';
import type { Question } from '../lib/types';
import { sample, shuffle } from '../lib/util';
import { isOptionalSection } from './courseProgress';

export type ExamScope = Pick<TrackMeta, 'name' | 'id' | 'exam' | 'examBank' | 'domains' | 'domainWeights'> & {
  modules: Pick<TrackMeta['modules'][number], 'sectionId' | 'quiz'>[];
};

export function sampleScope(t: ExamScope, n: number, seed: string): Question[] {
  // Optional sections (the SY0-801 novelties) have their own quizzes but sit
  // outside the exam the track prepares for, so they never reach the mock.
  const quiz = t.modules
    .filter((m) => !isOptionalSection(m.sectionId))
    .flatMap((m) => m.quiz);
  const bank = t.examBank ?? [];
  const pools = t.domains
    .map((d) => ({
      d,
      bank: bank.filter((q) => q.domain === d),
      quiz: quiz.filter((q) => q.domain === d),
    }))
    .map((p) => ({ ...p, qs: [...p.bank, ...p.quiz] }))
    .filter((p) => p.qs.length > 0);
  if (pools.length === 0) return [];
  const w = (d: string) => t.domainWeights[d] ?? 0;
  const totalW = pools.reduce((acc, p) => acc + w(p.d), 0);
  const take = pools.map((p) =>
    Math.min(p.qs.length, Math.round((n * w(p.d)) / totalW)),
  );
  let assigned = take.reduce((a, b) => a + b, 0);
  while (assigned < n) {
    let best = -1;
    let spare = 0;
    pools.forEach((p, i) => {
      const sp = p.qs.length - take[i];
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
  const picked = pools.flatMap((p, i) => {
    const fromBank = sample(p.bank, Math.min(take[i], p.bank.length), `${seed}-${p.d}`);
    const rest = take[i] - fromBank.length;
    return rest > 0 ? [...fromBank, ...sample(p.quiz, rest, `${seed}-${p.d}-quiz`)] : fromBank;
  });
  return shuffle(picked, seed);
}
