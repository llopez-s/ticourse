import type { Module } from '../lib/types';

export const S1M2: Module = {
  id: 's1m2',
  sectionId: 's1',
  title: 'Amenaza y riesgo',
  minutes: 11,
  objectives: [
    'Definir threat con sus tres componentes: intent, capability, opportunity',
    'Situar la contribución de CTI dentro de la ecuación de riesgo',
    'Explicar la ventaja del defensor (defender\'s advantage)',
  ],
  blocks: [
    {
      t: 'p',
      md: 'En lenguaje coloquial, «amenaza» es cualquier cosa mala. En CTI el término es preciso: una **threat** existe solo cuando coinciden tres componentes en un adversario: **intent** (intención hostil), **capability** (capacidad real de causar daño) y **opportunity** (la ocasión de ejercerla contra ti).',
    },
    {
      t: 'list',
      items: [
        '**Intent** — el adversario quiere algo de ti: dinero, propiedad intelectual, disrupción, posicionamiento estratégico.',
        '**Capability** — herramientas, exploits, infraestructura y habilidad operativa para lograrlo.',
        '**Opportunity** — superficie expuesta y momento: acceso posible a tus sistemas o personas.',
      ],
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Componentes en acción',
      md: 'Un exploit público para un software que **no usas**: capability sin opportunity → no es una threat para ti. Un grupo que detesta tu sector pero sin malware funcional: intent sin capability. Solo la combinación completa convierte a un actor en amenaza.',
    },
    {
      t: 'p',
      md: 'Corolario importante: **el malware no es la amenaza**. El malware es una *capability*, una herramienta. La amenaza es el **adversario humano** que la opera con una intención. Por eso CTI estudia actores y comportamientos (TTPs), no solo ficheros: el atacante puede cambiar de herramienta en horas, pero cambiar de *comportamiento* le cuesta mucho más.',
    },
    { t: 'h', text: 'Riesgo: dónde encaja CTI' },
    {
      t: 'p',
      md: 'Una formulación habitual: **risk = f(threat × vulnerability × consequence)**. CTI alimenta el factor *threat* con evidencia real — qué actores existen, a quién apuntan, cómo operan — y evita que la organización gaste defendiéndose de fantasmas mientras ignora a quien sí la tiene en su lista.',
    },
    {
      t: 'table',
      headers: ['Pregunta', 'Quién la responde'],
      rows: [
        ['¿Quién querría atacarnos y cómo opera?', 'CTI (threat)'],
        ['¿Dónde somos débiles?', 'Vulnerability management (vulnerability)'],
        ['¿Qué perderíamos si ocurre?', 'Negocio / BIA (consequence)'],
      ],
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: '**Threat = intent + capability + opportunity** cae directamente en preguntas. Practica identificar *cuál componente falta* en un escenario dado.',
    },
    {
      t: 'check',
      q: {
        q: 'An actor has working ransomware and publicly states it targets your sector, but your only systems are in an isolated, air-gapped facility with no remote access. Which threat component is missing?',
        choices: ['Intent', 'Capability', 'Opportunity', 'None — it is a threat'],
        answer: 2,
        explain:
          'Intent and capability exist, but without a path to reach you there is no opportunity — and thus no complete threat (today).',
      },
    },
    { t: 'h', text: 'La ventaja del defensor' },
    {
      t: 'p',
      md: 'Contra la narrativa de que «el atacante solo necesita acertar una vez», la realidad operativa favorece al defensor preparado: el adversario debe encadenar **muchos pasos en tu terreno** (delivery, ejecución, persistencia, C2, movimiento lateral…), y cada paso es una oportunidad de detección. CTI existe para explotar esa asimetría: conocer los pasos probables del adversario y sembrar detecciones en su camino.',
    },
    {
      t: 'callout',
      kind: 'tip',
      md: 'Esta idea se materializa en la sección 2 con la **Kill Chain** y la matriz de **Courses of Action**: un defensor solo necesita romper *un eslabón* para frustrar la intrusión.',
    },
  ],
  quiz: [
    {
      id: 's1m2q1',
      domain: 'Requirements',
      prompt: 'Which three components must coincide for a threat to exist?',
      choices: [
        'Malware, infrastructure, and a victim',
        'Intent, capability, and opportunity',
        'Vulnerability, exploit, and impact',
        'Actor, campaign, and indicator',
      ],
      answer: 1,
      explain:
        'The classic threat triad: hostile intent, real capability, and the opportunity to act against the target.',
    },
    {
      id: 's1m2q2',
      domain: 'Requirements',
      prompt: 'Why is malware on its own NOT a threat?',
      choices: [
        'Because modern EDR blocks nearly all commodity malware automatically before it can execute',
        'Because malware is a capability; the threat is the human adversary operating it with intent',
        'Because malware only becomes a threat once an antivirus vendor has assigned it a signature name',
        'Because threats are defined by nation-state sponsorship, not by the tools they use',
      ],
      answer: 1,
      explain:
        'Tools are capabilities. Threats require a human adversary with intent and opportunity — which is why CTI tracks actors and behaviors, not just files.',
    },
    {
      id: 's1m2q3',
      domain: 'Requirements',
      prompt:
        'A hacktivist collective loudly announces a campaign against your industry but has only ever performed website defacements using public tools, and your web presence is hosted by a hardened third party. CTI\'s most accurate characterization is:',
      choices: [
        'High threat: the intent is explicit and public, which is the decisive component',
        'No threat: hacktivists only deface websites and never cause material harm',
        'Limited threat today: strong intent, weak capability, little opportunity — monitor for changes',
        'Critical risk: intent, capability and opportunity are all present against your sector',
      ],
      answer: 2,
      explain:
        'Good CTI weighs each component honestly and keeps watching: intent without matching capability/opportunity is a limited (but not zero) threat.',
    },
    {
      id: 's1m2q4',
      domain: 'Requirements',
      prompt: 'In the risk equation, what does CTI primarily inform?',
      choices: [
        'The vulnerability factor',
        'The consequence factor',
        'The threat factor',
        'The asset value factor',
      ],
      answer: 2,
      explain:
        'CTI provides evidence about real adversaries — who, why, and how — which is the threat side. Vulnerabilities and consequences are owned by other functions.',
    },
    {
      id: 's1m2q5',
      domain: 'Requirements',
      prompt: 'The "defender\'s advantage" rests on which observation?',
      choices: [
        'Defenders usually have larger budgets and headcount than the attackers they face',
        'An intrusion requires many adversary steps inside terrain the defender controls and can instrument',
        'Law enforcement and the threat of prosecution deter most capable attackers',
        'Attackers cannot change their tooling quickly once defenders publish detection signatures for it',
      ],
      answer: 1,
      explain:
        'Every required step (delivery, execution, C2, lateral movement…) happens on defender-controlled terrain and is a detection opportunity. Breaking one link can defeat the chain.',
    },
    {
      id: 's1m2q6',
      domain: 'Requirements',
      prompt:
        'An espionage group has both custom implants and remote access to your supplier portal, but analysis shows your data has no value to its sponsor\'s collection goals. Which component is weakest?',
      choices: [
        'Opportunity: the access path into your environment',
        'Capability: the implants and tradecraft available',
        'Intent: the actor\'s motivation to target your data',
        'Attribution: confidence in who sponsors the actor',
      ],
      answer: 2,
      explain:
        'Capability and opportunity exist; what is missing is intent — your assets do not serve the actor\'s goals. Requirements analysis avoids overestimating such actors.',
    },
  ],
};
