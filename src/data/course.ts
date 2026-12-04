import type {
  Module,
  PlacementBlock,
  ProgressSnapshot,
  Question,
  SectionMeta,
  TrackId,
} from '../lib/types';
import { sample, shuffle } from '../lib/util';
import type { SupuestoMeta } from '../lib/supuesto';
import { LABS } from './labs';
import { TRACKS, TRACK_IDS } from './tracks';
import { findNextModule, isOptionalSection } from './courseProgress';
export { examReadiness, isOptionalSection, OPTIONAL_SECTIONS, sectionMastery } from './courseProgress';

/** All sections / modules / questions across every track (ids are unique). */
export const SECTIONS: SectionMeta[] = TRACK_IDS.flatMap((t) => TRACKS[t].sections);
export const ALL_MODULES: Module[] = TRACK_IDS.flatMap((t) => TRACKS[t].modules);
export const ALL_QUESTIONS: Question[] = ALL_MODULES.flatMap((m) => m.quiz);
export const ALL_PLACEMENT: PlacementBlock[] = TRACK_IDS.flatMap(
  (t) => TRACKS[t].placement,
);

// ---- global lookups ---------------------------------------------------------
export const sectionById = (id: string) => SECTIONS.find((s) => s.id === id);
export const moduleById = (id: string) => ALL_MODULES.find((m) => m.id === id);
export const modulesOf = (sectionId: string) =>
  ALL_MODULES.filter((m) => m.sectionId === sectionId);
export const labsOf = (sectionId: string) =>
  LABS.filter((l) => l.sectionId === sectionId);
export const questionsOf = (sectionId: string): Question[] =>
  modulesOf(sectionId).flatMap((m) => m.quiz);
export const placementBlockById = (id: string) =>
  ALL_PLACEMENT.find((b) => b.id === id);

// ---- track scoping ----------------------------------------------------------
export const trackOf = (sectionId: string): TrackId =>
  sectionById(sectionId)?.track ?? 'gcti';
export const sectionsOf = (track: TrackId) => TRACKS[track].sections;
/** Sections that carry a boss (= exam content sections). */
export const contentSections = (track: TrackId) =>
  TRACKS[track].sections.filter((s) => s.boss !== null);
/** Supuestos de una sección, de su pista; el integrador no aparece aquí. */
export const supuestosOf = (sectionId: string): SupuestoMeta[] =>
  TRACKS[trackOf(sectionId)].supuestos.filter(
    (m) => !m.integrator && m.sectionIds.includes(sectionId),
  );
export const supuestoMetaById = (id: string): SupuestoMeta | undefined =>
  TRACK_IDS.flatMap((t) => TRACKS[t].supuestos).find((m) => m.id === id);
export const modulesOfTrack = (track: TrackId) => TRACKS[track].modules;
export const placementBlocks = (track: TrackId) => TRACKS[track].placement;
export const questionsOfTrack = (track: TrackId): Question[] =>
  TRACKS[track].modules.flatMap((m) => m.quiz);
/**
 * The lesson that follows `mod` in its track. Inside an optional section it
 * only follows that section's own lessons; elsewhere it skips optional
 * sections, so the exam path never leads into them.
 */
export const nextLessonAfter = (track: TrackId, mod: Module): Module | undefined => {
  const mods = modulesOfTrack(track);
  const idx = mods.findIndex((m) => m.id === mod.id);
  const optional = isOptionalSection(mod.sectionId);
  return mods
    .slice(idx + 1)
    .find((m) =>
      optional
        ? m.sectionId === mod.sectionId
        : !isOptionalSection(m.sectionId),
    );
};
export const nextModule = (
  track: TrackId,
  s: Pick<ProgressSnapshot, 'lessons' | 'exempt'>,
) =>
  findNextModule(TRACKS[track].modules, s);

/**
 * Weighted exam sample: round(n × weight) per domain, capped at the questions
 * available in that domain; any shortfall goes to the domains with the most
 * spare questions. Domains with no questions are skipped. Deterministic per seed.
 *
 * Within a domain the reserved `examBank` comes first: lesson-quiz questions
 * only fill the places the bank cannot, because a learner who did the lessons
 * has already seen them and would be scored on memory.
 */
export function sampleExam(track: TrackId, n: number, seed: string): Question[] {
  const t = TRACKS[track];
  // Optional sections (the SY0-801 novelties) have their own quizzes but sit
  // outside the exam the track prepares for, so they never reach the mock.
  const quiz = TRACKS[track].modules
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
