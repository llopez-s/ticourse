import { describe, expect, it } from 'vitest';
import { TRACKS } from './tracks';

describe('Puente de gobierno V8', () => {
  it('mantiene el ejercicio en sp7 y enlaza las cuatro bases existentes del 701', () => {
    const modules = TRACKS.secplus.modules;
    const lesson = modules.find(m => m.id === 'sp7m7')!;
    const blocks = JSON.stringify(lesson.blocks);
    for (const id of ['sp5m1', 'sp5m3', 'sp5m4', 'sp5m5']) {
      expect(modules.some(m => m.id === id)).toBe(true);
      expect(blocks).toContain('/learn/' + id);
    }
    expect(blocks).toContain('2.000 €/año');
    expect(blocks).toContain('43,2 minutos');
    expect(lesson.quiz).toHaveLength(8);
  });
});
