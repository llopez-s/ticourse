import type { Module } from '../lib/types';

export const S1M3: Module = {
  id: 's1m3',
  sectionId: 's1',
  title: 'Niveles de CTI y la Sliding Scale',
  minutes: 24,
  objectives: [
    'Diferenciar inteligencia strategic, operational y tactical según JP 2-0 e INSA',
    'Explicar por qué el nivel lo fija la pregunta que se responde y no el equipo que la lee',
    'Asignar cada nivel a su audiencia típica según INSA (dirección, CIO/CISO, SOC/NOC)',
    'Ubicar actividades en las cinco categorías de la Sliding Scale of Cyber Security',
    'Distinguir generar inteligencia (Intelligence) de consumirla (Active Defense)',
  ],
  blocks: [
    {
      t: 'p',
      md: 'No existe «la» inteligencia en abstracto: existe inteligencia **para alguien que tiene que decidir algo**. Esta lección lo ordena de dos maneras: los **tres niveles** (strategic, operational y tactical), que dicen qué pregunta se responde y para qué decisión, y la **Sliding Scale of Cyber Security** de Robert M. Lee, que ordena las inversiones de seguridad y sitúa la inteligencia entre ellas. En el examen un mismo escenario puede pedirte el nivel de un producto y la categoría de la actividad que lo usa.',
    },

    // 3.1 Tres niveles
    { t: 'h', text: 'Tres niveles: de dónde vienen' },
    {
      t: 'p',
      md: 'Los niveles **strategic, operational y tactical** no nacieron en la ciberseguridad. Vienen de la doctrina militar estadounidense: el diccionario de términos del Departamento de Defensa (JP 1-02) y la doctrina conjunta de inteligencia, **JP 2-0 (2013)**, describen la inteligencia en esos tres niveles, igual que la guerra se planifica en tres niveles. En 2013, el grupo de trabajo de ciberinteligencia de la **INSA** (*Intelligence and National Security Alliance*) publicó *Operational Levels of Cyber Intelligence*, que adapta esas definiciones al ciberespacio y a las organizaciones civiles.',
    },
    {
      t: 'table',
      headers: ['Nivel', 'Qué ocurre en ese nivel (INSA)', 'Pregunta que responde', 'Ejemplos que da INSA'],
      rows: [
        [
          'Strategic',
          'Se fijan los objetivos de la organización',
          '¿Qué tenemos que otros quieren, cuánto vale y cómo lo protegemos?',
          'Un competidor que decide entrar en tu mercado; indicios de que un competidor o un gobierno extranjero ya obtuvo tu propiedad intelectual',
        ],
        [
          'Operational',
          'El adversario planifica sus campañas y construye sus capacidades',
          '¿Quién nos ataca, por qué, con qué y por dónde?',
          'Las tácticas, técnicas y procedimientos (TTPs) del adversario; la tendencia técnica de sus capacidades; indicios de que ha elegido una vía concreta para atacarte',
        ],
        [
          'Tactical',
          'Ocurren las acciones en la red',
          '¿Qué está pasando ahora en nuestros sistemas y qué hacemos?',
          'Alertas de host, detección por firmas o por comportamiento en el SOC',
        ],
      ],
    },
    {
      t: 'p',
      md: 'Cada nivel está definido por **lo que se decide o se hace en él**, no por el tipo de dato. INSA describe el táctico como el más reactivo; el operacional mira al adversario que planifica; el estratégico mira a la propia organización y lo que vale. Las fuentes de esta lección (JP 2-0 e INSA) usan **tres** niveles. Si en otro material ves un cuarto nivel, no viene de ellas.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: los tres niveles (supuesto en Meridian)',
      md: 'Meridian Dynamics (aeroespacial, 8.000 empleados) te acaba de fichar como su primera analista CTI. En el sector corren rumores de robo de diseños y el consejo está nervioso. Supón que te llegan tres preguntas:\n\n- El consejo quiere saber si el programa de propulsión interesa a terceros y cuánto se juega la empresa si esos diseños salen. Es **strategic**: «qué tenemos que otros quieren y cuánto vale».\n- El CISO quiere saber quién está atacando al sector aeroespacial, con qué métodos y por qué vía entra (por ejemplo, si una célula de spearphishing como EMBER FOX ha elegido el correo como vía). Es **operational**: campañas, TTPs, vía elegida.\n- El SOC tiene delante una alerta de un correo sospechoso y quiere saber si lo bloquea y qué más busca ahora mismo. Es **tactical**: una acción en la red, hoy.\n\nLos tres hablan del mismo adversario. Lo que cambia es la decisión que cada uno tiene que tomar.',
    },
    {
      t: 'check',
      q: {
        q: 'INSA lists "indications that an adversary has selected an avenue of approach for targeting your organization" as an example of which level of cyber intelligence?',
        choices: ['Tactical', 'Strategic', 'Operational', 'Technical'],
        answer: 2,
        explain:
          'INSA places the adversary\'s campaign planning, its capability trends and the attack path it has chosen at the operational level. Tactical is where actions in the network happen; strategic is about the organization\'s own objectives and what it has that others want.',
      },
    },

    // 3.2 El nivel lo fija la pregunta
    { t: 'h', text: 'El nivel lo fija la pregunta, no el equipo' },
    {
      t: 'p',
      md: 'La trampa más frecuente con los niveles es asignarlos por **quién** recibe el producto («lo lee el SOC, luego es táctico»). Las fuentes dicen otra cosa. **JP 2-0 (2013)** advierte que el nivel no va asociado al tamaño ni al tipo de unidad: medios que se consideran «estratégicos» apoyan operaciones tácticas, y una unidad sobre el terreno puede obtener información con valor estratégico. **INSA** añade que los niveles se **solapan** y que hay que sincronizarlos: lo que se aprende en uno alimenta a los otros. La regla práctica que sale de ahí: el nivel lo fija **la pregunta que se responde y la decisión que apoya**, no el equipo que firma ni el que lee.',
    },
    {
      t: 'p',
      md: 'Esto importa con las reglas de detección, que mezclan dos cosas que el examen separa. Por un lado está el **conocimiento**: saber cómo se comporta un grupo dentro de una red, qué técnicas repite y cómo cambian sus capacidades, seguido durante semanas o meses. INSA pone la revelación de los TTPs del adversario y las tendencias de sus capacidades entre los ejemplos de inteligencia **operational**. Por otro lado está la **acción**: que el SOC tenga una detección funcionando y responda cuando salta. INSA pone la detección por firmas **o por comportamiento** entre las acciones del nivel **tactical**. Las dos frases son ciertas a la vez.',
    },
    {
      t: 'table',
      headers: ['Lo que está en juego', 'Nivel', 'Por qué'],
      rows: [
        [
          'Conocer los TTPs de un grupo seguido en el tiempo (el material del que se escriben reglas de comportamiento)',
          'Operational',
          'INSA: TTPs y tendencias de capacidad del adversario son ejemplos operacionales',
        ],
        [
          'Ejecutar la detección en el SOC (por firma o por comportamiento) y responder a la alerta',
          'Tactical',
          'INSA: las acciones en la red, incluida la detección por firmas o comportamiento',
        ],
        [
          'Un indicador concreto (un dominio, una IP, un hash) que el SOC bloquea hoy',
          'Tactical',
          'Criterio del curso: responde a qué pasa ahora en la red y caduca cuando el adversario cambia de infraestructura',
        ],
        [
          'Un hallazgo táctico que revela qué activos busca el adversario',
          'Puede tener valor strategic',
          'JP 2-0: lo obtenido sobre el terreno puede tener valor estratégico',
        ],
      ],
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'La trampa típica',
      md: 'Si el enunciado pregunta qué **inteligencia necesita** alguien para escribir detecciones que sobrevivan a los cambios de infraestructura del grupo (cómo se comporta dentro, seguido durante meses), la respuesta es **operational**, aunque quien la pida sea una ingeniera de detección. Si pregunta qué **está haciendo** el SOC cuando su SIEM dispara una regla y un analista revisa la alerta, eso es una **acción tactical**. No contestes «tactical» solo porque aparece la palabra SOC, ni «operational» solo porque aparece la palabra comportamiento: mira si te preguntan por el conocimiento o por la acción.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: por qué caducan los bloqueos (ejemplo hipotético)',
      md: 'Imagina que una célula de phishing cambia de dominio y de servidor cada pocas semanas. El SOC de una empresa bloquea cada dominio el día que lo conoce, y cada bloqueo queda inútil en cuanto la célula se muda. Pedir «más indicadores, más rápido» no arregla nada: es más producto **tactical**, con la misma vida corta. Lo que hace falta es otra pregunta: **¿qué hace siempre la célula, use la infraestructura que use?** Responderla exige seguir sus campañas durante meses y describir sus técnicas, que es inteligencia **operational**. Con ese conocimiento se escriben detecciones de comportamiento; cuando luego el SOC las tiene activas y atiende sus alertas, esa ejecución vuelve a ser una acción **tactical**. Y si una de esas alertas revela que el intruso solo buscaba los planos de un programa concreto, el dato sube hasta la evaluación **strategic** del consejo.',
    },
    {
      t: 'check',
      q: {
        q: "A behaviour-based rule fires in the SOC's SIEM and the on-shift analyst triages the alert on the affected host. According to INSA, what level does this detection-and-response activity belong to?",
        choices: ['Strategic', 'Operational', 'Tactical', 'It has no level, because it is not intelligence'],
        answer: 2,
        explain:
          'INSA lists signature- or behaviour-based detection and host alerts among tactical actions: they happen in the network, now. The knowledge of the group\'s behaviour that the rule was written from is operational; running it and answering its alert is tactical.',
      },
    },

    // 3.3 Producto correcto para audiencia correcta
    { t: 'h', text: 'Producto correcto para audiencia correcta' },
    {
      t: 'p',
      md: 'INSA también dice quién suele leer cada nivel, y aquí hay un detalle que conviene memorizar porque contradice la intuición. La audiencia **strategic** es el consejero delegado, la dirección ejecutiva y el consejo de administración: quienes fijan los objetivos de la organización. INSA señala que el **CIO y el CISO normalmente no están en ese nivel**, porque no son quienes fijan esos objetivos. Su sitio es el nivel **operational**: planifican la defensa sabiendo quién ataca, por qué y con qué capacidades. La audiencia **tactical** son los centros de operaciones de red y de seguridad (**NOC** y **SOC**), que actúan sobre lo que pasa en la red.',
    },
    {
      t: 'table',
      headers: ['Nivel', 'Audiencia según INSA', 'Qué necesita recibir (ejemplos de INSA)', 'Horizonte orientativo (criterio del curso)'],
      rows: [
        [
          'Strategic',
          'Consejero delegado, dirección ejecutiva, consejo',
          'Quién quiere lo que tienes y qué ha conseguido ya: un competidor o un gobierno extranjero en tu mercado, robo de propiedad intelectual',
          'Meses–años',
        ],
        [
          'Operational',
          'CIO y CISO',
          'Tendencias de capacidad del adversario, sus TTPs, la vía de ataque que ha elegido',
          'Semanas–meses',
        ],
        [
          'Tactical',
          'NOC y SOC',
          'Alertas de host, detecciones por firma o comportamiento, lo que hay que bloquear o buscar ya',
          'Horas–días',
        ],
      ],
    },
    {
      t: 'p',
      md: 'Dos avisos. La columna de **horizonte** es un criterio práctico del curso, no un dato de INSA; igual que asignar formatos fijos a cada nivel (feed de indicadores, informe de campaña, evaluación de tendencias): ayuda, pero el nivel lo decide la pregunta que el producto responde. Y sobre la **relevancia**: entre los estándares de oficio analítico de la ICD 203 de la comunidad de inteligencia de EE. UU. está que el análisis sea **relevante para quien lo recibe**. Un producto excelente entregado al lector equivocado incumple ese estándar igual que uno mal razonado.',
    },
    {
      t: 'callout',
      kind: 'warn',
      title: 'El error clásico',
      md: 'Alimentar al consejo con listas de indicadores, o al SOC con análisis geopolítico. El consejo no puede decidir dónde invertir ni qué riesgo aceptar con una lista de direcciones IP; el SOC no puede bloquear nada con una evaluación de tendencias del sector. Cada nivel responde preguntas distintas: **producto correcto para audiencia correcta** es la regla nº 1 de la diseminación (la sección 5 la desarrolla). Y si te preguntan quién lee la inteligencia operacional según INSA, la respuesta es el **CIO/CISO**, no el consejo.',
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
          'Strategic consumers (in INSA\'s terms the CEO, executive leadership and the board) decide objectives, investment and risk; they need assessments of who wants what the organization has, not technical indicators or detection content.',
      },
    },

    // 3.4 Sliding Scale
    { t: 'h', text: 'La Sliding Scale of Cyber Security' },
    {
      t: 'p',
      md: 'La **Sliding Scale of Cyber Security** la publicó Robert M. Lee en 2015 en un *whitepaper* público. Ordena las acciones e inversiones de seguridad en cinco categorías, de izquierda a derecha: **Architecture → Passive Defense → Active Defense → Intelligence → Offense**. Lee subraya dos cosas. Primera: es una escala **continua**, no cinco casillas; una actividad puede caer cerca de la frontera entre dos categorías. Segunda: las categorías **no pesan lo mismo**. Hay que invertir empezando por la izquierda y sacar rendimiento de cada categoría antes de dedicar recursos importantes a la siguiente.',
    },
    {
      t: 'table',
      headers: ['Categoría', 'Qué es según Lee (en palabras propias)', 'Ejemplos (del curso)', 'Pregunta para clasificar'],
      rows: [
        [
          'Architecture',
          'Planificar, construir y mantener los sistemas con la seguridad en mente',
          'Segmentar la red, hardening, retirar sistemas sin soporte, parchear',
          '¿Estoy haciendo el sistema más defendible en sí mismo?',
        ],
        [
          'Passive Defense',
          'Sistemas añadidos a la arquitectura que dan protección **o visibilidad** sin interacción humana constante',
          'Firewall, antivirus/EDR que bloquea solo, IDS, un SIEM que recoge y alerta',
          '¿Funciona sin una persona al mando?',
        ],
        [
          'Active Defense',
          'Analistas que vigilan, responden, aprenden de las amenazas **dentro de su propia red** y aplican lo aprendido',
          'Monitorización por analistas, threat hunting, respuesta a incidentes, **consumir** inteligencia',
          '¿Hay una persona trabajando sobre su propia red?',
        ],
        [
          'Intelligence',
          'Recoger datos, convertirlos en información y producir una evaluación que cubre un hueco de conocimiento identificado antes',
          'Escribir una evaluación de un adversario que responde a un requisito',
          '¿Estoy **generando** una evaluación para cubrir un hueco?',
        ],
        [
          'Offense',
          'Contramedidas legales y contraataque **fuera de los sistemas propios**, en legítima defensa',
          'Actuar sobre la infraestructura del adversario',
          '¿Actúo fuera de lo que es mío?',
        ],
      ],
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: tres matices (ejemplo hipotético)',
      md: 'Una empresa parchea sus servidores, instala un IDS que alerta solo y asigna dos analistas a revisar esas alertas y cazar. **Parchear** es Architecture, aunque, como la escala es continua, más cerca de Passive Defense que diseñar un sistema desde cero. **El IDS** es Passive Defense: esa categoría incluye la **visibilidad**, no solo el bloqueo, siempre que funcione sin persona al mando. **Los analistas** que trabajan las alertas y buscan al adversario hacen Active Defense. Y Active Defense no es *hack-back*: Lee la define dentro de la red propia; actuar en sistemas ajenos se acerca a Offense.',
    },
    {
      t: 'p',
      md: 'Sobre **Offense**, Lee explica que la legalidad de que una organización civil actúe contra sistemas que no son suyos está muy discutida y que, en su opinión, hoy no puede hacerlo dentro del espíritu de la ley. Y la inteligencia necesita una base: Lee pide, para sacar partido a la threat intelligence, poder **usarla para actuar**. Si no hay sistemas defendibles ni analistas que vigilen la red, una evaluación excelente llega y nadie puede aplicarla. Es empezar la casa por el tejado.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'Para clasificar en la escala, pregunta en este orden: ¿hago el sistema más defendible? (*Architecture*); ¿funciona sin persona al mando? (*Passive Defense*); ¿hay analistas trabajando sobre su propia red? (*Active Defense*); ¿estoy **produciendo** una evaluación que cubre un hueco? (*Intelligence*); ¿actúo fuera de mis sistemas? (*Offense*). Parchear = Architecture; firewall/EDR que bloquea solo = Passive Defense; hunting, monitorización por analistas y respuesta = Active Defense; escribir un informe de actor = Intelligence. Ordena siempre de izquierda a derecha: Architecture, Passive Defense, Active Defense, Intelligence, Offense.',
    },
    {
      t: 'video',
      title: 'Niveles de CTI y Sliding Scale: el producto correcto para cada persona',
      youtube: 'FW0X9_djBv4',
      poster: 'videos/niveles-audiencia-poster.png',
      transcript: 'videos/niveles-audiencia-transcript.txt',
    },
    {
      t: 'callout',
      kind: 'tip',
      title: 'Si comparas con el vídeo',
      md: 'El vídeo es de una versión anterior; para el examen manda el texto. El vídeo dice que el nivel lo marca quién lee: el nivel lo fija la pregunta y la decisión que apoya (JP 2-0, INSA), no el lector. Según **INSA**, la audiencia **operational** son el CIO y el CISO, no los *hunters*; los horizontes temporales son orientativos. Según **Lee**, Intelligence es **generar** inteligencia (consumirla es Active Defense) y una organización civil hoy no puede hacer Offense dentro del espíritu de la ley.',
    },
    {
      t: 'check',
      q: {
        q: 'Threat hunting belongs to which category of the Sliding Scale of Cyber Security?',
        choices: ['Architecture', 'Passive Defense', 'Active Defense', 'Offense'],
        answer: 2,
        explain:
          'Hunting requires analysts in the loop actively searching for adversaries inside their own network — the definition of Active Defense.',
      },
    },

    // 3.5 Generar frente a consumir
    { t: 'h', text: 'Generar frente a consumir inteligencia' },
    {
      t: 'p',
      md: 'Es el matiz de la escala que más se falla. Para Lee, la categoría **Intelligence** es **generar** inteligencia: recoger, procesar y analizar hasta producir una evaluación que cubre un hueco de conocimiento. **Consumir** inteligencia, es decir, leer un informe y usarlo para afinar detecciones, cazar o responder, es un papel de **Active Defense**. Lee lo plantea como uno de los tres requisitos para sacar partido a la threat intelligence: saber qué adversarios son una amenaza para ti (los que tienen *opportunity, capability and intent*, que viste en la lección anterior), poder usarla para actuar y **distinguir entre generarla y consumirla**.',
    },
    {
      t: 'p',
      md: 'Lee añade dos matices sobre dónde cae la inteligencia según de dónde sale. La que se obtiene de los datos de la propia respuesta a incidentes queda **más cerca de Active Defense**, porque nace del trabajo de los analistas sobre su red. Una operación de inteligencia **dentro de la red del adversario** queda **más cerca de Offense**, porque actúa en sistemas ajenos, aunque su objetivo sea solo aprender.',
    },
    {
      t: 'table',
      headers: ['Actividad', 'Categoría', 'Por qué'],
      rows: [
        ['Escribir una evaluación de un grupo que responde a un requisito del CISO', 'Intelligence', 'Genera conocimiento nuevo que cubre un hueco identificado'],
        ['Leer el informe de un ISAC y afinar con él las reglas del SIEM', 'Active Defense', 'Consume inteligencia ajena para defender la propia red'],
        ['Cazar en la red propia una técnica descrita en un informe', 'Active Defense', 'Analistas buscando amenazas dentro de su red'],
        ['Entrar en el servidor del adversario para ver qué herramientas guarda', 'Cerca de Offense', 'Actúa fuera de los sistemas propios'],
      ],
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: el informe que llega y el que sale (ejemplo hipotético)',
      md: 'Supón que un ISAC del sector publica un informe sobre una célula de phishing contra empresas aeroespaciales. El SOC de Meridian lo lee, añade sus indicadores al filtro de correo y revisa los registros del último mes buscando esos remitentes. Eso es **Active Defense**: consumir inteligencia en la red propia. Tú, en cambio, cruzas ese informe con los correos que ha recibido Meridian y escribes para el CISO una evaluación de si esa célula ha elegido a Meridian como objetivo. Eso es **Intelligence**: generas un juicio que responde a una pregunta que antes nadie podía contestar. Mismo informe de partida, dos categorías distintas.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Trampa: «suena a inteligencia»',
      md: 'Que una actividad use un informe de inteligencia no la convierte en la categoría Intelligence. Si el enunciado describe a un analista **aplicando** un informe ajeno (afinar detecciones, cazar, bloquear), la respuesta es **Active Defense**. Solo es Intelligence si alguien **produce** la evaluación.',
    },
    {
      t: 'check',
      q: {
        q: "You combine logs from Meridian's mail gateway with two public reports and write an assessment answering the CISO's question about whether a phishing cell is targeting the company. In Lee's Sliding Scale, which category is this work?",
        choices: ['Active Defense', 'Passive Defense', 'Architecture', 'Intelligence'],
        answer: 3,
        explain:
          'Lee defines Intelligence as collecting data, exploiting it into information and producing an assessment that fills an identified knowledge gap: generating intelligence. Consuming someone else\'s intelligence to tune defenses would be Active Defense.',
      },
    },

    // 3.6 Quién usa la inteligencia
    { t: 'h', text: 'Quién usa la inteligencia' },
    {
      t: 'p',
      md: 'La lista siguiente es criterio del curso, no de una fuente; combina lo que sí dicen las fuentes: la audiencia por nivel de INSA y el «consumir es Active Defense» de Lee.',
    },
    {
      t: 'list',
      items: [
        '**SOC y NOC** (audiencia tactical según INSA) — priorizan alertas con contexto de actor y campaña.',
        '**Respuesta a incidentes** — saber quién es probablemente el adversario y qué suele hacer después cambia la contención.',
        '**Gestión de vulnerabilidades** — prioriza los fallos que se están explotando de verdad.',
        '**Red team** — emula adversarios a partir de los TTPs descritos en informes operacionales.',
        '**CIO y CISO** (audiencia operational según INSA) — planifican la defensa según quién ataca, por qué y con qué.',
        '**Dirección y consejo** (audiencia strategic según INSA) — deciden objetivos, inversión y riesgo aceptado.',
      ],
    },

    // Resumen
    { t: 'h', text: 'Resumen para el examen' },
    {
      t: 'list',
      items: [
        'Tres niveles, de la doctrina militar (JP 1-02, JP 2-0) adaptados al ciberespacio por INSA (2013): **strategic** (objetivos de la organización, qué tenemos que otros quieren), **operational** (campañas, TTPs, tendencias de capacidad, vía de ataque elegida) y **tactical** (acciones en la red; reactivo).',
        'El nivel lo fija **la pregunta y la decisión**, no el equipo: JP 2-0 dice que no depende del tamaño ni del tipo de unidad; INSA, que los niveles se solapan.',
        'Conocer los TTPs de un grupo en el tiempo = **operational**; ejecutar la detección (firma o comportamiento) en el SOC = acción **tactical**.',
        'Audiencias según INSA: strategic = consejero delegado, dirección, consejo; operational = **CIO y CISO**; tactical = **NOC y SOC**.',
        'Los horizontes (horas, meses, años) y los formatos por nivel son ayuda del curso, no regla de una fuente.',
        'Sliding Scale (Lee, 2015): **Architecture → Passive Defense → Active Defense → Intelligence → Offense**; continua; invertir de izquierda a derecha.',
        'Passive Defense = protección **o visibilidad** sin interacción humana constante; Active Defense = analistas en **su propia red** (no es hack-back).',
        '**Generar** inteligencia = Intelligence; **consumirla** = Active Defense. Una operación en la red del adversario queda cerca de Offense.',
        'Offense = actuar fuera de los sistemas propios; según Lee, una organización civil hoy no puede hacerlo dentro del espíritu de la ley.',
      ],
    },
  ],
  quiz: [
    {
      choiceExplanations: [
        "A shift-level instruction would emphasize an immediate task. The report instead connects observations across several waves.",
        "The organizing unit is a campaign and its recurring pattern. Ask whether the reader is planning for a group over time or handling one alert.",
        "A five-month window can sound strategic, but the report does not weigh long-term sector risk or investment choices.",
        "Tool names are details within the narrative. They do not determine the level of the conclusion.",
      ],
      id: 's1m3q1',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        "Meridian's CTI team writes a report on one intrusion set's phishing waves against aerospace suppliers over the last five months: the lures it reuses, the tooling it drops after a lure is opened, and how it picks its targets. Which level of intelligence is this report?",
      choices: [
        'Tactical, since it lists what the SOC should block this week',
        'Operational, since it shows how the group plans its campaigns',
        'Strategic, since it covers the aerospace sector as a whole over months',
        'Technical, since it describes the tooling the group drops',
      ],
      answer: 1,
      explain:
        "INSA places the adversary's campaign planning, its TTPs and its capability trends at the operational level, and that is what a multi-month campaign report describes. Strategic is the tempting answer because the report spans a whole sector, but strategic intelligence answers the organization's own questions (what it has that others want, where to invest), not how a group runs its campaigns.",
    },
    {
      choiceExplanations: [
        "The board usually weighs business exposure over a longer horizon. It needs consequences and choices more than individual events.",
        "Auditors seek evidence against criteria. Reviewing operations does not make them the usual users of immediate operational alerts.",
        "Program owners may receive escalations. Their planning questions usually concern patterns and priorities beyond one shift.",
        "Operations centers make time-sensitive decisions about individual events. Match the product to the decision being made at that moment.",
      ],
      id: 's1m3q2',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-9'],
      prompt: "According to INSA's Operational Levels of Cyber Intelligence, who are the typical consumers of tactical intelligence?",
      choices: [
        'The board of directors and the executive leadership',
        'The regulators and auditors who review the company',
        'The CIO and the CISO as they plan the defensive program',
        'The network and security operations centers (NOC/SOC)',
      ],
      answer: 3,
      explain:
        'INSA ties the tactical level to actions in the network, which the NOC and SOC carry out. The CIO and CISO are tempting because they run security, but INSA places them at the operational level, planning the defense around who attacks, why and with what; the board and executives are the strategic audience.',
    },
    {
      id: 's1m3q3',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-4'],
      prompt: 'Order the Sliding Scale of Cyber Security from left (where investment should start) to right:',
      choices: [
        'Passive Defense → Architecture → Intelligence → Active Defense → Offense',
        'Architecture → Passive Defense → Active Defense → Intelligence → Offense',
        'Intelligence → Architecture → Passive Defense → Active Defense → Offense',
        'Architecture → Active Defense → Passive Defense → Offense → Intelligence',
      ],
      answer: 1,
      explain:
        'Lee orders the categories Architecture, Passive Defense, Active Defense, Intelligence, Offense, and recommends investing from the left and getting a return there before committing significant resources further right. Starting with Intelligence is the common trap: it only pays off when the categories to its left can act on it.',
    },
    {
      id: 's1m3q4',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-4'],
      prompt:
        'A company deploys and tunes an endpoint product that blocks known malware on every workstation without any analyst having to act. Which Sliding Scale category does this deployment belong to?',
      choices: ['Architecture', 'Active Defense', 'Passive Defense', 'Intelligence'],
      answer: 2,
      explain:
        'Lee defines Passive Defense as systems added to the architecture that provide protection or visibility without constant human interaction. Active Defense is the tempting answer because the product "fights" malware, but that category requires analysts in the loop monitoring and responding inside their network.',
    },
    {
      choiceExplanations: [
        "Private firms can benefit when information changes their decisions. Public-sector status is not a prerequisite.",
        "The organization lacks basic upkeep and staff to interpret its information. Ask who will act on a finding and what they can change.",
        "Freshness matters, but the scenario supplies no evidence of delay. Even a current report needs an owner and response capacity.",
        "An internal product would face the same staffing gap. Changing suppliers does not create an ability to act.",
      ],
      id: 's1m3q5',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-4'],
      prompt:
        'A small manufacturer with a flat network, unsupported servers and nobody watching its logs buys a premium threat intelligence subscription. Based on the Sliding Scale, why is it MOST likely to get little value from it?',
      choices: [
        'Intelligence only pays off for government agencies that can run offensive operations',
        'Nobody can act on the intelligence, because the categories to its left are missing',
        'Commercial feeds go stale too fast to be worth paying for at a firm of that size',
        'It should have generated its own intelligence before buying any from vendors',
      ],
      answer: 1,
      explain:
        "Lee recommends investing from the left of the scale and getting a return there first, and lists being able to use intelligence to act as a requirement for benefiting from it: without a defensible architecture or analysts watching the network, nobody can apply what the subscription says. Generating its own intelligence is tempting because Lee does distinguish generating from consuming, but producing intelligence sits even further right and has the same missing foundation.",
    },
    {
      choiceExplanations: [
        "A tactical answer would guide an immediate operational choice. The decision here is whether to pursue a contract.",
        "A campaign study could inform the assessment. The board still needs to weigh the business consequences of entering a region.",
        "The decision concerns future exposure and commercial direction. Link the changing environment to the options facing leadership.",
        "A commercial question can have a material intelligence component. The team informs the decision without making the bid itself.",
      ],
      id: 's1m3q6',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-4'],
      prompt:
        "The CISO forwards a question from Meridian's executive board: should the company bid for a contract in a region where espionage against aerospace firms is rising? Which level of intelligence should answer it?",
      choices: ['Tactical', 'Operational', 'Strategic', 'None — this is not CTI'],
      answer: 2,
      explain:
        "The question is the executives' own: a business-direction and risk decision about what the company has that others want, which INSA places at the strategic level. Operational is tempting because the CISO, INSA's operational audience, carries the question, but the level is fixed by the question and the decision it supports, not by the messenger.",
    },
    {
      id: 's1m3q7',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-4'],
      prompt:
        "A red team lead preparing an adversary emulation asks the CTI team how one phishing cell has operated across its last five waves: how it gets in, what it runs once inside and how its methods have changed. Which level of intelligence is she asking for?",
      choices: [
        'Tactical, because it will be used in an exercise next week',
        'Operational, because it describes the cell\'s methods over time',
        'Strategic, because it covers several months of the cell\'s activity',
        'Tactical, because it describes what the cell runs on hosts',
      ],
      answer: 1,
      explain:
        "Knowledge of an adversary's TTPs tracked over time is operational intelligence in INSA's terms. Tactical is tempting because the exercise is soon and the report describes host activity, but a near-term use and host-level detail do not change what she asks for: an adversary's methods tracked across campaigns.",
    },
    {
      id: 's1m3q8',
      reviewTarget: { block: 7, label: 'Nivel de análisis', videoId: 'niveles-audiencia' },
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-4'],
      prompt:
        'While triaging an alert, a SOC analyst finds that the intruder browsed only the file shares of one engineering programme and ignored finance and HR data. What is the BEST way to treat this finding?',
      choices: [
        'Feed it to the strategic assessment too, since tactical work can yield strategic value',
        'Keep it in the SOC ticket, since findings from tactical work stay at the tactical level',
        'Hold it until a vendor confirms it, since executives only read external assessments',
        'Relabel it operational, since anything found during an incident describes a campaign',
      ],
      answer: 0,
      choiceExplanations: [
        'Selective interest in one programme can inform priorities. Report the observation separately from the hypothesis that the programme was the intended target.',
        'Keeping an incident record preserves evidence. Restricting its use to that ticket would hide a potentially relevant pattern from people comparing incidents.',
        'An outside report might corroborate the finding. Internal records can still inform a timely decision if the assessment describes their scope and uncertainty.',
        'A campaign assessment would connect multiple events to a broader effort. The location of the discovery tells us little about the scope of the conclusion.',
      ],
      explain:
        'Start with the decision the reader faces. The team handling the incident needs a record of what was accessed. Leaders weighing which programmes need extra protection can also use that record, with its limits clearly stated.',
    },
    {
      choiceExplanations: [
        "Directors would need the business implications of changing capabilities. The report concentrates on how a particular group operates.",
        "The shift analyst normally needs details about an event to triage now. The report supports planning across events.",
        "A purchasing decision might follow later, but no comparison of supplier performance or contract terms is provided.",
        "A security program leader can use evolving campaign patterns to prioritize resources. The planning task is the clue, not the job title alone.",
      ],
      id: 's1m3q9',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-9'],
      prompt:
        "You have written an assessment of how a group's capabilities are evolving and which route it now favours to reach aerospace suppliers. According to INSA's mapping of audiences to levels, which reader is it BEST suited to?",
      choices: [
        'The board, which sets the long-term objectives and risk appetite',
        'The night-shift SOC analyst, who triages host alerts as they arrive',
        'The procurement team, which renews the endpoint agent contracts',
        'The CISO, who plans the defense around who attacks, why and how',
      ],
      answer: 3,
      explain:
        "Capability trends and the attack path an adversary has chosen are INSA's examples of operational intelligence, and INSA names the CIO and CISO as the operational audience. The board is tempting because the subject is serious, but INSA's strategic audience needs assessments tied to the organization's objectives, not the adversary's preferred route in.",
    },
    {
      id: 's1m3q10',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-4'],
      prompt:
        "A SOC analyst reads an aerospace ISAC report on a phishing cell and uses it to tune the SIEM's detections and to review last month's mail logs for the senders it lists. On the Sliding Scale, which category does her work belong to?",
      choices: ['Architecture', 'Passive Defense', 'Active Defense', 'Intelligence'],
      answer: 2,
      explain:
        'Lee separates generating intelligence (the Intelligence category) from consuming it, which he places in Active Defense: analysts applying knowledge of threats inside their own network. Intelligence is the trap because the work starts from an intelligence report, but she is applying an assessment someone else produced, not producing one.',
    },
    {
      id: 's1m3q11',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-4'],
      prompt:
        'A company installs network sensors that record every connection leaving its engineering network and raise alerts automatically. For now, nobody is assigned to review the alerts. Where does deploying the sensors sit on the Sliding Scale?',
      choices: [
        'Active Defense, because the sensors are there to spot adversaries',
        'Passive Defense, because they add visibility with no human in the loop',
        'Architecture, because the sensors become a part of the overall network design',
        'Intelligence, because the sensors collect data about the adversary',
      ],
      answer: 1,
      explain:
        'Lee defines Passive Defense as systems added to the architecture that provide protection or visibility without constant human interaction, which covers sensors that record and alert on their own. Active Defense is tempting because the goal is finding adversaries, but it begins only when analysts work those alerts and search their network.',
    },
    {
      id: 's1m3q12',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-4'],
      prompt:
        "After an intrusion, a contractor proposes to a company's CISO an operation inside the attacker's staging server to learn which tools the group keeps there. Which statement BEST reflects Lee's Sliding Scale?",
      choices: [
        'It is Intelligence: it fills a knowledge gap, so any firm may do it',
        'It is Active Defense: analysts are learning about a network threat',
        'It is Passive Defense: it only watches the server and changes nothing on it',
        'It sits close to Offense, since it acts outside the firm\'s own systems',
      ],
      answer: 3,
      explain:
        "Lee places an intelligence operation in the adversary's network closer to Offense, because it acts outside the organization's own systems. Intelligence is tempting because the goal is only to learn, but where the action happens, not its purpose, is what moves it to the right of the scale; Active Defense is limited to the defender's own network.",
    },
  ],
};
