import { describe, it, expect } from 'vitest';
import { MISSIONS } from './curriculum';
import { labs, cleanValues } from './simulations';
import { materials, worksheet, resourceUrl } from './materials';

// Independent worked examples. Each row represents actual choices a learner
// can make, including alternative valid routes to the goal.
const solutions: Record<string, [number[], number[]]> = {
  '1.1': [
    [0, 1, 1, 2, 1],
    [1, 1, 2, 1, 1],
  ],
  '1.2': [
    [1, 1, 0],
    [1, 1, 1],
  ],
  '1.3': [
    [0, 0, 8],
    [1, 1, 4],
  ],
  '2.1': [
    [2, 0, 2],
    [3, 0, 3],
  ],
  '2.2': [
    [1, 1, 2, 1],
    [1, 2, 1, 1],
  ],
  '2.3': [
    [10, 0],
    [0, 20],
  ],
  '3.1': [
    [1, 0, 1, 1],
    [1, 2, 1, 1],
  ],
  '3.2': [
    [0, 2, 1, 0],
    [1, 2, 1, 1],
  ],
  '3.3': [
    [16, 3, 3, 0],
    [22, 5, 4, 2],
  ],
  '3.4': [
    [8, 1, 1, 0],
    [6, 1, 1, 1],
  ],
  '4.1': [
    [1, 2, 1, 1],
    [2, 2, 1, 1],
  ],
  '4.2': [
    [1, 0, 0],
    [2, 0, 0],
  ],
  '4.3': [
    [6, 4, 1, 1],
    [8, 2, 1, 1],
  ],
  '4.4': [
    [1, 0, 1, 1, 2],
    [1, 0, 1, 1, 1],
  ],
  '4.5': [
    [2, 0, 1, 1, 1],
    [0, 1, 1, 0, 0],
  ],
  '5.1': [
    [1, 8, 1, 1],
    [2, 10, 1, 1],
  ],
  '5.2': [
    [1, 1, 0, 1],
    [1, 2, 1, 1],
  ],
  '5.3': [
    [2, 1, 1, 2],
    [1, 2, 2, 2],
  ],
  '5.4': [
    [1, 1, 0, 0],
    [2, 0, 1, 0],
  ],
};

describe('Simuladors i fonts descarregables', () => {
  it('disposa de dues situacions i com a mínim una font en totes les missions', () => {
    expect(Object.keys(materials)).toEqual(MISSIONS.map((m) => m.code));
    expect(Object.keys(labs)).toEqual(Object.keys(materials));
    expect(Object.values(materials).flatMap((d) => d.files)).toHaveLength(41);
  });
  for (const m of MISSIONS) {
    const id = m.code;
    const lab = labs[id],
      ref = materials[id];
    it(id + ' · permet assolir el repte a partir d’una configuració incompleta', () => {
      expect(m.aims.map((a) => a.code)).toContain(lab.focus);
      expect(m.aims.map((a) => a.code)).toContain(ref.focus);
      expect(lab.objective[0]).not.toBe(lab.objective[1]);
      const start = cleanValues(lab);
      expect(
        cleanValues(
          lab,
          lab.controls.map(() => 99999),
        ),
      ).toEqual(start);
      for (const s of [0, 1]) {
        const end = solutions[id][s];
        expect(cleanValues(lab, end)).toEqual(end);
        const result = lab.run(end, s);
        expect(lab.run(start, s).pass).toBe(false);
        expect(result.pass, result.why).toBe(true);
        expect(result.rows.every((row) => row.length === result.columns.length)).toBe(true);
        expect(result.why.length).toBeGreaterThan(15);
      }
    });
    it(id + ' · inclou un exercici, una variant i una guia llegible sense xarxa', () => {
      const guide = worksheet(m);
      expect(guide.body).toContain(ref.why);
      expect(guide.body).toContain(ref.solution);
      for (const file of ref.files) {
        expect(guide.body).toContain(file.name);
        const link = resourceUrl(file, '/ticourse/');
        if (!file.body) {
          expect(link).toBe('/ticourse/actic/reserves.xlsx');
          continue;
        }
        const body = decodeURIComponent(link.slice(link.indexOf(',') + 1))
          .replaceAll('\r\n', '\n')
          .trim();
        expect(body).toEqual(file.body);
        if (file.name.endsWith('.csv')) {
          const rows = body.split('\n').map((l) => l.split(';'));
          expect(rows.every((r) => r.length === rows[0].length)).toBe(true);
          expect(
            rows.flat().every((k) => !/^[=+@]/.test(k) && (!k.startsWith('-') || Number.isFinite(Number(k)))),
          ).toBe(true);
        }
      }
    });
  }
  it('admet solucions equivalents i mostra quan falta espai', () => {
    expect(labs['4.5'].run([1, 0, 1, 1, 0], 0).pass).toBe(true);
    expect(labs['3.3'].run([22, 5, 4, 1], 1)).toMatchObject({ pass: false, model: { width: 31, limit: 30 } });
    expect(labs['3.3'].run([22, 5, 5, 2], 1)).toMatchObject({ pass: true, model: { width: 33, limit: 34 } });
    expect(labs['3.4'].run([7, 0, 1, 0], 0).pass).toBe(false);
    expect(labs['2.3'].run([5, 5], 0).pass).toBe(false);
  });
});
