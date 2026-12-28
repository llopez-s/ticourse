import type { TrackMeta } from '../tracks';
import type { Module } from '../../lib/types';
import { DISTRICTS, MISSIONS, SYLLABUS } from './curriculum';
import { FLASHCARDS, GLOSSARY } from '../study-aids/actic';

// Public, searchable lesson outlines only. The exercise engines and the three
// exam pools have separate lazy entry points. Never import them from here.
export const ACTIC_MODULES: Module[] = MISSIONS.map((m) => ({
  id: m.id,
  sectionId: m.sectionId,
  title: m.title,
  minutes: m.minutes,
  objectives: m.aims.map((a) => a.title),
  blocks: [
    { t: 'p', md: m.goal },
    ...m.aims.flatMap<Module['blocks'][number]>((a) => [
      { t: 'h', text: a.code + ' · ' + a.title },
      { t: 'list', items: a.outcomes.map((o) => o.action) },
    ]),
    { t: 'callout', kind: 'example', title: 'Cas autònom', md: m.transfer },
    {
      t: 'links',
      title: 'Fonts',
      items: [{ label: 'Currículum formatiu de l’ACTIC', href: SYLLABUS + '#page=' + m.aims[0].page }],
    },
  ],
  quiz: [],
}));

export const ACTIC_TRACK: TrackMeta = {
  id: 'actic',
  name: 'ACTIC 3',
  icon: '🏛️',
  disclaimer: 'Preparació independent i no oficial. L’acreditació correspon a la Generalitat de Catalunya.',
  tagline: 'ACTIC avançat en català · 5 districtes, 19 missions i fins a 60 hores segons la diagnosi.',
  domains: DISTRICTS.map((d) => d.domain),
  domainWeights: Object.fromEntries(DISTRICTS.map((d) => [d.domain, 0.2])),
  sections: DISTRICTS.map((d) => ({
    id: d.id,
    track: 'actic',
    num: d.num,
    title: d.name,
    short: ['Biblioteca', 'Entitats', 'Fabricació', 'Ciutadania', 'Suport'][d.num - 1],
    subtitle: d.domain,
    domain: d.domain,
    icon: d.icon,
    boss: { codename: d.challenge, adversary: d.name, flavor: d.brief, dossier: 'Repte superat · ' + d.challenge },
  })),
  modules: ACTIC_MODULES,
  placement: [],
  labs: [],
  supuestos: [],
  flashcards: FLASHCARDS,
  glossary: GLOSSARY,
  ranks: [
    { lvl: 1, name: 'Aprenent', icon: '🌱' },
    { lvl: 3, name: 'Exploració', icon: '🧭' },
    { lvl: 5, name: 'Col·laboració', icon: '🤝' },
    { lvl: 8, name: 'Coordinació', icon: '🗺️' },
    { lvl: 11, name: 'Mentoria', icon: '🏅' },
  ],
  exam: {
    name: 'Simulacres de l’ACTIC avançat',
    realFormat: '60 activitats de cinc àrees en 100 minuts.',
    passPct: 70,
    full: { n: 60, minutes: 100 },
    sprint: { n: 0, minutes: 0 },
  },
  campaign: {
    title: 'La ciutat connectada',
    intro: 'Ajuda cinc equips a obrir els serveis digitals d’Alertópolis.',
  },
};
