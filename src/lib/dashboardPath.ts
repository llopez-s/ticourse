import type { CatalogModule } from '../data/courseCatalog';
import { isOptionalSection } from '../data/examSections';
import { exemptActive } from './placement';
import type { ProgressSnapshot } from './types';

type StudyProgress = Pick<ProgressSnapshot, 'lessons' | 'exempt' | 'quizBest'>;

/** Summarize the main route once, in catalogue order. Optional sections and
 * convalidated lessons keep the same rules as nextModule/isDone. */
export function summarizeStudyPath(modules: readonly CatalogModule[], progress: StudyProgress) {
  let total = 0;
  let read = 0;
  let exempt = 0;
  let next: CatalogModule | undefined;
  let untested: CatalogModule | undefined;
  let weakest: { module: CatalogModule; best: number } | undefined;

  for (const module of modules) {
    if (isOptionalSection(module.sectionId)) continue;
    total++;
    const id = module.id;
    if (progress.lessons[id]) {
      read++;
    } else if (exemptActive(progress, id)) {
      exempt++;
    } else {
      next ??= module;
      continue;
    }

    if (!module.hasQuiz) continue;
    const best = progress.quizBest[id];
    if (best === undefined) {
      untested ??= module;
    } else if (best < 80 && (!weakest || best < weakest.best)) {
      // Equal scores keep the previous stable sort's catalogue order.
      weakest = { module, best };
    }
  }

  return { total, read, exempt, next, untested, weakest };
}
