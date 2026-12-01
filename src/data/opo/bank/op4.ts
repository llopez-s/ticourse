import type { Question } from '../../../lib/types';

// Preguntas reservadas del simulacro para el bloque op4: nunca salen en el
// test de una lección. Ids ob-op4-NNN.
// Ocho por lección (op4m1…op4m5). Cada clave sale de las lecciones o del dosier
// docs/superpowers/sources/2026-11-27-op4-fuentes.md. Claves repartidas 10/10/10/10.
const D = 'Balanceo y alta disponibilidad' as const;

export const OP4_BANK: Question[] = [
  // ── op4m1 · Alta disponibilidad: conceptos y cálculo ─────────────────────
  {
    id: 'ob-op4-001',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Un contrato de servicio fija una disponibilidad mensual del 99,5 %, contando un mes de 30 días. ¿Cuánto tiempo de parada admite en ese mes?',
    choices: ['3 h 36 min', '43 h 48 min', '21 min 36 s', '7 h 12 min'],
    answer: 0,
    explain:
      'La parada permitida es (1 − 0,995) × 43 200 min = 216 min, es decir, 3 h 36 min. Las 43 h 48 min son la parada de un 99,5 % al año (365 días), que es la confusión más tentadora. 21 min 36 s corresponden a un 99,95 % mensual y 7 h 12 min, a un 99 % mensual.',
  },
  {
    id: 'ob-op4-002',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Un equipo tiene un MTBF de 1998 horas y un MTTR, entendido como tiempo medio hasta recuperar el servicio, de 2 horas. Con un repuesto en el armario el MTTR baja a 1 hora y el MTBF no cambia. Con la fórmula MTBF / (MTBF + MTTR), ¿qué disponibilidad estimada queda?',
    choices: [
      'Sigue en el 99,9 %',
      'Sube a cerca del 99,95 %',
      'Sube a cerca del 99,99 %',
      'Baja a cerca del 99,8 %',
    ],
    answer: 1,
    explain:
      'Antes: 1998 / 2000 = 0,999. Después: 1998 / 1999 ≈ 0,9995, cerca del 99,95 %. Pensar que no cambia porque el equipo se rompe igual de a menudo es el error típico: acortar la recuperación es la segunda palanca de la disponibilidad. Con MTTR de 1 h, el 99,99 % exigiría un MTBF de unas 10 000 h, unas cinco veces 1998.',
  },
  {
    id: 'ob-op4-003',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Un servicio depende de una línea al 99,9 % y, detrás, de dos servidores redundantes al 99 % cada uno; basta con que quede un servidor vivo. Suponiendo fallos independientes, ¿qué disponibilidad tiene el conjunto?',
    choices: ['99,9 %', '≈ 98,90 %', '≈ 99,89 %', '99,99 %'],
    answer: 2,
    explain:
      'Los servidores en paralelo dan 1 − 0,01 × 0,01 = 0,9999; en serie con la línea, 0,999 × 0,9999 = 0,9989001, unos 99,89 %. El 98,90 % sale de multiplicar la línea por un solo servidor, como si no hubiera redundancia. Quedarse en el 99,9 % de la línea olvida que la serie siempre baja el total.',
  },
  {
    id: 'ob-op4-004',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre el cálculo de la disponibilidad de un servicio, señale la respuesta INCORRECTA.',
    choices: [
      'En serie, el conjunto nunca supera a su pieza más débil',
      'En paralelo se multiplican las indisponibilidades, no las disponibilidades',
      'Cada nueve de más divide entre diez la parada permitida en el periodo',
      'El cálculo en paralelo vale igual aunque las piezas compartan sala y línea',
    ],
    answer: 3,
    explain:
      'Es falso que el cálculo en paralelo valga igual con sala y línea compartidas: supone que las piezas fallan de forma independiente, y compartir sala, alimentación o línea rompe esa hipótesis, así que la cifra real es menor. Las otras tres afirmaciones son correctas: la serie multiplica disponibilidades y baja, el paralelo multiplica indisponibilidades y cada nueve divide la parada entre diez.',
  },
  {
    id: 'ob-op4-005',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre las formas de montar la redundancia, señale la respuesta INCORRECTA.',
    choices: [
      'N+1 es tener los equipos que necesita la carga más uno de reserva',
      '2N es tener los equipos que necesita la carga más dos de reserva',
      'En activo-activo todos los nodos trabajan a la vez y se reparten la carga',
      'La vuelta al nodo original puede hacerse de forma automática o manual',
    ],
    answer: 1,
    explain:
      'Es falsa la definición de 2N: significa duplicarlo todo, dos conjuntos completos capaces cada uno de llevar la carga entera, no «más dos». Si hacen falta tres equipos, N+1 son cuatro y 2N son seis. El activo-activo reparte la carga entre todos los nodos, y la vuelta (failback) admite las dos formas.',
  },
  {
    id: 'ob-op4-006',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'En VRRP, con el intervalo de anuncio por defecto (100 centisegundos), Skew_Time = ((256 − prioridad) × intervalo) / 256 y Active_Down_Interval = 3 × intervalo + Skew_Time. ¿Cuánto vale Active_Down_Interval para un encaminador de respaldo de prioridad 200?',
    choices: ['≈ 3,22 s', '≈ 3,61 s', '≈ 3,01 s', '3,00 s'],
    answer: 0,
    explain:
      'Skew_Time = (56 × 100) / 256 = 21,875 cs; Active_Down_Interval = 300 + 21,875 = 321,875 cs, unos 3,22 s. Los 3,61 s son el resultado con la prioridad por defecto, 100, que es la cifra que más se recuerda. Los 3,01 s corresponden a la prioridad 254: a más prioridad, menos sesgo y antes se toma el relevo.',
  },
  {
    id: 'ob-op4-007',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'En una reunión, alguien afirma que el ENS obliga a la sede electrónica del Consorcio, de categoría MEDIA, a un porcentaje concreto de disponibilidad. ¿Qué afirmación es correcta?',
    choices: [
      'El ENS exige un 99,9 % anual a los sistemas de categoría MEDIA',
      'op.cont.4 fija en cuatro horas el plazo de los medios alternativos',
      'El ENS fija los nueves según el nivel de la dimensión de disponibilidad',
      'El ENS no fija nueves; op.cont.4 pide un tiempo máximo, pero sin cifra',
    ],
    answer: 3,
    explain:
      'El ENS no fija porcentajes de disponibilidad. Sus medidas op.cont.1 a op.cont.4 se aplican según el nivel de la dimensión de disponibilidad, y op.cont.4 pide fijar un tiempo máximo para que entren los medios alternativos sin dar ninguna cifra. Fijar los nueves según el nivel de la dimensión tienta porque mezcla algo cierto, que las medidas dependen de la dimensión D, con unos nueves que no existen.',
  },
  {
    id: 'ob-op4-008',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Un clúster de conmutación por error de cinco nodos, sin testigo y con quórum por mayoría de nodos, sufre una partición de red que lo deja en un grupo de tres nodos y otro de dos, que no se ven entre sí. ¿Qué ocurre, según la documentación de Microsoft sobre el quórum?',
    choices: [
      'Siguen los dos grupos, cada uno con su parte de los recursos del clúster',
      'Se detienen los dos grupos, porque ninguno conserva los cinco votos',
      'Sigue el grupo de tres, que reúne mayoría; el de dos se detiene',
      'Sigue el grupo que tenga el nodo propietario del recurso en ese momento',
    ],
    answer: 2,
    explain:
      'El clúster solo sigue en línea con más de la mitad de los votos: tres de cinco la tienen, dos no. Así, tras la partición solo un trozo funciona y se evita el cerebro dividido, que es lo que pasaría si siguieran los dos grupos. La mayoría no exige todos los votos, y quién tenga el recurso no cuenta.',
  },

  // ── op4m2 · Balanceo en capa 4 ───────────────────────────────────────────
  {
    id: 'ob-op4-009',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Un grupo reparte por turno ponderado entre tres miembros con pesos 3, 2 y 1, todos disponibles. Llegan 60 conexiones nuevas. ¿Cuántas recibe el miembro de peso 2?',
    choices: ['20', '30', '10', '40'],
    answer: 0,
    explain:
      'El reparto es proporcional al peso: el total es 3 + 2 + 1 = 6, así que al de peso 2 le tocan 2/6 de 60, es decir, 20. Las 30 son la parte del miembro de peso 3 y las 10, la del de peso 1. Un peso no es un número absoluto de conexiones: solo vale respecto a los demás.',
  },
  {
    id: 'ob-op4-010',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Un equipo reparte flujos entre N = 4 caminos de igual coste con el método de hash módulo N, y se retira uno de los caminos. ¿Qué fracción de los flujos cambia de camino?',
    choices: [
      'Una cuarta parte (1/N)',
      'Tres cuartas partes ((N−1)/N)',
      'Entre una cuarta parte y la mitad',
      'Todos los flujos, sin excepción',
    ],
    answer: 1,
    explain:
      'Con módulo N, al añadir o quitar un salto cambia de camino una fracción (N−1)/N de los flujos: con N = 4, tres de cada cuatro. Una cuarta parte es lo que mueve el hash de peso aleatorio más alto (HRW), que es la trampa, y entre un cuarto y la mitad es lo que mueve el método de umbral de hash.',
  },
  {
    id: 'ob-op4-011',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Sobre los algoritmos «no intrusivos» que enumera la RFC 2391 para repartir sesiones con LSNAT, señale la respuesta INCORRECTA.',
    choices: [
      'Round-Robin reparte las sesiones por turno, sin mirar la carga de cada servidor',
      'Least Weighted Load first aplica pesos por tipo de sesión y por servidor',
      'Least traffic first elige el servidor con menor tiempo medio de respuesta',
      'Least Load first envía la sesión nueva al servidor con menos sesiones',
    ],
    answer: 2,
    explain:
      'Es falsa la de Least traffic first: elige el servidor que mueve menos paquetes o bytes, no el que responde antes; el tiempo de respuesta no figura en la lista de la RFC. Las otras tres son correctas: turno sin mirar la carga, menos sesiones, y pesos por tipo de sesión y por servidor.',
  },
  {
    id: 'ob-op4-012',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Una organización reparte un servicio de descargas cuyas respuestas pesan muchísimo más que las peticiones, y quiere que las respuestas no pasen por el balanceador. ¿Qué modo de reenvío encaja y qué exige a los servidores?',
    choices: [
      'NAT de destino, con la puerta de enlace de los servidores apuntando al balanceador',
      'NAT de origen, para que las respuestas vuelvan al balanceador sin tocar la red',
      'Proxy completo con X-Forwarded-For, para que los servidores conozcan al cliente',
      'Retorno directo, con la VIP configurada en cada servidor, por ejemplo en una loopback',
    ],
    answer: 3,
    explain:
      'En el retorno directo el balanceador entrega el paquete sin cambiar el destino, la VIP, y el servidor contesta directamente al cliente desde ella, así que cada servidor debe aceptar paquetes dirigidos a la VIP. El NAT de destino tienta porque el servidor ve al cliente, pero obliga a que la vuelta pase por el balanceador; el NAT de origen y el proxy completo, también.',
  },
  {
    id: 'ob-op4-013',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Un balanceador trabaja solo en capa 4 y no termina TLS. Señale la respuesta INCORRECTA sobre lo que puede hacer.',
    choices: [
      'Mandar cada conexión nueva al miembro con menos conexiones activas',
      'Mandar a miembros distintos cada petición de una conexión reutilizada',
      'Mantener a un cliente en el mismo miembro con un hash de su IP de origen',
      'Elegir grupo por el SNI del ClientHello sin descifrar, si el producto lo admite',
    ],
    answer: 1,
    explain:
      'Es falso que reparta por separado cada petición de una conexión reutilizada: en capa 4 se decide una vez, al abrir la conexión, y todas las peticiones que viajen por ella van al mismo miembro; repartir petición a petición exige capa 7. Contar conexiones y hacer un hash de la IP de origen solo necesitan las cabeceras IP y TCP, y algunos productos leen el SNI sin descifrar.',
  },
  {
    id: 'ob-op4-014',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'En el reparto de carga por traducción de direcciones, ¿qué es la «virtual server address»?',
    choices: [
      'Una IP única que identifica a un servidor o a un grupo de servidores equivalentes',
      'La dirección real del miembro que está atendiendo la sesión en ese momento',
      'La dirección MAC compartida que anuncian los dos equipos de una pareja redundante',
      'La dirección pública que el operador asigna al encaminador de la organización',
    ],
    answer: 0,
    explain:
      'La RFC 2391 llama «virtual server address» a una IP única que identifica a un servidor o a un grupo de servidores equivalentes: es la VIP, que pertenece al servicio y no a una máquina. La dirección del miembro es justo lo que se esconde tras ella. La MAC compartida es cosa de VRRP, y la dirección pública del Consorcio no es la VIP.',
  },
  {
    id: 'ob-op4-015',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'En HAProxy (valor del fabricante), un grupo tiene dos servidores normales y uno marcado como reserva (backup). Cae uno de los normales y el otro sigue sano. ¿Qué tráfico nuevo recibe el servidor de reserva?',
    choices: [
      'La mitad del reparto nuevo, en sustitución exacta del servidor que ha caído',
      'Las conexiones persistentes que tenía asignadas el servidor que ha caído',
      'Un reparto proporcional a su peso, igual que cualquier miembro normal',
      'Ninguno: solo entra cuando no queda ningún servidor normal disponible',
    ],
    answer: 3,
    explain:
      'Un servidor de reserva solo recibe tráfico cuando no queda ningún miembro normal disponible, y aquí queda uno sano. Pensar que sustituye al caído es lo que tienta, pero la reserva no es un repuesto uno a uno: mientras quede un normal, este recibe todo el reparto. Tampoco hereda las conexiones persistentes del caído.',
  },
  {
    id: 'ob-op4-016',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      '¿Qué valor normativo tienen la RFC 2391 (LSNAT) y la RFC 3022 (NAT tradicional) para quien diseña un balanceo?',
    choices: [
      'Obligan a usar LSNAT en los balanceadores de capa 4',
      'Son BCP que fijan los algoritmos de reparto',
      'Son informativas: describen, no obligan',
      'Son estándares que fijan pesos y valores por defecto',
    ],
    answer: 2,
    explain:
      'Las dos son informativas: describen cómo se hace el reparto por NAT y el NAT tradicional, pero no fijan obligaciones ni valores. Pensar en un estándar es tentador porque son la base de casi todo el reparto en capa 4, pero el balanceo apenas está normalizado: algoritmos, pesos y valores por defecto los pone cada fabricante.',
  },

  // ── op4m3 · Capa 7 y persistencia ────────────────────────────────────────
  {
    id: 'ob-op4-017',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre la cabecera Forwarded y sus parámetros, señale la respuesta INCORRECTA.',
    choices: [
      'proto lleva la versión de TLS negociada con el cliente, por ejemplo TLSv1.3',
      'for identifica al cliente que inició la petición y, luego, a los proxies siguientes',
      'Es la cabecera estándar; X-Forwarded-For, en cambio, no es norma',
      'host conserva el valor original de Host, por si el proxy lo reescribe',
    ],
    answer: 0,
    explain:
      'Es falsa la de proto: lleva el protocolo que usó el cliente, típicamente http o https, y sirve cuando el proxy inverso ha descifrado; la versión de TLS no es uno de los parámetros. Las otras tres son correctas según la RFC 7239: Forwarded es la estándar y X-Forwarded-For no, for es el cliente (y los proxies siguientes) y host el Host original.',
  },
  {
    id: 'ob-op4-018',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Un proxy recibe «X-Forwarded-For: 192.0.2.43, 2001:db8:cafe::17» y quiere pasar la misma información en la cabecera estándar. ¿Qué valor es el correcto?',
    choices: [
      '`Forwarded: for=192.0.2.43, for=2001:db8:cafe::17`',
      '`Forwarded: for=192.0.2.43, for="[2001:db8:cafe::17]"`',
      '`Forwarded: for=192.0.2.43;for="[2001:db8:cafe::17]"`',
      '`Forwarded: by=192.0.2.43, by="[2001:db8:cafe::17]"`',
    ],
    answer: 1,
    explain:
      'La conversión antepone for= a cada elemento, separa los elementos con comas y pone la IPv6 entre corchetes y comillas. Sin corchetes ni comillas, la IPv6 no es un identificador válido en Forwarded. El punto y coma separa parámetros de un mismo elemento, no elementos distintos, y by identifica la interfaz del proxy, no al cliente.',
  },
  {
    id: 'ob-op4-019',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'ADC1, el balanceador activo del Consorcio, se avería y ADC2, con la misma configuración, toma la VIP. Sin configurar nada más, ¿qué tipo de persistencia es razonable esperar que siga funcionando?',
    choices: [
      'La de IP de origen guardada en una tabla, porque ADC2 la copia al tomar la VIP',
      'La de identificador de sesión TLS, porque los tickets de TLS 1.3 sobreviven al relevo',
      'La de cookie insertada: el dato va en el navegador y el valor, en la configuración',
      'Ninguna: cualquier persistencia se pierde cuando el balanceador activo cambia',
    ],
    answer: 2,
    explain:
      'Con la cookie insertada, el navegador trae el identificador del servidor y ADC2 sabe qué significa porque tiene la misma configuración; es una deducción razonable, no un comportamiento documentado. Una tabla de persistencia por IP vive en la memoria del balanceador y se pierde salvo que se sincronice entre los dos. El identificador de sesión depende de campos de TLS 1.2, obsoletos en TLS 1.3.',
  },
  {
    id: 'ob-op4-020',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre el protocolo PROXY, señale la respuesta INCORRECTA.',
    choices: [
      'No es una RFC: es una especificación publicada por HAProxy Technologies',
      'El receptor no debe adivinar si llega la cabecera; lo fija su configuración',
      'El receptor solo debe aceptarla de fuentes conocidas, para que nadie falsee su origen',
      'La versión 1 es binaria, con una firma fija, y la versión 2 es una línea de texto',
    ],
    answer: 3,
    explain:
      'Es falso que la v1 sea binaria y la v2 de texto, porque invierte las versiones: la v1 es una línea de texto US-ASCII de como máximo 107 caracteres y la v2 es binaria, con una firma fija de 12 bytes. Las otras tres son correctas: es una especificación de un fabricante, el receptor no autodetecta la cabecera y solo la acepta de fuentes conocidas.',
  },
  {
    id: 'ob-op4-021',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'La cookie de persistencia que el ADC inserta para la sede electrónica solo debe viajar por HTTPS, y ningún script del navegador la necesita. ¿Qué atributos de la RFC 6265 le corresponden?',
    choices: [
      'Domain y HttpOnly',
      'Secure y HttpOnly',
      'Path y Secure',
      'Expires y Max-Age',
    ],
    answer: 1,
    explain:
      'Secure limita la cookie a canales seguros y HttpOnly la deja fuera del alcance de los scripts: justo las dos condiciones del enunciado, como hace el Consorcio. Path y Secure tienta porque acierta a medias, pero Path solo limita por ruta. Expires y Max-Age fijan la caducidad, no por dónde viaja ni quién la lee.',
  },
  {
    id: 'ob-op4-022',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre los atributos de las cookies en la RFC 6265, señale la afirmación FALSA.',
    choices: [
      'SameSite, que limita su envío entre sitios, es uno de los atributos que define',
      'Sin Expires ni Max-Age, la cookie caduca al terminar la sesión del agente',
      'Secure limita su envío a canales seguros, normalmente HTTPS',
      'HttpOnly impide entregarla a interfaces no HTTP, como los scripts',
    ],
    answer: 0,
    explain:
      'Es falsa la de SameSite: aparece en documentación de fabricantes y en el borrador 6265bis, pero no en la RFC 6265. Las otras tres sí son de la 6265: sin caducidad la cookie es de sesión, Secure solo viaja por canal seguro y HttpOnly queda fuera del alcance de los scripts.',
  },
  {
    id: 'ob-op4-023',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Un ciudadano empieza un trámite en la sede electrónica del Consorcio desde la wifi de su casa y, a mitad, su móvil pasa a datos y cambia de dirección IP pública. La sesión vive en la memoria del servidor que lo atiende. ¿Qué pasa con la persistencia por cookie del ADC y qué habría pasado con persistencia por IP de origen?',
    choices: [
      'Con las dos sigue en su servidor, porque el ADC recuerda su sesión TLS',
      'Con cookie cambia de servidor, porque la cookie va atada a su IP de origen',
      'Con las dos cambia de servidor, porque se abre una conexión TCP nueva',
      'Con cookie sigue en su servidor; por IP de origen podría ir al otro',
    ],
    answer: 3,
    explain:
      'La cookie insertada viaja en el navegador y no depende de la dirección, así que el ADC lo devuelve al mismo servidor. Con persistencia por IP, la dirección nueva puede llevarlo al otro servidor, que no tiene su sesión. Que se abra una conexión TCP nueva tienta, pero la cookie se lee en cada petición, sea cual sea la conexión.',
  },
  {
    id: 'ob-op4-024',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Un proxy inverso termina TLS y elige el grupo de servidores solo por el SNI del primer saludo. Un navegador HTTP/2 reutiliza esa conexión para otro nombre que cubre el mismo certificado. ¿Qué código puede devolver el servidor que no quiera atender la petición que le llega así?',
    choices: [
      '502 Bad Gateway',
      '503 Service Unavailable',
      '421 Misdirected Request',
      '504 Gateway Timeout',
    ],
    answer: 2,
    explain:
      'HTTP/2 permite reutilizar una conexión para otro origen cubierto por el certificado; si el intermediario eligió grupo por el SNI, la petición puede acabar en el servidor equivocado, que responde 421. Por eso, con TLS terminado, se reparte por Host. El 503 tienta, pero indica sobrecarga o mantenimiento; 502 y 504 describen fallos del servidor de dentro.',
  },

  // ── op4m4 · Comprobaciones de salud ──────────────────────────────────────
  {
    id: 'ob-op4-025',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Un balanceador comprueba cada 10 s, saca a un miembro tras 3 fallos seguidos y lo devuelve tras 5 aciertos seguidos. Contando solo los intervalos, sin timeouts, ¿cuánto tarda como máximo en salir un miembro que cae justo después de una comprobación correcta, y cuánto en volver cuando se recupera?',
    choices: [
      'Unos 30 s en salir y unos 50 s en volver',
      'Unos 50 s en salir y unos 30 s en volver',
      'Unos 10 s en salir y unos 50 s en volver',
      'Unos 30 s en salir y unos 30 s en volver',
    ],
    answer: 0,
    explain:
      'Para salir cuenta el umbral de bajada: 3 × 10 s = 30 s. Para volver, el de subida: 5 × 10 s = 50 s. Dar 50 s para salir y 30 s para volver intercambia los umbrales, que es el error más frecuente. Salir al primer fallo, en 10 s, sería un umbral de bajada de 1, y es justo lo que el umbral de 3 evita.',
  },
  {
    id: 'ob-op4-026',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Sobre los códigos de estado que puede devolver un balanceador y sus cabeceras, señale la respuesta INCORRECTA.',
    choices: [
      '502: el intermediario recibió una respuesta no válida del servidor de dentro',
      'Retry-After, con un 503, solo admite una fecha HTTP y nunca un número de segundos',
      '504: el intermediario no recibió a tiempo la respuesta del servidor de dentro',
      '503: el servidor no puede atender ahora por sobrecarga o mantenimiento',
    ],
    answer: 1,
    explain:
      'Es falsa la de Retry-After: la RFC 9110 admite una fecha HTTP o un número de segundos; «Retry-After: 120» pide esperar dos minutos. Además, con un 503 es opcional (MAY). Las otras tres definiciones son correctas: 502, respuesta no válida; 503, sobrecarga temporal o mantenimiento; 504, sin respuesta a tiempo.',
  },
  {
    id: 'ob-op4-027',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'En el grupo sede del Consorcio, el ADC comprueba GET /salud esperando un 200. Supón que /salud comprueba de verdad la aplicación y la base de datos, y que SEDE1 y SEDE2 usan la misma base de datos. Esa base de datos cae. ¿Qué ocurre?',
    choices: [
      'Solo suspende el miembro que esté atendiendo más sesiones en ese momento',
      'Nada: /salud sigue dando 200, porque el servidor web sigue en marcha',
      'Los dos miembros quedan fuera del reparto a la vez y el grupo se queda sin miembros sanos',
      'El ADC pasa los dos miembros a drain para que terminen sus sesiones',
    ],
    answer: 2,
    explain:
      'Si el punto de salud comprueba algo común a todos los miembros, la caída de ese algo los suspende a todos a la vez y el grupo se vacía; lo que pase entonces depende del balanceador. Seguir dando 200 sería lo propio de un /salud que no mira nada, no de este. Y drain es un estado que pone el administrador, no la comprobación.',
  },
  {
    id: 'ob-op4-028',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      '¿Qué puerto UDP de destino llevan los paquetes de control de BFD sobre IPv4 e IPv6 a un solo salto?',
    choices: ['3785', '1985', '5880', '3784'],
    answer: 3,
    explain:
      'Los paquetes de control de BFD a un salto van al puerto UDP 3784 (RFC 5881). El 3785 es el de la función de eco, la confusión más fácil. El 1985 es el puerto de HSRP y 5880 es el número de la RFC que define BFD, no un puerto.',
  },
  {
    id: 'ob-op4-029',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'En una sesión BFD en modo asíncrono, el vecino anuncia un Detect Mult de 3 y el intervalo de transmisión acordado de ese vecino es de 300 ms. ¿Cuál es el tiempo de detección?',
    choices: ['300 ms', '900 ms', '100 ms', '3 s'],
    answer: 1,
    explain:
      'En modo asíncrono, el tiempo de detección es el Detect Mult recibido por el intervalo de transmisión acordado del otro extremo: 3 × 300 ms = 900 ms. Quedarse en 300 ms es tomar un solo paquete perdido como caída, y 100 ms sale de dividir en lugar de multiplicar.',
  },
  {
    id: 'ob-op4-030',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre las comprobaciones de salud activas y pasivas, señale la respuesta INCORRECTA.',
    choices: [
      'La pasiva detecta a un miembro roto antes de que le llegue ningún usuario',
      'La activa la genera el propio balanceador, haya clientes o no los haya',
      'La pasiva observa el tráfico real y no carga a los servidores con pruebas',
      'Con la pasiva, algún usuario se lleva el error que delata al miembro roto',
    ],
    answer: 0,
    explain:
      'Es falso que la pasiva detecte al miembro roto antes de que le llegue ningún usuario: eso es lo propio de la activa, que pregunta a cada miembro aunque no haya clientes. La pasiva detecta el fallo precisamente porque le ha llegado tráfico real, así que algún usuario recibe el error; a cambio ve lo mismo que los clientes y no añade peticiones de prueba.',
  },
  {
    id: 'ob-op4-031',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre los niveles de las comprobaciones de salud, señale la respuesta INCORRECTA.',
    choices: [
      'Una comprobación ICMP solo demuestra que el equipo está encendido y alcanzable',
      'Una comprobación TCP demuestra que hay un proceso aceptando conexiones en el puerto',
      'Una comprobación HTTP puede exigir un código concreto o un texto en el cuerpo',
      'Una comprobación HTTP detecta la caída de cualquier dependencia, aunque la URL no la use',
    ],
    answer: 3,
    explain:
      'Es falso que una comprobación HTTP detecte cualquier dependencia: en capa 7 solo se ve lo que toca la petición que hace; si la URL no usa la base de datos, su caída pasa inadvertida. Las otras son correctas: ICMP solo prueba que el equipo responde, TCP que hay un proceso escuchando y HTTP permite exigir código o contenido.',
  },
  {
    id: 'ob-op4-032',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Un miembro sobrecargado contesta unas veces a tiempo y otras no; entra y sale del grupo una y otra vez, y cada vez que vuelve recibe de golpe su parte de la carga y cae de nuevo. ¿Qué medida ataca mejor el problema?',
    choices: [
      'Bajar el intervalo de comprobación para detectar antes cada caída',
      'Sacar al miembro al primer fallo para no mandarle más usuarios',
      'Subir el umbral de vuelta y devolverle la carga poco a poco',
      'Cambiar la comprobación a ICMP, que no depende de la carga',
    ],
    answer: 2,
    explain:
      'Es flapping: un umbral de subida más alto exige más tiempo bueno antes de volver, y un arranque lento sube el peso de forma gradual en lugar de darle toda su parte en el primer segundo. Comprobar más a menudo o sacarlo al primer fallo lo haría entrar y salir aún más; ICMP dejaría de ver el problema.',
  },

  // ── op4m5 · Descarga de TLS y publicación ────────────────────────────────
  {
    id: 'ob-op4-033',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre los modos de tratar el TLS en un balanceador, señale la respuesta INCORRECTA.',
    choices: [
      'En la terminación, la clave privada del certificado público debe estar en cada servidor',
      'En la terminación, el tramo entre el balanceador y el servidor va en HTTP sin cifrar',
      'En el recifrado, el balanceador ve la petición en claro entre las dos sesiones TLS',
      'En el paso directo, cada servidor del grupo guarda la clave privada del certificado',
    ],
    answer: 0,
    explain:
      'Es falso que en la terminación la clave deba estar en cada servidor: quien presenta el certificado al cliente es el balanceador, así que la clave está en él y los servidores solo hablan HTTP. Las claves en cada servidor son lo propio del paso directo. También son ciertas las otras dos: tramo interno en claro con descarga y petición visible en el balanceador con recifrado.',
  },
  {
    id: 'ob-op4-034',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Un balanceador de otra organización reparte en paso directo y elige el grupo por el SNI que lee del ClientHello sin descifrarlo. Varios clientes empiezan a usar ECH, y el balanceador no es el servidor que da la cara (client-facing server). ¿Qué nombre ve ahora en el SNI de esas conexiones?',
    choices: [
      'El nombre real del sitio, porque el SNI siempre viaja en claro',
      'El public_name del servidor que da la cara, no el nombre real',
      'Ninguno: con ECH el ClientHello ya no lleva la extensión server_name',
      'La lista ALPN del cliente, que ECH coloca en lugar del nombre',
    ],
    answer: 1,
    explain:
      'Con ECH el cliente debería poner en el SNI del ClientHello exterior el public_name, el nombre del servidor que da la cara, y el nombre real va cifrado dentro. Un equipo que reparte por SNI sin descifrar ya no ve el nombre real. Pensar que desaparece server_name tienta, pero el ClientHello exterior sigue llevando server_name; y ECH protege la lista ALPN, no la expone.',
  },
  {
    id: 'ob-op4-035',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'En ECH, ¿cómo se llama la topología en la que un servidor que da la cara reenvía la conexión a otro servidor, que es quien termina el TLS?',
    choices: ['Shared Mode', 'Passthrough Mode', 'Split Mode', 'Bridge Mode'],
    answer: 2,
    explain:
      'En Split Mode el client-facing server reenvía la conexión a un backend server, que termina el TLS, de modo que el primero no ve el texto en claro. En Shared Mode, la otra topología que describe la RFC 9849, el mismo proveedor termina el TLS de todos los dominios. Passthrough y Bridge son nombres de producto para el TLS en un balanceador, no topologías de ECH.',
  },
  {
    id: 'ob-op4-036',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Un servidor TLS 1.3 se configura para exigir la extensión server_name, y un cliente se conecta sin enviarla. ¿Con qué alerta indica la RFC de TLS 1.3 que puede cerrar el servidor la conexión?',
    choices: [
      'unrecognized_name',
      'no_application_protocol',
      'illegal_parameter',
      'missing_extension',
    ],
    answer: 3,
    explain:
      'En TLS 1.3 toda implementación debe soportar server_name, y el servidor puede exigirlo y, si falta, cerrar con missing_extension. unrecognized_name tienta porque también es de SNI, pero es la alerta para un nombre que llega y no se reconoce, no para uno que no llega. no_application_protocol es la alerta de ALPN.',
  },
  {
    id: 'ob-op4-037',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Sobre el reparto entre sitios (DNS round robin, GSLB y anycast), señale la respuesta INCORRECTA.',
    choices: [
      'El anycast anuncia la misma dirección de servicio en varios sitios distintos',
      'El GSLB lo define la RFC 1794 como reparto global entre sitios por DNS',
      'El DNS round robin de BIND rotaba las direcciones sin mirar la carga',
      'El anycast encaja mejor con transacciones cortas, como DNS sobre UDP',
    ],
    answer: 1,
    explain:
      'Es falsa la del GSLB: es un término de producto sin RFC que lo defina. La RFC 1794 es informativa y trata el DNS round robin, que en BIND ordenaba las direcciones por turnos sin mirar la carga. El anycast (RFC 4786, BCP 126) publica una misma dirección en varios sitios y va bien con transacciones cortas.',
  },
  {
    id: 'ob-op4-038',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Con TLS 1.3, ¿con qué mecanismo se reanuda una sesión sin repetir el saludo completo?',
    choices: [
      'Con una clave precompartida (PSK)',
      'Con el identificador de sesión (session ID)',
      'Con un session ticket de los de TLS 1.2',
      'Con el SNI enviado en el primer saludo',
    ],
    answer: 0,
    explain:
      'La RFC 9846 §2.2 da por obsoletos en TLS 1.3 los session IDs y los session tickets de TLS 1.2: la reanudación se hace con una clave precompartida. Por eso una persistencia que lea el identificador de sesión en el saludo deja de servir. El SNI solo indica el nombre al que se conecta el cliente, no reanuda nada.',
  },
  {
    id: 'ob-op4-039',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: el Consorcio quiere publicar una tercera aplicación, `registro.arcedo.example`, servida por dos servidores nuevos del CPD. Sigue con una sola dirección pública, `203.0.113.10`, cuyo puerto 443 ya va a la VIP `10.20.72.70`. ¿Qué diseño encaja con la publicación actual?',
    choices: [
      'Reenviar el puerto 8443 de la dirección pública directamente a uno de los servidores',
      'Reenviar otra vez el 443 a los servidores nuevos, sin pasar por la pareja de ADC',
      'Crear en el ADC una segunda VIP para el registro y reenviarle también el 443 público',
      'Añadirla al ADC: certificado elegido por SNI y un grupo nuevo elegido por Host',
    ],
    answer: 3,
    explain:
      'El ADC es el único punto expuesto y distingue las aplicaciones por nombre: SNI para el certificado y Host para el grupo, igual que con www y sede. Abrir un puerto hacia un servidor rompe ese diseño y lo deja sin reparto. Y el 443 de la única dirección pública ya va a la VIP actual: no se puede reenviar también a otra.',
  },
  {
    id: 'ob-op4-040',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Señale la correspondencia INCORRECTA entre mecanismo y RFC.',
    choices: ['SNI: RFC 6066', 'ALPN: RFC 7301', 'ECH: RFC 9846', 'Client-Cert: RFC 9440'],
    answer: 2,
    explain:
      'Es falsa la de ECH: Encrypted Client Hello es la RFC 9849, de marzo de 2026; la 9846 es la especificación vigente de TLS 1.3, que deja obsoleta a la 8446. Las demás son correctas: SNI en la 6066, ALPN en la 7301 y la cabecera Client-Cert en la 9440, que además es informativa.',
  },
];
