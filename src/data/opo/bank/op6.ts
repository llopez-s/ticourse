import type { Question } from '../../../lib/types';

// Preguntas reservadas del simulacro para el bloque op6: nunca salen en el
// test de una lección. Ids ob-op6-NNN.
// Fuentes: lecciones op6m1–op6m7 y el dosier
// docs/superpowers/sources/2026-11-26-op6-fuentes.md (BOE y EUR-Lex). Nada
// depende de la fecha de consulta (estado de transposición de NIS2 excluido).
// Reparto: op6m1 6 · op6m2 6 · op6m3 6 · op6m4 6 · op6m5 6 · op6m6 5 · op6m7 5.
// Claves 10/10/10/10 en las posiciones 0–3; 12 «señale la incorrecta».
const D = 'ENS y normativa' as const;

export const OP6_BANK: Question[] = [
  // ── op6m1 · Marco, principios y roles ────────────────────────────────────
  {
    id: 'ob-op6-001',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      '¿Qué plazo dio el Real Decreto 311/2022 a los sistemas de información que ya existían para adecuarse a él?',
    choices: ['Doce meses', 'Dieciocho meses', 'Veinticuatro meses', 'Treinta y seis meses'],
    answer: 2,
    explain:
      'La disposición transitoria única concedió «veinticuatro meses» a los sistemas preexistentes para adecuarse al nuevo esquema. Doce meses tienta porque la categoría se reevalúa anualmente, pero esa es una regla del anexo I, no un plazo de adaptación. Dieciocho y treinta y seis meses no son plazos del real decreto.',
  },
  {
    id: 'ob-op6-002',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre el objeto y el ámbito del Real Decreto 311/2022, señale la afirmación FALSA.',
    choices: [
      'El ENS lo establece el artículo 156.2 de la Ley 40/2015, y el real decreto derogó el RD 3/2010',
      'A una entidad pública que presta servicios 5G se le aplica además el Real Decreto-ley 7/2022',
      'La exigencia de conformidad al contratista se extiende a su cadena de suministro si es necesario',
      'Si una EIPD pide medidas más exigentes que el ENS, prevalecen de todos modos las del anexo II',
    ],
    answer: 3,
    explain:
      'Es falsa la cuarta: el artículo 3 dice que, si el análisis de riesgos del artículo 24 del RGPD o la EIPD piden medidas más exigentes que el ENS, prevalecen esas. Las demás son ciertas: base legal en el artículo 156.2 de la Ley 40/2015 con derogación del RD 3/2010, Real Decreto-ley 7/2022 para el 5G (art. 2.4) y cadena de suministro según el análisis de riesgos (art. 2.3).',
  },
  {
    id: 'ob-op6-003',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: un municipio pequeño de la provincia no tiene medios para elaborar por sí solo su política de seguridad. ¿Qué prevé el Real Decreto 311/2022 para casos así?',
    choices: [
      'Que pueda apoyarse en una política común elaborada por la entidad comarcal o provincial',
      'Que quede exento de tener política mientras sus sistemas sean de categoría BÁSICA',
      'Que el pleno apruebe solo la Declaración de Aplicabilidad de cada uno de sus sistemas',
      'Que la sustituya por la certificación de su SGSI según la norma ISO/IEC 27001',
    ],
    answer: 0,
    explain:
      'El artículo 12.5 permite a los municipios apoyarse en una política común elaborada por la entidad «comarcal o provincial». No hay exención por categoría: el artículo 12.2 exige una política formalmente aprobada. La Declaración de Aplicabilidad es otro documento (art. 28.2), y una certificación ISO/IEC 27001, voluntaria, no sustituye a lo que exige el ENS.',
  },
  {
    id: 'ob-op6-004',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Cuando un servicio sujeto al ENS está externalizado, ¿qué debe designar la organización que lo presta, salvo causa justificada y documentada?',
    choices: [
      'Un responsable del sistema propio, que sustituye al de la entidad contratante',
      'Un POC, punto o persona de contacto, para la seguridad',
      'Un delegado de protección de datos dedicado en exclusiva a ese contrato',
      'Un comité de seguridad paritario con representantes de la entidad contratante',
    ],
    answer: 1,
    explain:
      'El artículo 13.5 exige, «salvo por causa justificada y documentada», que la organización que presta un servicio externalizado designe un POC («Punto o Persona de Contacto») para la seguridad. No sustituye a ninguno de los cuatro responsables del ENS, el DPD es una figura del RGPD que no nace de este artículo y el comité se describe en la política de la propia entidad.',
  },
  {
    id: 'ob-op6-005',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'La Unidad de Seguridad de la Información del Consorcio redacta un informe y necesita citar el artículo que desarrolla el requisito mínimo de la letra m) del artículo 12.6, incidentes de seguridad. ¿Cuál es?',
    choices: ['El artículo 24', 'El artículo 25', 'El artículo 26', 'El artículo 33'],
    answer: 1,
    explain:
      'Los quince requisitos del artículo 12.6 se desarrollan uno por artículo y en el mismo orden, del 13 al 27: la letra m) cae en el artículo 25, que manda tener procedimientos de gestión de incidentes. El 33 tienta porque regula la respuesta a incidentes y la notificación al CCN, pero está en el capítulo IV. El 24 es registro de la actividad y el 26, continuidad.',
  },
  {
    id: 'ob-op6-006',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Sobre los artículos que desarrollan los principios básicos del Real Decreto 311/2022, señale la afirmación FALSA.',
    choices: [
      'El artículo 6 excluye que la seguridad sea una actuación puntual o un tratamiento coyuntural',
      'El artículo 7 concibe la gestión de los riesgos como una actividad continua y actualizada',
      'El artículo 8 exige líneas de defensa con medidas de naturaleza organizativa, física y lógica',
      'El artículo 10 reúne en un solo precepto la vigilancia continua y la reevaluación periódica',
    ],
    answer: 2,
    explain:
      'Es falsa la tercera: las líneas de defensa, con medidas «de naturaleza organizativa, física y lógica», son el artículo 9; el 8 desarrolla la prevención, detección, respuesta y conservación. Las demás son ciertas: el 6 descarta la «actuación puntual o tratamiento coyuntural», el 7 habla de una «actividad continua y permanentemente actualizada» y el 10 junta dos principios.',
  },

  // ── op6m2 · Categorizar un sistema ───────────────────────────────────────
  {
    id: 'ob-op6-007',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Supuesto: el sistema de inscripciones del centro de formación de Valdecierzo trata los datos de contacto del alumnado (C MEDIO, I BAJO) y las actas de calificación (C BAJO, I MEDIO), y presta el servicio de inscripción en línea (D BAJO). ¿Qué niveles tiene el sistema y qué categoría le corresponde?',
    choices: [
      'C MEDIO, I MEDIO y D BAJO; categoría MEDIA',
      'C MEDIO, I BAJO y D BAJO; categoría MEDIA',
      'C BAJO, I BAJO y D BAJO; categoría BÁSICA',
      'C MEDIO, I MEDIO y D MEDIO; categoría MEDIA',
    ],
    answer: 0,
    explain:
      'En cada dimensión se toma el mayor nivel de las informaciones y servicios: C MEDIO por los datos del alumnado e I MEDIO por las actas. Con alguna dimensión en MEDIO y ninguna en ALTO, la categoría es MEDIA. La disponibilidad sigue en BAJO, porque la categoría no altera las dimensiones que no influyeron (anexo I, 4.2). Quedarse con el menor nivel es el error de la tercera opción.',
  },
  {
    id: 'ob-op6-008',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Según el anexo I, si un incidente supusiera la «anulación efectiva» de la capacidad de la organización para cumplir sus funciones, ¿a qué nivel se adscribiría la dimensión afectada?',
    choices: [
      'BAJO, por ser un perjuicio limitado',
      'MEDIO, por ser un perjuicio grave',
      'ALTO, por ser un perjuicio muy grave',
      'Ninguno, porque afecta a la categoría y no al nivel',
    ],
    answer: 2,
    explain:
      'El anexo I describe el nivel ALTO, «perjuicio muy grave», con rasgos como la «anulación efectiva» de la capacidad de la organización. En MEDIO la capacidad se reduce de forma «significativa» y en BAJO «de forma apreciable», pero las funciones siguen desempeñándose. Los niveles son de las dimensiones; la categoría del sistema se deduce después.',
  },
  {
    id: 'ob-op6-009',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre los criterios de valoración del anexo I, señale la afirmación INCORRECTA.',
    choices: [
      'El nivel BAJO corresponde a un perjuicio limitado sobre la organización',
      'Un incumplimiento formal subsanable de una norma encaja en el nivel BAJO',
      'Un daño significativo en los activos de la organización encaja en el nivel ALTO',
      'El impacto se valora sobre los objetivos, los activos y la conformidad legal',
    ],
    answer: 2,
    explain:
      'Es falsa la tercera: el «daño significativo» en los activos es un rasgo del nivel MEDIO; el ALTO exige un daño «muy grave, e incluso irreparable». Las demás son ciertas: BAJO es «perjuicio limitado», el incumplimiento formal «subsanable» es BAJO y el anexo I fundamenta la categoría en el impacto sobre objetivos, activos y conformidad con el ordenamiento jurídico.',
  },
  {
    id: 'ob-op6-010',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: la web informativa del Consorcio, de categoría BÁSICA, va a alojar un formulario de quejas cuya confidencialidad se valora en MEDIO. ¿Qué permite el anexo II para no tratar toda la web como un sistema de categoría MEDIA?',
    choices: [
      'Segregar ese subsistema y tratarlo aparte con el nivel que le corresponde',
      'Mantener la web en BÁSICA y declarar el formulario como medida compensatoria',
      'Pedir al CCN un perfil de cumplimiento específico solo para ese formulario',
      'Rebajar la confidencialidad a BAJO mientras rellenar el formulario sea opcional',
    ],
    answer: 0,
    explain:
      'El apartado 2.2 del anexo II permite segregar un subsistema que necesita otro nivel y tratarlo aparte, en lugar de subir todo el sistema. Una medida compensatoria sustituye una medida del anexo II (art. 28.3), no una categoría. Los perfiles del artículo 30 son para entidades o sectores concretos, y el nivel depende del perjuicio, no de que el formulario sea opcional.',
  },
  {
    id: 'ob-op6-011',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Según el artículo 40, la categoría de seguridad modula el equilibrio entre la importancia de la información y los servicios y el esfuerzo de seguridad requerido. ¿Bajo qué principio lo hace?',
    choices: [
      'El de mínimo privilegio',
      'El de mejora continua',
      'El de vigilancia continua',
      'El de proporcionalidad',
    ],
    answer: 3,
    explain:
      'El artículo 40 dice que la categoría «modulará el equilibrio» entre la importancia de la información y los servicios y el esfuerzo de seguridad, «bajo el principio de proporcionalidad», que el artículo 12.7 aplica también a los requisitos mínimos. El mínimo privilegio y la mejora continua son requisitos mínimos (arts. 20 y 27), y la vigilancia continua es un principio básico del artículo 10.',
  },
  {
    id: 'ob-op6-012',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'La categoría del sistema de nóminas del Consorcio se revisó hace dos meses. Dentro de poco empezará a tratar también los expedientes disciplinarios de la plantilla. ¿Qué procede según el anexo I?',
    choices: [
      'Esperar a la reevaluación anual, que toca dentro de diez meses',
      'Valorar la nueva información y revisar la categoría sin esperar al año',
      'Esperar a la próxima auditoría ordinaria, que se hace cada dos años',
      'Encargar una auditoría extraordinaria, que sustituye a la reevaluación',
    ],
    answer: 1,
    explain:
      'El anexo I manda reevaluar la categoría «anualmente, o siempre que se produzcan modificaciones significativas» en los criterios que la determinaron; una información nueva con otro perjuicio posible lo es, así que se valora y se revisa ya. Esperar al año tienta, pero el plazo anual no cubre los cambios. La auditoría (art. 31) comprueba la conformidad y no sustituye a la reevaluación.',
  },

  // ── op6m3 · Las medidas del anexo II ─────────────────────────────────────
  {
    id: 'ob-op6-013',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: '¿Qué grupo del marco operacional del anexo II reúne más medidas?',
    choices: [
      'op.exp, Explotación, con diez medidas',
      'op.acc, Control de acceso, con seis medidas',
      'op.pl, Planificación, con cinco medidas',
      'op.cont, Continuidad del servicio, con cuatro medidas',
    ],
    answer: 0,
    explain:
      'El marco operacional suma 33 medidas y su grupo mayor es op.exp, Explotación, con diez: del inventario de activos (op.exp.1) a la protección de claves criptográficas (op.exp.10). Le siguen op.acc con seis y op.pl con cinco; op.cont tiene cuatro. Control de acceso tienta porque es el grupo que más se cita, pero no el más numeroso.',
  },
  {
    id: 'ob-op6-014',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre las filas de la tabla del anexo II, señale la afirmación FALSA.',
    choices: [
      'mp.eq.2, Bloqueo de puesto de trabajo, se exige por la dimensión de autenticidad',
      'op.ext.3, Protección de la cadena de suministro, solo se exige en categoría ALTA',
      'op.pl.5, Componentes certificados, figura como «n.a.» en la categoría BÁSICA',
      'op.exp.5, Gestión de cambios, se exige ya desde la categoría BÁSICA',
    ],
    answer: 3,
    explain:
      'Es falsa la cuarta: op.exp.5, Gestión de cambios, va por categoría y figura como «n.a.» en BÁSICA; aplica en MEDIA y suma R1 en ALTA. Las demás son ciertas: mp.eq.2 se rige por la dimensión A y empieza en MEDIO, op.ext.3 solo aplica en ALTA y op.pl.5 empieza en MEDIA.',
  },
  {
    id: 'ob-op6-015',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'El sistema de nóminas del Consorcio, de categoría MEDIA, tiene la disponibilidad en BAJO. Si solo se tiene en cuenta este sistema, ¿qué dice el anexo II de mp.if.5 (incendios) y mp.if.6 (inundaciones)?',
    choices: [
      'Las dos aplican, porque el sistema es de categoría MEDIA',
      'mp.if.5 aplica y mp.if.6 figura como «n.a.» con D en BAJO',
      'Ninguna aplica, porque las dos se exigen desde D en MEDIO',
      'Las dos aplican con el refuerzo R1, porque van por categoría',
    ],
    answer: 1,
    explain:
      'Las dos medidas se exigen por la dimensión D, no por la categoría. mp.if.5, Protección frente a incendios, aplica en todos los niveles; mp.if.6, Protección frente a inundaciones, es «n.a.» en BAJO y aplica desde MEDIO. La primera opción tienta porque el sistema es MEDIA, pero la categoría no cambia el nivel de una dimensión que no influyó en ella.',
  },
  {
    id: 'ob-op6-016',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'En la medida mp.info.6, Copias de seguridad, ¿qué añade el refuerzo R2, que se exige con la disponibilidad en ALTO?',
    choices: [
      'Que se hagan pruebas periódicas de recuperación de las copias',
      'Que las copias se cifren con algoritmos autorizados por el CCN',
      'Que las copias se hagan, como mínimo, una vez al día',
      'Que al menos una copia se guarde en un lugar diferente',
    ],
    answer: 3,
    explain:
      'El R2 de mp.info.6 pide que al menos una copia esté «en lugar diferente», y se suma a R1, las pruebas de recuperación, cuando D es ALTO; por eso la primera opción tienta, pero es el otro refuerzo. La periodicidad y la retención las fija la normativa interna, no el anexo, y los algoritmos autorizados por el CCN son un refuerzo de mp.info.3, Firma electrónica.',
  },
  {
    id: 'ob-op6-017',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Supuesto: un sistema del Consorcio tiene la confidencialidad, la integridad, la trazabilidad y la autenticidad en MEDIO. ¿Qué pide para ese nivel la celda de op.acc.6, Mecanismo de autenticación (usuarios de la organización)?',
    choices: [
      'Uno de R1 a R4, y además R5, R8 y R9',
      'Uno de R1 a R4, y además R8 y R9, sin R5',
      'Uno de R2 a R4, y además R5, sin R8 ni R9',
      'Uno de R1 a R4, y además R5, R6, R7, R8 y R9',
    ],
    answer: 0,
    explain:
      'La celda de nivel MEDIO es «+ [R1 o R2 o R3 o R4] + R5 + R8 + R9»: un mecanismo del corchete, más R5 Registro, R8 doble factor desde zonas no controladas y R9 acceso remoto. Sin R5 es la celda de BAJO; con R6 y R7 es la de ALTO. «Uno de R2 a R4 más R5» es el patrón de op.acc.5, usuarios externos.',
  },
  {
    id: 'ob-op6-018',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt: 'Sobre las medidas compensatorias, adicionales y complementarias, señale la afirmación INCORRECTA.',
    choices: [
      'Las compensatorias sustituyen a una medida del anexo II y las aprueba el responsable de la seguridad',
      'Los refuerzos opcionales se aplican como medidas adicionales si el análisis de riesgos lo recomienda',
      'Las complementarias son las que el responsable de la seguridad añade a cualquier sistema del ENS',
      'Las medidas del anexo II son mínimos exigibles que el responsable de la seguridad puede ampliar',
    ],
    answer: 2,
    explain:
      'Es falsa la tercera: «medidas complementarias de seguridad» solo aparece en el artículo 2.2, para los sistemas que tratan información clasificada. Lo que el responsable de la seguridad añade a lo mínimo son medidas adicionales (art. 28.2), igual que los refuerzos opcionales del apartado 2.6.e. Las compensatorias sustituyen a una medida y las aprueba el responsable de la seguridad (art. 28.3).',
  },

  // ── op6m4 · Conformidad, auditoría e incidentes ──────────────────────────
  {
    id: 'ob-op6-019',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Según el glosario del anexo IV, ¿quién firma el Distintivo de Certificación de Conformidad, que se emite en formato PDF-A?',
    choices: [
      'La entidad responsable del sistema certificado',
      'La entidad de certificación',
      'El responsable de la seguridad de la entidad',
      'El Centro Criptológico Nacional (CCN)',
    ],
    answer: 1,
    explain:
      'El anexo IV define dos distintivos en formato PDF-A: el de Certificación de Conformidad, firmado por la entidad de certificación, y el de Declaración de Conformidad, firmado o sellado por la entidad responsable del sistema. La primera opción tienta porque corresponde al distintivo de la autoevaluación de los sistemas de categoría BÁSICA. Ninguno de los dos lo firma el CCN.',
  },
  {
    id: 'ob-op6-020',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre la Instrucción Técnica de Seguridad de Auditoría, señale la afirmación FALSA.',
    choices: [
      'Clasifica los hallazgos en No Conformidad Mayor, No Conformidad Menor y Observación',
      'Con no conformidades mayores en un sistema certificado, el certificado queda en suspenso',
      'Si esas no conformidades mayores no se cierran en tres meses, se revoca el certificado',
      'Tras un dictamen desfavorable, exige una auditoría extraordinaria en seis meses como máximo',
    ],
    answer: 2,
    explain:
      'Es falsa la tercera: el plazo para cerrar las no conformidades mayores de un sistema ya certificado es de «seis meses»; si no se cierran, el certificado se revoca y se retira el distintivo. Tres meses es la prórroga por fuerza mayor de la auditoría ordinaria (art. 31). Las demás son ciertas: tres tipos de hallazgo, certificado en suspenso y extraordinaria «en un plazo no superior a seis meses».',
  },
  {
    id: 'ob-op6-021',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'La web informativa del Consorcio es de categoría BÁSICA. Según el anexo III, ¿quién hace su autoevaluación y quién analiza el resultado?',
    choices: [
      'La hace la Unidad de Seguridad de la Información y la analiza la jefatura de Informática',
      'La hace una entidad de certificación y la analiza la Unidad de Seguridad de la Información',
      'La hace el personal que administra el sistema y la analiza el Comité de Seguridad',
      'La hace el personal que administra el sistema y la analiza la Unidad de Seguridad',
    ],
    answer: 3,
    explain:
      'El anexo III (2.1) dice que la BÁSICA no necesita auditoría: basta una autoevaluación documentada del personal que administra el sistema, o en quien se delegue, que analiza el responsable de la seguridad (en el Consorcio, la Unidad) y que eleva sus conclusiones al responsable del sistema. Invertir los papeles es la primera trampa; la entidad de certificación es propia de MEDIA y ALTA.',
  },
  {
    id: 'ob-op6-022',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Un incidente en el sistema de nóminas del Consorcio se clasifica con nivel MEDIO según la ITS de Notificación, pero ha expuesto datos personales de la plantilla y no es improbable que suponga un riesgo para las personas. ¿Qué es correcto?',
    choices: [
      'No es obligatorio notificarlo al CCN, pero sí a la AEPD, sea cual sea su nivel en el ENS',
      'No hay que notificarlo a nadie, porque el nivel MEDIO no alcanza el umbral de notificación',
      'Se notifica al CCN por la ventanilla única, y el CCN-CERT lo traslada después a la AEPD',
      'Solo hay que notificarlo a la AEPD si su nivel de impacto en el ENS llega al menos a ALTO',
    ],
    answer: 0,
    explain:
      'La ITS de Notificación solo hace obligatoria la notificación al CCN de los niveles ALTO, MUY ALTO y CRÍTICO. Pero si hay datos personales, la notificación a la autoridad de control se hace «con independencia del nivel de impacto» en el ENS, según el artículo 33 del RGPD; para el Consorcio, la AEPD. Las dos vías son independientes y ninguna sustituye a la otra.',
  },
  {
    id: 'ob-op6-023',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'El Consorcio debe notificar al CCN un incidente de nivel ALTO. ¿Qué herramienta señala la ITS de Notificación para hacerlo?',
    choices: [
      'INES, el Informe Nacional del Estado de la Seguridad',
      'El canal de notificación de brechas de la AEPD',
      'LUCIA, el Listado Unificado de Coordinación de Incidentes y Amenazas',
      'El registro electrónico del CCN, con un escrito firmado',
    ],
    answer: 2,
    explain:
      'La ITS de Notificación manda notificar con la herramienta LUCIA (Listado Unificado de Coordinación de Incidentes y Amenazas) y conservar las evidencias con su cadena de custodia. INES tienta porque también es una herramienta del CCN, pero sirve para comunicar el informe del estado de la seguridad. La AEPD recibe las violaciones de datos personales, no la notificación del ENS.',
  },
  {
    id: 'ob-op6-024',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre el Real Decreto-ley 12/2018 y el Real Decreto 43/2021, señale la afirmación INCORRECTA.',
    choices: [
      'El ESPDEF-CERT es el equipo de respuesta de referencia para el ámbito de Defensa',
      'Si la infractora es una administración pública, el RDL 12/2018 no le impone multa',
      'La Plataforma Nacional de Notificación está disponible todas las horas de todos los días',
      'En un incidente de nivel MUY ALTO, la notificación final se envía a los veinte días',
    ],
    answer: 3,
    explain:
      'Es falsa la cuarta: en la tabla del anexo del RD 43/2021, la notificación final de un MUY ALTO es a los 40 días, con intermedia a las 72 horas; los 20 días son del nivel CRÍTICO. Las demás son ciertas: ESPDEF-CERT para Defensa (art. 11 del RDL), resolución sin multa para las administraciones (art. 40) y plataforma disponible «todas las horas del día y todos los días del año».',
  },

  // ── op6m5 · Protección de datos en la administración ─────────────────────
  {
    id: 'ob-op6-025',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Según la LOPDGDD, ¿cuándo puede considerarse repetitivo el ejercicio del derecho de acceso?',
    choices: [
      'Si se ejerce más de una vez dentro de un plazo de seis meses',
      'Si se ejerce más de una vez dentro de un plazo de doce meses',
      'Si se ejerce más de dos veces dentro del mismo año natural',
      'Si se ejerce de nuevo antes de un mes desde la última respuesta',
    ],
    answer: 0,
    explain:
      'El artículo 13 de la LOPDGDD considera repetitivo el ejercicio del acceso en «más de una ocasión durante el plazo de seis meses». Doce meses tienta por la idea de una revisión anual, pero no es la cifra de la ley. Un mes es el plazo general del artículo 12 del RGPD para responder, no un criterio para calificar la solicitud.',
  },
  {
    id: 'ob-op6-026',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Un vecino se opone a que el Consorcio siga tratando sus datos en un expediente que tramita en ejercicio de una competencia atribuida por ley, con base en el artículo 6.1 e) del RGPD. ¿Qué es correcto?',
    choices: [
      'No puede oponerse, porque la oposición solo cabe frente al consentimiento',
      'Puede ejercer la oposición, que el artículo 21 admite frente a la letra e)',
      'No puede oponerse, porque la oposición solo cabe frente a la mercadotecnia',
      'Solo puede oponerse si antes presenta una reclamación previa ante el DPD',
    ],
    answer: 1,
    explain:
      'El artículo 21 del RGPD permite oponerse a los tratamientos basados en las letras e) o f) del artículo 6.1, además de a la mercadotecnia directa. No hay que confundirlo con la portabilidad, que sí exige consentimiento o contrato y por eso no suele proceder en una administración. La reclamación previa ante el DPD (art. 37 LOPDGDD) es una opción del interesado, no un requisito.',
  },
  {
    id: 'ob-op6-027',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre los plazos del RGPD y de la LOPDGDD, señale la afirmación FALSA.',
    choices: [
      'La autoridad responde a una consulta previa en ocho semanas, prorrogables seis',
      'El DPD resuelve la reclamación previa en dos meses, o en uno si la remite la autoridad',
      'La AEPD resuelve el procedimiento sancionador en seis meses desde el acuerdo de inicio',
      'La AEPD resuelve la reclamación por derechos no atendidos en un plazo de seis meses',
    ],
    answer: 2,
    explain:
      'Es falsa la tercera: según el artículo 64 de la LOPDGDD, el procedimiento sancionador se resuelve en «doce meses» desde el acuerdo de inicio; los «seis meses» son del procedimiento por derechos no atendidos. Las demás son ciertas: consulta previa en ocho semanas más seis (art. 36 del RGPD) y reclamación previa ante el DPD en dos meses, o en uno si la remite la autoridad (art. 37 LOPDGDD).',
  },
  {
    id: 'ob-op6-028',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'El Consorcio quiere encargar a una empresa privada el tratamiento de los datos de su plantilla mediante una norma reguladora, en lugar de un contrato. ¿Qué dice la LOPDGDD?',
    choices: [
      'Es válido si la norma recoge el contenido que exige el artículo 28.3 del RGPD',
      'Es válido si la empresa cuenta antes con la autorización escrita del DPD',
      'No hace falta norma ni contrato si la empresa ya aplica las medidas del ENS',
      'No cabe: esa vía es solo para organismos públicos y aquí hace falta contrato',
    ],
    answer: 3,
    explain:
      'El artículo 33.5 de la LOPDGDD permite atribuir el encargo mediante una norma reguladora con el contenido del 28.3 del RGPD, pero solo a órganos de la AGE, de una comunidad autónoma o de una entidad local, o a organismos vinculados o dependientes. Con una empresa privada, el encargo va por contrato. La primera opción tienta porque acierta el contenido, pero no el destinatario.',
  },
  {
    id: 'ob-op6-029',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'El Consorcio notifica a la AEPD una violación de la seguridad de datos personales, pero lo hace de forma tardía. ¿Cómo califica la LOPDGDD esa conducta, frente a no haberla notificado?',
    choices: [
      'Como grave; no notificarla sería muy grave',
      'Como leve; no notificarla sería grave',
      'Como leve; no notificarla también sería leve',
      'Como grave; no notificarla también sería grave',
    ],
    answer: 1,
    explain:
      'La notificación «incompleta, tardía o defectuosa» es una infracción leve (art. 74.m) y no notificar la violación a la autoridad es grave (art. 73.r). Al Consorcio, que está en el artículo 77.1.j, no se le multaría en ningún caso: la resolución declara la infracción y fija medidas. Las graves prescriben a los dos años y las leves, al año.',
  },
  {
    id: 'ob-op6-030',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Sobre el delegado de protección de datos de una autoridad u organismo público, señale la afirmación INCORRECTA.',
    choices: [
      'Varias autoridades u organismos públicos pueden designar un único DPD',
      'Puede formar parte de la plantilla o prestar sus servicios por contrato',
      'Sus datos de contacto son reservados y solo se comunican a la autoridad',
      'Rinde cuentas directamente al más alto nivel jerárquico del responsable',
    ],
    answer: 2,
    explain:
      'Es falsa la tercera: el artículo 37.7 del RGPD obliga a publicar los datos de contacto del DPD y, además, a comunicarlos a la autoridad de control. Las demás son ciertas: un DPD único para varias autoridades u organismos (art. 37.3), de plantilla o por contrato de servicios (art. 37.6) y rendición de cuentas «al más alto nivel jerárquico» (art. 38).',
  },

  // ── op6m6 · Gobierno de la seguridad ─────────────────────────────────────
  {
    id: 'ob-op6-031',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'La Unidad de Seguridad de la Información va a revisar la política de seguridad del Consorcio y quiere apoyarse en la guía de la serie 800 dedicada a ese documento. Por su título en el índice oficial, ¿cuál es?',
    choices: ['La CCN-STIC 801', 'La CCN-STIC 805', 'La CCN-STIC 808', 'La CCN-STIC 821'],
    answer: 1,
    explain:
      'La CCN-STIC 805 se titula «ENS. Política de Seguridad de la Información». La 801 tienta porque trata de responsabilidades y funciones, que la política recoge, pero su objeto son los roles. La 808 es la verificación del cumplimiento y la 821 se titula «Normas de Seguridad en el ENS», que corresponde a la normativa (org.2).',
  },
  {
    id: 'ob-op6-032',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Sobre las medidas del anexo II que sostienen el gobierno de la seguridad, señale la afirmación FALSA.',
    choices: [
      'op.pl.2 añade en ALTA, como refuerzo R2, un SGSI con actualización y aprobación periódica',
      'op.mon.2 mide con su refuerzo R2 la eficiencia del sistema en horas y presupuesto',
      'org.3, con su refuerzo R1, pide que la autoridad correspondiente valide los procedimientos',
      'Las cuatro medidas del marco organizativo solo se exigen a partir de la categoría MEDIA',
    ],
    answer: 3,
    explain:
      'Es falsa la cuarta: org.1 a org.4 aplican en las tres categorías, también en BÁSICA. Las demás son ciertas: op.pl.2 suma en ALTA el R2, un SGSI con actualización y aprobación periódica; el R2 de op.mon.2 mide la eficiencia «en términos de horas y presupuesto»; y el R1 de org.3 es la validación de los procedimientos por la autoridad correspondiente.',
  },
  {
    id: 'ob-op6-033',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'El Consorcio va a desmantelar un servidor antiguo del CPD que guardaba expedientes. ¿Exige el Real Decreto 311/2022 personal cualificado también en esa fase?',
    choices: [
      'No: la profesionalidad solo se exige en la explotación y el mantenimiento',
      'No: basta con que el desmantelamiento lo autorice el proceso de org.4',
      'Sí: el desmantelamiento es una de las fases del ciclo de vida que enumera',
      'Solo si el servidor pertenecía a un sistema de categoría ALTA',
    ],
    answer: 2,
    explain:
      'El artículo 16, profesionalidad, exige personal cualificado en todas las fases del ciclo de vida: planificación, diseño, adquisición, construcción, despliegue, explotación, mantenimiento, gestión de incidencias y desmantelamiento. Limitarlo a la explotación es el error que tienta. La categoría no cambia ese requisito, y org.4 regula autorizaciones para poner elementos en marcha, no la cualificación del personal.',
  },
  {
    id: 'ob-op6-034',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'En la auditoría de un sistema de categoría MEDIA, el auditor comprueba que existe un sistema de gestión de la seguridad de la información documentado. Según el anexo III, ¿qué documento se toma como base?',
    choices: [
      'La política de seguridad aprobada por el órgano competente',
      'El último informe del estado de la seguridad enviado por INES',
      'El certificado ISO/IEC 27001 de la entidad, si lo tiene',
      'La Declaración de Aplicabilidad del artículo 28',
    ],
    answer: 3,
    explain:
      'El anexo III (1.1.f) manda comprobar un sistema de gestión de la seguridad de la información «documentado y con un proceso regular de aprobación por la dirección», tomando como base la Declaración de Aplicabilidad. La política tienta porque es el documento de mayor rango, pero no es la base que cita el anexo. El ENS no menciona ninguna norma ISO, e INES sirve para el informe del estado.',
  },
  {
    id: 'ob-op6-035',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'La Unidad de Seguridad de la Información ha redactado la normativa de uso del correo y de los portátiles del Consorcio (org.2). ¿Quién debe aprobarla según el Real Decreto 311/2022?',
    choices: [
      'La dirección o el órgano superior correspondiente',
      'La propia Unidad, que también firma la Declaración de Aplicabilidad',
      'La jefatura del Servicio de Informática, como responsable del sistema',
      'El CCN, que valida la normativa de cada entidad pública',
    ],
    answer: 0,
    explain:
      'Según el artículo 15.2, las normas de seguridad las aprueba la dirección o el órgano superior correspondiente; en el Consorcio, su dirección. La Unidad tienta porque es la responsable de la seguridad y firma la Declaración de Aplicabilidad (art. 28.2), pero no aprueba la normativa. El CCN valida perfiles de cumplimiento específicos (art. 30), no normativas internas.',
  },

  // ── op6m7 · Firma e identificación electrónicas ──────────────────────────
  {
    id: 'ob-op6-036',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre el Reglamento eIDAS en su versión consolidada, señale la afirmación INCORRECTA.',
    choices: [
      'Clasifica los sistemas de identificación electrónica en los niveles bajo, sustancial y alto',
      'La cartera europea de identidad digital debe tener al menos el nivel sustancial',
      'Cada Estado miembro debe proporcionar al menos una cartera europea de identidad digital',
      'Los navegadores deben reconocer los certificados cualificados de autenticación de sitios web',
    ],
    answer: 1,
    explain:
      'Es falsa la segunda: el artículo 5 bis exige que la cartera europea de identidad digital tenga nivel de seguridad «alto», no sustancial. Las demás son ciertas: el artículo 8 fija los niveles bajo, sustancial y alto; cada Estado debe proporcionar «al menos una» cartera; y el artículo 45 obliga a los navegadores a reconocer los certificados cualificados de autenticación de sitios web.',
  },
  {
    id: 'ob-op6-037',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: '¿Qué norma derogó la Ley 6/2020, de servicios electrónicos de confianza?',
    choices: [
      'La Ley 59/2003, de firma electrónica',
      'La Ley 11/2007, de acceso electrónico de los ciudadanos a los servicios públicos',
      'La Ley Orgánica 15/1999, de protección de datos de carácter personal',
      'El Real Decreto 3/2010, que regulaba el anterior Esquema Nacional de Seguridad',
    ],
    answer: 0,
    explain:
      'La Ley 6/2020, en vigor desde el 13-11-2020, derogó la Ley 59/2003, de firma electrónica, y completa el Reglamento eIDAS sin repetirlo. Las otras normas también están derogadas, pero no por ella: el RD 3/2010 lo derogó el Real Decreto 311/2022, y la Ley 11/2007 y la Ley Orgánica 15/1999 fueron sustituidas por leyes posteriores de procedimiento y de protección de datos.',
  },
  {
    id: 'ob-op6-038',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Una vecina sin certificado electrónico ni clave concertada acude a la oficina de registro del Consorcio para presentar una solicitud por medios electrónicos. ¿Qué prevé la Ley 39/2015?',
    choices: [
      'Que un funcionario habilitado la identifique o firme por ella, con su consentimiento expreso',
      'Que presente la solicitud sin firma, porque no dispone de medios electrónicos propios',
      'Que el Consorcio firme la solicitud en su nombre con su sello electrónico de órgano',
      'Que espere a obtener un certificado cualificado, porque solicitar exige siempre firma',
    ],
    answer: 0,
    explain:
      'El artículo 12 de la Ley 39/2015 permite que un funcionario habilitado identifique o firme por el interesado que no tiene medios, con su consentimiento expreso, y prevé un registro de funcionarios habilitados. Presentar sin firma no cabe: formular solicitudes es uno de los actos que exigen firma (art. 11). El sello electrónico identifica a la administración, no al interesado.',
  },
  {
    id: 'ob-op6-039',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      '¿Qué formato de firma figura solo en el anexo I del Reglamento de Ejecución (UE) 2026/248 y es la novedad respecto de la derogada Decisión 2015/1506?',
    choices: ['XAdES', 'JAdES', 'PAdES', 'CAdES'],
    answer: 1,
    explain:
      'JAdES, con el perfil ETSI TS 119 182-1, solo está en el anexo I, que se aplica desde el 23-2-2027. XAdES, CAdES y PAdES aparecen en los dos anexos: en el I con perfiles EN y en el II con las especificaciones TS anteriores, que se siguen reconociendo para las firmas creadas antes del 23-2-2028.',
  },
  {
    id: 'ob-op6-040',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt: 'Sobre la identificación y la firma electrónicas ante la administración, señale la respuesta INCORRECTA.',
    choices: [
      'El DNI electrónico acredita la identidad de su titular y permite firmar',
      'Los certificados de empleado público serán cualificados, según el RD 203/2021',
      'Una copia en papel de un documento electrónico puede llevar un código de verificación',
      'Verificar un CSV en la sede tiene el coste que fije cada administración',
    ],
    answer: 3,
    explain:
      'Es falsa la cuarta: el artículo 21 del RD 203/2021 dice que la verificación del CSV en la sede es «directo y gratuito». Las demás son ciertas: el DNI electrónico acredita la identidad y permite firmar (disposición adicional tercera de la Ley 6/2020), los certificados de empleado público «serán cualificados» (art. 22 del RD 203/2021) y el artículo 27.3.c de la Ley 39/2015 prevé ese código.',
  },
];
