import { describe, expect, it } from 'vitest';
import {
  type Activity,
  type Answer,
  emptyAnswer,
  points,
  fraction,
  order,
  match,
  gaps,
  steps,
  truth,
  single,
  multi,
  passes,
  percentage,
  stepIndex,
  tryStep,
  readyToValidate,
  FORMATS,
} from './assessment';

const answer = (...picks: number[][]): Answer => ({ tries: [], picks });
const sample: Activity[] = [
  truth('1.1.1', 'Prova', 'Raó', false),
  single('1.1.1', 'Prova', 'Raó', 'A', 'B', 'C'),
  multi('1.1.1', 'Prova', 'Raó', ['A', 'B'], ['C', 'D', 'E']),
  match('group', '1.1.1', 'Prova', 'Raó', ['A', 'B'], ['1', 0], ['2', 1], ['3', 1]),
  match('pair', '1.1.1', 'Prova', 'Raó', ['A', 'B'], ['1', 1], ['2', 0]),
  match('relation', '1.1.1', 'Prova', 'Raó', ['A', 'B'], ['1', 1], ['2', 1]),
  match('matrix', '1.1.1', 'Prova', 'Raó', ['A', 'B', 'C'], ['1', 0, 1], ['2', 1, 2], ['3', 0, 1, 2]),
  gaps('1.1.1', 'Prova', 'Raó', ['1', 'A', 'B'], ['2', 'C', 'D']),
  order(
    '1.1.1',
    'Prova',
    'Raó',
    ['A', 'B', 'C'],
    [
      [0, 2],
      [1, 2],
    ],
  ),
  steps('1.1.1', 'Prova', 'Raó', ['1', 'A', 'B'], ['2', 'A', 'B'], ['3', 'A', 'B'], ['4', 'A', 'B']),
];
describe('Correcció de referència · ACTIC', () => {
  it('prova els deu formats amb solució completa i en blanc', () => {
    expect(sample.map((t) => t.kind)).toEqual([...FORMATS]);
    for (const [i, t] of sample.entries()) {
      const a = { picks: t.rows.map((row) => row.correct), tries: t.rows.map(() => 1) };
      expect(points(t, a)).toBe([8, 8, 8, 10, 10, 10, 10, 10, 12, 12][i]);
      expect(points(t, emptyAnswer())).toBe(0);
      expect(points(t)).toBe(0);
      expect(readyToValidate(t, a)).toBe(true);
      expect(readyToValidate(t, emptyAnswer())).toBe(false);
    }
  });
  it('valora l’encert parcial de cada fila, sense sumar duplicats', () => {
    expect(points(sample[0], answer([0]))).toBe(0);
    expect(points(sample[1], answer([1]))).toBe(0);
    expect(points(sample[2], answer([0, 0]))).toBe(4);
    expect(points(sample[2], answer([0, 1, 2, 3, 4]))).toBe(0);
    expect(points(sample[2], answer([0, 1, 4]))).toBeCloseTo((8 * 2) / 3);
    expect(fraction(sample[3], answer([0], [1], [0]))).toBeCloseTo(2 / 3);
    expect(points(sample[4], answer([1]))).toBe(5);
    expect(points(sample[5], answer([1], [0]))).toBe(5);
    expect(fraction(sample[6], answer([0], [0, 2], [1, 2]))).toBeCloseTo((0.5 + 0 + 2 / 3) / 3);
    expect(points(sample[7], answer([0], []))).toBe(5);
  });
  it('admet ordres equivalents i relacions parcials', () => {
    expect(points(sample[8], answer([1, 0, 2]))).toBe(12);
    expect(points(sample[8], answer([0, 2, 1]))).toBe(6);
    expect(points(sample[8], answer([2, 0]))).toBe(0);
  });
  it('registra fins a tres intents per pas i no els reinicia en reprendre', () => {
    const task = sample[9];
    let a = emptyAnswer();
    const hit = (value: number) => {
      a = tryStep(task, a, stepIndex(task, a), value);
    };
    hit(0);
    hit(1);
    hit(0);
    hit(1);
    hit(1);
    a = JSON.parse(JSON.stringify(a));
    expect(a.tries[2]).toBe(2);
    hit(0);
    hit(1);
    hit(1);
    hit(1);
    expect(stepIndex(task, a)).toBe(-1);
    expect(tryStep(task, a, 3, 0)).toBe(a);
    expect(a.tries).toEqual([1, 2, 3, 3]);
    expect(points(task, a)).toBe(5.25);
    expect(points({ ...task, rows: task.rows.slice(0, 2) }, a)).toBe(9);
  });
  it('decideix amb els punts reals i no amb el 70 % arrodonit', () => {
    expect(passes(398.99, 570)).toBe(false);
    expect(percentage(398.99, 570)).toBe('Menys del 70 %');
    expect(passes(399, 570)).toBe(true);
    expect(passes(25 * 8 + 17 * 10, 570)).toBe(false);
    expect(passes(10 * 12 + 25 * 10 + 7 * 8, 570)).toBe(true);
  });
});
