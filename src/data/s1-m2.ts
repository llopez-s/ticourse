import type { Module } from '../lib/types';

export const S1M2: Module = {
  id: 's1m2',
  sectionId: 's1',
  title: 'Amenaza y riesgo',
  minutes: 22,
  objectives: [
    'Definir threat con sus tres componentes (intent, capability, opportunity) y distinguirla de adversary',
    'Saber qué necesita una organización para sacar partido de la threat intelligence',
    'Analizar un escenario: qué componente falta o cuál ha cambiado',
    'Explicar por qué el malware es una capability y no la amenaza',
    'Situar a CTI en el riesgo: el componente threat frente al componente vulnerability',
    'Explicar la ventaja del defensor sobre una cadena de intrusión',
  ],
  blocks: [
    {
      t: 'p',
      md: 'En la conversación de todos los días, «amenaza» es cualquier cosa mala que podría pasar. En CTI la palabra es más estrecha, y por eso más útil: te dice a qué adversarios dedicar colección, análisis y defensas. Esta lección la construye con el *whitepaper* de Robert M. Lee sobre la Sliding Scale y el **DHS Risk Lexicon** (el glosario de riesgo del Departamento de Seguridad Nacional de EE. UU., edición de 2010), y la conecta con el riesgo y con la **ventaja del defensor** que plantean Hutchins, Cloppert y Amin en su artículo de Lockheed Martin sobre la defensa guiada por inteligencia.',
    },

    // 2.1 ------------------------------------------------------------------
    { t: 'h', text: 'Qué es una threat (y para quién)' },
    {
      t: 'p',
      md: 'Lee lo formula así: los adversarios que son una amenaza para ti son los que tienen **opportunity, capability and intent** de hacerte daño. Los tres a la vez. Si falta uno, puedes estar ante un actor peligroso para otros o ante un problema futuro, pero hoy no es una amenaza para tu organización.',
    },
    {
      t: 'list',
      items: [
        '**Intent** (intención): el adversario quiere algo que tú tienes o que tú puedes darle. Dinero, propiedad intelectual, acceso a tus clientes, interrumpir tu servicio.',
        '**Capability** (capacidad): los medios para conseguirlo. Herramientas, exploits, infraestructura y gente que sabe usarlos contra un entorno como el tuyo.',
        '**Opportunity** (oportunidad): un camino real hasta ti y el momento de usarlo. Un sistema expuesto, personas a las que puede escribir, un proveedor conectado a tu red.',
      ],
    },
    {
      t: 'p',
      md: 'Fíjate en las dos palabras que más importan de la definición: **para ti**. La amenaza no es una propiedad del actor, como su nombre o su malware; es una relación entre ese actor y tu organización. El mismo grupo puede ser la mayor amenaza de un banco y no ser ninguna para un hospital que no tiene nada de lo que quiere ni ningún sistema que sepa atacar.',
    },
    {
      t: 'p',
      md: 'El DHS Risk Lexicon, pensado para el análisis de riesgo en general, separa dos términos que conviene no mezclar. Un **adversary** es un actor con intención de causar daño, y puede tener esa intención sin tener todavía la capacidad. Una **threat** (intencional) tiene las dos cosas: intención y capacidad. Para calcular el riesgo, el DHS estima la amenaza intencional como la probabilidad de que se produzca un ataque, y esa probabilidad depende justamente de la intención y de la capacidad. CTI añade el tercer componente, la oportunidad, porque no analiza el riesgo de un país o de un sector en abstracto, sino el de una organización concreta cuya exposición conoce (o debería conocer).',
    },
    {
      t: 'table',
      headers: ['Concepto', 'DHS Risk Lexicon (2010)', 'Tríada de CTI (Lee)'],
      rows: [
        ['Adversary', 'Actor con intención de hacer daño; puede no tener aún la capacidad', 'Sin definición propia; en la práctica, el actor que está detrás, sea o no una amenaza para ti'],
        ['Threat (intencional)', 'Intención **y** capacidad', 'Intención, capacidad **y** oportunidad contra tu organización'],
        ['Para qué se usa', 'Estimar la probabilidad de un ataque dentro del cálculo de riesgo', 'Decidir qué adversarios merecen tu colección, tu análisis y tus defensas'],
      ],
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen: lee qué marco cita la pregunta',
      md: 'Un actor con intención y capacidad pero sin ningún camino hasta ti **es una threat según el DHS** y **no es una amenaza para ti según la tríada de CTI**. Si el enunciado dice «according to the DHS Risk Lexicon», responde con intención + capacidad; si habla de la tríada o de amenaza para la organización, exige los tres componentes. La otra trampa: un actor con intención y **sin** capacidad es un *adversary*, no una *threat*, en los dos marcos.',
    },
    {
      t: 'check',
      q: {
        q: 'Under the intent/capability/opportunity triad, an actor has working ransomware and publicly states it targets your sector, but your only systems sit in an isolated, air-gapped facility with no remote access. Which component is missing?',
        choices: ['Intent', 'Capability', 'Opportunity', 'None — it is a threat'],
        answer: 2,
        explain:
          'Intent and capability exist, but without a path to reach you there is no opportunity, so the triad is incomplete (today). "None" would only hold under a definition that ignores opportunity, such as the DHS intent-plus-capability view.',
      },
    },

    // 2.1 (cont.) -----------------------------------------------------------
    { t: 'h', text: 'Lo que hace falta para usar threat intelligence' },
    {
      t: 'p',
      md: 'Lee define la **threat intelligence** como el conocimiento sobre el adversario: sus acciones en tu entorno, sus capacidades y sus TTPs (tácticas, técnicas y procedimientos). Y advierte que tenerla no basta: para sacarle partido, una organización necesita tres cosas.',
    },
    {
      t: 'list',
      ordered: true,
      items: [
        '**Saber qué adversarios son una amenaza para ella**, es decir, cuáles tienen oportunidad, capacidad e intención de hacerle daño. Eso exige conocerse primero: qué tiene expuesto, qué vale, quién se conecta a su red. Lee insiste en que, sin conocer la propia arquitectura, no se puede representar con exactitud el riesgo.',
        '**Poder actuar con ella.** Si nadie puede cambiar una regla, aplicar un parche o lanzar una búsqueda, la inteligencia se queda en un cajón.',
        '**Distinguir generar de consumir.** Generar inteligencia (recoger datos, analizarlos y producir una evaluación) es la categoría **Intelligence** de la Sliding Scale. Consumirla (cargar indicadores en el SIEM, cazar con las TTPs que otros describieron) es un papel de **Active Defense**. La lección `s1m3` lo desarrolla.',
      ],
    },
    {
      t: 'p',
      md: 'El orden no es casual. Si una organización recibe informes sobre decenas de grupos pero no sabe qué tiene expuesto ni qué le importa, no puede decidir cuál de esos grupos es una amenaza para ella: le falta lo primero, y ningún informe adicional lo suple. Comprar más fuentes antes de conocerse a sí misma solo añade ruido.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: tu primer día en Meridian',
      md: 'Imagina que, al ficharte, el CISO de Meridian Dynamics te pasa una carpeta con informes de fabricantes sobre grupos que atacan al sector aeroespacial. ¿Por dónde empiezas? No por el informe más alarmante, sino por Meridian: qué quiere un adversario de ella (los diseños del programa de propulsión), por dónde puede llegarle (los buzones de RR. HH. que reciben correo de cualquiera, los tres proveedores de ingeniería que se conectan por VPN) y quién puede actuar con lo que encuentres (el SOC, el equipo de respuesta). Con eso ya puedes leer la carpeta con un filtro: cada grupo se mide contra la intención, la capacidad y la oportunidad **frente a Meridian**, no frente al sector en general.',
    },
    {
      t: 'check',
      q: {
        q: 'Your SOC loads a vendor\'s list of indicators about a ransomware group into the SIEM and starts alerting on matches. In Lee\'s terms, what is the SOC doing?',
        choices: [
          'Generating intelligence, which belongs to the Intelligence category',
          'Consuming intelligence, which is a role of Active Defense',
          'Building Architecture, because the SIEM is part of the design',
          'Performing Offense, because it acts against the group\'s tooling',
        ],
        answer: 1,
        explain:
          'Applying indicators that someone else produced is consuming intelligence, an Active Defense role. Generating would mean collecting data and producing an assessment that fills a knowledge gap.',
      },
    },

    // 2.2 ------------------------------------------------------------------
    { t: 'h', text: 'Los tres componentes en escenarios' },
    {
      t: 'p',
      md: 'Las preguntas sobre la tríada casi nunca piden recitarla: describen una situación y preguntan qué componente **falta** o qué componente **ha cambiado**. La tabla resume seis casos. El primero es de Meridian; los demás son otros casos, sin relación con la campaña.',
    },
    {
      t: 'table',
      headers: ['Escenario', 'Intent', 'Capability', 'Opportunity', 'Lectura'],
      rows: [
        ['Meridian: EMBER FOX bombardea a Meridian con spearphishing', 'Sí', 'Sí (correos preparados, adjuntos maliciosos)', 'Sí (buzones que reciben correo de fuera)', 'Amenaza completa'],
        ['Otro caso: sale un exploit público para un software que la empresa no usa', 'Indiferente', 'No contra esa empresa (no tiene ese software)', 'No', 'No es una amenaza para esa empresa; lo sería si adoptara ese software'],
        ['Otro caso: un grupo proclama en un foro que odia al sector, sin herramientas ni intrusiones conocidas', 'Sí', 'No', 'Indiferente', '*Adversary*, no *threat*'],
        ['Otro caso: un grupo de robo de datos entra en sus víctimas por el portal de un programa de nóminas; la empresa migra sus nóminas a ese programa', 'Sí (ya atacaba al sector)', 'Sí (sin cambios)', 'Aparece', 'Cambia la oportunidad: la empresa ha abierto el camino'],
        ['Otro caso: un grupo de espionaje interesado en los diseños de una empresa estrena un implante para el sistema que antes no sabía atacar', 'Sí (sin cambios)', 'Aparece', 'Sí', 'Cambia la capacidad'],
        ['Otro caso: un grupo de extorsión que solo publicaba víctimas del comercio empieza a publicar empresas de logística', 'Aparece', 'Sí', 'Sí', 'Cambia la intención: el sector entra en sus objetivos'],
      ],
    },
    {
      t: 'p',
      md: 'Tres ideas para razonar con la tabla. Primera: **la intención es contra ti**, no hostilidad en general; un grupo furioso con todo el mundo que nunca ha mirado a tu sector no tiene intención contra ti. Segunda: **la capacidad tiene que encajar con tu entorno**; un ransomware excelente para un sistema que no tienes no es capacidad contra ti. Tercera: la intención y la capacidad son del adversario, pero **la oportunidad depende de los dos lados**: el actor puede encontrar un camino nuevo, y tú puedes abrirlo (un servicio expuesto, un proveedor conectado) o cerrarlo.',
    },
    {
      t: 'p',
      md: 'Un matiz que es **criterio del curso**, no parte de la definición: en la práctica, una forma útil de verlo es que los componentes tienen grado. Una intención clara con una capacidad pobre y poca oportunidad se vigila por si alguno de los componentes crece. Pero la definición de Lee es conjunta: amenaza es el adversario que tiene **a la vez** intención, capacidad y oportunidad. En el examen, razona con la definición y pregunta qué componente **falta** contra ti.',
    },
    {
      t: 'callout',
      kind: 'tip',
      title: 'Criterio práctico del curso: dónde mirar cada componente',
      md: 'Una forma útil de buscar evidencias, que es un criterio del curso y no parte de la definición: la **intención** se lee en la victimología (a quién ha atacado el actor y qué se ha llevado) y en sus objetivos declarados; la **capacidad**, en las herramientas y técnicas vistas en intrusiones reales; la **oportunidad**, en tu propia exposición (inventario, superficie externa, proveedores, personas a las que se puede engañar). Ayuda a razonar, pero en el examen la respuesta sale de la definición de la tríada, no del tipo de evidencia.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen: falta frente a cambia',
      md: 'Lee el verbo. «Which component is **missing**?» pide el que no está. «Which component **changed**?» o «what MOST directly explains that the group is now a threat?» pide el que se ha movido, aunque los otros dos ya estuvieran. Si el enunciado insiste en que el actor no ha cambiado nada y lo nuevo lo ha hecho la víctima (abrir un servicio, contratar un proveedor), lo que se ha movido es la oportunidad. La trampa es elegir capability porque el sistema nuevo es «lo que el actor ataca»: esa capacidad ya la tenía.',
    },
    {
      t: 'check',
      q: {
        q: 'An espionage group has long sought your satellite designs but had no way to compromise the Linux servers that store them. A new report shows the group now deploys a working Linux implant. Your exposure is unchanged. Which component changed?',
        choices: ['Intent', 'Capability', 'Opportunity', 'Consequence'],
        answer: 1,
        explain:
          'The intent was already there and the servers were already reachable; what is new is the means to compromise them. Opportunity is the tempting answer, but nothing changed on the path to your servers.',
      },
    },

    // 2.3 ------------------------------------------------------------------
    { t: 'h', text: 'El malware no es la amenaza' },
    {
      t: 'p',
      md: 'Corolario directo de la tríada: **el malware es una capability**, una herramienta. La amenaza es el **adversario humano** que la usa con una intención y que ha encontrado una oportunidad. Lee describe la Active Defense como analistas que se enfrentan a adversarios capaces de adaptarse, personas al otro lado del teclado; por eso CTI estudia actores y comportamientos, no solo ficheros. Quitar un fichero elimina una herramienta; la persona que lo puso, con su intención y su camino de entrada, sigue ahí y puede traer otra.',
    },
    {
      t: 'table',
      headers: ['Si crees que la amenaza es…', 'Tu pregunta', 'Tu acción típica'],
      rows: [
        ['El fichero', '¿Lo detecta el antivirus?', 'Bloquear el hash, borrar el fichero y cerrar el caso'],
        ['El actor', '¿Quién lo puso, para qué y por dónde entró?', 'Buscar el resto de la intrusión, anticipar su siguiente paso y vigilar sus comportamientos'],
      ],
    },
    {
      t: 'p',
      md: 'En Meridian, `winhlp.exe` en el equipo de ingeniería ENG-WS-041 es una capability. Borrarlo no contesta a lo que de verdad importa: quién lo dejó allí, qué buscaba en un equipo del programa de propulsión y por qué camino volverá. Además, la misma familia de malware puede estar en manos de muchos actores con intenciones distintas; el fichero, por sí solo, no te dice cuál de ellos es tu amenaza.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'Trampa clásica: «un malware muy sofisticado es una amenaza alta». La sofisticación habla de la **capacidad**; sin intención y oportunidad contra ti, no hay amenaza para ti. Si la pregunta es por qué el malware por sí solo no es la amenaza, la respuesta es que es una capability y la amenaza es el adversario que la opera; no tiene nada que ver con que el EDR lo bloquee o con que tenga nombre de firma.',
    },
    {
      t: 'check',
      q: {
        q: 'Your sandbox flags a new ransomware strain taken from a public sample feed. Nothing links it to any intrusion or actor in your environment. Under the triad, which statement BEST describes it?',
        choices: [
          'It is a threat to you, because it can encrypt your systems',
          'A capability only; a threat also needs an actor with intent and opportunity',
          'It is a vulnerability, because your systems could run it',
          'It is a risk, because it has both a likelihood and a consequence',
        ],
        answer: 1,
        explain:
          'A strain on its own is a tool, that is, capability. Whether it becomes a threat depends on an actor who wants to harm you and has a way in. Calling it a threat because it "can encrypt" confuses capability with the whole triad.',
      },
    },

    // 2.4 ------------------------------------------------------------------
    { t: 'h', text: 'Riesgo: dónde entra CTI' },
    {
      t: 'p',
      md: 'El DHS Risk Lexicon define el **risk** como la posibilidad de un resultado no deseado, determinada por su **probabilidad** y sus **consecuencias**. En su forma extendida, el riesgo es una función de tres componentes:',
    },
    {
      t: 'p',
      md: '**Risk = f(threat, vulnerability, consequence)**',
    },
    {
      t: 'p',
      md: 'El mismo glosario añade que el riesgo se da en los niveles estratégico, operacional y táctico, una idea que retoma la lección `s1m3`. Para las amenazas intencionales, el componente *threat* se estima como la probabilidad de un ataque, y esa probabilidad depende de la intención y la capacidad del adversario. Ahí entra CTI: aporta evidencia sobre quién existe, qué quiere, cómo opera y si puede llegar a ti.',
    },
    {
      t: 'p',
      md: 'Hutchins, Cloppert y Amin lo explican desde la defensa. Las herramientas convencionales, como los IDS (sistemas de detección de intrusiones) y el antivirus, se centran en el componente **vulnerability** del riesgo: buscan el fallo y el fichero malo, sin importar quién está detrás. La **defensa guiada por inteligencia** (*intelligence-driven defense*) mitiga además el componente **threat**: conocer al adversario, sus campañas y sus indicadores permite defenderse de un actor concreto y no solo tapar agujeros uno a uno.',
    },
    {
      t: 'table',
      headers: ['Componente', 'Pregunta', 'Quién suele aportarlo (criterio práctico del curso)'],
      rows: [
        ['Threat', '¿Quién querría atacarnos, cómo opera y puede llegar a nosotros?', 'CTI'],
        ['Vulnerability', '¿Dónde somos débiles?', 'Gestión de vulnerabilidades, arquitectura'],
        ['Consequence', '¿Qué perderíamos si ocurre?', 'Negocio; el BIA (Business Impact Analysis)'],
      ],
    },
    {
      t: 'p',
      md: 'La tercera columna es una orientación del curso, no una regla de ninguna fuente. Lo que sí tiene fuente es la primera fila: CTI informa el componente threat.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: cientos de vulnerabilidades abiertas',
      md: 'Supongamos que el inventario de Meridian muestra cientos de vulnerabilidades pendientes y el equipo no da abasto. CTI no las arregla ni mide qué se perdería con cada una. Lo que aporta es la otra mitad: qué actores tienen intención contra el programa de propulsión, qué técnicas usan y por dónde entran. Si el actor que de verdad ataca a Meridian llega por correo dirigido a RR. HH., las defensas del correo y de los equipos de esos buzones suben en la lista, aunque su puntuación técnica sea menor que la de otro fallo que ningún actor relevante está usando.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: '«In the risk equation, what does CTI primarily inform?» → el componente **threat**. La trampa es *vulnerability*, porque CTI habla a menudo de vulnerabilidades explotadas; pero decir qué fallos usan los actores reales sigue siendo información sobre la amenaza. Y si la pregunta es qué atacan las defensas convencionales (IDS, antivirus) según Hutchins, la respuesta es el componente vulnerability.',
    },
    {
      t: 'check',
      q: {
        q: 'A company\'s defense consists of a patching program, an IDS and antivirus on every host, with no analysis of who targets it. According to Hutchins, Cloppert and Amin, which risk component does this defense mainly address?',
        choices: ['Threat', 'Vulnerability', 'Consequence', 'Likelihood'],
        answer: 1,
        explain:
          'The paper says conventional tools focus on the vulnerability component. Intelligence-driven defense adds the threat component, which this company does not cover.',
      },
    },

    // 2.5 ------------------------------------------------------------------
    { t: 'h', text: 'La ventaja del defensor' },
    {
      t: 'p',
      md: 'Circula una frase muy repetida: «el defensor tiene que acertar siempre; al atacante le basta con acertar una vez». Hutchins, Cloppert y Amin sostienen lo contrario. Una intrusión es una cadena de fases que el adversario tiene que **completar todas** para lograr su objetivo, y basta **una sola mitigación** en cualquiera de ellas para romper la cadena. Además, los adversarios repiten herramientas, infraestructura y forma de trabajar, y esa repetición **es un pasivo para ellos**: cada vez que reutilizan algo, el defensor que lo aprendió tiene una detección esperándolos. Su conclusión es que el atacante **no tiene una ventaja inherente**.',
    },
    {
      t: 'p',
      md: 'Ejemplo resuelto con la intrusión de Meridian del 2 de marzo de 2026, que la lección `s2m1` reconstruye fase a fase:',
    },
    {
      t: 'list',
      ordered: true,
      items: [
        'A las 09:41 UTC llega a RR. HH. el correo «Candidatura - Ingeniero de propulsion» con `CV_Ingeniero.zip`; dentro, un acceso directo disfrazado de PDF, `CV_Ingeniero.pdf.lnk`.',
        'Ese mismo día, en la estación de ingeniería ENG-WS-041, alguien abre el acceso directo, que lanza PowerShell oculto.',
        'PowerShell escribe `C:\\ProgramData\\winhlp.exe`, y a continuación se crea la tarea programada `WindowsUpdateCheck` para que ese programa arranque en cada inicio de sesión.',
        'Menos de un minuto después, `winhlp.exe` envía su primera señal (*beacon*) a su servidor de control, `update-svc-cdn.com`.',
      ],
    },
    {
      t: 'table',
      headers: ['Eslabón', 'Ocasión de cortarlo (ejemplos, no lo que hizo Meridian)'],
      rows: [
        ['El correo', 'Retener adjuntos comprimidos que contienen accesos directos; que RR. HH. sepa reconocer el truco y avisar'],
        ['La ejecución', 'Bloquear o alertar cuando un acceso directo lanza PowerShell oculto'],
        ['La persistencia', 'Alertar cuando aparece una tarea programada nueva que apunta a un ejecutable en `ProgramData`'],
        ['El control', 'Bloquear o vigilar en el proxy un dominio desconocido que recibe señales periódicas'],
      ],
    },
    {
      t: 'p',
      md: 'Cualquiera de esas medidas, por sí sola, habría impedido que la cadena llegara a su objetivo: un acceso persistente y controlado a un equipo del programa de propulsión. El adversario necesitaba que salieran bien las cuatro; el defensor, solo una. Y si el actor repite el truco del acceso directo con PowerShell en otra ocasión, un defensor que lo haya estudiado lo estará esperando.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'La ventaja del defensor se apoya en que **el adversario tiene que completar cada paso**: una mitigación rompe la cadena. Trampas: presupuestos mayores, la disuasión legal o que el atacante no pueda cambiar de herramienta. Y no confundas «romper la cadena» con «ya no hay nada que hacer»: una cadena cortada en el control frustra esa intrusión, pero lo que ya se ejecutó en el equipo sigue necesitando respuesta, y el actor puede volver con otra cadena.',
    },
    {
      t: 'callout',
      kind: 'tip',
      md: 'Esta idea se desarrolla en la sección 2: la **Kill Chain** pone nombre a cada fase (`s2m1`) y la matriz de **Courses of Action** ordena qué puedes hacer en cada una (`s2m2`).',
    },

    // Resumen ----------------------------------------------------------------
    { t: 'h', text: 'Resumen' },
    {
      t: 'list',
      items: [
        '**Threat** = intent + capability + opportunity **contra ti** (Lee). Si falta uno, no es una amenaza para tu organización hoy.',
        'DHS Risk Lexicon: un **adversary** puede tener intención sin capacidad; una **threat** tiene intención y capacidad. CTI añade la oportunidad porque mide a una organización concreta.',
        'Para usar threat intelligence: saber qué adversarios son amenaza para ti (conocerte primero), poder actuar y distinguir **generar** (Intelligence) de **consumir** (Active Defense).',
        'En los escenarios, distingue el componente que **falta** del que **cambia**. La oportunidad es el único que depende también de la víctima.',
        'El **malware es una capability**; la amenaza es el adversario humano que lo opera. Por eso CTI sigue actores y comportamientos.',
        '**Risk** = f(threat, vulnerability, consequence) (DHS). CTI informa el componente **threat**; las defensas convencionales atacan el de **vulnerability** (Hutchins et al.).',
        '**Ventaja del defensor:** el adversario tiene que completar cada fase; una mitigación rompe la cadena; su repetición es un pasivo; no tiene ventaja inherente.',
      ],
    },
  ],
  quiz: [
    {
      id: 's1m2q2',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-5'],
      prompt: 'Why is malware on its own NOT a threat?',
      choices: [
        'Because modern EDR blocks nearly all commodity malware automatically before it can execute',
        'Because malware is a capability; the threat is the human adversary operating it with intent',
        'Because malware only becomes a threat once an antivirus vendor has assigned it a signature name',
        'Because threats are defined by nation-state sponsorship, not by the tools they use',
      ],
      answer: 1,
      choiceExplanations: [
        'A control can affect the outcome of an incident. Its success rate is a separate question, and the scenario gives no evidence for a near-universal blocking rate.',
        'A tool describes what an actor can do. To apply the full model, ask what that actor wants and whether it has an opportunity in this particular setting.',
        'A vendor name makes references to a sample easier to compare. The underlying capability existed before anyone assigned a label.',
        'A financially motivated group can have intent, capability and opportunity without a state sponsor. Sponsorship helps characterize the actor.',
      ],
      explain:
        'Use the course model for an intentional adversary. A file tells you something about capability. Judging the threat to a specific organization also requires a reason to target it and an opportunity to act.',
    },
    {
      id: 's1m2q3',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'A hacktivist collective loudly announces a campaign against your industry and has defaced other companies\' sites with public exploit kits. Your only internet-facing service is a reachable but hardened, fully patched portal that none of those kits can exploit. Under the intent/capability/opportunity triad, which component is MISSING against your organization today?',
      choices: [
        'Intent: a motivation to target your organization',
        'Opportunity: a reachable path into your systems',
        'Capability: tools that work against your systems',
        'None: all three are present, so it is a threat',
      ],
      answer: 2,
      explain:
        'Lee defines a threat as an adversary with intent, capability and opportunity at the same time. Intent is announced and the portal is reachable, so a path exists; but kits that cannot exploit your hardened portal are not a capability against you. "None" is the trap: a loud campaign and an exposed service are not enough without a capability that fits your environment.',
    },
    {
      id: 's1m2q4',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-5'],
      prompt: 'In the risk equation, what does CTI primarily inform?',
      choices: [
        'The threat component: who could act against the organization',
        'The vulnerability component: where the organization is weak',
        'The consequence component: what the organization would lose',
        'The asset component: which systems and data the organization owns',
      ],
      answer: 0,
      choiceExplanations: [
        'Knowing which actors have a reason to target the organization helps the committee judge the plausibility of the scenario. The other inputs still matter for the final estimate.',
        'A technical assessment describes weaknesses in the environment. Intelligence can help prioritize those findings, but it does not replace the assessment.',
        'A business impact analysis estimates consequences such as lost production. An actor assessment alone cannot tell you the cost of a day of downtime.',
        'An inventory identifies systems, data and owners. The intelligence team uses that inventory to relate external reporting to the organization.',
      ],
      explain:
        'Imagine a committee asking who might cause harm, which conditions make that possible and what the business could lose. The distinctive contribution of threat intelligence is evidence about the actors, their objectives and their capabilities.',
    },
    {
      id: 's1m2q5',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-6'],
      prompt: 'The "defender\'s advantage" rests on which observation?',
      choices: [
        'Defenders usually have larger budgets and more staff than the attackers they face',
        'Law enforcement and the threat of prosecution deter most capable attackers from acting',
        'Attackers cannot change their tooling once defenders publish detection signatures',
        'An intrusion only succeeds if the adversary completes every one of its required steps',
      ],
      answer: 3,
      explain:
        'The adversary must complete each phase, so a single mitigation anywhere breaks the chain; adversary repetition then becomes a liability. The tooling option fails because adversaries can change tools; the advantage comes from the chain structure, not from attackers being stuck.',
    },
    {
      id: 's1m2q6',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'An espionage group has both custom implants and remote access to your supplier portal, but analysis shows your data has no value to its sponsor\'s collection goals. Under the triad, which component is missing?',
      choices: [
        'Opportunity: the access path into your environment',
        'Capability: the implants and tradecraft available',
        'Intent: the actor\'s motivation to target your data',
        'Attribution: confidence in who sponsors the actor',
      ],
      answer: 2,
      choiceExplanations: [
        'Existing access to the supplier portal already supplies the opportunity in the scenario. The question is whether collecting this information serves the group.',
        'The described technical resources are evidence of capability. Having those resources does not give the data value to the sponsor.',
        'The gap is the reason to pursue this particular data. The stated collection goals give the analyst evidence against current interest in it.',
        'Confidence in sponsorship describes how certain the assessment is. It is separate from the three conditions being assessed.',
      ],
      explain:
        'In the model used here, intent is specific to the target and objective. A group can be highly motivated to collect one kind of information and have little interest in another. Reassess the conclusion if its priorities change.',
    },
    {
      id: 's1m2q7',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'A group posts on forums that it wants to hurt aerospace companies, but it has no tooling and no known intrusions. According to the DHS Risk Lexicon, how is this group BEST described?',
      choices: [
        'As an adversary, but not as a threat, for lack of capability',
        'As a threat, because declared intent alone is sufficient',
        'As a risk, because it combines a likelihood with a consequence',
        'As a vulnerability, because it exposes the whole sector',
      ],
      answer: 0,
      explain:
        'The DHS lexicon allows an adversary to hold intent without capability; a threat has both. "Threat" fails because intent is only one of the two things DHS requires, and the triad would require opportunity as well.',
    },
    {
      id: 's1m2q8',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-4'],
      prompt:
        'A newly formed CTI team receives detailed vendor reports on 30 threat groups, but nobody has mapped what the company exposes or which assets matter most. Following Lee, what is missing FIRST?',
      choices: [
        'Further reports on the same 30 groups from additional vendors',
        'A platform that imports every indicator in the reports at once',
        'Attribution of each of the 30 groups to a sponsoring government',
        'Knowing its own environment, to judge which groups can harm it',
      ],
      answer: 3,
      choiceExplanations: [
        'Independent reporting can corroborate an external claim. Even perfect agreement among providers leaves the relevance to this company unresolved.',
        'A platform can reduce processing time. It cannot infer which business services the company depends on from a list of indicators alone.',
        'Sponsorship can illuminate motives in a specific assessment. Requiring a government sponsor for every group would also misclassify actors with other motivations.',
        'Understanding local priorities and exposure lets the team explain why a report matters here. For example, a supplier dependency may make one sector report especially relevant.',
      ],
      explain:
        'The number of reports tells you how much external information the team has. To prioritize it, connect the business functions and assets that matter locally to the actors and objectives described in those reports.',
    },
    {
      id: 's1m2q9',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'For a year a financially motivated group hit only retailers, always with the same toolset. It now starts leaking stolen files from aerospace suppliers. Your company, an aerospace supplier, has changed nothing in its exposure. Which component has MOST clearly changed for your company?',
      choices: [
        'Capability: the tools it uses',
        'Opportunity: your exposure',
        'Intent: whom it wants to hit',
        'Consequence: what you would lose',
      ],
      answer: 2,
      choiceExplanations: [
        'The tools are described as stable. A new sector in the victim list is weak evidence of a change in technical ability.',
        'The company has kept the same exposure. Nothing in the scenario establishes a new local opportunity.',
        'The choice of victims is evidence of a shift in targeting. It raises the relevance to this supplier without proving the group has selected this particular firm.',
        'A disclosure could cause harm, but estimating how much requires information about the business. The new evidence concerns victim selection.',
      ],
      explain:
        'Hold the stated facts constant and identify the new observation. The group now selects victims in the same sector as the company. That changes the assessment of target interest even if its financial motive is unchanged.',
    },
    {
      id: 's1m2q10',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-5'],
      prompt:
        'At another company, the risk committee gathers three inputs for next year\'s plan: a scanner\'s list of unpatched systems, a business impact analysis and a contribution from the new CTI team. Which contribution from the CTI team would BEST complete the risk picture?',
      choices: [
        'Which unpatched systems the scanner missed during its last run',
        'Which actors target the company, what they want and how they work',
        'How much each business process would lose in a week of outage',
        'Which commercial feeds carry the largest number of indicators today',
      ],
      answer: 1,
      choiceExplanations: [
        'Checking the completeness of a technical report could improve confidence in it. The committee would still lack an assessment of who is likely to act.',
        'A profile of relevant actors connects their goals and capabilities to the organization. That evidence helps the committee judge which scenarios deserve attention.',
        'A week of lost output is an impact estimate. The business analysis already covers that part of the decision.',
        'Indicator volume is a property of the information supply. A long list could describe activity unrelated to any service in the plan.',
      ],
      explain:
        'Check which part of the assessment is missing. The technical team has reported system conditions and the business has estimated impact. The committee still needs a reasoned judgment about the threat sources most relevant to those conditions.',
    },
    {
      id: 's1m2q11',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-6'],
      prompt:
        'At another company, a phishing email was opened and its payload ran and installed persistence, but the implant\'s first beacon was blocked at the proxy because its domain was already on a blocklist. Which statement BEST describes the outcome?',
      choices: [
        'The chain broke at command and control, yet the host still needs response',
        'The attacker won, since one successful step is all an attacker needs',
        'The defense failed, since a defense only counts if it stops delivery',
        'Nothing can be concluded until the actor behind it has been fully attributed',
      ],
      answer: 0,
      explain:
        'The adversary must complete every step, so one mitigation at command and control breaks the chain and denies the goal; what already ran on the host still has to be handled. "One step is enough" is the myth the defender\'s advantage rejects.',
    },
    {
      id: 's1m2q12',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-5'],
      prompt:
        'At another company, the SOC quarantines a known remote-access trojan on one laptop, deletes the file and closes the ticket. Why would a CTI analyst MOST likely argue that the case is not closed?',
      choices: [
        'The trojan\'s hash will change, so the quarantine rule will soon stop working',
        'The laptop must be reimaged, since deleting files never removes any malware',
        'The trojan must first be attributed to a government before the case can be closed',
        'The tool is gone, but whoever placed it may still have intent and a way back in',
      ],
      answer: 3,
      explain:
        'The trojan is a capability; the threat is the operator with intent and an access path, who may return with another tool. The hash option is true in general but answers a detection question, not who is behind the intrusion and whether they are still there.',
    },
    {
      id: 's1m2q13',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'A group that targets your sector routinely exploits one model of internet-facing file-transfer appliance, and your company runs that model exposed to the Internet. Under the triad, which single action would MOST directly remove the group as a threat to you?',
      choices: [
        'Buying a commercial feed that tracks the group\'s activity',
        'Taking out insurance that covers losses from a breach',
        'Taking the appliance off the Internet so the group cannot reach it',
        'Publishing a report that names the country behind the group\'s operations',
      ],
      answer: 2,
      explain:
        'The group\'s intent and capability are outside your control, but removing the exposed appliance removes its opportunity, so the triad is no longer complete. Insurance is the distractor that sounds like risk management: it lowers the consequence, not the threat.',
    },
  ],
};
