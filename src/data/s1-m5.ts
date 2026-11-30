import type { Module } from '../lib/types';

export const S1M5: Module = {
  id: 's1m5',
  sectionId: 's1',
  title: 'Requirements y PIRs',
  minutes: 12,
  objectives: [
    'Formular intelligence requirements útiles',
    'Aplicar los criterios de un buen PIR',
    'Conectar PIRs con stakeholders y con el plan de colección',
  ],
  blocks: [
    {
      t: 'p',
      md: 'Un **intelligence requirement** es una pregunta que el equipo de inteligencia se compromete a responder. Los **PIRs (Priority Intelligence Requirements)** son el subconjunto que más importa: las pocas preguntas cuya respuesta cambia decisiones concretas de un stakeholder.',
    },
    {
      t: 'list',
      items: [
        '**Una sola pregunta** por requirement — nada de «y también…».',
        '**Específico** — actores, sectores, tecnologías o geografías concretas.',
        '**Ligado a una decisión** — alguien hará algo distinto según la respuesta.',
        '**Factible** — respondible con tu colección actual o alcanzable.',
        '**Acotado en el tiempo** cuando aplique — las prioridades caducan.',
      ],
    },
    {
      t: 'table',
      headers: ['❌ Mal PIR', '✅ Buen PIR'],
      rows: [
        [
          '"What is China doing in cyber?"',
          '"Which intrusion sets with a history of targeting European aerospace use supplier (supply-chain) access, and how would we detect that access at Meridian?"',
        ],
        [
          '"Tell me about ransomware."',
          '"Which ransomware affiliates exploit internet-facing VPN appliances like ours, and which initial-access behaviors should our SOC alert on?"',
        ],
      ],
    },
    {
      t: 'p',
      md: 'Los requirements **dirigen la colección**: cada PIR se descompone en preguntas de colección más pequeñas y se mapea a fuentes concretas mediante un **Collection Management Framework** (lo construirás en S3M1). Si una fuente no sirve a ningún requirement, sobra; si un requirement no tiene fuentes, hay que conseguirlas.',
    },
    {
      t: 'callout',
      kind: 'story',
      title: '🎖️ Operación VELVET CICADA — tu primer encargo',
      md: 'Meridian Dynamics (aeroespacial, 8.000 empleados) te ficha como su primera analista CTI. Rumores de robo de diseños en el sector y un board nervioso. El CISO te pide: «Proponme nuestros primeros PIRs». Eso harás en el **Lab 1B: PIR Workshop**.',
    },
    {
      t: 'check',
      q: {
        q: 'Above all else, a PIR must be tied to:',
        choices: [
          'A technology stack the SOC owns and operates',
          'A pending decision of a specific stakeholder',
          'A nation-state actor tracked by the team',
          'A quarterly reporting calendar for the board',
        ],
        answer: 1,
        explain:
          'Priority comes from decisions: if no decision changes with the answer, it is not a priority requirement.',
      },
    },
    {
      t: 'p',
      md: 'Distinción útil: los **standing requirements** son preguntas permanentes («¿qué actores apuntan a nuestro sector?») que se revisan periódicamente; los **ad hoc requirements** nacen de eventos (una fusión, un incidente, una nueva tecnología) y expiran al responderse.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'PIR = pregunta única, específica, ligada a decisión y priorizada por el consumidor. Reconoce el *mejor formado* entre varios candidatos — los distractores suelen ser amplios, dobles o sin decisión asociada.',
    },
  ],
  quiz: [
    {
      id: 's1m5q1',
      domain: 'Requirements',
      prompt: 'What distinguishes a PIR from a generic intelligence requirement?',
      choices: [
        'PIRs only concern nation-state actors and advanced persistent threat groups',
        'PIRs are the highest-priority questions, tied to specific stakeholder decisions',
        'PIRs are classified requirements that only cleared analysts may read',
        'PIRs are permanent standing questions that never expire or need periodic review',
      ],
      answer: 1,
      explain:
        'The P is priority: the few requirements whose answers drive concrete decisions get PIR status.',
    },
    {
      id: 's1m5q2',
      domain: 'Requirements',
      prompt: 'Which is the BEST-formed PIR for a European aerospace manufacturer?',
      choices: [
        '"What are APT groups doing this year across the aerospace and defense industries worldwide?"',
        '"Which intrusion sets targeting aerospace IP use supplier access for entry, and how would we detect it here?"',
        '"Is ransomware a real danger to our aerospace plants this year, and what about insiders stealing our designs?"',
        '"Collect all indicators related to phishing campaigns against European aerospace manufacturers."',
      ],
      answer: 1,
      explain:
        'Single question, specific actors/vector/sector, clearly feeds detection and supplier-risk decisions. The others are broad, double-barreled, or tasking rather than questions.',
    },
    {
      id: 's1m5q3',
      domain: 'Requirements',
      prompt: 'Requirements primarily drive which next activity?',
      choices: [
        'The collection plan — mapping each question to specific sources',
        'The IR retainer — deciding which incidents to outsource',
        'The SOC shift schedule — staffing alerts around the clock',
        'Report formatting — templates for each consumer audience',
      ],
      answer: 0,
      explain:
        'Each requirement decomposes into collection questions mapped to sources (a Collection Management Framework). Sources serving no requirement are waste.',
    },
    {
      id: 's1m5q4',
      domain: 'Requirements',
      prompt:
        '"Which threat groups target our sector and with what TTPs?" reviewed quarterly is an example of a(n):',
      choices: [
        'Ad hoc requirement',
        'Standing requirement',
        'Collection gap',
        'Course of action (COA)',
      ],
      answer: 1,
      explain:
        'Permanent, periodically reviewed questions are standing requirements; event-driven ones are ad hoc.',
    },
    {
      id: 's1m5q5',
      domain: 'Requirements',
      prompt:
        'A stakeholder asks for "everything about APT28, APT29, Lazarus, and also cybercrime trends, weekly." The main problem with this requirement is:',
      choices: [
        'It names specific groups instead of describing the behaviors to watch for',
        'It is multiple broad questions bundled together with no decision attached',
        'Its weekly cadence is too slow to support tactical blocking decisions',
        'It should be routed to the SOC, which owns day-to-day detection instead',
      ],
      answer: 1,
      explain:
        'Good requirements are single, specific, decision-linked questions. This is several vague topics and no decision — it needs decomposition with the stakeholder.',
    },
    {
      id: 's1m5q6',
      domain: 'Requirements',
      prompt:
        'Who should ultimately validate that a PIR is truly a priority?',
      choices: [
        'The CTI analyst who drafted and wrote it',
        'The stakeholder/decision maker it serves',
        'The feed vendor that supplies its sources',
        'The red team that will emulate the threat',
      ],
      answer: 1,
      explain:
        'Priority is defined by the consumer\'s decisions. Analysts draft and refine, but the decision maker validates priority.',
    },
  ],
};
