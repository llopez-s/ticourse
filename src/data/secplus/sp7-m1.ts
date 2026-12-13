import type { Module } from '../../lib/types';

export const SP7M1: Module = {
  id: 'sp7m1',
  sectionId: 'sp7',
  title: 'De 701 a 801: el mapa',
  minutes: 12,
  objectives: [
    'Situar el SY0-801 respecto al SY0-701: fecha de lanzamiento, formato y retirada del SY0-701',
    'Comparar los pesos de los cinco dominios entre ambas versiones (16%, 24%, 19%, 27% y 14%)',
    'Reconocer qué temas del 701 cambian de dominio en los objetivos del 801',
    'Identificar las áreas realmente nuevas: IA, vectores e indicadores, código e identidad, arquitectura y datos, operaciones y gobierno',
    'Entender por qué un tema que el 801 no nombra sigue contando en el SY0-701',
    'Decidir cómo estudiar si te presentas al 701 y qué hacer con esta sección',
  ],
  blocks: [
    {
      t: 'callout',
      kind: 'warn',
      title: 'Fuera del SY0-701 · novedad del SY0-801',
      md: 'Esta lección forma parte del **complemento opcional sobre el SY0-801**. La preparación principal de Alertópolis sigue el SY0-701. El complemento resume cambios seleccionados de los **objetivos del SY0-801 publicados por CompTIA (v2.0)**. Leer la lección suma XP y progreso. Sus comprobaciones son opcionales y se quedan en la lección, fuera de la prueba de nivel, los jefes y el simulacro del SY0-701. Material independiente, sin afiliación con CompTIA. El vídeo de esta lección conserva la referencia al borrador de cuando se grabó.',
    },
    {
      t: 'p',
      md: 'Cada pocos años CompTIA renueva Security+. La versión que estudias en esta app es la **SY0-701**; la versión V8, la **SY0-801**, conserva el esqueleto de **cinco dominios** y casi todo el vocabulario, pero reparte el peso de otra forma, mueve piezas de un dominio a otro e incorpora temas nuevos, sobre todo **inteligencia artificial**. Esta lección es un mapa: te dice qué cambia y dónde mirar, sin entrar todavía en el detalle (eso lo hacen las seis lecciones siguientes de la sección).',
    },
    { t: 'h', text: 'Calendario y formato' },
    {
      t: 'list',
      items: [
        '**Lanzamiento del 801**: CompTIA indica el **17 de noviembre de 2026**. Consulta la ficha oficial de Security+ V8 enlazada al final para confirmar el idioma y la disponibilidad antes de reservar.',
        '**Formato anunciado**: hasta 90 preguntas (test y performance-based), 90 minutos y 750 puntos sobre una escala de 100 a 900. Es el mismo formato que el 701.',
        '**Público objetivo**: administradores de seguridad con unos dos años de experiencia práctica.',
        '**Retirada del SY0-701**: el **11 de junio de 2027** en inglés y el **13 de agosto de 2027** en japonés, portugués, español y tailandés. Hasta entonces el 701 sigue siendo un examen válido y vigente.',
        '**Idioma**: al revisarla, la página del 801 solo listaba el inglés. Comprueba si habrá versión en español antes de planificar la fecha.',
      ],
    },
    { t: 'h', text: 'Los pesos, de 701 a 801' },
    {
      t: 'table',
      headers: ['Dominio', 'SY0-701', 'SY0-801 (v2.0)', 'Cambio'],
      rows: [
        ['1 · General Security Concepts', '12%', '16%', '+4'],
        ['2 · Threats, Vulnerabilities, and Mitigations (701) / and Attacks (801)', '22%', '24%', '+2'],
        ['3 · Security Architecture', '18%', '19%', '+1'],
        ['4 · Security Operations', '28%', '27%', '-1'],
        ['5 · Security Program Management and Oversight', '20%', '14%', '-6'],
      ],
    },
    {
      t: 'p',
      md: 'Dos lecturas útiles. La primera: **gobierno, riesgo y cumplimiento (dominio 5) pierde seis puntos** y el dominio 1 gana cuatro, así que el examen se inclina hacia los conceptos y las amenazas. La segunda: **Operaciones sigue siendo el dominio más pesado** (27%), por lo que lo que ya has trabajado en la sección 4 conserva casi todo su valor. Y fíjate en el nombre del dominio 2: pasa de «Mitigations» a «Attacks», y en el SY0-801 las técnicas de mitigación cuelgan del objetivo 4.1.',
    },
    {
      t: 'p',
      md: '**Prueba de clasificación.** Una revisión descubre que faltan ajustes de seguridad en diez equipos. ¿Qué estudiarías para medir la distancia entre la configuración real y la exigida? En V8, el análisis de brechas se estudia en 5.5. Si ahora te piden aplicar los ajustes para reducir el riesgo, pasa a 4.1. El mismo caso cambia de objetivo al pasar de evaluar a intervenir. Si preparas el 701, conserva la numeración de tu temario.',
    },
    { t: 'h', text: 'Lo que cambia de sitio' },
    {
      t: 'p',
      md: 'Muchos contenidos del 701 siguen existiendo en los objetivos del 801, pero **colgando de otro objetivo**. Si solo miras el índice, parecerá que han desaparecido; no es así.',
    },
    {
      t: 'table',
      headers: ['Tema', 'Dónde lo estudias aquí (701)', 'Dónde aparece en los objetivos del 801'],
      rows: [
        ['Gap analysis', '`sp1m2`', '5.5, entre los tipos de engagement de auditoría y evaluación'],
        ['CVSS, CVE y priorización', '`sp4m5`', '2.1, características de amenazas y vulnerabilidades'],
        ['RTO, RPO, MTTR y MTBF', '`sp5m4` y `sp3m7`', '3.4, resiliencia y recuperación'],
        ['Seguridad física: access vestibule y access badges (el documento habla de lock and key, access vestibule y access passes)', '`sp1m4`', '2.3, como vector de amenaza (physical-based)'],
        ['Honeypot, honeynet, honeyfile y honeytoken (el SY0-801 añade canary account)', '`sp1m4`', '4.1, controles de mitigación'],
        ['Técnicas de mitigación y hardening', '`sp2m8`', '4.1, que pasa a ser el objetivo central de mitigación'],
        ['Roles de datos: owner, custodian, steward y controller (el SY0-801 añade data operator y data subprocessor)', '`sp5m2`', '3.3, protección de datos (controller vs. processor sigue también en el 5.4)'],
      ],
    },
    {
      t: 'callout',
      kind: 'tip',
      title: 'Lo que sigue igual',
      md: 'Los cimientos del dominio 1 se mantienen en el objetivo 1.1 del SY0-801: **defense in depth**, CIA, AAA, non-repudiation, **Zero Trust**, least privilege, y las categorías y tipos de control. Zero Trust, de hecho, aparece dos veces: como principio en el 1.1 y como arquitectura en el 3.2 (autenticación de usuario, gestión de dispositivos y control de acceso a aplicaciones). Todo lo que estudiaste en `sp1m1` y `sp1m3` es base común a ambos exámenes.',
    },
    { t: 'h', text: 'Lo que añade o refuerza el SY0-801' },
    {
      t: 'p',
      md: 'Estas son las áreas que el SY0-801 añade o refuerza. Cada una tiene su lección en esta sección; aquí solo ves el mapa. Ojo: no todo lo que aparece es nuevo para ti. Algunos términos ya los enseña el curso del 701 y la versión V8 vuelve a nombrarlos, a veces en otro objetivo; van marcados con «ya en el 701».',
    },
    {
      t: 'table',
      headers: ['Área', 'Lo que nombra el SY0-801', 'Objetivos'],
      rows: [
        [
          'Inteligencia artificial',
          'Un objetivo entero sobre riesgos de la IA (**model manipulation**, **poisoning**, **prompt injection**, **jailbreaking**, **hallucinations**, **bias**, **explainability**, **evasion**, **session hijacking**, **code execution**, **data loss**), los **LLMs** como superficie de ataque y la IA como herramienta de automatización (agentic, chatbot, predictive analysis, baselines asistidos por IA)',
          '2.4, 2.6, 4.6',
        ],
        [
          'Vectores e indicadores',
          '**Quishing**, **deepfake**, **RCS**, herramientas de colaboración, **living-off-the-land**, **log manipulation**, **session tokens**; también nombra impossible travel y concurrent sessions (ya en el 701, `sp2m6`)',
          '2.3, 2.5',
        ],
        [
          'Código, repositorios e identidad',
          '**Hardcoded secrets**, unsafe exception handling, repositorios y almacenamiento de objetos públicos, **secrets scanning**, **passkeys** como punto propio, cuentas de **emergency access**, **gMSA**, **privilege creep** (el permission creep de `sp4m8` con otro nombre), monitorización de credenciales comprometidas; también nombra malicious update y TOC/TOU (ya en el 701, `sp2m4`) y passwordless (ya en el 701, `sp4m8`)',
          '2.4, 4.1, 4.5, 3.2',
        ],
        [
          'Arquitectura y datos',
          '**Security Service Edge (SSE)**, mensajería con cifrado de extremo a extremo, **out-of-band management**, ciclo de vida del dato, **deidentification**, **data transpose**',
          '3.2, 3.3',
        ],
        [
          'Resiliencia',
          '**Autoscaling**, **immutability** de los backups y **restoration testing** como puntos propios (la idea de probar la restauración ya está en `sp3m7`); también nombra capacity planning (ya en el 701, `sp3m7`)',
          '3.4',
        ],
        [
          'Operaciones y gobierno',
          '**CSPM**, **IPAM**, **negotiation** y notificación externa en la respuesta a incidentes, **fail forward** en el change management, **MITRE ATT&CK**, Cyber Kill Chain y **Diamond Model** como fuentes de referencia de una auditoría y puntuación de riesgo por comportamiento del personal; también nombra el CAB (ya en `sp1m5`), los programas de bounty y responsible disclosure (ya en `sp4m4`) y el BEC, ahora como tema de formación (como ataque, ya en `sp2m3`)',
          '1.2, 4.3, 4.7, 5.5, 5.6',
        ],
      ],
    },
    {
      t: 'check',
      q: {
        optional: true,
        q: 'Comparing the SY0-701 weights with the SY0-801 PDF, which domain loses the most weight?',
        choices: [
          'Security Operations, from 28% to 27%',
          'General Security Concepts, from 16% to 12%',
          'Security Program Management and Oversight, from 20% to 14%',
          'Security Architecture, from 19% to 18%',
        ],
        answer: 2,
        explain:
          'Program Management and Oversight drops six points (20% to 14%). Operations loses only one point, and General Security Concepts actually rises from 12% to 16%.',
      },
    },
    { t: 'h', text: 'Lo que el 801 no nombra sigue cayendo en el 701' },
    {
      t: 'p',
      md: 'Al comparar los dos listados verás temas del 701 que el documento del 801 **no menciona**: por ejemplo la **containerización**, **ICS/SCADA**, los **RTOS**, los **embedded systems**, las redes definidas por software (**SDN**) o el control de acceso basado en atributos (**ABAC**). Cuidado con la conclusión apresurada. Hay dos razones para no descartarlos:',
    },
    {
      t: 'list',
      items: [
        'El propio documento aclara que **sus listas no son exhaustivas**: pueden aparecer otros ejemplos aunque no estén escritos.',
        'Y, sobre todo, **si te presentas al 701, tu examen no es el 801**. Mientras prepares el **SY0-701**, tus objetivos son los del 701, y ahí esos temas siguen contando con todo su peso. Que otro examen no los nombre no cambia el tuyo.',
      ],
    },
    {
      t: 'callout',
      kind: 'warn',
      title: 'No recortes tu 701 por lo que lees del 801',
      md: 'Tampoco hay que sacar la conclusión contraria: que un tema esté **ausente** de un listado no prueba que haya dejado de importar en la práctica. Fíjate además en que otros conceptos próximos sí se nombran en el SY0-801, como los vectores IoT y OT (operational technology) del 2.3 o la virtualización (2.4 y 3.4). El SY0-801 cambia el énfasis, no vacía el temario del 701.',
    },
    {
      t: 'check',
      q: {
        optional: true,
        q: 'Your SY0-701 exam is next month. You notice that ICS/SCADA is not named in the SY0-801 objectives. What should you do?',
        choices: [
          'Keep studying it: it is part of the SY0-701 objectives and the 801 PDF does not change your exam',
          'Drop it, because the new version no longer tests it',
          'Study only the topics that are new in the 801',
          'Wait for the 801 launch before deciding what to review',
        ],
        answer: 0,
        explain:
          'You are sitting the 701, so its objectives are what count. Topics missing from another exam\'s list are not removed from yours, and the PDF itself says its lists are not exhaustive.',
      },
    },
    { t: 'h', text: 'Cómo estudiar si te presentas al 701' },
    {
      t: 'list',
      ordered: true,
      items: [
        '**Termina primero el 701.** Es el examen vigente y el que puedes hacer hasta junio o agosto de 2027, según el idioma. Las secciones S1 a S5, los simulacros y los bosses de esta app siguen siendo tu ruta principal.',
        '**No mezcles los dos temarios en el repaso.** Los temas nuevos del 801 pueden no aparecer en tu examen, y el tiempo que les dediques se lo quitas a los que sí aparecen.',
        '**Usa esta sección como lectura de actualización**, después de aprobar o en los huecos del plan. Sirve para conocer el rumbo del sector (IA, credenciales, nube) y para que un cambio de versión no te pille por sorpresa.',
        '**Si tu fecha cae cerca de la retirada**, revisa en `comptia.org` los plazos, el idioma disponible y las políticas de la certificación. Si decides pasar al 801, estudia con el documento de objetivos oficial, no solo con esta lección.',
        '**Aprovecha la superposición.** Una parte grande del 801 es el mismo vocabulario del 701 con otro orden. Todo lo que ya dominas ahorra tiempo cuando decidas migrar.',
      ],
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Un caso para decidir',
      md: 'Una analista del puerto reserva el SY0-701 para dentro de tres meses. Lee que el 801 sale en noviembre y se plantea cambiar de plan. Su mejor decisión es **seguir con el 701**: la fecha está dentro del periodo de vigencia, sus simulacros ya miden lo que va a caer, y los temas nuevos los leerá después, sin presión. Si su fecha cayera después de la retirada, la respuesta sería otra.',
    },
    {
      t: 'check',
      q: {
        optional: true,
        q: 'This course teaches gap analysis among the general security concepts of the SY0-701. In the SY0-801 PDF, under which kind of activity is it named?',
        choices: [
          'Vulnerability scanning',
          'Incident response preparation',
          'Risk register reviews',
          'Audit and assessment engagement types',
        ],
        answer: 3,
        explain:
          'The PDF places gap analysis in objective 5.5, among the engagement types of audit and assessment activities. Moving between objectives is common between versions.',
      },
    },
    {
      t: 'p',
      md: 'Antes de la tarea breve, el mapa entero contado en cuatro minutos.',
    },
    {
      t: 'video',
      title: 'Del 701 al 801: lo que cambia de estante',
      youtube: 'uOraRdyoDWA',
      poster: 'videos/mapa-801-poster.png',
      transcript: 'videos/mapa-801-transcript.txt',
    },
    {
      t: 'callout',
      kind: 'tip',
      title: 'Tarea breve',
      md: 'Marca en tu plan del 701 los tres temas que más te cuestan; ninguno sale del plan aunque los objetivos del 801 no lo nombren.',
    },
    {
      t: 'links',
      title: 'Complementa',
      items: [
        { label: 'Objetivos del SY0-801 publicados por CompTIA (v2.0)', href: 'https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/efe4d00ab0b7980a594b83edf67db802/CompTIA_Security__SY0-801_Exam_Objectives__2.0_.pdf' },
        { label: 'Ficha oficial de Security+ V8 (CompTIA)', href: 'https://www.comptia.org/en-us/certifications/security/v8/' },
        { label: 'El examen Security+: formato y estrategia', href: '/learn/sp6m1' },
        { label: 'CIA, non-repudiation, AAA y gap analysis', href: '/learn/sp1m2' },
        { label: 'Zero Trust: control plane y data plane', href: '/learn/sp1m3' },
        { label: 'Seguridad física y tecnologías de engaño', href: '/learn/sp1m4' },
        { label: 'Gestión de vulnerabilidades II: análisis, respuesta y validación', href: '/learn/sp4m5' },
        { label: 'Protección de datos: tipos, clasificaciones, estados y métodos', href: '/learn/sp3m6' },
        { label: 'Resiliencia y recuperación: HA, sitios, backups, pruebas y energía', href: '/learn/sp3m7' },
        { label: 'Estructuras de gobernanza, roles sobre los datos y factores externos', href: '/learn/sp5m2' },
        { label: 'Vulnerabilidades I: aplicaciones, web, sistema operativo, hardware y zero-day', href: '/learn/sp2m4' },
        { label: 'Malware e indicadores de actividad maliciosa', href: '/learn/sp2m6' },
        { label: 'IAM: identidades, federación, control de acceso, MFA y PAM', href: '/learn/sp4m8' },
      ],
    },
  ],
  quiz: [
    {
      id: 'sp7m1q1',
      domain: 'Security Operations',
      cognitiveLevel: 'apply',
      prompt:
        'A study group notices that Domain 2 of the SY0-801 PDF is renamed from "Threats, Vulnerabilities, and Mitigations" to "Threats, Vulnerabilities, and Attacks". A member asks where hardening and mitigation techniques now hang in the PDF. What is the best answer?',
      choices: [
        'Objective 5.5, among audit and assessment activities',
        'Objective 4.1, the central mitigation objective',
        'Objective 2.1, with threat and vulnerability traits',
        'They are absent from the objectives entirely',
      ],
      answer: 1,
      explain:
        'In the PDF, mitigation and hardening techniques (sp2m8 in this course) move to objective 4.1, which becomes the central mitigation objective. The rename of Domain 2 does not mean the content disappeared; 2.1 is where CVSS/CVE land, not mitigations.',
      choiceExplanations: [
        'Wrong: 5.5 is where the PDF places gap analysis among audit and assessment engagement types, not mitigation techniques.',
        'Correct: the PDF moves mitigation and hardening techniques to 4.1, which becomes the central mitigation objective.',
        'Wrong: 2.1 covers threat and vulnerability characteristics such as CVSS, CVE and prioritization, not mitigations.',
        'Wrong: the content still exists in the PDF; it only hangs from another objective, which is why reading just the index is misleading.',
      ],
    },
    {
      id: 'sp7m1q2',
      domain: 'General Security Concepts',
      cognitiveLevel: 'apply',
      prompt:
        'A candidate plans to sit the Security+ SY0-701 in Spanish on July 20, 2027. A colleague says it will be too late because the SY0-801 is already out. Based on the announced schedule, what is accurate?',
      choices: [
        'It is too late: the SY0-701 retires in every language on June 11, 2027',
        'It is too late: the SY0-701 retired when the SY0-801 launched in 2026',
        'It is possible only if she switches to the English version of the exam',
        'It is possible: the Spanish SY0-701 is set to retire on August 13, 2027',
      ],
      answer: 3,
      explain:
        'The SY0-701 retires on June 11, 2027 in English and on August 13, 2027 in Japanese, Portuguese, Spanish and Thai, so a Spanish sitting in July 2027 is still within its validity period. The June date applies only to the English version.',
      choiceExplanations: [
        'Wrong: June 11, 2027 is the English retirement date; the Spanish version stays available until August 13, 2027.',
        'Wrong: the 801 launch does not retire the 701; both coexist until the 701 retirement dates in 2027.',
        'Wrong: the English version retires first (June 11, 2027), so switching to English would make a July sitting impossible.',
        'Correct: the Spanish SY0-701 retires on August 13, 2027, so a July 2027 sitting is still valid.',
      ],
    },
    {
      id: 'sp7m1q3',
      domain: 'General Security Concepts',
      cognitiveLevel: 'understand',
      prompt:
        'According to the SY0-801 weights, which domain remains the heaviest on the exam, as it is in the SY0-701?',
      choices: [
        'Security Operations',
        'Threats, Vulnerabilities, and Attacks',
        'General Security Concepts',
        'Security Program Management and Oversight',
      ],
      answer: 0,
      explain:
        'Security Operations goes from 28% to 27% and is still the heaviest domain, so the work done in section 4 keeps almost all its value. Threats, Vulnerabilities, and Attacks rises to 24%, which is still below Operations.',
      choiceExplanations: [
        'Correct: Security Operations drops only one point (28% to 27%) and remains the heaviest domain.',
        'Wrong: Domain 2 rises from 22% to 24%, the second-heaviest, but still below Operations.',
        'Wrong: General Security Concepts gains the most (12% to 16%), but at 16% it is far from the top.',
        'Wrong: Program Management and Oversight loses six points and falls to 14%, the lightest domain in the PDF.',
      ],
    },
    {
      id: 'sp7m1q4',
      domain: 'Threats, Vulnerabilities & Mitigations',
      cognitiveLevel: 'apply',
      prompt:
        'A trainer is mapping this course\'s lesson on vulnerability analysis (CVSS scores, CVE identifiers and prioritization) to the SY0-801 PDF. Under which objective should she file it?',
      choices: [
        '3.4, resilience and recovery',
        '4.1, mitigation controls',
        '2.1, threat and vulnerability characteristics',
        '5.5, audit and assessment engagement types',
      ],
      answer: 2,
      explain:
        'The PDF places CVSS, CVE and prioritization under objective 2.1, the characteristics of threats and vulnerabilities, even though this course teaches them in Security Operations (sp4m5). 4.1 is tempting because it is about mitigation, but it holds hardening and deception controls, not scoring.',
      choiceExplanations: [
        'Wrong: 3.4 is where RTO, RPO, MTTR and MTBF land, not vulnerability scoring.',
        'Wrong: 4.1 holds mitigation and hardening techniques and deception controls such as honeytokens, not CVSS or CVE.',
        'Correct: the PDF names CVSS, CVE and prioritization under 2.1, threat and vulnerability characteristics.',
        'Wrong: 5.5 is where gap analysis appears among audit and assessment engagement types.',
      ],
    },
    {
      id: 'sp7m1q5',
      domain: 'Security Operations',
      cognitiveLevel: 'apply',
      prompt:
        'A blue team plants a fake administrator account that nobody should ever use, so that any login attempt raises an alert. The SY0-801 PDF names this as a canary account. In which objective does it sit, together with honeypots and honeytokens?',
      choices: [
        '2.3, as a physical-based threat vector',
        '1.1, among the control categories and types',
        '3.3, as part of data protection',
        '4.1, among the mitigation controls',
      ],
      answer: 3,
      explain:
        'Deception technologies (honeypot, honeynet, honeyfile, honeytoken, plus the new canary account) move in the PDF to objective 4.1 as mitigation controls. In this course they are taught with physical security in sp1m4, which is why 2.3 is tempting, but in the PDF only the physical security items go to 2.3.',
      choiceExplanations: [
        'Wrong: 2.3 receives physical security (lock and key, access vestibule, access passes) as a threat vector, not deception tools.',
        'Wrong: 1.1 keeps foundations such as CIA, AAA, Zero Trust and control categories, not deception technologies.',
        'Wrong: 3.3 is data protection, where the data roles land, not honeytokens or canary accounts.',
        'Correct: the PDF lists honeypot, honeynet, honeyfile, honeytoken and canary account under 4.1 as mitigation controls.',
      ],
    },
    {
      id: 'sp7m1q6',
      domain: 'Threats, Vulnerabilities & Mitigations',
      cognitiveLevel: 'understand',
      prompt:
        'The SY0-801 PDF adds an entire objective on the risks of artificial intelligence. Which of the following is one of the AI risks it names?',
      choices: [
        'Prompt injection',
        'Quishing',
        'Data transpose',
        'Fail forward',
      ],
      answer: 0,
      explain:
        'The AI risk objective names model manipulation, poisoning, prompt injection, jailbreaking, hallucinations, bias, explainability, evasion and more. The other options are also new terms in the PDF, but each belongs to a different area: vectors, data, and change management.',
      choiceExplanations: [
        'Correct: prompt injection is listed among the AI risks, alongside poisoning, jailbreaking and hallucinations.',
        'Wrong: quishing is new in the PDF, but it is listed under vectors and indicators (2.3, 2.5), not AI risks.',
        'Wrong: data transpose is listed under architecture and data (3.3), not as an AI risk.',
        'Wrong: fail forward is a change management term in the operations and governance area, not an AI risk.',
      ],
    },
    {
      id: 'sp7m1q7',
      domain: 'Security Architecture',
      cognitiveLevel: 'analyze',
      prompt:
        'An architect reviews the SY0-801 PDF\'s resilience objective (3.4) to see what it adds beyond the SY0-701 material. Which item does the PDF list there as a point of its own?',
      choices: [
        'Cloud security posture management (CSPM)',
        'Immutability',
        'Hot, warm and cold recovery sites',
        'Out-of-band management',
      ],
      answer: 1,
      explain:
        'Under 3.4 the PDF names autoscaling, backup immutability and restoration testing as their own points, and RTO, RPO, MTTR and MTBF also land there. CSPM belongs to operations and governance, recovery sites were already SY0-701 material (sp3m7), and out-of-band management to architecture and data (3.2, 3.3).',
      choiceExplanations: [
        'Wrong: CSPM appears in the operations and governance area, not in the resilience objective.',
        'Correct: immutability of backups is listed under 3.4 as a point of its own, together with autoscaling and restoration testing.',
        'Wrong: hot, warm and cold sites were already part of the SY0-701 material (sp3m7); the PDF does not list them as a new point of 3.4.',
        'Wrong: out-of-band management is listed under architecture and data (3.2, 3.3), not resilience in 3.4.',
      ],
    },
    {
      id: 'sp7m1q8',
      domain: 'Security Architecture',
      cognitiveLevel: 'apply',
      prompt:
        'A privacy officer studied data owner, custodian, steward and controller for the SY0-701. Reading the SY0-801 PDF, she finds these roles under data protection (3.3) with two additions. Which pair did the PDF add?',
      choices: [
        'Data broker and data auditor',
        'Data custodian and data steward',
        'Data operator and data subprocessor',
        'Data guardian and data trustee',
      ],
      answer: 2,
      explain:
        'The PDF moves the data roles to 3.3 (data protection) and adds data operator and data subprocessor, while controller vs. processor also stays in 5.4. Custodian and steward are already part of the SY0-701 list, so they are not additions.',
      choiceExplanations: [
        'Wrong: neither data broker nor data auditor is named among the roles the PDF adds.',
        'Wrong: custodian and steward are already taught for the SY0-701 (sp5m2); they are not new in the PDF.',
        'Correct: the PDF adds data operator and data subprocessor to the data roles under 3.3.',
        'Wrong: data guardian and data trustee are not roles named in the PDF.',
      ],
    },
  ],
};
