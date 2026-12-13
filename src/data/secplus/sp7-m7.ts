import type { Module } from '../../lib/types';

/**
 * Optional SY0-801 lesson (outside the SY0-701 scope). Written from the
 * pre-launch objectives draft v2.0; original wording, no check enters any
 * question bank, boss, mock or placement pool.
 */
export const SP7M7: Module = {
  id: 'sp7m7',
  sectionId: 'sp7',
  title: 'Operaciones y gobierno',
  minutes: 22,
  objectives: [
    'Explicar qué es un fail forward, cuándo puede ser aceptable frente a un backout plan y por qué el CAB sigue decidiendo',
    'Distinguir IPAM, CSPM, source code review y escaneo como formas de identificar vulnerabilidades, y usar el pentest report para priorizar',
    'Diferenciar un bounty program de una política de responsible disclosure y separar el reporte interno del externo',
    'Situar la fase de negotiation en la respuesta a incidentes y enumerar los factores que pesan en una decisión de extorsión',
    'Planificar la notificación a stakeholders, customers, law enforcement y organismos con reporte mandatory',
    'Usar MITRE ATT&CK, la Cyber Kill Chain y el Diamond Model como fuentes de referencia en una auditoría o evaluación',
    'Elegir el tipo de formación de concienciación, su canal de entrega y las métricas, incluido el personnel behavior risk scoring',
  ],
  blocks: [
    {
      t: 'callout',
      kind: 'warn',
      title: 'Fuera del SY0-701 · novedad del SY0-801',
      md: 'Esta lección forma parte del **complemento opcional sobre el SY0-801**. La preparación principal de Alertópolis sigue el SY0-701. El complemento resume cambios seleccionados de los **objetivos del SY0-801 publicados por CompTIA (v2.0)**. Leer la lección suma XP y progreso. Sus comprobaciones son opcionales y se quedan en la lección, fuera de la prueba de nivel, los jefes y el simulacro del SY0-701. Material independiente, sin afiliación con CompTIA.',
    },
    {
      t: 'p',
      md: 'Los objetivos de operaciones y gobierno del borrador del 801 se parecen mucho a los del 701, y ahí está la trampa: conviene leerlos buscando **lo que se añade o cambia de sitio**, no lo que ya sabes. Esta lección recorre cinco cosas: el **fail forward** dentro de la gestión de cambios, tres formas de identificar vulnerabilidades que el borrador pone junto al escaneo (IPAM y CSPM son nuevas; la source code review amplía el SAST que viste en sp4m4) y dónde coloca ahora el bounty y el responsible disclosure, la fase de **negotiation** en la respuesta a incidentes, los marcos **MITRE ATT&CK**, Cyber Kill Chain y Diamond Model como fuentes de referencia en las auditorías, y cómo medir la concienciación mirando el comportamiento de las personas. Las bases (CAB, backout plan, severidad, fases del incidente, formación inicial y recurrente) están en las lecciones del 701 enlazadas al final; aquí solo se construye encima.',
    },
    { t: 'h', text: 'Gestión de cambios: el fail forward' },
    {
      t: 'p',
      md: 'En el 701 aprendiste que un cambio serio pasa por un **change advisory board (CAB)**: un comité con operaciones, seguridad y negocio que revisa el análisis de impacto, los resultados de las pruebas y el **backout plan**, y aprueba, rechaza o pospone. Eso no cambia. Entre los elementos del proceso, el borrador del 801 nombra el **fail forward**, la alternativa al retroceso: cuando el cambio sale mal, en vez de **deshacerlo** (backout), se **sigue hacia delante** aplicando una corrección encima del estado ya cambiado.',
    },
    {
      t: 'p',
      md: 'Piensa en una migración de base de datos que ya ha transformado la mitad de las tablas. Volver atrás exigiría restaurar una copia y perder las transacciones de las últimas horas, y eso puede ser más caro y arriesgado que arreglar el defecto concreto que ha aparecido. Ahí un fail forward tiene sentido. Las condiciones que suelen justificarlo son estas:',
    },
    {
      t: 'list',
      items: [
        '**Revertir es peor que corregir**: el backout implica pérdida de datos, un riesgo de integridad o un tiempo de recuperación mayor que el de la corrección.',
        '**El fallo está acotado y entendido**: se conoce la causa y la corrección es pequeña y probada en un entorno de pruebas. «No sabemos qué ha pasado, pero sigamos» nunca es fail forward, es improvisación.',
        '**Hay autoridad y margen**: la decisión la toma quien el proceso designó (a menudo el change owner con el CAB, o un procedimiento de cambio de emergencia ya aprobado) y cabe dentro de la maintenance window.',
        '**Queda rastro**: se documenta lo que se hizo, se actualizan diagramas y procedimientos, y el cambio corregido entra en el control de versiones como cualquier otro.',
      ],
    },
    {
      t: 'p',
      md: 'Ojo con la lectura contraria: el fail forward **no sustituye** al backout plan. El plan de reversión sigue siendo la opción por defecto y lo que el comité exige ver antes de aprobar; el avance con corrección es una decisión **tomada y justificada en el momento**, normalmente prevista como contingencia en la propia solicitud de cambio. Si tu respuesta a un fallo sistémico en un servidor crítico, con causa desconocida, es seguir adelante sin plan, estás al revés de lo que el proceso protege.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Cómo podría plantearse',
      md: 'Un enunciado del tipo «el cambio falla a mitad y revertir pondría en riesgo los datos ya migrados» apunta al **fail forward**; uno donde la causa es desconocida y hay una copia reciente apunta al **backout**. Fíjate siempre en si el enunciado dice que el fallo está entendido y acotado.',
    },
    { t: 'h', text: 'Vulnerabilidades: cómo se identifican, se priorizan y se reportan' },
    {
      t: 'p',
      md: 'El escaneo sigue siendo la base, pero tiene un límite evidente: **solo escanea lo que le dices que escanee**. El borrador del 801 coloca junto a él tres formas de identificar problemas que cubren puntos ciegos distintos.',
    },
    {
      t: 'table',
      headers: ['Método', 'Qué descubre', 'Qué no ve', 'Ejemplo (ficticio)'],
      rows: [
        [
          '**Scanning**',
          'Fallos conocidos y versiones desactualizadas en activos del alcance',
          'Activos que no conoces; errores de lógica; configuración cloud',
          'Un escaneo mensual que solo cubre las subredes de su lista',
        ],
        [
          '**IPAM** (IP address management)',
          'Qué direcciones, subredes y asignaciones DHCP/DNS existen realmente, y cuáles no están inventariadas',
          'Vulnerabilidades en sí; solo dice «esto existe y aquí»',
          'Una subred olvidada con equipos que nadie escanea',
        ],
        [
          '**CSPM** (cloud security posture management)',
          'Desviaciones de configuración en la nube frente a una línea base: almacenamiento público, reglas abiertas, permisos excesivos',
          'Vulnerabilidades dentro de una aplicación; cargas de trabajo no cloud',
          'Un contenedor de almacenamiento que pasa a ser público tras un cambio',
        ],
        [
          '**Source code review**',
          'Fallos de lógica y de programación antes de desplegar, a mano o con herramientas de análisis estático',
          'Problemas de entorno o de configuración en producción',
          'La revisión de una herramienta propia de gestión de atraques',
        ],
      ],
    },
    {
      t: 'p',
      md: 'La idea que une las tres filas que acompañan al escaneo es que **un escáner solo audita una lista**. IPAM te ayuda a que la lista esté completa (un activo desconocido no se parchea), CSPM vigila de forma continua una superficie que cambia con cada clic en una consola cloud, y la revisión de código llega a la causa antes de que haya algo desplegado que escanear. Para **priorizar**, la severity assessment (una puntuación tipo CVSS combinada con el contexto del activo) se complementa con la **revisión del informe de una prueba de intrusión**: un fallo de severidad media que el equipo de pentest logró **encadenar** con otros hasta alcanzar un sistema crítico merece más prioridad que su puntuación aislada, porque demuestra explotabilidad real en tu entorno.',
    },
    {
      t: 'p',
      md: 'En el reporte, el borrador distingue lo **interno** (hallazgos que viajan por el proceso normal de remediación, verificación e informe a la dirección) de lo **externo**, donde entran dos conceptos que se confunden a menudo. Un **bounty program** es una oferta **de pago**: la organización recompensa a investigadores independientes por hallazgos válidos, con alcance y reglas publicados. Una política de **responsible disclosure** es el marco que dice **cómo** se informa de una vulnerabilidad, a qué canal, qué compromiso hay de no emprender acciones legales contra quien actúa de buena fe, en qué plazo se responde y cuándo se hace público el detalle. Puede existir una política de divulgación **sin** recompensa; un programa de recompensas serio **necesita** una política de divulgación. El bug bounty y el responsible disclosure program ya están en el 701 (sp4m4, «Gestión de vulnerabilidades I: identificación», donde también se comparan con el pentest); el borrador los coloca en el reporte externo.',
    },
    { t: 'h', text: 'Respuesta a incidentes: negotiation y notificación' },
    {
      t: 'p',
      md: 'El borrador del 801 incluye en la lista de actividades de respuesta dos elementos que el 701 no nombra como tales: **negotiation**, entre la contención y la erradicación/recuperación, y **notification/external reporting** como actividad separada. El caso típico de la fase de negotiation es la extorsión: ransomware o robo de datos con amenaza de publicación, y un atacante que pide un pago. Lo primero que hay que fijar es **quién decide**: no es el analista del SOC ni, por sí sola, la persona responsable de TI. La decisión recae en la dirección, con asesoría **legal**, y suele involucrar a la aseguradora, a especialistas externos en negociación y a las **fuerzas del orden**. El analista aporta hechos, no cierra tratos.',
    },
    {
      t: 'p',
      md: 'Tampoco hay una respuesta única, y la recomendación habitual de las autoridades es **no pagar**: pagar no garantiza recuperar los datos, no garantiza que no se publiquen o revendan, financia al atacante y te marca como cliente dispuesto. Aun así, la decisión de una organización concreta se apoya en factores que tienes que saber enumerar:',
    },
    {
      t: 'list',
      items: [
        '**Capacidad de recuperación**: si las copias de seguridad se restauran dentro del RTO, el argumento económico para pagar se debilita mucho.',
        '**Exfiltración previa**: si los datos ya salieron (doble extorsión), pagar no los devuelve; la notificación a afectados puede seguir siendo obligatoria según la normativa.',
        '**Marco legal y sanciones**: algunos pagos pueden estar restringidos o ser ilegales según quién sea el beneficiario, y por eso se consulta antes a asesoría jurídica y a las autoridades.',
        '**Cobertura del seguro**: la póliza puede imponer condiciones, avisos previos o contratar a sus propios especialistas.',
        '**Impacto en servicios esenciales o en seguridad de las personas**: cambia el peso de cada riesgo, pero no elimina los anteriores.',
        '**Fiabilidad del adversario y evidencia**: una conversación con el atacante también sirve para verificar qué tiene realmente, siempre desde un canal controlado y conservando cada mensaje como evidencia.',
      ],
    },
    {
      t: 'p',
      md: 'La **notificación y el reporte externo** se divide en cuatro destinatarios. Los **stakeholders** internos y socios (dirección, legal, comunicación, recursos humanos, proveedores afectados); los **customers** o personas cuyos datos se vieron afectados, que reciben un mensaje claro sobre qué ocurrió, qué datos y qué pueden hacer; las **fuerzas del orden**, cuya implicación temprana ayuda con la atribución y a veces con la recuperación; y los **organismos con reporte mandatory** (reguladores sectoriales, autoridades de protección de datos, obligaciones contractuales), cuyos plazos y umbrales dependen de la jurisdicción y del sector, y que por eso los fija el equipo legal, no el analista. Todo esto se prepara en la fase de preparation: plantillas de mensaje, lista de contactos, una única voz portavoz y quién autoriza cada comunicación.',
    },
    {
      t: 'callout',
      kind: 'story',
      title: 'Autoridad Portuaria de Halden · caso de ejemplo',
      md: '*Caso inventado para practicar, no un hecho del puerto.* Imagina que una organización portuaria recibe de madrugada una nota de extorsión después de que varios sistemas queden cifrados. El equipo de respuesta ya ha contenido el incidente, y TI confirma que las copias se restauran dentro del RTO, aunque hay indicios de que parte de los datos salieron antes del cifrado. El analista de guardia **no responde** al atacante: pasa la nota, con la evidencia, a la dirección. La dirección, asesorada por legal y por la aseguradora, avisa a las fuerzas del orden, decide no pagar porque puede restaurar, y pone en marcha la notificación a las personas afectadas y a los organismos que exigen reporte, mientras continúa la erradicación. La **negotiation**, aquí, fue sobre todo tiempo bien usado y decisiones tomadas por quien le correspondía.',
    },
    { t: 'h', text: 'Auditorías: ATT&CK, Kill Chain y Diamond Model como referencias' },
    {
      t: 'p',
      md: 'En la sección de auditoría y evaluación, el borrador del 801 lista, dentro de la recogida de datos (muestreo, cuestionarios, entrevistas, afirmaciones de la dirección), unas **fuentes de referencia**: **MITRE ATT&CK**, la **Cyber Kill Chain** y el **Diamond Model of Intrusion Analysis**. No son normas contra las que se certifique una organización; son **vocabularios compartidos** que permiten comparar lo que dices que haces con lo que hace un adversario. En la ruta de inteligencia de amenazas de esta aplicación tienes cada uno por separado; aquí interesa el uso en una evaluación.',
    },
    {
      t: 'list',
      items: [
        '**MITRE ATT&CK** — catálogo de tácticas y técnicas observadas. En un gap analysis sirve para mapear qué técnicas cubren tus detecciones y controles y cuáles quedan sin cobertura, o para clasificar los hallazgos de un pentest con un lenguaje común.',
        '**Cyber Kill Chain** — modelo de fases de una intrusión, de la preparación al objetivo. Permite preguntar en qué fase detecta, bloquea o interrumpe cada control, y dónde hay una fase sin ninguno.',
        '**Diamond Model** — relaciona cuatro elementos de cada evento: adversary, capability, infrastructure y victim. Ayuda al auditor o analista a decidir qué evidencia pedir y desde dónde pivotar de un evento a otros relacionados.',
      ],
    },
    {
      t: 'p',
      md: 'La clave de lectura es que **referencia no es requisito**. Si una auditoría usa ATT&CK, no dice que cada técnica deba estar bloqueada; dice que el equipo conoce qué cubre y qué acepta, y que puede justificarlo. Esa comparación entre estado actual y estado deseado es, además, la definición de **gap analysis**, uno de los tipos de engagement que el borrador lista junto a las auditorías internas y las evaluaciones externas.',
    },
    { t: 'h', text: 'Concienciación: tipos, canales y comportamiento' },
    {
      t: 'p',
      md: 'En el 701 la concienciación se trata como un programa que se mide por el **report rate** y que no castiga. El borrador del 801 lo ordena en cuatro tipos de formación, varios canales de entrega y un sistema de métricas que termina en el **personnel behavior risk scoring**.',
    },
    {
      t: 'table',
      headers: ['Tipo', 'Cuándo', 'A quién', 'Ejemplo'],
      rows: [
        ['**Initial / onboarding**', 'Al incorporarse, antes de dar accesos', 'Toda persona nueva', 'Política de uso, ruta de reporte y firma de acknowledgement'],
        ['**Ongoing**', 'De forma recurrente durante el año', 'Toda la plantilla', 'Microformaciones periódicas sobre amenazas actuales'],
        ['**Targeted**', 'Según el rol o el riesgo', 'Finanzas, administración de sistemas, directivos', 'Fraude de factura para cuentas por pagar; privilegios para administradores'],
        ['**Corrective**', 'Tras un incidente o un fallo repetido', 'Personas o equipos concretos', 'Sesión de refuerzo tras un clic en una simulación, sin sanción'],
      ],
    },
    {
      t: 'p',
      md: 'Los **canales de entrega** se eligen por alcance y coste: una plataforma **LMS** (learning management system) para cursos con seguimiento y certificación; **self-service portals** para consulta cuando la persona lo necesita; sesiones **one-to-one** para casos delicados, como la formación correctiva o directivos, y sesiones **one-to-many** para talleres y charlas. Casi nunca uno solo basta: el LMS da trazabilidad, el portal da disponibilidad, y la conversación personal es la que cambia hábitos concretos.',
    },
    {
      t: 'p',
      md: 'Para medir, se empieza con **metrics** simples (participación, finalización, tasa de reporte en simulaciones, tiempo hasta reportar) y se llevan a **informes para la dirección** que expliquen tendencias y riesgos, no listas de nombres. El paso nuevo es el **personnel behavior risk scoring**: puntuar el riesgo de personas o grupos combinando señales de comportamiento (resultados de simulaciones, reportes, incumplimientos de política, alertas de prevención de pérdida de datos, nivel de privilegio) para decidir **dónde enfocar la formación targeted o corrective**. Funciona mejor como herramienta de priorización que como veredicto: debe ser transparente, proporcionado, respetar la normativa laboral y de privacidad, y agregarse por equipos antes de llegar a la dirección. Un score usado para avergonzar o sancionar destruye la cultura de reporte que el 701 identifica como la mejor señal temprana.',
    },
    {
      t: 'callout',
      kind: 'tip',
      title: 'Qué llevarte',
      md: 'Si el 801 te sale al paso: un cambio fallido puede resolverse con **fail forward** solo si el fallo está acotado y la decisión está autorizada; **IPAM** completa la lista de activos y **CSPM** vigila la configuración cloud; la **negotiation** la decide la dirección con legal, no el SOC; y **ATT&CK**, Kill Chain y Diamond Model son referencias, no requisitos. El **behavior** de las personas se mide para enseñar mejor, no para castigar.',
    },
    {
      t: 'check',
      q: {
        optional: true,
        q: 'During a scheduled change, a database migration has already converted most tables when a small, well-understood defect appears. Rolling back would mean losing hours of transactions. Which action BEST fits the process?',
        choices: [
          'Skip the change advisory board and keep going without documenting anything',
          'Restore the last backup immediately, whatever the data loss',
          'Fail forward with a tested, authorized fix inside the window, and document it',
          'Abandon the change and tell users the service will remain degraded indefinitely',
        ],
        answer: 2,
        explain: 'A fail forward fits when the cause is understood, the fix is small and tested, reverting is more costly, and the decision is authorized and recorded. Skipping approval and documentation removes the controls the process exists for, and a blind restore ignores the cost the scenario describes.',
      },
    },
    {
      t: 'check',
      q: {
        optional: true,
        q: 'A team wants continuous detection of cloud storage that becomes publicly readable after a configuration change. Which capability is the BEST fit?',
        choices: [
          'Cloud security posture management (CSPM)',
          'A monthly credentialed scan of the office network',
          'IP address management (IPAM) of the on-premises subnets',
          'A one-off manual review of the application source code',
        ],
        answer: 0,
        explain: 'CSPM compares cloud configuration against a baseline continuously and flags drifts such as public storage. IPAM inventories addresses, a network scan covers a fixed scope, and a code review inspects application logic, none of which watches cloud settings.',
      },
    },
    {
      t: 'check',
      q: {
        optional: true,
        q: 'Which statement about a responsible disclosure policy and a bounty program is MOST accurate?',
        choices: [
          'A bounty program replaces the need for any separate disclosure policy or reporting rules',
          'A disclosure policy always pays researchers for every report, whether or not it is valid',
          'Both are limited to internal reporting by employees of the organization itself',
          'A disclosure policy sets how to report; a bounty adds payment for valid findings',
        ],
        answer: 3,
        explain: 'The policy sets channel, scope, good-faith protections and timelines, and it can exist without any payment. A bounty is the paid layer built on top of it. Neither is limited to employees, because both exist to receive external reports.',
      },
    },
    {
      t: 'check',
      q: {
        optional: true,
        q: 'An organization hit by ransomware is considering paying. Who should make the decision, and with what input?',
        choices: [
          'The on-call SOC analyst, as soon as the attacker sends the ransom terms and a deadline',
          'Senior leadership, advised by legal counsel and informed by the technical facts',
          'The attacker, who sets the deadline and the amount and decides what happens to the data',
          'The help desk, because it receives the first reports from affected users',
        ],
        answer: 1,
        explain: 'It is a business and legal decision taken by leadership with counsel, insurer and authorities, informed by technical facts such as restoration capability and data theft. An analyst supplies evidence but does not commit the organization.',
      },
    },
    {
      t: 'check',
      q: {
        optional: true,
        q: 'An assessor maps an organization’s detections to a catalogue of adversary tactics and techniques to show which ones have no coverage. Which reference source is being used, and for what?',
        choices: [
          'The Diamond Model, to prove compliance with a regulation',
          'The Cyber Kill Chain, to certify the organization against a standard',
          'MITRE ATT&CK, as a shared vocabulary for a gap analysis',
          'A bounty program, to measure employee behavior',
        ],
        answer: 2,
        explain: 'ATT&CK is the tactics-and-techniques catalogue that supports coverage mapping and gap analysis. These frameworks are references and not certifiable requirements, and the Diamond Model models events as adversary, capability, infrastructure and victim.',
      },
    },
    {
      t: 'check',
      q: {
        optional: true,
        q: 'A company combines simulation results, policy violations and privilege level into a score per team. What is the MOST appropriate use of that behavior risk score?',
        choices: [
          'Publish individual rankings of every employee to motivate people through peer pressure',
          'Use it as the only basis for disciplinary action against the highest-scoring people',
          'Replace all awareness training with a single annual course for the whole workforce',
          'Prioritize targeted training where risk is highest, with privacy safeguards',
        ],
        answer: 3,
        explain: 'Risk scoring is a prioritization tool for targeted and corrective training, ideally transparent, proportionate and aggregated. Public rankings and discipline-only use damage the reporting culture that early detection depends on.',
      },
    },
    {
      t: 'p',
      md: 'Antes de la tarea breve, la extorsión del ejemplo contada en cuatro minutos.',
    },
    {
      t: 'video',
      title: 'Una nota de extorsión, de madrugada',
      youtube: 'fgwIidduN64',
      poster: 'videos/operaciones-gobierno-poster.png',
      transcript: 'videos/operaciones-gobierno-transcript.txt',
    },
    {
      t: 'callout',
      kind: 'tip',
      title: 'Tarea breve',
      md: 'En tres líneas: quién decide, quién aporta hechos y a quién se notifica en una extorsión como la del ejemplo.',
    },
    {
      t: 'links',
      title: 'Complementa',
      items: [
        { label: 'Objetivos del SY0-801 publicados por CompTIA (v2.0)', href: 'https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/efe4d00ab0b7980a594b83edf67db802/CompTIA_Security__SY0-801_Exam_Objectives__2.0_.pdf' },
        { label: 'Change management: proceso, implicaciones técnicas y documentación', href: '/learn/sp1m5' },
        { label: 'Respuesta a incidentes: proceso, pruebas, RCA y threat hunting', href: '/learn/sp4m10' },
        { label: 'Auditorías, evaluaciones y penetration testing', href: '/learn/sp5m7' },
        { label: 'Gestión de vulnerabilidades I: identificación', href: '/learn/sp4m4' },
        { label: 'Concienciación: programa, phishing y comportamiento anómalo', href: '/learn/sp5m8' },
      ],
    },
  ],
  quiz: [
    {
      id: 'sp7m7q1',
      domain: 'General Security Concepts',
      cognitiveLevel: 'analyze',
      prompt: 'Halfway through an approved change, a critical server starts failing in ways nobody can explain yet. A verified backup from just before the change is available. What should the change team do?',
      choices: [
        'Fail forward by applying quick fixes until the server becomes stable again',
        'Execute the backout plan and restore the pre-change state from the backup',
        'Keep the change in place and wait for users to report which features broke',
        'Ask the CAB to approve the change again so the team can keep working on it',
      ],
      answer: 1,
      explain: 'A fail forward is only justified when the failure is understood and bounded and the fix is small and tested. With an unknown cause and a recent backup, the default backout plan is the right call. "Fixing as you go" without knowing the cause is improvisation, not fail forward.',
      choiceExplanations: [
        'Wrong: fail forward requires a known cause and a tested fix; applying fixes blindly to an unexplained failure is improvisation.',
        'Correct: with the cause unknown and a recent backup available, reverting through the backout plan is the expected, safest option.',
        'Wrong: leaving a critical server failing while waiting for user reports ignores the backout plan the change was approved with.',
        'Wrong: re-approval does not address the failure; the CAB already required a backout plan precisely for this situation.',
      ],
    },
    {
      id: 'sp7m7q2',
      domain: 'Security Operations',
      cognitiveLevel: 'apply',
      prompt: 'A monthly vulnerability scan covers only the subnets on its target list. An incident later reveals a forgotten subnet full of unpatched hosts that was never scanned. Which capability would BEST have prevented this blind spot?',
      choices: [
        'Cloud security posture management (CSPM)',
        'Manual source code review of internal tools',
        'A higher CVSS threshold for scan findings',
        'IP address management (IPAM)',
      ],
      answer: 3,
      explain: 'A scanner only audits the list it is given. IPAM shows which addresses, subnets and DHCP/DNS assignments really exist, including those missing from the inventory, so the scan list can be completed. CSPM is tempting but it watches cloud configuration, not on-premises address space.',
      choiceExplanations: [
        'Wrong: CSPM checks cloud configuration against a baseline; it does not discover forgotten on-premises subnets.',
        'Wrong: code review finds logic and programming flaws before deployment, not unknown network assets.',
        'Wrong: changing how findings are scored does nothing for hosts that are never scanned at all.',
        'Correct: IPAM reveals which subnets and assignments actually exist, so unlisted assets can be added to the scan scope.',
      ],
    },
    {
      id: 'sp7m7q3',
      domain: 'Security Operations',
      cognitiveLevel: 'analyze',
      prompt: 'A penetration test report shows the team chained a medium-severity vulnerability with two other weaknesses to reach a critical system. How should this finding affect remediation priority?',
      choices: [
        'Raise its priority, because the test proved real exploitability in this environment',
        'Keep its medium priority, because the CVSS base score has not changed at all',
        'Lower its priority, because it could only be exploited together with other flaws',
        'Ignore it until the next scheduled scan confirms the same vulnerability again',
      ],
      answer: 0,
      explain: 'Severity assessment combines a score such as CVSS with asset context, and the pentest report adds evidence: a medium flaw that was chained to a critical system deserves more priority than its isolated score. Keeping the base score as the only input ignores that demonstrated exploitability.',
      choiceExplanations: [
        'Correct: chaining to a critical system demonstrates real exploitability, which outweighs the isolated score.',
        'Wrong: the isolated score is only part of prioritization; context and pentest evidence must be considered too.',
        'Wrong: the chain is exactly what makes it dangerous; it led to a critical system in this environment.',
        'Wrong: the pentest already demonstrated the risk; waiting for a scan delays remediation without adding value.',
      ],
    },
    {
      id: 'sp7m7q4',
      domain: 'Security Operations',
      cognitiveLevel: 'understand',
      prompt: 'Which vulnerability identification method can find logic and programming errors in an in-house application BEFORE it is deployed?',
      choices: [
        'Network vulnerability scanning of the production servers',
        'IP address management of the data center address space',
        'Source code review, manually or with static analysis tools',
        'Cloud security posture management of the hosting account',
      ],
      answer: 2,
      explain: 'Source code review, by hand or with static analysis tools, reaches logic and programming flaws before anything is deployed. Scanning is the tempting option, but it needs a running asset and does not see logic errors.',
      choiceExplanations: [
        'Wrong: scanning targets deployed assets and known flaws; it misses logic errors and runs after deployment.',
        'Wrong: IPAM only shows which addresses and subnets exist; it does not find vulnerabilities in code.',
        'Correct: code review inspects the source itself, catching logic and programming errors before deployment.',
        'Wrong: CSPM watches cloud configuration drift, not vulnerabilities inside an application.',
      ],
    },
    {
      id: 'sp7m7q5',
      domain: 'Security Operations',
      cognitiveLevel: 'apply',
      prompt: 'After a ransomware attack, IT confirms backups can be restored within the RTO, but there is evidence that customer data was stolen before encryption. Which statement is MOST accurate for the extortion decision?',
      choices: [
        'Restorable backups mean no customer notification is needed, whatever the law says',
        'Paying would not return stolen data; notifying people may still be required',
        'Paying is now the safest option, because it guarantees the stolen data is deleted',
        'The SOC analyst should negotiate directly to keep the attackers from publishing',
      ],
      answer: 1,
      explain: 'In double extortion, paying does not bring back exfiltrated data or guarantee it will not be published or resold, and notification to affected people can remain mandatory under regulation. Restorable backups weaken the economic case for paying but do not erase the data theft.',
      choiceExplanations: [
        'Wrong: backups address availability, not the theft; notification duties depend on regulation, not on recovery.',
        'Correct: exfiltrated data cannot be "returned" by paying, and notification obligations may still apply.',
        'Wrong: payment guarantees nothing; attackers may still publish or resell the data, and payment funds them.',
        'Wrong: the analyst supplies facts; leadership decides with legal counsel, insurer and law enforcement.',
      ],
    },
    {
      id: 'sp7m7q6',
      domain: 'Security Operations',
      cognitiveLevel: 'apply',
      prompt: 'During a data breach, an analyst asks how many hours the company has to notify the data protection authority and which threshold applies. Who should determine this?',
      choices: [
        'The legal team, since deadlines depend on jurisdiction and sector',
        'The analyst, using the timeline in the most recent incident ticket',
        'The insurer, because its policy overrides any regulatory obligation',
        'Law enforcement, because they lead every external communication',
      ],
      answer: 0,
      explain: 'Mandatory reporting bodies impose deadlines and thresholds that depend on jurisdiction and sector, so the legal team sets them, not the analyst. Law enforcement is one recipient of notification, not the owner of all external communication.',
      choiceExplanations: [
        'Correct: mandatory reporting rules vary by jurisdiction and sector, which is why legal determines them.',
        'Wrong: the analyst provides facts; regulatory deadlines are a legal determination, not a ticket field.',
        'Wrong: a policy may add conditions, but it does not replace regulatory reporting obligations.',
        'Wrong: law enforcement is one of the notification recipients; it does not run regulatory reporting.',
      ],
    },
    {
      id: 'sp7m7q7',
      domain: 'Security Program Management & Oversight',
      cognitiveLevel: 'apply',
      prompt: 'An assessor walks through each stage of an intrusion, from preparation to the attacker reaching the objective, and asks at which stage each control detects or blocks activity. One stage has no control. Which reference source is being used?',
      choices: [
        'The Diamond Model of Intrusion Analysis',
        'A responsible disclosure policy',
        'A personnel behavior risk score',
        'The Cyber Kill Chain',
      ],
      answer: 3,
      explain: 'The Cyber Kill Chain models an intrusion as phases, so an assessment can ask where each control detects, blocks or disrupts, and where a phase has none. The Diamond Model is the tempting choice, but it relates adversary, capability, infrastructure and victim rather than ordering phases.',
      choiceExplanations: [
        'Wrong: the Diamond Model links four elements of an event to guide evidence and pivoting, not a sequence of stages.',
        'Wrong: a disclosure policy governs how external researchers report vulnerabilities, not control coverage.',
        'Wrong: behavior risk scoring prioritizes awareness training; it does not map controls to intrusion stages.',
        'Correct: the Kill Chain organizes an intrusion into phases, exposing a phase without any control.',
      ],
    },
    {
      id: 'sp7m7q8',
      domain: 'Security Program Management & Oversight',
      cognitiveLevel: 'apply',
      prompt: 'An employee has clicked the link in three consecutive phishing simulations. The awareness team wants to change this habit without damaging the reporting culture. Which approach is BEST?',
      choices: [
        'Ongoing microtraining sent to the whole workforce through the LMS',
        'A formal sanction recorded in the file after the third failed test',
        'Corrective training in a one-to-one session, without any sanction',
        'Onboarding training repeated, with a new acknowledgement signature',
      ],
      answer: 2,
      explain: 'A repeated failure calls for corrective training aimed at the specific person, and delicate cases such as corrective training suit one-to-one sessions, which change concrete habits. Punishment destroys the reporting culture, and ongoing training for everyone does not target the person who needs it.',
      choiceExplanations: [
        'Wrong: ongoing training is for all staff throughout the year; it does not target this individual\'s repeated failure.',
        'Wrong: sanctioning people undermines the reporting culture, the best early warning signal.',
        'Correct: corrective training follows a repeated failure, and one-to-one delivery suits sensitive cases.',
        'Wrong: onboarding is for new hires before access is granted, not a response to repeated simulation failures.',
      ],
    },
  ],
};
