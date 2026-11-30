import { describe, expect, it } from 'vitest';
import { TRACKS } from '../../tracks';
import { SY0701_ACRONYMS } from '../../secplus-acronyms';
import { OBJECTIVE_PRACTICE } from '../../security/objective-practice';
import { FOUNDATIONS } from '../../security/foundations';
import { ACRONYM_CARDS, ACRONYM_EXPANSIONS, ACRONYM_GLOSSARY } from '.';

/**
 * Lista oficial de siglas del SY0-701 (apéndice de los Exam Objectives v5.0). Cada sentido de cada
 * sigla necesita (a) una entrada de glosario Security+ cuyo término contenga la sigla y cuyo término o
 * definición contenga su desarrollo, y (b) al menos una aparición fuera del glosario: lección,
 * checkpoint, quiz, tarjeta, lab o práctica.
 */

/** Grafías equivalentes de la misma sigla en el contenido. */
const SPELLINGS: Record<string, string[]> = {
  IPSec: ['IPSec', 'IPsec'],
  OAUTH: ['OAUTH', 'OAuth'],
  'SE Linux': ['SE Linux', 'SELinux'],
  MSCHAP: ['MSCHAP', 'MS-CHAP'],
  'PCI DSS': ['PCI DSS', 'PCI-DSS'],
  IoC: ['IoC', 'IOC'],
};
const spellings = (acr: string) => SPELLINGS[acr] ?? [acr];
const escape = (s: string) => s.replace(/[.*+?^${}()|[\]\\&/]/g, '\\$&');
const token = (acr: string) =>
  new RegExp(`(^|[^A-Za-z0-9])(${spellings(acr).map(escape).join('|')})s?([^A-Za-z0-9]|$)`);
const squash = (s: string) => s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g, '');

const secplus = TRACKS.secplus;
const glossary = secplus.glossary.filter((g) => g.sectionId !== 'sp7');

/** Texto de enseñanza y práctica fuera del glosario (sp7 = SY0-801, queda fuera). */
const teaching = JSON.stringify([
  secplus.modules.filter((m) => !m.sectionId.startsWith('sp7')),
  secplus.flashcards.filter((c) => c.sectionId !== 'sp7'),
  secplus.labs,
  OBJECTIVE_PRACTICE,
  FOUNDATIONS,
]);

describe('SY0-701 official acronym list', () => {
  it('pins the 321 acronyms of the official list (plus OWASP)', () => {
    const official = SY0701_ACRONYMS.filter((a) => !a.extra);
    expect(new Set(official.map((a) => a.acr)).size).toBe(321);
    expect(SY0701_ACRONYMS.filter((a) => a.extra).map((a) => a.acr)).toEqual(['OWASP']);
  });

  it('every sense has a glossary entry naming the acronym and spelling it out', () => {
    const missing = SY0701_ACRONYMS.filter(({ acr, expansion }) => {
      const re = token(acr);
      return !glossary.some((g) => re.test(g.term) && squash(`${g.term} ${g.def}`).includes(squash(expansion)));
    }).map((a) => `${a.acr} (${a.expansion})`);
    expect(missing.join(' · ')).toBe('');
  });

  it('every acronym also appears outside the glossary', () => {
    const missing = [...new Set(SY0701_ACRONYMS.map((a) => a.acr))].filter((acr) => !token(acr).test(teaching));
    expect(missing.join(' · ')).toBe('');
  });

  it('acronym additions only append optional checks, valid cards and Security+ 701 sections', () => {
    for (const [id, extra] of Object.entries(ACRONYM_EXPANSIONS)) {
      expect(id, id).toMatch(/^sp[1-5]m\d+$/);
      expect(secplus.modules.some((m) => m.id === id), id).toBe(true);
      expect(extra.blocks.length, id).toBeGreaterThan(0);
      for (const b of extra.blocks) {
        if (b.t !== 'check') continue;
        expect(b.q.optional, id).toBe(true);
        expect(b.q.choices, id).toHaveLength(4);
        expect(new Set(b.q.choices).size, id).toBe(4);
        expect(b.q.explain!.length, id).toBeGreaterThan(60);
      }
    }
    for (const c of ACRONYM_CARDS) {
      expect(c.id).toMatch(/^fcpa[1-5]\d\d$/);
      expect(c.sectionId).toBe(`sp${c.id[4]}`);
    }
    for (const g of ACRONYM_GLOSSARY) expect(g.sectionId).toMatch(/^sp[1-5]$/);
  });
});
