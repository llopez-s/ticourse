export interface Booking {
  person: string;
  slot: string;
}
export const PILOT = '1.3.2';
export const steps = ['Demostració', 'Pràctica guiada', 'Cas autònom'];
const rows = (...entries: [string, string][]) => entries.map(([person, slot]) => ({ person, slot }));

// The workshop code includes its time. Blank fields are held for review
// before comparing normalized pairs. Keep the first occurrence in arrival order.
export function bookings(phase: number, variant = 0): { data: Booking[]; arrival: Booking } {
  if (phase === 0)
    return {
      data: rows(
        ['U01', 'Lectura 10'],
        ['U01', 'Club 12'],
        ['U02', 'Club 12'],
        ['U01', 'Lectura 10'],
        ['U02', 'Club 12'],
      ),
      arrival: { person: 'U03', slot: 'Club 12' },
    };
  if (phase === 1)
    return {
      data: rows(
        ['S11', 'Teatre 17'],
        ['S12', 'Teatre 17'],
        [' s11 ', 'Teatre 17'],
        ['S11', 'Ràdio 19'],
        ['S13', ''],
      ),
      arrival: { person: 'S14', slot: 'Ràdio 19' },
    };
  const who = (i: number) => 'T' + (20 + variant * 9 + i);
  const [a, b] = [
    ['Còmic 10', 'Còmic 11'],
    ['Cuina 17', 'Dansa 17'],
    ['Lectura 9', 'Club 12'],
  ][variant % 3];
  if (variant % 3 === 1)
    return {
      data: rows([who(1), a], ['', b], [who(2), b], [who(2), a], [who(3), b], [who(2), ' ' + a.toLowerCase()]),
      arrival: { person: who(1), slot: b },
    };
  if (variant % 3 === 2)
    return {
      data: rows(
        [who(3), a],
        [who(1), a],
        [who(1), b],
        [who(2), ''],
        [who(1).toLowerCase(), a],
        [who(4), a],
        [who(5), b],
      ),
      arrival: { person: who(4), slot: b },
    };
  return {
    data: rows([who(1), a], [who(2), b], [who(1), b], [' ' + who(1).toLowerCase(), a], [who(3), '']),
    arrival: { person: who(4), slot: b },
  };
}
export type Rule = { normalize: boolean; key: number; hold: boolean };
export function classify(data: Booking[], rule: Rule) {
  const clean = (s: string) => (rule.normalize ? s.trim().toLocaleUpperCase('ca') : s);
  const seen = new Set<string>();
  return data.map((r) => {
    const id = clean(r.person),
      slot = clean(r.slot);
    if (rule.hold && (!id || !slot)) return 'Revisa';
    const key = rule.key === 1 ? id : rule.key === 2 ? slot : id + '|' + slot;
    if (seen.has(key)) return 'Repetida';
    seen.add(key);
    return 'Vàlida';
  });
}
export const reference: Rule = { normalize: true, key: 3, hold: true };
export const accepted = (result: string[]) => result.filter((r) => r === 'Vàlida').length;
export function evaluateRules(data: Booking[], settings: number[], phase: number) {
  const [normalize, key, hold, extend, added] = settings;
  const visible = added && phase === 2 && extend !== 2 ? data.slice(0, -1) : data;
  const actual = classify(visible, { normalize: normalize === 1, key, hold: hold === 2 });
  const expected = classify(data, reference);
  const match = actual.length === expected.length && actual.every((v, i) => v === expected[i]);
  return {
    actual,
    expected,
    tests: [normalize === 1, key === 3, hold === 2 && (phase === 1 || (extend === 2 && added === 1))],
    explanation:
      normalize !== 1
        ? 'Els espais sobrants i les diferències de caixa creen codis diferents. Neteja els dos camps abans de comparar-los.'
        : key === 1
          ? 'Comparar només la persona li fa perdre el segon taller. Mira què passa quan varia la sessió.'
          : key === 2
            ? 'En un mateix torn hi caben diverses persones. Busca una clau que les diferenciï.'
            : hold !== 2
              ? 'Una fila sense els dos camps encara no es pot confirmar. Separa-la abans del recompte.'
              : phase === 2 && !added
                ? 'Falta comprovar la regla amb una inscripció nova.'
                : !match
                  ? 'La fila nova ha quedat fora del rang. Aplica la regla a la taula ampliable i torna-ho a provar.'
                  : 'Has preservat els torns diferents, has separat la fila incompleta i només has comptat la primera reserva de cada parella.',
  };
}
