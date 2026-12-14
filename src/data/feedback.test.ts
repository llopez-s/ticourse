import { matches, updateMistake } from '../lib/notebook';
import { expect, it } from 'vitest';
import { TRACKS } from './tracks';

const reviewed = {
  gcti: 's3m5q1 s3m5q2 s3m5q3 s3m5q6 s3m5q7 s3m5q8 s3m5q9 s3m5q10 s1m3q8 s4m3q5 s4m4q6 s4m4q7 s4m4q8 s4m5q3 s1m6q1 s1m6q2 s1m6q3 s1m6q4 s1m6q5 s1m6q6 s1m6q7 s1m6q8 s1m6q9 s1m6q10 s1m6q11 s1m6q12 s1m2q2 s1m2q4 s1m2q6 s1m2q8 s1m2q9 s1m2q10 s1m4q8 s1m5q6 s1m5q7 s1m5q8 s1m5q9 s1m5q10 s1m5q11 s1m5q12 s3m1q2 s3m1q7 s3m1q8 s3m1q10 s5m3q1 s5m3q2 s5m3q3 s5m3q4 s5m3q5 s5m3q6 s5m3q8 s5m3q10 s5m4q1 s5m4q2 s5m4q3 s5m4q4 s5m4q5 s5m4q6 s5m4q7 s5m4q8 s5m4q9 s5m4q10 s4m4q1 s4m4q2 s4m4q3 s4m4q4 s4m4q5 s4m4q9 s4m4q10 s4m5q1 s4m5q2 s4m5q4 s4m5q5 s4m5q6 s4m5q7 s4m5q9 s4m5q10 s2m3q1 s2m3q3 s2m3q5 s2m3q6 s2m3q7 s2m3q8 s2m3q9 s2m4q1 s2m4q3 s2m4q4 s2m4q6 s2m4q8 s4m1q4 s4m1q5 s4m1q6 s4m2q4 s4m2q5 s4m2q6 s4m3q4 s4m3q6 s4m3q7 s4m3q8 s4m3q9 s4m3q10 s1m1q6 s1m1q7 s1m1q8 s1m1q9 s1m1q10 s1m1q11 s1m1q12 s3m1q3 s3m1q4 s3m1q5 s3m1q6 s3m1q9 s3m4q4 s3m4q6 s5m1q4 s5m1q5 s5m1q6 s5m1q7 s5m1q8 s5m1q9 s5m1q10 s5m2q2 s5m2q4 s5m2q5 s5m2q6 s5m5q4 s5m5q5 s5m5q6 s1m3q1 s1m3q2 s1m3q5 s1m3q6 s1m3q9 s1m4q6 s1m4q7 s1m4q9 s1m4q11 s1m4q12 s1m1q3 s1m1q5 s1m4q1 s1m4q3 s1m4q4 s1m5q1 s1m5q2 s1m5q3 s1m5q4 s1m5q5 s3m1q1 s3m4q1 s3m4q2 s4m1q1 s4m1q2 s4m1q3 s4m2q1 s4m2q2 s4m2q3 s4m3q1 s4m3q2 s4m3q3 s5m1q1 s5m1q2 s5m1q3 s5m2q1 s5m2q3 s5m5q1 s5m5q2 s5m5q3',
  opo: 'op3m3q8 op3m5q3 op3m5q4 op3m5q5 op3m5q6 op3m5q7 op3m5q8 op3m6q3 op5m1q3 op5m1q4 op5m1q5 op5m1q6 op5m1q7 op5m3q1 op5m3q3 op5m3q4 op5m3q5 op5m3q6 op5m3q7 op5m3q8 op4m1q5 op4m3q1 op4m3q2 op4m3q3 op4m3q4 op4m3q5 op4m3q6 op4m3q7 op4m3q8 op4m5q1 op4m5q2 op4m5q3 op4m5q4 op4m5q5 op4m5q6 op4m5q7 op4m5q8 op2m1q2 op2m1q4 op2m1q7 op2m1q8 op2m2q1 op2m2q2 op2m2q3 op2m2q4 op2m2q5 op2m2q6 op2m2q7 op2m2q8 op2m3q1 op2m3q2 op2m3q3 op2m3q4 op2m3q5 op2m3q6 op2m3q7 op2m3q8 op3m1q7 op3m1q8 op3m2q3 op3m2q4 op3m2q5 op3m2q6 op3m2q7 op3m3q6 op3m3q7 op3m6q1 op3m6q4 op3m6q5 op3m6q6 op3m6q7 op3m6q8 op6m3q1 op6m3q2 op6m3q3 op6m3q4 op6m3q5 op6m3q6 op6m3q7 op6m3q8 op6m4q3 op6m4q4 op6m4q5 op6m4q6 op6m4q7 op6m6q3 op6m6q4 op6m6q5 op6m6q6 op1m3q1 op1m3q2 op1m3q3 op1m3q4 op1m3q5 op1m3q6 op1m3q8 op1m4q1 op1m4q3 op1m4q4 op1m4q5 op1m4q6 op1m4q7 op1m4q8 op1m5q2 op1m5q3 op1m5q4 op1m5q5 op1m5q6 op1m5q7 op1m5q8 op6m7q1 op6m7q2 op6m7q3 op6m7q4 op6m7q5 op6m7q6 op6m7q7 op6m7q8 op6m1q3 op6m1q4 op6m1q5 op6m1q6 op6m1q7 op6m1q8 op6m6q7 op6m6q8 op5m2q1 op5m2q2 op5m2q3 op5m2q4 op5m2q5 op5m2q6 op5m2q7 op5m2q8 op5m4q2 op5m4q3 op5m4q4 op5m4q5 op5m4q6 op5m4q7 op5m4q8 op4m2q1 op4m2q3 op4m2q4 op4m2q6 op4m2q7 op4m2q8 op4m4q1 op4m4q2 op4m4q3 op4m4q4 op4m4q5 op4m4q6 op4m4q7 op4m4q8 op2m4q1 op2m4q2 op2m4q3 op2m4q4 op2m4q5 op2m4q6 op2m4q7 op2m4q8 op2m5q3 op2m5q4 op2m5q5 op2m5q6 op2m5q7 op2m5q8 op5m5q1 op5m5q2 op5m5q3 op5m5q4 op5m5q5 op5m5q6 op5m5q7 op5m5q8 op1m1q3 op1m1q4 op1m1q5 op1m1q6 op1m1q7 op1m1q8 op1m2q6 op1m2q7 op1m2q8 op2m1q1 op2m1q3 op2m1q5 op2m1q6 op3m1q3 op3m1q4 op3m1q5 op3m1q6 op3m3q3 op3m3q4 op3m3q5 op3m4q3 op3m4q4 op3m4q5 op3m4q6 op3m4q7 op3m4q8 op4m1q3 op4m1q4 op4m1q6 op4m1q7 op4m1q8 op4m2q2 op4m2q5 op5m1q1 op5m1q2 op5m4q1 op6m2q3 op6m2q4 op6m2q5 op6m2q6 op6m2q7 op6m2q8 op6m5q1 op6m5q2 op6m5q3 op6m5q4 op6m5q5 op6m5q6 op6m5q7 op6m5q8 op1m1q1 op1m2q1 op1m2q2 op1m2q3 op1m2q4 op1m2q5 op1m4q2 op1m5q1 op2m5q1 op2m5q2 op3m1q1 op3m1q2 op3m2q1 op3m2q2 op3m3q1 op3m3q2 op3m4q1 op3m4q2 op3m5q1 op3m5q2 op4m1q1 op4m1q2 op6m1q1 op6m1q2 op6m2q1 op6m2q2 op6m4q1 op6m4q2 op6m6q1 op6m6q2',
  secplus: 'sp2m2q2 sp2m3q1 sp2m3q4 sp2m3q8 sp2m6q1 sp2m6q2 sp2m6q8 sp2m7q6 sp2m8q1 sp2m2q6 sp2m4q5 sp2m4q7 sp2m5q2 sp2m5q3 sp2m5q5 sp2m5q6 sp2m5q7 sp2m6q5 sp4m6q1 sp4m6q2 sp4m6q5 sp4m7q1 sp4m7q3 sp4m7q4 sp4m7q6 sp4m7q7 sp4m8q9 sp4m1q1 sp4m1q3 sp4m1q4 sp4m1q6 sp4m1q7 sp4m5q3 sp4m5q5 sp4m5q6 sp4m5q8 sp4m6q3 sp4m6q4 sp4m2q6 sp4m2q7 sp3m5q2 sp3m5q3 sp3m5q4 sp3m5q6 sp3m5q7 sp4m2q1 sp4m2q2 sp4m2q3 sp2m1q1 sp2m1q2 sp2m1q3 sp2m1q4 sp2m1q5 sp2m1q6 sp2m1q7 sp2m3q5 sp2m3q6 sp2m8q3 sp2m8q5 sp2m8q8 sp3m3q1 sp3m3q2 sp3m3q3 sp3m3q4 sp3m3q5 sp3m3q6 sp3m3q7 sp4m1q2 sp4m1q5 sp4m2q4 sp4m2q5 sp3m2q1 sp3m2q2 sp3m2q3 sp3m2q4 sp3m2q5 sp3m2q6 sp3m2q7 sp3m4q1 sp3m4q2 sp3m4q3 sp3m4q4 sp3m4q5 sp3m4q6 sp3m4q7 sp3m4q8 sp4m10q1 sp4m10q2 sp4m10q3 sp4m10q4 sp4m10q5 sp4m10q6 sp4m10q7 sp4m10q8 sp4m11q1 sp4m11q2 sp4m11q3 sp4m11q4 sp4m11q5 sp4m11q6 sp4m11q7 sp4m11q8 sp3m1q2 sp3m1q3 sp3m1q4 sp3m1q5 sp3m1q6 sp3m1q7 sp4m9q1 sp4m9q2 sp4m9q3 sp4m9q4 sp4m9q5 sp4m9q6 sp4m9q7 sp4m8q1 sp4m8q2 sp4m8q3 sp4m8q4 sp4m8q5 sp4m8q6 sp4m8q7 sp4m8q8 sp1m6q7 sp3m6q1 sp3m6q2 sp3m6q3 sp3m6q4 sp3m6q5 sp3m6q6 sp3m6q7 sp3m6q8 sp3m7q1 sp3m7q2 sp3m7q3 sp3m7q4 sp3m7q5 sp3m7q6 sp3m7q7 sp3m7q8 sp4m3q1 sp4m3q2 sp4m3q3 sp4m3q4 sp4m3q5 sp4m3q6 sp4m3q7 sp1m6q3 sp1m6q4 sp1m6q5 sp1m7q1 sp1m7q2 sp1m7q3 sp1m7q4 sp1m7q5 sp1m7q6 sp1m7q7 sp1m7q8 sp5m6q5 sp5m6q6 sp5m6q7 sp5m7q1 sp5m7q2 sp5m7q8 sp5m8q5 sp5m8q6 sp5m8q7 sp1m6q1 sp1m6q2 sp5m2q1 sp5m2q2 sp5m2q3 sp5m2q4 sp5m2q5 sp5m2q6 sp5m2q7 sp5m6q1 sp5m6q2 sp5m6q3 sp5m6q4 sp1m1q1 sp3m1q1 sp1m1q2 sp1m1q3 sp1m1q4 sp1m1q5 sp1m1q6 sp1m1q7 sp1m2q1 sp1m2q2 sp1m2q3 sp1m2q4 sp1m2q5 sp1m2q6 sp1m2q7 sp1m3q1 sp1m3q2 sp1m3q3 sp1m3q4 sp1m3q5 sp1m3q6 sp1m5q1 sp1m5q2 sp1m5q3 sp1m5q4 sp1m5q5 sp1m5q6 sp1m5q7 sp1m5q8 sp5m1q1 sp5m1q2 sp5m1q3 sp5m1q4 sp5m1q5 sp5m1q6 sp5m1q7 sp5m3q1 sp5m3q2 sp5m3q3 sp5m3q4 sp5m3q5 sp5m3q6 sp5m3q7 sp5m3q8 sp5m4q1 sp5m4q2 sp5m4q3 sp5m4q4 sp5m4q5 sp5m4q6 sp5m4q7 sp5m4q8 sp5m5q1 sp5m5q2 sp5m5q3 sp5m5q4 sp5m5q5 sp5m5q7 sp5m8q1 sp5m8q2 sp5m8q3 sp5m8q4',
};

it.each(['gcti', 'opo', 'secplus'] as const)('keeps individual feedback for %s', track => {
  const bank = TRACKS[track].modules.flatMap(m => m.quiz);
  for (const id of reviewed[track].split(' ')) {
    const question = bank.find(q => q.id === id)!;
    const reasons = question.choiceExplanations!;
    expect(reasons, id).toHaveLength(question.choices.length);
    expect(new Set(reasons).size, id).toBe(reasons.length);
    for (const reason of reasons) {
      expect(reason.trim(), id).not.toBe('');
      expect(reason, id).not.toMatch(/does not meet the specific requirement|(?:opción|option) [A-D]\b/i);
    }
    if (id === 'op3m2q2') expect(reasons[question.answer]).toContain('TCP 853');
  }
});

it('keeps Spanish reviewed questions independent of display order', () => {
  for (const q of TRACKS.opo.modules.flatMap(m => m.quiz)) {
    if (q.choiceExplanations) expect(q.explain, q.id).not.toMatch(/(primera|segunda|tercera|cuarta|última) opción/i);
  }
});

it('keeps the distinction between reuse and destruction in the asset lifecycle quiz', () => {
  const bank = TRACKS.secplus.modules.flatMap(m => m.quiz);
  const item = bank.find(q => q.id === 'sp4m3q4')!;
  expect(item.explain).toContain('clear, purge and destroy under sanitization');
  expect(item.choiceExplanations![item.answer]).toContain('Destroy is also a sanitization method');
  expect(bank.find(q => q.id === 'sp4m3q3')!.explain).toContain('net difference');
});

it('distinguishes local and remote MAC learning and example values from policy requirements', () => {
  const bank = TRACKS.opo.modules.flatMap(m => m.quiz);
  const mac = bank.find(q => q.id === 'op2m5q6')!;
  expect(mac.explain).toContain('aprendizaje remoto');
  expect(mac.choiceExplanations![mac.answer]).toContain('anuncio BGP');
  const loss = bank.find(q => q.id === 'op2m4q6')!;
  expect(loss.explain).toContain('umbrales de ejemplo');
  expect(loss.choiceExplanations![loss.answer]).toContain('límites distintos');
});

it('keeps confidence optional on STIX relationships and distinguishes benefit from direction', () => {
  const bank = TRACKS.gcti.modules.flatMap(m => m.quiz);
  const link = bank.find(q => q.id === 's4m5q10')!;
  expect(link.explain).toContain('allows this field to be omitted');
  expect(link.choiceExplanations![link.answer]).toContain('confidence optional');
  expect(bank.find(q => q.id === 's4m5q1')!.explain).toContain('alone does not establish direction');
});

it('distinguishes a template from drift detection and a report from active enforcement', () => {
  const bank = TRACKS.secplus.modules.flatMap(m => m.quiz);
  const template = bank.find(q => q.id === 'sp3m1q3')!;
  expect(template.choiceExplanations![template.answer]).toContain('detecting drift');
  const control = bank.find(q => q.id === 'sp4m9q2')!;
  expect(control.explain).toContain('only detect and report');
  expect(control.choiceExplanations![2]).toContain('detective guardrail');
});

it('keeps recurrence and incomplete custody records distinct from proof of a cause or outcome', () => {
  const bank = TRACKS.secplus.modules.flatMap(m => m.quiz);
  expect(bank.find(q => q.id === 'sp4m10q3')!.explain).toContain('a new incident');
  const custody = bank.find(q => q.id === 'sp4m11q3')!;
  expect(custody.explain).toContain('depends on the other evidence');
  expect(custody.choiceExplanations![custody.answer]).toContain('establish authenticity');
});

it('distinguishes removal in HAProxy from recovery of an ALB instance', () => {
  const bank = TRACKS.opo.modules.flatMap(m => m.quiz);
  const removal = bank.find(q => q.id === 'op4m4q2')!;
  expect(removal.explain).toContain('2, 4 y 6');
  const recovery = bank.find(q => q.id === 'op4m4q3')!;
  expect(recovery.explain).toContain('instancia o IP');
  expect(recovery.choiceExplanations![recovery.answer]).toContain('dos minutos y medio');
});

it('distinguishes isolation from signing and sensing from enforcement', () => {
  const bank = TRACKS.secplus.modules.flatMap(m => m.quiz);
  const isolation = bank.find(q => q.id === 'sp3m2q5')!;
  expect(isolation.choiceExplanations![isolation.answer]).toContain('own operating system kernel');
  expect(isolation.choiceExplanations![3]).toContain('origin and integrity');
  const monitoring = bank.find(q => q.id === 'sp3m4q4')!;
  expect(monitoring.choiceExplanations![monitoring.answer]).toContain('receiving a copy');
  expect(monitoring.explain).toContain('installation planning');
});

it('distinguishes source permission, optional expiry and allegations from findings', () => {
  const bank = TRACKS.gcti.modules.flatMap(m => m.quiz);
  expect(bank.find(q => q.id === 's5m3q3')!.explain).toContain('explicit permission');
  expect(bank.find(q => q.id === 's5m3q8')!.explain).toContain('optional timestamp');
  const indictment = bank.find(q => q.id === 's5m4q9')!;
  expect(indictment.explain).toContain('formal accusation');
  expect(indictment.choiceExplanations![indictment.answer]).toContain('does not establish guilt');
});

it('keeps only the documented indictment wording correction compatible with old reviews', () => {
  const item = TRACKS.gcti.modules.flatMap(m => m.quiz).find(q => q.id === 's5m4q9')!;
  expect(item.answer).toBe(1);
  expect(item.choices[1]).toBe('Publish specific allegations that analysts can compare with their own assessments and name the people charged');
  const choices = [...item.choices];
  choices[1] = 'Publish judicially-vetted evidence that validates or corrects private clustering, name operators, and impose costs';
  const old = updateMistake(undefined, {...item,choices}, 2, 1, '2026-01-01')!;
  expect(old.signature).toBe(1726519192);
  expect(matches(old,item)).toBe(true);
  expect(updateMistake(old,item,3,2,'2026-01-01')).toMatchObject({misses:2,signature:old.signature});
  expect(matches(old,{...item,answer:0})).toBe(false);
  expect(matches(old,{...item,choices:[...item.choices].reverse()})).toBe(false);
  expect(matches(old,{...item,prompt:item.prompt+' changed'})).toBe(false);
});

it('distinguishes forest scope from domain scope and PTA recommendations from limits', () => {
  const bank = TRACKS.opo.modules.flatMap(m => m.quiz);
  const scope = bank.find(q => q.id === 'op5m2q1')!;
  expect(scope.explain).toContain('maestro de nombres de dominio');
  expect(scope.choiceExplanations![scope.answer]).toContain('esquema común');
  const agents = bank.find(q => q.id === 'op5m4q3')!;
  expect(agents.explain).toContain('recomienda un mínimo de tres');
  expect(agents.explain).toContain('Cuarenta es el límite');
});

it.each([
  ['op5m4q3', 0, 'Que en producción hacen falta al menos 3 agentes, hasta 40 por inquilino, y sus servidores son Tier 0'],
  ['op5m4q4', 3, 'Por HTTP POST o HTTP Artifact; Redirect no, porque la respuesta no cabe en la URL'],
] as const)('preserves previous mistakes for the reviewed wording of %s only', (id,answer,previous) => {
  const item = TRACKS.opo.modules.flatMap(m => m.quiz).find(q => q.id === id)!;
  expect(item.answer).toBe(answer);
  const choices = [...item.choices];
  choices[answer] = previous;
  const old = updateMistake(undefined, {...item,choices}, 1, 1, '2026-01-01')!;
  expect(matches(old,item)).toBe(true);
  expect(updateMistake(old,item,2,2,'2026-01-01')).toMatchObject({misses:2,signature:old.signature});
  expect(matches(old,{...item,answer:1})).toBe(false);
  expect(matches(old,{...item,choices:[...item.choices].reverse()})).toBe(false);
  expect(matches(old,{...item,prompt:item.prompt+' changed'})).toBe(false);
});

it('qualifies OT priorities and separates handset selection from ownership', () => {
  const bank = TRACKS.secplus.modules.flatMap(m => m.quiz);
  const ot = bank.find(q => q.id === 'sp3m3q2')!;
  expect(ot.explain).toContain('safe stop');
  expect(ot.choiceExplanations![ot.answer]).toContain('incorrect values');
  const phone = bank.find(q => q.id === 'sp4m2q4')!;
  expect(phone.explain).toContain('NIST SP 800-124 Rev. 2');
  expect(phone.choiceExplanations![2]).toContain('personal use unspecified');
  expect(phone.choiceExplanations![phone.answer]).toContain('selection rule');
});

it('keeps ENS exceptions and review periods distinct from the ordinary audit', () => {
  const bank = TRACKS.opo.modules.flatMap(m => m.quiz);
  const roles = bank.find(q => q.id === 'op6m1q7')!;
  expect(roles.explain).toContain('carencia justificada de recursos');
  expect(roles.explain).toContain('medidas compensatorias');
  expect(roles.choiceExplanations![roles.answer]).toContain('independencia');
  const review = bank.find(q => q.id === 'op6m6q8')!;
  expect(review.choiceExplanations![0]).toContain('auditoría ordinaria');
  expect(review.choiceExplanations![review.answer]).toContain('cada año');
});

it('separates hypotheses, intent and approved disposal from superficial signals', () => {
  const bank = TRACKS.secplus.modules.flatMap(m => m.quiz);
  const attribution = bank.find(q => q.id === 'sp2m1q1')!;
  expect(attribution.choiceExplanations![attribution.answer]).toContain('working hypothesis');
  expect(attribution.choiceExplanations![0]).toContain('wait for a return');
  const sharing = bank.find(q => q.id === 'sp2m3q6')!;
  expect(sharing.choiceExplanations![sharing.answer]).toContain('believing it to be true');
  const donation = bank.find(q => q.id === 'sp2m8q5')!;
  expect(donation.explain).toContain('intended reuse');
  expect(donation.choiceExplanations![donation.answer]).toContain('disposition history');
});

it.each([
  ['sp1m7q4', -58624328, ['OCSP with stapling', 'A periodically issued revocation list', 'Certificate pinning', 'Key escrow']],
  ['sp1m7q6', -753986897, ['OCSP stapling', 'Switching to a wildcard certificate', "Storing user private keys in the file server's TPM", 'Key escrow of the encryption private keys']],
  ['sp2m8q3', 1718978176, ['Filter inter-zone traffic', 'Sandbox execution', 'Enforce the approved baseline and correct drift', 'Retire a system']],
  ['sp4m2q5', -1332817145, ['Quarterly forensic imaging', 'MDM enrollment with a selectively wipeable work container', 'Desktop-only mail', 'Block corporate Wi-Fi']],
  ['sp4m9q6', 1644690296, ['Continuous integration with testing', 'User provisioning', 'Escalation', 'Security groups']],
] as const)('preserves the original answer and each prior mistake after balancing %s', (id, signature, original) => {
  const q = TRACKS.secplus.modules.flatMap(m => m.quiz).find(item => item.id === id)!;
  expect(q.choices[q.answer]).toBe(original[q.answer]);
  const lengths = q.choices.map(c => c.length);
  expect(Math.max(...lengths)).toBeLessThan(2 * Math.min(...lengths));
  for (const chosen of [-1, 0, 1, 2, 3]) {
    if (chosen === q.answer) continue;
    const old = updateMistake(undefined, {...q, choices: [...original]}, chosen, 1, '2026-01-01')!;
    expect(old.signature).toBe(signature);
    expect(matches(old,q)).toBe(true);
    expect(updateMistake(old,q,q.answer,2,'2026-01-01')).toMatchObject({chosen,signature});
    expect(matches(old,{...q,choices:[...q.choices].reverse()})).toBe(false);
    expect(matches(old,{...q,answer:(q.answer+1)%4})).toBe(false);
  }
});

it('distinguishes qualified signatures, time stamps and the identification notice period', () => {
  const bank = TRACKS.opo.modules.flatMap(m => m.quiz);
  const signature = bank.find(q => q.id === 'op6m7q2')!;
  expect(signature.choiceExplanations![3]).toContain('dispositivo cualificado');
  const stamp = bank.find(q => q.id === 'op6m7q7')!;
  expect(stamp.choiceExplanations![1]).toContain('origen');
  expect(stamp.choiceExplanations![stamp.answer]).toContain('íntegros');
  const notice = bank.find(q => q.id === 'op6m7q8')!;
  expect(notice.choiceExplanations![1]).toContain('informe vinculante');
  expect(notice.choiceExplanations![notice.answer]).toContain('dos meses');
});

it('keeps network admission, credential type and key setup distinct', () => {
  const bank = TRACKS.secplus.modules.flatMap(m => m.quiz);
  const port = bank.find(q => q.id === 'sp3m5q2')!;
  expect(port.choiceExplanations![port.answer]).toContain('controls access through the port');
  expect(port.choiceExplanations![1]).toContain('RADIUS server');
  const personal = bank.find(q => q.id === 'sp4m2q2')!;
  expect(personal.explain).toContain('four-way handshake still follows');
  expect(personal.choiceExplanations![personal.answer]).toContain('forward secrecy');
  const enterprise = bank.find(q => q.id === 'sp4m2q3')!;
  expect(enterprise.explain).toContain('Certificates are credentials');
  expect(enterprise.choiceExplanations![1]).toContain('inner password exchange');
});

it('separates entry validation from form feedback and cookie access from transport', () => {
  const bank = TRACKS.secplus.modules.find(m => m.id === 'sp4m2')!.quiz;
  const entry = bank.find(q => q.id === 'sp4m2q6')!;
  expect(entry.choiceExplanations![entry.answer]).toContain('business rules');
  const cookie = bank.find(q => q.id === 'sp4m2q7')!;
  expect(cookie.choiceExplanations![cookie.answer]).toContain('page scripts');
  expect(cookie.choiceExplanations![1]).toContain('transport');
  expect(cookie.choiceExplanations![2]).toContain('cross-site');
  expect(cookie.choiceExplanations![3]).toContain('hosts');
});

it('keeps the business decision distinct from collection, timing and source coverage', () => {
  const bank = TRACKS.gcti.modules.flatMap(m => m.quiz);
  const question = (id: string) => bank.find(q => q.id === id)!;
  const priority = question('s1m5q6');
  expect(priority.choiceExplanations![priority.answer]).toContain('owner of the decision');
  const existing = question('s1m5q7');
  expect(existing.choiceExplanations![existing.answer]).toContain('production');
  const timing = question('s1m4q8');
  expect(timing.choiceExplanations![3]).toContain('Relevance');
  const period = question('s1m5q11');
  expect(period.choiceExplanations![period.answer]).toContain('retained period');
  expect(period.choiceExplanations![1]).toContain('December');
  const overlap = question('s3m1q10');
  expect(overlap.choiceExplanations![overlap.answer]).toContain('independence');
  expect(overlap.choiceExplanations![0]).toContain('one original report');
  for (const id of ['s1m5','s3m1']) {
    const lesson = TRACKS.gcti.modules.find(m => m.id === id)!;
    expect(lesson.quiz.every(q => q.choiceExplanations?.length === q.choices.length)).toBe(true);
  }
});

it('separates technical severity, acceptable delay and the scope of risk transfer', () => {
  const bank = TRACKS.secplus.modules.flatMap(m => m.quiz);
  const reason = (id: string) => {
    const q = bank.find(q => q.id === id)!;
    return q.choiceExplanations![q.answer];
  };
  expect(reason('sp4m1q7')).toContain('timing budget');
  expect(reason('sp4m5q3')).toContain('Threat and Environmental');
  expect(reason('sp4m5q6')).toContain('before renewal');
  expect(reason('sp4m5q8')).toContain('covered costs');
  expect(reason('sp4m6q4')).toContain('Correlation');
});

it('explains forwarding, routing and Wi-Fi decisions with worked examples', () => {
  const bank = TRACKS.opo.modules.flatMap(m => m.quiz);
  const reason = (id: string) => {
    const q = bank.find(q => q.id === id)!;
    return q.choiceExplanations![q.answer];
  };
  expect(reason('op1m3q2')).toContain('P4 y P5');
  expect(reason('op1m3q8')).toContain('10 Gbit/s');
  expect(reason('op1m4q1')).toContain('128 direcciones');
  expect(reason('op1m4q5')).toContain('prioridad 5');
  expect(reason('op1m5q7')).toContain('3,5 W de margen');
  for (const id of ['op1m4', 'op1m5']) {
    const lesson = TRACKS.opo.modules.find(m => m.id === id)!;
    expect(lesson.quiz.every(q => q.choiceExplanations?.length === q.choices.length)).toBe(true);
  }
});

it('distinguishes category from traceability, corrective plans from completion and delegation from ownership', () => {
  const bank = TRACKS.opo.modules.flatMap(m => m.quiz);
  const question = (id: string) => bank.find(q => q.id === id)!;
  const reason = (id: string) => question(id).choiceExplanations![question(id).answer];
  expect(reason('op6m3q7')).toContain('R3 con R5');
  expect(reason('op6m3q8')).toContain('trazabilidad BAJO');
  expect(question('op6m4q3').explain).toContain('puede repercutir');
  expect(reason('op6m4q4')).toContain('un mes para presentar');
  expect(reason('op6m4q5')).toContain('delegue');
  expect(reason('op6m6q5')).toContain('delegar');
  for (const id of ['op6m3', 'op6m6']) {
    const lesson = TRACKS.opo.modules.find(m => m.id === id)!;
    expect(lesson.quiz.every(q => q.choiceExplanations?.length === q.choices.length)).toBe(true);
  }
});

it('explains DNS truncation, DHCP roles, syslog arithmetic and delivery limits', () => {
  const bank = TRACKS.opo.modules.flatMap(m => m.quiz);
  const question = (id: string) => bank.find(q => q.id === id)!;
  const reason = (id: string) => question(id).choiceExplanations![question(id).answer];
  expect(question('op3m1q8').explain).toContain('adicional prescindible');
  expect(question('op3m2q3').explain).toContain('caché');
  expect(reason('op3m2q7')).toContain('punto de delegación');
  expect(question('op3m3q6').explain).toContain('registro de IANA');
  expect(reason('op3m3q7')).toContain('recomienda usar el 546');
  expect(reason('op3m6q5')).toContain('134 − 128 = 6');
  expect(question('op3m6q6').explain).toContain('no garantiza');
  expect(reason('op3m6q7')).toContain('fiabilidad parcial');
  const lesson = TRACKS.opo.modules.find(m => m.id === 'op3m1')!;
  expect(lesson.quiz.every(q => q.choiceExplanations?.length === q.choices.length)).toBe(true);
});

it('covers every infrastructure question and separates assumptions from protocol requirements', () => {
  const lessons = TRACKS.opo.modules.filter(m => /^op2m/.test(m.id));
  const bank = lessons.flatMap(m => m.quiz);
  expect(bank).toHaveLength(40);
  expect(bank.every(q => q.choiceExplanations?.length === q.choices.length)).toBe(true);
  const question = (id: string) => bank.find(q => q.id === id)!;
  const reason = (id: string) => question(id).choiceExplanations![question(id).answer];
  expect(reason('op2m1q2')).toContain('valorar un núcleo');
  expect(question('op2m2q1').choiceExplanations![2]).toContain('incluso sin NAT');
  expect(reason('op2m2q7')).toContain('20 + 8 + 37 = 65');
  expect(question('op2m2q7').choiceExplanations![2]).toContain('carga útil TCP');
  expect(reason('op2m3q2')).toContain('2 + 3 × 2');
  expect(reason('op2m3q6')).toContain('Desde BAJO');
});

it('covers every availability question and separates voting, affinity and application state', () => {
  const bank = TRACKS.opo.modules.filter(m => /^op4m/.test(m.id)).flatMap(m => m.quiz);
  expect(bank).toHaveLength(40);
  expect(bank.every(q => q.choiceExplanations?.length === q.choices.length)).toBe(true);
  const question = (id: string) => bank.find(q => q.id === id)!;
  const reason = (id: string) => question(id).choiceExplanations![question(id).answer];
  expect(reason('op4m1q5')).toContain('testigo siga accesible');
  expect(question('op4m3q1').choiceExplanations![1]).toContain('ECH');
  expect(reason('op4m3q7')).toContain('almacén compartido');
  expect(reason('op4m5q2')).toContain('sustituye a la RFC 8446');
  expect(reason('op4m5q4')).toContain('no_application_protocol');
  expect(reason('op4m5q6')).toContain('Entre los métodos del supuesto');
  expect(reason('op4m5q8')).toContain('estado de transporte');
});

it('separates LDAP outcomes, ticket validity and the scope of Windows defaults', () => {
  const bank = TRACKS.opo.modules.filter(m => /^op5m/.test(m.id)).flatMap(m => m.quiz);
  const question = (id: string) => bank.find(q => q.id === id)!;
  const reason = (id: string) => question(id).choiceExplanations![question(id).answer];
  expect(reason('op5m1q4')).toContain('hexadecimal 2A');
  expect(reason('op5m1q5')).toContain('autorización sigue siendo anónima');
  expect(question('op5m1q6').choiceExplanations![1]).toContain('termina la sesión');
  expect(reason('op5m3q3')).toContain('ventana de renovación de siete días');
  expect(reason('op5m3q4')).toContain('SHOULD NOT');
  expect(reason('op5m3q5')).toContain('política local');
  expect(reason('op5m3q6')).toContain('When supported');
  expect(reason('op5m3q8')).toContain('cuenta de servicio');
});

it('distinguishes evidence, configuration and enforcement in Security Operations', () => {
  const bank = TRACKS.secplus.modules.flatMap(m => m.quiz);
  const question = (id: string) => bank.find(q => q.id === id)!;
  const reason = (id: string) => question(id).choiceExplanations![question(id).answer];
  expect(reason('sp4m6q1')).toContain('byte counters');
  expect(reason('sp4m6q2')).toContain('ciphertext');
  expect(reason('sp4m6q5')).toContain('common formats');
  expect(question('sp4m7q1').explain).toContain('One aligned pass');
  expect(reason('sp4m7q1')).toContain('without guaranteeing rejection');
  expect(reason('sp4m7q3')).toContain('unknown status');
  expect(question('sp4m7q4').explain).toContain('time window');
  expect(reason('sp4m7q6')).toContain('permissive mode');
  expect(reason('sp4m7q7')).toContain('internal boundary');
  expect(reason('sp4m8q9')).toContain('TGT with an authenticator');
});

it('bounds negative findings by the actual retention windows and visibility of each source', () => {
  const bank = TRACKS.gcti.modules.find(m => m.id === 's1m6')!.quiz;
  const question = (n: number) => bank.find(q => q.id === 's1m6q' + n)!;
  const july = Date.UTC(2026, 6, 2);
  const day = 86400000;
  for (const days of [90,30]) {
    const date = new Date(july - days * day).toLocaleDateString('en-GB', {day:'numeric', month:'long', timeZone:'UTC'});
    expect(question(4).explain).toContain(date);
  }
  expect(question(4).choiceExplanations![3]).toContain((july - Date.UTC(2026,1,27))/day + ' days');
  expect(question(5).explain).toContain('long-lived connection');
  expect(question(9).choiceExplanations![3]).toContain('share one uid');
  expect(question(10).explain).toContain('occurrence from ingestion');
  expect(question(11).explain).toContain('original 4688');
  expect(question(12).explain).toContain('when safe');
});

it('distinguishes proxy discovery, authentication, and network assignment', () => {
  const bank = TRACKS.opo.modules.flatMap(m => m.quiz);
  const item = (id: string) => bank.find(q => q.id === id)!;
  const reason = (id: string) => item(id).choiceExplanations![item(id).answer];
  expect(item('op3m3q8').choiceExplanations![1]).toContain('misma respuesta');
  expect(item('op3m5q3').explain).toContain('Proxy-Authenticate');
  expect(item('op3m5q4').choiceExplanations![0]).toContain('ndl-aas');
  expect(reason('op3m5q5')).toContain('política de red');
  expect(item('op3m5q6').choiceExplanations![2]).toContain('224–254');
  expect(item('op3m5q7').explain).toContain('RFC 2866');
  expect(reason('op3m5q8')).toContain('cadena de texto');
  expect(reason('op3m6q3')).toContain('192 bits');
});

it('preserves the reviewed SNMPv3 prompt only with the original options and key', () => {
  const q = TRACKS.opo.modules.flatMap(m=>m.quiz).find(item=>item.id==='op3m6q3')!;
  expect(q.answer).toBe(2);
  const prior = updateMistake(undefined,{...q,prompt:'El Consorcio exige SNMPv3 con autenticación y cifrado usando algoritmos de RFC vigentes. ¿Qué configuración cumple?'},1,1,'2026-01-01')!;
  expect(prior.signature).toBe(333594);
  expect(matches(prior,q)).toBe(true);
  expect(matches(prior,{...q,answer:1})).toBe(false);
  expect(matches(prior,{...q,choices:[...q.choices].reverse()})).toBe(false);
  expect(matches(prior,{...q,prompt:q.prompt+' cambio'})).toBe(false);
});

it('distinguishes supplier roles, delivered products and platform responsibility', () => {
  const bank = TRACKS.secplus.modules.flatMap(m => m.quiz);
  const question = (id: string) => bank.find(q => q.id === id)!;
  const reason = (id: string) => question(id).choiceExplanations![question(id).answer];
  expect(reason('sp2m2q6')).toContain('upstream vendor');
  expect(reason('sp2m4q5')).toContain('remaining service period');
  expect(question('sp2m4q7').explain).toContain('integrity since signing');
  expect(reason('sp2m5q2')).toContain('provider duties');
  expect(question('sp2m5q3').choiceExplanations![3]).toContain('cannot prove');
  expect(reason('sp2m5q5')).toContain('error handling policy');
  expect(reason('sp2m5q6')).toContain('reassessment');
  expect(reason('sp2m5q7')).toContain('versioned dependency list');
  expect(reason('sp2m6q5')).toContain('approved corporate baseline');
});

it('distinguishes evidence for reassessment from sufficient evidence to merge', () => {
  const questions = TRACKS.gcti.modules.flatMap(m => m.quiz);
  const item = (id: string) => questions.find(q => q.id === id)!;
  const reason = (id: string) => item(id).choiceExplanations![item(id).answer];
  expect(reason('s1m3q8')).toContain('separately from the hypothesis');
  expect(item('s4m3q5').objectiveIds).toEqual(['GCTI-1']);
  for (const id of ['s4m4q6', 's4m4q7', 's4m4q8']) expect(item(id).objectiveIds).toEqual(['GCTI-2']);
  expect(item('s4m5q3').objectiveIds).toEqual(['GCTI-1', 'GCTI-2']);
  expect(item('s4m3q5').explain).toContain('reasonable chance to observe');
  expect(reason('s4m4q6')).toContain('independent observations');
  expect(reason('s4m4q7')).toContain('before merging');
  expect(item('s4m4q8').explain).toContain('hypothetical');
  expect(reason('s4m5q3')).toContain('unwarranted confidence');
});

it('distinguishes evidence from inference in fraud and incident questions', () => {
  const bank = TRACKS.secplus.modules.flatMap(m => m.quiz);
  const question = (id: string) => bank.find(q => q.id === id)!;
  const reason = (id: string) => question(id).choiceExplanations![question(id).answer];
  expect(reason('sp2m2q2')).toContain('text message');
  expect(question('sp2m3q1').explain).toContain('contact already on file');
  expect(reason('sp2m3q4')).toContain('social norm');
  expect(reason('sp2m3q8')).toContain('only recipient');
  expect(question('sp2m6q1').explain).toContain('as a claim');
  expect(question('sp2m6q2').explain).toContain('without permission');
  expect(reason('sp2m6q8')).toContain('mining pool');
  expect(reason('sp2m7q6')).toContain('difference in inputs');
  expect(question('sp2m8q1').explain).toContain('enforced policy');
});

it('keeps observations, interpretation and exchange distinct in STIX and TAXII', () => {
  const mod = TRACKS.gcti.modules.find(m => m.id === 's3m5')!;
  const item = (id: string) => mod.quiz.find(q => q.id === id)!;
  const reason = (id: string) => item(id).choiceExplanations![item(id).answer];
  expect(reason('s3m5q1')).toContain('actor is unknown');
  expect(reason('s3m5q2')).toContain('direction');
  expect(reason('s3m5q3')).toContain('identical bytes');
  expect(item('s3m5q6').explain).toContain('future version');
  expect(item('s3m5q7').explain).toContain('without valid_until or confidence');
  expect(reason('s3m5q8')).toContain('separate local assessment');
  expect(reason('s3m5q9')).toContain('both originals');
  expect(reason('s3m5q10')).toContain('assessed association');
});

it('uses STIX identifiers, millisecond timestamps and the OASIS TLP 2.0 reference in the lesson example', () => {
  const mod = TRACKS.gcti.modules.find(m => m.id === 's3m5')!;
  const block = mod.blocks[7];
  if (block.t !== 'code') throw new Error('Missing STIX example');
  const obj = JSON.parse(block.text);
  const uuid = '[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$';
  expect(obj.id).toMatch(new RegExp('^indicator--'+uuid));
  expect(obj.created_by_ref).toMatch(new RegExp('^identity--'+uuid));
  expect(obj.object_marking_refs).toEqual(['marking-definition--939a9414-2ddd-4d32-a0cd-375ea402b003']);
  for (const date of [obj.created, obj.modified]) expect(new Date(date).toISOString()).toBe(date);
  expect(Date.parse(obj.modified)).toBeGreaterThanOrEqual(Date.parse(obj.created));
  expect(Date.parse(obj.valid_until)).toBeGreaterThan(Date.parse(obj.valid_from));
  expect(Date.parse(obj.valid_until)).toBeLessThan(Date.parse('2026-07-02'));
});
