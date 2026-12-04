import type { Module, ProgressSnapshot, TrackId } from '../lib/types';
import { exemptScore, isDone } from '../lib/placement';
import { pct } from '../lib/util';
import { COURSE_CATALOG, type CatalogLab, type CatalogModule } from './courseCatalog';
import { TRACK_IDS } from './trackIds';

const tracks = TRACK_IDS.map((id) => COURSE_CATALOG[id]);
const sections = new Map(tracks.flatMap((track) => track.sections.map((section) => [section.id, section] as const)));
const modules = tracks.flatMap((track) => track.modules);
const modulesById = new Map(modules.map((mod) => [mod.id, mod] as const));
const modulesBySection = groupBySection(modules);
const labsBySection = groupBySection(tracks.flatMap((track) => track.labs));
const placements = new Map(tracks.flatMap((track) => track.placement.map((block) => [block.id, block] as const)));

function groupBySection<T extends { sectionId: string }>(items: readonly T[]): Map<string, T[]> {
  const groups = new Map<string, T[]>();
  for (const item of items) {
    const group = groups.get(item.sectionId);
    if (group) group.push(item);
    else groups.set(item.sectionId, [item]);
  }
  return groups;
}

export const sectionById = (id: string) => sections.get(id);
export const sectionsOf = (track: TrackId) => COURSE_CATALOG[track].sections;
export const contentSections = (track: TrackId) => sectionsOf(track).filter((section) => section.boss !== null);
export const trackOf = (sectionId: string): TrackId => sectionById(sectionId)?.track ?? 'gcti';
export const modulesOf = (sectionId: string): readonly CatalogModule[] => modulesBySection.get(sectionId) ?? [];
export const moduleById = (id: string) => modulesById.get(id);
export const labsOf = (sectionId: string): readonly CatalogLab[] => labsBySection.get(sectionId) ?? [];
export const placementBlockById = (id: string) => placements.get(id);
export const supuestosOf = (sectionId: string) =>
  COURSE_CATALOG[trackOf(sectionId)].supuestos.filter((meta) => !meta.integrator && meta.sectionIds.includes(sectionId));

const readinessSections = new Map(TRACK_IDS.map((track) => [
  track, contentSections(track).filter((section) => modulesBySection.has(section.id)),
] as const));

/**
 * Sections outside the exam path: never suggested as "next lesson" and never
 * counted in readiness; their quizzes never enter the mock exam. Today only
 * the SY0-801 novelties (sp7).
 */
export const OPTIONAL_SECTIONS: readonly string[] = ['sp7'];
export const isOptionalSection = (sectionId: string): boolean =>
  OPTIONAL_SECTIONS.includes(sectionId);
export const findNextModule = <T extends Pick<Module, 'id' | 'sectionId'>>(
  candidates: T[],
  s: Pick<ProgressSnapshot, 'lessons' | 'exempt'>,
): T | undefined =>
  candidates.find((mod) => !isOptionalSection(mod.sectionId) && !isDone(s, mod.id));

export const nextModule = (
  track: TrackId,
  s: Pick<ProgressSnapshot, 'lessons' | 'exempt'>,
) => findNextModule(COURSE_CATALOG[track].modules, s);

/** Find the next lesson in track order, skipping optional sections on the exam path. */
export function findNextLessonAfter<T extends Pick<Module, 'id' | 'sectionId'>>(
  candidates: readonly T[],
  current: Pick<Module, 'id' | 'sectionId'>,
): T | undefined {
  const optional = isOptionalSection(current.sectionId);
  const index = candidates.findIndex((mod) => mod.id === current.id);
  return candidates.slice(index + 1).find((mod) =>
    optional ? mod.sectionId === current.sectionId : !isOptionalSection(mod.sectionId),
  );
}

export const nextLessonAfter = (track: TrackId, mod: CatalogModule) =>
  findNextLessonAfter(COURSE_CATALOG[track].modules, mod);

type Prog = Pick<
  ProgressSnapshot,
  'lessons' | 'quizBest' | 'labs' | 'bosses' | 'exempt'
>;

/**
 * Section mastery 0-100: lessons 40%, best quiz scores 30%, labs 15%, boss 15%.
 * Sections without boss/labs redistribute weight onto lessons+quizzes.
 */
export function sectionMastery(
  sectionId: string,
  s: Prog,
): number {
  const mods = modulesOf(sectionId);
  const labs = labsOf(sectionId);
  const section = sectionById(sectionId);
  if (mods.length === 0) return 0;

  const lessonPct = pct(mods.filter((m) => isDone(s, m.id)).length, mods.length);
  const quizMods = mods.filter((m) => m.hasQuiz);
  const quizPct =
    quizMods.length === 0
      ? null
      : Math.round(
          quizMods.reduce(
            (acc, m) =>
              acc + Math.max(s.quizBest[m.id] ?? 0, exemptScore(s, m.id) ?? 0),
            0,
          ) / quizMods.length,
        );
  const labPct =
    labs.length === 0
      ? null
      : pct(labs.filter((l) => s.labs[l.id]).length, labs.length);
  const bossPct = section?.boss
    ? Math.min(100, ((s.bosses[sectionId] ?? 0) / 80) * 100)
    : null;

  let total = 0;
  let weight = 0;
  const add = (v: number | null, w: number) => {
    if (v !== null) {
      total += v * w;
      weight += w;
    }
  };
  add(lessonPct, 0.4);
  add(quizPct, 0.3);
  add(labPct, 0.15);
  add(bossPct, 0.15);
  return weight === 0 ? 0 : Math.round(total / weight);
}

/** Overall readiness: mean mastery of the track's content sections that have modules. */
export function examReadiness(track: TrackId, s: Prog): number {
  const sections = readinessSections.get(track) ?? [];
  if (sections.length === 0) return 0;
  return Math.round(
    sections.reduce((acc, section) => acc + sectionMastery(section.id, s), 0) / sections.length,
  );
}
