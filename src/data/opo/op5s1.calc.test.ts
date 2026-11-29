import { describe, expect, it } from 'vitest';
import op5s1 from './supuestos/op5s1';
import type { Supuesto, Task } from '../../lib/supuesto';
import type { Block } from '../../lib/types';

// op5s1: recalcula desde el expediente las cifras que el caso da por buenas
// (cuentas que se sincronizan, límite de Cloud Sync, agentes mínimos de PTA,
// recuento de Global Administrator frente al «menos de cinco» de Microsoft) y
// comprueba que respuestas, explicaciones y arrastres las repiten bien. Además:
// ninguna respuesta antes de su fase, todo rotulado como supuesto, direcciones
// del CPD solo del canon y nada de siglas para el acceso condicional.

const s: Supuesto = op5s1;

const docOf = (id: string) => {
  const d = s.dossier.find((x) => x.id === id);
  if (!d) throw new Error(`falta el documento ${id}`);
  return d;
};
const textOf = (id: string): string => JSON.stringify(docOf(id).body ?? []);
const tablesOf = (id: string): string[][][] =>
  (docOf(id).body ?? []).filter((b: Block) => b.t === 'table').map((b) => (b as { rows: string[][] }).rows);
const task = (id: string): Task => {
  const t = s.phases.flatMap((p) => p.tasks).find((x) => x.id === id);
  if (!t) throw new Error(`falta la tarea ${id}`);
  return t;
};
const numeric = (id: string) => {
  const t = task(id);
  if (t.kind !== 'numeric') throw new Error(`${id} no es numérica`);
  return t;
};
const phase = (id: string) => s.phases.find((p) => p.id === id)!;
const carryOf = (id: string) => phase(id).carry ?? '';
const optionText = (taskId: string, optionId: string) => {
  const t = task(taskId);
  if (t.kind !== 'choice' && t.kind !== 'multi') throw new Error(`${taskId} sin opciones`);
  return t.options.find((o) => o.id === optionId)!.text;
};
const order = new Map(s.phases.map((p, i) => [p.id, i]));
/** Documentos visibles mientras se resuelve la fase `id`. */
const visibleIn = (id: string) => s.dossier.filter((d) => d.unlockedBy === undefined || order.get(d.unlockedBy)! < order.get(id)!);
/**
 * Lo que la persona ha podido leer antes de llegar a la fase `id`: los documentos
 * que veía en la fase anterior, los contextos hasta el de `id`, los arrastres de
 * las fases anteriores y los enunciados y explicaciones ya corregidos.
 */
const seenBefore = (id: string) => {
  const i = order.get(id)!;
  const before = s.phases.slice(0, i);
  return [
    ...visibleIn(s.phases[i - 1].id).map((d) => JSON.stringify(d)),
    ...s.phases.slice(0, i + 1).map((p) => p.context),
    ...before.map((p) => p.carry ?? ''),
    ...before.map((p) => JSON.stringify(p.tasks)),
  ].join('\n');
};

// --- Cuentas por unidad organizativa, leídas del expediente -----------------
const ous = tablesOf('d-directorio')[1];
const count = (ou: string) => {
  const r = ous.find((x) => x[0].startsWith(`\`OU=${ou}\``));
  if (!r) throw new Error(`sin fila ${ou}`);
  return Number(r[2]);
};
const sede = count('Sede');
const oficinas = count('Oficinas');
const servicio = count('Cuentas de servicio');
const admin = count('Administracion');

describe('op5s1: cuentas que se sincronizan', () => {
  it('se sincronizan Sede y Oficinas: 214 + 131 = 345, y quedan fuera 25', () => {
    expect([sede, oficinas, servicio, admin]).toEqual([214, 131, 18, 7]);
    expect(sede + oficinas).toBe(345);
    expect(servicio + admin).toBe(25);
    expect(sede + oficinas + servicio + admin).toBe(370);
    expect(numeric('f2t3').answer).toBe(sede + oficinas);
    expect(task('f2t3').explain).toContain('214 + 131 = 345');
    expect(task('f2t3').explain).toContain('25 en total');
    expect(task('f2t3').explain).toContain('(370)');
    expect(carryOf('f2')).toContain('345 cuentas');
  });

  it('la tabla de unidades organizativas casa con esa cuenta', () => {
    const t = task('f2t2');
    if (t.kind !== 'table') throw new Error('f2t2 no es tabla');
    const yes = t.rows.filter((r) => r.answer.sync === 'Sí').map((r) => r.label);
    expect(yes.every((l) => l.includes('OU=Sede') || l.includes('OU=Oficinas'))).toBe(true);
    expect(yes.length).toBe(2);
  });

  it('345 objetos quedan muy por debajo del límite de Cloud Sync', () => {
    const limite = Number(/\*\*([\d.]+)\*\* objetos por dominio/.exec(textOf('d-sync'))![1].replace(/\./g, ''));
    expect(limite).toBe(150000);
    // el expediente dice que la herramienta elegida también sincroniza los hashes (decisión de f1)
    expect(textOf('d-sync')).toMatch(/hash de contraseñas/);
    expect(textOf('d-sync')).toContain('Lo que tienen las dos');
    expect(sede + oficinas).toBeLessThan(limite);
    expect(task('f2t1').explain).toContain('150.000');
  });
});

describe('op5s1: PTA y servidores nuevos', () => {
  it('PTA pide 3 agentes como mínimo y el encargo solo admite un servidor nuevo', () => {
    const minimo = Number(/\*\*(\d+) agentes como mínimo\*\*/.exec(textOf('d-hibrida'))![1]);
    expect(minimo).toBe(3);
    expect(textOf('d-encargo')).toContain('Ningún servidor nuevo');
    // un solo servidor nuevo admitido (SYNC1) frente a los 3 agentes de PTA
    expect(minimo).toBeGreaterThan(1);
    expect(task('f1t1').explain).toContain('al menos 3 agentes');
    expect(task('f1t2').explain).toContain('3 como mínimo');
  });
});

describe('op5s1: Global Administrator', () => {
  it('la propuesta deja 7 (cinco o más: alerta) y el diseño elegido deja 4 (menos de cinco)', () => {
    expect(JSON.stringify(docOf('d-propuesta').body)).toContain('Los siete técnicos');
    expect(admin).toBe(7);
    expect(admin).toBeGreaterThanOrEqual(5);
    const t = task('f5t1');
    if (t.kind !== 'choice') throw new Error('f5t1 no es elección');
    const elegida = optionText('f5t1', t.answer);
    const palabra: Record<string, number> = { una: 1, dos: 2, tres: 3, cuatro: 4, cinco: 5, seis: 6, siete: 7 };
    const emergencia = palabra[/^(\w+) cuentas de emergencia[^;]*con Global Administrator activo permanente/i.exec(elegida)![1].toLowerCase()];
    const elegibles = palabra[/(\w+) técnicos con Global Administrator elegible/.exec(elegida)![1].toLowerCase()];
    expect([emergencia, elegibles]).toEqual([2, 2]);
    expect(emergencia + elegibles).toBe(4);
    expect(emergencia + elegibles).toBeLessThan(5);
    // la propuesta, en cambio, deja siete
    expect(optionText('f5t1', 'a')).toContain('los siete técnicos con Global Administrator permanente');
    expect(t.explain).toContain('deja cuatro');
    expect(t.explain).toContain('deja siete');
  });
});

describe('op5s1: forma, puntos y fugas', () => {
  it('suma 100 puntos, con 5 fases, 60 minutos y versión 1', () => {
    const total = s.phases.flatMap((p) => p.tasks).reduce((n, t) => n + t.points, 0);
    expect(total).toBe(100);
    expect(s.phases.length).toBe(5);
    expect(s.minutes).toBe(60);
    expect(s.version).toBe(1);
    expect(s.sectionIds).toEqual(['op5']);
  });

  it('la respuesta modelo tiene entre 120 y 180 palabras', () => {
    const t = task('f5t4');
    if (t.kind !== 'written') throw new Error('f5t4 no es redactada');
    const words = t.model.split(/\s+/).filter(Boolean).length;
    expect(words).toBeGreaterThanOrEqual(120);
    expect(words).toBeLessThanOrEqual(180);
  });

  it('todo va rotulado como supuesto', () => {
    expect(s.brief.startsWith('Supuesto:')).toBe(true);
    for (const p of s.phases) expect(p.context.startsWith('Supuesto.'), p.id).toBe(true);
    expect(textOf('d-encargo')).toContain('no tiene inquilino de Microsoft Entra ID');
  });

  it('los documentos citables de f1 son visibles en f1', () => {
    const t = task('f1t2');
    if (t.kind !== 'cite') throw new Error('f1t2 no es cita');
    const visible = new Set(visibleIn('f1').map((d) => d.id));
    for (const set of t.answerSets) for (const d of set) expect(visible.has(d), d).toBe(true);
  });

  it('los documentos visibles desde el principio no dan la decisión de f1 ni las recomendaciones clave', () => {
    const start = s.dossier.filter((d) => d.unlockedBy === undefined).map((d) => JSON.stringify(d)).join('\n');
    for (const leak of ['se elige', 'elegida', 'recomienda PHS', 'recomendamos', 'Cloud Sync', 'solo informe', 'PIM', 'menos de cinco', 'permanente', 'elegible']) {
      expect(start, leak).not.toContain(leak);
    }
    // ninguna opción correcta de f1 aparece tal cual en los documentos del principio
    for (const t of phase('f1').tasks) {
      if (t.kind === 'choice') expect(start, t.id).not.toContain(optionText(t.id, t.answer));
      if (t.kind === 'multi') for (const a of t.answer) expect(start, `${t.id}.${a}`).not.toContain(optionText(t.id, a));
      if (t.kind === 'numeric') expect(start, t.id).not.toContain(String(t.answer));
    }
  });

  it('ninguna respuesta aparece antes de su fase', () => {
    // f2: herramienta, ámbito y verificación del dominio
    for (const leak of ['Cloud Sync', '345', 'TXT']) expect(seenBefore('f2'), leak).not.toContain(leak);
    // f3: métodos concretos
    for (const leak of ['FIDO2', 'Windows Hello', 'Authenticator', 'basada en certificados']) expect(seenBefore('f3'), leak).not.toContain(leak);
    // f4: cómo se ponen en marcha las directivas
    for (const leak of ['solo informe', 'What If', 'Exchange ActiveSync', 'cumplirlas todas']) expect(seenBefore('f4'), leak).not.toContain(leak);
    // f5: administración del inquilino y valoración del ENS
    for (const leak of ['elegible', 'permanente', 'menos de cinco', 'P2', 'MEDIA', 'op.acc']) expect(seenBefore('f5'), leak).not.toContain(leak);
  });

  it('cada 10.20.72.x del caso es una dirección del canon (DC1, DC2, SYNC1)', () => {
    const canon = new Set(['11', '12', '13']);
    const found = JSON.stringify(s).match(/10\.20\.72\.\d+/g) ?? [];
    expect(found.length).toBeGreaterThan(0);
    for (const ip of found) expect(canon.has(ip.split('.')[3]), ip).toBe(true);
    expect(textOf('d-directorio')).toContain('`SYNC1`, `10.20.72.13`');
  });

  it('ni «examen» ni el acceso condicional en siglas', () => {
    const all = JSON.stringify(s);
    expect(all.toLowerCase()).not.toContain('examen');
    expect(all).not.toMatch(/\bCA\b/);
  });
});
