import { projectSearch } from '../lib/courseSearch';
import type { CourseTrackCatalog } from './courseCatalog';
import type { CourseLesson } from './courseLesson';
import { projectLessonStudy } from './lessonStudySource';
import { TRACK_IDS } from './trackIds';
import { TRACKS, type TrackId, type TrackMeta } from './tracks';

function projectTrack(track: TrackMeta): CourseTrackCatalog {
  return {
    id: track.id,
    name: track.name,
    icon: track.icon,
    tagline: track.tagline,
    disclaimer: track.disclaimer,
    campaign: track.campaign,
    ranks: track.ranks,
    sections: track.sections,
    modules: track.modules.map(({ id, sectionId, title, minutes, quiz }) => ({
      id, sectionId, title, minutes, hasQuiz: quiz.length > 0,
    })),
    labs: track.labs.map(({ id, sectionId, title, icon, minutes, xp, mission }) => ({
      id, sectionId, title, icon, minutes, xp, ...(mission && { mission: { n: mission.n } }),
    })),
    placement: track.placement.map(({ id, sectionId }) => ({ id, sectionId })),
    flashcardIds: track.flashcards.map(({ id }) => id),
    supuestos: track.supuestos.map(({ id, sectionIds, title, minutes, integrator }) => ({
      id, sectionIds, title, minutes, integrator,
    })),
    exam: { passPct: track.exam.passPct },
  };
}

const catalog = Object.fromEntries(
  TRACK_IDS.map((id) => [id, projectTrack(TRACKS[id])]),
) as Record<TrackId, CourseTrackCatalog>;

const lessons: Record<string, CourseLesson> = Object.fromEntries(
  TRACK_IDS.flatMap((id) => TRACKS[id].modules.map((mod) => [
    mod.id, { objectives: mod.objectives, blocks: mod.blocks, study: projectLessonStudy(mod) },
  ])),
);

const quizzes = Object.fromEntries(
  TRACK_IDS.flatMap(id => TRACKS[id].modules.filter(mod => mod.quiz.length)
    .map(mod => [mod.id, mod.quiz])),
);

const search = Object.fromEntries(TRACK_IDS.map(id => [id, {
  name: TRACKS[id].name, rows: projectSearch(TRACKS[id]),
}]));

const exam = Object.fromEntries(TRACK_IDS.filter(id => id !== 'secplus').map(id => {
  const { name, exam, examBank, domains, domainWeights, modules } = TRACKS[id];
  return [id, { id, name, exam, examBank, domains, domainWeights,
    modules: modules.map(({ sectionId, quiz }) => ({ sectionId, quiz })),
  }];
}));

export default { catalog, lessons, quizzes, search, exam };
