import type { Module } from '../lib/types';

export const S1M4: Module = {
  id: 's1m4',
  sectionId: 's1',
  title: 'El ciclo de inteligencia',
  minutes: 12,
  objectives: [
    'Recorrer las seis fases del intelligence lifecycle',
    'Identificar actividades típicas (y fallos típicos) de cada fase',
    'Conocer F3EAD como ciclo operacional complementario',
  ],
  blocks: [
    {
      t: 'p',
      md: 'El **intelligence lifecycle** es el proceso que convierte preguntas en respuestas accionables. Sin él, la «colección» degenera en acaparar feeds que nadie analiza. Las seis fases clásicas:',
    },
    {
      t: 'list',
      ordered: true,
      items: [
        '**Planning & Direction** — definir requirements con los decisores; planificar la colección.',
        '**Collection** — obtener los datos crudos de las fuentes planificadas.',
        '**Processing & Exploitation** — convertir lo crudo en analizable: parsear, decodificar, traducir, normalizar, detonar muestras.',
        '**Analysis & Production** — aplicar técnicas analíticas y producir juicios calibrados.',
        '**Dissemination** — entregar el producto correcto a la audiencia correcta, a tiempo.',
        '**Feedback** — comprobar si la necesidad quedó cubierta y refinar los requirements.',
      ],
    },
    {
      t: 'p',
      md: 'La fase más ignorada es la primera: **todo empieza con requirements**. Si nadie definió la pregunta, ningún análisis posterior puede responderla. La segunda más ignorada es la última: sin **feedback**, el equipo produce informes que nadie usa y no se entera.',
    },
    {
      t: 'callout',
      kind: 'warn',
      title: 'Fallos típicos por fase',
      md: 'Saltarse *Planning* → colección sin dirección (data hoarding). Morir en *Processing* → terabytes crudos imposibles de analizar. *Dissemination* sin conocer a la audiencia → informes técnicos al board. Cero *Feedback* → el ciclo nunca mejora.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'Clasifica actividades por fase. Palabras clave: *convert, decode, translate, normalize, detonate* → **Processing & Exploitation**; *judgment, assessment, hypothesis* → **Analysis**; *requirements, tasking* → **Planning & Direction**.',
    },
    {
      t: 'check',
      q: {
        q: 'Which lifecycle phase turns raw collected data into a form analysts can work with?',
        choices: [
          'Collection',
          'Processing & Exploitation',
          'Analysis & Production',
          'Dissemination',
        ],
        answer: 1,
        explain:
          'Processing & Exploitation covers parsing, decoding, normalizing, translating — preparing raw data for analysis.',
      },
    },
    { t: 'h', text: 'F3EAD: el ciclo de operaciones' },
    {
      t: 'p',
      md: '**F3EAD** — *Find, Fix, Finish, Exploit, Analyze, Disseminate* — nació en operaciones militares de targeting y encaja muy bien cuando CTI trabaja pegada a IR: las tres primeras letras son la operación (localizar, fijar, neutralizar) y las tres últimas son inteligencia (explotar la evidencia capturada, analizarla, diseminarla). Tras contener un incidente (*finish*), la evidencia forense se **explota** para alimentar el siguiente ciclo.',
    },
    {
      t: 'p',
      md: 'La relación entre ambos ciclos es de engranaje: el lifecycle marca el ritmo estratégico del equipo de inteligencia; F3EAD acelera el bucle táctico entre operaciones e inteligencia durante incidentes activos.',
    },
    {
      t: 'video',
      title: 'Antes de recoger nada, la pregunta: el ciclo de inteligencia y los PIRs',
      youtube: 'rM8Syyp6JlM',
      poster: 'videos/ciclo-pir-poster.png',
      transcript: 'videos/ciclo-pir-transcript.txt',
    },
    {
      t: 'check',
      q: {
        q: 'In F3EAD, which phases belong to the intelligence half of the cycle?',
        choices: [
          'Find, Fix, Finish',
          'Exploit, Analyze, Disseminate',
          'Fix, Exploit, Disseminate',
          'Finish, Exploit, Analyze, Disseminate',
        ],
        answer: 1,
        explain:
          'F3 (Find, Fix, Finish) is the operations half; EAD (Exploit, Analyze, Disseminate) is the intelligence half.',
      },
    },
  ],
  quiz: [
    {
      id: 's1m4q1',
      domain: 'Requirements',
      prompt: 'Which phase begins the intelligence lifecycle?',
      choices: [
        'Collection',
        'Planning & Direction',
        'Analysis & Production',
        'Feedback',
      ],
      answer: 1,
      explain:
        'Everything starts with requirements and direction from decision makers; collection without direction is hoarding.',
    },
    {
      id: 's1m4q2',
      domain: 'Requirements',
      prompt:
        'Detonating a malware sample in a sandbox and parsing its network indicators into a normalized format belongs to:',
      choices: [
        'Collection',
        'Processing & Exploitation',
        'Dissemination',
        'Planning & Direction',
      ],
      answer: 1,
      explain:
        'Converting raw collected material (a binary) into analyzable, normalized output is Processing & Exploitation.',
    },
    {
      id: 's1m4q3',
      domain: 'Requirements',
      prompt: 'What is the purpose of the Feedback phase?',
      choices: [
        'To archive finished reports and sources so analysts can reuse them in later production cycles',
        'To verify whether the consumer\'s need was met and refine requirements for the next cycle',
        'To rate each analyst\'s individual output against the team\'s production targets',
        'To convert finished reports into machine-readable IOC feeds for automated blocking',
      ],
      answer: 1,
      explain:
        'Feedback closes the loop: did the product answer the requirement? What should change next cycle? Without it the team cannot improve.',
    },
    {
      id: 's1m4q4',
      domain: 'Requirements',
      prompt:
        'A team subscribes to twelve feeds "to have everything," with no requirements defined. Which failure does this illustrate?',
      choices: [
        'Processing failure — too much raw data to normalize in time',
        'Collection without direction — skipping Planning & Direction',
        'Dissemination failure — feed data is pushed to the wrong audience',
        'Analysis failure — analysts lack the skills to exploit the feeds',
      ],
      answer: 1,
      explain:
        'Collecting because data exists, not because a requirement demands it, is the classic symptom of a skipped planning phase.',
    },
    {
      id: 's1m4q5',
      domain: 'Requirements',
      prompt: 'In F3EAD, what happens immediately after "Finish"?',
      choices: [
        'Find — the cycle restarts by searching for the next target',
        'Exploit — captured evidence is mined for intelligence value',
        'Disseminate — results are published to stakeholders at once',
        'Fix — the target is pinned down precisely before action',
      ],
      answer: 1,
      explain:
        'After the operational action (Finish), Exploit extracts intelligence from captured evidence, feeding Analyze and Disseminate.',
    },
    {
      id: 's1m4q6',
      domain: 'Requirements',
      prompt:
        'Writing the assessment "We assess with moderate confidence that the actor staged data for exfiltration" happens in which lifecycle phase?',
      choices: [
        'Processing & Exploitation',
        'Collection',
        'Analysis & Production',
        'Feedback',
      ],
      answer: 2,
      explain:
        'Producing calibrated analytic judgments is the core of Analysis & Production.',
    },
  ],
};
