import type { Question } from '../../../lib/types';

// Preguntas reservadas del simulacro para el bloque op3: nunca salen en el
// test de una lección. Ids ob-op3-NNN.
// Reparto: op3m1 7 (001–007), op3m2 7 (008–014), op3m3 7 (015–021),
// op3m4 6 (022–027), op3m5 7 (028–034), op3m6 6 (035–040).
// Cada clave se apoya en las lecciones op3-m1…op3-m6 o en el dosier
// docs/superpowers/sources/2026-11-26-op3-fuentes.md.
export const OP3_BANK: Question[] = [
  // ── op3m1 · DNS: cómo funciona ────────────────────────────────────────────
  {
    id: 'ob-op3-001',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt:
      'Sobre la organización del espacio de nombres del DNS y la delegación de zonas. Señale la afirmación FALSA.',
    choices: [
      'Cada etiqueta tiene como máximo 63 octetos y un nombre completo no pasa de 255',
      'Los registros de pegamento forman parte de los datos autoritativos de la zona padre',
      'Una delegación que apunta a un servidor que no sirve la zona es una delegación coja',
      'La zona padre delega en la hija publicando un conjunto de registros NS de la hija',
    ],
    answer: 1,
    explain:
      'Lo falso es que el pegamento sea autoritativo: son direcciones que la zona padre añade solo para las remisiones, cuando el nombre del servidor cae por debajo del corte, y no forman parte de sus datos autoritativos. Los límites de 63 y 255 octetos, la definición de delegación coja y la delegación mediante NS en el padre son correctos.',
  },
  {
    id: 'ob-op3-002',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: '¿Cuál es el valor máximo que puede tomar el TTL de un registro de recurso?',
    choices: [
      '4 294 967 295 segundos (2^32 − 1)',
      '65 535 segundos (2^16 − 1)',
      '2 147 483 647 segundos (2^31 − 1)',
      '604 800 segundos (una semana)',
    ],
    answer: 2,
    explain:
      'La RFC 2181 (§8) define el TTL como un entero sin signo que va de 0 a 2^31 − 1, es decir, 2 147 483 647 segundos. El 2^32 − 1 tienta porque el campo ocupa 32 bits, pero la norma limita su valor a 31. Recuerda además que el TTL es un máximo de permanencia en caché, no un tiempo obligatorio.',
  },
  {
    id: 'ob-op3-003',
    domain: 'Servicios de red',
    cognitiveLevel: 'apply',
    prompt:
      'Desde Internet, un resolutor pregunta por el registro AAAA de `www.arcedo.example`, que solo tiene un registro A (el Consorcio no tiene prefijo IPv6). Con el SOA de la zona (TTL 3600 s, MINIMUM 900 s), ¿qué recibe y cuánto puede guardarlo en caché?',
    choices: [
      'RCODE 0 con la respuesta vacía y el SOA en autoridad; hasta 900 s',
      'RCODE 3 (NXDOMAIN) con el SOA en autoridad; hasta 900 s',
      'RCODE 0 con la respuesta vacía y el SOA en autoridad; hasta 3600 s',
      'RCODE 3 (NXDOMAIN) sin el SOA; la respuesta negativa no se guarda',
    ],
    answer: 0,
    explain:
      'El nombre existe pero no tiene datos de ese tipo: es un NODATA, con RCODE 0, sección de respuesta vacía y el SOA en autoridad. Su caché dura el menor entre MINIMUM y el TTL del SOA, 900 s. NXDOMAIN tienta, pero significa que el nombre no existe, y www sí existe. Los 3600 s olvidan que MINIMUM recorta el TTL.',
  },
  {
    id: 'ob-op3-004',
    domain: 'Servicios de red',
    cognitiveLevel: 'apply',
    prompt:
      'En otra organización, un servicio publica tres registros SRV: prioridad 10 y peso 60 hacia `srv-a`, prioridad 10 y peso 40 hacia `srv-b`, y prioridad 20 y peso 100 hacia `srv-c`. ¿Cómo elige el destino un cliente conforme?',
    choices: [
      'Prueba primero `srv-c`, porque tiene el peso más alto de los tres registros publicados',
      'Prueba primero `srv-c`, porque el número de prioridad más alto es el que se prefiere',
      'Elige entre `srv-a` y `srv-b`, con más probabilidad `srv-a`; `srv-c` queda de reserva',
      'Elige entre los tres registros al azar, con una probabilidad proporcional a su peso',
    ],
    answer: 2,
    explain:
      'El cliente debe intentar primero la prioridad más baja, 10, y entre los registros de igual prioridad el peso reparte la carga: más peso, más probabilidad, así que `srv-a` sale elegido más a menudo. `srv-c`, con prioridad 20, solo se usa si fallan los otros. El peso alto de `srv-c` tienta, pero el peso solo cuenta dentro de la misma prioridad.',
  },
  {
    id: 'ob-op3-005',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt:
      'La zona de un dominio publica un único registro CAA, con la etiqueta iodef y una dirección de correo. ¿Qué efecto tiene sobre las autoridades de certificación?',
    choices: [
      'Ninguna puede emitir para el dominio, porque falta una etiqueta issue',
      'Solo puede emitir la autoridad cuyo correo figura en la etiqueta iodef',
      'Solo pueden emitirse certificados comodín, porque falta la etiqueta issuewild',
      'No restringe nada: iodef solo dice dónde avisar si se viola la política',
    ],
    answer: 3,
    explain:
      'iodef no autoriza ni prohíbe: indica dónde avisar de una solicitud que viola la política. Las etiquetas que restringen son issue e issuewild, y un CAA que solo contiene iodef no limita nada. La primera opción tienta porque parece lógico que la falta de issue cierre la puerta, pero sin issue ni issuewild no hay restricción que aplicar.',
  },
  {
    id: 'ob-op3-006',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: 'Sobre las transferencias de zona y el aviso NOTIFY. Señale la respuesta INCORRECTA.',
    choices: [
      'AXFR, con el QTYPE 252, solo está definido sobre TCP y nunca se transfiere por UDP',
      'NOTIFY usa el OPCODE 4 y hace que el secundario compruebe el SOA del primario',
      'En un IXFR, el secundario pone en autoridad el SOA de la versión que quiere recibir',
      'Un IXFR puede intentarse primero por UDP si la respuesta cabe en un solo paquete',
    ],
    answer: 2,
    explain:
      'Lo incorrecto es la versión: en un IXFR el secundario envía en la sección de autoridad el SOA de la versión que ya tiene, y el primario le manda las diferencias desde ella o, si no puede, la zona completa. AXFR (252) solo va por TCP, NOTIFY es el OPCODE 4 y adelanta la comprobación, y el IXFR puede probar UDP.',
  },
  {
    id: 'ob-op3-007',
    domain: 'Servicios de red',
    cognitiveLevel: 'apply',
    prompt:
      'El último refresco con éxito de `ns2` fue el 1 de diciembre a las 10:00; desde entonces no alcanza a `ns1`. Con el SOA de `arcedo.example` (REFRESH 3600, RETRY 900, EXPIRE 1 209 600), ¿qué hace `ns2`?',
    choices: [
      'Reintenta cada 900 s y, desde el 15 de diciembre a las 10:00, responde como si no tuviera la zona',
      'Reintenta cada 3600 s y, desde el 15 de diciembre a las 10:00, responde como si no tuviera la zona',
      'Reintenta cada 900 s y sigue respondiendo con su copia, sin plazo, hasta que vuelva `ns1`',
      'Reintenta cada 900 s y, desde el 2 de diciembre a las 10:00, deja de responder por la zona',
    ],
    answer: 0,
    explain:
      'Cuando falla la comprobación, el secundario reintenta cada RETRY, 900 s. EXPIRE, 1 209 600 s, son 14 días: si en ese plazo no consigue refrescar, responde como si no tuviera la zona, para no servir datos caducados. REFRESH (3600 s) marca las comprobaciones normales, no los reintentos, y servir la copia sin plazo es justo lo que EXPIRE impide.',
  },

  // ── op3m2 · DNS en la organización ────────────────────────────────────────
  {
    id: 'ob-op3-008',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: 'Sobre DNSSEC. Señale la afirmación FALSA.',
    choices: [
      'Las firmas RRSIG llevan una fecha de inicio y una fecha de caducidad',
      'NSEC permite recorrer la zona y enumerar todos los nombres que contiene',
      'El ancla de confianza se configura por un medio ajeno al propio DNS',
      'Los NS y el pegamento de una delegación en la zona padre van firmados',
    ],
    answer: 3,
    explain:
      'Lo falso es la última: los registros NS y de pegamento que la zona padre tiene de una delegación no se firman. Las firmas RRSIG sí llevan inicio y caducidad (por eso un reloj mal puesto rompe la validación), NSEC encadena los nombres existentes y permite enumerarlos, y el ancla de confianza se configura fuera del DNS.',
  },
  {
    id: 'ob-op3-009',
    domain: 'Servicios de red',
    cognitiveLevel: 'analyze',
    prompt:
      'Supuesto: el Consorcio firma `arcedo.example` con DNSSEC en el proveedor, pero nadie publica su DS en la zona padre. ¿Qué consigue un resolutor que valida partiendo del ancla de la raíz?',
    choices: [
      'Valida la zona igual, porque sus RRSIG se comprueban con su propio DNSKEY',
      'Nada que la una al ancla: la zona es una isla de seguridad sin cadena de confianza',
      'Valida la zona a través del registro DS que publica la propia `arcedo.example`',
      'Da la zona por inexistente, porque le falta el registro NSEC de la delegación',
    ],
    answer: 1,
    explain:
      'La cadena de confianza baja del ancla por los DS que cada padre publica de su hija. Sin DS en el padre, el DNSKEY de `arcedo.example` no queda autenticado por nadie: la zona está firmada pero es una isla de seguridad. Comprobar los RRSIG con el propio DNSKEY tienta, pero ese DNSKEY no está ligado al ancla, y el DS nunca está en la zona hija.',
  },
  {
    id: 'ob-op3-010',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: '¿Qué bit marca en una respuesta que el resolutor ha validado los datos con DNSSEC?',
    choices: [
      'AA (Authoritative Answer)',
      'DO, del registro OPT de EDNS',
      'CD (Checking Disabled)',
      'AD (Authentic Data)',
    ],
    answer: 3,
    explain:
      'El resolutor que valida marca con AD (Authentic Data) la respuesta cuyos datos ha comprobado (RFC 4035). AA tienta porque también habla de confianza, pero solo dice que responde un servidor autoritativo de la zona. DO lo pone el cliente para pedir los registros de DNSSEC, y CD le pide al resolutor que no valide.',
  },
  {
    id: 'ob-op3-011',
    domain: 'Servicios de red',
    cognitiveLevel: 'apply',
    prompt:
      'En otra red, un servidor DHCP envía una actualización dinámica para añadir el registro A de `pc-17`, con el requisito previo de que ese nombre no exista. El nombre ya está en la zona. ¿Qué código devuelve el servidor DNS?',
    choices: ['YXDOMAIN (6)', 'NXDOMAIN (3)', 'NOTAUTH (9)', 'REFUSED (5)'],
    answer: 0,
    explain:
      'La RFC 2136 añade códigos para los requisitos de una actualización, y YXDOMAIN (6) indica justamente que existe un nombre que no debía existir. NXDOMAIN (3) dice lo contrario, que el nombre no existe. NOTAUTH (9) significa que el servidor no es autoritativo para la zona nombrada en la sección Zone, y REFUSED (5) es una negativa por política.',
  },
  {
    id: 'ob-op3-012',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt:
      'Sobre DNS sobre TLS (DoT) y DNS sobre HTTPS (DoH). Señale la respuesta INCORRECTA.',
    choices: [
      'En DoH, la consulta enviada por GET va en la variable `dns`, codificada en base64url',
      'Los clientes DoH deberían usar un ID de mensaje aleatorio para que funcione la caché HTTP',
      'DoT usa el puerto 853/tcp; otro puerto solo por acuerdo previo, y nunca el 53',
      'El tipo de medio de los mensajes DNS que viajan por DoH es `application/dns-message`',
    ],
    answer: 1,
    explain:
      'Lo incorrecto es el identificador: la RFC 8484 pide a los clientes un identificador de mensaje DNS igual a 0, precisamente para que la caché de HTTP funcione mejor. La variable `dns` en base64url, el tipo `application/dns-message` y el 853/tcp de DoT, nunca el 53, son correctos.',
  },
  {
    id: 'ob-op3-013',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt:
      'En otra red, dos portátiles distintos intentan registrar el mismo nombre en el DNS a través del servidor DHCP. ¿Qué mecanismo evita que uno sobrescriba los registros del otro?',
    choices: [
      'La opción 82, que el relay añade para identificar el puerto de cada portátil',
      'Un registro TSIG que se guarda en la zona junto al nombre de cada cliente',
      'Un registro DHCID con la identidad del cliente, junto a sus A, AAAA o PTR',
      'El SERIAL del SOA, que el servidor DNS sube cada vez que acepta un alta',
    ],
    answer: 2,
    explain:
      'La RFC 4703 hace que quien añade los registros A, AAAA o PTR de un cliente añada también un DHCID con su identidad; así un segundo cliente no puede quedarse con un nombre ajeno. El TSIG tienta, pero autentica el mensaje y nunca se guarda en la zona. La opción 82 sirve al servidor DHCP, y el SERIAL solo versiona la zona.',
  },
  {
    id: 'ob-op3-014',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt:
      '¿Con qué mecanismos puede autenticarse cada mensaje en la actualización dinámica segura del DNS?',
    choices: [
      'Con DNSSEC (RRSIG) o con TSIG',
      'Con DoT o con DoH',
      'Con TSIG o con la opción 81',
      'Con TSIG o con SIG(0)',
    ],
    answer: 3,
    explain:
      'La RFC 3007 define la actualización dinámica segura con TSIG o SIG(0). DNSSEC tienta, pero la RFC 4033 deja escrito que no protege las actualizaciones dinámicas ni las transferencias y remite justo a TSIG o SIG(0). DoT y DoH cifran el tramo del cliente al resolutor, y la opción 81 de DHCP solo comunica el nombre del cliente.',
  },

  // ── op3m3 · DHCP ─────────────────────────────────────────────────────────
  {
    id: 'ob-op3-015',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: 'Sobre los tipos de mensaje de DHCPv4. Señale la afirmación FALSA.',
    choices: [
      'El tipo va en la opción 53, de un octeto, y no en la cabecera del mensaje',
      'Un DHCPNAK sin relay (`giaddr` = 0) se envía siempre por difusión',
      'DHCPINFORM (8) lo envía un cliente que ya tiene su dirección configurada y solo pide parámetros',
      'DHCPFORCERENEW (9) puede enviarse sin autenticar, como el resto de mensajes',
    ],
    answer: 3,
    explain:
      'Es falso que DHCPFORCERENEW pueda ir sin autenticar: la RFC 3203 lo añadió como valor 9 para que el servidor obligue a renovar, y exige que vaya autenticado. El tipo en la opción 53 de un octeto, el NAK por difusión cuando no hay relay y el DHCPINFORM para pedir solo parámetros son correctos.',
  },
  {
    id: 'ob-op3-016',
    domain: 'Servicios de red',
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: un servidor DHCPv6 entrega una dirección con una vida preferida de 3600 s. Con las fracciones que recomienda la norma vigente de DHCPv6, ¿cuánto valen T1 y T2?',
    choices: [
      'T1 = 1800 s y T2 = 3150 s',
      'T1 = 1800 s y T2 = 2880 s',
      'T1 = 1800 s y T2 = 2700 s',
      'T1 = 900 s y T2 = 2880 s',
    ],
    answer: 1,
    explain:
      'La RFC 9915 recomienda 0,5 y 0,8 de la vida preferida más corta: 0,5 × 3600 = 1800 s y 0,8 × 3600 = 2880 s. Los 3150 s tientan porque salen del 0,875 de DHCPv4, que no se aplica en DHCPv6. Los 2700 s corresponderían a 0,75 y los 900 s a 0,25, fracciones que no recomienda ninguna de las dos normas.',
  },
  {
    id: 'ob-op3-017',
    domain: 'Servicios de red',
    cognitiveLevel: 'apply',
    prompt:
      'En otra red, el servidor DHCP está en la misma subred que un cliente nuevo, sin relay. El DHCPDISCOVER llega con `giaddr` y `ciaddr` a cero y el bit BROADCAST activado. ¿Cómo envía el servidor su DHCPOFFER?',
    choices: [
      'En unidifusión, a la MAC del cliente y a la dirección de `yiaddr`',
      'En unidifusión, al puerto UDP 67 de la dirección de `giaddr`',
      'Por difusión, a 255.255.255.255 y al puerto UDP 68',
      'Por difusión, a 255.255.255.255 y al puerto UDP 67',
    ],
    answer: 2,
    explain:
      'Con `giaddr` y `ciaddr` a cero, la RFC 2131 §4.1 manda responder por difusión si el cliente activó BROADCAST, porque no puede recibir unidifusión antes de configurarse; el cliente escucha en el 68. La unidifusión a la MAC y a `yiaddr` es lo que se haría con el bit a cero. El 67 es el puerto del servidor y del relay, no el del cliente.',
  },
  {
    id: 'ob-op3-018',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: 'Un agente relay recibe una petición DHCP cuyo campo `hops` vale 17. ¿Qué debe hacer?',
    choices: [
      'Descartarla en silencio, porque supera el límite de 16',
      'Reenviarla al servidor y poner el campo `hops` de nuevo a 0',
      'Responder él mismo al cliente con un DHCPNAK por exceso de saltos',
      'Reenviarla por difusión en lugar de en unidifusión al servidor',
    ],
    answer: 0,
    explain:
      'La RFC 1542 obliga al relay a descartar en silencio las peticiones con `hops` mayor que 16; el umbral es configurable y su valor recomendado por defecto es 4. Poner el contador a cero tienta, pero anularía precisamente ese límite. Un relay no genera un DHCPNAK, que es un mensaje de servidor, y reenviar por difusión no resolvería nada.',
  },
  {
    id: 'ob-op3-019',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: 'Sobre las opciones de DHCPv4. Señale la respuesta INCORRECTA.',
    choices: [
      'La opción 50 la usa el cliente para pedir una dirección concreta',
      'La opción 54 lleva la dirección que el servidor ofrece al cliente',
      'La opción 55 es la lista de parámetros que pide el cliente',
      'La opción 61 es el identificador del cliente (Client-identifier) en DHCPv4',
    ],
    answer: 1,
    explain:
      'Lo incorrecto es la 54: Server Identifier identifica al servidor, y el cliente la usa como destino de sus mensajes en unidifusión, por ejemplo al renovar en T1. La dirección ofrecida viaja en el campo `yiaddr` de la cabecera, no en una opción. La 50 (Requested IP Address), la 55 (Parameter Request List) y la 61 (Client-identifier) están bien descritas.',
  },
  {
    id: 'ob-op3-020',
    domain: 'Servicios de red',
    cognitiveLevel: 'analyze',
    prompt:
      'En una revisión se descubre que el encaminador de una oficina comarcal reenvía las peticiones DHCP solo a `10.20.72.21`. DHCP1 y DHCP2 están en conmutación por error. ¿Qué ocurre si cae DHCP1?',
    choices: [
      'Nada: DHCP2 recibe las peticiones de DHCP1 por la conexión TCP 647 entre ambos',
      'Los equipos nuevos difunden su DHCPDISCOVER, que cruza el encaminador hasta DHCP2',
      'DHCP2 toma el relevo, porque la conmutación por error cambia el destino del relay',
      'Los equipos nuevos de la oficina se quedan sin dirección aunque DHCP2 esté sano',
    ],
    answer: 3,
    explain:
      'Una difusión no cruza el encaminador: el relay solo la entrega en unidifusión a los destinos que tiene configurados. Con un único destino, si DHCP1 cae nadie atiende a los equipos nuevos, aunque DHCP2 funcione; por eso cada relay apunta a las dos direcciones. El TCP 647 tienta, pero es el canal entre los socios, no un reenvío de peticiones.',
  },
  {
    id: 'ob-op3-021',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: 'En DHCPv6, ¿qué estructura transporta los prefijos que el servidor delega en un cliente?',
    choices: [
      'IA_NA (Identity Association for Non-temporary Addresses)',
      'DUID (DHCP Unique Identifier)',
      'IA_PD (Identity Association for Prefix Delegation)',
      'RDNSS (Recursive DNS Server)',
    ],
    answer: 2,
    explain:
      'En DHCPv6 las direcciones van en una IA_NA y los prefijos delegados en una IA_PD. La IA_NA tienta porque es la estructura hermana, pero transporta direcciones, no prefijos. El DUID identifica a cliente y servidor, como la MAC y la opción 61 en DHCPv4, y la RDNSS es una opción del Router Advertisement que anuncia los DNS.',
  },

  // ── op3m4 · NTP y la hora ────────────────────────────────────────────────
  {
    id: 'ob-op3-022',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: 'Sobre los campos del paquete NTPv4 y su escala de tiempo. Señale la afirmación FALSA.',
    choices: [
      'La escala de tiempo de NTP empieza el 1 de enero de 1900 a las 00:00 UTC',
      'Un LI de valor 2 avisa de que el último minuto del día tendrá 61 segundos',
      'El modo 3 corresponde al cliente y el modo 4 corresponde al servidor',
      'En un servidor de estrato 1, el identificador de referencia es una cadena ASCII como «GPS»',
    ],
    answer: 1,
    explain:
      'Lo falso es el LI: el valor 1 anuncia un último minuto de 61 segundos y el 2, uno de 59; el 3 indica reloj no sincronizado. La época de 1900, los modos 3 (cliente) y 4 (servidor) y el identificador de referencia en ASCII de un estrato 1 son correctos según la RFC 5905.',
  },
  {
    id: 'ob-op3-023',
    domain: 'Servicios de red',
    cognitiveLevel: 'apply',
    prompt:
      'Un cliente NTP registra estas marcas en milisegundos: T1 = 0 y T4 = 100 con su reloj, T2 = 40 y T3 = 42 con el del servidor. ¿Qué concluye?',
    choices: [
      'El servidor va 9 ms por detrás; retardo de 98 ms; ajuste gradual',
      'El servidor va 9 ms por delante; retardo de 98 ms; ajuste gradual',
      'El servidor va 9 ms por detrás; retardo de 100 ms; salto de hora',
      'El servidor va 49 ms por delante; retardo de 98 ms; ajuste gradual',
    ],
    answer: 0,
    explain:
      'θ = ½ [(40 − 0) + (42 − 100)] = ½ (40 − 58) = −9 ms: el signo negativo indica que el servidor va por detrás del cliente. δ = (100 − 0) − (42 − 40) = 98 ms. Como 9 ms no llega a los 125 ms de STEPT, el cliente ajusta de forma gradual. Decir que va 9 ms «por delante» es olvidar el signo.',
  },
  {
    id: 'ob-op3-024',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt:
      'Un cliente NTP recibe de uno de sus servidores un paquete Kiss-o\'-Death con el código RSTR. ¿Qué debe hacer?',
    choices: [
      'Seguir usándolo, pero alargar su intervalo de sondeo',
      'Repetir la consulta por NTS, con el servidor autenticado',
      'Dar un salto de hora con el desfase de la última respuesta',
      'Dejar de usar ese servidor como fuente de hora',
    ],
    answer: 3,
    explain:
      'Kiss-o\'-Death es un paquete de control del servidor, con códigos como DENY, RSTR o RATE. Con RSTR, el cliente debe dejar de usar ese servidor. Alargar el sondeo tienta porque parece una reacción prudente, pero no es lo que manda el código. NTS no responde a un Kiss-o\'-Death, y el salto de hora depende del desfase calculado, no de este paquete.',
  },
  {
    id: 'ob-op3-025',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: 'Sobre NTS (Network Time Security). Señale la respuesta INCORRECTA.',
    choices: [
      'NTS-KE usa el identificador ALPN «ntske/1»',
      'Solo protege el modo cliente-servidor de NTP',
      'El servidor guarda el estado de cada cliente para validar sus consultas',
      'Los paquetes NTPv4 con extensiones NTS siguen por UDP 123 salvo que se negocie otro puerto',
    ],
    answer: 2,
    explain:
      'Lo incorrecto es el estado: el servidor NTS no guarda estado por cliente, sino que se lo entrega en unas «cookies» opacas que el cliente presenta en cada consulta. El ALPN «ntske/1» de NTS-KE, la cobertura limitada al modo cliente-servidor y los paquetes NTPv4 por UDP 123 con campos de extensión NTS son correctos según la RFC 8915.',
  },
  {
    id: 'ob-op3-026',
    domain: 'Servicios de red',
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: un laboratorio de medida necesita sincronizar los relojes de sus equipos de control con mucha más precisión de la que da NTP. ¿Qué protocolo corresponde y qué puertos le asigna la IANA?',
    choices: [
      'NTS (RFC 8915), con el puerto TCP 4460',
      'PTP (IEEE 1588), con los puertos 319 y 320',
      'SNTP, con el mismo puerto UDP 123 de NTP',
      'NTPv4 (RFC 5905), con los puertos 161 y 162',
    ],
    answer: 1,
    explain:
      'PTP, el estándar IEEE 1588 (versión vigente de 2019), sincroniza con más precisión que NTP los relojes de sistemas de medida y control, y la IANA le asigna el 319 (ptp-event) y el 320 (ptp-general). NTS tienta, pero añade seguridad al modo cliente-servidor de NTP, no precisión. SNTP es un subconjunto de NTP, y el 161/162 es de SNMP.',
  },
  {
    id: 'ob-op3-027',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt:
      'Según la jerarquía de hora de Active Directory (valor del fabricante, Microsoft), ¿de dónde toman la hora los controladores de un dominio hijo dentro de un bosque?',
    choices: [
      'De los controladores del dominio padre',
      'De time.windows.com, directamente',
      'De los puestos de su propio dominio',
      'Del servidor NTP público más cercano a cada sede',
    ],
    answer: 0,
    explain:
      'Según Microsoft, los clientes del dominio toman la hora de sus controladores, los controladores de un dominio hijo la toman de los del padre y la cabeza es el emulador de PDC del dominio raíz del bosque, apuntado a una fuente externa fiable. time.windows.com tienta, pero es el valor por defecto de los equipos fuera del dominio, no parte de la jerarquía.',
  },

  // ── op3m5 · Servicios de conectividad ────────────────────────────────────
  {
    id: 'ob-op3-028',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: 'Sobre los intermediarios HTTP. Señale la afirmación FALSA.',
    choices: [
      'La RFC 9110 llama gateway al proxy inverso, que se presenta como servidor de origen',
      'Un túnel une dos conexiones y pasa los bytes sin interpretar los mensajes',
      'La RFC 3040 recomienda decir «transparente» a secas, por ser un término inequívoco',
      'La RFC 3040 llama surrogate al proxy inverso, el que publica los servicios',
    ],
    answer: 2,
    explain:
      'Es falso: la RFC 3040 prefiere «interception proxy» y recomienda no decir «transparente» a secas, porque la palabra se usa con más de un sentido. El gateway de la RFC 9110 es el proxy inverso, el túnel es un retransmisor ciego y surrogate es el nombre que la RFC 3040 da al proxy inverso.',
  },
  {
    id: 'ob-op3-029',
    domain: 'Servicios de red',
    cognitiveLevel: 'apply',
    prompt:
      'Los puestos del Consorcio navegan por el proxy `10.20.72.50:8080`. El servidor de un proveedor deja de contestar y, pasado un tiempo, el proxy devuelve un error al navegador. ¿Qué código es?',
    choices: [
      '502 Bad Gateway',
      '407 Proxy Authentication Required',
      '401 Unauthorized',
      '504 Gateway Timeout',
    ],
    answer: 3,
    explain:
      'El 504 lo devuelve el intermediario cuando no recibe respuesta a tiempo del servidor al que reenvía. El 502 tienta porque también es de gateway, pero significa que la respuesta llegó y no era válida. El 407 lo usa el proxy para pedir credenciales, y el 401 es el servidor de origen pidiéndolas.',
  },
  {
    id: 'ob-op3-030',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: 'Sobre los archivos PAC (Proxy Auto-Config). Señale la respuesta INCORRECTA.',
    choices: [
      'Deben definir la función `FindProxyForURL(url, host)`',
      'Se sirven con el tipo MIME `application/x-ns-proxy-autoconfig`',
      'Si la función devuelve varias opciones, el navegador elige una al azar',
      'Pueden devolver `DIRECT`, `PROXY host:puerto` o `SOCKS host:puerto`',
    ],
    answer: 2,
    explain:
      'Lo incorrecto es el azar: las opciones separadas por punto y coma se prueban en orden, la primera y, si falla, la siguiente. Que el archivo defina `FindProxyForURL(url, host)`, el tipo MIME `application/x-ns-proxy-autoconfig` y las respuestas DIRECT, PROXY y SOCKS son correctos; el formato lo creó Netscape y no tiene norma IETF.',
  },
  {
    id: 'ob-op3-031',
    domain: 'Servicios de red',
    cognitiveLevel: 'analyze',
    prompt:
      'Supuesto: alguien activa el descubrimiento WPAD por DNS en un puesto del dominio `ad.arcedo.example`. Según el borrador de WPAD, ¿qué nombres consulta y qué riesgo aparece?',
    choices: [
      '`wpad.ad.arcedo.example` y luego `wpad.arcedo.example`, un nombre de la zona pública del proveedor',
      'Solo `wpad.ad.arcedo.example`, porque WPAD nunca sale del dominio del propio equipo',
      '`proxy.ad.arcedo.example` y luego `proxy.arcedo.example`, servidos ambos por DC1 y DC2',
      '`wpad.ad.arcedo.example` mediante la opción 252, que el puesto recibe de DHCP1 y DHCP2',
    ],
    answer: 0,
    explain:
      'Por DNS, WPAD busca un equipo llamado `wpad` en su dominio y, si no existe, va quitando etiquetas: `wpad.ad.arcedo.example` y después `wpad.arcedo.example`, un nombre de la zona pública alojada en el proveedor. Quien controle ese nombre decide el PAC y por dónde sale toda la navegación. La opción 252 es la vía DHCP, no la DNS.',
  },
  {
    id: 'ob-op3-032',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt:
      'En la cabecera `Forwarded: for=10.20.10.157;by=10.20.72.50;proto=http`, ¿qué indica el parámetro `by`?',
    choices: [
      'El puesto que hizo la petición al proxy',
      'La interfaz del proxy que recibió la petición',
      'El servidor de origen al que se reenvió la petición',
      'El usuario que se autenticó ante el proxy',
    ],
    answer: 1,
    explain:
      'En la RFC 7239, `by` es la interfaz del proxy que recibió la petición y `for` es quien la hizo, aquí el puesto `10.20.10.157`. Confundir los dos es lo habitual, porque ambos llevan una dirección. El destino lo da `host`, y la autenticación ante el proxy viaja en Proxy-Authorization, no en Forwarded.',
  },
  {
    id: 'ob-op3-033',
    domain: 'Servicios de red',
    cognitiveLevel: 'apply',
    prompt:
      'Un puesto se conecta a una toma de la VLAN 10 protegida con 802.1X y, antes de autenticarse, envía un DHCPDISCOVER. ¿Qué ocurre con ese mensaje?',
    choices: [
      'El relay de la SVI lo reenvía con la opción 82 y DHCP1 le da una dirección de cuarentena',
      'El conmutador lo entrega al servidor RADIUS `10.20.72.60` para que decida la VLAN',
      'El conmutador no lo deja pasar: hasta autenticarse, el puerto solo admite EAPOL',
      'Pasa con normalidad, porque 802.1X solo filtra el tráfico que sale hacia Internet',
    ],
    answer: 2,
    explain:
      'Mientras el suplicante no se autentica, el puerto solo deja pasar EAPOL, así que el DHCPDISCOVER no llega al relay. La segunda opción tienta porque el conmutador sí habla con el RADIUS, pero por RADIUS, no reenviando el tráfico del puesto. Las VLAN de invitados o la autenticación por MAC son excepciones de producto, no el comportamiento básico.',
  },
  {
    id: 'ob-op3-034',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: 'Sobre RADIUS y la asignación de VLAN con 802.1X. Señale la afirmación FALSA.',
    choices: [
      'Con los tres atributos de la RFC 3580, el puerto queda asignado a una sola VLAN',
      'Tunnel-Private-Group-ID lleva el identificador de VLAN, de 1 a 4094',
      'RADIUS usa UDP 1812 para la autenticación, según la RFC 2865',
      'La RFC 3580 resuelve también la VLAN de voz de un teléfono con un PC detrás',
    ],
    answer: 3,
    explain:
      'Lo falso es la VLAN de voz: cuando un teléfono y un PC comparten toma, se resuelve con funciones de cada fabricante, porque la RFC 3580 solo coloca el puerto en una VLAN. Que el identificador de VLAN vaya en Tunnel-Private-Group-ID, de 1 a 4094, y que RADIUS use UDP 1812 para autenticar son correctos.',
  },

  // ── op3m6 · Gestión y monitorización de red ──────────────────────────────
  {
    id: 'ob-op3-035',
    domain: 'Servicios de red',
    cognitiveLevel: 'apply',
    prompt: 'MON1 recibe un mensaje syslog que empieza por `<98>1`. ¿Qué facilidad y qué severidad indica?',
    choices: [
      'Facilidad 12 (subsistema NTP) y severidad 2 (Critical)',
      'Facilidad 12 (subsistema NTP) y severidad 2 (Alert)',
      'Facilidad 6 y severidad 2 (Critical)',
      'Facilidad 9 y severidad 8 (Debug)',
    ],
    answer: 0,
    explain:
      'PRI = facilidad × 8 + severidad: 98 = 12 × 8 + 2, facilidad 12 (subsistema NTP) y severidad 2, Critical. La segunda opción acierta los números pero no el nombre: Alert es la 1. Una severidad 8 no existe, porque la escala va de 0 (Emergency) a 7 (Debug), y la facilidad 6 sale de dividir por 16 en lugar de por 8.',
  },
  {
    id: 'ob-op3-036',
    domain: 'Servicios de red',
    cognitiveLevel: 'apply',
    prompt:
      'MON1 lee `ifHCInOctets` de una interfaz dos veces, con 60 s de diferencia: 1 000 000 000 y 1 750 000 000. ¿Cuál es el tráfico medio de entrada?',
    choices: ['12,5 Mbit/s', '100 Mbit/s', '750 Mbit/s', '6000 Mbit/s'],
    answer: 1,
    explain:
      'La diferencia es de 750 000 000 octetos en 60 s: 750 000 000 × 8 / 60 = 100 000 000 bit/s, es decir, 100 Mbit/s. Los 12,5 salen de olvidar que un octeto son 8 bits, y los 6000 de no dividir por el tiempo. Al ser un Counter64, la vuelta del contador no es un problema entre las dos lecturas.',
  },
  {
    id: 'ob-op3-037',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: 'Sobre la seguridad de SNMPv3. Señale la respuesta INCORRECTA.',
    choices: [
      'USM está definido en la RFC 3414 y VACM en la RFC 3415',
      'La ventana de 150 s de USM se compara con la hora que el motor toma de NTP',
      'El transporte TLSTM usa los puertos 10161 y 10162 y el modelo de seguridad TSM',
      'La RFC 7860 obliga a implementar en USM el HMAC con SHA-256',
    ],
    answer: 1,
    explain:
      'Lo incorrecto es NTP: la ventana de 150 segundos se mide con un contador propio de cada motor SNMP, snmpEngineBoots y snmpEngineTime, no con la hora de NTP. USM en la RFC 3414, VACM en la 3415, TLSTM con 10161 y 10162 junto a TSM, y SHA-256 obligatorio por la RFC 7860 son correctos.',
  },
  {
    id: 'ob-op3-038',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: '¿Qué OID corresponde a la rama mib-2, de la que cuelgan grupos como `system` e `interfaces`?',
    choices: ['1.3.6.1.2.1', '1.3.6.1.2.1.1', '1.3.6.1.1.2', '1.3.6.1.4.1'],
    answer: 0,
    explain:
      'La rama es iso(1).org(3).dod(6).internet(1).mgmt(2).mib-2(1), es decir, 1.3.6.1.2.1 (RFC 2578). 1.3.6.1.2.1.1 tienta porque empieza igual, pero es el grupo `system`, ya dentro de mib-2, donde está sysUpTime. Las otras dos cambian ramas del árbol por debajo de internet.',
  },
  {
    id: 'ob-op3-039',
    domain: 'Servicios de red',
    cognitiveLevel: 'understand',
    prompt: 'Sobre NetFlow e IPFIX. Señale la afirmación FALSA.',
    choices: [
      'La cabecera de un mensaje IPFIX lleva el número de versión 10',
      'NetFlow v9 se publicó en una RFC informativa, la 3954',
      'Con TLS o DTLS, el colector IPFIX escucha por defecto en el 4740',
      'NetFlow v5 introdujo las plantillas que permiten exportar flujos IPv6',
    ],
    answer: 3,
    explain:
      'Es falso: NetFlow v5 es un formato de Cisco de campos fijos y solo IPv4. Las plantillas llegaron con NetFlow v9 (RFC 3954, informativa) y son las que permiten IPv6 y campos nuevos. La versión 10 en la cabecera IPFIX y el puerto 4740 para conexiones con TLS o DTLS son correctos.',
  },
  {
    id: 'ob-op3-040',
    domain: 'Servicios de red',
    cognitiveLevel: 'apply',
    prompt:
      'Un mensaje syslog que llega a MON1 trae los datos estructurados `[timeQuality tzKnown="1" isSynced="0"]`. ¿Qué indican?',
    choices: [
      'El emisor conoce su zona horaria, pero su reloj no está sincronizado',
      'El emisor tiene el reloj sincronizado, pero no conoce su zona horaria',
      'El mensaje viajó por TLS, pero el colector no pudo verificar su hora',
      'El emisor usa el formato BSD, que no lleva zona horaria ni sincronización',
    ],
    answer: 0,
    explain:
      'El elemento timeQuality de la RFC 5424 dice si el emisor conoce su zona horaria (tzKnown) y si su reloj está sincronizado (isSynced): aquí la zona sí y la sincronización no, así que su hora no debería mezclarse sin más con la del resto. La segunda opción invierte los dos campos. Los datos estructurados son del formato de la RFC 5424, no del BSD.',
  },
];
