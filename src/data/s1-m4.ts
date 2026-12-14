import type { Module } from '../lib/types';

export const S1M4: Module = {
  id: 's1m4',
  sectionId: 's1',
  title: 'El ciclo de inteligencia',
  minutes: 25,
  objectives: [
    'Nombrar las seis categorías del proceso de inteligencia según JP 2-0 (2013) y explicar por qué no son una fila estricta',
    'Asignar una actividad o un fallo a su categoría a partir de la definición de cada una',
    'Aplicar el estándar «Timely» de ICD 203 y la evaluación continua a casos de Meridian',
    'Recorrer F3EAD y explicar por qué Exploit es, según sus autores, el paso más crítico',
  ],
  blocks: [
    {
      t: 'p',
      md: 'El **intelligence lifecycle** (ciclo de inteligencia) describe cómo una pregunta de quien decide acaba convertida en un producto que le sirve para decidir. La referencia de esta lección es la doctrina conjunta de EE. UU., **JP 2-0 (2013)**, *Joint Intelligence*, que habla de un *intelligence process* con **seis categorías** de operaciones. La literatura de CTI suele dibujarlas como un círculo de seis fases y acorta los nombres de las dos últimas. En el examen te pueden salir de las dos formas, así que apréndete ambas.',
    },
    { t: 'h', text: '4.1 Seis categorías, no seis pasos en fila' },
    {
      t: 'table',
      headers: ['#', 'Categoría (JP 2-0)', 'Nombre corto en CTI', 'Qué sale de ella'],
      rows: [
        ['1', 'Planning & Direction', '—', 'Requisitos priorizados, plan de colección, órdenes y peticiones a quien recoge'],
        ['2', 'Collection', '—', 'Datos en bruto de las fuentes planificadas'],
        ['3', 'Processing & Exploitation', '—', 'Información utilizable: convertida, correlacionada, traducida, descifrada'],
        ['4', 'Analysis & Production', '—', 'Juicios y productos terminados'],
        ['5', 'Dissemination & Integration', 'Dissemination', 'El producto entregado a quien lo necesita y metido en su trabajo'],
        ['6', 'Evaluation & Feedback', 'Feedback', 'Correcciones al propio proceso: requisitos, sensores, productos'],
      ],
    },
    {
      t: 'p',
      md: 'Lo importante de JP 2-0 no es el orden, sino el aviso que lo acompaña: las categorías **no son una secuencia rígida**. Pueden ocurrir casi a la vez, y alguna puede **saltarse**. El ejemplo de la doctrina es una petición de imágenes que se resuelve con material que ya se había recogido y explotado antes: esa petición no vuelve a pasar por collection ni por processing. Además, cuando la situación lo pide, la información relevante puede llegar **directamente** a quien la necesita. El círculo es útil para estudiar, pero engaña si lo lees como «no se puede analizar hasta que termine la colección».',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: la alerta E7 en Meridian',
      md: 'El 5 de marzo de 2026, a las 02:13 UTC, el SOC de Meridian ve un beacon HTTPS desde `ENG-WS-041` hacia `update-svc-cdn.com`. Supongamos que lo primero que pregunta IR es si ese dominio ya existía antes. La analista no lanza ninguna colección nueva: consulta el historial de passive DNS que ya estaba recogido y procesado, y responde que el dominio resuelve a `185.220.x.x` desde el 11 de febrero. **Qué se saltó la petición:** collection y processing & exploitation, porque el material ya estaba explotado. **Qué no se saltó:** el análisis (¿qué significa ese first seen?) y la entrega a IR. Al mismo tiempo, el incidente abre un requisito nuevo, «¿hay más equipos afectados?», que sí empieza en planning. Varias categorías en marcha a la vez, como dice JP 2-0.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen: nombres y orden',
      md: 'Orden: **Planning & Direction → Collection → Processing & Exploitation → Analysis & Production → Dissemination & Integration → Evaluation & Feedback**. Si una opción dice «Dissemination» o «Feedback» a secas, es la misma categoría con el nombre corto. Trampa típica: «el ciclo es estrictamente secuencial y ninguna fase puede omitirse». Según JP 2-0 es falso: las categorías se solapan y alguna se salta.',
    },
    {
      t: 'check',
      q: {
        q: 'According to JP 2-0, how do the six categories of the intelligence process relate to each other?',
        choices: [
          'They form a strict sequence: no category starts before the previous one ends',
          'They can overlap or happen almost at once, and some can be bypassed',
          'Only collection and processing may overlap; the rest keep a strict order',
          'They are independent activities with no logical order between them at all',
        ],
        answer: 1,
        explain:
          'JP 2-0 presents the categories in a logical order but warns that they may occur nearly simultaneously and that some can be bypassed (for example, a request answered with material already exploited). They are not independent either: each feeds the next.',
      },
    },
    { t: 'h', text: '4.2 Planning & Direction: todo empieza por la pregunta' },
    {
      t: 'p',
      md: 'JP 2-0 define esta categoría como el trabajo de fijar los **requisitos de inteligencia**, preparar la **arquitectura** que los va a atender, redactar el **plan de colección** y emitir las **órdenes y peticiones** a quienes recogen. En la doctrina, quien manda **designa los PIR** (priority intelligence requirements): el equipo de inteligencia los consolida y los recomienda, pero la decisión es de quien los va a usar. En una empresa ese papel lo tiene quien decide sobre el riesgo, normalmente el CISO o la dirección. Cómo se redacta y se descompone un PIR lo verás en `s1m5`; aquí basta con su papel en el ciclo: sin una pregunta aprobada no hay criterio para decidir qué recoger.',
    },
    {
      t: 'p',
      md: 'Si esta categoría se salta, el síntoma se reconoce enseguida: se recoge porque los datos existen, no porque alguien los necesite. En el curso lo llamamos *data hoarding* (acaparar datos); es una etiqueta práctica nuestra, no un término de la doctrina. El coste no es solo dinero: cada fuente sin requisito consume tiempo de procesado y de análisis que falta en otro sitio.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: el primer plan de Meridian',
      md: 'Cuando el CISO de Meridian te pide los primeros PIRs, lo que sale de planning es el CMF que estudiarás en `s3m1`. Tres PIRs aprobados (¿se ha ejecutado el loader en algún equipo propio?, ¿qué infraestructura nueva registra el actor antes de atacar?, ¿algún proveedor ha sido comprometido y usado como entrada?) y, para cada uno, las fuentes que lo atienden: EDR, proxy/netflow y sandbox para el primero; passive DNS, WHOIS histórico y el ISAC aeroespacial para el segundo. Ya en esta fase aparecen dos hallazgos: un feed comercial que no sirve a ningún PIR, candidato a cancelarse, y un PIR, el de proveedores, que no tiene ninguna fuente. Planning no solo dice qué recoger; también deja a la vista qué sobra y qué falta.',
    },
    { t: 'h', text: '4.3 Collection y Processing & Exploitation' },
    {
      t: 'p',
      md: '**Collection** es obtener los datos en bruto de las fuentes que el plan asignó a cada requisito. En CTI incluye la telemetría propia (EDR, proxy, DNS), lo que llega de fuera (feeds, ISAC, informes de otros) y lo que tú misma consultas (passive DNS, WHOIS, repositorios de muestras). Qué registra cada fuente interna y qué no ve se estudia en `s1m6`; cómo se gestiona la colección frente a los PIR, en `s3m1`.',
    },
    {
      t: 'p',
      md: '**Processing & Exploitation** convierte lo recogido en algo que un analista puede usar. JP 2-0 pone como ejemplos la **conversión y correlación** de datos, la **traducción** y el **descifrado**. La idea es siempre la misma: el material sigue diciendo lo mismo, pero en una forma legible, comparable y que se puede buscar. En CTI la aplicamos a tareas como estas (ejemplos del curso, no de la doctrina):',
    },
    {
      t: 'list',
      items: [
        'Parsear los logs del proxy y llevarlos a un formato común, con las marcas de tiempo en UTC como las del EDR.',
        'Decodificar el argumento `-enc` de un PowerShell: `SQBFAFgAKA...` es Base64 de un texto UTF-16LE que empieza por `IEX(`.',
        'Detonar una muestra en un sandbox y sacar de su informe los dominios, los imports o el formato de sus named pipes.',
        'Traducir un mensaje de un foro, o pasar los indicadores de un informe en PDF a un formato estructurado.',
      ],
    },
    {
      t: 'p',
      md: 'Robert M. Lee lo resume en una frase que conviene llevar al examen: «tools do not create intelligence». Las herramientas aceleran el procesado; el juicio lo pone una persona. Por eso processing no es analysis: decodificar el PowerShell te dice **qué** se ejecutó; decidir qué significa para Meridian ya pertenece a la categoría siguiente.',
    },
    {
      t: 'table',
      headers: ['Actividad', 'Categoría', 'Por qué'],
      rows: [
        ['Decidir que el PIR-1 necesita telemetría del EDR', 'Planning & Direction', 'Asigna fuentes a un requisito'],
        ['Recibir en la plataforma el feed del ISAC aeroespacial', 'Collection', 'Obtiene datos de una fuente'],
        ['Pasar los logs del proxy a UTC y a un formato común', 'Processing & Exploitation', 'Convierte y correlaciona lo recogido'],
        ['Decodificar el PowerShell codificado', 'Processing & Exploitation', 'Decodificar es convertir, no juzgar'],
        ['Escribir «we assess with moderate confidence…»', 'Analysis & Production', 'Es un juicio con su confianza'],
      ],
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen: clasificar actividades',
      md: 'Verbos que apuntan a **Processing & Exploitation**: *convert, correlate, translate, decrypt*, y en CTI también *decode, parse, normalize*. A **Analysis & Production**: *assess, judge, hypothesis, confidence*. A **Planning & Direction**: *requirement, tasking, collection plan*. Trampa típica: detonar una muestra «parece» recoger datos nuevos, pero el binario ya estaba recogido; lo que haces es convertirlo en información que se puede usar.',
    },
    {
      t: 'check',
      q: {
        q: 'Which category of the intelligence process turns raw collected material into a form analysts can work with?',
        choices: [
          'Collection',
          'Processing & Exploitation',
          'Analysis & Production',
          'Dissemination & Integration',
        ],
        answer: 1,
        explain:
          'JP 2-0 describes processing and exploitation as converting collected material into usable forms: data conversion and correlation, translation, decryption. Collection only gathers it; analysis judges what it means.',
      },
    },
    { t: 'h', text: '4.4 Analysis & Production y Dissemination & Integration' },
    {
      t: 'p',
      md: '**Analysis & Production** junta la información, la evalúa y produce **juicios**: lo que crees que pasa, con qué probabilidad y con qué confianza. Las reglas para expresar esa incertidumbre (no mezclar probabilidad y confianza en la misma frase, separar hechos de asunciones) están en `s1m1` y se desarrollan en `s4` y `s5`. Aquí cuenta una sola cosa: lo que sale de esta categoría es un **producto** pensado para una decisión, no un volcado de lo procesado.',
    },
    {
      t: 'p',
      md: '**Dissemination & Integration** es hacer llegar ese producto a quien lo necesita, en una forma que pueda usar, y que acabe formando parte de su trabajo. Entregar no basta: un informe que llega a la bandeja correcta y no entra en ninguna decisión no ha hecho su función. Un criterio útil es el de **ICD 203**, la directiva de estándares analíticos de la comunidad de inteligencia de EE. UU.: uno de sus cinco estándares es **Timely**, que pide que el análisis se difunda **a tiempo para que se pueda actuar**. Un análisis impecable que llega tarde falla ese estándar, por bueno que sea.',
    },
    {
      t: 'p',
      md: 'La diseminación también tiene reglas sobre quién puede recibir qué. En CTI, una muy extendida es **TLP** (Traffic Light Protocol), que marca hasta dónde puede circular la información; sus autores insisten en que no es un esquema formal de clasificación. Sus colores y cómo se usan se estudian en `s3m4`.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: el flash alert del 18 de abril',
      md: 'El 18 de abril de 2026, desde las 06:00 UTC, llegan 41 correos de phishing de credenciales a la cadena de suministro de Meridian. A las 11:40 UTC sale el flash alert MER-FA-2026-014, con acciones que deben estar hechas antes de las 18:00 UTC y otro parte anunciado para las 17:00 UTC. Fíjate en lo que se decidió: entregar **antes** de tener la imagen completa, con lo que ya se sabía, porque esas acciones solo sirven si se hacen ese mismo día. Es el estándar Timely en la práctica. El informe completo puede esperar; la acción no.',
    },
    {
      t: 'check',
      q: {
        q: 'What does the "Timely" analytic standard of ICD 203 require?',
        choices: [
          'That every product is published on a fixed and predictable schedule',
          'That analysts report as soon as the very first indicator arrives',
          'That analysis is disseminated in time for it to be actionable',
          'That products show the date and time each source was collected',
        ],
        answer: 2,
        explain:
          'ICD 203 asks that analysis be disseminated in time for it to be actionable. A fixed schedule may or may not meet that, and reporting on the first indicator trades accuracy for speed without asking whether anyone can act.',
      },
    },
    { t: 'h', text: '4.5 Evaluation & Feedback: durante todo el proceso' },
    {
      t: 'p',
      md: 'La última categoría es la que más se malinterpreta. JP 2-0 no la deja para el final: la **evaluación es continua** y acompaña a todas las demás. Su objetivo es **detectar fallos pronto**, cuando todavía cuesta poco corregirlos. Los ejemplos de la doctrina dan idea de su alcance: **reformular un requisito** mal planteado, **reasignar un sensor** que no aportaba, **revisar un producto** que no respondía a lo que se pedía.',
    },
    {
      t: 'p',
      md: 'En CTI, el *feedback* llega por dos lados. Uno es el consumidor: ¿te sirvió?, ¿llegó a tiempo?, ¿qué te faltó? El otro es el propio equipo: ¿qué requisitos siguen sin respuesta?, ¿qué fuente lleva meses sin aportar nada? Sin ninguno de los dos, un equipo puede pasarse un año produciendo informes que nadie lee sin enterarse.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: el CMF de Meridian, revisado',
      md: 'Los dos hallazgos del plan de Meridian son, en realidad, evaluación en marcha. El feed comercial que no sirve a ningún PIR se propone para cancelarlo: es reasignar recursos de colección. El PIR de proveedores, sin fuente, no se arregla comprando más indicadores: o se instrumenta una fuente nueva o se documenta la limitación en cada informe que toque a proveedores. Ninguna de las dos decisiones esperó a que acabara un «ciclo»; se tomaron en cuanto el problema se vio.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen: cuándo ocurre el feedback',
      md: 'Si una opción dice que la evaluación ocurre «solo al final del ciclo» o «una vez publicado el informe», desconfía: JP 2-0 la describe como continua. Y si la pregunta es qué categoría debió **detectar** que algo fallaba, la respuesta es evaluation & feedback, aunque el fallo naciera en otra (planning, collection o dissemination).',
    },
    {
      t: 'check',
      q: {
        q: 'According to JP 2-0, when does evaluation and feedback take place?',
        choices: [
          'Only after the final product has been disseminated',
          'Once a year, when the requirements are formally reviewed',
          'Continuously, alongside every category of the process',
          'Only when a consumer complains about a specific product',
        ],
        answer: 2,
        explain:
          'JP 2-0 describes evaluation and feedback as continuous throughout the process, so that failures are found early (a requirement reworded, a sensor reassigned, a product revised). Waiting for dissemination or a complaint finds them late.',
      },
    },
    { t: 'h', text: '4.6 F3EAD: cuando operaciones e inteligencia van juntas' },
    {
      t: 'p',
      md: '**F3EAD** (*Find, Fix, Finish, Exploit, Analyze, Disseminate*) es un ciclo nacido en las operaciones especiales de EE. UU. para seleccionar y perseguir objetivos. Charles Faint y Michael Harris lo describieron en 2012, en *Small Wars Journal*, como una **fusión de operaciones e inteligencia**.',
    },
    {
      t: 'table',
      headers: ['Fase', 'Qué se hace (paráfrasis de Faint y Harris)', 'Acción y foco'],
      rows: [
        ['Find', 'Dar con un punto de partida para la colección: una pista de dónde mirar', 'Inteligencia y operaciones juntas: el punto de partida'],
        ['Fix', 'Fijar el objetivo en el espacio y en el tiempo con certeza suficiente para actuar', 'La colección de inteligencia fija el objetivo para que operaciones actúe'],
        ['Finish', 'La acción sobre el objetivo, cinética o no', 'Operaciones: la acción'],
        ['Exploit', 'Procesar y explotar lo que la acción ha capturado', 'Esfuerzo principal (inteligencia)'],
        ['Analyze', 'Convertir lo explotado en inteligencia que guía las operaciones siguientes', 'Esfuerzo principal (inteligencia)'],
        ['Disseminate', 'Hacerla llegar a todos los que pueden usarla, sin compartimentos', 'Esfuerzo principal (inteligencia)'],
      ],
    },
    {
      t: 'p',
      md: 'De los autores conviene retener dos ideas. La primera: el **esfuerzo principal** no es el *finish*, sino la parte de inteligencia, *exploit-analyze-disseminate*; cuando el finish termina, ese esfuerzo, escriben, «is just beginning». La segunda: **Exploit** es para ellos «the most critical single step in the process», porque lo que se saca de la acción es lo que permite encontrar, fijar y acabar con el **siguiente** objetivo. Así el ciclo se alimenta a sí mismo.',
    },
    {
      t: 'p',
      md: 'En CTI, F3EAD encaja bien con la respuesta a incidentes; es una aplicación del curso, no algo que digan los autores: IR hace de «operaciones» y CTI explota lo que IR recupera. No sustituye al proceso de JP 2-0. Este organiza el trabajo del equipo frente a los requisitos de quien decide; F3EAD acelera el bucle corto entre una acción y la pista siguiente.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: E7 leído con F3EAD',
      md: '**Find:** la alerta del SOC por el beacon a `update-svc-cdn.com` apunta a `ENG-WS-041`. **Fix:** la telemetría del equipo confirma qué proceso del equipo llama al dominio. **Finish:** supongamos que IR aísla el equipo (el caso no dice cuándo). **Exploit:** la muestra capturada pasa por el sandbox (informe MER-2026-023) y salen un segundo C2 de respaldo, `ocsp-verify-node.example`, y el formato propio de sus named pipes, `vc_pipe_%08x`. **Analyze:** eso dice que el actor tiene un plan B y una huella que se puede buscar en otros equipos. **Disseminate:** el SOC recibe la búsqueda del pipe y del dominio de respaldo; si aparecen en otro equipo, eso es el siguiente *Find*.',
    },
    {
      t: 'video',
      title: 'Antes de recoger nada, la pregunta: el ciclo de inteligencia y los PIRs',
      youtube: 'rM8Syyp6JlM',
      poster: 'videos/ciclo-pir-poster.png',
      transcript: 'videos/ciclo-pir-transcript.txt',
    },
    {
      t: 'callout',
      kind: 'tip',
      title: 'Si comparas con el vídeo',
      md: 'El vídeo presenta como regla que un PIR bien formado es una sola pregunta, concreta y factible, y que dos asuntos unidos por un «y también» son dos requisitos. Esos criterios son del curso (lección S1M5), no de JP 2-0. Lo que pide la doctrina es que el PIR sirva a una decisión crítica y que lo designe quien decide.',
    },
    {
      t: 'check',
      q: {
        q: 'Which phases of F3EAD do Faint and Harris call the main (intelligence) effort?',
        choices: [
          'Find, Fix, Finish',
          'Exploit, Analyze, Disseminate',
          'Fix, Exploit, Disseminate',
          'Finish, Exploit, Analyze, Disseminate',
        ],
        answer: 1,
        explain:
          'Faint and Harris put the main effort in the exploit-analyze-disseminate portion, the intelligence part of the cycle. Find and Fix involve intelligence too (Fix applies intelligence collection to the target), but they lead to Finish, the action itself.',
      },
    },
    { t: 'h', text: '4.7 Fallos típicos por fase' },
    {
      t: 'p',
      md: 'Cada categoría tiene su forma típica de fallar. La tabla junta el síntoma, un caso de Meridian (o uno ilustrativo, marcado como tal) y lo que lo corrige. Sirve para las preguntas que describen un problema y te piden la categoría.',
    },
    {
      t: 'table',
      headers: ['Categoría', 'Síntoma', 'Caso', 'Corrección'],
      rows: [
        ['Planning & Direction', 'Se recoge porque los datos existen', 'El feed comercial de Meridian que no sirve a ningún PIR', 'Ligar cada fuente a un requisito aprobado; cancelar lo que sobra'],
        ['Collection', 'Un requisito aprobado sin ninguna fuente', 'El PIR de proveedores de Meridian', 'Instrumentar una fuente o documentar la limitación'],
        ['Processing & Exploitation', 'Datos guardados que nadie puede consultar', 'Ilustrativo: cientos de correos de phishing guardados como ficheros sueltos, sin extraer remitentes ni enlaces', 'Extraer y normalizar los campos antes de que hagan falta'],
        ['Analysis & Production', 'Se reenvía lo procesado como si fuera un juicio', 'Ilustrativo: copiar el veredicto de un proveedor sin evaluarlo', 'Separar hechos de juicios; dar probabilidad y confianza'],
        ['Dissemination & Integration', 'Buen producto, audiencia o momento equivocados', 'Mandar al consejo una lista de IP; en el vídeo de `s1m3`, EMBER FOX lo aconseja: «Cuantas más, más seria parece»', 'Un producto por audiencia, a tiempo (Timely)'],
        ['Evaluation & Feedback', 'Nadie pregunta si el producto sirvió', 'Ilustrativo: un requisito que ya no le importa al decisor y se sigue atendiendo', 'Preguntar al consumidor y revisar requisitos y fuentes de forma continua'],
      ],
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen: del síntoma a la categoría',
      md: 'Lee el síntoma, no la palabra más llamativa de la opción. «Tenemos los datos pero no podemos buscarlos» es processing, aunque la opción de collection suene más grave. «El informe era bueno pero llegó tarde» es dissemination y el estándar Timely, no analysis. «Nadie se dio cuenta en meses» apunta a evaluation & feedback.',
    },
    { t: 'h', text: 'Resumen' },
    {
      t: 'list',
      items: [
        '**JP 2-0 (2013)**: seis categorías, Planning & Direction, Collection, Processing & Exploitation, Analysis & Production, Dissemination & Integration y Evaluation & Feedback.',
        '**No son una fila**: se solapan, alguna se salta (una petición resuelta con material ya explotado) y lo urgente puede ir directo a quien lo usa.',
        '**Planning** fija requisitos, arquitectura, plan de colección y órdenes; quien decide designa los PIR.',
        '**Processing** convierte lo recogido en algo usable (conversión, correlación, traducción, descifrado); no es analysis.',
        '**Analysis** produce juicios; **Dissemination** los entrega a tiempo (ICD 203, «Timely») a quien los usa; TLP dice hasta dónde pueden circular.',
        '**Evaluation & Feedback** es continua y busca fallos pronto: reformular requisitos, reasignar sensores, revisar productos.',
        '**F3EAD** (Faint y Harris): F3 es operaciones y EAD inteligencia; el esfuerzo principal es exploit-analyze-disseminate y **Exploit** es el paso más crítico, porque alimenta el siguiente Find.',
      ],
    },
  ],
  quiz: [
    {
      id: 's1m4q1',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-3'],
      prompt: 'Which category of the intelligence process comes first?',
      choices: [
        'Collection',
        'Analysis & Production',
        'Planning & Direction',
        'Evaluation & Feedback',
      ],
      choiceExplanations: [
        "Collection needs a question to guide source selection.",
        "Production interprets inputs against the requirement already agreed.",
        "Direction identifies the decision and information needs. Trace the first task back to its consumer.",
        "Feedback revises priorities throughout the cycle. It presupposes a need against which to judge performance.",
      ],
      answer: 2,
      explain:
        'Planning & Direction sets the requirements, the collection plan and the tasking; without it nobody knows what to collect. Collection is the usual trap: it is the first category that touches data, but it depends on the plan.',
    },
    {
      id: 's1m4q2',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'Detonating a malware sample in a sandbox and parsing its network indicators into a normalized format belongs to which category?',
      choices: [
        'Collection',
        'Processing & Exploitation',
        'Dissemination & Integration',
        'Analysis & Production',
      ],
      answer: 1,
      explain:
        'The binary was already collected; detonating and normalizing it converts collected material into a usable form, which is how JP 2-0 defines processing and exploitation. Analysis would start when someone judges what those indicators mean.',
    },
    {
      id: 's1m4q3',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-5'],
      prompt: 'According to JP 2-0, what is the purpose of evaluation and feedback?',
      choices: [
        'To archive finished products and sources so that analysts can reuse them later',
        'To check all along whether the process meets the need and catch failures early',
        'To rate each analyst\'s output against the production targets of the team',
        'To turn finished reports into machine-readable feeds for automated blocking',
      ],
      choiceExplanations: [
        "An archive preserves work but cannot tell whether it helped a decision.",
        "Check relevance and gaps throughout the process so collection can change while there is still time.",
        "An individual performance score measures a person rather than satisfaction of the requirement.",
        "Changing a report format need not change what the team learns from the consumer.",
      ],
      answer: 1,
      explain:
        'Evaluation and feedback runs throughout the process to see whether it serves the consumer, so requirements, sensors or products can be corrected early. Archiving and feed conversion are useful tasks, but they do not evaluate anything.',
    },
    {
      id: 's1m4q4',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-3'],
      prompt:
        'A team subscribes to twelve threat feeds "to have everything", but no requirements have been defined. Which failure does this BEST illustrate?',
      choices: [
        'Processing failure: more raw data arrives than anyone can normalize',
        'Dissemination failure: the feed data reaches the wrong audience',
        'Collection without direction: Planning & Direction never happened',
        'Analysis failure: analysts lack the skills to exploit the feeds',
      ],
      choiceExplanations: [
        "Faster parsing would still leave twelve streams without a purpose.",
        "Choosing a delivery channel assumes the team knows who needs the result.",
        "Ask which decision each feed supports. Without that link, there is no principled way to prioritize collection.",
        "More analysts might handle the volume but cannot infer a missing requirement from volume alone.",
      ],
      answer: 2,
      explain:
        'Collecting because data exists, not because a requirement asks for it, is the mark of a skipped Planning & Direction. The processing overload may well follow, but it is a consequence; the root failure is the missing requirements.',
    },
    {
      id: 's1m4q5',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-4'],
      prompt: 'In F3EAD, which phase comes immediately after Finish?',
      choices: [
        'Find: the cycle restarts by searching for the next target',
        'Disseminate: results go out to stakeholders straight away',
        'Exploit: captured material is processed for intelligence',
        'Fix: the target is located precisely before any action',
      ],
      answer: 2,
      explain:
        'After the action (Finish) comes Exploit, which processes what was captured and feeds Analyze and Disseminate. Find only comes back later, fed by what the exploitation produced.',
    },
    {
      choiceExplanations: [
        "Processing would make observations usable. The sentence goes further by inferring an intention behind them.",
        "Acquiring records would be collection. An assessment of what they imply is a later intellectual task.",
        "Feedback asks whether the answer met a consumer's need. Confidence in a judgment is not a consumer satisfaction rating.",
        "The analyst interprets observations and expresses an assessment with uncertainty. Those verbs signal production of a judgment.",
      ],
      id: 's1m4q6',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'Writing the assessment "We assess with moderate confidence that the actor staged data for exfiltration" happens in which category?',
      choices: [
        'Processing & Exploitation',
        'Collection',
        'Evaluation & Feedback',
        'Analysis & Production',
      ],
      answer: 3,
      explain:
        'A judgment with an explicit confidence level is the output of Analysis & Production. Processing only makes the data usable; it does not say what it means.',
    },
    {
      choiceExplanations: [
        "The question itself provides direction. A new task can still rely on information obtained earlier.",
        "A prior report already contains usable material. Reusing it saves a new round of obtaining and preparing data.",
        "The analyst must determine whether the report answers this question and convey the answer. Delivery is visible in the scenario.",
        "Some interpretation remains necessary to match the report to the request. The clearest saving is upstream of that judgment.",
      ],
      id: 's1m4q7',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-5'],
      prompt:
        'Suppose the CISO asks whether the sandbox found any fallback C2 for the E7 sample. The analyst answers in minutes from the MER-2026-023 report, written earlier from material already collected and exploited. Which categories did this request MOST likely bypass?',
      choices: [
        'Planning & Direction and Collection',
        'Collection and Processing & Exploitation',
        'Analysis & Production and Dissemination & Integration',
        'Processing & Exploitation and Analysis',
      ],
      answer: 1,
      explain:
        'JP 2-0 notes that a request can be met with material already collected and exploited, so it skips collection and processing. Planning still happened in a light form (the CISO asked a question), and the answer still had to be judged and delivered.',
    },
    {
      id: 's1m4q8',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-9'],
      prompt:
        'Suppose Meridian CTI completes a thorough, well-sourced assessment of the 18 April credential-phishing wave, but it reaches the SOC two days after its recommended actions could still help. Which ICD 203 standard does it fail MOST clearly?',
      choices: [
        'Timely: disseminated in time for the reader to act on it',
        'Objective: judgments free of bias and of wishful thinking',
        'All available sources: critical gaps identified and worked',
        'Relevance: the product addresses what the customer needs',
      ],
      answer: 0,
      choiceExplanations: [
        'The delivery deadline comes from the decision. Here the two-day delay is enough to prevent the intended action even though the assessment was thorough.',
        'Objectivity concerns the independence of the judgment from bias or preference. Late delivery supplies no evidence that the conclusion was slanted.',
        'A sourcing problem would involve missing or poorly evaluated evidence. The facts describe a well-supported assessment and specify a delivery problem.',
        'Relevance asks whether the assessment addresses the reader’s need. The recommendations did address it, but the opportunity to use them had passed.',
      ],
      explain:
        'Reconstruct the timeline from the recipient’s point of view. If the last useful decision was on Monday, an accurate assessment delivered on Wednesday misses the action window. Under ICD 203 this is a timeliness failure.',
    },
    {
      choiceExplanations: [
        "Another channel may solve the problem, but first ask the team why it is not reading the product.",
        "Changing the question could help if priorities changed. Lack of readership alone does not establish that cause.",
        "An early check with the recipient would reveal nonuse. Repeat the check during delivery instead of waiting for a quarterly review.",
        "Improving the content presumes readers found it unhelpful. They may never have seen the report.",
      ],
      id: 's1m4q9',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-5'],
      prompt:
        'Suppose Meridian CTI sends a weekly exposure report to the patching team for three months before learning that nobody there opens it. Which category should have caught the problem earlier?',
      choices: [
        'Dissemination & Integration: a better channel should be used',
        'Planning & Direction: the requirement should be rewritten',
        'Evaluation & Feedback: it checks with the consumer all along',
        'Analysis & Production: the content should be more actionable',
      ],
      answer: 2,
      explain:
        'The fix may well lie in dissemination or planning, but the category whose job is to detect failures early, throughout the process, is evaluation and feedback. Three months of silence is a failure to evaluate.',
    },
    {
      id: 's1m4q10',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-4'],
      prompt:
        'Suppose IR isolates ENG-WS-041 after the E7 alert and the team lead wants to close the ticket because "the threat is contained". Using F3EAD as Faint and Harris describe it, what is the BEST reply from CTI?',
      choices: [
        'Agree: Finish is the goal of the cycle, so the work is done now',
        'Not yet: the main effort, exploiting what was captured, starts now',
        'Not yet: Disseminate must come before Exploit so leaders hear first',
        'Agree, but restart Find at once using fresh external threat feeds',
      ],
      answer: 1,
      explain:
        'Faint and Harris put the main effort in exploit-analyze-disseminate and call Exploit the most critical single step, because it leads to the next target. Restarting Find from external feeds sounds proactive but throws away the best lead: what the action captured.',
    },
    {
      choiceExplanations: [
        "A time-sensitive observation can reach the responsible consumer directly. Label what is verified and distinguish it from later analysis.",
        "A finished assessment may follow. Requiring it before any notification would defeat the immediate need for information.",
        "Planning normally guides effort. It does not imply a fresh formal approval for each relevant observation already in hand.",
        "The alert still contributes to the intelligence process. The model allows interaction among activities instead of a mandatory linear handoff.",
      ],
      id: 's1m4q11',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-5'],
      prompt:
        'Suppose that during the E7 alert the CTI analyst on call phones the IR lead with the beacon details at once, before any assessment is written. A manager later says this "broke the intelligence cycle". According to JP 2-0, what is the BEST response?',
      choices: [
        'No breach: relevant information may go straight to the user who needs it',
        'Valid: Analysis & Production has to finish before anything is shared',
        'Valid: a requirement had to be approved in Planning before acting on it',
        'No breach: an alert of this kind falls outside the intelligence process',
      ],
      answer: 0,
      explain:
        'JP 2-0 warns that the categories are not a rigid sequence and that relevant information can go directly to the user when the situation requires it. Saying that the alert falls outside the intelligence process reaches the right verdict for the wrong reason: the call is still intelligence work, just delivered early.',
    },
    {
      choiceExplanations: [
        "The records exist but timestamps and formats prevent comparison. Preparing a common time basis is a processing task.",
        "The source was collected for thirty days. There is no evidence that its subject matter is irrelevant.",
        "The same question can be answered once the records are comparable. The obstacle occurs before interpretation.",
        "A poorly framed requirement would obscure the decision. Here the team knows which records to compare and cannot align them.",
      ],
      id: 's1m4q12',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'Suppose Meridian keeps 30 days of proxy logs, but each sensor writes its own format in local time, so when PIR-1 needs an answer nobody can match them against EDR data in UTC. Which category is the MOST likely bottleneck?',
      choices: [
        'Processing & Exploitation: the data is kept but unusable',
        'Collection: the proxy is the wrong source for PIR-1',
        'Analysis & Production: analysts ask the wrong questions',
        'Planning & Direction: PIR-1 was never tied to a decision',
      ],
      answer: 0,
      explain:
        'The data exists; what is missing is the conversion and correlation that make it usable, which is processing and exploitation. Collection is the tempting answer, but the CMF already maps proxy data to PIR-1, so the source is not the problem.',
    },
  ],
};
