import type { Module } from '../lib/types';

export const S1M1: Module = {
  id: 's1m1',
  sectionId: 's1',
  title: '¿Qué es inteligencia?',
  minutes: 12,
  objectives: [
    'Distinguir entre data, information e intelligence',
    'Entender la inteligencia como proceso, producto y profesión',
    'Conocer las disciplinas de colección (INTs) y su papel en CTI',
  ],
  blocks: [
    {
      t: 'p',
      md: 'La palabra *inteligencia* está sobrecargada, así que en CTI usamos la definición clásica de la comunidad de inteligencia: **intelligence** es información que ha sido recopilada, procesada y analizada para responder al **requirement** de un decisor, reduciendo su incertidumbre antes de tomar una decisión.',
    },
    {
      t: 'table',
      headers: ['Concepto', 'Qué es', 'Ejemplo en CTI'],
      rows: [
        [
          'Data',
          'Hechos crudos, sin contexto ni correlación',
          'Una IP en un log: 141.98.6.10',
        ],
        [
          'Information',
          'Datos correlacionados que responden a una pregunta factual',
          'Esa IP sirvió un panel de phishing el martes',
        ],
        [
          'Intelligence',
          'Información analizada que sostiene un juicio orientado a una decisión',
          '«We assess the actor will likely reuse this hosting provider; recommend monitoring new registrations on that ASN»',
        ],
      ],
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'La distinción **data → information → intelligence** es examinable. Truco: si la frase contiene un *juicio analítico* orientado a decisión («we assess», «likely», recomendación), es intelligence. Si es un hecho verificable aislado, es data o information. Ojo: filtrar, ordenar o seleccionar un feed según el requirement del decisor no lo convierte en intelligence — sigue siendo information, mejor apuntada; el salto lo da el juicio analítico que contesta su pregunta y sostiene su decisión.',
    },
    { t: 'h', text: 'Proceso, producto y profesión' },
    {
      t: 'p',
      md: 'Inteligencia es a la vez el **proceso** que la genera (el *intelligence lifecycle*, lección S1M4), el **producto** final (un informe, un assessment, un feed enriquecido) y la **profesión** de quienes la practican. Cuando alguien dice «compramos inteligencia», casi siempre compra *information* que su equipo aún debe analizar contra sus propios requirements.',
    },
    {
      t: 'p',
      md: 'Sherman Kent, considerado el padre del análisis de inteligencia moderno, dejó la idea central de la disciplina: el análisis trabaja con **incertidumbre irreducible**. Nunca tendrás evidencia completa; tu trabajo no es dar certezas, sino emitir **juicios calibrados** con un nivel de confianza explícito.',
    },
    {
      t: 'quote',
      md: 'Intelligence analysis is the business of making careful judgments with incomplete information — and saying clearly how sure you are.',
      by: 'Paráfrasis de la escuela de Sherman Kent',
    },
    { t: 'h', text: 'Las disciplinas de colección (INTs)' },
    {
      t: 'list',
      items: [
        '**OSINT** — Open Source Intelligence: fuentes públicas (web, registros, redes, prensa).',
        '**HUMINT** — Human Intelligence: fuentes humanas (en CTI: conversar con brokers o actores en foros underground, a menudo con una identidad ficticia o *persona*). Leer un foro abierto sin interactuar es OSINT.',
        '**SIGINT** — Signals Intelligence: interceptación de señales y comunicaciones.',
        '**GEOINT** — Geospatial Intelligence: imágenes y datos geoespaciales.',
        '**MASINT** — Measurement and Signature Intelligence: firmas técnicas y medidas físicas.',
      ],
    },
    {
      t: 'callout',
      kind: 'tip',
      title: 'CTI y los INTs',
      md: 'CTI no es un INT separado: combina **telemetría técnica propia** (malware, DNS, logs, netflow) con OSINT y, en ocasiones, HUMINT. La fuente más valiosa de un equipo CTI suele ser su propia red: los incidentes que ya ha sufrido la organización.',
    },
    {
      t: 'check',
      q: {
        q: 'Which of the following is BEST described as intelligence rather than information?',
        choices: [
          'IP 141.98.6.10 appears in the proxy logs of three workstations since Monday',
          'The IP hosted a phishing panel on Tuesday that imitated our single sign-on page',
          'We assess the actor will likely re-register lookalike domains soon; monitor new registrations',
          'The domain meridian-sso-portal.com was registered six days ago and resolves to 141.98.6.10 today',
        ],
        answer: 2,
        explain:
          'Intelligence contains an analytic judgment tied to a decision (monitoring), with estimative language ("likely"). The rest are facts: data or information.',
      },
    },
    {
      t: 'video',
      title: 'De un dato a un juicio: inteligencia, amenaza y riesgo',
      youtube: 'qNNJgHIN9KY',
      poster: 'videos/dato-a-juicio-poster.png',
      transcript: 'videos/dato-a-juicio-transcript.txt',
    },
    {
      t: 'p',
      md: 'Con la definición clara, el siguiente paso es precisar qué es exactamente una **threat** — porque sin amenaza definida, no hay *threat intelligence* posible.',
    },
  ],
  quiz: [
    {
      id: 's1m1q1',
      domain: 'Requirements',
      prompt:
        'What is the key element that turns analyzed information into intelligence?',
      choices: [
        'It is stored and tagged in a threat intelligence platform for later retrieval',
        'It supports a decision maker by reducing uncertainty about a requirement',
        'It comes from classified, paid or otherwise restricted collection sources',
        'It contains technical indicators that defenders can block immediately',
      ],
      answer: 1,
      explain:
        'Intelligence is defined by its purpose: analyzed information that reduces a decision maker\'s uncertainty. Source type, storage, or indicators do not define it.',
    },
    {
      id: 's1m1q2',
      domain: 'Requirements',
      prompt:
        'A SIEM dashboard shows: "4,212 failed logons from 18 source IPs in the last hour." This is best classified as:',
      choices: ['Intelligence', 'Information', 'An assessment', 'A PIR'],
      answer: 1,
      explain:
        'Correlated facts answering a factual question ("how many, from where") are information. There is no analytic judgment or decision support yet.',
    },
    {
      id: 's1m1q3',
      domain: 'Requirements',
      prompt:
        'According to the Sherman Kent school of analysis, what should an analyst do when evidence is incomplete?',
      choices: [
        'Wait until enough corroborating evidence exists to state a certain conclusion',
        'Escalate the question to a senior analyst who has the authority to decide',
        'Deliver a calibrated judgment and state the confidence level explicitly',
        'Report only the verified facts and leave any judgment to the decision maker',
      ],
      answer: 2,
      explain:
        'Analysis exists precisely because evidence is never complete. The analyst\'s job is calibrated judgment with explicit confidence, not certainty or silence.',
    },
    {
      id: 's1m1q4',
      domain: 'Collection',
      prompt:
        'Passively reading openly accessible underground forums where access brokers advertise stolen credentials, without interacting with anyone, is closest to which collection discipline?',
      choices: [
        'HUMINT (Human Intelligence)',
        'MASINT (Measurement and Signature Intelligence)',
        'SIGINT (Signals Intelligence)',
        'OSINT (Open Source Intelligence)',
      ],
      answer: 3,
      explain:
        'Passive collection of openly accessible content is OSINT. It would move toward HUMINT only if the analyst engaged human sources, for example talking to brokers through a persona. MASINT and SIGINT involve technical signatures and intercepted signals.',
    },
    {
      id: 's1m1q5',
      domain: 'Requirements',
      prompt: '"Intelligence" can correctly refer to all of the following EXCEPT:',
      choices: [
        'The process used to plan, collect, analyze and produce assessments',
        'The final analytic product delivered to a consumer for a decision',
        'The profession and the practitioners who carry out that work',
        'Any feed of technical indicators, whether or not anyone analyzed it',
      ],
      answer: 3,
      explain:
        'A raw indicator feed without analysis against your requirements is data/information. Intelligence is process, product, and profession.',
    },
    {
      id: 's1m1q6',
      domain: 'Collection',
      prompt:
        'Which source is typically the MOST valuable starting point for a new CTI team?',
      choices: [
        'Commercial premium feeds covering global threat actors',
        'The organization\'s own incident and network telemetry',
        'Classified government briefings on nation-state actors',
        'Social media monitoring of trending vulnerabilities',
      ],
      answer: 1,
      explain:
        'Internal incident data describes adversaries that demonstrably target you — the most relevant threat population. External feeds add context afterward.',
    },
  ],
};
