import type {
  Domain,
  Flashcard,
  GlossaryEntry,
  Module,
  PlacementBlock,
  Question,
  SectionMeta,
  TrackId,
} from '../lib/types';
import { RANKS, type Rank } from '../lib/xp';
import { GCTI_LABS, type LabMeta } from './labs';
import { FLASHCARDS as GCTI_FLASHCARDS } from './flashcards';
import { GLOSSARY as GCTI_GLOSSARY } from './glossary';
import { GCTI_SECTIONS } from './course-gcti';
import { S1_MODULES } from './s1';
import { S2_MODULES } from './s2';
import { S3_MODULES } from './s3';
import { S4_MODULES } from './s4';
import { S5_MODULES } from './s5';
import { S6_MODULES } from './s6';
import { GCTI_PLACEMENT } from './placement-gcti';
import { GCTI_BANK } from './gcti-bank';
import {
  SP_DOMAIN_WEIGHTS,
  SP_DOMAINS,
  SP_RANKS,
  SP_SECTIONS,
} from './secplus/sections';
import { SP1_MODULES } from './secplus/sp1';
import { SP2_MODULES } from './secplus/sp2';
import { SP3_MODULES } from './secplus/sp3';
import { SP4_MODULES } from './secplus/sp4';
import { SP5_MODULES } from './secplus/sp5';
import { SP6_MODULES } from './secplus/sp6';
import { SP7_MODULES } from './secplus/sp7';
import { SP7_FLASHCARDS, SP7_GLOSSARY } from './secplus/sp7-cards';
import { SP_FLASHCARDS } from './secplus/flashcards';
import { SP_GLOSSARY } from './secplus/glossary';
import { SP_LABS } from './secplus/labs';
import { SP_PLACEMENT } from './secplus/placement';
import { OP_DOMAIN_WEIGHTS, OP_DOMAINS, OP_RANKS, OP_SECTIONS } from './opo/sections';
import { OP1_MODULES } from './opo/op1';
import { OP2_MODULES } from './opo/op2';
import { OP5_MODULES } from './opo/op5';
import { OP5_FLASHCARDS, OP5_GLOSSARY } from './opo/op5-cards';
import { OP3_MODULES } from './opo/op3';
import { OP4_MODULES } from './opo/op4';
import { OP6_MODULES } from './opo/op6';
import { OP1_FLASHCARDS, OP1_GLOSSARY } from './opo/op1-cards';
import { OP2_FLASHCARDS, OP2_GLOSSARY } from './opo/op2-cards';
import { OP3_FLASHCARDS, OP3_GLOSSARY } from './opo/op3-cards';
import { OP4_FLASHCARDS, OP4_GLOSSARY } from './opo/op4-cards';
import { OP6_FLASHCARDS, OP6_GLOSSARY } from './opo/op6-cards';
import { OP_LABS } from './opo/labs';
import { OPO_BANK } from './opo/bank';
import type { SupuestoMeta } from '../lib/supuesto';
import { OP_SUPUESTOS } from './opo/supuestos/meta';
import { withPracticalExpansion } from './practical';
import { PRACTICAL_CARDS, PRACTICAL_GLOSSARY } from './practical/study-aids';
import { withTrainingReview } from './security/training-review';
import { withProducedVideos } from './security/produced-video-blocks';
import { ACRONYM_CARDS, ACRONYM_GLOSSARY, withAcronymExpansion } from './secplus/acronyms';

export type { TrackId };

/** Everything a study track owns. Pages read the active track from the store. */
export interface TrackMeta {
  id: TrackId;
  name: string;
  icon: string;
  tagline: string;
  disclaimer: string;
  domains: Domain[];
  domainWeights: Record<string, number>;
  sections: SectionMeta[];
  modules: Module[];
  placement: PlacementBlock[];
  flashcards: Flashcard[];
  glossary: GlossaryEntry[];
  labs: LabMeta[];
  ranks: Rank[];
  exam: {
    name: string;
    realFormat: string;
    passPct: number;
    /**
     * Points lost per wrong answer, as a fraction of a right one (1/3 = each
     * wrong answer takes away a third). Blank answers never score or lose.
     * Absent = no penalty, and the mock offers no «leave blank» button.
     */
    penalty?: number;
    sprint: { n: number; minutes: number };
    full: { n: number; minutes: number };
  };
  /**
   * Questions reserved for the mock: they never appear in a lesson quiz, so a
   * learner who did every lesson still meets unseen questions. `sampleExam`
   * draws from here first and tops up each domain from the lesson quizzes.
   */
  examBank?: Question[];
  campaign: { title: string; intro: string };
  /** Metadatos de los supuestos prácticos; los datos se cargan bajo demanda. */
  supuestos: SupuestoMeta[];
}

const GCTI_DOMAINS: Domain[] = [
  'Requirements',
  'Intrusion Analysis',
  'Collection',
  'Analysis',
  'Dissemination',
];

/** GCTI s1–s6 modules before the practical expansions (for base word counts). */
export const GCTI_BASE_MODULES: Module[] = [
  ...S1_MODULES,
  ...S2_MODULES,
  ...S3_MODULES,
  ...S4_MODULES,
  ...S5_MODULES,
  ...S6_MODULES,
];

export const TRACKS: Record<TrackId, TrackMeta> = {
  gcti: {
    id: 'gcti',
    name: 'CTI · GCTI',
    icon: '🎓',
    tagline:
      'Preparación FOR578 · GCTI — teoría, labs y examen en un solo sitio.',
    disclaimer:
      'Material de estudio no oficial creado para preparar los temas de FOR578/GCTI. No afiliado a SANS ni GIAC.',
    domains: GCTI_DOMAINS,
    domainWeights: Object.fromEntries(GCTI_DOMAINS.map((d) => [d, 0.2])),
    sections: GCTI_SECTIONS,
    modules: GCTI_BASE_MODULES.map(withPracticalExpansion),
    placement: GCTI_PLACEMENT,
    // The placement questions and the GCTI bank are written apart from the
    // lesson quizzes, so they are the reserved questions for the mock.
    examBank: [...GCTI_PLACEMENT.flatMap((b) => b.questions), ...GCTI_BANK],
    flashcards: [...GCTI_FLASHCARDS, ...PRACTICAL_CARDS.gcti],
    glossary: [...GCTI_GLOSSARY, ...PRACTICAL_GLOSSARY.gcti],
    labs: GCTI_LABS,
    ranks: RANKS,
    exam: {
      name: 'Simulacro GCTI',
      realFormat:
        'Preguntas muestreadas de los 5 dominios del curso, cronometradas y sin feedback inmediato — como el examen real: 82 preguntas en 3 horas, open-book (cifras de giac.org, consultadas el 30 de noviembre de 2026).',
      passPct: 75,
      sprint: { n: 25, minutes: 30 },
      full: { n: 82, minutes: 180 },
    },
    campaign: {
      title: 'Operación VELVET CICADA',
      intro:
        'Eres la primera analista CTI de Meridian Dynamics. Completa las 5 misiones (labs) y derrota a los 5 bosses para desenmascarar al grupo.',
    },
    supuestos: [],
  },
  secplus: {
    id: 'secplus',
    name: 'Security+',
    icon: '🛡️',
    tagline:
      'Preparación CompTIA Security+ (SY0-701) — los 5 dominios, labs y simulacros, más una sección opcional con las novedades del SY0-801.',
    disclaimer:
      'Material de estudio no oficial e independiente para preparar los objetivos públicos del SY0-701, con una sección opcional sobre las novedades del SY0-801 (objetivos publicados antes del lanzamiento, sujetos a cambios). No afiliado a CompTIA. CompTIA y Security+ son marcas de CompTIA, Inc.',
    domains: SP_DOMAINS,
    domainWeights: SP_DOMAIN_WEIGHTS,
    sections: SP_SECTIONS,
    modules: [
      ...SP1_MODULES,
      ...SP2_MODULES,
      ...SP3_MODULES,
      ...SP4_MODULES,
      ...SP5_MODULES,
      ...SP6_MODULES,
      ...SP7_MODULES,
    ].map(withPracticalExpansion).map(withTrainingReview).map(withProducedVideos).map(withAcronymExpansion),
    placement: SP_PLACEMENT,
    flashcards: [...SP_FLASHCARDS, ...PRACTICAL_CARDS.secplus, ...ACRONYM_CARDS, ...SP7_FLASHCARDS],
    glossary: [...SP_GLOSSARY, ...PRACTICAL_GLOSSARY.secplus, ...ACRONYM_GLOSSARY, ...SP7_GLOSSARY],
    labs: SP_LABS,
    ranks: SP_RANKS,
    exam: {
      name: 'Simulacro Security+',
      realFormat:
        'Preguntas muestreadas con los pesos oficiales por dominio, cronometradas y sin feedback hasta el final — como el examen real (hasta 90 preguntas, 90 min, corte 750/900, closed-book).',
      passPct: 85,
      sprint: { n: 30, minutes: 30 },
      full: { n: 90, minutes: 90 },
    },
    campaign: {
      title: 'Operación GLASS HARBOR',
      intro:
        'Eres la primera analista de seguridad de la Autoridad Portuaria de Halden. Completa las 5 misiones (labs) y derrota a los 5 bosses para descubrir quién está detrás de GLASS HARBOR.',
    },
    supuestos: [],
  },
  opo: {
    id: 'opo',
    name: 'Redes y ENS',
    icon: '🌐',
    tagline:
      'Redes, infraestructuras, servicios de red, alta disponibilidad, identidad y Esquema Nacional de Seguridad para temarios TIC de la administración pública.',
    disclaimer:
      'Material de estudio no oficial e independiente, elaborado a partir de estándares públicos (RFC, IEEE) y normativa publicada. No afiliado a ninguna administración pública ni a ningún tribunal de selección; no sustituye al temario ni a las bases de ninguna convocatoria.',
    domains: OP_DOMAINS,
    domainWeights: OP_DOMAIN_WEIGHTS,
    sections: OP_SECTIONS,
    modules: [...OP1_MODULES, ...OP2_MODULES, ...OP3_MODULES, ...OP4_MODULES, ...OP5_MODULES, ...OP6_MODULES],
    placement: [],
    flashcards: [...OP1_FLASHCARDS, ...OP2_FLASHCARDS, ...OP3_FLASHCARDS, ...OP4_FLASHCARDS, ...OP5_FLASHCARDS, ...OP6_FLASHCARDS],
    glossary: [...OP1_GLOSSARY, ...OP2_GLOSSARY, ...OP3_GLOSSARY, ...OP4_GLOSSARY, ...OP5_GLOSSARY, ...OP6_GLOSSARY],
    labs: OP_LABS,
    ranks: OP_RANKS,
    exam: {
      name: 'Simulacro Redes y ENS',
      realFormat:
        'Preguntas muestreadas de todos los bloques, cronometradas y sin feedback hasta el final. Cada fallo resta un tercio de acierto y las preguntas en blanco no puntúan, así que practicas también cuándo dejar una en blanco. El número de preguntas, el tiempo y la nota de corte varían con cada convocatoria: compruébalos en sus bases.',
      passPct: 70,
      penalty: 1 / 3,
      sprint: { n: 40, minutes: 45 },
      full: { n: 100, minutes: 120 },
    },
    examBank: OPO_BANK,
    campaign: {
      title: 'Operación PLANO EN BLANCO',
      intro:
        'Eres la nueva técnica de comunicaciones y ciberseguridad del Consorcio Provincial de Arcedo. Heredas una red sin documentar: completa las misiones (labs) y supera cada jefe para dejarla sobre el papel.',
    },
    supuestos: OP_SUPUESTOS,
  },
};

export const TRACK_IDS: TrackId[] = ['gcti', 'secplus', 'opo'];
