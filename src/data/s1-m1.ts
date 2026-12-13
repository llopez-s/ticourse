import type { Module } from '../lib/types';

export const S1M1: Module = {
  id: 's1m1',
  sectionId: 's1',
  title: '¿Qué es inteligencia?',
  minutes: 22,
  objectives: [
    'Definir intelligence por su propósito: anticipar y ayudar a elegir entre cursos de acción',
    'Distinguir data, information e intelligence y la fase del proceso que produce cada una',
    'Separar en un informe hechos, juicios, estimaciones y asunciones',
    'Expresar la incertidumbre: probabilidad del hecho frente a confianza en el juicio',
    'Entender la inteligencia como proceso, producto y profesión',
    'Conocer las disciplinas de colección (INTs) y por qué la telemetría propia es la mejor fuente de CTI',
  ],
  blocks: [
    {
      t: 'p',
      md: 'La palabra *inteligencia* está sobrecargada: los fabricantes la usan para vender feeds, las plataformas para nombrar una pestaña y los periódicos para hablar de espías. En CTI necesitas una definición estrecha, porque de ella sale todo lo demás: qué recoges, cómo lo analizas y cómo lo escribes. Esta lección construye esa definición con fuentes públicas de la comunidad de inteligencia: la doctrina conjunta estadounidense JP 2-0 (edición de 2013), la directiva ICD 203 de estándares analíticos, el ensayo de Sherman Kent sobre las palabras de probabilidad y el *whitepaper* de Robert M. Lee sobre la Sliding Scale.',
    },

    // 1.1 ------------------------------------------------------------------
    { t: 'h', text: 'Inteligencia: para qué sirve' },
    {
      t: 'p',
      md: '**Intelligence** es información que se ha recogido, procesado y **analizado** para responder a la pregunta (el **requirement**) de alguien que tiene que decidir, de modo que decida con menos incertidumbre. Lo que la define no es la fuente ni el formato, sino el propósito: servir a una decisión.',
    },
    {
      t: 'p',
      md: 'La doctrina JP 2-0 (2013) concreta qué añade la inteligencia respecto a la información. Señala dos rasgos: la inteligencia **permite anticipar** situaciones futuras y **aclara las diferencias entre los cursos de acción** posibles. Y subraya su **naturaleza estimativa** (*estimative nature*): la inteligencia se atreve a decir lo que probablemente pasará, no solo lo que ya pasó. Lee lo dice desde otro ángulo: la inteligencia produce una evaluación que **cubre un hueco de conocimiento identificado antes**. Sin pregunta previa no hay hueco que cubrir, y sin hueco lo que tienes es una colección de datos.',
    },
    {
      t: 'table',
      headers: ['', 'Information', 'Intelligence'],
      rows: [
        ['Pregunta que responde', 'Qué ha pasado, cuánto, dónde', 'Qué significa, qué pasará, qué conviene hacer'],
        ['Tiempo', 'Pasado y presente', 'Mira hacia delante (anticipa)'],
        ['Contenido típico', 'Hechos verificables y correlacionados', 'Juicios con su grado de probabilidad y su confianza'],
        ['Relación con la decisión', 'Puede ser útil, pero no compara opciones', 'Aclara en qué se diferencian los cursos de acción'],
        ['Quién la produce', 'Puede salir de una herramienta', 'Siempre la produce un analista'],
      ],
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: el CISO pregunta por una IP',
      md: 'El CISO de Meridian Dynamics te enseña una línea del proxy con la IP `141.98.6.10` y pregunta qué sabemos de ella. Respuesta A: «La IP aparece en el proxy de tres equipos desde el lunes y el martes sirvió un panel de phishing que imitaba nuestro inicio de sesión». Respuesta B: lo mismo, más «valoramos que el actor probablemente seguirá usando este proveedor; bloquear la IP corta este panel, pero vigilar los dominios nuevos de ese proveedor nos avisaría del siguiente». A **describe**; B **anticipa** y compara dos cursos de acción (bloquear frente a vigilar). Solo B es intelligence.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'Si te preguntan qué distingue **más** a la inteligencia de la información, busca la opción de *anticipar* o *apoyar una decisión entre opciones*. Las trampas típicas son rasgos que no la definen: que la fuente sea secreta o de pago, que esté guardada en una plataforma, que tenga indicadores bloqueables o que sea mucho volumen.',
    },
    {
      t: 'check',
      q: {
        q: 'An analyst reports: "141.98.6.10 served a phishing panel on Tuesday imitating our SSO page." Which addition would BEST turn this into intelligence?',
        choices: [
          'A list of every other domain that has resolved to the same IP address',
          'The raw proxy log lines for the three workstations that contacted the IP',
          'A conversion of the indicator into a structured format for the platform',
          'A judgment on what the actor will likely do next and which response it favors',
        ],
        answer: 3,
        explain:
          'Intelligence anticipates and clarifies the difference between courses of action. More related data, raw logs or a new format still describe what happened; they do not support the decision.',
      },
    },

    // 1.2 ------------------------------------------------------------------
    { t: 'h', text: 'Data → information → intelligence' },
    {
      t: 'p',
      md: 'JP 2-0 dibuja la relación como una cadena en la que cada salto lo da una fase del proceso. Del **entorno** (lo que pasa en el mundo y en tu red) la **collection** obtiene **data**. La fase de **processing and exploitation** convierte esos datos en formas utilizables (correlacionar, convertir formatos, traducir, descifrar) y el resultado es **information**. La fase de **analysis and production** integra, evalúa e interpreta esa información y el resultado es **intelligence**.',
    },
    {
      t: 'table',
      headers: ['Escalón', 'Qué es', 'Fase que lo produce (JP 2-0)', 'Ejemplo en Meridian'],
      rows: [
        ['Data', 'Hechos crudos, sin contexto ni correlación', 'Collection', 'Una IP en un log del proxy: `141.98.6.10`'],
        ['Information', 'Datos correlacionados que responden a una pregunta factual', 'Processing and exploitation', 'Esa IP sirvió el martes un panel de phishing que imitaba el inicio de sesión de Meridian'],
        ['Intelligence', 'Información analizada que sostiene un juicio orientado a una decisión', 'Analysis and production', '«Valoramos que el actor probablemente reutilizará este proveedor; recomendamos vigilar los registros nuevos en esa red»'],
      ],
    },
    {
      t: 'p',
      md: 'Lee añade una advertencia que conviene recordar: **las herramientas no crean inteligencia; solo los analistas**. Una plataforma puede recoger, deduplicar, enriquecer y puntuar millones de indicadores, y todo eso es procesamiento. El juicio que responde a la pregunta de un decisor lo pone una persona.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'La distinción **data → information → intelligence** es examinable. Truco: si la frase contiene un *juicio analítico* orientado a decisión («we assess», «likely», recomendación), es intelligence. Si es un hecho verificable aislado, es data o information. ¿Dónde cae un recuento? Un evento suelto (un inicio de sesión fallido, una línea del cortafuegos) es **data**; un panel o un informe que ya ha contado y agrupado esos eventos («300 conexiones bloqueadas desde 5 países esta mañana») es **information**: alguien, persona o herramienta, ya los ha procesado y correlacionado, pero nadie ha juzgado qué significan. Ojo: filtrar, ordenar o seleccionar un feed según el requirement del decisor no lo convierte en intelligence — sigue siendo information, mejor apuntada; el salto lo da el juicio analítico que contesta su pregunta y sostiene su decisión.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: tres salidas de un mismo feed',
      md: 'Meridian recibe el feed del ISAC aeroespacial. (1) El fichero tal como llega, con miles de dominios e IPs: **data**. (2) Tras deduplicarlo, quitar lo caducado y quedarse con lo que coincide con el sector aeroespacial y con tus registros de DNS: **information**, mejor apuntada pero sin juicio. (3) Una nota al CISO que, sobre esa lista, da un juicio con su calificador (por ejemplo, que es probable que dos de esos dominios se usen contra Meridian en las próximas semanas) y una recomendación (vigilarlos o bloquearlos ya): **intelligence**. El ejemplo es ilustrativo: lo que cambia de (2) a (3) no es la cantidad de datos, sino el juicio.',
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

    // 1.3 ------------------------------------------------------------------
    { t: 'h', text: 'Tres tipos de afirmación' },
    {
      t: 'p',
      md: 'Sherman Kent fue vicepresidente y después presidente del Board of National Estimates entre 1950 y 1967, el órgano que supervisaba las estimaciones nacionales de inteligencia de EE. UU. (las NIE, *National Intelligence Estimates*), y dedicó buena parte de su carrera a que los analistas escribieran con precisión. En su ensayo *Words of Estimative Probability* cuenta una sesión informativa en la que alguien señala en un mapa un aeródromo nuevo, fotografiado desde el aire, y hace tres afirmaciones de naturaleza distinta:',
    },
    {
      t: 'table',
      headers: ['Tipo', 'Qué describe', 'En el aeródromo de Kent', 'En Meridian'],
      rows: [
        ['1. Hecho', 'Algo cognoscible y conocido con mucha certeza', 'Hay un aeródromo en ese punto y su pista más larga mide tanto', '`meridian-sso-portal.com` resuelve hoy a `141.98.6.10`'],
        ['2. Juicio', 'Algo cognoscible, pero conocido solo por indicios', 'Es casi seguro un aeródromo militar (la prueba es circunstancial)', 'Es casi seguro un portal de phishing dirigido a empleados de Meridian'],
        ['3. Estimación', 'Algo que todavía no puede saber nadie', 'Pueden ampliarlo como base estratégica; es posible que lo hagan', 'Es probable que el actor registre más dominios parecidos antes de su próxima campaña'],
      ],
    },
    {
      t: 'p',
      md: 'Kent observa que los pasajes más importantes de un informe son casi siempre del tipo 2 y 3, porque lo que más te interesa del adversario es justo lo que más protege. Por eso esas frases necesitan un calificador que diga cuánto se aleja de la certeza: el «casi seguro» del juicio indica que la prueba llega lejos, pero no al cien por cien.',
    },
    {
      t: 'p',
      md: 'La ICD 203 convierte esta idea en norma. Uno de sus estándares de oficio (*tradecraft standards*) exige **distinguir la información de base, las asunciones y los juicios**. Define la **assumption** como una suposición que se usa para enmarcar o sostener un argumento, y el **judgment** como una conclusión basada en la información, el análisis y las asunciones. Pide escribir las asunciones de forma explícita cuando son la pieza clave del argumento o cuando tapan un hueco importante de información, y explicar qué pasaría con los juicios si la asunción resultara falsa.',
    },
    {
      t: 'table',
      headers: ['Elemento (ICD 203)', 'Cómo reconocerlo', 'Ejemplo'],
      rows: [
        ['Underlying information', 'Lo observado o recogido; se puede comprobar', 'El panel estuvo activo el martes en `141.98.6.10`'],
        ['Assumption', 'Una premisa que no se ha comprobado y sobre la que se apoya el razonamiento', '«Partimos de que el actor sigue teniendo cuenta en ese proveedor»'],
        ['Judgment', 'La conclusión del analista, con su calificador', '«Valoramos que probablemente volverá a usar ese proveedor»'],
      ],
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'Una frase con «casi seguro» o «probablemente» **no es un hecho**, aunque suene rotunda: es un juicio o una estimación. Y una asunción no es un juicio débil: es una premisa sin comprobar. La pista suele estar en verbos como «partimos de», «suponemos» o «si se mantiene…».',
    },
    {
      t: 'check',
      q: {
        q: 'A briefing for Meridian\'s CISO contains: "The actor will probably register more lookalike domains before its next campaign." In Kent\'s three kinds of statements, this is BEST classified as:',
        choices: [
          'An estimate about something that cannot yet be known by anyone',
          'A statement of fact that is knowable and already known with certainty',
          'A judgment about something knowable that is known only through indirect evidence',
          'A source description that rates the credibility of the reporting',
        ],
        answer: 0,
        explain:
          'The actor may not even have decided yet, so the statement reaches into the literally unknowable: Kent\'s third type. A judgment (type 2) is about something already knowable, such as whether the portal is a phishing site.',
      },
    },

    // 1.4 ------------------------------------------------------------------
    { t: 'h', text: 'Incertidumbre: probabilidad y confianza' },
    {
      t: 'p',
      md: 'Kent cuenta también por qué las palabras importan. En marzo de 1951, la estimación nacional NIE 29-51 concluía que un ataque contra Yugoslavia ese año debía considerarse una «*serious possibility*». Días después, el presidente del equipo de planificación del Departamento de Estado le preguntó qué probabilidades tenían en mente. Kent pensaba en unas 65 contra 35 a favor del ataque; los lectores del Departamento de Estado lo habían entendido como bastante menos. Kent preguntó entonces a los miembros del Board que habían aprobado la frase: el más bajo pensaba en 20 contra 80 y el más alto en 80 contra 20. La misma frase, firmada por todos, ocultaba un desacuerdo completo.',
    },
    {
      t: 'p',
      md: 'La respuesta de Kent fue atar las palabras a rangos numéricos. Propuso una tabla («almost certain» en torno al 93 %, «probable» en torno al 75 %, «chances about even» en torno al 50 %…). La ICD 203 aplica hoy la misma idea con la escala que deben usar los productos analíticos:',
    },
    {
      t: 'table',
      headers: ['Probabilidad', 'Término (fila 1)', 'Término (fila 2)'],
      rows: [
        ['1–5 %', 'almost no chance', 'remote'],
        ['5–20 %', 'very unlikely', 'highly improbable'],
        ['20–45 %', 'unlikely', 'improbable'],
        ['45–55 %', 'roughly even chance', 'roughly even odds'],
        ['55–80 %', 'likely', 'probable'],
        ['80–95 %', 'very likely', 'highly probable'],
        ['95–99 %', 'almost certain', 'nearly certain'],
      ],
    },
    {
      t: 'p',
      md: 'La directiva recomienda **no mezclar términos de filas distintas** (o, si se mezclan, avisarlo). Y separa dos incertidumbres que el lector tiende a confundir: la **probabilidad** (*likelihood*) de que un hecho ocurra y la **confianza** (*confidence*) del analista en la base de su juicio. Por eso prohíbe combinar un nivel de confianza y un grado de probabilidad **en la misma frase**: «we have high confidence that the actor will likely…» deja al lector sin saber qué mide cada palabra.',
    },
    {
      t: 'p',
      md: 'JP 2-0 (apéndice A) describe la confianza en tres niveles, **Low, Moderate y High**, y la apoya en tres bases: **cuántas asunciones clave** necesita el juicio, la **credibilidad y diversidad de las fuentes**, y la **solidez de la argumentación**. Fórmulas como «we judge» o «we assess» marcan cuál es el juicio clave. La ICD 203 añade que la confianza depende de la cantidad y calidad de las fuentes y de cuánto entiende el analista el tema, y pide explicar las causas de la incertidumbre (huecos, antigüedad de la información, dependencia de asunciones).',
    },
    {
      t: 'p',
      md: 'Hay un motivo psicológico para mantenerlas separadas. Richards Heuer, en *Psychology of Intelligence Analysis* (capítulo 5), sostiene que, una vez que un analista experto tiene la información mínima, **más información no suele mejorar la exactitud** de sus estimaciones, **pero sí aumenta su confianza**, a menudo hasta el exceso. Sentirse seguro y acertar no son lo mismo.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: reescribir una frase',
      md: 'Borrador: «Tenemos alta confianza en que el actor probablemente reutilizará el proveedor». Corrección: «Valoramos que es **probable** (55–80 %) que el actor reutilice el proveedor. Confianza **moderada**: el juicio se apoya en una sola fuente técnica y en la asunción de que su cuenta sigue activa». Ahora la probabilidad habla del hecho y la confianza habla de la base, cada una en su frase.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'Trampa clásica: tratar una confianza baja como si fuera una probabilidad baja. Un hecho puede ser **likely** con confianza **low** (pocas fuentes, muchas asunciones) o **unlikely** con confianza **high**. Acumular más datos del mismo tipo no basta para subir la confianza: lo que la sostiene es la base, es decir, fuentes más creíbles y diversas, menos asunciones clave y un argumento más sólido. El detalle de cómo escribirlo está en S5M2.',
    },
    {
      t: 'check',
      q: {
        q: 'An experienced analyst reads twenty more vendor reports on the same actor and now feels much surer of her estimate. According to Heuer, what has MOST likely happened?',
        choices: [
          'Her estimate is now far more accurate because the evidence base is larger',
          'Her confidence has grown more than the accuracy of her estimate',
          'Her estimate has become less accurate because of information overload',
          'Her confidence should now be rated high under the ICD 203 standards',
        ],
        answer: 1,
        explain:
          'Heuer argues that once an expert has the minimum information, more of it rarely improves accuracy but does raise confidence, often to overconfidence. Volume alone does not make a judgment more accurate or justify high confidence.',
      },
    },

    // 1.5 ------------------------------------------------------------------
    { t: 'h', text: 'Proceso, producto y profesión' },
    {
      t: 'p',
      md: 'Lee recoge la definición del diccionario militar del Departamento de Defensa de EE. UU., que usa la palabra *intelligence* en varios sentidos a la vez. Es el **producto** que resulta de trabajar y analizar la información disponible; es la **actividad** que lo genera (el *intelligence lifecycle*, lección S1M4); y son las **organizaciones** y profesionales que la practican. Cuando alguien dice «el informe de inteligencia», «hacemos inteligencia» o «trabaja en inteligencia» usa los tres sentidos.',
    },
    {
      t: 'p',
      md: 'Lo que **no** cabe en ninguno de los tres es un feed de indicadores que nadie ha analizado contra tus preguntas. Cuando una organización dice «compramos inteligencia», casi siempre compra *information* que su equipo aún tiene que analizar contra sus propios requirements.',
    },

    // 1.6 ------------------------------------------------------------------
    { t: 'h', text: 'Las disciplinas de colección (INTs)' },
    {
      t: 'p',
      md: 'La doctrina clasifica la colección por disciplinas, los **INTs**. El apéndice B de JP 2-0 (2013) enumera siete:',
    },
    {
      t: 'table',
      headers: ['Disciplina (JP 2-0, ap. B)', 'Qué abarca', 'Dónde aparece en CTI (criterio práctico del curso)'],
      rows: [
        ['**GEOINT** (Geospatial Intelligence)', 'Imágenes e información geoespacial; incluye **IMINT** (Imagery Intelligence)', 'Poco frecuente'],
        ['**HUMINT** (Human Intelligence)', 'Información obtenida de personas', 'Conversar con brokers o actores en foros, a menudo con una identidad ficticia (*persona*)'],
        ['**SIGINT** (Signals Intelligence)', 'Señales; se divide en **COMINT** (Communications Intelligence), **ELINT** (Electronic Intelligence) y **FISINT** (Foreign Instrumentation Signals Intelligence)', 'Propia de los estados; la telemetría de tu red no es SIGINT'],
        ['**MASINT** (Measurement and Signature Intelligence)', 'Medidas y firmas técnicas', 'Poco frecuente'],
        ['**OSINT** (Open-Source Intelligence)', 'Fuentes públicas', 'WHOIS, DNS pasivo, certificados, informes públicos, foros abiertos'],
        ['**TECHINT** (Technical Intelligence)', 'Explotación de material y equipos extranjeros y de información científica', 'El análisis de malware y herramientas es lo más parecido'],
        ['**CI** (counterintelligence)', 'Detectar y contrarrestar la inteligencia del adversario', 'Criterio del curso: la contrainteligencia de la propia organización (OPSEC) queda fuera de esta lección'],
      ],
    },
    {
      t: 'p',
      md: 'CTI no es un INT separado: **mezcla** telemetría técnica propia (malware, DNS, logs, flujos de red) con OSINT y, en ocasiones, HUMINT. La frontera que más se pregunta es la de los foros: **leer** un foro abierto sin interactuar con nadie es OSINT; en cuanto **hablas** con una persona (pedir una muestra a un broker, negociar un acceso) usando una identidad ficticia, haces HUMINT, con sus riesgos legales y de seguridad operativa.',
    },
    {
      t: 'check',
      q: {
        q: 'To learn what a seller offers, an analyst creates a fictitious persona and exchanges private messages with an access broker. Which collection discipline does this BEST represent?',
        choices: [
          'OSINT, because the forum where the seller advertises is open',
          'SIGINT, because the messages travel over a network channel',
          'HUMINT, because information is obtained by engaging a human source',
          'TECHINT, because the broker is selling technical access',
        ],
        answer: 2,
        explain:
          'Interacting with a person to obtain information is HUMINT, even if the forum is public. Passive reading of the open forum would be OSINT; SIGINT means intercepting signals, not talking to someone.',
      },
    },

    // 1.7 ------------------------------------------------------------------
    { t: 'h', text: 'La fuente más valiosa: tu propia red' },
    {
      t: 'p',
      md: 'Entre todas las fuentes, la más relevante suele ser la propia. Lee pone como ejemplo de *threat intelligence* los datos obtenidos de sistemas comprometidos de tu propia red: describen a adversarios que **ya han demostrado** que van a por ti, con las herramientas y la infraestructura que usaron contigo. Un feed comercial habla de miles de actores; tus incidentes hablan de los que te tocan. Las fuentes externas sirven después, para dar contexto y ampliar lo que tu red ya te dijo.',
    },
    {
      t: 'p',
      md: 'Lee también matiza dónde cae ese trabajo en la Sliding Scale: la inteligencia que sale de los datos de respuesta a incidentes propios está **más cerca de Active Defense**, mientras que una operación de inteligencia en la red del adversario estaría más cerca de Offense. Qué guarda cada fuente interna (flujos, proxy, DNS, logs de host, EDR), cuánto tiempo y qué pregunta responde es el tema de la lección S1M6.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'Si una pregunta pide la fuente con la que **empezar** un equipo CTI nuevo, la respuesta es la telemetría e incidentes propios, no los feeds premium ni los informes gubernamentales: la relevancia gana al volumen.',
    },

    // Resumen ---------------------------------------------------------------
    { t: 'h', text: 'Lo esencial' },
    {
      t: 'list',
      items: [
        '**Intelligence** = información analizada para la decisión de alguien. Según JP 2-0, anticipa y aclara la diferencia entre cursos de acción; tiene naturaleza estimativa.',
        '**Data → information → intelligence**: collection da data; processing and exploitation da information; analysis and production da intelligence. Filtrar un feed sigue siendo information.',
        'Las herramientas no crean inteligencia; la crean los analistas (Lee).',
        '**Kent**: hecho (conocido), juicio (cognoscible, por indicios), estimación (aún incognoscible). Los tipos 2 y 3 llevan calificador.',
        '**ICD 203**: separar información de base, asunciones y juicios; escala de probabilidad de 7 tramos sin mezclar filas; no poner confianza y probabilidad en la misma frase.',
        '**Confianza** (Low/Moderate/High) = asunciones clave + credibilidad y diversidad de fuentes + solidez del argumento. Más datos suben la confianza más que la exactitud (Heuer).',
        'Inteligencia = producto, actividad y organizaciones.',
        'INTs de JP 2-0: GEOINT, HUMINT, SIGINT, MASINT, OSINT, TECHINT y CI. Foro leído = OSINT; foro con conversación = HUMINT.',
        'La mejor fuente de partida es tu propia red.',
      ],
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
      id: 's1m1q2',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'A SIEM dashboard at Meridian shows: "4,212 failed logons from 18 source IPs in the last hour." With no further analysis attached, this is BEST classified as:',
      choices: ['Intelligence', 'Information', 'An assessment', 'Raw data'],
      choiceExplanations: [
        'Intelligence would explain what the pattern means for a decision. A count alone leaves that question open.',
        'The dashboard has grouped events into a count. Review the step from individual observations to information.',
        'An assessment would make a judgment about the pattern. The dashboard gives no judgment about cause or significance.',
        'One login event would be raw data. The total by source is already processed. Review aggregation.',
      ],
      answer: 1,
      explain:
        'Correlated facts answering a factual question ("how many, from where") are information. There is no analytic judgment or decision support yet, so it is neither intelligence nor an assessment. Raw data would be the individual logon events before the SIEM counted and grouped them.',
    },
    {
      id: 's1m1q3',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-1'],
      prompt:
        'The CISO needs an answer by tomorrow about the phishing actor\'s likely next move. Evidence is incomplete. Following Sherman Kent\'s approach, what should the analyst do?',
      choices: [
        'Wait until enough corroborating evidence exists to state a certain conclusion',
        'Escalate the question to a senior analyst to decide',
        'Deliver a calibrated judgment and state the uncertainty explicitly',
        'Report only the verified facts and leave any judgment to the decision maker',
      ],
      choiceExplanations: [
        "Waiting for certainty misses the decision window. Set a deadline for reassessment.",
        "Escalation can obtain help but does not tell the CISO what the evidence supports today.",
        "State the leading judgment, its confidence and what would change it. That makes uncertainty usable.",
        "Verified facts are the basis for the forecast. Leaving the inference to the reader omits the requested assessment.",
      ],
      answer: 2,
      explain:
        'Analysis exists because evidence is never complete; Kent\'s second and third kinds of statements are judgments and estimates with qualifiers. Waiting for certainty or reporting only facts fails the decision maker.',
    },
    {
      id: 's1m1q4',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'Passively reading openly accessible underground forums where access brokers advertise stolen credentials, without interacting with anyone, is closest to which collection discipline?',
      choices: [
        'HUMINT (Human Intelligence)',
        'MASINT (Measurement and Signature Intelligence)',
        'SIGINT (Signals Intelligence)',
        'OSINT (Open-Source Intelligence)',
      ],
      answer: 3,
      explain:
        'Passive collection of openly accessible content is OSINT. It would move toward HUMINT only if the analyst engaged human sources, for example talking to brokers through a persona. MASINT and SIGINT involve technical signatures and intercepted signals.',
    },
    {
      id: 's1m1q5',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-5'],
      prompt: '"Intelligence" can correctly refer to all of the following EXCEPT:',
      choices: [
        'The process used to plan, collect, analyze and produce assessments',
        'The final analytic product delivered to a consumer for a decision',
        'The organizations and practitioners who carry out this kind of work',
        'Any feed of technical indicators, whether or not anyone analyzed it',
      ],
      choiceExplanations: [
        "Planning and analysis describe intelligence as an activity.",
        "A delivered assessment is intelligence in the product sense.",
        "The term can designate the community that performs the work.",
        "A feed may contain observations without analysis. Ask which decision the data informs before calling it intelligence.",
      ],
      answer: 3,
      explain:
        'Intelligence is product, activity and the organizations that do it. A raw indicator feed nobody analyzed against your requirements is data or information.',
    },
    {
      choiceExplanations: [
        "A global subscription offers breadth but may answer few local questions. Establish the organization's needs before paying for more coverage.",
        "Local incidents reveal which events have actually affected the organization. Start with that context and identify gaps external sources could fill.",
        "Restricted reporting may carry important context. Its classification says nothing about whether it addresses this team's first decisions.",
        "Online attention reflects what people discuss. Compare it with local exposure before treating a trend as a priority.",
      ],
      id: 's1m1q6',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-5'],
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
    {
      choiceExplanations: [
        "The test is whether a decision maker can anticipate developments or compare possible actions. A short judgment can meet that test.",
        "Exclusivity affects access. Public information can also support a useful judgment after analysis.",
        "Tagging and retrieval organize material. A searchable archive can still leave the original question unanswered.",
        "A machine-readable action is one possible use. Strategic intelligence can guide a budget without producing any blocking rule.",
      ],
      id: 's1m1q7',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-5'],
      prompt:
        'According to JP 2-0, which feature MOST distinguishes intelligence from information?',
      choices: [
        'It helps anticipate events and clarifies differences between courses of action',
        'It comes from classified or paid sources that competitors cannot access',
        'It is stored in a platform where it can be tagged, scored and searched',
        'It contains indicators that can be blocked automatically at the network perimeter',
      ],
      answer: 0,
      explain:
        'JP 2-0 singles out anticipation and clarifying the differences between courses of action, plus intelligence\'s estimative nature. Source secrecy, storage or blockable indicators describe where data lives or comes from, not what analysis adds.',
    },
    {
      choiceExplanations: [
        "Receiving the bundle would be collection. The verbs describe what happens after receipt.",
        "Correlation sounds analytical. Here it prepares records for interpretation without yet drawing a conclusion about their significance.",
        "Delivery to a consumer would be dissemination. Internal data being used as input does not establish that a product has been delivered.",
        "Decoding and removing duplicates transform received material into usable information. Look for an explicit judgment before choosing production.",
      ],
      id: 's1m1q8',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'Meridian\'s platform parses the ISAC\'s bundle, decodes it, removes duplicates and correlates the indicators with internal DNS logs. In the JP 2-0 model, this work is BEST described as:',
      choices: [
        'Collection, because the indicators were obtained from an outside partner',
        'Analysis and production, because the indicators were correlated with internal logs',
        'Dissemination, because the result is shared inside the organization',
        'Processing and exploitation, turning collected data into usable information',
      ],
      answer: 3,
      explain:
        'Converting, decoding and correlating collected data into usable form is processing and exploitation, and its output is information. Correlation alone is not analysis: no analyst has yet judged what it means for a decision.',
    },
    {
      choiceExplanations: [
        "A dated statement about past activity is presented as an observation. A reviewer should ask what source establishes it.",
        "Likely reuse is the conclusion being estimated. An assumption would be a condition on which that forecast rests.",
        "Continued account access is taken for granted. Say how the assessment would change if that premise proved false.",
        "A count over a time interval can be checked against records. It is presented as evidence supporting an assessment.",
      ],
      id: 's1m1q9',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-1'],
      prompt:
        'A draft report contains four sentences. Under ICD 203, which one is an assumption that should be stated explicitly?',
      choices: [
        '"The phishing panel was active on 141.98.6.10 on Tuesday."',
        '"We assess the actor will likely reuse this same hosting provider."',
        '"Our assessment presumes the actor still holds an account there."',
        '"Three workstations contacted the IP address since Monday."',
      ],
      answer: 2,
      explain:
        'ICD 203 defines an assumption as a supposition used to frame or support an argument; the presumption about the account is the linchpin of the judgment. The "we assess" sentence is the judgment itself, and the other two are underlying information.',
    },
    {
      choiceExplanations: [
        "Separate the estimated chance of reuse from the strength of the evidence supporting that estimate. Explain what drives confidence.",
        "Strong evidence can support a modest probability. Raising the probability just to match confidence changes the judgment.",
        "Likelihood indicates how probable the event seems. It cannot tell readers whether the estimate rests on thin reporting.",
        "One number conceals which dimension is being measured. Readers need to distinguish event probability from evidentiary support.",
      ],
      id: 's1m1q10',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-1'],
      prompt:
        'A reviewer flags this sentence: "We have high confidence that the actor will likely reuse this provider." What is the BEST correction under ICD 203?',
      choices: [
        'State the likelihood of the event and the confidence in separate sentences',
        'Replace "likely" with "almost certain" so that it matches the high confidence',
        'Remove the confidence level, since likelihood already shows uncertainty',
        'Replace both terms with a single numeric score from zero to one hundred',
      ],
      answer: 0,
      explain:
        'ICD 203 forbids combining a confidence level and a degree of likelihood in the same sentence; they measure different things. Changing the word to match the confidence repeats the confusion, and dropping confidence loses required information.',
    },
    {
      choiceExplanations: [
        "An unlikely outcome can be estimated with high confidence. Event frequency and quality of evidence answer different questions.",
        "A short deadline may limit research. It does not by itself establish that the available evidence is weak.",
        "One unsupported source and several untested premises give the estimate a fragile basis. Identify which premise most needs checking.",
        "An unwelcome finding can still be well supported. The consumer's preference is irrelevant to analytic confidence.",
      ],
      id: 's1m1q11',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-1'],
      prompt:
        'An analyst rates her judgment about the actor\'s next target as low confidence. Which situation would MOST likely justify that rating?',
      choices: [
        'The event she is assessing has only a 20 to 45 percent chance of ever occurring',
        'The decision maker needs the answer within hours rather than within weeks',
        'The judgment rests on several key assumptions and one uncorroborated source',
        'The decision maker has already said she dislikes the conclusion',
      ],
      answer: 2,
      explain:
        'JP 2-0 bases confidence on the number of key assumptions, the credibility and diversity of sources and the strength of the argument. A low probability is a different axis: an unlikely event can be judged with high confidence.',
    },
    {
      choiceExplanations: [
        "A shared probability scale gives readers a reference for each term. Present the scale where the audience can consult it.",
        "Confidence describes the analytical basis. Two people can agree on high confidence and still read a probability phrase differently.",
        "Reporting only past observations would evade the forecasting task. Decisions often require estimates about uncertain events.",
        "Internal agreement can improve consistency among authors. A reader outside that group still needs a shared definition.",
      ],
      id: 's1m1q12',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-1'],
      prompt:
        'After a briefing, the CISO reads "a serious possibility" as about 20% while the author meant about 65%. Which practice would BEST prevent this in future products?',
      choices: [
        'Using a standard scale of likelihood terms tied to numeric ranges',
        'Adding a high, moderate or low confidence rating next to each judgment',
        'Replacing estimative words with only verified facts from the logs',
        'Having every analyst on the team review and approve the wording',
      ],
      answer: 0,
      explain:
        'Kent\'s answer to the NIE 29-51 confusion was to tie estimative words to numeric ranges, the same idea behind the ICD 203 scale. Confidence describes the basis, not the odds; and Kent\'s own Board approved the wording while meaning 20/80 to 80/20.',
    },
  ],
};
