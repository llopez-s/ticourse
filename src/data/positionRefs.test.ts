import { describe, expect, it } from 'vitest';
import { positionRefs } from './positionRefs';
import { TRACKS } from './tracks';
import { EXAM_FORMS } from './security/exams';
import { OBJECTIVE_PRACTICE } from './security/objective-practice';
import { FOUNDATION_EXIT } from './security/foundations';
import { FOUNDATION_PRACTICES, PRACTICE_CASES } from './security/practicals';
import { choiceOrder } from '../lib/util';
import type { Question } from '../lib/types';

/** Every string a learner can read next to shuffled options, with where it lives. */
function questionTexts(q: Question, where: string): [string, string][] {
  return [
    [`${where} ${q.id} explain`, q.explain],
    [`${where} ${q.id} prompt`, q.prompt],
    ...q.choices.map((c, i): [string, string] => [`${where} ${q.id} choice ${i}`, c]),
    ...(q.choiceExplanations ?? []).map((c, i): [string, string] => [`${where} ${q.id} why ${i}`, c]),
  ];
}

function deepStrings(value: unknown, path: string, out: [string, string][]): void {
  if (typeof value === 'string') out.push([path, value]);
  else if (Array.isArray(value)) value.forEach((v, i) => deepStrings(v, `${path}[${i}]`, out));
  else if (value && typeof value === 'object') {
    const id = (value as { id?: unknown }).id;
    const here = typeof id === 'string' ? `${path.split(' ')[0]} ${id}` : path;
    for (const [k, v] of Object.entries(value)) deepStrings(v, `${here}.${k}`, out);
  }
}

function courseTexts(): [string, string][] {
  const out: [string, string][] = [];
  for (const track of Object.values(TRACKS)) {
    for (const mod of track.modules) {
      for (const q of mod.quiz) out.push(...questionTexts(q, 'quiz'));
      mod.blocks.forEach((b, i) => {
        if (b.t !== 'check') return;
        const where = `check ${mod.id}#${i}`;
        out.push([`${where} q`, b.q.q], [`${where} explain`, b.q.explain ?? '']);
        b.q.choices.forEach((c, j) => out.push([`${where} choice ${j}`, c]));
      });
    }
    for (const q of track.examBank ?? []) out.push(...questionTexts(q, 'bank'));
    for (const block of track.placement) for (const q of block.questions) out.push(...questionTexts(q, 'placement'));
  }
  return out;
}

/** Wording that names something in the scenario itself, not one of the four options. */
const LITERAL = new Set([
  'quiz op3m5q5 choice 0', // «la primera opción de la lista que devuelve el PAC»
]);

describe('explanations never depend on the order of the options', () => {
  it('recognises ordinal, letter and «anteriores» references in Spanish and English', () => {
    for (const text of [
      'La tercera opción describe un registro CNAME.',
      'Las dos primeras opciones son de capa 2.',
      'Es falsa la segunda: el plazo es de un mes.',
      'The last option describes a worm.',
      'The first two choices are preventive.',
      'La opción B confunde RTO con RPO.',
      'Options A and C are both detective.',
      'La respuesta C es la única cifrada.',
      'Todas las anteriores.',
      'None of the above.',
      'La opción anterior describe el modo túnel.',
      'Las dos primeras tientan porque parecen lógicas.',
      'The last answer is wrong for a different reason.',
      'B) y D) son registros de correo.',
      'The other options confuse viruses and worms with ransomware, rootkits and bloatware respectively.',
      'Las demás opciones describen, en ese orden, un cortafuegos, un proxy y un IDS.',
    ]) expect(positionRefs(text), text).not.toEqual([]);
  });

  it('leaves technical wording alone', () => {
    for (const text of [
      'La respuesta a incidentes empieza por la preparación.',
      'El plan de respuesta a incidentes fija los roles.',
      'The answer a DHCP server gives is an OFFER.',
      'La primera respuesta del servidor es el DHCPOFFER.',
      'La última respuesta llega con el bit TC activado.',
      'La Fase 1 de IKEv1 y la opción 82 de DHCP.',
      'DHCP option 43 carries vendor data; la opción 66 indica el servidor TFTP.',
      'Una red de clase B) no existe en CIDR'.replace(' B)', ' B'),
      'Tier 1, Type 2 hypervisor, RAID 5, capa 3 y nivel 4.',
      'El primer factor es la contraseña y el segundo, el token.',
      'Las dos primeras fases del ciclo son planificación y obtención.',
      'The first responder preserves the scene; the last mile is fibre.',
      'La categoría (ALTA) y el anexo A del ENS.',
      'El control A.5 de ISO 27001 y el anexo II.',
      'Plan A y plan B de continuidad.',
      'A standing requirement survives the first answer.',
      'En drain se permiten las dos últimas.',
      'Cuatro puntos de acceso en fila (A, B, C, D), sin nivel en C) ni en D.',
      'La opción 4, Time Server, y la opción 121 con rutas sin clase.',
      'Those illustrate traffic distribution and service continuity respectively.',
      'Los PIR se ordenan por prioridad y se difunden en ese orden.',
    ]) expect(positionRefs(text), text).toEqual([]);
  });

  it('holds across every lesson quiz, checkpoint, reserved bank and placement block', () => {
    const found = courseTexts().filter(([where]) => !LITERAL.has(where))
      .flatMap(([where, text]) => positionRefs(text).map(hit => `${where} → ${hit}`));
    expect(found).toEqual([]);
  });

  it('holds across the Security+ forms, objective practice, foundations and practical cases', () => {
    const out: [string, string][] = [];
    deepStrings(EXAM_FORMS, 'form', out);
    deepStrings(OBJECTIVE_PRACTICE, 'objective', out);
    deepStrings(FOUNDATION_EXIT, 'foundation', out);
    deepStrings(PRACTICE_CASES, 'practice', out);
    deepStrings(FOUNDATION_PRACTICES, 'foundation-practice', out);
    const found = out.flatMap(([where, text]) => positionRefs(text).map(hit => `${where} → ${hit}`));
    expect(found).toEqual([]);
  });

  it('keeps each explanation attached to its own option under any shuffle', () => {
    let moved = 0;
    for (const track of Object.values(TRACKS)) for (const mod of track.modules) for (const q of mod.quiz) {
      if (!q.choiceExplanations) continue;
      expect(q.choiceExplanations, q.id).toHaveLength(q.choices.length);
      expect(new Set(q.choices).size, `${q.id} has repeated options`).toBe(q.choices.length);
      for (const seed of ['a', 'retry-2', `${mod.quiz.length}-quiz`, `${mod.id}-1765700000000-1`]) {
        // the same call the quiz makes for an attempt
        const order = choiceOrder(q, seed);
        expect([...order].sort((a, b) => a - b), q.id).toEqual(q.choices.map((_, i) => i));
        if (order.some((original, shown) => original !== shown)) moved++;
        // what the learner sees: the option at each place, with the reason read through its authored index
        const shown = order.map(i => ({ text: q.choices[i], why: q.choiceExplanations![i], right: i === q.answer }));
        for (const row of shown) {
          const authored = q.choices.indexOf(row.text);
          expect(row.why, q.id).toBe(q.choiceExplanations![authored]);
          expect(row.right, q.id).toBe(authored === q.answer);
        }
        expect(shown.filter(row => row.right), q.id).toHaveLength(1);
      }
    }
    // the permutations really differ from the authored order
    expect(moved).toBeGreaterThan(1000);
  });
});
