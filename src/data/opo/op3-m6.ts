import type { Module } from '../../lib/types';

// ---------------------------------------------------------------------------
// OP3M6 — Gestión y monitorización de red: SNMP, syslog y NetFlow/IPFIX
// ---------------------------------------------------------------------------
export const OP3_M6: Module = {
  id: 'op3m6',
  sectionId: 'op3',
  title: 'Gestión y monitorización de red: SNMP, syslog y NetFlow/IPFIX',
  minutes: 22,
  objectives: [
    'Explicar la arquitectura de SNMP (gestor, agente, MIB y árbol de OID) y leer contadores como sysUpTime, ifInOctets e ifHCInOctets, incluida la vuelta del contador de 32 bits',
    'Distinguir las operaciones de SNMP (Get, GetNext, GetBulk, Set, Response, Trap, Inform y Report), sus puertos UDP 161 y 162 y la diferencia entre un trap y un inform confirmado',
    'Comparar la seguridad de SNMPv1 y SNMPv2c con la de SNMPv3: USM y sus tres niveles, VACM, los algoritmos vigentes y el transporte por TLS o DTLS',
    'Leer un mensaje syslog según la RFC 5424 (PRI = facilidad × 8 + severidad, cabecera y datos estructurados) y elegir su transporte: UDP 514 o TLS en TCP 6514',
    'Explicar qué aportan los flujos (NetFlow v9, IPFIX) frente a los contadores de SNMP y cómo se organiza la exportación: exportador, colector, clave de flujo y muestreo',
  ],
  blocks: [
    {
      t: 'p',
      md: 'Las lecciones anteriores del bloque han montado los servicios que hacen funcionar la red: DNS, DHCP, NTP, el proxy y 802.1X. Esta trata de cómo se **vigila** todo eso. Hay tres fuentes de datos, y cada una contesta una pregunta distinta. **SNMP** (*Simple Network Management Protocol*) pregunta a los equipos por su **estado y sus contadores**: si una interfaz está levantada, cuántos octetos ha recibido, cuánto tiempo lleva encendido. **Syslog** recoge los **eventos** que los equipos cuentan por sí solos: un enlace que cae, un inicio de sesión fallido, un cambio de configuración. Y los **flujos** (**NetFlow**, **IPFIX**) resumen **quién habla con quién**: origen, destino, puertos y volumen de cada conversación. En el Consorcio Provincial de Arcedo las tres fuentes desembocan en un servidor nuevo del CPD, **MON1** (`10.20.72.65`), que hace de gestor SNMP, de colector de syslog y de colector de flujos. Los conmutadores y encaminadores le hablan desde sus interfaces de gestión, que están en la **VLAN 99 Gestión** (`10.20.99.0/24`).',
    },
    { t: 'h', text: 'Tres fuentes, tres preguntas' },
    {
      t: 'table',
      headers: ['', 'SNMP', 'Syslog', 'Flujos (NetFlow v9 / IPFIX)'],
      rows: [
        ['Pregunta que contesta', '¿En qué estado está el equipo y cuánto ha contado?', '¿Qué ha pasado y cuándo?', '¿Quién ha hablado con quién, cuánto y cuándo?'],
        ['Norma', 'SNMPv3: RFC 3411 a 3418 (STD 62)', 'RFC 5424; transportes RFC 5426 (UDP) y 5425 (TLS)', 'IPFIX: RFC 7011 (STD 77). NetFlow v9: RFC 3954, informativa'],
        ['Quién empieza', 'El **gestor** pregunta; el **agente** también puede avisar (trap, inform)', 'El equipo, cuando ocurre algo', 'El **exportador**, cuando cierra o caduca un flujo'],
        ['Transporte y puerto', 'UDP **161** (agente) y UDP **162** (notificaciones)', 'UDP **514**; TLS en TCP **6514**', 'IPFIX: puerto **4739** (SCTP, TCP o UDP); **4740** con seguridad'],
        ['En MON1 (`10.20.72.65`)', 'Gestor: sondea los equipos cada 5 minutos', 'Colector: recibe y guarda los mensajes', 'Colector: recibe los registros de flujo'],
      ],
    },
    { t: 'h', text: 'SNMP: gestor, agente, MIB y OID' },
    {
      t: 'p',
      md: 'En SNMP hay dos papeles. El **agente** vive en el equipo gestionado (un conmutador, un encaminador, un servidor) y responde a las peticiones; el **gestor** (*manager*) es la aplicación que pregunta, en el Consorcio MON1. Lo que se puede preguntar está descrito en una **MIB** (*Management Information Base*): una colección de objetos, cada uno identificado por un **OID** (*Object Identifier*), un número con puntos que baja por un árbol. La rama que importa nace en la RFC 2578: **iso(1).org(3).dod(6).internet(1).mgmt(2).mib-2(1)**, es decir, **1.3.6.1.2.1**. Debajo cuelgan, por ejemplo, el grupo `system` (1.3.6.1.2.1.1), donde está **sysUpTime** (`system 3`, RFC 3418), el tiempo desde que se reinició la gestión del equipo en **centésimas de segundo**, y el grupo `interfaces`, con la tabla de interfaces de la RFC 2863. Cada objeto tiene un tipo: **Counter32** cuenta de 0 a 4 294 967 295 y vuelve a empezar; **Counter64** llega a 18 446 744 073 709 551 615; **TimeTicks** son centésimas de segundo. Al pedir un objeto escalar se añade la instancia `.0` (`sysUpTime.0`); en una tabla, el índice de la fila (`ifInOctets.10` es la interfaz con `ifIndex` 10).',
    },
    {
      t: 'p',
      md: 'Los contadores no dicen «cuánto tráfico hay», sino «cuánto llevo contado», y la norma no les fija un valor inicial (RFC 2578 §7.1.6): un número suelto no dice nada, y el gestor tiene que leerlos dos veces y dividir la diferencia por el tiempo transcurrido. Ahí aparece el problema de la **vuelta del contador** (*counter wrap*). **ifInOctets** es un Counter32, y la RFC 2863 calcula que a 10 Mbit/s da la vuelta en algo más de **57 minutos**, a 100 Mbit/s en **5,7 minutos** y a 1 Gbit/s en solo **34 segundos**: con un sondeo cada 5 minutos, una interfaz de 1 Gbit/s puede dar varias vueltas entre dos lecturas y la cuenta sale mal sin que nada avise. Por eso la misma RFC añade contadores de **64 bits** en la tabla `ifXTable`, como **ifHCInOctets** (*high capacity*), y fija cuándo son obligatorios según la velocidad de la **interfaz**, no según el tráfico que lleve: en las de más de **20 Mbit/s**, los de octetos; desde **650 Mbit/s**, también los de paquetes.',
    },
    {
      t: 'code',
      lang: 'text',
      title: 'MON1 (10.20.72.65) sondea a DIST1 (gestión 10.20.99.2) con SNMPv3, dos veces con 300 s de diferencia',
      text: `$ snmpget -v3 -l authPriv -u mon-ro -a SHA-256 -A *** -x AES -X *** \\
      10.20.99.2 SNMPv2-MIB::sysUpTime.0 IF-MIB::ifHCInOctets.10

SNMPv2-MIB::sysUpTime.0 = Timeticks: (431254300) 49 days, 21:55:43.00
IF-MIB::ifHCInOctets.10 = Counter64: 918273645512

  (300 segundos después)
SNMPv2-MIB::sysUpTime.0 = Timeticks: (431284300) 49 days, 22:00:43.00
IF-MIB::ifHCInOctets.10 = Counter64: 920148903212

OID numéricos:  sysUpTime.0       = .1.3.6.1.2.1.1.3.0
                ifInOctets.10     = .1.3.6.1.2.1.2.2.1.10.10      (Counter32)
                ifHCInOctets.10   = .1.3.6.1.2.1.31.1.1.1.6.10    (Counter64, ifXTable)

Cálculo:  920148903212 - 918273645512 = 1875257700 octetos en 300 s
          1875257700 x 8 / 300 = 50006872 bit/s, unos 50 Mbit/s de entrada
Con ifInOctets (32 bits), a 1 Gbit/s el contador puede dar la vuelta en 34 s:
en 300 s, varias vueltas que la resta no ve.`,
    },
    {
      t: 'check',
      q: {
        q: 'MON1 sondea cada 5 minutos el enlace de 1 Gbit/s de DIST1 hacia el CPD y calcula el tráfico con ifInOctets. A veces la gráfica marca valores absurdamente bajos en horas punta. ¿Qué es lo más probable y qué se corrige?',
        choices: [
          'El agente descarta peticiones en hora punta; hay que sondear siempre con GetBulk en lugar de Get',
          'El contador de 32 bits da la vuelta varias veces entre lecturas; hay que leer ifHCInOctets',
          'El gestor confunde centésimas y segundos de sysUpTime; hay que leer el reloj por NTP',
          'La MIB del equipo está desfasada; hay que cargar otra versión de mib-2 en el agente',
        ],
        answer: 1,
        explain:
          'A 1 Gbit/s un Counter32 de octetos puede dar la vuelta en 34 segundos (RFC 2863), así que en 5 minutos da varias vueltas y la resta sale con un valor que no tiene nada que ver con el real. La solución es el contador de 64 bits, ifHCInOctets, de la ifXTable. GetBulk tienta porque es más eficiente, pero leería el mismo contador de 32 bits; y sysUpTime no interviene en la vuelta del contador.',
      },
    },
    { t: 'h', text: 'Operaciones y notificaciones' },
    {
      t: 'table',
      headers: ['PDU (RFC 3416)', 'Quién la envía', 'Para qué', 'Notas'],
      rows: [
        ['**GetRequest**', 'Gestor', 'Leer uno o varios objetos concretos', 'Existe desde SNMPv1'],
        ['**GetNextRequest**', 'Gestor', 'Leer el **siguiente** objeto del árbol', 'Base del recorrido de tablas (*walk*)'],
        ['**GetBulkRequest**', 'Gestor', 'Leer muchos objetos seguidos en una sola petición', 'Desde SNMPv2: no existe en SNMPv1'],
        ['**SetRequest**', 'Gestor', 'Escribir un valor en el agente', 'Cambia la configuración: con SNMPv3 y VACM se limita quién puede'],
        ['**Response**', 'Agente (o receptor de un inform)', 'Contestar a cualquiera de las anteriores', 'En SNMPv1 se llamaba GetResponse'],
        ['**SNMPv2-Trap**', 'Agente', 'Avisar de un suceso sin esperar respuesta', 'Notificación **no confirmada**, a UDP **162**'],
        ['**InformRequest**', 'Agente (originador de notificaciones)', 'Avisar de un suceso **esperando** una Response', 'Notificación **confirmada**; la RFC añade que no garantiza la entrega'],
        ['**Report**', 'Motor SNMP', 'Comunicar errores internos del procesado del mensaje', 'Lo usa SNMPv3, por ejemplo en el descubrimiento del engineID'],
      ],
    },
    {
      t: 'p',
      md: 'El agente escucha las peticiones en **UDP 161** y el receptor de notificaciones, en **UDP 162** (RFC 3417; la IANA reserva los dos números también en TCP, pero el transporte normal es UDP). Las notificaciones son la otra mitad del protocolo: en lugar de esperar a que el gestor pregunte, el agente avisa. Un **trap** sale y se olvida: si el datagrama se pierde por el camino, nadie se entera. Un **inform** pide una **Response** al receptor y el emisor lo reenvía si no la recibe, de modo que una pérdida aislada se corrige; aun así la RFC 3416 matiza que es un mecanismo «confirmed» pero sin «guarantee of delivery». Los dos llevan en sus dos primeras variables **sysUpTime.0** y **snmpTrapOID.0**, que dicen cuándo y qué ha pasado. El precio del inform es que el agente guarda cada aviso hasta recibir la respuesta.',
    },
    {
      t: 'check',
      q: {
        q: 'El Consorcio quiere enterarse siempre de que se cae un enlace entre DIST1 y DIST2, aunque la red esté saturada en ese momento. ¿Qué tipo de notificación conviene configurar en los conmutadores?',
        choices: [
          'Un trap, porque la RFC 3416 lo define como notificación confirmada',
          'Un GetBulkRequest periódico del agente hacia MON1 en el puerto 162',
          'Un inform, porque el receptor contesta con una Response y el agente reintenta',
          'Un SetRequest del agente hacia MON1, porque así el gestor guarda el cambio en su MIB',
        ],
        answer: 2,
        explain:
          'El inform es la notificación confirmada: el receptor contesta con una Response y el emisor reintenta si no la recibe, así que una pérdida puntual no se queda en silencio (aunque la RFC 3416 advierte de que no hay garantía absoluta). El trap es justo lo contrario, sin confirmación; GetBulk y Set son peticiones del gestor, no notificaciones del agente.',
      },
    },
    { t: 'h', text: 'Seguridad: de las comunidades a SNMPv3' },
    {
      t: 'p',
      md: '**SNMPv1** (RFC 1157, hoy histórica) y **SNMPv2c** (RFC 1901, publicada como experimental y hoy histórica) controlan el acceso con una **comunidad** (*community string*): una palabra que viaja **en claro** en cada mensaje y hace de contraseña compartida. Quien capture una petición la tiene, y con la comunidad de escritura puede enviar SetRequest. **SNMPv3** rehace la arquitectura en las **RFC 3411 a 3418** (STD 62). La RFC 3411 define los tres **niveles de seguridad**, ordenados de menor a mayor: **noAuthNoPriv** (sin autenticación ni cifrado), **authNoPriv** (autenticación sin cifrado) y **authPriv** (autenticación y cifrado). El modelo que los aplica es **USM** (*User-based Security Model*, RFC 3414), con usuarios y claves propias. Su versión original traía HMAC-MD5-96 y HMAC-SHA-96 para autenticar y DES-CBC para cifrar; después llegaron **AES de 128 bits en modo CFB** (`usmAesCfb128Protocol`, RFC 3826) y los HMAC de la RFC 7860, que obliga a implementar **usmHMAC192SHA256AuthProtocol** (SHA-256) y recomienda **usmHMAC384SHA512AuthProtocol** (SHA-512). Cada motor SNMP tiene un **snmpEngineID** único dentro de su dominio administrativo, y USM rechaza los mensajes que se salen de una ventana de **150 segundos** respecto del tiempo del motor; ese tiempo es un contador propio del motor (snmpEngineBoots y snmpEngineTime), no la hora de NTP.',
    },
    {
      t: 'p',
      md: 'Autenticar a quien pregunta no basta: hay que decidir **qué puede ver o cambiar**. De eso se encarga **VACM** (*View-based Access Control Model*, RFC 3415): agrupa a los usuarios en **grupos** y da a cada grupo, según su modelo y su nivel de seguridad, una **vista** de lectura, otra de escritura y otra de notificación, cada una como un subárbol de OID. En MON1 basta una vista de lectura de `mib-2` sin vista de escritura. Existe además un transporte con seguridad propia, el **TLSTM** (*TLS Transport Model*, RFC 6353): lleva SNMP sobre **TLS/TCP** o **DTLS/UDP**, con certificados X.509, en los puertos **10161** (peticiones) y **10162** (notificaciones), y se usa con el modelo de seguridad **TSM** (*Transport Security Model*, RFC 5591) en lugar de USM.',
    },
    {
      t: 'check',
      q: {
        q: 'Un conmutador nuevo del Consorcio admite SNMPv3 y se configura con el nivel authNoPriv para el usuario de MON1. ¿Qué protege ese nivel?',
        choices: [
          'Autentica al usuario y comprueba la integridad, pero el contenido viaja sin cifrar',
          'Cifra el contenido con AES, pero no autentica al usuario que hace cada una de las peticiones',
          'Autentica y cifra, porque en SNMPv3 el cifrado no se puede desactivar nunca',
          'Nada: authNoPriv equivale a usar una comunidad de SNMPv2c que viaja en claro',
        ],
        answer: 0,
        explain:
          'Los tres niveles de la RFC 3411 son noAuthNoPriv, authNoPriv y authPriv: el intermedio autentica (con integridad del mensaje) pero no cifra. Para cifrar hace falta authPriv. Decir que cifra sin autenticar invierte el nombre: «Priv» es la privacidad, y no existe un nivel con cifrado sin autenticación. Tampoco equivale a una comunidad, que no autentica al usuario de verdad.',
      },
    },
    { t: 'h', text: 'Syslog: el formato de la RFC 5424' },
    {
      t: 'p',
      md: 'Syslog distingue tres papeles: el **originador** (*originator*), que genera el mensaje; el **relé** (*relay*), que lo reenvía; y el **colector** (*collector*), que lo recoge. La **RFC 5424** (2009, de la vía de estándares) fija el formato y deja obsoleta a la **RFC 3164**, que solo describía, con carácter informativo, el «formato BSD» que ya se usaba. Un mensaje tiene una **cabecera**, unos **datos estructurados** y el texto libre. La cabecera empieza por el **PRI** entre ángulos, `<PRIVAL>`, que se calcula **multiplicando la facilidad por 8 y sumando la severidad**; va de 0 a 191. Sigue la **versión** (1), una **marca de tiempo** con fecha completa y desplazamiento horario (`2026-11-30T09:14:07.312+01:00`), el **HOSTNAME**, el **APP-NAME**, el **PROCID** y el **MSGID**; un guion (`-`, el NILVALUE) indica que un campo no tiene valor. Los **datos estructurados** van entre corchetes, como `[timeQuality tzKnown="1" isSynced="1"]`, que dice si el emisor conoce su zona horaria y si su reloj está sincronizado. Hay **24 facilidades** (0 a 23), entre ellas 0 kernel, 4 y 10 seguridad y autorización, 12 subsistema NTP y de **16 a 23 `local0` a `local7`**, las que suelen usar los equipos de red.',
    },
    {
      t: 'table',
      headers: ['Severidad', 'Nombre (RFC 5424, tabla 2)', 'Significado', 'Ejemplo en la red del Consorcio'],
      rows: [
        ['**0**', 'Emergency', 'El sistema no se puede usar', 'Un conmutador que va a reiniciarse por un fallo grave'],
        ['**1**', 'Alert', 'Hay que actuar inmediatamente', 'Una fuente de alimentación averiada'],
        ['**2**', 'Critical', 'Condición crítica', 'Temperatura por encima del umbral'],
        ['**3**', 'Error', 'Condición de error', 'Una interfaz que pierde el enlace'],
        ['**4**', 'Warning', 'Aviso', 'Un puerto que supera el límite de errores'],
        ['**5**', 'Notice', 'Normal pero significativo', 'Un cambio de configuración guardado'],
        ['**6**', 'Informational', 'Mensaje informativo', 'Un inicio de sesión de administración correcto'],
        ['**7**', 'Debug', 'Depuración', 'Trazas activadas durante una avería'],
      ],
    },
    {
      t: 'code',
      lang: 'text',
      title: 'DIST1 (10.20.99.2) avisa a MON1 de que se cae una interfaz',
      text: `--- Formato RFC 5424 ---
<187>1 2026-11-30T09:14:07.312+01:00 10.20.99.2 ifmgr - LINKDOWN [timeQuality tzKnown="1" isSynced="1"] Interfaz 1/0/24 sin enlace

  PRI 187 = facilidad x 8 + severidad  ->  187 = 23 x 8 + 3
            facilidad 23 = local7       severidad 3 = Error
  VERSION 1 · TIMESTAMP con milisegundos y zona (+01:00) · HOSTNAME = la IP de gestión
  APP-NAME ifmgr · PROCID «-» (sin valor) · MSGID LINKDOWN
  Datos estructurados: zona conocida y reloj sincronizado (con NTP1 y NTP2)

--- El mismo aviso en formato BSD (RFC 3164) ---
<187>Nov 30 09:14:07 10.20.99.2 ifmgr: Interfaz 1/0/24 sin enlace

  Sin año, sin zona horaria y sin milisegundos: para ordenar este registro junto a
  los del cortafuegos y los servidores hay que suponer el año y la zona.`,
    },
    {
      t: 'check',
      q: {
        q: 'Un encaminador del Consorcio envía sus avisos con la facilidad local4 (20) y la severidad Warning (4). ¿Qué valor aparece entre los ángulos al principio del mensaje?',
        choices: [
          '<164>',
          '<160>',
          '<180>',
          '<204>',
        ],
        answer: 0,
        explain:
          'PRI = facilidad × 8 + severidad = 20 × 8 + 4 = 164. «<160>» sale de olvidar sumar la severidad, «<180>» de sumar otra vez la facilidad en lugar de la severidad, y «<204>» de multiplicar por 10 en vez de por 8: cada uno es un error de cálculo típico. Es el mismo cálculo que el ejemplo de la RFC 5424: local4 con Notice (5) da 165.',
      },
    },
    {
      t: 'p',
      md: 'El transporte clásico es **UDP 514** (RFC 5426): un mensaje por datagrama, sin confirmación ni control de congestión. La propia RFC avisa de que los datagramas «can be lost in transit without any notice», sobre todo con congestión o fragmentación, y de que esa pérdida puede tener consecuencias de seguridad: precisamente cuando la red va mal, o cuando alguien la satura, es cuando se pierden los avisos. Además viajan en claro y cualquiera puede falsificar el origen. La alternativa normalizada es **syslog sobre TLS** (RFC 5425) en **TCP 6514**: conexión fiable, cifrado y autenticación con certificados (del servidor, o mutua si se configura), y cada mensaje precedido de su longitud (`MSG-LEN SP SYSLOG-MSG`). La RFC 5424 exige a los receptores aceptar mensajes de al menos **480 octetos** y les recomienda aceptar **2048**; la 3164 limitaba el paquete a **1024 bytes**. Y sea cual sea el formato, centralizar solo sirve si los relojes coinciden: los equipos del Consorcio que no son del dominio, como DIST1, toman la hora de NTP1 y NTP2 (`10.20.72.41` y `10.20.72.42`), como se vio en la lección de NTP.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'En el Consorcio de Arcedo: MON1 en el CPD',
      md: 'MON1 (`10.20.72.65`) está en el CPD y recibe todo desde la VLAN 99, donde están las interfaces de gestión de los equipos de red, por ejemplo DIST1 (`10.20.99.2`) y DIST2 (`10.20.99.3`). Las decisiones de diseño son del Consorcio, no de ninguna norma: **SNMPv1 y v2c desactivados**; un usuario USM de solo lectura para MON1 con nivel **authPriv** (HMAC-SHA-256 y AES-128) y una vista VACM de `mib-2` sin escritura; **informs** hacia MON1 en UDP 162; **syslog sobre TLS en TCP 6514** en los equipos que lo admiten y UDP 514 en el resto, solo dentro de la red de gestión; y exportación de flujos **IPFIX** desde DIST1 y DIST2 a MON1 en el puerto 4739. Los equipos de red toman la hora de NTP1 y NTP2. Los registros que reúne MON1 sirven de base para la medida **`op.exp.8` Registro de la actividad** del ENS, que se exige por la dimensión de **trazabilidad** y que no fija tiempo de retención (lección op6m3): el Consorcio tiene que decidir y documentar cuánto los guarda.',
    },
    {
      t: 'check',
      q: {
        q: 'En una auditoría se comprueba que DIST1 manda sus registros a MON1 por UDP 514 y se pregunta qué riesgo tiene. ¿Qué respuesta es correcta según la RFC 5426?',
        choices: [
          'Ninguno: UDP 514 confirma cada mensaje con un acuse, igual que TCP',
          'Que los mensajes pueden perderse sin aviso, sobre todo con congestión',
          'Que UDP 514 obliga a cifrar con DTLS, y DIST1 no tiene certificado',
          'Que la RFC 5426 limita cada mensaje a 480 octetos y el receptor trunca el resto',
        ],
        answer: 1,
        explain:
          'La RFC 5426 avisa de que los datagramas pueden perderse en tránsito sin ninguna señal, por congestión, corrupción o fragmentación, y de que eso puede tener consecuencias de seguridad. Para tener entrega fiable y cifrado se usa TLS en TCP 6514 (RFC 5425). Los 480 octetos son el mínimo que todo receptor debe aceptar según la RFC 5424, no un límite que trunque los mensajes.',
      },
    },
    { t: 'h', text: 'Flujos: NetFlow e IPFIX' },
    {
      t: 'p',
      md: 'Un contador de SNMP dice que por la interfaz han pasado 50 Mbit/s; no dice **de quién a quién**. Para eso están los **flujos**. La RFC 7011 define un **flujo** como el conjunto de paquetes que pasan por un punto de observación durante un intervalo y comparten ciertas propiedades; esas propiedades son la **clave de flujo** (*flow key*). La norma deja la clave configurable; la habitual es la **quíntupla**: dirección de origen y de destino, puertos de origen y de destino y protocolo, a veces con la interfaz o el tipo de servicio. El **exportador** (*exporter*, aquí el conmutador o el encaminador) mantiene una caché de flujos y, cuando un flujo termina o caduca, envía un **registro** con sus contadores al **colector** (*collector*). Para no saturarse con enlaces muy rápidos, el exportador puede hacer **muestreo**: mirar uno de cada N paquetes y extrapolar, a costa de perder flujos pequeños.',
    },
    {
      t: 'p',
      md: 'Las versiones conviene tenerlas claras. **NetFlow v5** es un formato de Cisco de campos **fijos** y solo IPv4, sin RFC. **NetFlow v9** (RFC 3954, de 2004, **informativa**) introdujo las **plantillas** (*templates*): el exportador describe primero qué campos manda, lo que permite IPv6 y campos nuevos; viaja normalmente por **UDP** y la RFC no fija ningún puerto. **IPFIX** (*IP Flow Information Export*, RFC 7011, **STD 77**) es el estándar del IETF que nace de v9: su cabecera lleva el número de versión **10**, sus campos son «elementos de información» registrados en la IANA y su transporte obligatorio de implementar es **SCTP** con la extensión parcialmente fiable (PR-SCTP); **UDP y TCP son opcionales** (MAY). El colector escucha por defecto en el **4739** y, con TLS o DTLS, en el **4740**. Lo que un flujo normalmente **no** trae es el **contenido**: lleva datos de las cabeceras y contadores. El registro de la IANA tiene elementos opcionales para exportar trozos del paquete, como `ipPayloadPacketSection` (314), pero no es lo habitual.',
    },
    {
      t: 'code',
      lang: 'text',
      title: 'MON1 decodifica un registro IPFIX exportado por DIST1 (UDP 4739)',
      text: `Mensaje IPFIX  versión 10 · exportador 10.20.99.2 · dominio de observación 1
Plantilla 256 ->
  sourceIPv4Address         (8)    10.20.10.143
  destinationIPv4Address    (12)   10.20.72.50
  sourceTransportPort       (7)    51544
  destinationTransportPort  (11)   8080
  protocolIdentifier        (4)    6  (TCP)
  octetDeltaCount           (1)    48211337
  packetDeltaCount          (2)    35102
  flowStartMilliseconds     (152)  2026-11-30 09:02:11.480
  flowEndMilliseconds       (153)  2026-11-30 09:07:56.902

Lectura: el puesto 10.20.10.143 envió unos 48 MB al proxy 10.20.72.50:8080 en algo
menos de 6 minutos; la respuesta del proxy va en otro registro. El contador SNMP solo
habría mostrado que subió el tráfico; el flujo dice quién, hacia dónde y por qué puerto.
(Entre paréntesis, el número del elemento de información en el registro de la IANA.)`,
    },
    {
      t: 'check',
      q: {
        q: 'De madrugada, el contador SNMP del enlace de salida del CPD muestra dos horas y media de tráfico sostenido hacia Internet. ¿Qué fuente permite saber qué servidor lo envió y a qué dirección y puerto?',
        choices: [
          'Los traps SNMP del encaminador, que incluyen las direcciones de cada sesión',
          'Los registros de flujo exportados a MON1, con origen, destino, puertos y octetos',
          'El valor de sysUpTime del encaminador, que marca cuándo empezó la transferencia',
          'Los mensajes syslog de severidad Debug, que copian el contenido de los paquetes IP',
        ],
        answer: 1,
        explain:
          'Los flujos resumen cada conversación por su clave (direcciones, puertos y protocolo) con sus octetos, paquetes y marcas de inicio y fin: justo lo que falta. Los contadores y traps de SNMP dan totales y sucesos del equipo, no conversaciones; sysUpTime solo cuenta el tiempo desde el reinicio de la gestión, y syslog cuenta eventos, no copia el contenido del tráfico.',
      },
    },
    {
      t: 'links',
      title: 'Lo que ya está explicado en otras lecciones',
      items: [
        { label: 'NTP y la hora: por qué los registros necesitan una hora común (lección op3m4)', href: '/learn/op3m4' },
        { label: 'Las medidas del anexo II del ENS, entre ellas op.exp.8 Registro de la actividad (lección op6m3)', href: '/learn/op6m3' },
        { label: 'La red de gestión: la VLAN 99, dentro de banda (lección op2m1)', href: '/learn/op2m1' },
      ],
    },
    {
      t: 'links',
      title: 'Fuentes primarias',
      items: [
        { label: 'RFC 3411: arquitectura de SNMP y niveles de seguridad', href: 'https://www.rfc-editor.org/rfc/rfc3411' },
        { label: 'RFC 3414: USM (User-based Security Model)', href: 'https://www.rfc-editor.org/rfc/rfc3414' },
        { label: 'RFC 3416: operaciones (PDU) de SNMP', href: 'https://www.rfc-editor.org/rfc/rfc3416' },
        { label: 'RFC 7860: HMAC con SHA-256 y SHA-512 en USM', href: 'https://www.rfc-editor.org/rfc/rfc7860' },
        { label: 'RFC 2863: la MIB de interfaces y los contadores de 64 bits', href: 'https://www.rfc-editor.org/rfc/rfc2863' },
        { label: 'RFC 5424: el protocolo syslog', href: 'https://www.rfc-editor.org/rfc/rfc5424' },
        { label: 'RFC 5425: syslog sobre TLS', href: 'https://www.rfc-editor.org/rfc/rfc5425' },
        { label: 'RFC 7011: IPFIX', href: 'https://www.rfc-editor.org/rfc/rfc7011' },
      ],
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Lo que se confunde a menudo',
      md: '**Puertos:** SNMP **UDP 161** el agente y **UDP 162** las notificaciones; SNMP sobre TLS/DTLS **10161/10162** (RFC 6353); syslog **UDP 514** (RFC 5426) y **TCP 6514** con TLS (RFC 5425); IPFIX **4739**, y **4740** con TLS o DTLS. **OID:** mib-2 = **1.3.6.1.2.1**; sysUpTime en **centésimas de segundo**. **Contadores:** ifInOctets es de 32 bits y a 1 Gbit/s da la vuelta en 34 s; **ifHCInOctets** es de 64 bits. **GetBulk** no existe en SNMPv1. **Trap** sin confirmar; **inform** con Response (confirmado, pero sin garantía absoluta). **Comunidades** de v1 y v2c en claro. **Niveles** (RFC 3411): noAuthNoPriv, authNoPriv, **authPriv**; USM es la RFC 3414, **VACM** la 3415; AES-128 por la 3826, **SHA-256 obligatorio** y SHA-512 recomendado por la 7860. **PRI** = facilidad × 8 + severidad (0 a 191); severidades **0 Emergency a 7 Debug**; facilidades 0 a 23, **local0–local7 = 16–23**. **RFC 3164** es informativa y obsoleta (sin año ni zona en la fecha). **NetFlow v9** (RFC 3954) es **informativa**; **IPFIX** (RFC 7011) es **STD 77**, versión **10**, SCTP obligatorio de implementar y UDP/TCP opcionales.',
    },
  ],
  quiz: [
    {
      id: 'op3m6q1',
      domain: 'Servicios de red',
      prompt:
        'Hay que abrir en el cortafuegos del CPD el tráfico de SNMP entre MON1 (10.20.72.65) y los equipos de la VLAN 99, sin TLS. ¿Qué puertos usa SNMP según la RFC 3417?',
      choices: [
        'UDP 161 para las peticiones al agente y UDP 162 para los traps e informs',
        'UDP 162 para las peticiones al agente y UDP 161 para los traps e informs',
        'TCP 161 para las peticiones y TCP 162 para los traps, por ser fiables',
        'UDP 514 para las peticiones al agente y UDP 162 para los traps e informs',
      ],
      answer: 0,
      choiceExplanations: [
        'Las solicitudes del gestor llegan al agente por UDP 161. Cuando MON1 recibe notificaciones, tanto traps como informs, el puerto de destino habitual es UDP 162.',
        'Aparecen los dos números esperados, pero intercambiados. Pregunta en qué equipo termina la consulta antes de asignar el puerto.',
        'Conservar los números no basta si cambia el transporte. La correspondencia de la RFC 3417 que se plantea aquí utiliza datagramas UDP.',
        'El 162 identifica correctamente al receptor de notificaciones. El 514 está asociado al envío tradicional de registros syslog por UDP, otra función del sistema de supervisión.',
      ],
      explain:
        'Dibuja dos flechas con distinto destino. En una consulta, MON1 pide un dato al equipo. En una notificación, el equipo informa a MON1. La RFC 3417 recomienda los puertos de escucha según el papel de cada receptor.',
    },
    {
      id: 'op3m6q2',
      domain: 'Servicios de red',
      prompt:
        'Una auditoría encuentra que los conmutadores de planta responden a SNMPv2c con la comunidad «public» y aceptan SetRequest con «private». ¿Cuál es el problema principal?',
      choices: [
        'SNMPv2c no admite SetRequest, así que la comunidad «private» no hace nada',
        'Las comunidades viajan en claro: quien capture una petición puede reutilizarlas',
        'Las comunidades van cifradas con DES, que hoy se considera un algoritmo muy débil',
        'SNMPv2c solo funciona en UDP 162, lo que expone los traps a cualquier equipo',
      ],
      answer: 1,
      explain:
        'En SNMPv1 y SNMPv2c la comunidad es una palabra que viaja en claro en cada mensaje: capturarla basta para leer y, con la de escritura, cambiar la configuración. Pensar que van cifradas con DES tienta porque DES aparece en SNMPv3 (USM, RFC 3414), pero las comunidades no se cifran con nada. SNMPv2c sí admite SetRequest, y las peticiones van al 161.',
    },
    {
      id: 'op3m6q3',
      domain: 'Servicios de red',
      prompt:
        'El Consorcio exige SNMPv3 con autenticación y cifrado. Descarta los algoritmos originales de la RFC 3414 y exige que cada algoritmo esté definido en la RFC que se cita junto a él. ¿Qué configuración cumple ambos requisitos?',
      choices: [
        'Nivel authNoPriv con HMAC-SHA-256 (RFC 7860) y AES-128 (RFC 3826)',
        'Nivel authPriv con HMAC-MD5-96 y DES-CBC, los de la RFC 3414 original',
        'Nivel authPriv con HMAC-SHA-256 (RFC 7860) y AES-128 (RFC 3826)',
        'Nivel authPriv con HMAC-SHA-256 (RFC 7860) y AES-256 (RFC 3826)',
      ],
      answer: 2,
      choiceExplanations: [
        'authNoPriv permite verificar autenticidad e integridad sin confidencialidad. Aunque se mencione AES entre las capacidades disponibles, ese nivel deja los datos sin cifrar.',
        'La combinación original de la RFC 3414 puede proporcionar autenticación y privacidad. El requisito que la descarta es la exclusión expresa de esos algoritmos, no la ausencia de cifrado.',
        'authPriv activa las dos protecciones. La RFC 7860 define el protocolo basado en HMAC con SHA-256 y autenticador de 192 bits. La RFC 3826 especifica AES en modo CFB con clave de 128 bits.',
        'El tamaño de clave puede parecer preferible, pero la RFC 3826 especifica una clave de 128 bits. Que un fabricante ofrezca AES-256 no permite atribuir esa variante a dicho documento.',
      ],
      explain:
        'Revisa por separado el nivel de protección del mensaje y los protocolos elegidos. Que un equipo admita AES no implica que lo use en todos los mensajes. Además, hay que comprobar la variante exacta que define cada documento.',
    },
    {
      id: 'op3m6q4',
      domain: 'Servicios de red',
      prompt: '¿Qué diferencia a un inform de un trap en SNMP?',
      choices: [
        'El inform lo envía el gestor al agente; el trap, el agente al gestor',
        'El trap usa el puerto 162 y el inform el 161, porque este espera respuesta',
        'El inform solo existe en SNMPv1; en SNMPv3 se sustituyó por el trap',
        'El receptor del inform contesta con una Response; el trap no se confirma',
      ],
      answer: 3,
      choiceExplanations: [
        'El sentido del envío puede ser el mismo para ambas notificaciones. Un equipo puede informar al gestor de un cambio mediante cualquiera de las dos.',
        'Ambas pueden dirigirse al receptor de notificaciones en UDP 162. La confirmación se distingue por el tipo de mensaje intercambiado y no por trasladar el aviso al puerto de consultas.',
        'La versión inicial de SNMP ya contemplaba traps. Los informs son posteriores y pueden coexistir con traps en SNMPv3.',
        'Al recibir un inform, el destinatario contesta con una Response. Si esa respuesta se pierde, el emisor puede quedarse sin confirmación aunque el aviso haya llegado.',
      ],
      explain:
        'Cuenta los mensajes del intercambio normal cuando el aviso llega a destino. Un trap termina con la notificación. Un inform añade una respuesta del receptor. Confirmar la recepción no demuestra que alguien haya resuelto el problema comunicado.',
    },
    {
      id: 'op3m6q5',
      domain: 'Servicios de red',
      prompt: 'MON1 recibe un mensaje syslog que empieza por «<134>1». Según la RFC 5424, ¿qué facilidad y qué severidad indica?',
      choices: [
        'Facilidad 13 (log audit) y severidad 4 (Warning)',
        'Facilidad 16 (local0) y severidad 6 (Informational)',
        'Facilidad 6 (line printer) y severidad 6 (Informational)',
        'Facilidad 16 (local0) y severidad 5 (Notice)',
      ],
      answer: 1,
      choiceExplanations: [
        'Separar la última cifra decimal parece natural. Sin embargo, al reconstruir la prioridad se obtiene 13 × 8 + 4 = 108, distinto del valor recibido.',
        'El cociente entero es 16 y el resto es 6, porque 16 × 8 = 128 y 134 − 128 = 6. La tabla asigna 16 a local0 y 6 a Informational.',
        'El resto 6 sí identifica la severidad. Repetirlo como facilidad produciría 6 × 8 + 6 = 54. Para la facilidad necesitas el cociente.',
        'La facilidad local0 está bien identificada. Con Notice el valor sería 128 + 5 = 133. Una unidad de diferencia cambia la severidad sin cambiar de facilidad.',
      ],
      explain:
        'El número entre ángulos es la prioridad. El 1 que viene después indica la versión del formato y queda fuera del cálculo. Hay ocho valores posibles de severidad, así que divide 134 entre 8 y conserva el resto.',
    },
    {
      id: 'op3m6q6',
      domain: 'Servicios de red',
      prompt: 'El Consorcio quiere que los registros de DIST1 y DIST2 lleguen a MON1 cifrados, autenticados y sin perderse por congestión. ¿Qué transporte normalizado de syslog corresponde?',
      choices: [
        'UDP 514 según la RFC 5426, porque es el único transporte de syslog que está normalizado',
        'TCP 514 con el formato BSD de la RFC 3164, que confirma cada mensaje recibido',
        'TLS sobre TCP 6514 según la RFC 5425, con cada mensaje precedido de su longitud',
        'TLS sobre TCP 10162 según la RFC 6353, el puerto de las notificaciones seguras',
      ],
      answer: 2,
      choiceExplanations: [
        'La RFC 5426 sí normaliza syslog sobre UDP. Un datagrama perdido no se retransmite por iniciativa de UDP y esa correspondencia no aporta por sí sola el canal protegido que se pide.',
        'Una confirmación de TCP se refiere a bytes recibidos. El formato BSD no convierte esa confirmación en un justificante de almacenamiento ni añade cifrado.',
        'El puerto predeterminado de syslog sobre TLS es TCP 6514. La longitud permite delimitar cada mensaje dentro del flujo de bytes. Si se exige conservarlos todos, también hay que considerar qué ocurre cuando falla la conexión.',
        'El número 10162 corresponde a notificaciones de SNMP con transporte seguro. Que el mismo servidor reciba registros y notificaciones no hace intercambiables sus protocolos.',
      ],
      explain:
        'Separa transporte, protección del canal y entrega a la aplicación. TCP gestiona congestión y retransmisiones, y TLS permite autenticar a los extremos y cifrar el tráfico. La sección 6.3 de la RFC 5425 advierte que esto no garantiza que el colector conserve todos los mensajes.',
    },
    {
      id: 'op3m6q7',
      domain: 'Servicios de red',
      prompt: 'Según la RFC 7011, ¿qué transporte debe implementar todo exportador y colector IPFIX conforme, y en qué puerto escucha por defecto el colector?',
      choices: [
        'UDP, obligatorio igual que en NetFlow v9; el colector escucha en el 2055',
        'TCP, obligatorio por ser fiable; el colector escucha en el 4740',
        'UDP, obligatorio por ser ligero; el colector escucha en el 162',
        'SCTP con PR-SCTP, obligatorio; UDP y TCP son opcionales; puerto 4739',
      ],
      answer: 3,
      choiceExplanations: [
        'Reconocer una convención de NetFlow no permite deducir la norma de IPFIX. Un exportador puede ofrecer UDP sin que todos estén obligados a hacerlo.',
        'TCP aporta entrega fiable y puede implementarse. El puerto 4740 se reserva para transporte protegido, mientras que la pregunta pide el puerto ordinario.',
        'Que UDP tenga poco coste no le concede carácter obligatorio. El 162 identifica además al receptor habitual de notificaciones SNMP, no al colector IPFIX.',
        'La implementación debe admitir SCTP con la extensión de fiabilidad parcial. Puede ofrecer también TCP o UDP. El puerto habitual de recepción de IPFIX sin protección adicional es 4739.',
      ],
      explain:
        'Distingue lo que todo producto conforme debe saber hacer de lo que se utiliza en un despliegue. La sección 10.1 de la RFC 7011 especifica tanto la compatibilidad obligatoria como los puertos predeterminados del colector.',
    },
    {
      id: 'op3m6q8',
      domain: 'Servicios de red',
      prompt:
        'El enlace de una oficina comarcal va al 95 % según los contadores SNMP que lee MON1. ¿Qué aportan los registros de flujo que esos contadores no dan?',
      choices: [
        'El reparto del tráfico por origen, destino, puertos y protocolo de cada conversación',
        'El contenido de los paquetes, para ver qué archivos se están descargando por el enlace',
        'Una medida más exacta del total de octetos, porque los flujos nunca usan muestreo',
        'La temperatura y el estado de las fuentes del encaminador, que no están en la MIB',
      ],
      answer: 0,
      choiceExplanations: [
        'Si la plantilla incluye direcciones, puertos, protocolo y volumen, se pueden agrupar los registros y comparar cuánto aporta cada comunicación al total. Los campos disponibles dependen de la plantilla.',
        'Un registro de flujo habitual resume características y cantidades. Que dos equipos hayan intercambiado muchos octetos no identifica por sí solo el archivo transferido.',
        'El muestreo y las pérdidas de registros pueden afectar a la estimación por flujos. Para el total de la interfaz sigue siendo útil comparar los contadores de octetos.',
        'La temperatura y la alimentación describen el estado físico del equipo. Pueden existir objetos de gestión para esos sensores, pero no explican el reparto del tráfico entre comunicaciones.',
      ],
      explain:
        'Distingue dos preguntas de capacidad. La diferencia entre dos lecturas del contador indica cuánto tráfico pasó por la interfaz durante el intervalo. Para saber cómo se distribuyó ese volumen hacen falta datos desglosados del mismo periodo.',
    },
  ],
};
