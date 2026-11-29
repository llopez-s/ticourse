import { describe, expect, it } from 'vitest';
import { OP5_CLASSIFY_DATA, OP5_LABS, OP5_ORDER_DATA } from './labs-op5';

// Se leen del propio archivo del bloque: el cableado en opo/labs.ts y tracks.ts lo comprueban
// labChallenge.test.ts y opo.test.ts.

/** Todos los textos de un lab, para las reglas de siglas. */
function allText(): string[] {
  const out: string[] = [];
  for (const l of OP5_LABS) out.push(l.title, l.brief);
  for (const o of Object.values(OP5_ORDER_DATA)) {
    out.push(o.prompt);
    for (const s of o.steps) out.push(s.text, s.detail);
  }
  for (const c of Object.values(OP5_CLASSIFY_DATA)) {
    for (const cat of c.categories) out.push(cat.label);
    for (const i of c.items) out.push(i.text, i.why);
  }
  return out;
}

describe('pista Redes y ENS · laboratorios del bloque 5', () => {
  it('block 5 labs exist and are well formed', () => {
    expect(OP5_LABS.map((l) => l.id)).toEqual(['opl5a', 'opl5b', 'opl5c']);
    for (const l of OP5_LABS) {
      expect(l.sectionId, l.id).toBe('op5');
      expect(l.brief.length, l.id).toBeGreaterThan(80);
      expect(l.minutes, l.id).toBeGreaterThan(0);
      expect(l.xp, l.id).toBeGreaterThan(0);
    }
    expect(OP5_LABS.find((l) => l.id === 'opl5a')?.kind).toBe('order');
    expect(Object.keys(OP5_ORDER_DATA)).toEqual(OP5_LABS.filter((l) => l.kind === 'order').map((l) => l.id));
    expect(Object.keys(OP5_CLASSIFY_DATA)).toEqual(OP5_LABS.filter((l) => l.kind === 'classify').map((l) => l.id));

    for (const id of ['opl5b', 'opl5c']) {
      expect(OP5_LABS.find((l) => l.id === id)?.kind, id).toBe('classify');
      expect(OP5_LABS.find((l) => l.id === id)?.brief, id).toMatch(/≥80 %/);
      const lab = OP5_CLASSIFY_DATA[id];
      expect(lab, id).toBeDefined();
      expect(lab.passPct, id).toBe(80);
      expect(lab.items, id).toHaveLength(12);
      const cats = new Set(lab.categories.map((c) => c.id));
      expect(cats.size, id).toBe(lab.categories.length);
      for (const item of lab.items) expect(cats.has(item.answer), item.text).toBe(true);
      for (const c of lab.categories) {
        expect(lab.items.filter((i) => i.answer === c.id), `${id} ${c.label}`).toHaveLength(12 / lab.categories.length);
      }
      for (const item of lab.items) expect(item.why.length, item.text).toBeGreaterThan(40);
      expect(new Set(lab.items.map((i) => i.text)).size, id).toBe(12);
    }

    const order = OP5_ORDER_DATA.opl5a;
    expect(order.steps).toHaveLength(8);
    for (const s of order.steps) expect(s.detail.length, s.text).toBeGreaterThan(80);
    expect(new Set(order.steps.map((s) => s.text)).size).toBe(8);
  });

  it('opl5a walks Kerberos from the rejected AS-REQ to the AP-REP, citing RFC 4120 at every step', () => {
    const { prompt, steps } = OP5_ORDER_DATA.opl5a;
    expect(prompt).toMatch(/ad\.arcedo\.example/);
    expect(prompt).toMatch(/10\.20\.72\.11/);
    expect(prompt).toMatch(/Supuesto/);

    const texts = steps.map((s) => s.text);
    const idx = (re: RegExp) => texts.findIndex((t) => re.test(t));
    expect(idx(/AS-REQ sin preautenticación/)).toBe(0);
    expect(idx(/KDC_ERR_PREAUTH_REQUIRED/)).toBe(1);
    expect(idx(/AS-REQ con PA-ENC-TIMESTAMP/)).toBe(2);
    expect(idx(/AS-REP/)).toBe(3);
    expect(idx(/TGS-REQ/)).toBe(4);
    expect(idx(/TGS-REP/)).toBe(5);
    expect(idx(/AP-REQ/)).toBe(6);
    expect(idx(/AP-REP/)).toBe(7);

    // Cada paso cita la RFC 4120 y lleva su tipo de mensaje (§7.5.7).
    for (const s of steps) expect(s.detail, s.text).toMatch(/RFC 4120/);
    const types = [/tipo de mensaje 10/, /tipo 30/, /padata de tipo 2/, /tipo 11/, /tipo 12/, /tipo 13/, /tipo 14/, /tipo 15/];
    types.forEach((re, i) => expect(steps[i].detail, texts[i]).toMatch(re));
    expect(steps[1].detail).toMatch(/código 25/);
    expect(steps[0].detail).toMatch(/\b88\b/);

    // Lo de Windows va rotulado: krbtgt, vidas de los tickets, SPN y PAC.
    for (const s of steps.filter((x) => /KRBTGT|10 horas|600 minutos|SPN|PAC/.test(x.detail))) {
      expect(s.detail, s.text).toMatch(/valor del fabricante: Microsoft/);
    }
    expect(steps[7].detail).toMatch(/PAC de Kerberos \(Privilege Attribute Certificate\)/);
    // La RC4 retirada y la recomendación de la RFC frente al valor de Microsoft.
    expect(steps[2].detail).toMatch(/RFC 8429/);
    expect(steps[3].detail).toMatch(/§8\.2/);

    // Ningún texto delata su posición.
    for (const t of texts) expect(t, t).not.toMatch(/\b(primer[oa]?|segund[oa]|últim[oa]|luego|después|antes|finalmente)\b/i);
  });

  it('opl5b classifies by who decides, with NIST sources and no MAC acronym', () => {
    const lab = OP5_CLASSIFY_DATA.opl5b;
    expect(lab.categories.map((c) => c.id)).toEqual(['dac', 'obligatorio', 'rbac', 'abac']);
    expect(lab.categories.find((c) => c.id === 'obligatorio')?.label).toBe('Control de acceso obligatorio');
    for (const item of lab.items) {
      expect(item.text, item.text).not.toMatch(/\b(DAC|RBAC|ABAC|rol(es)?|discrecional|obligatorio|atributos?)\b/i);
      expect(item.why, item.text).toMatch(/NIST|CSRC/);
    }
    // ABAC reutiliza PDP/PEP con el sentido de op2.
    expect(lab.items.filter((i) => i.answer === 'abac').map((i) => i.why).join(' ')).toMatch(/PDP.*PEP|PEP.*PDP/);
    // NIST escribe SSOD; las siglas SSD/DSD (INCITS 359, no leída) no se usan.
    expect(lab.items.map((i) => i.why).join(' ')).toMatch(/SSOD/);
    expect(lab.items.map((i) => i.why).join(' ')).not.toMatch(/\bSSD\b|\bDSD\b/);
  });

  it('opl5c keeps the Consorcio to canon §7f/§7c and the cloud as a supuesto', () => {
    const lab = OP5_CLASSIFY_DATA.opl5c;
    expect(lab.categories.map((c) => c.id)).toEqual(['ldap', 'kerberos', 'saml', 'oidc', 'scim', 'radius']);
    for (const item of lab.items) {
      expect(item.text, item.text).not.toMatch(/LDAP|Kerberos|SAML|OIDC|OpenID|OAuth|SCIM|RADIUS|802\.1X/i);
    }
    // Todo lo de la nube es supuesto: el Consorcio no tiene inquilino ni aplicaciones en la nube.
    for (const item of lab.items.filter((i) => ['saml', 'oidc', 'scim'].includes(i.answer))) {
      expect(item.text, item.text).toMatch(/^Supuesto:/);
    }
    // Los hechos del Consorcio salen del canon.
    expect(lab.items.find((i) => /NOM-APP/.test(i.text))?.answer).toBe('ldap');
    expect(lab.items.find((i) => /svc-nominas/.test(i.text))?.why).toMatch(/canon §7f/);
    for (const item of lab.items.filter((i) => i.answer === 'radius')) {
      expect(item.why, item.text).toMatch(/10\.20\.72\.60|canon §7c/);
      expect(item.why, item.text).toMatch(/RFC 2865/);
    }
    // Lo que es de Microsoft va rotulado.
    for (const item of lab.items.filter((i) => /Microsoft|Entra|NTLM|Active Directory/.test(i.why))) {
      expect(item.why, item.text).toMatch(/valor del fabricante: Microsoft/);
    }
  });

  it('acronyms that clash stay out: no bare AS, no MAC model, no conditional access in acronyms', () => {
    for (const t of allText()) {
      // AS de Kerberos solo dentro de AS-REQ/AS-REP (y KRB_AS_*); el resto, «servicio de autenticación».
      expect(t, t).not.toMatch(/\bAS\b(?!-RE[QP])/);
      expect(t, t).not.toMatch(/\bMAC\b/);
      expect(t, t).not.toMatch(/(?<!MS-)\bPAC\b(?! de Kerberos)/);
      expect(t, t).not.toMatch(/\bCA\b/);
      expect(t, t).not.toMatch(/examen|tipo examen/i);
    }
  });
});
