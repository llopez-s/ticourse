import type { Module } from '../lib/types';

export const S1M6: Module = {
  id: 's1m6',
  sectionId: 's1',
  title: 'Las fuentes de datos del analista',
  minutes: 16,
  objectives: [
    'Clasificar indicadores como atomic, computed o behavioral y situarlos en su ciclo revealed → matured → utilized',
    'Elegir la fuente que responde a cada pregunta (flujos, proxy, DNS, Zeek, captura de paquetes, SIEM, EDR, Sysmon) y decir qué no ve cada una',
    'Explicar qué registra un flujo NetFlow/IPFIX y por qué no contiene el contenido del tráfico',
    'Correlacionar fuentes en un SIEM sin caer en las marcas de tiempo incoherentes',
    'Leer los eventos de host que más usa CTI (Sysmon 1, 3 y 22; evento 4688 de Windows) y sus límites por defecto',
    'Priorizar la recogida de datos volátiles en un equipo encendido',
  ],
  blocks: [
    {
      t: 'p',
      md: 'Los requisitos son preguntas; esta lección va de dónde salen las respuestas. Cada fuente registra **una parte** de lo que pasa. Saber qué pregunta responde cada una, y cuál no, te deja pedir el dato correcto y decir en el informe qué no se pudo ver.',
    },
    {
      t: 'callout',
      kind: 'story',
      title: 'Operación VELVET CICADA: de dónde salió lo que sabes',
      md: 'Lo que Meridian sabe de `ENG-WS-041` sale de fuentes internas: el EDR registró la cadena de procesos del 2 de marzo y el SOC vio después el beacon HTTPS a `update-svc-cdn.com`. En el **Collection Management Framework** (CMF) de S3M1, el EDR guarda 90 días y el proxy/netflow, 30.',
    },

    { t: 'h', text: 'Indicadores: qué son y de qué tipo' },
    {
      t: 'p',
      md: 'Hutchins, Cloppert y Amin, en el paper de Lockheed Martin que presentó la **Intrusion Kill Chain**, definen un **indicator** como cualquier información que describe objetivamente una intrusión: algo observable y comprobable, no una opinión. Lo reparten en tres tipos.',
    },
    {
      t: 'table',
      headers: ['Tipo', 'Qué es', 'Ejemplos del paper'],
      rows: [
        ['**Atomic**', 'No se puede descomponer sin perder su sentido', 'Dirección IP, dirección de correo, identificador de vulnerabilidad (CVE)'],
        ['**Computed**', 'Se obtiene calculándolo a partir de los datos del incidente', 'Hash de un fichero, expresión regular'],
        ['**Behavioral**', 'Combinación de otros indicadores, a menudo con lógica', 'Un patrón que une varios atómicos y computados'],
      ],
    },
    {
      t: 'p',
      md: 'Los autores describen también un **ciclo de vida del indicador**: **revealed** (se descubre, por ejemplo al analizar una intrusión), **matured** (se convierte en algo utilizable: firma, regla, consulta) y **utilized** (se usa para detectar o bloquear). Al usarlo aparecen intrusiones relacionadas que revelan indicadores nuevos, y el ciclo vuelve a empezar. No lo confundas con el ciclo creación → despliegue → envejecimiento → retirada de S3, que trata de cuánto vive un indicador en una blocklist.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: los indicadores del beacon de Meridian',
      md: 'La IP del C2, `185.220.x.x`, es **atomic**. El hash del loader es **computed**, igual que una expresión regular que reconozca las peticiones del beacon. «Un ejecutable recién escrito en `C:\\ProgramData` que crea una tarea programada y luego conecta por el 443 cada minuto» es **behavioral**: combina varios hechos con lógica. Se *revela* al reconstruir la intrusión, *madura* como consulta en el EDR y se *utiliza* al buscarla en el resto de equipos.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'Trampa típica: tomar la expresión regular por *behavioral* porque «describe un patrón». En Hutchins et al. la regex es **computed**, como el hash. *Behavioral* es la combinación con lógica. Orden del ciclo: **revealed → matured → utilized**.',
    },
    {
      t: 'check',
      q: {
        q: 'In the Hutchins, Cloppert and Amin classification, which of these is an atomic indicator?',
        choices: [
          'The SHA-256 hash of a dropped executable',
          'The email address that sent the spearphish',
          'A regular expression matching beacon URIs',
          'A rule combining a new process and a scheduled task',
        ],
        answer: 1,
        explain:
          'An email address cannot be broken down further and keep its meaning: atomic. Hashes and regular expressions are computed; a combination with logic is behavioral.',
      },
    },

    { t: 'h', text: 'Mapa de fuentes: qué pregunta responde cada una' },
    {
      t: 'p',
      md: 'NIST SP 800-92 define un **log** como el registro de los eventos de los sistemas y redes de una organización, formado por **entradas**, una por evento. NIST SP 800-86 añade la idea clave: ninguna fuente lo ve todo, así que se **correlacionan**. Un IDS liga un evento a un equipo, los logs del equipo lo ligan a una cuenta y el registro del host dice qué hizo esa cuenta.',
    },
    {
      t: 'table',
      headers: ['Fuente', 'Qué registra', 'Pregunta que responde', 'Qué no ve'],
      rows: [
        ['Flujos (NetFlow / IPFIX)', 'IPs, puertos, protocolo, bytes, tiempos', '¿Habló algún equipo con esta IP? ¿Cuánto y cuándo?', 'Normalmente, contenido, URL y nombre de dominio'],
        ['Proxy web', 'Cada petición; suele registrar la URL', '¿Qué URL (o, con HTTPS, qué dominio) pidió este cliente?', 'Lo que no pasa por el proxy'],
        ['DNS (resolutor, Zeek)', 'Consultas y respuestas', '¿Qué equipo resolvió este dominio y a qué IP?', 'Qué proceso preguntó'],
        ['Zeek', 'Logs por protocolo unidos por `uid`', '¿Qué pasó en esta conexión?', 'Lo que no cruza su sensor; no bloquea'],
        ['Captura de paquetes', 'Paquetes completos', '¿Qué decía exactamente el tráfico?', 'Lo antiguo: se guarda poco'],
        ['SIEM', 'Lo que le envían las demás fuentes', '¿Qué relación hay entre eventos de fuentes distintas?', 'Lo que nadie le envía'],
        ['EDR / Sysmon / eventos de Windows', 'Procesos, comandos, ficheros, conexiones por proceso', '¿Qué proceso lo hizo y quién lo lanzó?', 'Equipos sin agente o sin auditoría'],
      ],
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: hasta dónde llega la búsqueda hacia atrás',
      md: 'El 2 de julio de 2026 llega un indicador del ISAC aeroespacial sobre `cdn-sync-status.example`, registrado el 27 de febrero, y lo buscas hacia atrás. Con 90 días, el EDR llega hasta el 3 de abril; con 30, el proxy y el netflow solo hasta el 2 de junio. Del 27 de febrero al 2 de abril no queda ninguna fuente interna. La conclusión no es «no hubo actividad», sino «no hay datos de ese periodo», y el informe lo dice como limitación.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: '«¿Algún equipo habló con X?»: fuentes de red, que ven a todo equipo que cruce el punto de observación. «¿Qué proceso lo hizo?»: solo el host (EDR, Sysmon). No encontrar nada fuera de la retención no prueba nada.',
    },

    { t: 'h', text: 'Flujos: NetFlow e IPFIX' },
    {
      t: 'p',
      md: 'Un **flow record** resume una conversación sin guardarla. El RFC 3954 (NetFlow versión 9, de Cisco) define el flujo como una secuencia **unidireccional** de paquetes con propiedades comunes que pasa por un dispositivo de red. El RFC 7011 (**IPFIX**, IP Flow Information Export) lo define como un conjunto de paquetes que pasa por un **Observation Point** durante un intervalo de tiempo y comparte unas propiedades, las **Flow Keys**.',
    },
    {
      t: 'table',
      headers: ['Concepto', 'Qué es'],
      rows: [
        ['Observation Point', 'Dónde se observan los paquetes (una interfaz de router, por ejemplo)'],
        ['Flow Keys', 'Las propiedades que deciden qué paquetes forman un flujo'],
        ['Exporter', 'Genera los flow records y los envía'],
        ['Collector', 'Los recibe y los guarda para analizarlos'],
      ],
    },
    {
      t: 'p',
      md: 'Estatus, que se pregunta: NetFlow v9 es un RFC **Informational** que documenta el formato de un fabricante; IPFIX es un estándar del IETF (Standards Track, **STD 77**) y su número de versión es uno más que el de NetFlow v9. Los flujos son baratos de guardar y ven a todo equipo cuyo tráfico cruce el punto de observación, tenga agente o no. Su límite: como los logs de cortafuegos y routers, registran fecha, IPs, protocolo, puertos y contadores, **no el contenido**. Eso es el uso habitual: IPFIX tiene elementos opcionales que pueden llevar trozos del paquete o el host y la ruta HTTP (registro de Information Elements de IANA, IE 314 y 460–461), pero se usan poco y no los des por supuestos.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: qué ve un flujo del beacon',
      md: 'El implante de `ENG-WS-041` llama por HTTPS cada 60 segundos, con jitter. En los flujos verás registros desde `ENG-WS-041` hacia `185.220.x.x`, puerto 443, de tamaño parecido y separados un minuto más o menos: esa regularidad ya justifica investigar. No verás el dominio, ni URL, ni qué datos salieron. Y como `185.220.x.x` es un hosting compartido con miles de dominios, otro equipo que hable con esa IP no tiene por qué hablar con el C2.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'Si una opción dice que un flujo típico muestra la URL o el contenido, es falsa: muestra **quién, con quién, cuándo, por qué puerto y cuánto**. Y no digas que IPFIX «es» NetFlow v9: uno es estándar del IETF y el otro, Informational.',
    },
    {
      t: 'check',
      q: {
        q: 'In IPFIX terminology, the router that builds flow records and sends them to the analysis server is the:',
        choices: ['Collector', 'Observation Point', 'Exporter', 'Flow Key'],
        answer: 2,
        explain:
          'The Exporter generates and sends flow records; the Collector receives them. The Observation Point is where packets are observed, and Flow Keys define which packets belong together.',
      },
    },

    { t: 'h', text: 'Proxy y DNS' },
    {
      t: 'p',
      md: 'Un **proxy web** hace las peticiones en nombre del cliente: cliente → proxy y proxy → servidor, **dos conexiones**. Según NIST, los proxies suelen registrar todas las URL que pasan por ellos y, si todo el tráfico web de la red debe atravesarlo, su log es muy valioso: une la máquina que pidió con la dirección completa que pidió. Lo que sale a Internet sin pasar por él, no lo ve.',
    },
    {
      t: 'p',
      md: 'Ojo con HTTPS: si el proxy no descifra TLS, solo ve `CONNECT dominio:443`, es decir, el nombre y el puerto, no la ruta (RFC 9110 §9.3.6: en `CONNECT` el destino es solo host y puerto, y después el proxy reenvía a ciegas). La URL completa solo está en el log si la petición iba en claro o si el proxy inspecciona TLS.',
    },
    {
      t: 'p',
      md: 'Ejemplo de campos: el formato nativo del `access.log` de Squid (proxy de código abierto) guarda `time` (marca Unix en segundos UTC con milisegundos), `elapsed` (duración), `remotehost` (cliente), `code/status`, `bytes`, `method`, `URL`, `rfc931` (usuario), `peerstatus/peerhost` (servidor al que se pidió) y `type` (tipo de contenido).',
    },
    {
      t: 'code',
      lang: 'text',
      title: 'Una línea de access.log de Squid (ejemplo ilustrativo, otro caso)',
      text: `1731398440.512    245 10.1.20.15 TCP_MISS/200 48213 GET http://descargas.example/manual.zip - HIER_DIRECT/198.51.100.7 application/zip
# time         elapsed remotehost code/status bytes method URL  rfc931 peerstatus/peerhost type`,
    },
    {
      t: 'p',
      md: 'El **DNS** traduce nombres a direcciones. El log del resolutor, o el `dns.log` de Zeek, guarda la consulta (`query`), su tipo (`qtype_name`), el código de respuesta (`rcode_name`), las respuestas (`answers`) y sus TTL. Dice **qué equipo** resolvió un dominio, no **qué proceso** lo pidió. Eso lo da el host: el evento **22 de Sysmon** registra la consulta DNS con el proceso que la hizo.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: del dominio al proceso',
      md: 'Ejemplo ilustrativo, otro caso: el resolutor muestra que `FIN-WS-07` consultó un dominio sospechoso. Ya sabes *qué equipo*. Si ese equipo registra el evento 22 de Sysmon, la misma consulta te da el proceso; con él vas a su evento 1 y obtienes línea de comandos y padre.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'URL completa de una petición web en claro (o con un proxy que inspecciona TLS): **log del proxy**. Qué equipo resolvió un dominio: **log DNS**. Qué proceso hizo esa consulta: **Sysmon 22**. El distractor habitual es el flujo, que no ve URL ni nombre de dominio.',
    },
    {
      t: 'check',
      q: {
        q: 'With a forward web proxy in place, how does a client request reach the web server?',
        choices: [
          'Through two connections: client-proxy, proxy-server',
          'Directly, while the proxy copies the packets',
          'Through the DNS resolver, which relays the request',
          'Through a tunnel the firewall builds for each client',
        ],
        answer: 0,
        explain:
          'The proxy makes the request on behalf of the client, so there is one connection from the client to the proxy and another from the proxy to the server. That is why its log can tie each client to what it asked for.',
      },
    },

    { t: 'h', text: 'Zeek y la captura de paquetes' },
    {
      t: 'p',
      md: '**Zeek** es, según su documentación, un analizador de tráfico de red **pasivo** y de código abierto: mira una copia del tráfico y no puede bloquear, descartar ni modificar nada por sí mismo; como mucho, sus scripts piden a un cortafuegos o a un switch que lo haga a través de su API. Escribe **logs estructurados** (TSV o JSON), uno por actividad: `conn.log`, `dns.log`, `http.log`, `ssl.log`, `files.log`, `x509.log`, `notice.log`, `weird.log`… No es un IDS de firmas clásico; para eso su documentación remite a Snort o Suricata.',
    },
    {
      t: 'p',
      md: 'Lo que une sus logs es el **`uid`**, un identificador único que Zeek asigna a cada conexión y repite en los demás logs de esa conexión. El `conn.log` trae `ts`, `uid`, `id.orig_h` y `id.resp_h` (IPs), `id.resp_p` (puerto destino), `proto`, `service`, `duration`, bytes de cada lado, `conn_state` e `history`. Historia: Vern Paxson creó la primera versión en 1995 en el Lawrence Berkeley National Laboratory con el nombre **Bro**; en otoño de 2018 pasó a llamarse Zeek, y la 3.0 (2019) fue la primera con ese nombre.',
    },
    {
      t: 'code',
      lang: 'text',
      title: 'El mismo uid en dos logs de Zeek (ejemplo ilustrativo, otro caso, campos recortados)',
      text: `dns.log   ts=1731398431.20  uid=CwX4f21Qm9sUeV7kAb  query=descargas.example  qtype_name=A  rcode_name=NOERROR  answers=198.51.100.7
conn.log  ts=1731398431.20  uid=CwX4f21Qm9sUeV7kAb  id.orig_h=10.1.20.15  id.resp_h=10.1.0.53  id.resp_p=53  proto=udp  service=dns`,
    },
    {
      t: 'p',
      md: 'La **captura de paquetes** completa (**PCAP**, el formato habitual de esos ficheros) la hacen los *sniffers* y analizadores de protocolos: guardan los paquetes enteros, con su contenido. Es la fuente más rica y la más cara de guardar, así que suele conservarse poco tiempo o solo en puntos concretos.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'Zeek **no bloquea**. El campo que une `dns.log` o `http.log` con `conn.log` es el **`uid`**, no la IP ni la hora. La fuente que ve el contenido es la captura de paquetes, y lo paga con retención corta.',
    },
    {
      t: 'check',
      q: {
        q: 'A colleague proposes deploying Zeek on the perimeter to block connections to a known C2 domain. What is the main problem?',
        choices: [
          'Zeek only reads saved capture files, never live traffic',
          'Zeek logs only IP addresses, never domain names',
          'Zeek is passive and cannot block or drop traffic',
          'Zeek requires an agent on every workstation',
        ],
        answer: 2,
        explain:
          'Zeek watches a copy of the traffic and writes logs; it cannot directly block, drop or modify packets. Blocking needs an inline control (Zeek scripts can at most ask a firewall to do it). Zeek does analyze live traffic and records names in dns.log, and it needs no host agent.',
      },
    },

    { t: 'h', text: 'SIEM y repositorios de logs' },
    {
      t: 'p',
      md: 'Un **SIEM** (Security Information and Event Management) centraliza los logs: según SP 800-92, servidores que los analizan y bases de datos que los guardan. Llegan **con agente** (un programa en el equipo los filtra, agrega y normaliza y los envía) o **sin agente** (el SIEM los recibe o recoge sin instalar nada en el equipo). Por el camino se **filtran**, se **agregan** (entradas iguales se agrupan) y se **normalizan** a un formato común para poder comparar campos.',
    },
    {
      t: 'p',
      md: 'SP 800-92 avisa de los problemas: formatos distintos, mucho volumen y, sobre todo, **marcas de tiempo incoherentes**. Si los relojes no están sincronizados, el orden aparente miente. Su ejemplo: un evento del equipo A *parece* ocurrir 45 segundos antes que otro de B, cuando ocurrió dos minutos después. Por eso se sincronizan los relojes y se normaliza la zona horaria (UTC) antes de montar una línea de tiempo.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: el orden que no cuadra',
      md: 'En Meridian, las cabeceras del correo del 2 de marzo llevan hora UTC (09:41), pero la cadena del EDR en `ENG-WS-041` está anotada «mismo día», sin zona. Antes de decir cuántos minutos pasaron entre la entrega y la ejecución hay que saber en qué zona registra cada fuente y si sus relojes estaban sincronizados. Hasta entonces, solo es defendible el orden dentro de cada fuente.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'Dos logs contradicen el orden de los hechos: lo **primero** es comprobar sincronización de relojes y zona horaria. Cambiar la hipótesis del ataque o descartar una fuente sin mirar eso es el distractor.',
    },
    {
      t: 'check',
      q: {
        q: 'In agentless log collection for a SIEM, how do the logs reach the SIEM?',
        choices: [
          'Through a program on each host that filters them first',
          'Only from manual exports that an analyst uploads',
          'Only through packet captures taken on the network',
          'The SIEM receives or pulls them, with no host software',
        ],
        answer: 3,
        explain:
          'Agentless collection means the SIEM server receives or retrieves data from each host without special software installed there. A host program that filters and forwards logs is the agent-based model.',
      },
    },

    { t: 'h', text: 'El host: EDR, Sysmon y eventos de Windows' },
    {
      t: 'p',
      md: 'Las fuentes de red ven conversaciones; las de host ven **quién** dentro del equipo. Un **EDR** (Endpoint Detection and Response), según la descripción genérica de un fabricante (IBM), recoge datos de forma continua de todos los endpoints (procesos, cambios de configuración, conexiones de red, descargas, comportamiento) y busca en ellos indicadores de compromiso y de ataque.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: lo que solo vio el host',
      md: 'La cadena de `ENG-WS-041` del 2 de marzo (el LNK, el PowerShell oculto, el ejecutable escrito en `C:\\ProgramData`, la tarea programada y el primer beacon) es dato de host: los flujos solo habrían visto la conexión al 443. Que el beacon saliera de `winhlp.exe`, el ejecutable que escribió el PowerShell, solo lo dice el EDR.',
    },
    {
      t: 'p',
      md: '**Sysmon** (Microsoft Sysinternals) es un servicio y controlador de Windows que escribe eventos en el registro de eventos, con hora UTC. No analiza nada ni se oculta: registra lo que su configuración le pide y el análisis lo hace otra herramienta. Sigue cada proceso con el **`ProcessGuid`**, único aunque Windows reutilice el identificador de proceso.',
    },
    {
      t: 'table',
      headers: ['Evento de Sysmon', 'Qué registra'],
      rows: [
        ['**1** Process creation', 'Línea de comandos del proceso y de su padre; hash (SHA-1 por defecto, también MD5 o SHA-256)'],
        ['**3** Network connection', 'Conexión de red **ligada al proceso**; **desactivado por defecto**'],
        ['**11** FileCreate', 'Ficheros creados o sobrescritos'],
        ['**12–14** Registry', 'Cambios en claves y valores del registro'],
        ['**22** DNSEvent', 'Consulta DNS con el proceso que la hizo'],
      ],
    },
    {
      t: 'p',
      md: 'Sin Sysmon, Windows tiene el evento **4688** («A new process has been created», subcategoría *Audit Process Creation*). Su campo *Process Command Line* existe desde Windows 8.1 / Server 2012 R2 pero **está vacío por defecto**: solo se rellena si se activa la política «Include command line in process creation events».',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'Conexión de red ↔ proceso: Sysmon **3**, que no está activo si la configuración no lo pide. Consulta DNS ↔ proceso: Sysmon **22**. 4688 sin línea de comandos: lo más probable es que la política no esté activada, no un fallo del SIEM.',
    },
    {
      t: 'check',
      q: {
        q: 'Flow records show a workstation sending regular traffic to an external IP on port 443. Which Sysmon event would tie that traffic to the program that opened it, if enabled in the configuration?',
        choices: ['Event 1', 'Event 3', 'Event 11', 'Event 22'],
        answer: 1,
        explain:
          'Event 3 records network connections together with the process; it is off by default. Event 1 is process creation, 11 is file creation, and 22 links DNS queries (not connections) to processes.',
      },
    },

    { t: 'h', text: 'Forense del host y volatilidad' },
    {
      t: 'p',
      md: 'En un equipo encendido, el orden de recogida importa. NIST SP 800-86 llama **datos volátiles** a los que se pierden al apagar: memoria, configuración y conexiones de red activas, procesos en ejecución. Por eso suelen ir **primero**, antes que los no volátiles (el disco), que sobreviven al apagado. Para CTI, la memoria y los procesos dicen qué corría y con qué parámetros; las conexiones, con quién hablaba; el disco, qué se escribió y cuándo. Todo se correlaciona con las fuentes de red y el SIEM en una **línea de tiempo**.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Ejemplo resuelto: el beacon que desaparece al apagar',
      md: 'Ejemplo ilustrativo sobre un equipo como `ENG-WS-041` con el implante vivo: la conexión activa al C2 y el proceso en memoria solo existen mientras está encendido. Si alguien lo apaga antes de recoger nada, se pierden; el ejecutable y la tarea programada siguen en disco, pero sin la foto de lo que estaba pasando.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Nota de examen',
      md: 'Regla con fuente: **volátil antes que no volátil**. «Apagar y luego hacer la imagen del disco» como primer paso en un equipo vivo es la trampa.',
    },

    { t: 'h', text: 'Lo esencial' },
    {
      t: 'list',
      items: [
        '**Indicadores**: atomic (IP, correo, CVE), computed (hash, regex), behavioral (combinación con lógica); ciclo revealed → matured → utilized.',
        '**Flujos**: quién, con quién, cuándo, puerto y cuánto; nunca contenido. NetFlow v9 = RFC 3954, Informational; IPFIX = RFC 7011, estándar IETF (STD 77).',
        '**Proxy**: dos conexiones; suele registrar cada URL. **DNS**: qué equipo resolvió qué; el proceso, con Sysmon 22.',
        '**Zeek**: pasivo, no bloquea; logs unidos por `uid`; antes Bro. **PCAP**: todo el contenido, poca retención.',
        '**SIEM**: centraliza, filtra, agrega, normaliza; con o sin agente. Orden imposible: primero relojes y zonas.',
        '**Host**: Sysmon 1 (proceso), 3 (conexión, desactivado por defecto), 22 (DNS); 4688 sin línea de comandos salvo política.',
        '**Forense**: volátil antes que disco. Fuera de la retención no hay datos, y se dice.',
      ],
    },
  ],
  quiz: [
    {
      id: 's1m6q1',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-5'],
      prompt:
        'An analyst writes a regular expression that matches the URI pattern of a beacon. In the Hutchins, Cloppert and Amin model, what type of indicator is it?',
      choices: ['Atomic', 'Computed', 'Behavioral', 'Strategic'],
      answer: 1,
      choiceExplanations: [
        'A literal address can be used as one observed value. The expression instead describes a pattern that can match several observed values.',
        'Hutchins, Cloppert and Amin explicitly include regular expressions alongside hashes. The analyst has derived a test for matching data.',
        'The word beacon suggests behaviour, but the expression tests a URI. A relationship between multiple observations, such as a recurring sequence, would support a behavioural description.',
        'Strategic intelligence can inform a decision about exposure. It describes the level of a judgement rather than how this technical indicator was derived.',
      ],
      explain:
        'Classify the object the analyst produced. In the model named here, a regular expression derived from examples is a computed indicator. Describing the activity that generated the examples would answer a different question.',
    },
    {
      id: 's1m6q2',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'From one intrusion, Meridian has: (1) the C2 IP address, (2) the SHA-256 hash of the loader, and (3) "a newly written executable that creates a scheduled task and then connects out every minute". Which classification is BEST?',
      choices: [
        '(1) atomic, (2) computed, (3) behavioral',
        '(1) atomic, (2) atomic, (3) computed',
        '(1) computed, (2) computed, (3) behavioral',
        '(1) atomic, (2) behavioral, (3) behavioral',
      ],
      answer: 0,
      choiceExplanations: [
        'An address is directly observed. A digest is derived from bytes. The last description depends on the relationship and timing of several actions.',
        'A hash may look like a single literal in a report, but creating it required calculation. The final description also depends on the order of events.',
        'Extracting an address from a log may involve software. That parsing step does not turn the address itself into a mathematical representation of another object.',
        'A file hash can identify a sample even if it never runs. Behaviour requires evidence of what occurred, which the sequence supplies.',
      ],
      explain:
        'Try three verbs: observe a value, calculate a representation, describe a sequence. An address, a file digest and a linked series of actions answer three different questions even when they come from the same incident.',
    },
    {
      id: 's1m6q3',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'The CISO asks whether ANY Meridian device, including servers and appliances that run no endpoint agent, talked to the C2 IP address during the last two weeks. Which source answers this BEST?',
      choices: [
        'EDR telemetry from the endpoints',
        'Sysmon process creation events',
        'A full packet capture started this morning',
        'Flow records from the network routers',
      ],
      answer: 3,
      choiceExplanations: [
        'Endpoint telemetry can give valuable process context on managed workstations. It leaves out precisely the appliances the CISO included.',
        'Creating a process is different from communicating with a particular peer. This source also depends on instrumentation on the host.',
        'A new capture could give rich detail about traffic today. Starting it this morning leaves the earlier part of the fortnight unanswered.',
        'Retained router flows can cover traffic from devices with and without agents. They provide peer addresses and times for paths crossing those observation points.',
      ],
      explain:
        'Compare both coverage and retention. The question includes equipment without an agent and asks about two past weeks. Check which network paths the routers observed and whether those records still exist before making a claim about every device.',
    },
    {
      id: 's1m6q4',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-5'],
      prompt:
        'On 2026-07-02 Meridian wants to hunt for a domain registered on 2026-02-27. EDR data is kept 90 days and proxy/netflow data 30 days. The hunt finds nothing. What is the BEST conclusion?',
      choices: [
        'The domain was never contacted from Meridian at any time',
        'The proxy data covers the whole period, so the result is complete',
        'Nothing found since early April; no internal data before it',
        'The EDR covers the whole period, so the result is complete',
      ],
      answer: 2,
      choiceExplanations: [
        'A search can return zero matches both when there was no contact and when the relevant records have expired. Those possibilities lead to different conclusions.',
        'Thirty days of proxy history reach early June. Even traffic in May falls outside that window, although it occurred after the domain was registered.',
        'Early April is the approximate start of the longest window. Read the limit on earlier data as applying to the listed sources only. It says nothing about separate archives.',
        'The gap from 27 February to 2 July is 125 days. Even the longer retention period leaves about 35 days at the beginning unobserved.',
      ],
      explain:
        'Count back from 2 July 2026. A rolling 90 days reaches about 3 April and 30 days reaches about 2 June. Registration on 27 February precedes both. Limit the negative finding to the sources, devices and dates actually searched.',
    },
    {
      id: 's1m6q5',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'An implant beacons over HTTPS to its C2 every 60 seconds. What can flow records of that traffic show MOST reliably?',
      choices: [
        'The full URL and the response body of each request',
        'The domain name and the TLS certificate of the server',
        'The process on the host that opened each connection',
        'Addresses, port 443, byte counts and regular timing',
      ],
      answer: 3,
      choiceExplanations: [
        'The URL path and response belong to the application exchange. Ordinary flow counters cannot reconstruct that content, even when the transferred size is known.',
        'A host name and certificate may appear in other telemetry. A destination address can serve many domains, so a standard address and port pair cannot identify either reliably.',
        'A router can observe the workstation address. Associating that communication with a particular executable needs additional evidence from the endpoint.',
        'Addresses, transport ports, counters and timestamps are common flow fields. Separate flows on the usual HTTPS port can show regular intervals without revealing what each request said.',
      ],
      explain:
        'Ask what a typical flow export actually counts. Repeated connections can suggest a rhythm, but a long-lived connection may carry many requests. Flow timing alone cannot establish one application request per minute.',
    },
    {
      id: 's1m6q6',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-5'],
      prompt: 'Which statement about NetFlow version 9 and IPFIX is accurate?',
      choices: [
        'IPFIX is IETF Standards Track; NetFlow v9 is Informational',
        'Both are IETF Standards Track specifications of the same age',
        'NetFlow v9 is the IETF standard; IPFIX is a vendor format',
        'Both formats include a field holding the packet payload',
      ],
      answer: 0,
      choiceExplanations: [
        'RFC 7011 is on the Standards Track. RFC 3954 describes the Cisco format as Informational. Their shared use of templates does not give them the same status.',
        'The two documents are nine years apart and have different categories. A familiar record layout can make their histories seem closer than they are.',
        'This reverses the origin of the two specifications. NetFlow v9 is the vendor design described in RFC 3954 and IPFIX is the standardized protocol.',
        'A length counter describes the amount of data. It does not contain those bytes. Optional packet sections in IPFIX do not establish a common payload field in both specifications.',
      ],
      explain:
        'Look up the category printed on the RFC, not just its number. RFC 3954 documented NetFlow v9 in 2004. RFC 7011 specified IPFIX in 2013. Publication as an RFC does not by itself establish standards status.',
    },
    {
      id: 's1m6q7',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'In another company, all web traffic must pass through a forward proxy. An analyst needs the exact URL a workstation requested over plain HTTP yesterday. Which source should she check FIRST?',
      choices: [
        'The NetFlow collector for that subnet',
        'The DNS resolver query log',
        'The forward proxy access log',
        'Windows 4688 events on the host',
      ],
      answer: 2,
      choiceExplanations: [
        'Flow data may show the workstation communicating with the proxy. The same connection can carry requests for several paths.',
        'The resolver sees the name being looked up. Neither /catalog nor /help forms part of the DNS name.',
        'The mandatory proxy receives the HTTP request target and can record the URL against the client and time. That makes its access log the first place to check.',
        'A process creation record might include an initial URL passed to a browser. It will not record every subsequent navigation in the same process.',
      ],
      explain:
        'Compare two requests to the same host, one for /catalog and another for /help. The path distinguishes them. With plain HTTP a forward proxy can log that distinction. Verify that the retained format includes the requested URL and has not removed relevant parameters.',
    },
    {
      id: 's1m6q8',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'The DNS resolver log shows that a workstation queried a suspicious domain. The analyst now needs to know WHICH program on that workstation made the query. Which data source is BEST?',
      choices: [
        'Sysmon event 22 on the workstation',
        'Sysmon event 3 on the workstation',
        'Zeek dns.log from the network sensor',
        'Flow records from the core router',
      ],
      answer: 0,
      choiceExplanations: [
        'Sysmon event 22 records a DNS query in process context. That links the requested name to the program even when the lookup fails.',
        'Event 3 associates network connections with processes. Opening a connection and requesting name resolution are separate events, especially when an answer is cached.',
        'A network DNS transaction can confirm what name appeared on the wire. It generally lacks the originating application identity inside the workstation.',
        'Flow summaries can identify traffic to a resolver. Multiple programs on one workstation can share that resolver and the same source address.',
      ],
      explain:
        'The workstation is already known. The missing link is between a name lookup and a program on that workstation. Check that the host collected query events at the relevant time. A lookup alone does not establish a successful connection.',
    },
    {
      id: 's1m6q9',
      domain: 'Requirements',
      cognitiveLevel: 'understand',
      objectiveIds: ['GCTI-5'],
      prompt:
        'Which Zeek field correlates an entry in dns.log or http.log with the matching connection record in conn.log?',
      choices: ['ts', 'id.orig_h', 'service', 'uid'],
      answer: 3,
      choiceExplanations: [
        'A timestamp helps narrow the interval. A transaction later in an existing connection need not share the connection start time.',
        'The originating host address is useful for grouping activity by machine. One machine can maintain many simultaneous connections.',
        'A service name groups records by protocol. All the HTTP conversations in the capture might carry the same service value.',
        'The uid links protocol entries to the Zeek connection record. Several entries can share one uid, so a join may return more than one transaction.',
      ],
      explain:
        'Consider two requests made over one connection. Zeek can log two transactions with a shared connection identifier. Use that identifier to find the connection summary, then use transaction details to distinguish the requests.',
    },
    {
      id: 's1m6q10',
      domain: 'Requirements',
      cognitiveLevel: 'analyze',
      objectiveIds: ['GCTI-5'],
      prompt:
        'In the SIEM, a host log shows a malicious process starting 45 seconds BEFORE the firewall logged the inbound connection that should have delivered it. What should the analyst do FIRST?',
      choices: [
        'Conclude the process came from another, unseen vector',
        'Discard the firewall log as unreliable and keep the host',
        'Check clock synchronization and time zone of both sources',
        'Escalate the case as an insider who staged the file early',
      ],
      answer: 2,
      choiceExplanations: [
        'A different cause remains possible. It becomes worth comparing after checking whether the apparent reversal survives time normalization.',
        'An inconsistent pair of timestamps does not reveal which clock is wrong. Retain both originals and document any adjustment separately.',
        'Comparing both clocks with a common reference can explain an apparent reversal. For example, a host clock one minute slow can make a later event appear earlier.',
        'An insider explanation adds a person and an intention that neither timestamp establishes. First determine whether the event order is real.',
      ],
      explain:
        'Test the timeline before changing the incident hypothesis. Put event times on the same time basis, check clock offsets and distinguish occurrence from ingestion. A 45-second discrepancy may reflect clock drift even if both displays use the same time zone.',
    },
    {
      id: 's1m6q11',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'A team forwards Windows event 4688 to the SIEM, but the Process Command Line field is always empty. What is the MOST likely cause?',
      choices: [
        'The policy to include the command line is not enabled',
        'The SIEM parser is truncating long text fields',
        'Event 4688 never records command lines on any Windows',
        'Sysmon is installed and overrides the 4688 fields',
      ],
      answer: 0,
      choiceExplanations: [
        'Windows can audit process creation while leaving the command line empty by default. Including arguments is governed by a separate policy.',
        'A parser problem becomes plausible if the original contains the text. Truncation by length would be a poor explanation for even short commands always being blank.',
        'Supported versions of the event can contain command-line data. An empty field in the current sample describes the observed configuration, not a universal limitation.',
        'Sysmon records process activity in its own event stream. Its presence does not replace the field selection for Windows Security event 4688.',
      ],
      explain:
        'Separate creation of the event from inclusion of an optional field. Compare an original 4688 with the forwarded copy. If the source already lacks the value, review its audit settings. Command lines can contain sensitive data, so collection needs appropriate access controls.',
    },
    {
      id: 's1m6q12',
      domain: 'Requirements',
      cognitiveLevel: 'apply',
      objectiveIds: ['GCTI-5'],
      prompt:
        'A workstation with a live implant is still powered on. The responder wants to preserve the most evidence for intelligence. What should be collected FIRST?',
      choices: [
        'A full disk image after a clean shutdown',
        'The scheduled tasks listed on the disk',
        'Memory, live connections and processes',
        'The last thirty days of proxy logs',
      ],
      answer: 2,
      choiceExplanations: [
        'A disk image can preserve persistent files. A clean shutdown changes system state and can remove the opportunity to observe what was running.',
        'A saved task definition describes what is configured to run. It may still be available later and does not establish which processes are active now.',
        'Memory and active process and connection state can change within seconds. They are the most time-sensitive evidence on this powered workstation.',
        'Proxy history can establish earlier activity and deserves preservation. It is stored separately and normally survives a workstation shutdown.',
      ],
      explain:
        'Compare how quickly each source can disappear. Under an authorized response plan, preserve short-lived state before power loss when safe. The order can change if safety, containment or an imminent retention deadline takes priority.',
    },
  ],
};
