import type { AssessmentItem } from '../lib/securityLearning';
import type { VideoResource } from './security/video-inventory';

export interface LessonVideoLink {
  href: string;
  title: string;
}

export type LessonPracticeItem = AssessmentItem & {
  remediationVideo: LessonVideoLink | null;
};

export interface LessonVideoStudy {
  id: string;
  lessonId: string;
  title: string;
  chapters: VideoResource['chapters'];
  guidingQuestion: string;
  objectives: string[];
  prerequisites: string[];
  activities: LessonPracticeItem[];
  practiceHref: string;
}

export interface LessonStudy {
  application?: LessonPracticeItem[];
  videos?: Record<string, LessonVideoStudy>;
}

export function lessonVideoId(transcript: string): string {
  return transcript.split('/').at(-1)!.replace('-transcript.txt', '');
}

export function remediationVideoFor(
  remediation: AssessmentItem['remediation'],
  inventory: readonly VideoResource[],
): LessonVideoLink | null {
  const video = inventory.find((entry) => entry.id === remediation.videoId)
    ?? inventory.find((entry) => entry.lessonId === remediation.lessonId && entry.status === 'integrated');
  if (!video) return null;

  const chapter = video.chapters[remediation.chapter ?? 0];
  return {
    href: `/learn/${video.lessonId}?video=${video.id}&start=${chapter?.start ?? 0}`,
    title: chapter?.title ?? video.title,
  };
}
