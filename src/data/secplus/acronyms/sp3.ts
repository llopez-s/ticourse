import type { Flashcard, GlossaryEntry } from '../../../lib/types';
import type { LessonExpansion } from '../../practical/shared';
import { check, h, p, table } from '../../practical/shared';

const HEAD = ['Sigla', 'Qué es', 'Qué te puede preguntar el examen'];

/** Siglas oficiales SY0-701 del dominio 3: bloques añadidos al final de sus lecciones, tarjetas y glosario. */
export const SP3_ACRONYM_EXPANSIONS: Record<string, LessonExpansion> = {
  sp3m1: {
    minutes: 1,
    objectives: ['Reconocer la VPC como la red aislada que la clienta define y configura dentro de un proveedor cloud'],
    blocks: [
      h('Siglas de la lista oficial: tu red dentro de la nube'),
      p('La responsabilidad compartida tiene un sitio donde se ve muy bien: la red que la clienta monta dentro del proveedor. Subredes, rutas y grupos de seguridad son configuración, y la configuración, como ya sabes, es siempre tuya.'),
      table(HEAD, [
        ['**VPC** (Virtual Private Cloud)', 'Porción de red lógicamente aislada dentro de una nube pública, con sus propias subredes, tablas de rutas, grupos de seguridad y salidas a internet, que define la clienta.', 'Es la frontera de segmentación en IaaS. Una subred pública que no debía serlo o un grupo de seguridad abierto es fallo de la clienta, no del proveedor; separar producción y pruebas en VPC distintas reduce el **blast radius**.'],
      ]),
    ],
  },
  sp3m2: {
    minutes: 2,
    objectives: ['Explicar qué aportan la VDI y el escritorio virtual (VDE) frente a un puesto con los datos en local'],
    blocks: [
      h('Siglas de la lista oficial: escritorios virtuales'),
      p('La virtualización no se queda en los servidores. El puesto de trabajo también puede vivir en el CPD: la persona ve su escritorio en la pantalla, pero el sistema operativo, las aplicaciones y los datos corren en una máquina virtual del centro de datos.'),
      table(HEAD, [
        ['**VDI** (Virtual Desktop Infrastructure)', 'La infraestructura —hipervisores, gestor de conexiones, almacenamiento— que aloja escritorios completos como máquinas virtuales en el CPD y los entrega por la red a cualquier dispositivo.', 'Pistas típicas: «si roban el portátil, los datos no se van con él» o «parchear cientos de puestos desde un solo sitio». El precio: la plataforma central se convierte en punto único de fallo y en objetivo de alto valor.'],
        ['**VDE** (Virtual Desktop Environment)', 'El escritorio virtual en sí: el entorno de trabajo que recibe cada persona, persistente o regenerado en cada sesión, servido por la VDI.', 'En la práctica se usa casi como sinónimo de VDI; si hay que distinguir, VDI es la plataforma y VDE el escritorio que recibe cada persona. Un escritorio no persistente vuelve a la imagen limpia al cerrar sesión, y con ella desaparece también cualquier malware que se hubiera instalado.'],
      ]),
      check(
        'Customs officers at the port take laptops onto vessels, and the authority worries that a lost laptop will expose cargo declarations. Which approach keeps the declarations off the laptops while officers still work on them?',
        ['Full-disk encryption on each laptop', 'A split tunnel VPN to customs', 'VDI hosted in the data center', 'Containerized apps on each laptop'],
        2,
        'Con VDI el escritorio y los datos se ejecutan en el CPD y al portátil solo le llega la imagen de la pantalla, así que perderlo no expone las declaraciones. El cifrado de disco protege datos que siguen estando en el portátil, y el split tunnel y los contenedores locales también dejan los datos en el equipo.',
      ),
    ],
  },
  sp3m3: {
    minutes: 1,
    objectives: ['Reconocer SoC y FPGA como el hardware típico de los sistemas embebidos y sus consecuencias para el parcheo'],
    blocks: [
      h('Siglas de la lista oficial: el silicio de los sistemas embebidos'),
      p('Detrás de muchas cámaras, controladoras y appliances no hay un ordenador convencional, sino uno de estos dos tipos de chip. Conocerlos explica por qué el firmware de un embebido depende tanto de su fabricante.'),
      table(HEAD, [
        ['**SoC** (System on Chip)', 'Un único chip que integra procesador, memoria, controladores, radio y a veces aceleradores: el corazón de móviles, cámaras IP y sensores IoT.', 'Los parches dependen de una cadena: fabricante del chip y luego fabricante del dispositivo. Si uno de los dos abandona el producto, el fallo del chip ya no se corrige (**patch availability**). Poca potencia y poca energía: no hay sitio para agentes.'],
        ['**FPGA** (Field Programmable Gate Array)', 'Chip cuya lógica de hardware se puede reprogramar después de fabricado cargando un fichero de configuración; aparece en appliances de red, equipos industriales y aceleradores.', 'Es hardware reconfigurable: quien consiga cargar una configuración manipulada cambia el comportamiento del propio circuito. Se espera que esa configuración vaya firmada o cifrada y que se controle quién puede actualizarla.'],
      ]),
    ],
  },
  sp3m4: {
    minutes: 4,
    objectives: ['Reconocer las siglas oficiales de cableado, conmutación, enrutamiento y traducción de direcciones, y su ángulo de seguridad'],
    blocks: [
      h('Siglas de la lista oficial: cableado, armarios y tamaño de la red'),
      p('Las zonas y los appliances de esta lección se apoyan en una capa física que también se ataca: cables, armarios de comunicaciones y la red que une varias sedes. Estas son las siglas de esa capa.'),
      table(HEAD, [
        ['**IEEE** (Institute of Electrical and Electronics Engineers)', 'Organismo que publica los estándares de red de la familia 802: 802.3 (Ethernet), 802.11 (Wi-Fi), 802.1Q (VLAN) y 802.1X (control de acceso por puerto).', 'La sigla en sí casi no se pregunta; lo que cae es reconocer que 802.1X, 802.11 o 802.1Q son estándares del IEEE.'],
        ['**TCP/IP** (Transmission Control Protocol/Internet Protocol)', 'La familia de protocolos sobre la que funciona Internet, con su modelo de cuatro capas: enlace, internet, transporte y aplicación.', 'Es un marco de referencia, no un control: sirve para situar en qué capa actúa cada defensa, por ejemplo un filtro de layer 4 frente a un WAF de layer 7.'],
        ['**UTP** (Unshielded Twisted Pair)', 'Cable de cobre de pares trenzados sin apantallar: el cableado Ethernet de cualquier oficina.', 'Es sensible a las interferencias y se puede derivar con relativa facilidad. Donde importa la confidencialidad o hay mucho ruido eléctrico se prefiere cable apantallado o fibra, mucho más difícil de pinchar sin que se note.'],
        ['**MDF** (Main Distribution Frame)', 'El cuarto o armario principal del edificio, donde llegan las líneas del operador y se concentra el núcleo de la red.', 'Es seguridad física: acceso restringido y registrado, cámaras y control ambiental, porque quien entra en el MDF puede cortar o derivar toda la red.'],
        ['**IDF** (Intermediate Distribution Frame)', 'Armario de planta o de zona que reparte el cableado hacia los puestos y se conecta con el MDF.', 'Hay muchos y suelen estar peor vigilados que el MDF: un armario de planta abierto es el sitio perfecto para dejar conectado un dispositivo espía.'],
        ['**MAN** (Metropolitan Area Network)', 'Red que cubre una ciudad o un área metropolitana: más grande que la LAN de un campus y más pequeña que una WAN.', 'Sigla de la lista que casi nunca sale en preguntas; basta con ordenarla: LAN < MAN < WAN.'],
      ]),
      h('Siglas de la lista oficial: conmutación, enrutamiento y direcciones'),
      p('Dentro de cada zona, los switches deciden por dónde va cada trama y los routers por dónde va cada paquete. Sus protocolos de control también son superficie de ataque: quien consigue hablar con ellos puede redibujar la red sin tocar un solo firewall.'),
      table(HEAD, [
        ['**BPDU** (Bridge Protocol Data Unit)', 'Los mensajes que se intercambian los switches en Spanning Tree para elegir el switch raíz y bloquear los enlaces que formarían bucles.', 'Un puerto de usuario nunca debería recibir BPDU. **BPDU guard** apaga el puerto en cuanto llega una, y así frena tanto el switch que alguien enchufa debajo de su mesa como al atacante que intenta convertirse en raíz. Respuesta típica a «evitar bucles o switches no autorizados en los puertos de acceso».'],
        ['**OSPF** (Open Shortest Path First)', 'Protocolo de enrutamiento interior de estado de enlace: los routers de una organización comparten su mapa de la red y calculan el camino más corto.', 'Si los vecinos no se autentican, un equipo falso puede inyectar rutas y desviar tráfico. La defensa es autenticar las adyacencias y no activar OSPF en interfaces de usuario.'],
        ['**BGP** (Border Gateway Protocol)', 'Protocolo de enrutamiento entre sistemas autónomos: el que une a los operadores y a las grandes organizaciones que forman Internet.', 'Su riesgo estrella es el **BGP hijacking**: alguien anuncia prefijos ajenos y atrae su tráfico. Se mitiga filtrando anuncios y validando criptográficamente el origen de las rutas.'],
        ['**MTU** (Maximum Transmission Unit)', 'Tamaño máximo de paquete que cabe en una trama del enlace: 1500 bytes en Ethernet.', 'Los túneles (IPSec, GRE) añaden cabeceras y reducen la MTU útil, lo que provoca fragmentación. Los atacantes también fragmentan a propósito para intentar esquivar un IDS.'],
        ['**VLSM** (Variable Length Subnet Masking)', 'Dividir un bloque de direcciones en subredes de tamaños distintos, ajustando cada una a lo que necesita.', 'Ángulo de diseño: subredes del tamaño justo encajan con las zonas y permiten reglas de firewall más precisas. La sigla rara vez se pregunta sola.'],
        ['**DNAT** (Destination Network Address Translation)', 'Traducción que reescribe la dirección de **destino**: la IP pública a la que llama internet se convierte en la IP privada de un servidor interno. En un router doméstico se llama port forwarding.', 'Es la forma de **publicar** un servicio de la DMZ. Cada regla DNAT abre un camino desde internet, así que amplía la attack surface y hay que inventariarla.'],
        ['**PAT** (Port Address Translation)', 'NAT que comparte una sola IP pública entre muchos equipos internos y los distingue por el puerto de origen (NAT overload).', 'Es la traducción de **salida** habitual. Oculta las direcciones internas, pero **no es un control de seguridad**: el filtrado lo sigue haciendo el firewall. Contraste de examen: PAT para salir, DNAT para publicar.'],
        ['**PAC** (Proxy Auto Configuration)', 'Fichero de configuración automática del proxy: un pequeño script que el navegador descarga para decidir qué peticiones van por qué proxy.', 'Quien controla el PAC controla por dónde navega la plantilla. Si el navegador lo descubre automáticamente en la red sin ninguna protección, un atacante en la LAN puede servir el suyo y desviar el tráfico hacia su propio proxy.'],
      ]),
      check(
        'An employee at the port connects a spare managed switch under the desk to an office wall jack. The device starts sending spanning tree messages and tries to become the root bridge. Which feature on access ports would have disabled that port immediately?',
        ['BPDU guard', 'Port address translation', 'A proxy auto-configuration file', 'OSPF neighbour authentication'],
        0,
        'BPDU guard apaga el puerto de acceso en cuanto recibe una BPDU, porque en un puerto de usuario nunca debería haber otro switch hablando Spanning Tree. PAT traduce direcciones de salida, el fichero PAC solo configura el proxy del navegador y autenticar OSPF protege el enrutamiento, no los puertos del switch.',
      ),
      check(
        'The port authority hosts its public tender portal on a DMZ server with a private IP address. Internet users must reach it through the firewall public address on 443/tcp. Which translation does the firewall apply to this inbound traffic?',
        ['Port address translation for outbound traffic', 'A larger MTU on the external interface', 'Variable length subnet masking', 'Destination NAT to the server address'],
        3,
        'Para publicar un servidor interno, el firewall reescribe el destino de la petición entrante —su IP pública— por la IP privada del servidor: eso es DNAT. PAT es la traducción de salida que comparte una IP entre muchos equipos, la MTU es un tamaño de paquete y VLSM es una forma de repartir direcciones.',
      ),
    ],
  },
  sp3m5: {
    minutes: 4,
    objectives: ['Situar los túneles heredados (PPP, PPTP, L2TP, GRE), los enlaces WAN clásicos y la voz y el vídeo sobre IP frente a IPSec, TLS y SRTP'],
    blocks: [
      h('Siglas de la lista oficial: protocolos de túnel y acceso remoto'),
      p('IPSec y TLS no son los únicos túneles que te vas a encontrar. La lista oficial incluye a sus antecesores y compañeros, y la pregunta que importa casi siempre es la misma: **¿este protocolo cifra por sí solo?**'),
      table(HEAD, [
        ['**PPP** (Point-to-Point Protocol)', 'Protocolo de enlace para conexiones punto a punto —líneas serie, módem, algunos accesos de operador— que negocia la sesión y autentica al otro extremo.', 'Es la base sobre la que se construyeron PPTP y L2TP. Aparece como contexto, no como respuesta a un problema de seguridad actual.'],
        ['**PPTP** (Point-to-Point Tunneling Protocol)', 'Protocolo de VPN antiguo de Microsoft que lleva PPP dentro de GRE y autentica con MS-CHAP (versión 2).', 'Se considera **roto**: su autenticación y su cifrado se pueden atacar. Si aparece en un escenario, la respuesta es sustituirlo por IPSec o por una VPN TLS.'],
        ['**L2TP** (Layer 2 Tunneling Protocol)', 'Protocolo de túnel de capa 2 que transporta tramas PPP sobre UDP 1701, **sin cifrado propio**.', 'Trampa típica: L2TP solo no protege la confidencialidad. Por eso se despliega como **L2TP/IPSec**, donde ESP aporta el cifrado.'],
        ['**GRE** (Generic Routing Encapsulation)', 'Encapsulación genérica que mete un paquete dentro de otro (protocolo IP 47) para crear túneles entre routers, incluso con multicast o tráfico de enrutamiento.', 'Tampoco cifra: **GRE over IPSec** junta la flexibilidad de GRE con la confidencialidad de IPSec. Un túnel GRE a secas por internet viaja en claro.'],
        ['**RAS** (Remote Access Server)', 'Servidor que acepta las conexiones de los usuarios remotos —antes por módem, hoy por VPN— y les da acceso a la red interna.', 'Es una puerta desde fuera: va en el perímetro, con MFA, autenticación centralizada (RADIUS) y registro. La sigla se pregunta poco; el concepto, como concentrador VPN, sí.'],
        ['**SHTTP** (Secure Hypertext Transfer Protocol)', 'Propuesta de los años 90 que cifraba y firmaba cada mensaje HTTP por separado, en lugar de proteger todo el canal.', 'Sigla residual de la lista que casi nunca se pregunta. Perdió frente a **HTTPS** (HTTP sobre TLS) y no hay que confundirlas: lo que se usa hoy es HTTPS.'],
      ]),
      check(
        'A legacy remote access service at the port runs L2TP on its own. An auditor reports that the tunnel does not protect the confidentiality of the traffic. What is the standard fix?',
        ['Replace L2TP with PPTP', 'Run it as L2TP/IPSec', 'Raise the tunnel MTU', 'Wrap it in a GRE tunnel'],
        1,
        'L2TP solo crea el túnel y no cifra nada; en la práctica se combina con IPSec, cuyo ESP aporta la confidencialidad. PPTP es un protocolo antiguo y roto, cambiar la MTU solo afecta al tamaño de los paquetes y GRE tampoco cifra, así que ninguna de las otras tres resuelve el hallazgo.',
      ),
      h('Siglas de la lista oficial: enlaces WAN de toda la vida'),
      p('SD-WAN reparte el tráfico entre los transportes que haya. Algunos son modernos, como la fibra o LTE, y otros llevan décadas en los armarios de las sedes pequeñas.'),
      table(HEAD, [
        ['**DSL** (Digital Subscriber Line)', 'Acceso a internet de banda ancha sobre el par de cobre de la línea telefónica, normalmente con más velocidad de bajada que de subida.', 'Sigla de la lista que rara vez sale en preguntas. En SD-WAN es un transporte barato más, público y sin garantías, así que lo que viaja por él debe ir cifrado.'],
        ['**CSU** (Channel Service Unit)', 'Equipo que termina en casa de la clienta una línea digital dedicada del operador; casi siempre viene integrado con la unidad que adapta la señal para el router.', 'Sigla residual: casi nunca aparece en preguntas. Basta con ubicarla como el extremo de un circuito dedicado, el tipo de enlace que la fibra y SD-WAN han ido sustituyendo.'],
        ['**POTS** (Plain Old Telephone Service)', 'La telefonía analógica clásica sobre cobre.', 'Rara vez se pregunta, pero sobrevive en ascensores, alarmas y módems de mantenimiento: un módem olvidado en una línea POTS es una puerta trasera que se salta el firewall.'],
      ]),
      h('Siglas de la lista oficial: voz y vídeo sobre IP'),
      p('La voz y la videoconferencia también salen del edificio. El patrón es el mismo que con la web: el protocolo original viaja en claro y existe una versión segura, que es la que espera el examen.'),
      table(HEAD, [
        ['**PBX** (Private Branch Exchange)', 'Centralita privada que conmuta las llamadas internas de una organización y la conecta con la red telefónica; hoy suele ser una centralita IP, un servidor más.', 'Se ataca para hacer **fraude de llamadas** (toll fraud) y como cualquier servidor expuesto: credenciales por defecto, buzones de voz sin PIN, consola de gestión publicada.'],
        ['**RTP** (Real-time Transport Protocol)', 'Protocolo que transporta el audio y el vídeo en tiempo real de una llamada o una videoconferencia, normalmente sobre UDP.', 'Viaja **sin cifrar**: quien capture el tráfico puede reconstruir la conversación. Es la opción insegura que el examen pone como distractor.'],
        ['**SRTP** (Secure Real-time Transport Protocol)', 'La versión segura de RTP: cifra el contenido de la llamada y añade autenticación de los mensajes y protección contra la repetición.', '«Proteger la confidencialidad de las llamadas VoIP» → **SRTP** para el audio y el vídeo, con la señalización protegida por TLS. Es el par RTP → SRTP, igual que HTTP → HTTPS.'],
        ['**VTC** (Video Teleconferencing)', 'Videoconferencia: salas y servicios que transmiten audio y vídeo entre varias sedes o personas.', 'Riesgos: reuniones sin contraseña ni sala de espera, grabaciones mal guardadas y cámaras y micrófonos de sala que se pueden activar a distancia. Los flujos se protegen con SRTP o TLS.'],
      ]),
      check(
        'The port authority moves its desk phones to an IP-based PBX. A packet capture during testing shows that call audio can be rebuilt and played back with a standard tool. Which protocol should carry the media streams?',
        ['RTP over UDP', 'L2TP without IPSec', 'SRTP', 'Analog POTS lines'],
        2,
        'SRTP cifra el audio y el vídeo de la llamada y añade autenticación y protección contra la repetición, que es justo lo que falta. RTP es el transporte en claro que mostró el problema, L2TP sin IPSec no cifra y volver a POTS renuncia a la telefonía IP en lugar de protegerla.',
      ),
    ],
  },
  sp3m6: {
    minutes: 2,
    objectives: ['Distinguir PII y PHI como tipos de dato regulado y el tratamiento que exigen'],
    blocks: [
      h('Siglas de la lista oficial: datos personales y datos de salud'),
      p('Dentro de los **regulated data** hay dos familias que el examen nombra con sigla. Las dos son datos de personas; lo que cambia es el tipo de información y la norma que suele aplicarse.'),
      table(HEAD, [
        ['**PII** (Personally Identifiable Information)', 'Cualquier información que identifica a una persona, sola o combinada con otra: nombre con número de documento, dirección, correo personal, teléfono, fecha de nacimiento.', 'Es dato regulado (GDPR en la UE): se clasifica como privado o confidencial, se minimiza y se protege con cifrado, masking o tokenization. En Halden, la lista de pasaje de un ferry es PII.'],
        ['**PHI** (Protected Health Information)', 'Información de salud vinculada a una persona: diagnósticos, historiales, resultados de pruebas, datos de seguros médicos.', 'Un subconjunto especialmente sensible, con normas propias como la ley federal de privacidad sanitaria de EE. UU. Pista de examen: si el dato habla de salud **y** se puede asociar a alguien, es PHI, no solo PII.'],
      ]),
      check(
        'The port occupational health service keeps records of dock workers that include names, staff numbers and the results of their hearing tests. Which data type BEST describes these records?',
        ['Protected health information', 'Trade secret', 'Personally identifiable information only', 'Intellectual property'],
        0,
        'Los resultados de una prueba médica asociados a un nombre y a un número de empleado son información de salud identificable: PHI. Decir «solo PII» se queda corto, porque el componente de salud añade obligaciones; trade secret e intellectual property protegen el valor comercial de la organización, no datos de personas.',
      ),
    ],
  },
  sp3m7: {
    minutes: 3,
    objectives: ['Ordenar CP, BCP y DRP, distinguir MTTF de MTBF y MTTR y elegir el nivel de RAID y las PDU que pide un requisito de resiliencia'],
    blocks: [
      h('Siglas de la lista oficial: los planes'),
      p('La lección ha recorrido sitios, pruebas y COOP. Los documentos que lo ordenan todo tienen sigla propia, y el examen disfruta confundiéndolos.'),
      table(HEAD, [
        ['**CP** (Contingency Planning)', 'El paraguas: toda la planificación para responder a una interrupción, de la que cuelgan el BCP, el DRP, el COOP y el plan de respuesta a incidentes.', 'Sigla de contexto: si el enunciado habla del conjunto de planes ante interrupciones, es CP; las preguntas concretas van a sus piezas.'],
        ['**BCP** (Business Continuity Planning)', 'Mantener vivas las **funciones de negocio** durante y después de una interrupción: personas, procesos, alternativas manuales y proveedores.', 'Mira al negocio entero, no solo a la tecnología. «Seguir despachando buques aunque caiga el sistema de atraques» es BCP.'],
        ['**DRP** (Disaster Recovery Plan)', 'El plan técnico para **recuperar sistemas y datos** tras un desastre: sitio alternativo, restauración, orden de arranque y vuelta a la instalación principal.', 'Contraste clásico: el DRP devuelve la tecnología y el BCP mantiene el negocio funcionando mientras tanto. Son planes hermanos bajo el CP, pero el BCP es el más amplio: el DRP solo cubre la parte tecnológica.'],
      ]),
      h('Siglas de la lista oficial: fiabilidad, discos y energía'),
      p('Para dimensionar la resiliencia hacen falta números y piezas físicas. Estas siglas responden a cuánto aguanta un componente, cómo sobrevive el almacenamiento a un disco muerto y cómo llega la corriente a cada servidor del rack.'),
      table(HEAD, [
        ['**MTTF** (Mean Time to Failure)', 'Tiempo medio que funciona un componente **no reparable** antes de fallar: un disco, una fuente de alimentación, una batería.', 'Contraste: **MTBF** (tiempo medio entre fallos) se usa con sistemas que se reparan y vuelven a funcionar, y **MTTR** mide lo que tardas en recuperarlos. El MTTF te dice cuándo planificar la sustitución.'],
        ['**RAID** (Redundant Array of Independent Disks)', 'Varios discos combinados para ganar rendimiento, redundancia o ambas: **RAID 0** reparte los datos sin redundancia, **RAID 1** espeja, **RAID 5** reparte con paridad y aguanta un disco caído, **RAID 6** aguanta dos y **RAID 10** combina espejo y reparto.', 'Pregunta típica: elegir el nivel según cuántos discos puedes perder y cuánta capacidad dedicas a la redundancia. Y la trampa de siempre: **RAID no es un backup**, porque replica al instante el borrado y el ransomware. La lista oficial la desarrolla como Redundant Array of Inexpensive Disks: es la misma sigla.'],
        ['**PDU** (Power Distribution Unit)', 'Regleta de rack que reparte la corriente a los equipos; las gestionables miden el consumo y permiten apagar o reiniciar cada toma a distancia.', 'Para resiliencia se instalan **dos PDU** alimentadas por circuitos o UPS distintos, una por cada fuente del servidor. Una PDU gestionable es además una interfaz de administración que hay que proteger.'],
      ]),
      check(
        'The port authority is building a six-disk array for its CCTV archive. It must keep working if any single disk fails and should give up only one disk worth of capacity to redundancy. Which RAID level fits BEST?',
        ['RAID 0', 'RAID 1', 'RAID 6', 'RAID 5'],
        3,
        'RAID 5 reparte datos y paridad entre todos los discos: sobrevive a la pérdida de uno y solo dedica el equivalente a un disco a la redundancia. RAID 0 no tolera ningún fallo, RAID 1 espeja y pierde la mitad de la capacidad, y RAID 6 aguanta dos discos a costa de reservar dos.',
      ),
    ],
  },
};

export const SP3_ACRONYM_CARDS: Flashcard[] = [
  { id: 'fcpa301', sectionId: 'sp3', front: 'VPC (Virtual Private Cloud): what is it and who secures it?', back: 'A logically isolated network inside a public cloud, with its own subnets, routes and security groups. Its configuration is the customer’s responsibility, and separate VPCs per environment limit the blast radius.' },
  { id: 'fcpa302', sectionId: 'sp3', front: 'VDI (Virtual Desktop Infrastructure): main security benefit', back: 'Desktops run as virtual machines in the data center and only the screen reaches the device, so a lost laptop holds no data and patching is central. The trade-off is a high-value platform that becomes a single point of failure.' },
  { id: 'fcpa303', sectionId: 'sp3', front: 'BPDU guard', back: 'Disables an access port as soon as it receives a BPDU (Bridge Protocol Data Unit), because no switch should speak spanning tree on a user port. It stops loops from rogue switches and attempts to take over the root bridge.' },
  { id: 'fcpa304', sectionId: 'sp3', front: 'DNAT vs PAT', back: 'DNAT rewrites the destination address to publish an internal server (port forwarding). PAT lets many internal hosts share one public IP for outbound traffic, distinguished by source port.' },
  { id: 'fcpa305', sectionId: 'sp3', front: 'Which tunnels encrypt on their own: L2TP, GRE, PPTP, IPSec?', back: 'Only IPSec (with ESP) gives sound confidentiality; L2TP and GRE do not encrypt and are run over IPSec, and PPTP is legacy and broken. Exam answer: L2TP/IPSec or GRE over IPSec, never PPTP.' },
  { id: 'fcpa306', sectionId: 'sp3', front: 'RTP vs SRTP', back: 'RTP carries real-time voice and video in clear text. SRTP adds encryption, message authentication and replay protection, so it is the answer for confidential VoIP calls.' },
  { id: 'fcpa307', sectionId: 'sp3', front: 'PII vs PHI', back: 'PII is any information that identifies a person. PHI is health information linked to an identifiable person, a more sensitive subset with its own rules such as US health privacy law.' },
  { id: 'fcpa308', sectionId: 'sp3', front: 'BCP vs DRP', back: 'Business continuity planning keeps business functions running during a disruption, people and manual workarounds included. The disaster recovery plan restores systems and data; it sits beside the broader BCP under contingency planning.' },
  { id: 'fcpa309', sectionId: 'sp3', front: 'MTTF vs MTBF vs MTTR', back: 'MTTF is the average life of a non-repairable part before it fails; MTBF is the average running time between failures of a repairable system. MTTR is how long it takes to get the system back after a failure.' },
  { id: 'fcpa310', sectionId: 'sp3', front: 'RAID 0, 1, 5, 6 and 10', back: 'RAID 0 stripes with no redundancy, RAID 1 mirrors, RAID 5 survives one failed disk with parity, RAID 6 survives two, and RAID 10 mirrors and stripes. RAID protects against disk failure, not deletion or ransomware: it is not a backup.' },
  { id: 'fcpa311', sectionId: 'sp3', front: 'PDU (Power Distribution Unit) in a resilient rack', back: 'Feed each server from two PDUs on separate circuits or UPS units, one per power supply, so one failure does not drop the server. Managed PDUs allow remote power cycling, so their management interface must be secured.' },
  { id: 'fcpa312', sectionId: 'sp3', front: 'MDF vs IDF', back: 'The main distribution frame is the central room where carrier lines enter and the network core sits; intermediate distribution frames are the floor wiring closets that connect back to it. Both need locked, logged physical access.' },
];

export const SP3_ACRONYM_GLOSSARY: GlossaryEntry[] = [
  { sectionId: 'sp3', term: 'Virtual Private Cloud (VPC)', def: 'Red lógicamente aislada dentro de una nube pública, con subredes, rutas y grupos de seguridad que define y configura la clienta.' },
  { sectionId: 'sp3', term: 'Virtual Desktop Infrastructure (VDI)', def: 'Plataforma que aloja escritorios completos como máquinas virtuales en el centro de datos y los entrega por la red; los datos no salen del CPD aunque se pierda el dispositivo.' },
  { sectionId: 'sp3', term: 'Virtual Desktop Environment (VDE)', def: 'El escritorio virtual que recibe cada persona, persistente o regenerado en cada sesión, servido por una infraestructura VDI.' },
  { sectionId: 'sp3', term: 'System on Chip (SoC)', def: 'Chip único que integra procesador, memoria, controladores y a menudo radio; es la base de móviles, cámaras IP e IoT, y sus parches dependen del fabricante del chip y del dispositivo.' },
  { sectionId: 'sp3', term: 'Field Programmable Gate Array (FPGA)', def: 'Chip cuya lógica de hardware se reprograma después de fabricado cargando un fichero de configuración; esa configuración debe ir firmada o cifrada y su actualización, controlada.' },
  { sectionId: 'sp3', term: 'Institute of Electrical and Electronics Engineers (IEEE)', def: 'Organismo que publica los estándares de red 802: Ethernet (802.3), Wi-Fi (802.11), VLAN (802.1Q) y control de acceso por puerto (802.1X).' },
  { sectionId: 'sp3', term: 'Transmission Control Protocol/Internet Protocol (TCP/IP)', def: 'Familia de protocolos de Internet y su modelo de cuatro capas (enlace, internet, transporte y aplicación); sirve para situar en qué capa actúa cada control.' },
  { sectionId: 'sp3', term: 'Unshielded Twisted Pair (UTP)', def: 'Cable de cobre de pares trenzados sin apantallar, el Ethernet de oficina; sensible a interferencias y más fácil de derivar que la fibra.' },
  { sectionId: 'sp3', term: 'Main Distribution Frame (MDF)', def: 'Cuarto o armario principal donde llegan las líneas del operador y se concentra el núcleo de la red del edificio; requiere acceso físico restringido y registrado.' },
  { sectionId: 'sp3', term: 'Intermediate Distribution Frame (IDF)', def: 'Armario de planta o de zona que reparte el cableado a los puestos y se conecta con el MDF; suele estar peor vigilado y también debe ir cerrado.' },
  { sectionId: 'sp3', term: 'Metropolitan Area Network (MAN)', def: 'Red que cubre una ciudad o área metropolitana, mayor que una LAN y menor que una WAN.' },
  { sectionId: 'sp3', term: 'Bridge Protocol Data Unit (BPDU)', def: 'Mensaje de Spanning Tree con el que los switches eligen el switch raíz y evitan bucles; BPDU guard apaga el puerto de acceso que recibe una.' },
  { sectionId: 'sp3', term: 'Open Shortest Path First (OSPF)', def: 'Protocolo de enrutamiento interior de estado de enlace; sin autenticación entre vecinos, un equipo falso puede inyectar rutas.' },
  { sectionId: 'sp3', term: 'Border Gateway Protocol (BGP)', def: 'Protocolo de enrutamiento entre sistemas autónomos que sostiene Internet; el BGP hijacking anuncia prefijos ajenos para desviar su tráfico.' },
  { sectionId: 'sp3', term: 'Maximum Transmission Unit (MTU)', def: 'Tamaño máximo de paquete que cabe en una trama del enlace (1500 bytes en Ethernet); los túneles la reducen y provocan fragmentación.' },
  { sectionId: 'sp3', term: 'Variable Length Subnet Masking (VLSM)', def: 'Reparto de un bloque de direcciones en subredes de tamaños distintos, ajustadas a lo que necesita cada segmento.' },
  { sectionId: 'sp3', term: 'Destination Network Address Translation (DNAT)', def: 'Traducción que cambia la dirección de destino de las conexiones entrantes para entregarlas a un servidor interno; es como se publica un servicio de la DMZ (port forwarding).' },
  { sectionId: 'sp3', term: 'Port Address Translation (PAT)', def: 'NAT de salida que comparte una IP pública entre muchos equipos internos y los distingue por el puerto de origen; oculta direcciones, pero no sustituye al firewall.' },
  { sectionId: 'sp3', term: 'Proxy Auto Configuration (PAC)', def: 'Fichero con un pequeño script que indica al navegador qué proxy usar para cada petición; quien lo controla puede desviar la navegación.' },
  { sectionId: 'sp3', term: 'Point-to-Point Protocol (PPP)', def: 'Protocolo de enlace para conexiones punto a punto que negocia la sesión y autentica al extremo; base de PPTP y L2TP.' },
  { sectionId: 'sp3', term: 'Point-to-Point Tunneling Protocol (PPTP)', def: 'Protocolo de VPN heredado que lleva PPP dentro de GRE; se considera inseguro y debe sustituirse por IPSec o una VPN TLS.' },
  { sectionId: 'sp3', term: 'Layer 2 Tunneling Protocol (L2TP)', def: 'Protocolo de túnel de capa 2 sobre UDP 1701 que no cifra por sí mismo; se despliega como L2TP/IPSec para obtener confidencialidad.' },
  { sectionId: 'sp3', term: 'Generic Routing Encapsulation (GRE)', def: 'Encapsulación de un paquete dentro de otro (protocolo IP 47) para crear túneles entre routers; no cifra, por eso se lleva sobre IPSec.' },
  { sectionId: 'sp3', term: 'Remote Access Server (RAS)', def: 'Servidor que acepta conexiones de usuarios remotos, por módem o VPN, y les da acceso a la red interna; va en el perímetro con MFA y registro.' },
  { sectionId: 'sp3', term: 'Secure Hypertext Transfer Protocol (SHTTP)', def: 'Propuesta antigua que cifraba cada mensaje HTTP por separado; quedó en desuso frente a HTTPS, que protege todo el canal con TLS.' },
  { sectionId: 'sp3', term: 'Digital Subscriber Line (DSL)', def: 'Acceso de banda ancha sobre el par de cobre telefónico; en SD-WAN es un transporte público más por el que el tráfico viaja cifrado.' },
  { sectionId: 'sp3', term: 'Channel Service Unit (CSU)', def: 'Equipo que termina en las instalaciones de la clienta una línea digital dedicada del operador, normalmente integrado con el adaptador de señal del router.' },
  { sectionId: 'sp3', term: 'Plain Old Telephone Service (POTS)', def: 'Telefonía analógica clásica sobre cobre; persiste en alarmas, ascensores y módems de mantenimiento que pueden saltarse el firewall.' },
  { sectionId: 'sp3', term: 'Private Branch Exchange (PBX)', def: 'Centralita privada que conmuta las llamadas de una organización; hoy suele ser IP y se ataca para el fraude de llamadas o por credenciales por defecto.' },
  { sectionId: 'sp3', term: 'Real-time Transport Protocol (RTP)', def: 'Protocolo que transporta audio y vídeo en tiempo real, normalmente sobre UDP, sin cifrar.' },
  { sectionId: 'sp3', term: 'Secure Real-time Transport Protocol (SRTP)', def: 'Versión segura de RTP que cifra el audio y el vídeo y añade autenticación y protección contra la repetición; es la respuesta para proteger llamadas VoIP.' },
  { sectionId: 'sp3', term: 'Video Teleconferencing (VTC)', def: 'Videoconferencia entre sedes o personas; sus riesgos son reuniones sin control de acceso, grabaciones expuestas y cámaras o micrófonos activables a distancia.' },
  { sectionId: 'sp3', term: 'Personally Identifiable Information (PII)', def: 'Información que identifica a una persona, sola o combinada con otra; es dato regulado que se minimiza y se protege con cifrado, masking o tokenization.' },
  { sectionId: 'sp3', term: 'Protected Health Information (PHI)', def: 'Información de salud asociada a una persona identificable, como diagnósticos o resultados de pruebas; subconjunto especialmente protegido de los datos personales.' },
  { sectionId: 'sp3', term: 'Contingency Planning (CP)', def: 'Conjunto de la planificación para responder a interrupciones, del que forman parte el BCP, el DRP, el COOP y la respuesta a incidentes.' },
  { sectionId: 'sp3', term: 'Disaster Recovery Plan (DRP)', def: 'Plan técnico para recuperar sistemas y datos tras un desastre: sitio alternativo, restauración, orden de arranque y vuelta atrás; complementa al BCP, que es más amplio.' },
  { sectionId: 'sp3', term: 'Mean Time to Failure (MTTF)', def: 'Tiempo medio de funcionamiento de un componente no reparable antes de fallar; a diferencia del MTBF, no supone que el componente se repare.' },
  { sectionId: 'sp3', term: 'Redundant Array of Independent Disks (RAID)', def: 'Combinación de discos para rendimiento o redundancia (RAID 0, 1, 5, 6, 10); protege frente al fallo de un disco, no frente al borrado: no es un backup. La lista oficial la desarrolla como Redundant Array of Inexpensive Disks: es la misma sigla.' },
  { sectionId: 'sp3', term: 'Power Distribution Unit (PDU)', def: 'Regleta de rack que reparte la corriente a los equipos; se instalan dos por rack desde circuitos distintos y las gestionables permiten reiniciar tomas a distancia.' },
];
