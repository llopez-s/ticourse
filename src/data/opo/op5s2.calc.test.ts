import { describe, expect, it } from 'vitest';
import op5s2 from './supuestos/op5s2';
import type { Task } from '../../lib/supuesto';
import type { Block } from '../../lib/types';

// op5s2: recalcula desde el texto del expediente los bloqueos, desbloqueos y tiempos
// que el caso da por buenos.

const s = op5s2;

const doc = (id: string) => {
  const d = s.dossier.find((x) => x.id === id);
  if (!d) throw new Error(`falta el documento ${id}`);
  return d;
};

const codeOf = (id: string): string => {
  const b = doc(id).body?.find((x: Block) => x.t === 'code') as { text: string } | undefined;
  if (!b) throw new Error(`sin bloque de código en ${id}`);
  return b.text;
};

const tableOf = (id: string): string[][] => {
  const b = doc(id).body?.find((x: Block) => x.t === 'table') as { rows: string[][] } | undefined;
  if (!b) throw new Error(`sin tabla en ${id}`);
  return b.rows;
};

const allText = (id: string): string => (doc(id).body ?? []).map((b) => JSON.stringify(b)).join('\n');

const tasks = s.phases.flatMap((p) => p.tasks);
const task = (id: string): Task => {
  const t = tasks.find((x) => x.id === id);
  if (!t) throw new Error(`falta la tarea ${id}`);
  return t;
};
const phase = (id: string) => s.phases.find((p) => p.id === id)!;
const written = (id: string) => {
  const t = task(id);
  if (t.kind !== 'written') throw new Error(`${id} no es redactada`);
  return t;
};

/** «07:30:20» -> segundos desde medianoche. */
const secs = (hms: string): number => {
  const [h, m, x] = hms.split(':').map(Number);
  return h * 3600 + m * 60 + (x ?? 0);
};
const hms = (n: number): string =>
  [Math.floor(n / 3600), Math.floor((n % 3600) / 60), n % 60].map((x) => String(x).padStart(2, '0')).join(':');

// Directiva del Consorcio (canon §7f), leída del documento.
const policy = () => {
  const rows = tableOf('d-directiva');
  const val = (name: string) => {
    const r = rows.find((x) => x[0].startsWith(name));
    if (!r) throw new Error(`falta la fila ${name}`);
    return Number(/(\d+)/.exec(r[1])![1]);
  };
  return { threshold: val('Umbral'), durationMin: val('Duración'), resetMin: val('Restablecer') };
};

// Fallos de los tres procesos con la contraseña vieja, leídos del registro de NOM-APP.
const daemonFailures = () => {
  const log = codeOf('d-registro-app');
  const byProc = new Map<string, number[]>();
  for (const m of log.matchAll(/^(\d{2}:\d{2}:\d{2})\s+(nom-\w+)\s+bind de svc-nominas[^\n]*49 invalidCredentials; reintento en (\d+) s/gm)) {
    const list = byProc.get(m[2]) ?? [];
    list.push(secs(m[1]));
    byProc.set(m[2], list);
    expect(Number(m[3])).toBe(120);
  }
  return byProc;
};

/** Simula el bloqueo: fallos periódicos, umbral, duración y contador; los intentos con la cuenta bloqueada no cuentan (dato del caso). */
const simulate = (attempts: number[], threshold: number, duration: number, reset: number, until: number) => {
  const events: { kind: 'lock' | 'unlock'; at: number }[] = [];
  let count = 0;
  let lastFail = -Infinity;
  let lockedUntil = -Infinity;
  let lockedAt = -Infinity;
  for (const t of attempts) {
    if (t > until) break;
    if (lockedUntil > -Infinity && t >= lockedUntil) {
      events.push({ kind: 'unlock', at: lockedUntil });
      lockedUntil = -Infinity;
    }
    if (lockedUntil > -Infinity) continue; // bloqueada: se rechaza sin contar
    if (t - lastFail >= reset) count = 0;
    count += 1;
    lastFail = t;
    if (count === threshold) {
      lockedAt = t;
      lockedUntil = t + duration;
      events.push({ kind: 'lock', at: lockedAt });
    }
  }
  if (lockedUntil > -Infinity && lockedUntil <= until) events.push({ kind: 'unlock', at: lockedUntil });
  return events;
};

describe('op5s2: cálculos del expediente', () => {
  it('la directiva del documento es la del canon (10 fallos, 15 min, 15 min) y la de Microsoft va rotulada', () => {
    expect(policy()).toEqual({ threshold: 10, durationMin: 15, resetMin: 15 });
    expect(allText('d-directiva')).toContain('valor del fabricante: Microsoft');
    const ms = tableOf('d-directiva').find((r) => r[0].startsWith('Umbral'))![3];
    expect(ms).toContain('0');
  });

  it('tres procesos cada 120 s, desfasados 40 s: un fallo cada 40 s desde las 07:30:20', () => {
    const by = daemonFailures();
    expect([...by.keys()].sort()).toEqual(['nom-avisos', 'nom-informes', 'nom-sync']);
    for (const [, list] of by) {
      expect(list.length).toBeGreaterThanOrEqual(2);
      for (let i = 1; i < list.length; i++) expect(list[i] - list[i - 1]).toBe(120);
    }
    const all = [...by.values()].flat().sort((a, b) => a - b);
    for (let i = 1; i < all.length; i++) expect(all[i] - all[i - 1]).toBe(40);
    expect(hms(all[0])).toBe('07:30:20');
    // la rotación es de las 07:30:00 y el primer fallo, posterior
    expect(codeOf('d-registro-app')).toMatch(/^07:30:00\s+nom-web\s+reinicio/m);
    expect(allText('d-rotacion')).toContain('07:30');
  });

  it('bloqueos y desbloqueos: 07:36:20, 07:51:20, 07:57:40 y 08:12:40; 380 s tras el desbloqueo', () => {
    const by = daemonFailures();
    const first = Math.min(...[...by.values()].flat());
    const { threshold, durationMin, resetMin } = policy();
    // los tres procesos siguen igual: un intento cada 40 s
    const attempts = Array.from({ length: 200 }, (_, k) => first + 40 * k);
    const ev = simulate(attempts, threshold, durationMin * 60, resetMin * 60, secs('08:12:59'));
    const times = ev.map((e) => `${e.kind} ${hms(e.at)}`);
    expect(times).toEqual(['lock 07:36:20', 'unlock 07:51:20', 'lock 07:57:40', 'unlock 08:12:40']);
    // el décimo fallo llega 9 intervalos después del primero
    expect(secs('07:36:20') - first).toBe((threshold - 1) * 40);
    // la tabla de f1t2 da esas horas
    const t = task('f1t2');
    if (t.kind !== 'table') throw new Error('f1t2 no es tabla');
    expect(t.rows.map((r) => r.answer.hora)).toEqual(['07:36:20', '07:51:20', '07:57:40', '08:12:40']);
    // las trampas de la explicación existen entre las opciones
    for (const trap of ['07:37:00', '07:35:40']) {
      expect(t.fields[0].options).toContain(trap);
      expect(t.explain).toContain(trap);
    }
    // 380 s del primer desbloqueo al segundo bloqueo
    const gap = secs('07:57:40') - secs('07:51:20');
    expect(gap).toBe(380);
    const n = task('f1t3');
    if (n.kind !== 'numeric') throw new Error('f1t3 no es numérica');
    expect(n.answer).toBe(gap);
    // 900 s no es múltiplo de 40: el primer intento tras el desbloqueo llega 20 s después
    expect((durationMin * 60) % 40).toBe(20);
    // al desbloquearse ya han pasado los 15 min del contador desde el último fallo contado
    expect(secs('07:51:20') - secs('07:36:20')).toBeGreaterThanOrEqual(resetMin * 60);
    // el carry de f1 y el modelo del parte repiten las cifras
    for (const h of ['07:36:20', '07:51:20', '07:57:40', '08:12:40', '380 s']) expect(phase('f1').carry).toContain(h);
    expect(written('f4t4').model).toContain('07:51:20');
    expect(written('f4t4').model).toContain('07:36:20');
    expect(written('f4t4').model).toContain('380 segundos');
  });

  it('el registro de DC1 cuadra con el cálculo y con el registro de NOM-APP', () => {
    const dc = codeOf('d-registro-dc1');
    const lock = [...dc.matchAll(/^(\d{2}:\d{2}:\d{2})\s+svc-nominas\s+bind con contraseña incorrecta \(fallo 10 de 10\) -> CUENTA BLOQUEADA/gm)].map((m) => m[1]);
    const unlock = [...dc.matchAll(/^(\d{2}:\d{2}:\d{2})\s+svc-nominas\s+\(fin de la duración del bloqueo/gm)].map((m) => m[1]);
    expect(lock).toEqual(['07:36:20', '07:57:40', '08:20:20']);
    expect(unlock).toEqual(['07:51:20', '08:12:40']);
    // el último bind correcto pone el contador a 0; el siguiente fallo es de nom-sync y el décimo, nueve intervalos después
    expect(dc).toContain('08:13:05  svc-nominas  bind correcto (contador a 0)');
    expect(dc).toContain('el último bind correcto de svc-nominas, a las 08:14:10');
    expect((secs('08:14:20') - secs('07:30:20')) % 120).toBe(0); // instante de nom-sync
    expect(secs('08:14:20') - secs('08:14:10')).toBeLessThanOrEqual(40);
    expect(secs('08:20:20') - secs('08:14:20')).toBe(9 * 40);
    // el tercer bloqueo dura hasta las 08:35:20: el desbloqueo manual de las 08:33 cae dentro
    expect(secs('08:20:20') + 15 * 60).toBe(secs('08:35:20'));
    expect(secs('08:33:00')).toBeLessThan(secs('08:35:20'));
    expect(phase('f2').carry).toContain('08:33');
    // cada «fallo 1 de 10» cae en un instante de intento del ritmo de 40 s
    const first = secs('07:30:20');
    const ones = [...dc.matchAll(/^(\d{2}:\d{2}:\d{2})\s+svc-nominas\s+bind con contraseña incorrecta \(fallo 1 de 10\)/gm)].map((m) => secs(m[1]));
    expect(ones.map(hms)).toEqual(['07:30:20', '07:51:40', '08:13:00', '08:14:20']);
    for (const t of ones) expect((t - first) % 40).toBe(0);
    // y los rechazos con la cuenta bloqueada también
    for (const m of dc.matchAll(/^(\d{2}:\d{2}:\d{2})\s+svc-nominas\s+bind rechazado: cuenta bloqueada/gm)) {
      const t = secs(m[1]);
      const inLock = (t > secs('07:36:20') && t < secs('07:51:20')) || (t > secs('07:57:40') && t < secs('08:12:40')) || (t > secs('08:20:20') && t < secs('08:35:20'));
      expect(inLock, m[1]).toBe(true);
    }
    // el inicio de sesión de las 08:01:12 de NOM-APP es el rechazo de DC1 a esa hora
    expect(codeOf('d-registro-app')).toContain('08:01:12  nom-web');
    expect(dc).toContain('08:01:12  svc-nominas  bind rechazado');
    // las llamadas y la consulta de la guardia caen con la cuenta bloqueada
    for (const h of ['08:01', '08:03', '08:06', '08:09']) {
      expect(allText('d-avisos')).toContain(`**${h}**`);
      expect(secs(`${h}:00`)).toBeGreaterThan(secs('07:57:40'));
      expect(secs(`${h}:59`)).toBeLessThan(secs('08:12:40'));
    }
    expect(doc('d-estado').title).toContain('08:08');
    // la llamada de las 08:14 cae en el hueco tras el desbloqueo
    expect(doc('d-avisos-2').title).toContain('08:14');
    expect(secs('08:14:00')).toBeLessThan(secs('08:12:40') + 380);
  });

  it('desbloquear sin parar los procesos: poco más de seis minutos', () => {
    const t = task('f2t2');
    if (t.kind !== 'choice') throw new Error('f2t2 no es de una opción');
    const right = t.options.find((o) => o.id === t.answer)!.text;
    expect(right).toContain('07:51:20');
    expect(right).toContain('07:57:40');
    expect(t.explain).toContain(`9 × 40 = ${9 * 40} s`);
    // como mucho 40 s hasta el primer fallo más 360: menos de siete minutos
    expect(40 + 9 * 40).toBeLessThan(7 * 60);
  });

  it('alcance del parte: de 08:00 a 08:34 y la contención después del aviso de la empresa', () => {
    const carry = phase('f2').carry!;
    for (const h of ['08:31', '08:33', '08:34']) expect(carry).toContain(h);
    expect(secs('08:31:00')).toBeGreaterThan(secs('08:24:00')); // reinicio tras la lista de la empresa
    expect(secs('08:33:00')).toBeGreaterThan(secs('08:31:00')); // desbloqueo tras el reinicio
    expect(doc('d-procesos').title).toContain('08:24');
    const model = written('f4t4').model;
    expect(model).toContain('08:31');
    expect(model).toContain('08:33');
    expect(model).toContain('de 08:00 a 08:34');
    expect(model).toContain('08:12:40');
    // la alerta de bloqueo habría llegado casi 25 minutos antes de la primera llamada
    expect(secs('08:01:00') - secs('07:36:20')).toBe(24 * 60 + 40);
    expect(task('f4t3').explain).toContain('casi veinticinco minutos');
  });

  it('el certificado y los servidores de la configuración propuesta salen del canon', () => {
    const t = task('f3t3');
    if (t.kind !== 'choice') throw new Error('f3t3 no es de una opción');
    const right = t.options.find((o) => o.id === t.answer)!.text;
    for (const x of ['dc1.ad.arcedo.example', 'dc2.ad.arcedo.example', '636', 'CA interna']) expect(right).toContain(x);
    expect(allText('d-plan-unidad')).toContain('LDAPS en el 636');
    expect(codeOf('d-config')).toContain('ldap://10.20.72.11:389');
  });

  it('forma: 4 fases, 100 puntos, rúbrica y longitud del modelo', () => {
    expect(s.phases.length).toBe(4);
    expect(tasks.reduce((n, t) => n + t.points, 0)).toBe(100);
    expect(s.minutes).toBe(60);
    expect(s.version).toBe(1);
    expect(s.sectionIds).toEqual(['op5']);
    const w = written('f4t4');
    expect(w.rubric.reduce((n, r) => n + r.points, 0)).toBe(w.points);
    const words = w.model.split(/\s+/).filter((x) => /[\p{L}\p{N}]/u.test(x)).length;
    expect(words).toBeGreaterThanOrEqual(150);
    expect(words).toBeLessThanOrEqual(w.words!);
    // ningún documento visible desde el principio da una hora de bloqueo o desbloqueo
    for (const d of s.dossier.filter((x) => x.unlockedBy === undefined)) {
      const txt = JSON.stringify(d);
      for (const h of ['07:36:20', '07:51:20', '07:57:40', '08:12:40']) expect(txt, `${d.id} ${h}`).not.toContain(h);
      expect(txt).not.toMatch(/\b380\b/);
    }
    // ni el contexto de f1
    for (const h of ['07:36:20', '07:51:20', '07:57:40', '08:12:40']) expect(phase('f1').context).not.toContain(h);
  });
});
