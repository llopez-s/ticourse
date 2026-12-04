import type { Module } from '../lib/types';
import type { LessonStudy } from './lessonStudy';

export interface CourseLesson extends Pick<Module, 'objectives' | 'blocks'> {
  study?: LessonStudy;
}
