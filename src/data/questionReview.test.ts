import { expect, it } from 'vitest';
import { reviewPath } from '../lib/questionReview';
import { TRACKS } from './tracks';
import { VIDEO_INVENTORY } from './security/video-inventory';

it('keeps lesson links intact unless a topic is specified', () => {
  expect(reviewPath('s1m1')).toBe('/learn/s1m1');
  expect(reviewPath('s1m1', { block: 0, label: 'Inicio' })).toBe('/learn/s1m1?block=0');
});

it('links each wireless, mobility and application question to the corresponding lesson heading', () => {
  const mod = TRACKS.secplus.modules.find(m => m.id === 'sp4m2')!;
  const topics = ['Instalación wireless', 'Cifrado y autenticación', 'Cifrado y autenticación',
    'Movilidad', 'Movilidad', 'Seguridad de aplicaciones', 'Seguridad de aplicaciones'];
  topics.forEach((topic, i) => {
    const target = mod.quiz.find(q => q.id === 'sp4m2q' + (i + 1))!.reviewTarget!;
    expect(mod.blocks[target.block]).toMatchObject({ t: 'h', text: expect.stringContaining(topic) });
    expect(target.videoId).toBe(i === 1 || i === 2 ? 'wifi-halden' : undefined);
  });
});

it('keeps all question targets inside the correct lesson and its published videos', () => {
  for (const track of Object.values(TRACKS)) for (const mod of track.modules) for (const q of mod.quiz) {
    const target = q.reviewTarget;
    if (!target) continue;
    expect(target.label.trim()).not.toBe('');
    expect(mod.blocks[target.block]?.t).toBe('h');
    if (target.videoId) expect(VIDEO_INVENTORY).toContainEqual(expect.objectContaining({
      lessonId: mod.id, status: 'integrated', id: target.videoId,
    }));
  }
});
