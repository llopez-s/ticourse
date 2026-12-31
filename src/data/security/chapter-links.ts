import type { Block } from '../../lib/types';
import { VIDEO_INVENTORY } from './video-inventory';

/** Links that open the player of `lesson` at each chapter of one of its videos. */
export function chapterLinks(video: string, lesson: string): Extract<Block, { t: 'links' }> {
  const chapters = VIDEO_INVENTORY.find((v) => v.id === video)?.chapters ?? [];
  return {
    t: 'links',
    title: 'Capítulos del vídeo',
    items: chapters.map(({ start, title }) => ({
      label: `${Math.floor(start / 60)}:${String(start % 60).padStart(2, '0')} · ${title}`,
      href: `/learn/${lesson}?video=${video}&start=${start}`,
    })),
  };
}
