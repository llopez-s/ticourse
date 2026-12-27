import type {
  Module,
  PlacementBlock,
  ProgressSnapshot,
  Question,
  SectionMeta,
  TrackId,
} from '../lib/types';
import { sampleScope } from './examSample';
import type { SupuestoMeta } from '../lib/supuesto';
import { LABS } from './labs';
import { TRACKS, TRACK_IDS } from './tracks';
import { findNextLessonAfter, findNextModule } from './courseProgress';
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
export const nextLessonAfter = (track: TrackId, mod: Module): Module | undefined =>
  findNextLessonAfter(modulesOfTrack(track), mod);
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
  // ACTIC uses a separate, weighted ten-format engine. Never borrow lesson questions.
  if (track === 'actic') return [];
  return sampleScope(TRACKS[track], n, seed);
}
