import type { Question } from './types';

export function reviewPath(lessonId: string, target?: Question['reviewTarget']) {
  return '/learn/' + lessonId + (target ? '?block=' + target.block : '');
}
