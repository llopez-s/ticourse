import { describe, expect, it } from 'vitest';
import { bookings, classify, evaluateRules, accepted, reference } from './reservations';
import { initialBook, validBook, validClosedBook } from './book';
import { register, record } from './progress';
describe('Biblioteca · 1.3.2', () => {
  it('distingeix dues repeticions d’un segon taller legítim', () => {
    const { data } = bookings(0);
    expect(classify(data, reference)).toEqual(['Vàlida', 'Vàlida', 'Vàlida', 'Repetida', 'Repetida']);
    expect(accepted(classify(data, { ...reference, key: 1 }))).toBe(2);
  });
  it.each([0, 1, 2, 3])('recalcula amb la fila nova del lot %i i conserva la incidència', (variant) => {
    const { data, arrival } = bookings(2, variant);
    const source = [...data, arrival];
    const before = classify(data, reference);
    const { actual, tests } = evaluateRules(source, [1, 3, 2, 2, 1], 2);
    expect(tests).toEqual([true, true, true]);
    expect(actual.filter((s) => s === 'Repetida')).toHaveLength(1);
    expect(actual.filter((s) => s === 'Revisa')).toHaveLength(1);
    expect(accepted(actual)).toBe(accepted(before) + 1);
    expect(evaluateRules(source, [1, 3, 2, 1, 1], 2).actual).toEqual(before);
    expect(evaluateRules(source, [2, 3, 2, 2, 1], 2).actual).not.toEqual(actual);
  });
  it('manté separats reforç, pista i evidència independent després de recarregar', () => {
    const event = { activity: 'pilot-2', code: '1.3.2.1', score: 1, helped: true };
    const first = register(
      initialBook(),
      [
        { ...event, code: '1.3.2', source: 'base' },
        { ...event, code: '1.3.2', source: 'diagnosis', score: 0, helped: false },
        { ...event, source: 'pilot' },
      ],
      1,
    );
    const next = JSON.parse(JSON.stringify(first));
    expect(validBook(next)).toBe(true);
    expect(record(next, '1.3.2', 2)?.recent[0].score).toBe(1);
    expect(record(next, '1.3.2')?.recent[0].score).toBe(0);
    expect(record(next, event.code)?.independent).toBe(0);
    const final = register(next, [{ ...event, activity: 'pilot-3', source: 'pilot', helped: false }], 2);
    expect(validClosedBook(final)).toBe(true);
    expect(record(final, event.code)?.independent).toBe(2);
    expect(record(final, event.code)?.count).toBe(2);
  });
});
