import type { Module } from '../lib/types';

export const S1M3: Module = {
  id: 's1m3',
  sectionId: 's1',
  title: 'Niveles de CTI y la Sliding Scale',
  minutes: 13,
  objectives: [
    'Diferenciar inteligencia tactical, operational y strategic',
    'Asignar productos y audiencias a cada nivel',
    'Ubicar actividades en la Sliding Scale of Cyber Security',
  ],
  blocks: [
    {
      t: 'p',
      md: 'No existe «la» inteligencia: existe inteligencia **para alguien**. Lo que fija el nivel es **la pregunta que se responde y su horizonte temporal**; la audiencia de la tabla es la típica de cada nivel, orientativa, no la regla (un ingeniero de detección también consume inteligencia operational). La taxonomía clásica distingue tres niveles.',
    },
    {
      t: 'table',
      headers: ['Nivel', 'Audiencia', 'Pregunta típica', 'Productos', 'Horizonte'],
      rows: [
        [
          'Tactical',
          'SOC, detección, IR',
          '¿Qué bloqueo/detecto hoy?',
          'IOCs, reglas sobre indicadores concretos (YARA/Sigma/Snort que disparan con un hash, un dominio o una IP), feeds',
          'Horas–días',
        ],
        [
          'Operational',
          'Threat hunters, IR leads, CTI peers',
          '¿Cómo opera este grupo? ¿Qué campañas hay activas?',
          'Informes de campaña, análisis de TTPs, mapeos ATT&CK; la base para escribir reglas de comportamiento',
          'Semanas–meses',
        ],
        [
          'Strategic',
          'CISO, dirección, board',
          '¿Dónde invertimos? ¿Qué riesgo aceptamos?',
          'Assessments, tendencias, panorama de amenazas',
          'Meses–años',
        ],
      ],
    },
    {
      t: 'callout',
      kind: 'warn',
      title: 'El error clásico',
      md: 'Alimentar al board con listas de IOCs, o al SOC con geopolítica. Cada nivel responde preguntas distintas: **producto correcto para audiencia correcta** es la regla nº 1 de la diseminación (sección 5). Y no confundas el nivel con el equipo que lo usa: una regla que dispara sobre un IOC es producto tactical y caduca cuando el actor rota su infraestructura; una regla que dispara sobre lo que el grupo *hace* sale de inteligencia operational, porque exige conocer sus TTPs seguidos durante semanas o meses.',
    },
    { t: 'h', text: 'Sliding Scale of Cyber Security' },
    {
      t: 'p',
      md: 'La **Sliding Scale of Cyber Security** ordena las inversiones de seguridad en cinco categorías: **Architecture → Passive Defense → Active Defense → Intelligence → Offense**. Las categorías de la izquierda aportan la base con mejor retorno; las de la derecha solo rinden cuando las anteriores existen. Intelligence *multiplica* el valor de las demás, no las sustituye.',
    },
    {
      t: 'list',
      items: [
        '**Architecture** — diseñar y mantener sistemas defendibles: segmentación, hardening, parcheo.',
        '**Passive Defense** — protección sin operador en el bucle: firewalls, EDR/AV, filtrado.',
        '**Active Defense** — analistas en el bucle: monitorización, threat hunting, respuesta a incidentes.',
        '**Intelligence** — consumir y producir conocimiento del adversario para informar al resto.',
        '**Offense** — acciones legales de respuesta contra el adversario; terreno casi exclusivo de estados.',
      ],
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'Clasifica actividades en la escala: *parchear* = Architecture; *firewall/EDR* = Passive Defense; *hunting y monitorización* = Active Defense; *informes de actor* = Intelligence. La escala también argumenta por qué no empezar la casa por el tejado: intelligence sin arquitectura defendible aporta poco.',
    },
    {
      t: 'video',
      title: 'Niveles de CTI y Sliding Scale: el producto correcto para cada persona',
      youtube: 'FW0X9_djBv4',
      poster: 'videos/niveles-audiencia-poster.png',
      transcript: 'videos/niveles-audiencia-transcript.txt',
    },
    {
      t: 'check',
      q: {
        q: 'Threat hunting belongs to which category of the Sliding Scale of Cyber Security?',
        choices: ['Architecture', 'Passive Defense', 'Active Defense', 'Offense'],
        answer: 2,
        explain:
          'Hunting requires analysts in the loop actively searching for adversaries — the definition of Active Defense.',
      },
    },
    { t: 'h', text: 'La inteligencia habilita a otros equipos' },
    {
      t: 'list',
      items: [
        '**SOC** — priorización de alertas con contexto de actor y campaña.',
        '**IR** — saber *quién* probablemente es y qué hará a continuación cambia la contención.',
        '**Vulnerability management** — priorizar los CVEs que las amenazas reales explotan.',
        '**Red team** — emulación de adversarios basada en TTPs observados.',
        '**Dirección** — decisiones de inversión y riesgo basadas en el panorama real.',
      ],
    },
    {
      t: 'check',
      q: {
        q: 'Which product best serves a STRATEGIC consumer?',
        choices: [
          'A YARA rule pack for the latest loader used against the sector',
          'A quarterly assessment of espionage trends affecting the aerospace sector',
          'A list of 4,000 malicious IPs observed targeting aerospace firms this quarter',
          'A Sigma rule for suspicious PowerShell seen in recent sector intrusions',
        ],
        answer: 1,
        explain:
          'Strategic consumers decide investment and risk posture; they need trends and assessments, not technical indicators.',
      },
    },
  ],
  quiz: [
    {
      id: 's1m3q1',
      domain: 'Requirements',
      prompt:
        'A campaign report describing how an intrusion set conducts phishing, its tooling, and its targeting pattern across your sector is which level of intelligence?',
      choices: ['Tactical', 'Operational', 'Strategic', 'Technical'],
      answer: 1,
      explain:
        'Campaign/TTP analysis aimed at hunters and defenders is operational intelligence — between daily IOCs (tactical) and board-level trends (strategic).',
    },
    {
      id: 's1m3q2',
      domain: 'Requirements',
      prompt: 'The PRIMARY consumers of tactical intelligence are:',
      choices: [
        'The board of directors and executive leadership',
        'SOC analysts and detection engineering teams',
        'Regulators, auditors and compliance officers',
        'Procurement teams selecting security vendors',
      ],
      answer: 1,
      explain:
        'Tactical intelligence (IOCs and the indicator-based rules built from them) feeds day-to-day blocking and alerting — typically SOC and detection teams.',
    },
    {
      id: 's1m3q3',
      domain: 'Requirements',
      prompt:
        'Order the Sliding Scale of Cyber Security from foundation to apex:',
      choices: [
        'Passive Defense → Architecture → Intelligence → Active Defense → Offense',
        'Architecture → Passive Defense → Active Defense → Intelligence → Offense',
        'Intelligence → Architecture → Passive Defense → Active Defense → Offense',
        'Architecture → Active Defense → Passive Defense → Offense → Intelligence',
      ],
      answer: 1,
      explain:
        'Architecture, Passive Defense, Active Defense, Intelligence, Offense — left categories give the highest defensive return and enable the right.',
    },
    {
      id: 's1m3q4',
      domain: 'Requirements',
      prompt:
        'Deploying and tuning an EDR product that blocks known malware without analyst interaction is which Sliding Scale category?',
      choices: ['Architecture', 'Passive Defense', 'Active Defense', 'Intelligence'],
      answer: 1,
      explain:
        'Systems added to the architecture that provide protection without humans in the loop are Passive Defense.',
    },
    {
      id: 's1m3q5',
      domain: 'Requirements',
      prompt:
        'Why does a mature intelligence function provide limited value to an organization with no defensible architecture or monitoring?',
      choices: [
        'Because intelligence only produces real value for government agencies that conduct offensive operations',
        'Because intelligence multiplies other defensive functions; with none in place, nobody can act on it',
        'Because commercial feeds and analyst salaries cost more than most organizations can justify',
        'Because attackers deliberately avoid organizations that are known to run intelligence teams',
      ],
      answer: 1,
      explain:
        'Intelligence informs and amplifies other functions. Without architecture, passive and active defense, there is nobody to act on the intelligence.',
    },
    {
      id: 's1m3q6',
      domain: 'Requirements',
      prompt:
        'Your CISO asks: "Should we expand into a new market given the espionage activity there?" Which intelligence level should answer?',
      choices: ['Tactical', 'Operational', 'Strategic', 'None — this is not CTI'],
      answer: 2,
      explain:
        'Business-direction and risk-acceptance questions are strategic intelligence: trends, actor landscapes, and long-horizon assessments.',
    },
  ],
};
