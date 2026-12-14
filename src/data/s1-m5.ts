import type { Module } from '../lib/types';

export const S1M5: Module = {
  id: 's1m5',
  sectionId: 's1',
  title: 'Requirements y PIRs',
  minutes: 25,
  objectives: [
    'Definir intelligence requirement y PIR, y saber quién propone, quién recomienda y quién designa un PIR',
    'Reconocer un PIR bien formado por la decisión crítica a la que sirve',
    'Descomponer un PIR en information requirements, EEIs y RFIs, y distinguir production requirement de collection requirement',
    'Distinguir standing requirements de peticiones ad hoc (RFI)',
    'Llevar cada requisito al plan de colección y detectar los huecos (gaps)',
  ],
  blocks: [
    {
      t: 'p',
      md: 'Un equipo de inteligencia que no sabe qué preguntas tiene que responder acaba recogiendo de todo y respondiendo a nada. Los **requirements** (requisitos de inteligencia) son el antídoto: fijan qué necesita saber quien decide, y a partir de ahí se decide qué recoger, qué analizar y qué entregar. Esta lección usa la doctrina militar de la que bebe la disciplina, la **JP 2-0 *Joint Intelligence*** del Estado Mayor Conjunto de EE. UU. (edición de 2013), y la traduce a un equipo de CTI de empresa: el de Meridian Dynamics.',
    },

    // ── 5.1 ─────────────────────────────────────────────────────────────────
    { t: 'h', text: 'Requisito, PIR y quién decide' },
    {
      t: 'p',
      md: 'En la JP 2-0, un **intelligence requirement** es cualquier asunto, general o concreto, sobre el que hace falta **recoger información o producir inteligencia**. Nace de un hueco: durante el análisis de la misión, el estado mayor identifica lo que no sabe del adversario y del entorno (*gap analysis*) y convierte esos huecos en requisitos. En CTI lo escribimos casi siempre como una pregunta: «¿qué grupos atacan a fabricantes aeroespaciales europeos?».',
    },
    {
      t: 'p',
      md: 'Un **PIR (Priority Intelligence Requirement)** es un intelligence requirement declarado **prioritario**: lo que quien manda y su equipo necesitan entender del adversario o del entorno para decidir. La JP 2-0 reparte los papeles con claridad. Cualquier sección del estado mayor puede **proponer** requisitos para que se conviertan en PIR. El **J-2** (la sección de inteligencia) **consolida** las propuestas y **recomienda** cuáles aprobar y en qué orden de prioridad. Pero quien **designa** los PIR, en último término, es el **comandante**: el que va a tomar las decisiones.',
    },
    {
      t: 'table',
      headers: ['Papel', 'En la JP 2-0', 'Equivalente en Meridian (analogía del curso)'],
      rows: [
        ['Propone requisitos', 'Cualquier sección del estado mayor', 'SOC, respuesta a incidentes, riesgos, compras, el propio equipo CTI'],
        ['Consolida y recomienda aprobación y orden', 'El J-2 (inteligencia)', 'La analista CTI o quien dirija el equipo'],
        ['Designa los PIR', 'El comandante', 'El CISO (o el comité que decide con lo que CTI responde)'],
        ['Responde', 'El sistema de inteligencia', 'El equipo CTI con su colección'],
      ],
    },
    {
      t: 'p',
      md: 'Ser PIR tiene consecuencias prácticas. Según la JP 2-0, los requisitos designados como PIR reciben **más apoyo de inteligencia y prioridad en el reparto de recursos**; los que no lo son se atienden **«as time and resources allow»**, cuando hay tiempo y medios. Siguen siendo requisitos válidos, pero con menos apoyo. Por eso la lista de PIR es una herramienta de gestión: decide en qué se gastan las horas de analista y el presupuesto de colección.',
    },
    {
      t: 'p',
      md: 'Un detalle de vocabulario que a veces aparece: en la JP 2-0, los PIR junto con los **FFIR (friendly force information requirements)**, lo que el comandante necesita saber de sus propias fuerzas, forman los **CCIR (commander\'s critical information requirements)**. En CTI de empresa el equivalente de los FFIR sería lo que el decisor necesita saber de su propia casa (qué activos hay, qué está parcheado), y no suele llamarse así.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen: redactar no es designar',
      md: 'La analista **redacta y recomienda**; el **decisor designa** y valida la prioridad. Una opción que dice que el PIR lo aprueba quien lo escribió, el proveedor de feeds o el equipo técnico que más lo usa es la trampa típica. La prioridad sale de las decisiones del consumidor, no de lo interesante que le parezca el tema a quien analiza.',
    },
    {
      t: 'check',
      q: {
        q: 'Meridian\'s CISO approves four PIRs for the quarter. The SOC also submitted two other valid intelligence requirements that were not designated as PIRs. According to JP 2-0, how should those two be handled?',
        choices: [
          'They are rejected and must be resubmitted again next quarter',
          'They are satisfied as time and resources allow, with lower support',
          'They automatically become collection requirements for the SOC',
          'They are merged into the lowest-ranked PIR so they keep their priority',
        ],
        answer: 1,
        explain:
          'JP 2-0: requirements designated as PIRs get increased support and priority in resource allocation; the others remain valid and are satisfied as time and resources allow. Nothing in the doctrine rejects them or folds them into a PIR.',
      },
    },

    // ── 5.2 ─────────────────────────────────────────────────────────────────
    { t: 'h', text: 'Qué hace bueno a un PIR' },
    {
      t: 'p',
      md: 'La JP 2-0 no da una plantilla de redacción, pero sí dice qué tiene que cumplir un PIR. Todo gira en torno a la **decisión**:',
    },
    {
      t: 'list',
      items: [
        '**Apoya decisiones críticas.** El PIR existe para señalar la inteligencia que es crítica para decidir y para enfocar en ella la colección y el análisis.',
        '**Lo designa el decisor**, a partir de las propuestas consolidadas por inteligencia (apartado anterior).',
        '**Se propone mirando la misión, la intención, los objetivos y el plazo** de lo que se va a hacer. Un PIR sin horizonte temporal es difícil de priorizar.',
        '**Va por fases.** En operaciones con fases, cada fase tiene sus propios PIR.',
        '**Se actualiza y se elimina.** A medida que la situación cambia, el decisor actualiza los PIR, elimina los que ya no sirven y crea otros nuevos.',
        '**Su número es razonable.** El total debe equilibrar lo crítico para la misión con una capacidad de inteligencia que es finita; por eso los PIR se **ordenan por prioridad** y se difunden en ese orden.',
      ],
    },
    {
      t: 'p',
      md: 'Además de lo que dice la doctrina, este curso usa unos **criterios prácticos de redacción** que ayudan a escribir PIR que se puedan responder. Son una forma útil de trabajar, no una norma con fuente:',
    },
    {
      t: 'list',
      items: [
        '**Una pregunta principal.** Si lleva una segunda parte, que sea la consecuencia directa para la defensa («¿y cómo lo veríamos aquí?»), no otro tema distinto.',
        '**Específica:** actor, sector, tecnología, geografía o activo concretos.',
        '**Factible:** respondible con la colección que hay o con una que se pueda conseguir.',
        '**Con fecha** cuando la decisión la tenga: las prioridades caducan.',
      ],
    },
    {
      t: 'table',
      headers: ['PIR flojo', 'PIR mejor', 'Decisión a la que sirve'],
      rows: [
        [
          '"What is China doing in cyber?"',
          '"Which intrusion sets with a history of stealing aerospace IP are active against European manufacturers this year, and which initial-access techniques do they use?"',
          'Qué vías de entrada vigila primero el SOC de Meridian',
        ],
        [
          '"Tell me about ransomware."',
          '"Which ransomware affiliates exploit internet-facing VPN appliances like ours, and what would their first access look like in our logs?"',
          'Supuesto: si se adelanta el cambio de los concentradores VPN y qué alertas se crean mientras tanto',
        ],
        [
          '"Collect all phishing indicators against aerospace."',
          '"Are lookalike login portals of Meridian being registered, and would our mail and proxy logs show them being used?"',
          'Si se bloquean dominios parecidos de forma preventiva y se avisa a la plantilla',
        ],
      ],
    },
    {
      t: 'p',
      md: '**Ejemplo resuelto.** En su primera semana, el CISO te dice: «Quiero saberlo todo sobre las amenazas al sector aeroespacial». Eso es un tema, no un requisito. La pregunta que lo convierte en PIR no es de inteligencia, es para el CISO: **¿qué vas a decidir con la respuesta, y cuándo?** Supongamos que en seis semanas tiene que aprobar el presupuesto de vigilancia de los servidores CAD del programa de propulsión. Ahora sí: «¿Hay grupos que estén intentando robar diseños de propulsión a fabricantes europeos este año, y por qué vías entran?». La decisión (dónde reforzar la vigilancia), el plazo (seis semanas) y el alcance (propulsión, Europa, este año) salen de esa conversación. Cuando el presupuesto quede aprobado, el PIR se revisa: o se cierra, o pasa a vigilar si la medida funciona.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen: el mejor formado gana por la decisión',
      md: 'Cuando te pidan el PIR **mejor formado** entre varios, busca primero el que está **ligado a una decisión concreta** de alguien. Los distractores suelen ser temas amplios («todo sobre X»), órdenes de recogida disfrazadas de pregunta («collect all…»), decisiones que no son de inteligencia («qué firewall compramos») o varias preguntas sin decisión detrás. Un PIR cuya decisión ya se tomó no se defiende: se actualiza o se elimina.',
    },
    {
      t: 'check',
      q: {
        q: 'Suppose a PIR at Meridian asks which threats target the VPN concentrators "to inform the replacement decision", and the board approved and completed the replacement last month. What should happen to this PIR?',
        choices: [
          'Keep it unchanged, since standing PIRs never expire',
          'Hand it over to the SOC as a detection rule to maintain',
          'Raise its priority, since the new devices are untested',
          'Update or eliminate it, because its decision has passed',
        ],
        answer: 3,
        explain:
          'JP 2-0: as the situation changes, the decision maker updates PIRs, eliminates some and develops others. A PIR exists to support a decision; once that decision is made, it is rewritten for a new one or retired.',
      },
    },

    // ── 5.3 ─────────────────────────────────────────────────────────────────
    { t: 'h', text: 'De PIR a EEI, information requirement y RFI' },
    {
      t: 'p',
      md: 'Un PIR es demasiado grande para salir a buscarlo tal cual. La JP 2-0 lo baja de escalón en escalón hasta llegar a algo que un analista o un sensor puedan hacer:',
    },
    {
      t: 'table',
      headers: ['Escalón', 'Qué es (JP 2-0, en palabras del curso)', 'Pregunta típica'],
      rows: [
        ['Intelligence requirement', 'Cualquier asunto sobre el que hace falta recoger información o producir inteligencia', '¿Qué amenaza tiene el sector?'],
        ['PIR', 'El intelligence requirement declarado prioritario por el decisor', '¿Quién intenta robar diseños de propulsión este año y por dónde entra?'],
        ['Information requirement', 'Preguntas más concretas: los datos que hay que recoger y procesar para producir la inteligencia que pide el decisor', '¿Qué avisos del sector hablan de robo de diseños?'],
        ['EEI (essential element of information)', 'El subconjunto de information requirements ligados a un PIR que lo responderían; los más críticos, que el decisor necesita **para una fecha** para poder decidir', '¿Han llegado a Meridian correos o conexiones que encajen con esas vías de entrada?'],
        ['RFI (request for information)', 'La petición concreta que nace al desarrollar los information requirements (EEIs incluidas)', '«Equipo de correo: ¿qué correos de dominios recién registrados entraron el último mes?»'],
        ['Production requirement', 'Lo que se abre si la información **ya existe**: falta analizarla o producir el producto', 'Analizar lo que ya está guardado'],
        ['Collection requirement', 'Lo que se abre si la información **no existe** todavía: hay que recogerla', 'Pedir datos nuevos a una fuente'],
      ],
    },
    {
      t: 'p',
      md: 'La JP 2-0 lo ilustra con un ejemplo militar: si el PIR es si el enemigo atacará en las próximas 72 horas, las EEIs son preguntas como dónde está una división acorazada o si se están cargando aviones con munición. El ejemplo descompone un PIR en varias EEIs, así que una sola EEI negativa no cierra el PIR. Además, para cubrir las EEIs, el personal de inteligencia debe identificar los **indicadores concretos** que llenarían el hueco de conocimiento. Ese es el puente hacia la colección: un indicador es algo que una fuente puede ver.',
    },
    {
      t: 'p',
      md: '**Standing frente a ad hoc.** Los **standing requirements** son preguntas permanentes que se revisan de forma periódica («¿qué grupos apuntan a nuestro sector y con qué TTPs?», revisada cada trimestre). La JP 2-0 define la **RFI** de forma precisa: un requisito **específico, urgente (time-sensitive) y ad hoc** de información o de productos de inteligencia, **distinto de los standing requirements** y de la producción programada. Se puede abrir desde cualquier nivel y se valida según el procedimiento de la organización. Antes de abrirla, inteligencia mira en sus propias bases de datos: si la respuesta ya existe, no hace falta pedir nada.',
    },
    {
      t: 'p',
      md: 'Si la RFI termina en un **collection requirement**, quien pide debería aportar **SIRs (specific information requirements)**: las preguntas básicas que una petición de colección tiene que responder. Si no los aporta, el responsable de colección **consulta con quien pide** para fijar los indicadores de actividad sobre los que enfocar la colección. Pedir «búscalo todo» no se puede ejecutar.',
    },
    {
      t: 'code',
      lang: 'text',
      title: 'Ejemplo resuelto: un PIR de Meridian bajado a RFIs (ilustrativo)',
      text: `PIR   ¿Hay grupos intentando robar diseños de propulsión a fabricantes
      europeos este año, y por qué vías entran?
      Decisión: dónde reforzar la vigilancia de los servidores CAD (6 semanas)

  EEI-a  ¿Qué avisos del ISAC aeroespacial de los últimos 90 días describen
         campañas de robo de diseños?
         -> RFI: los avisos ya se recibieron         => PRODUCTION requirement
  EEI-b  ¿Qué vías de entrada describen esos avisos?
         -> RFI: se responde leyendo esos avisos     => PRODUCTION requirement
  EEI-c  ¿Han llegado a Meridian correos o conexiones que encajen con esas vías?
         -> RFI: los logs de correo y proxy existen  => PRODUCTION requirement
  EEI-d  ¿Han sufrido intentos parecidos otros fabricantes del mismo programa?
         -> RFI: nadie de fuera nos lo ha contado    => COLLECTION requirement
            (pedirlo al ISAC o a los socios; SIR: fechas, vía, qué se robó)`,
    },
    {
      t: 'p',
      md: 'Fíjate en lo que enseña el ejemplo: tres de las cuatro EEIs **no** necesitan colección nueva, sino tiempo de analista sobre datos que ya están en casa. Abrir una petición de colección para algo que ya tienes es caro y lento; dejar sin analizar lo que ya tienes es el fallo más frecuente.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen: production o collection',
      md: 'La pregunta clave es **¿la información ya existe?** Sí → **production requirement** (hay que analizarla o convertirla en producto). No → **collection requirement** (hay que recogerla). Y el orden de la cadena: PIR → information requirements → **EEIs** (el subconjunto que respondería al PIR) → **RFIs** → production o collection. Una petición urgente que surge de un evento es una **RFI**, no un standing requirement.',
    },
    {
      t: 'check',
      q: {
        q: 'Which sequence matches the JP 2-0 flow from a PIR down to tasking?',
        choices: [
          'PIR → RFI → EEI → information requirement → collection plan → tasking',
          'Collection requirement → RFI → EEI → information requirement → PIR',
          'PIR → information requirements (EEIs) → RFIs → production or collection',
          'EEI → PIR → production requirement → information requirement → RFI',
        ],
        answer: 2,
        explain:
          'JP 2-0: from PIRs the staff develops information requirements; the subset tied to a PIR are EEIs; developing them generates RFIs, which become production requirements (data on hand) or collection requirements (new data needed). Starting from a collection requirement or an EEI turns the flow upside down: PIRs come first.',
      },
    },

    // ── 5.4 ─────────────────────────────────────────────────────────────────
    { t: 'h', text: 'Del requisito al plan de colección' },
    {
      t: 'p',
      md: 'En la JP 2-0, la fase de **planning and direction** incluye precisamente esto: determinar los requisitos de inteligencia, preparar un **plan de colección** y emitir órdenes y peticiones a quien recoge. Cada requisito acaba mapeado a una o varias fuentes que pueden ver sus indicadores. La ICD 203, la directiva de estándares analíticos de la comunidad de inteligencia de EE. UU., lo pide desde el lado del análisis: el analista debe **identificar los huecos críticos de información** y trabajar con quienes recogen para conseguir acceso y estrategias de colección.',
    },
    {
      t: 'table',
      headers: ['Lo que ves al cruzar requisitos con fuentes', 'Diagnóstico', 'Qué se hace'],
      rows: [
        ['Requisito con una o más fuentes que ven sus indicadores', 'Cubierto', 'Comprobar que la retención y la puntualidad de la fuente bastan para la pregunta'],
        ['Requisito sin ninguna fuente', '**Gap** (hueco de colección)', 'Conseguir la fuente (collection requirement) o, si no es viable, decir la limitación en cada informe afectado'],
        ['Requisito con fuente, pero solo para parte del periodo', 'Gap parcial', 'Responder lo que se puede y decir qué ventana queda sin ver'],
        ['Fuente que no sirve a ningún requisito', 'Colección sin destino', 'Revisarla: candidata a dejarse, para liberar recursos hacia los gaps'],
      ],
    },
    {
      t: 'p',
      md: 'La última fila es la lógica del **Collection Management Framework (CMF)** que construirás en S3M1: un cuadro que cruza fuentes, el tipo de dato que dan, su puntualidad, su retención y a qué requisito sirven. Qué ve exactamente cada fuente interna (EDR, proxy, DNS, NetFlow, SIEM) lo verás en S1M6; aquí basta con la regla: **el requisito manda y la fuente se elige por lo que puede responder**, no al revés.',
    },
    {
      t: 'p',
      md: 'Un error de razonamiento que el plan de colección ayuda a evitar: **ausencia de evidencia en una fuente que no mira no es evidencia de ausencia**. Si el log del proxy se guarda 30 días y la EEI pregunta por conexiones de hace dos meses, que el proxy no muestre nada no responde la EEI. Es un gap de esa ventana, y el informe tiene que decirlo.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen: qué impulsa los requisitos',
      md: 'Los requisitos dirigen sobre todo el **plan de colección** (y, después, el análisis y los productos). Un gap no se cierra comprando un feed cualquiera: se cierra con la fuente que ve los indicadores de **ese** requisito, o se declara como limitación.',
    },
    {
      t: 'check',
      q: {
        q: 'To satisfy the EEIs derived from a PIR, what does JP 2-0 say the intelligence staff should identify?',
        choices: [
          'The specific indicators that could fill the gap in the command\'s knowledge',
          'The analyst who will own the final report and its distribution list',
          'The full list of commercial threat feeds the organization could subscribe to',
          'The friendly force information requirements of every subordinate unit',
        ],
        answer: 0,
        explain:
          'JP 2-0: to satisfy information requirements, including EEIs, intelligence staffs should identify the specific indicators that could fill a gap in knowledge. Indicators are what sources can observe, so they link requirements to the collection plan. FFIRs concern friendly forces, not the adversary.',
      },
    },

    // ── 5.5 ─────────────────────────────────────────────────────────────────
    { t: 'h', text: 'Los PIRs de Meridian' },
    {
      t: 'callout',
      kind: 'story',
      title: '🎖️ Operación VELVET CICADA — tu primer encargo',
      md: 'Meridian Dynamics (aeroespacial, 8.000 empleados) te ficha como su primera analista CTI. Rumores de robo de diseños en el sector y un board nervioso. El CISO te pide: «Proponme nuestros primeros PIRs». Tú propones y ordenas; él designa. Eso harás en el **Lab 1B: PIR Workshop**.',
    },
    {
      t: 'p',
      md: 'Unas semanas más tarde, el equipo ya trabaja con tres PIRs activos (los verás en el CMF de S3M1). **PIR-1:** ¿se ha ejecutado el loader GLASS VIPER en algún equipo propio? **PIR-2:** ¿qué infraestructura nueva registra el actor antes de atacar? **PIR-3:** ¿algún proveedor de Meridian ha sido comprometido y usado como vía de entrada? Bajemos el PIR-1 a EEIs y fuentes. La decisión que lo justifica es clara: si la respuesta es sí, se abre un incidente y se aíslan los equipos afectados.',
    },
    {
      t: 'table',
      headers: ['EEI del PIR-1', 'Fuente que la puede cerrar', 'Límite que hay que conocer'],
      rows: [
        ['¿Aparece algún hash conocido del loader en algún equipo?', 'EDR interno (ejecución en el equipo, en segundos)', 'Retención de 90 días: lo anterior no se ve'],
        ['¿Ha hablado algún equipo con la infraestructura de mando y control conocida?', 'Proxy / NetFlow (comunicaciones de red, en minutos)', 'Retención de 30 días: ventana más corta que la del EDR'],
        ['¿Qué hace la muestra al ejecutarse, para buscarla aunque cambie el hash?', 'Sandbox interno (comportamiento de la muestra)', 'Solo describe la muestra que se le da; no dice qué pasó en los equipos'],
      ],
    },
    {
      t: 'p',
      md: 'Dos lecturas del cuadro. La primera: **cada EEI tiene su fuente**, y ninguna fuente sola responde el PIR; el juicio sale de juntarlas. La segunda: las **retenciones mandan**. Si la pregunta del CISO es «¿desde noviembre?», el proxy solo cubre el último mes y el EDR los últimos tres; lo que quede fuera es un gap parcial que el informe debe nombrar.',
    },
    {
      t: 'p',
      md: 'El **PIR-3** es el caso contrario: en el CMF de Meridian **ninguna fuente** ve la seguridad de los proveedores. Es un **gap** completo. Las salidas posibles son abrir un collection requirement (pedir telemetría a los proveedores clave por contrato, unirse a un intercambio de la cadena de suministro) o, mientras tanto, declarar la limitación en cada informe que hable de proveedores. Lo que no vale es responder «no hay indicios» cuando nadie está mirando.',
    },
    {
      t: 'p',
      md: '**Una petición ad hoc en el mismo caso (supuesto).** Supongamos que un viernes el CISO escribe: «El lunes firmamos la compra de un taller de mecanizado. Antes del lunes, ¿hay algo que diga que su red está comprometida?». No es un PIR nuevo del trimestre ni un standing requirement: es una **RFI**, urgente y nacida de un evento. Lo primero es mirar qué tienes ya (avisos del ISAC, búsquedas previas); si no hay nada, se abre un collection requirement con SIRs concretos (dominios del taller, fechas, qué tipo de compromiso).',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen: qué fuente cierra qué EEI',
      md: 'En los escenarios del examen, **ejecución en un equipo** se busca en la telemetría del host (EDR), **comunicación con una infraestructura** en los registros de red (proxy, NetFlow, DNS) y **comportamiento de una muestra** en el sandbox. La trampa es elegir una fuente que existe pero que no ve el indicador que la EEI pide, o que no lo guarda el tiempo suficiente.',
    },
    {
      t: 'check',
      q: {
        q: 'Meridian\'s PIR-1 asks whether the GLASS VIPER loader has run on any company host. Which source in Meridian\'s CMF can BEST close the EEI "Has any host executed a file with one of the loader\'s known hashes?"',
        choices: [
          'Passive DNS, which keeps the domain-to-IP history for years',
          'The internal EDR, which records execution on each company host',
          'The internal sandbox, which shows how the sample behaves',
          'The aerospace ISAC, which shares sector TTPs and alerts',
        ],
        answer: 1,
        explain:
          'Execution on a host is seen by host telemetry: in Meridian\'s CMF that is the EDR (execution in seconds, 90-day retention). The sandbox describes the sample itself but not whether it ran on Meridian\'s hosts; passive DNS and the ISAC serve PIR-2.',
      },
    },

    // ── Resumen ─────────────────────────────────────────────────────────────
    { t: 'h', text: 'Lo esencial' },
    {
      t: 'list',
      items: [
        '**Intelligence requirement:** asunto sobre el que hace falta recoger información o producir inteligencia; nace de un hueco de conocimiento.',
        '**PIR:** requisito declarado prioritario. Cualquiera propone, inteligencia (J-2) consolida y recomienda orden, **el decisor designa**.',
        'Los PIR reciben más apoyo; el resto se atiende **as time and resources allow**.',
        'Un buen PIR **apoya una decisión crítica**, tiene plazo, se ordena por prioridad, va por fases y se **actualiza o elimina** cuando la situación cambia; su número cabe en la capacidad del equipo.',
        'Cadena: PIR → information requirements → **EEIs** (el subconjunto que respondería al PIR) → **RFIs** → **production requirement** (la información ya existe) o **collection requirement** (hay que recogerla).',
        '**RFI** = petición específica, urgente y ad hoc, distinta de los **standing requirements**. Si pide colección, debe llevar **SIRs**; si no, se pactan con quien pide.',
        'Cada requisito se mapea a fuentes que ven sus indicadores: requisito sin fuente = **gap**; fuente sin requisito = colección sin destino; retención corta = gap parcial.',
        'Ausencia de evidencia en una fuente que no mira (o que ya borró) no es evidencia de ausencia.',
      ],
    },
  ],
  quiz: [
    {
      id: 's1m5q1',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-3'],
      prompt: 'What distinguishes a PIR from other intelligence requirements?',
      choices: [
        'PIRs only concern nation-state actors and advanced persistent threat groups',
        'PIRs are stated as priorities by the decision maker and get more support',
        'PIRs are classified requirements that only cleared analysts may read',
        'PIRs are permanent standing questions that never need periodic review',
      ],
      choiceExplanations: [
        "Priority depends on the decision at stake, regardless of actor type.",
        "The decision maker identifies a need important enough to direct scarce resources. Review how requirements are ranked.",
        "Classification controls access to the question. It says nothing about urgency.",
        "A standing need can have low priority. Duration and priority are separate attributes.",
      ],
      answer: 1,
      explain:
        'In JP 2-0 a PIR is an intelligence requirement stated as a priority; the commander designates it and it receives increased support and priority in resource allocation. PIRs are not limited to any actor type, and they are updated or eliminated as the situation changes, so "never reviewed" is wrong.',
    },
    {
      id: 's1m5q2',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-3'],
      prompt:
        'Meridian\'s CISO must decide which entry points the SOC watches first. Which candidate is the BEST-formed PIR to support that decision?',
      choices: [
        '"What are APT groups doing this year across the aerospace and defense industries worldwide?"',
        '"Is ransomware a danger to our plants this year, and what about insiders stealing designs?"',
        '"Which intrusion sets stealing aerospace IP use supplier access, and how would we see it?"',
        '"Collect every indicator from phishing campaigns against European aerospace firms."',
      ],
      choiceExplanations: [
        "A broad survey gives the SOC no criterion for selecting entry points.",
        "A yes or no answer about danger still leaves the monitoring order unresolved.",
        "The question ties relevant actors and entry methods to a concrete monitoring choice. Test a PIR by imagining its answer.",
        "Collecting indicators specifies an activity without identifying the uncertainty to resolve.",
      ],
      answer: 2,
      explain:
        'The best PIR is the one tied to the pending decision: it names the entry vector and asks how Meridian would observe it, which is exactly what the SOC prioritisation needs. The worldwide APT question is a topic with no decision behind it; the ransomware/insider option bundles unrelated topics; "collect every indicator" is a collection order, not a question.',
    },
    {
      id: 's1m5q3',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-3'],
      prompt: 'Intelligence requirements primarily drive which next activity?',
      choices: [
        'The collection plan, mapping each requirement to sources that answer it',
        'The IR retainer, deciding which incidents will be outsourced to a provider',
        'The SOC shift schedule, staffing alert triage around the clock',
        'Report formatting, choosing a template for each consumer audience',
      ],
      choiceExplanations: [
        "Convert each information gap into source, task and deadline. This is the bridge from requirements to collection.",
        "An incident response contract governs support arrangements, not which evidence is missing.",
        "Staffing determines capacity but does not specify what to observe.",
        "Presentation choices come after identifying the information the consumer needs.",
      ],
      answer: 0,
      explain:
        'JP 2-0 places requirements and the collection plan together in planning and direction: each requirement is mapped to sources that can observe its indicators, which exposes gaps. Staffing, retainers and templates are management choices that requirements may inform, but they are not what requirements primarily drive.',
    },
    {
      id: 's1m5q4',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-3'],
      prompt:
        'Meridian\'s CTI team keeps the question "Which threat groups target our sector and with what TTPs?" open all year and reviews it every quarter. This is BEST described as a(n):',
      choices: [
        'Ad hoc requirement',
        'Collection gap',
        'Request for information',
        'Standing requirement',
      ],
      choiceExplanations: [
        "An ad hoc request ends when the immediate question is resolved.",
        "A gap describes missing knowledge. The scenario emphasizes continued demand for updates.",
        "An RFI can initiate work, but the enduring obligation is the distinguishing clue.",
        "A standing requirement survives the first answer. Review how often the consumer needs it refreshed.",
      ],
      answer: 3,
      explain:
        'A permanent question reviewed periodically is a standing requirement. An RFI, by JP 2-0\'s definition, is a specific, time-sensitive ad hoc requirement, distinct from standing requirements; a collection gap is a requirement with no source.',
    },
    {
      id: 's1m5q5',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-3'],
      prompt:
        'A business unit asks the CTI team for "everything about APT28, APT29, Lazarus, and also cybercrime trends, weekly." What is the MAIN problem with this requirement?',
      choices: [
        'It names specific groups instead of describing the behaviors to watch for',
        'Its weekly cadence is too slow to support tactical blocking decisions',
        'It bundles several broad topics and attaches no decision to any of them',
        'It should be routed to the SOC, which owns day-to-day detection work',
      ],
      choiceExplanations: [
        "Naming groups can narrow scope when their relevance is clear.",
        "Weekly delivery may suit the decision. Changing frequency alone leaves the scope open.",
        "Separate the topics and ask what action each answer would change. That turns a broad request into testable needs.",
        "Reassigning the request leaves the receiving team with the same ambiguity.",
      ],
      answer: 2,
      explain:
        'A PIR exists to support a decision; this request is several topics with no decision attached, so nobody can rank it or know when it is answered. The fix is to ask the requester what they will decide and by when. Naming groups is not a flaw in itself, and the cadence or routing are secondary to the missing decision.',
    },
    {
      id: 's1m5q6',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-3'],
      prompt: 'Who should ultimately validate that a PIR is truly a priority?',
      choices: [
        'The CTI analyst who drafted and wrote it up',
        'The feed vendor that supplies its main sources',
        'The red team that will emulate the threat',
        'The decision maker the PIR is meant to serve',
      ],
      answer: 3,
      choiceExplanations: [
        'The analyst can refine the wording and estimate the effort. Approval requires authority to choose between competing business decisions.',
        'A provider can describe source availability and delivery dates. Its commercial coverage is a poor basis for deciding which business uncertainty matters most.',
        'An exercise team may be a valuable customer and can nominate a question. Being responsible for an exercise does not confer authority over all priorities.',
        'The owner of the decision can explain what will change once the question is answered and whether that decision justifies priority over other work.',
      ],
      explain:
        'In the 2013 JP 2-0 model used in this lesson, staff recommend priorities and the commander designates them. In the corporate example, identify the person responsible for the decision that the intelligence will support.',
    },
    {
      id: 's1m5q7',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-3'],
      prompt:
        'An EEI asks whether any Meridian mailbox received messages from a newly reported sender domain in the last 30 days. The mail gateway logs for that period are already stored, but nobody has searched them. What kind of requirement should the RFI become?',
      choices: [
        'A production requirement, as the information already exists',
        'A collection requirement, to task the gateway to gather new data',
        'A new PIR, because the CISO must approve every log search',
        'A standing requirement, reviewed each quarter by the SOC',
      ],
      answer: 0,
      choiceExplanations: [
        'The staff have the underlying information but still owe an assessment. Checking and summarizing existing records is production in this example.',
        'New collection becomes relevant if the necessary observations are unavailable. The scenario explicitly places the records for the requested period in storage.',
        'A priority intelligence requirement frames a critical decision. A request to examine existing information can support that priority without becoming another one.',
        'A quarterly review would imply an enduring need. A single question covering the previous 30 days says nothing about a recurring schedule.',
      ],
      explain:
        'Distinguish a missing answer from missing observations. Meridian has already retained the relevant period. The open task is to interpret the available records and produce an answer for the requester.',
    },
    {
      id: 's1m5q8',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-3'],
      prompt:
        'Meridian\'s PIR is "Are espionage groups trying to steal propulsion designs from European manufacturers this year, and how do they get in?" Which of these is BEST described as an EEI for that PIR?',
      choices: [
        '"What is the overall cyber threat landscape for the aerospace sector?"',
        '"Deploy a new network sensor in front of the propulsion file servers now."',
        '"Have our mail or proxy logs seen entry attempts matching those vectors?"',
        '"Which firewall vendor should Meridian choose for the next renewal?"',
      ],
      answer: 2,
      choiceExplanations: [
        'A sector overview could provide background for several priorities. It expands the scope beyond the particular designs, timeframe and activity in this question.',
        'This wording prescribes a purchase or deployment decision before establishing what information is missing. An EEI describes the evidence needed.',
        'Evidence from Meridian about the reported patterns would address a specific part of the priority. It could inform local relevance without settling the whole sector assessment.',
        'Selecting a supplier is a procurement decision. A renewal evaluation might use the assessment later, but it does not supply evidence about the reported activity.',
      ],
      explain:
        'An essential element of information is a specific question whose answer would materially help resolve a larger priority. Look for an observation that can reduce uncertainty about the relevance of the reported activity to Meridian.',
    },
    {
      id: 's1m5q9',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-3'],
      prompt:
        'Suppose that on Friday, after announcing a merger, the CISO asks: "Before we sign on Monday, is there any sign the target company\'s network is compromised?" This request is BEST classified as:',
      choices: [
        'A standing requirement for the merger programme',
        'A new PIR that replaces the quarter\'s list',
        'A collection gap in the current CMF',
        'A request for information (RFI) from the CISO',
      ],
      answer: 3,
      choiceExplanations: [
        'A standing requirement could support repeated due diligence across many acquisitions. Here the deadline applies to one transaction.',
        'Urgency can change the order of work this weekend. Replacing the quarterly priorities would require a separate decision about their continuing importance.',
        'The collection matrix can reveal gaps once the team has compared the question with available information. Nothing yet establishes that the evidence is missing.',
        'The Friday request has an identifiable customer and expires with the Monday decision. Those details make it a good example of an ad hoc RFI.',
      ],
      explain:
        'Identify the requester, the decision and the deadline. The CISO needs a specific answer before a single signing event. In the course taxonomy, this is a time-sensitive request for information.',
    },
    {
      id: 's1m5q10',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-3'],
      prompt:
        'An RFI from the IR lead turns into a collection requirement, but the request only says "find anything suspicious about the supplier." According to JP 2-0, what should the collection manager do FIRST?',
      choices: [
        'Task every available source broadly so that nothing relevant is missed',
        'Consult the requester to agree the indicators and specific questions',
        'Reject the RFI and ask for it to be resubmitted as a standing PIR',
        'Buy a commercial feed that covers the supplier\'s industry sector',
      ],
      answer: 1,
      choiceExplanations: [
        'A broad assignment creates work without establishing what result would answer the question. The team would have no agreed stopping point.',
        'Clarify the decision, the period of concern and what evidence would change the assessment. Both sides can then agree on a question with a verifiable answer.',
        'A vague question can be refined within the existing request. Turning it into a long-term priority would change its purpose without resolving the ambiguity.',
        'A sector subscription could help with a defined information gap. Buying it first assumes both that a gap exists and that this product covers it.',
      ],
      explain:
        'The word “suspicious” gives the requester and the analyst no shared test for a useful answer. The 2013 edition of JP 2-0 calls for consultation when the requester has not provided specific information requirements.',
    },
    {
      id: 's1m5q11',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-3'],
      prompt:
        'An EEI asks whether any Meridian host contacted a known C2 domain since November. It is now March and the proxy/NetFlow logs keep 30 days. The search returns no hits. Which conclusion is MOST accurate?',
      choices: [
        'No hits for the last 30 days only; earlier months remain an unseen gap',
        'No host contacted the domain since November, so the EEI is now closed',
        'The proxy is unreliable and should be removed from the collection plan',
        'The domain was never actually used against Meridian by this actor',
      ],
      answer: 0,
      choiceExplanations: [
        'Report that the available records contained no matches in the retained period. Even for that period, the conclusion is limited by the coverage and quality of those records.',
        'Closing the entire question would require evidence covering the earlier months as well. A negative result in March cannot speak for December.',
        'A source can reliably retain exactly the 30 days it was designed to keep. Limited retention is a mismatch with this question, not proof of unreliable records.',
        'A claim about what the actor never did is broader than any finding about this particular set of local records. The missing months alone preclude that inference.',
      ],
      explain:
        'Draw one line for the period requested and another for the period actually observed. A 30-day window ending in March cannot cover the full interval since November. State the unobserved months as a limitation.',
    },
    {
      id: 's1m5q12',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-3'],
      prompt:
        'Meridian\'s CISO wants to designate 14 PIRs for the quarter. The CTI team is the analyst herself, with occasional help from the SOC. What is the BEST recommendation from the CTI lead?',
      choices: [
        'Accept all 14 and give each one the same share of analyst time',
        'Drop every PIR that has no source today, whatever its decision',
        'Rank them and keep a number the team can support; others get less',
        'Let the analysts pick the PIRs they find most interesting to work',
      ],
      answer: 2,
      choiceExplanations: [
        'Equal division sounds fair, but a question tied to an imminent decision may require much more attention than one due next quarter.',
        'A missing source may itself be an important gap to explain to the decision maker. Eliminating the question conceals that uncertainty.',
        'Rank the decisions with the CISO and agree which questions can receive priority support. Keep the remaining valid needs visible at a lower service level.',
        'Analyst interest can guide professional development. It does not measure the cost to the organization of leaving a decision unsupported.',
      ],
      explain:
        'Translate priority into a service commitment. One analyst with occasional help must be able to answer the critical questions in time. The 2013 JP 2-0 model relates the number of priorities to available capacity and sets no universal quota.',
    },
  ],
};
