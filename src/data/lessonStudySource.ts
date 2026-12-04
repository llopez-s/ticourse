import type { AssessmentItem } from '../lib/securityLearning';
import type { Module } from '../lib/types';
import { lessonVideoId, remediationVideoFor, type LessonPracticeItem, type LessonStudy, type LessonVideoStudy } from './lessonStudy';
import { OBJECTIVE_PRACTICE } from './security/objective-practice';
import { objectiveForLesson } from './security/objectives';
import { VIDEO_INVENTORY } from './security/video-inventory';
import { VIDEO_LEARNING } from './security/video-learning';

function projectItem(item: AssessmentItem): LessonPracticeItem {
  return { ...item, remediationVideo: remediationVideoFor(item.remediation, VIDEO_INVENTORY) };
}

function practiceHref(objectives: string[], lessonId: string): string {
  if (!objectives.length) return '/security/study?view=exam';
  const family = objectiveForLesson(lessonId).find((objective) => objective.family)?.family;
  if (family) return `/security/practice/practice-${family}-a`;
  return `/security/practice/objective-practice-${objectives[0]}`;
}

export function projectLessonStudy({ id, blocks }: Pick<Module, 'id' | 'blocks'>): LessonStudy | undefined {
  const application = id.startsWith('sp') && !id.startsWith('sp6')
    ? objectiveForLesson(id).flatMap(({ id: objective }) => {
        const item = OBJECTIVE_PRACTICE.find((candidate) => candidate.objective === objective);
        return item ? [projectItem(item)] : [];
      })
    : undefined;

  const videos: Record<string, LessonVideoStudy> = {};
  for (const block of blocks) {
    if (block.t !== 'video') continue;
    const videoId = lessonVideoId(block.transcript);
    const data = VIDEO_LEARNING.find((entry) => entry.videoId === videoId);
    const video = VIDEO_INVENTORY.find((entry) => entry.id === videoId);
    if (!data || !video) continue;

    const { id, title, lessonId, chapters } = video;
    const { guidingQuestion, objectives, prerequisites, activities } = data;
    videos[videoId] = {
      id, title, lessonId, chapters, guidingQuestion, objectives, prerequisites,
      activities: activities.map(projectItem),
      practiceHref: practiceHref(objectives, lessonId),
    };
  }

  const hasVideos = Object.keys(videos).length > 0;
  if (!application && !hasVideos) return undefined;
  return { application, videos: hasVideos ? videos : undefined };
}
