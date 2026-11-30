import { describe, expect, it } from 'vitest';
import { ALL_MODULES, contentSections, sampleExam, trackOf } from '../course';
import { CLASSIFY_DATA, ORDER_DATA } from '../labs';
import { TRACKS, TRACK_IDS } from '../tracks';
import { loadSupuesto } from '../supuestos/index';

const opo = TRACKS.opo;
const others = [TRACKS.gcti, TRACKS.secplus];

describe('pista Redes y ENS', () => {
  it('is registered as a third track with its own disclaimer', () => {
    expect(TRACK_IDS).toEqual(['gcti', 'secplus', 'opo']);
    expect(opo.disclaimer).toMatch(/no oficial/i);
    expect(opo.disclaimer).toMatch(/No afiliado/);
    expect(opo.icon).not.toBe('◆');
    expect(Object.values(opo.domainWeights).reduce((a, b) => a + b, 0)).toBeCloseTo(1);
  });

  it('has six domains in syllabus order with equal weights', () => {
    expect(opo.domains).toEqual(['Redes de comunicaciones', 'Infraestructuras de comunicaciones',
      'Servicios de red', 'Balanceo y alta disponibilidad', 'Identidad corporativa', 'ENS y normativa']);
    for (const d of opo.domains) expect(opo.domainWeights[d], d).toBeCloseTo(1 / 6);
  });

  it('keeps its ids in its own families, apart from GCTI and Security+', () => {
    for (const s of opo.sections) expect(s.id).toMatch(/^op\d+$/);
    for (const m of opo.modules) {
      expect(m.id).toMatch(/^op\d+m\d+$/);
      m.quiz.forEach((q, i) => expect(q.id).toBe(`${m.id}q${i + 1}`));
    }
    for (const c of opo.flashcards) expect(c.id).toMatch(/^fco\d{3}$/);
    for (const l of opo.labs) expect(l.id).toMatch(/^opl\d[a-z]$/);

    const taken = new Set(
      others.flatMap((t) => [
        ...t.sections.map((s) => s.id),
        ...t.modules.flatMap((m) => [m.id, ...m.quiz.map((q) => q.id)]),
        ...t.flashcards.map((c) => c.id),
        ...t.labs.map((l) => l.id),
      ]),
    );
    const mine = [
      ...opo.sections.map((s) => s.id),
      ...opo.modules.flatMap((m) => [m.id, ...m.quiz.map((q) => q.id)]),
      ...opo.flashcards.map((c) => c.id),
      ...opo.labs.map((l) => l.id),
    ];
    expect(new Set(mine).size).toBe(mine.length);
    for (const id of mine) expect(taken.has(id), id).toBe(false);
  });

  it('does not leak into the other tracks', () => {
    const domains = new Set<string>(opo.domains);
    for (const t of others) {
      for (const m of t.modules) {
        expect(m.sectionId.startsWith('op'), m.id).toBe(false);
        for (const q of m.quiz) expect(domains.has(q.domain), q.id).toBe(false);
      }
      for (const g of t.glossary) expect(g.ca, g.term).toBeUndefined();
    }
    for (const s of opo.sections) expect(trackOf(s.id)).toBe('opo');
  });

  it('block 2 (infraestructuras de comunicaciones) lessons follow the shape', () => {
    const mods = ALL_MODULES.filter((m) => m.sectionId === 'op2');
    expect(mods.map((m) => m.id)).toEqual(['op2m1', 'op2m2', 'op2m3', 'op2m4', 'op2m5']);
    for (const m of mods) {
      expect(m.objectives.length, m.id).toBeGreaterThanOrEqual(4);
      expect(m.blocks.filter((b) => b.t === 'check').length, m.id).toBeGreaterThanOrEqual(4);
      expect(m.blocks.filter((b) => b.t === 'table').length, m.id).toBeGreaterThanOrEqual(2);
      expect(m.quiz.length, m.id).toBe(8);
      for (const q of m.quiz) {
        expect(q.domain, q.id).toBe('Infraestructuras de comunicaciones');
        expect(q.choices, q.id).toHaveLength(4);
      }
      expect(new Set(m.quiz.map((q) => q.answer)).size, m.id).toBeGreaterThanOrEqual(3);
    }
    const order = opo.sections.map((s) => s.id);
    expect(order.indexOf('op2')).toBeGreaterThan(order.indexOf('op1'));
    expect(order.indexOf('op2')).toBeLessThan(order.indexOf('op3'));
    const cards = opo.flashcards.filter((c) => c.sectionId === 'op2');
    expect(cards).toHaveLength(30);
    expect(cards.map((c) => c.id)).toEqual(Array.from({ length: 30 }, (_, i) => `fco${201 + i}`));
    expect(opo.glossary.filter((g) => g.sectionId === 'op2')).toHaveLength(65);
  });

  it('block 3 (servicios de red) lessons follow the shape', () => {
    const mods = ALL_MODULES.filter((m) => m.sectionId === 'op3');
    expect(mods.map((m) => m.id)).toEqual(['op3m1', 'op3m2', 'op3m3', 'op3m4', 'op3m5', 'op3m6']);
    for (const m of mods) {
      expect(m.objectives.length, m.id).toBeGreaterThanOrEqual(4);
      expect(m.blocks.filter((b) => b.t === 'check').length, m.id).toBeGreaterThanOrEqual(4);
      expect(m.blocks.filter((b) => b.t === 'table').length, m.id).toBeGreaterThanOrEqual(2);
      expect(m.quiz.length, m.id).toBe(8);
      for (const q of m.quiz) {
        expect(q.domain, q.id).toBe('Servicios de red');
        expect(q.choices, q.id).toHaveLength(4);
      }
      expect(new Set(m.quiz.map((q) => q.answer)).size, m.id).toBeGreaterThanOrEqual(3);
    }
    const order = opo.sections.map((s) => s.id);
    expect(order.indexOf('op3')).toBeGreaterThan(order.indexOf('op1'));
    expect(order.indexOf('op3')).toBeLessThan(order.indexOf('op6'));
    const cards = opo.flashcards.filter((c) => c.sectionId === 'op3');
    expect(cards).toHaveLength(36);
    expect(cards.map((c) => c.id)).toEqual(Array.from({ length: 36 }, (_, i) => `fco${301 + i}`));
    expect(opo.glossary.filter((g) => g.sectionId === 'op3')).toHaveLength(80);
  });

  it('block 4 (balanceo y alta disponibilidad) lessons follow the shape', () => {
    const mods = ALL_MODULES.filter((m) => m.sectionId === 'op4');
    expect(mods.map((m) => m.id)).toEqual(['op4m1', 'op4m2', 'op4m3', 'op4m4', 'op4m5']);
    for (const m of mods) {
      expect(m.objectives.length, m.id).toBeGreaterThanOrEqual(4);
      expect(m.blocks.filter((b) => b.t === 'check').length, m.id).toBeGreaterThanOrEqual(4);
      expect(m.blocks.filter((b) => b.t === 'table').length, m.id).toBeGreaterThanOrEqual(2);
      expect(m.quiz.length, m.id).toBe(8);
      for (const q of m.quiz) {
        expect(q.domain, q.id).toBe('Balanceo y alta disponibilidad');
        expect(q.choices, q.id).toHaveLength(4);
      }
      expect(new Set(m.quiz.map((q) => q.answer)).size, m.id).toBeGreaterThanOrEqual(3);
    }
    const order = opo.sections.map((s) => s.id);
    expect(order.indexOf('op4')).toBeGreaterThan(order.indexOf('op3'));
    expect(order.indexOf('op4')).toBeLessThan(order.indexOf('op6'));
    const cards = opo.flashcards.filter((c) => c.sectionId === 'op4');
    expect(cards).toHaveLength(30);
    expect(cards.map((c) => c.id)).toEqual(Array.from({ length: 30 }, (_, i) => `fco${401 + i}`));
    expect(opo.glossary.filter((g) => g.sectionId === 'op4')).toHaveLength(59);
  });

  it('block 5 (identidad corporativa) lessons follow the shape', () => {
    const mods = ALL_MODULES.filter((m) => m.sectionId === 'op5');
    expect(mods.map((m) => m.id)).toEqual(['op5m1', 'op5m2', 'op5m3', 'op5m4', 'op5m5']);
    for (const m of mods) {
      expect(m.objectives.length, m.id).toBeGreaterThanOrEqual(4);
      expect(m.blocks.filter((b) => b.t === 'check').length, m.id).toBeGreaterThanOrEqual(4);
      expect(m.blocks.filter((b) => b.t === 'table').length, m.id).toBeGreaterThanOrEqual(2);
      expect(m.quiz.length, m.id).toBe(8);
      for (const q of m.quiz) {
        expect(q.domain, q.id).toBe('Identidad corporativa');
        expect(q.choices, q.id).toHaveLength(4);
      }
      expect(new Set(m.quiz.map((q) => q.answer)).size, m.id).toBeGreaterThanOrEqual(3);
    }
    const order = opo.sections.map((s) => s.id);
    expect(order.indexOf('op5')).toBeGreaterThan(order.indexOf('op4'));
    expect(order.indexOf('op5')).toBeLessThan(order.indexOf('op6'));
    const cards = opo.flashcards.filter((c) => c.sectionId === 'op5');
    expect(cards).toHaveLength(32);
    expect(cards.map((c) => c.id)).toEqual(Array.from({ length: 32 }, (_, i) => `fco${501 + i}`));
    expect(opo.glossary.filter((g) => g.sectionId === 'op5')).toHaveLength(82);
  });

  it('block 6 (ENS y normativa) lessons follow the shape', () => {
    const mods = ALL_MODULES.filter((m) => m.sectionId === 'op6');
    expect(mods.map((m) => m.id)).toEqual(['op6m1', 'op6m2', 'op6m3', 'op6m4', 'op6m5', 'op6m6', 'op6m7']);
    for (const m of mods) {
      expect(m.objectives.length, m.id).toBeGreaterThanOrEqual(4);
      expect(m.blocks.filter((b) => b.t === 'check').length, m.id).toBeGreaterThanOrEqual(4);
      const tables = m.blocks.filter((b) => b.t === 'table');
      expect(tables.length, m.id).toBeGreaterThanOrEqual(2);
      expect(tables.some((b) => b.t === 'table' && /art[íi]culo/i.test(b.headers[0])), m.id).toBe(true);
      expect(m.quiz.length, m.id).toBe(8);
      for (const q of m.quiz) {
        expect(q.domain, q.id).toBe('ENS y normativa');
        expect(q.choices, q.id).toHaveLength(4);
      }
      expect(new Set(m.quiz.map((q) => q.answer)).size, m.id).toBeGreaterThanOrEqual(3);
      expect(m.quiz.filter((q) => /art[íi]culo|anexo/i.test(q.prompt)).length, m.id).toBeGreaterThanOrEqual(2);
    }
    expect(opo.flashcards.filter((c) => c.sectionId === 'op6')).toHaveLength(51);
    expect(opo.glossary.filter((g) => g.sectionId === 'op6')).toHaveLength(109);
  });

  it('block 1 (redes) is complete', () => {
    const mods = ALL_MODULES.filter((m) => m.sectionId === 'op1');
    expect(mods.map((m) => m.id)).toEqual(['op1m1', 'op1m2', 'op1m3', 'op1m4', 'op1m5']);
    for (const m of mods) {
      expect(m.objectives.length, m.id).toBeGreaterThanOrEqual(4);
      expect(m.blocks.filter((b) => b.t === 'check').length, m.id).toBeGreaterThanOrEqual(4);
      expect(m.blocks.filter((b) => b.t === 'table').length, m.id).toBeGreaterThanOrEqual(2);
      expect(m.quiz.length, m.id).toBe(8);
      for (const q of m.quiz) expect(q.domain, q.id).toBe('Redes de comunicaciones');
      // the correct answer must not sit in the same position every time
      expect(new Set(m.quiz.map((q) => q.answer)).size, m.id).toBeGreaterThanOrEqual(3);
    }
    expect(opo.flashcards.filter((c) => c.sectionId === 'op1').length).toBeGreaterThanOrEqual(30);
    expect(opo.glossary.filter((g) => g.sectionId === 'op1').length).toBeGreaterThanOrEqual(40);
    expect(opo.labs.filter((l) => l.sectionId === 'op1').map((l) => l.id)).toEqual(['opl1a', 'opl1b']);
  });

  it('every content section can run a boss and a mock exam', () => {
    for (const sec of contentSections('opo')) {
      const qs = ALL_MODULES.filter((m) => m.sectionId === sec.id).flatMap((m) => m.quiz);
      expect(qs.length, sec.id).toBeGreaterThanOrEqual(12);
    }
    const exam = sampleExam('opo', opo.exam.sprint.n, 'seed');
    expect(exam).toHaveLength(opo.exam.sprint.n);
    expect(new Set(exam.map((q) => q.id)).size).toBe(exam.length);
  });

  it('labs carry a guide, and the subnet lab is arithmetically sound', () => {
    for (const l of opo.labs) {
      expect(l.objectives?.length, l.id).toBeGreaterThan(0);
      expect(l.prerequisites?.every((p) => opo.modules.some((m) => m.id === p)), l.id).toBe(true);
    }
    expect(ORDER_DATA.opl1b.steps).toHaveLength(8);

    // Each category label names its subnet (a.b.c.d/nn) and each item its host
    // address: recompute where every address belongs instead of trusting the data.
    const toInt = (ip: string) => ip.split('.').reduce((acc, o) => acc * 256 + Number(o), 0);
    const cidr = /(\d+\.\d+\.\d+\.\d+)\/(\d+)/;
    const ipv4 = /\d+\.\d+\.\d+\.\d+/;
    const lab = CLASSIFY_DATA.opl1a;
    const nets = lab.categories.map((c) => {
      const m = cidr.exec(c.label);
      expect(m, c.label).not.toBeNull();
      const size = 2 ** (32 - Number(m![2]));
      const base = toInt(m![1]);
      expect(base % size, c.label).toBe(0);
      return { id: c.id, base, last: base + size - 1 };
    });
    for (const a of nets) {
      for (const b of nets) {
        if (a.id !== b.id) expect(a.last < b.base || b.last < a.base, `${a.id}/${b.id}`).toBe(true);
      }
    }
    expect(lab.items).toHaveLength(12);
    for (const item of lab.items) {
      const m = ipv4.exec(item.text);
      expect(m, item.text).not.toBeNull();
      const ip = toInt(m![0]);
      const home = nets.filter((n) => ip > n.base && ip < n.last);
      expect(home.map((n) => n.id), item.text).toEqual([item.answer]);
    }
  });

  // Only terms confirmed in a source (TERMCAT, or the Catalan Wikipedia) carry `ca`;
  // an acronym with no settled Catalan form goes without rather than with a guess.
  it('glossary gives the Catalan term where one is confirmed, never an empty one', () => {
    const withCa = opo.glossary.filter((g) => g.ca !== undefined);
    expect(withCa.length).toBeGreaterThanOrEqual(40);
    for (const g of withCa) expect(g.ca!.trim().length, g.term).toBeGreaterThan(0);
  });
});

describe('Redes y ENS: la longitud no delata la respuesta', () => {
  // Choices are shuffled on screen, but length still gave the answer away: the
  // key was the longest option in 169 of 256 quiz questions (2026-11-30 audit).
  // Same criterion as «GCTI answer-length cues» in content.test.ts.
  type Item = { id: string; choices: string[]; answer: number };
  const quiz: Item[] = opo.modules.flatMap((m) => m.quiz);
  const checks: Item[] = opo.modules.flatMap((m) =>
    m.blocks.flatMap((b, i) =>
      b.t === 'check' && !b.q.optional
        ? [{ id: `${m.id}#${i}`, choices: b.q.choices, answer: b.q.answer }]
        : [],
    ),
  );
  const measure = (items: Item[]) => {
    let longest = 0;
    let shortest = 0;
    const standOut: string[] = [];
    for (const q of items) {
      const len = q.choices.map((c) => c.length);
      const key = len[q.answer];
      const others = len.filter((_, i) => i !== q.answer);
      if (key > Math.max(...others)) longest++;
      if (key < Math.min(...others)) shortest++;
      if (key >= 1.3 * Math.max(...others) || key <= 0.6 * Math.min(...others)) standOut.push(q.id);
    }
    return { longest, shortest, standOut, n: items.length };
  };

  const bank: Item[] = opo.examBank ?? [];
  for (const [name, items] of [
    ['quiz', quiz],
    ['checkpoints', checks],
    ['banco del simulacro', bank],
  ] as const) {
    it(`${name}: the key is not usually the longest or the shortest option`, () => {
      const r = measure(items);
      // Chance level with four options is 25 %.
      expect(r.longest / r.n, `${name} longest`).toBeLessThanOrEqual(0.35);
      expect(r.shortest / r.n, `${name} shortest`).toBeLessThanOrEqual(0.35);
    });

    it(`${name}: the key never stands out by length`, () => {
      expect(measure(items).standOut).toEqual([]);
    });
  }
});

describe('supuestos de la pista Redes y ENS', () => {
  const blockSupuestos = opo.supuestos.filter((m) => !m.integrator);

  it('has at least one block supuesto', () => {
    expect(blockSupuestos.length).toBeGreaterThan(0);
  });

  it.each(blockSupuestos.map((m) => [m.id]))('%s has the shape of a full block case', async (id) => {
    const s = (await loadSupuesto(id))!;
    expect(s.phases.length).toBeGreaterThanOrEqual(4);
    expect(s.phases.length).toBeLessThanOrEqual(6);
    const tasks = s.phases.flatMap((p) => p.tasks);
    expect(tasks.length).toBeGreaterThanOrEqual(12);
    expect(tasks.some((t) => t.kind === 'written')).toBe(true);
    expect(tasks.some((t) => t.kind === 'cite')).toBe(true);
    expect(s.dossier.some((d) => d.unlockedBy !== undefined)).toBe(true);
    const total = tasks.reduce((n, t) => n + t.points, 0);
    expect(total).toBeGreaterThanOrEqual(90);
    expect(total).toBeLessThanOrEqual(110);
    // every phase but the last tells the next one the right premise
    s.phases.slice(0, -1).forEach((p) => expect(p.carry?.trim(), p.id).toBeTruthy());
    for (const t of tasks) {
      expect(t.refs.length, t.id).toBeGreaterThan(0);
      // the result page's "Para repasar" lists only lesson links
      expect(t.refs.some((r) => r.href?.startsWith('/learn/')), t.id).toBe(true);
      expect(t.explain.trim().length, t.id).toBeGreaterThan(0);
    }
  });

  it.each(blockSupuestos.map((m) => [m.id]))('%s only cites documents already visible in that phase', async (id) => {
    const s = (await loadSupuesto(id))!;
    const phaseIndex = new Map(s.phases.map((p, i) => [p.id, i]));
    s.phases.forEach((p, i) => {
      for (const t of p.tasks) {
        if (t.kind !== 'cite') continue;
        for (const docId of t.answerSets.flat()) {
          const d = s.dossier.find((x) => x.id === docId)!;
          // unlockedBy names the phase whose submission reveals the document
          const shownFrom = d.unlockedBy === undefined ? 0 : phaseIndex.get(d.unlockedBy)! + 1;
          expect(shownFrom, `${t.id} -> ${docId}`).toBeLessThanOrEqual(i);
        }
      }
    });
  });

  it.each(blockSupuestos.map((m) => [m.id]))('%s lists order items out of their correct order', async (id) => {
    const s = (await loadSupuesto(id))!;
    for (const t of s.phases.flatMap((p) => p.tasks)) {
      if (t.kind !== 'order') continue;
      expect(t.items.map((x) => x.id), t.id).not.toEqual(t.answer);
    }
  });

  it('op1s1: the VLSM plan is aligned, consistent and without overlaps', async () => {
    const s = (await loadSupuesto('op1s1'))!;
    const t = s.phases.flatMap((p) => p.tasks).find((x) => x.id === 'f1t2');
    expect(t?.kind).toBe('table');
    if (t?.kind !== 'table') return;
    const toInt = (ip: string) => ip.split('.').reduce((acc, o) => acc * 256 + Number(o), 0);
    const block = { base: toInt('10.20.11.0'), last: toInt('10.20.11.255') };
    const nets = t.rows.map((r) => {
      const base = toInt(r.answer.red);
      const size = 2 ** (32 - Number(r.answer.prefijo.replace('/', '')));
      expect(base % size, r.id).toBe(0);
      expect(toInt(r.answer.difusion), r.id).toBe(base + size - 1);
      expect(base >= block.base && base + size - 1 <= block.last, r.id).toBe(true);
      return { id: r.id, base, last: base + size - 1 };
    });
    for (const a of nets) for (const b of nets) {
      if (a.id !== b.id) expect(a.last < b.base || b.last < a.base, `${a.id}/${b.id}`).toBe(true);
    }
  });
});

describe('Redes y ENS: banco reservado del simulacro', () => {
  const bank = opo.examBank ?? [];
  const quizIds = new Set(opo.modules.flatMap((m) => m.quiz.map((q) => q.id)));
  const prompts = new Set(opo.modules.flatMap((m) => m.quiz.map((q) => q.prompt)));

  it('has well-formed questions that never appear in a lesson quiz', () => {
    expect(bank.length).toBeGreaterThan(0);
    expect(new Set(bank.map((q) => q.id)).size).toBe(bank.length);
    for (const q of bank) {
      expect(q.id, q.id).toMatch(/^opx\dq\d+$/);
      expect(quizIds.has(q.id), q.id).toBe(false);
      expect(prompts.has(q.prompt), q.id).toBe(false);
      expect(q.choices, q.id).toHaveLength(4);
      expect(q.answer, q.id).toBeGreaterThanOrEqual(0);
      expect(q.answer, q.id).toBeLessThan(4);
      expect(opo.domains, q.id).toContain(q.domain);
      expect(q.explain.length, q.id).toBeGreaterThan(40);
    }
  });

  it('is drawn before the lesson quizzes in the mock', () => {
    const ids = new Set(bank.map((q) => q.id));
    const perDomain = bank.filter((q) => q.domain === 'ENS y normativa').length;
    // A full mock asks more questions of each domain than the bank holds.
    const qs = sampleExam('opo', 40, 'bank').filter((q) => q.domain === 'ENS y normativa');
    expect(qs.filter((q) => ids.has(q.id))).toHaveLength(Math.min(perDomain, qs.length));
  });
});
