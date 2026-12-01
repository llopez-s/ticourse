import type { Question } from '../../../lib/types';

// Preguntas reservadas del simulacro para el bloque op2: nunca salen en el
// test de una lección. Ids ob-op2-NNN.
// Ocho por lección (op2m1 … op2m5). Cada clave sale de las lecciones op2-m1 …
// op2-m5 o del dossier docs/superpowers/sources/2026-11-27-op2-fuentes.md.
// Lo que es del fabricante (Cisco, Microsoft) se rotula como tal.
const D = 'Infraestructuras de comunicaciones' as const;

export const OP2_BANK: Question[] = [
  // ── op2m1 · Redes corporativas: diseño ──────────────────────────────────
  {
    id: 'ob-op2-001',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Según la guía de diseño de campus de Cisco (valor del fabricante), señale la afirmación FALSA sobre el modelo jerárquico.',
    choices: [
      'El acceso conecta usuarios y equipos, y en él viven la seguridad y la resiliencia de la conexión',
      'El núcleo une las distribuciones en una LAN grande y, según la guía, es solo de capa 3',
      'En un núcleo colapsado, la distribución puede albergar también la conexión WAN y la salida a Internet',
      'Para un solo edificio, la guía pide las tres capas: acceso, distribución y núcleo',
    ],
    answer: 3,
    explain:
      'Es falsa la que exige las tres capas en un solo edificio: la guía admite que un edificio se apañe con acceso y distribución, y reserva las tres capas para campus de varios edificios. Las otras tres recogen la guía: el acceso conecta y protege la conexión, el núcleo es solo capa 3 y el núcleo colapsado puede albergar WAN, salida a Internet y controladoras inalámbricas.',
  },
  {
    id: 'ob-op2-002',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Otra red, no la del Consorcio: una pila de dos conmutadores de acceso de 48 puertos de 1 Gbit/s sube con cuatro enlaces de 10 Gbit/s, dos desde cada conmutador. Cae uno de los conmutadores con sus dos enlaces. ¿Qué relación de sobresuscripción tienen los 48 puertos que siguen activos?',
    choices: ['4,8:1', '2,4:1', '1,2:1', '9,6:1'],
    answer: 1,
    explain:
      'Antes de la avería: 96 × 1 / (4 × 10) = 2,4:1. Después quedan 48 Gbit/s de bajada y 20 de subida: 48 / 20 = 2,4:1, la misma relación, porque se pierden a la vez bajada y subida. El 4,8:1 sale de seguir contando los 96 puertos con solo 20 Gbit/s de subida; el 9,6:1, de dejar un único enlace.',
  },
  {
    id: 'ob-op2-003',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'En un CPD en Clos de 5 etapas, ¿en qué nivel se introduce en la práctica la sobresuscripción, según la RFC que describe ese diseño?',
    choices: [
      'En los ToR (Tier 3), y limitada a una sola capa',
      'En las espinas (Tier 1), repartida entre todas ellas',
      'En las hojas (Tier 2) y en las espinas por igual',
      'En ninguno: un Clos de 5 etapas siempre es sin bloqueo',
    ],
    answer: 0,
    explain:
      'La RFC 7938 (§3.2.3) dice que, en la práctica, la sobresuscripción se introduce en el ToR, que en el Clos de 5 etapas es Tier 3, y se limita a una sola capa. Repartirla por varios niveles es justo lo contrario. Que un Clos sea sin bloqueo depende de que M ≥ N, no del número de etapas.',
  },
  {
    id: 'ob-op2-004',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Sobre el diseño de CPD en hoja-espina con EBGP de la RFC 7938, señale la afirmación FALSA.',
    choices: [
      'Es una RFC informativa: describe una práctica, no obliga a nada',
      'Pide que el abanico de ECMP sea al menos igual al número de enlaces de subida',
      'Recomienda resumir rutas en las espinas para reducir el tamaño de las tablas',
      'Si no bastan los ASN privados de 2 bytes, usa los de 4 bytes de la RFC 6793',
    ],
    answer: 2,
    explain:
      'Es falsa la del resumen: la RFC advierte que cada espina tiene un solo camino hasta cada servidor, así que un resumen seguiría atrayendo tráfico hacia un destino al que ya no llega; resumir ahí es peligroso. Las demás son ciertas: es informativa, pide ECMP con abanico igual o mayor que los enlaces de subida y recurre a ASN de 4 bytes.',
  },
  {
    id: 'ob-op2-005',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Otra red: un CPD en hoja-espina tiene 4 espinas, y cada hoja se conecta a todas ellas. ¿Cuántos caminos de igual coste hay entre dos servidores conectados a hojas distintas?',
    choices: [
      '1, porque cada espina tiene un solo camino a cada servidor',
      '4, uno a través de cada espina',
      '8, porque cada camino cuenta en los dos sentidos',
      '2, el activo y el de reserva de cada hoja',
    ],
    answer: 1,
    explain:
      'Cada hoja se conecta a todas las espinas, así que entre dos hojas distintas hay tantos caminos de igual coste como espinas: cuatro, y ECMP reparte el tráfico entre ellos. El «un solo camino» de la RFC 7938 es el de cada espina hacia un servidor concreto, no el recorrido entre hojas. Activo y reserva es la práctica típica de un campus.',
  },
  {
    id: 'ob-op2-006',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: en una reforma de la sede, DIST1 y DIST2 se instalan en el mismo armario y se alimentan de la misma regleta. ¿Qué afirmación describe mejor la situación?',
    choices: [
      'Comparten dominio de fallo físico, aunque sean dos equipos redundantes',
      'No hay riesgo nuevo: al ser dos equipos, ya no existe ningún punto único de fallo',
      'El riesgo es solo de capa 2 y lo resuelve el árbol de expansión con prioridad 4096',
      'El riesgo desaparece si se agrupan con LACP los enlaces entre los dos equipos',
    ],
    answer: 0,
    explain:
      'Doblar no basta si las dos mitades fallan juntas: dos distribuciones en el mismo armario y con la misma alimentación comparten dominio de fallo físico. Pensar que dos equipos eliminan por sí solos el punto único de fallo es el error tentador. El árbol de expansión y LACP resuelven bucles y capacidad de enlace, no un corte de corriente.',
  },
  {
    id: 'ob-op2-007',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Dos redes de terceros conectadas a los mismos conmutadores de capa 3 usan las mismas direcciones privadas y no deben verse entre sí. ¿Qué herramienta de segmentación lo permite?',
    choices: [
      'Una VLAN para cada red, con su SVI en la tabla de rutas común',
      'Un agregado LACP distinto para los enlaces de cada red',
      'Una instancia de árbol de expansión distinta para cada red',
      'Una VRF para cada red, con su tabla de rutas propia',
    ],
    answer: 3,
    explain:
      'Una VRF es una tabla de rutas y de reenvío propia: lo que está en una no ve las rutas de otra, y dos VRF pueden usar las mismas direcciones (RFC 4364 §3 y §1.3). La VLAN tienta, pero solo separa la difusión: sus SVI comparten tabla de rutas, donde dos prefijos iguales chocarían. LACP y el árbol de expansión no separan tráficos.',
  },
  {
    id: 'ob-op2-008',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre la gestión de los equipos de red del Consorcio, señale la afirmación FALSA.',
    choices: [
      'La VLAN 99 Gestión es gestión dentro de banda: viaja por los mismos enlaces que los datos',
      'Una red fuera de banda usa conmutadores y cables propios, o acceso por consola',
      'El Consorcio tiene una red fuera de banda como respaldo de la VLAN 99',
      'La red fuera de banda es una práctica general, no una exigencia con número de norma',
    ],
    answer: 2,
    explain:
      'Es falsa: el Consorcio no tiene red fuera de banda fijada; su gestión es la VLAN 99 (`10.20.99.0/24`), dentro de banda. Las otras tres son ciertas: la VLAN 99 viaja por los mismos troncales que el resto, una red fuera de banda tiene medios propios o consola, y es práctica de ingeniería sin número de norma en este bloque.',
  },

  // ── op2m2 · VPN IPsec: arquitectura, IKEv2 y túneles ────────────────────
  {
    id: 'ob-op2-009',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'En una SA de ESP, ¿quién elige el valor del SPI y qué tamaño tiene?',
    choices: [
      'Lo elige el receptor y tiene 32 bits',
      'Lo elige el emisor y tiene 32 bits',
      'Lo elige el receptor y tiene 8 octetos',
      'Lo elige el iniciador de IKE y tiene 64 bits',
    ],
    answer: 0,
    explain:
      'La RFC 4303 §2.1 define el SPI como un valor de 32 bits que genera el receptor para reconocer a qué SA pertenece lo que le llega; los valores 1 a 255 están reservados y el 0 es de uso local. Los 8 octetos son los SPI de IKE de la cabecera de IKEv2, otra cosa. Que lo elija el emisor es la confusión más habitual.',
  },
  {
    id: 'ob-op2-010',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Sobre el número de secuencia de ESP y la protección contra repetición, señale la afirmación FALSA.',
    choices: [
      'El primer paquete que se envía por una SA lleva el número de secuencia 1',
      'Con antirrepetición activa, hay que crear una SA nueva antes del paquete 2^32',
      'La ventana del receptor es de al menos 32 paquetes, y se prefiere de 64',
      'Con ESN de 64 bits, cada paquete transmite los 64 bits del contador',
    ],
    answer: 3,
    explain:
      'Es falsa: con números de secuencia extendidos solo viajan los 32 bits bajos; los altos no se transmiten y entran en el cálculo del ICV (RFC 4303 §2.2.1). Las otras son ciertas: el contador empieza en 0 y el primer paquete lleva el 1, no puede dar la vuelta con antirrepetición, y la ventana mínima es 32, con 64 como valor preferido.',
  },
  {
    id: 'ob-op2-011',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'En la SPD del encaminador de la oficina `10.20.8.0/24`, ¿qué decisión corresponde a los propios mensajes IKE que intercambia con `203.0.113.10`?',
    choices: [
      'PROTECT: se les aplica ESP como al resto del tráfico',
      'BYPASS: se dejan pasar sin aplicarles ESP',
      'DISCARD: se descartan en la frontera IPsec',
      'Ninguna: la SPD no se consulta para IKE',
    ],
    answer: 1,
    explain:
      'La RFC 4301 §4.4.1 obliga a consultar la SPD para todo el tráfico que cruza la frontera IPsec, incluido el propio IKE, que en el túnel de respaldo queda en BYPASS: si se le exigiera ESP, nunca podría negociarse la SA que ESP necesita. Creer que IKE queda fuera de la SPD es el error tentador; descartarlo impediría levantar el túnel.',
  },
  {
    id: 'ob-op2-012',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Sobre los niveles de exigencia de algoritmos para ESP e IKEv2, señale la afirmación FALSA.',
    choices: [
      'ENCR_NULL es MUST en ESP, para autenticar sin cifrar, y MUST NOT en IKE',
      'ENCR_3DES es SHOULD NOT en ESP y MAY en IKEv2',
      'El grupo Diffie-Hellman 19 es MUST y el 14 queda como SHOULD',
      'AUTH_HMAC_MD5_96 es MUST NOT para la integridad en ESP y AH',
    ],
    answer: 2,
    explain:
      'Es falsa porque invierte los niveles: en la RFC 8247 §2.4 el grupo 14 (MODP de 2048 bits) es MUST y el 19 (curva elíptica de 256 bits) es SHOULD. Las otras son ciertas: ENCR_NULL es MUST en ESP y MUST NOT en IKE sin contradicción, 3DES es SHOULD NOT en ESP y MAY en IKEv2, y HMAC-MD5 está prohibido.',
  },
  {
    id: 'ob-op2-013',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Supón MTU de 1500 octetos en el acceso de respaldo, cabeceras IPv4 de 20 octetos, NAT-T activo y ESP en modo túnel con AES-GCM-16 con su sobrecarga máxima de 37 octetos. Un puesto envía un paquete IP de 1460 octetos con DF activo. ¿Qué pasa en el extremo del túnel?',
    choices: [
      'Encapsulado ocupa 1525 octetos: no cabe y vuelve un ICMP de tipo 3, código 4',
      'Encapsulado ocupa 1517 octetos: no cabe y vuelve un ICMP de tipo 3, código 4',
      'Encapsulado ocupa 1497 octetos: cabe en la MTU y se envía sin fragmentar',
      'Encapsulado ocupa 1525 octetos: se fragmenta aunque el paquete lleve DF',
    ],
    answer: 0,
    explain:
      '1460 + 37 (ESP) + 8 (UDP de NAT-T) + 20 (IPv4 exterior) = 1525, más de 1500. Con DF activo no puede fragmentarse: se descarta y vuelve un ICMP de tipo 3, código 4, con la MTU del siguiente salto (RFC 1191). El 1517 olvida el UDP de NAT-T, y el 1497 olvida además la cabecera exterior del modo túnel.',
  },
  {
    id: 'ob-op2-014',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre el paso de NAT de IPsec, señale la afirmación FALSA.',
    choices: [
      'Quien detecta un NAT debe pasar todo lo siguiente al UDP 4500',
      'En el puerto 4500, los mensajes IKE llevan delante cuatro octetos a cero',
      'Compartir puerto deja una sola entrada en el NAT y un solo puerto que abrir',
      'La encapsulación TCP se negocia sola en IKE_SA_INIT cuando falla UDP',
    ],
    answer: 3,
    explain:
      'Es falsa: la encapsulación TCP de la RFC 9329 no se negocia, se configura en los dos extremos, y las implementaciones deben soportarla en el TCP 4500. Las demás son ciertas: el paso al UDP 4500 lo exige la RFC 7296 §2.23, el marcador no-ESP son cuatro octetos a cero y compartir puerto con IKE simplifica el NAT y el cortafuegos.',
  },
  {
    id: 'ob-op2-015',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Supuesto: en el túnel por política de la oficina `10.20.8.0/24` alguien configura como red remota todo `10.20.0.0/16`. ¿Qué problema anticipa NIST para una política así de amplia?',
    choices: [
      'Que el tráfico salga cifrado en un sentido y en claro en el otro',
      'Que la pasarela de la oficina se quede sin acceso a su propia LAN',
      'Que IKEv2 rechace los selectores de tráfico mayores que un /24',
      'Que ESP no pueda proteger más de 256 subredes en una misma SA',
    ],
    answer: 1,
    explain:
      'La SP 800-77r1 §6.5 advierte que, con una política muy amplia en un hub-and-spoke, la pasarela puede perder el acceso a su propia LAN: `10.20.8.0/24` queda dentro de lo que «va a la sede». El cifrado en un solo sentido es el riesgo de la VPN por ruta cuando las rutas no casan, y por eso tienta. Las otras dos limitaciones no existen.',
  },
  {
    id: 'ob-op2-016',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Para que un protocolo de enrutamiento funcione sobre un túnel protegido, se encapsula primero el tráfico en GRE o IP-en-IP y luego se aplica IPsec. ¿En qué modo y sobre qué paquete se aplica IPsec en esa solución?',
    choices: [
      'En modo túnel, sobre el paquete original antes de encapsularlo en GRE',
      'En modo túnel con AH, sobre el paquete ya encapsulado en GRE',
      'En modo transporte, sobre el paquete ya encapsulado en GRE o IP-en-IP',
      'En modo transporte, sobre el paquete original, y después se añade GRE',
    ],
    answer: 2,
    explain:
      'La RFC 3884 propone encapsular primero (IP-en-IP o GRE) y aplicar IPsec en modo transporte al paquete ya encapsulado; es una de las dos excepciones que la RFC 4301 §4.1 admite para el modo transporte entre pasarelas. Cifrar primero y encapsular después dejaría GRE sin proteger, y AH no aporta confidencialidad ni cruza NAT.',
  },

  // ── op2m3 · Acceso remoto ───────────────────────────────────────────────
  {
    id: 'ob-op2-017',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Señale la respuesta INCORRECTA. Es uno de los cuatro tipos de acceso remoto que distingue la guía de teletrabajo de NIST (SP 800-46r2):',
    choices: ['Tunneling', 'Application portals', 'Remote desktop access', 'Mesh'],
    answer: 3,
    explain:
      'Mesh es una de las cuatro arquitecturas de VPN IPsec de la SP 800-77r1 (con gateway-to-gateway, remote access y host-to-host), no un tipo de acceso remoto. Los cuatro tipos de la SP 800-46r2 §2.2 son tunneling, application portals, remote desktop access y direct application access.',
  },
  {
    id: 'ob-op2-018',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Un portátil con VPN IKEv2 pasa de la wifi de casa a los datos móviles y cambia de dirección IP. ¿Qué mecanismo mantiene la SA de IKE y qué dice NIST de él?',
    choices: [
      'MOBIKE (RFC 4555); NIST recomienda activarlo en los servidores de acceso remoto',
      'NAT-T por UDP 4500; NIST lo presenta como último recurso en redes móviles',
      'La encapsulación TCP (RFC 9329); NIST la exige en todo acceso remoto móvil',
      'La COOKIE de IKE_SA_INIT; NIST la recomienda para conservar la SA al cambiar de red',
    ],
    answer: 0,
    explain:
      'MOBIKE (movilidad y multihoming de IKEv2, RFC 4555) mantiene la SA de IKE cuando cambia la dirección del equipo, y la SP 800-77r1 §7.2.4.2 recomienda activarlo en los servidores de acceso remoto, aunque lo más seguro es desactivarlo si no hace falta. El «último recurso» de NIST es la encapsulación TCP, no NAT-T; la COOKIE frena inundaciones.',
  },
  {
    id: 'ob-op2-019',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: la VPN de administración da acceso a un sistema cuyas dimensiones C, I, T y A están en nivel ALTO. ¿Qué exige la celda de op.acc.6 para ese nivel?',
    choices: [
      '+ [R1 o R2 o R3 o R4] + R8 + R9',
      '+ [R1 o R2 o R3 o R4] + R5 + R8 + R9',
      '+ [R1 o R2 o R3 o R4] + R5 + R6 + R7 + R8 + R9',
      '+ [R2 o R3 o R4] + R6 + R7 + R8 + R9',
    ],
    answer: 2,
    explain:
      'En nivel ALTO, op.acc.6 suma R6 y R7 a la celda de MEDIO: uno de R1 a R4, más R5, R6, R7, R8 y R9. Sin R6 ni R7 es la celda de MEDIO, y sin R5 la de BAJO. En op.acc.6 la contraseña sola (R1) sigue en el corchete en todos los niveles, así que una celda sin R1 no es de esta medida.',
  },
  {
    id: 'ob-op2-020',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre los principios de la confianza cero según NIST, señale la afirmación FALSA.',
    choices: [
      'El acceso a los recursos se concede por sesión y con el mínimo privilegio',
      'Estar en la red corporativa da una confianza básica que relaja la autenticación',
      'Toda comunicación se protege, sea cual sea la ubicación desde la que se hace',
      'Se vigila la integridad y la postura de todos los activos, sin dar ninguno por fiable',
    ],
    answer: 1,
    explain:
      'Es falsa: según la SP 800-207 toda comunicación se protege sea cual sea la ubicación, y estar en la red corporativa no da confianza; la zona de confianza implícita debe ser lo más pequeña posible. Las otras tres son los principios 3, 2 y 5 de su §2.1: acceso por sesión, protección en cualquier ubicación y vigilancia de la postura de los activos.',
  },
  {
    id: 'ob-op2-021',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'En la arquitectura de confianza cero de NIST, ¿qué componente ejecuta la decisión de acceso, abriendo o cerrando el camino y generando las credenciales de sesión?',
    choices: [
      'El administrador de políticas (Policy Administrator), que da órdenes al PEP',
      'El motor de políticas (Policy Engine), que además registra cada decisión',
      'El PEP, que decide y aplica a la vez en el mismo punto de la red',
      'El agente del equipo, que sustituye al PDP en el modelo de agente y pasarela',
    ],
    answer: 0,
    explain:
      'La SP 800-207 §3 separa decidir de aplicar: el motor de políticas concede, deniega o revoca y lo registra; el administrador de políticas ejecuta esa decisión, abre o cierra el camino, genera credenciales de sesión y da órdenes al PEP. El motor tienta porque también forma parte del PDP, pero decide, no ejecuta. El PEP aplica, no decide.',
  },
  {
    id: 'ob-op2-022',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: una organización quiere dar acceso a varias aplicaciones a empresas colaboradoras que usan sus propios equipos, sin instalarles ningún agente. ¿Qué modelo de despliegue de confianza cero encaja mejor, y con qué pega?',
    choices: [
      'Agente y pasarela; exige buena gestión de los equipos de los colaboradores',
      'Enclave; no protege cada recurso por separado, sino el conjunto',
      'Aislamiento de aplicaciones; obliga a ejecutarlas todas en el CPD',
      'Portal de recursos; ve poco del equipo y el portal queda expuesto a DoS',
    ],
    answer: 3,
    explain:
      'En la SP 800-207 §3.2, el portal de recursos pone el PEP en un portal y no necesita agente, por eso es el más flexible para equipos personales y terceros; su pega es la poca visibilidad del equipo y la exposición del portal a denegación de servicio. Agente y pasarela exige agente y equipos gestionados, y el enclave agrupa recursos tras una pasarela.',
  },
  {
    id: 'ob-op2-023',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre el escritorio remoto, señale la afirmación FALSA.',
    choices: [
      'Muchos cortafuegos y NAT impiden el escritorio remoto directo',
      'Los métodos de acceso sin criptografía aprobada deben ir dentro de una VPN o sobre TLS',
      'En el modelo directo, un servidor intermedio autentica y ve el tráfico',
      'Con cifrado de extremo a extremo, los cortafuegos no ven el contenido',
    ],
    answer: 2,
    explain:
      'Es falsa: el servidor intermedio que autentica y ve el tráfico es el del modelo indirecto de la SP 800-46r2 §2.2.3; en el directo, el cliente se conecta al equipo interno, algo que muchos cortafuegos y NAT impiden. La guía pide además llevar dentro de una VPN o sobre TLS los métodos sin criptografía aprobada, y advierte que el perímetro no ve el contenido cifrado.',
  },
  {
    id: 'ob-op2-024',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'En una VPN de cliente con WireGuard, cada par tiene una clave pública y una lista AllowedIPs. ¿Qué papel cumple esa lista?',
    choices: [
      'Enumera las direcciones públicas desde las que se acepta el saludo del par',
      'Al enviar hace de tabla de rutas y al recibir, de lista de control de acceso',
      'Fija los algoritmos de cifrado que el par puede negociar en cada saludo',
      'Reserva las direcciones internas que la pasarela reparte por DHCP',
    ],
    answer: 1,
    explain:
      'Es el Cryptokey Routing de WireGuard: al enviar, AllowedIPs decide a qué par va cada paquete, como una tabla de rutas; al recibir, solo acepta del par los paquetes con origen en esa lista. No limita desde dónde llega el par (su extremo se aprende del último paquete autenticado), y WireGuard no negocia algoritmos: los tiene fijos.',
  },

  // ── op2m4 · SD-WAN ──────────────────────────────────────────────────────
  {
    id: 'ob-op2-025',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Sobre los criterios de política de un servicio SD-WAN según MEF 70.2, señale la afirmación FALSA.',
    choices: [
      'ENCRYPTION es uno de los criterios obligatorios',
      'INTERNET-BREAKOUT es uno de los criterios obligatorios',
      'PERFORMANCE figura entre los criterios recomendados',
      'BACKUP es uno de los criterios obligatorios',
    ],
    answer: 3,
    explain:
      'Es falsa: BACKUP está entre los criterios recomendados de MEF 70.2, junto con VIRTUAL-TOPOLOGY, BUSINESS-IMPORTANCE, PERFORMANCE y BANDWIDTH. Los tres obligatorios son ENCRYPTION, INTERNET-BREAKOUT y PUBLIC-PRIVATE. Confundirlo es fácil porque el respaldo es lo que hacía la WAN clásica, pero en la norma no es obligatorio.',
  },
  {
    id: 'ob-op2-026',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'En la RFC 10090, ¿qué describe el rasgo *Transport Augmentation* de una SD-WAN?',
    choices: [
      'Salir a Internet desde la sede sin pasar por la central',
      'Llevar cada aplicación por el camino que fija la política',
      'Usar a la vez varios subyacentes, privados o públicos',
      'Cambiar de camino según el retardo, la pérdida y el jitter',
    ],
    answer: 2,
    explain:
      'La RFC 10090 §1 llama Transport Augmentation a usar a la vez varios tipos de subyacente, privados o públicos, con lo que el respaldo deja de estar parado. Salir a Internet desde la sede es Direct Internet Breakout; llevar cada aplicación por el camino de la política, Policy-Based Traffic Steering; y elegir según retardo, pérdida y jitter, Performance-Based Forwarding.',
  },
  {
    id: 'ob-op2-027',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: el Consorcio sustituye el encaminador de cada oficina comarcal por un Edge SD-WAN que usa sus dos accesos actuales. ¿Cómo los clasifica MEF 70.2?',
    choices: [
      'El MPLS, como UCS Private; el acceso a Internet, como UCS Public',
      'El MPLS, como UCS Public; el acceso a Internet, como UCS Private',
      'Los dos, como TVC entre el Edge de la oficina y el de la sede',
      'El MPLS, como UCS Private; el acceso a Internet, como una TVC',
    ],
    answer: 0,
    explain:
      'MEF 70.2 llama UCS a cada servicio subyacente: Public es un acceso a Internet y Private, cualquier otro, como la VPN IP del operador. Las TVC son las relaciones punto a punto entre dos Edges que se montan sobre esos UCS, no los accesos mismos. Invertir Public y Private tienta porque el MPLS «es del operador», pero es un servicio privado.',
  },
  {
    id: 'ob-op2-028',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre la RFC 10090 y las superposiciones SD-WAN, señale la afirmación FALSA.',
    choices: [
      'Es informativa y avisa de que no define una solución completa',
      'Admite superposiciones que abarcan varios dominios administrativos',
      'Su controlador puede incluir un Route Reflector de BGP',
      'El plano de control es lógicamente centralizado, aunque puede estar repartido',
    ],
    answer: 1,
    explain:
      'Es falsa: la RFC 10090 dice que la superposición SD-WAN es de un solo dominio administrativo. Lo demás es cierto: es informativa (noviembre de 2026) y advierte de que no define una solución completa, su controlador gestiona la superposición y puede incluir un Route Reflector, y el plano de control es lógicamente centralizado aunque físicamente pueda estar distribuido.',
  },
  {
    id: 'ob-op2-029',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'En la terminología de MEF 70.2, ¿qué es una TVC (Tunnel Virtual Connection)?',
    choices: [
      'Un servicio subyacente que une sedes entre sí o con Internet',
      'El conjunto de funciones de red entre la interfaz del cliente y los UCS',
      'Una relación punto a punto entre dos Edges sobre un UCS',
      'El tráfico de una aplicación clasificado para aplicarle la política',
    ],
    answer: 2,
    explain:
      'MEF 70.2 define la TVC como una relación punto a punto entre dos SD-WAN Edges sobre un UCS (o sobre dos accesos a Internet), con características propias como retardo, seguridad y ancho de banda. El servicio subyacente es el UCS, el conjunto de funciones entre interfaces es el Edge y el tráfico clasificado es el Application Flow.',
  },
  {
    id: 'ob-op2-030',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: llega a una oficina un Edge SD-WAN nuevo, lo conecta a sus accesos personal sin formación de redes y se configura solo desde el lado central. ¿Qué exige la RFC que define ese aprovisionamiento?',
    choices: [
      'Que el canal entre el Edge y el controlador sea seguro',
      'Que la configuración llegue solo por el MPLS, nunca por Internet',
      'Que el Edge pida la configuración por DHCP con una opción normalizada',
      'Que todo el tráfico de datos del Edge vaya cifrado en IPsec',
    ],
    answer: 0,
    explain:
      'La RFC 10090 define el ZTP como aprovisionar y configurar equipos remotos sin intervención manual, y exige que el canal entre controlador y Edge, por donde llega esa configuración, sea seguro. Eso vale se cifre o no el tráfico de datos: cifrarlo todo en IPsec es la SD-WAN cifrada homogénea, una opción distinta. Cómo se identifica el equipo es cosa del fabricante.',
  },
  {
    id: 'ob-op2-031',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'En la norma de servicio SASE de Mplify, ¿cómo se tratan paquetes habituales de seguridad como el SWG, el WAF o el cortafuegos?',
    choices: [
      'Como funciones atómicas obligatorias de todo servicio SASE',
      'Como componentes del SD-WAN Edge definidos en MEF 70.2',
      'Como sinónimos del SSE, que la norma define en un apéndice',
      'Como combinaciones de funciones de seguridad atómicas',
    ],
    answer: 3,
    explain:
      'Mplify 117.1 describe funciones de seguridad «atómicas» y trata paquetes como el SWG, el WAF o el cortafuegos como combinaciones de ellas; entre las que define están el CASB y el RBI. El SSE no aparece definido en la norma, y MEF 70.2 define el Edge como un conjunto de funciones de red, no como paquetes de seguridad.',
  },
  {
    id: 'ob-op2-032',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Una organización usa BGP para controlar su superposición SD-WAN, y su operador usa BGP dentro de la red MPLS que le sirve de subyacente. ¿Qué indica la RFC 10090 sobre esos dos usos?',
    choices: [
      'Que deben formar una sola instancia de BGP compartida',
      'Que hay que distinguirlos: son dos BGP de niveles distintos',
      'Que el BGP del subyacente debe anunciar las rutas del overlay',
      'Que la superposición no puede usar BGP sobre un subyacente MPLS',
    ],
    answer: 1,
    explain:
      'La RFC 10090 insiste en no mezclar los dos niveles: el BGP de control de la superposición es uno y el que usen por dentro las redes subyacentes es otro. Juntarlos en una sola instancia o hacer que el subyacente lleve las rutas del overlay es justo lo que pide evitar, y una VPN MPLS puede ser perfectamente un subyacente.',
  },

  // ── op2m5 · Conectividad entre centros: VPN MPLS y Red SARA ─────────────
  {
    id: 'ob-op2-033',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre el formato del RD (Route Distinguisher), señale la afirmación FALSA.',
    choices: [
      'En el tipo 0, el administrador es un ASN de 2 bytes seguido de un número de 4',
      'En el tipo 1, el administrador es una dirección IPv4 de 4 bytes seguida de un número de 4',
      'En el tipo 2, el administrador es un ASN de 4 bytes seguido de un número de 2',
      'Lleva un campo Type de 2 bytes y un campo Value de 6 bytes',
    ],
    answer: 1,
    explain:
      'Es falsa: en el tipo 1 la dirección IPv4 de 4 bytes va seguida de un número de 2, no de 4, porque el Value solo tiene 6 bytes (RFC 4364 §4.2). Lo demás es cierto: tipo 0, ASN de 2 bytes y número de 4; tipo 2, ASN de 4 bytes y número de 2; y Type de 2 bytes más Value de 6.',
  },
  {
    id: 'ob-op2-034',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Supuesto, otro cliente del operador: tres VRF. CENTRAL importa el Route Target 65000:10 y exporta el 65000:20; RADIO1 y RADIO2 importan el 65000:20 y exportan el 65000:10. ¿En qué otras VRF entra una ruta anunciada desde una sede de RADIO1?',
    choices: [
      'Solo en CENTRAL, la única que importa el 65000:10',
      'En RADIO2 y no en CENTRAL, porque los radios usan los mismos RT',
      'En ninguna, porque Import y Export de una VRF deben coincidir',
      'En CENTRAL y en RADIO2, porque comparten el RD del cliente',
    ],
    answer: 0,
    explain:
      'Una ruta entra en una VRF solo si alguno de sus Route Targets es Import Target de esa VRF (RFC 4364 §4.3.1). La de RADIO1 lleva 65000:10 y solo CENTRAL lo importa: es una topología de concentrador y radios. Que los radios exporten lo mismo no hace que se importen entre sí; Import y Export pueden ser distintos, y el RD no decide la importación.',
  },
  {
    id: 'ob-op2-035',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'En una VPN de capa 3 sobre MPLS, cuando el protocolo entre PE y CE es OSPF, ¿cómo aparece el PE ante el CE?',
    choices: [
      'Como un encaminador de un área stub, con una instancia común para todos los clientes',
      'Como vecino del protocolo interior de la troncal, que lleva las rutas de las sedes',
      'Como un encaminador del área 0, con una instancia de OSPF por VPN en el PE',
      'Como un reflector de rutas OSPF, que reenvía las rutas a los CE de otras sedes',
    ],
    answer: 2,
    explain:
      'La RFC 4364 §7 dice que, con OSPF, el PE aparece ante el CE como un encaminador del área 0 y ejecuta una instancia por VPN (la RFC 4577 lo desarrolla). Una instancia común mezclaría a los clientes, las rutas de las sedes no se filtran al protocolo interior de la troncal, y el CE no habla con los CE remotos.',
  },
  {
    id: 'ob-op2-036',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre EVPN (RFC 7432), señale la afirmación FALSA.',
    choices: [
      'El ESI que identifica un segmento Ethernet es un entero de 10 octetos',
      'El ESI 0 indica una sede con un solo acceso',
      'Sus rutas de tipo 1 a 4 van en la familia de direcciones 25 y la subfamilia 70',
      'En modo Single-Active, todos los PE del segmento reenvían el unicast conocido',
    ],
    answer: 3,
    explain:
      'Es falsa: en Single-Active solo un PE reenvía por VLAN; que todos reenvíen el unicast conocido es el modo All-Active (RFC 7432 §3). Lo demás es cierto: el ESI tiene 10 octetos, el 0 indica una sede de un solo acceso, y las cuatro rutas de EVPN van en la familia 25 (VPN de capa 2) y la subfamilia 70.',
  },
  {
    id: 'ob-op2-037',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre la Red SARA y la conexión a ella, señale la afirmación FALSA.',
    choices: [
      'El subsistema interno del área de conexión es el que levanta la VPN con las demás sedes',
      'El área de conexión tiene estructura de DMZ, entre un subsistema externo y otro interno',
      'El área de conexión alberga DNS, correo, NTP, proxy y proxy inverso',
      'Son Proveedores de Acceso los ministerios, las comunidades y ciudades autónomas y los órganos constitucionales',
    ],
    answer: 0,
    explain:
      'Es falsa: según la NTI de 2011 (§III.1), la VPN con las demás sedes la levanta el subsistema de seguridad externo, de modo que todo el tráfico que pasa por el operador va cifrado en túneles. Lo demás es cierto: el área de conexión es una DMZ entre un subsistema externo y otro interno, alberga los servicios básicos y esos son los PAS (§II.3).',
  },
  {
    id: 'ob-op2-038',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Según la normativa española de la Red SARA, ¿qué es sTESTA?',
    choices: [
      'El nombre de la Red SARA en sus enlaces con otros Estados miembros',
      'El subsistema de seguridad externo del área de conexión de un PAS',
      'La red del operador que presta el transporte cifrado entre las sedes',
      'Un tipo de punto de presencia, con conexión directa a la Red SARA',
    ],
    answer: 3,
    explain:
      'La NTI de requisitos de conexión (§II.1) cuenta la red sTESTA entre los tipos de punto de presencia, sedes con conexión directa a la Red SARA, junto a los PAS y el CPD de SARA; el ENI la cita como «la red transeuropea sTESTA». No es otro nombre de la Red SARA, y el subsistema externo es una pieza del área de conexión.',
  },
  {
    id: 'ob-op2-039',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'En el recorrido de la oficina hacia la sede por la WAN MPLS (CE-oficina, PE1, P, PE2, CE-sede), con la pila `[304][72]` a la salida de PE1, supón que el operador usa penultimate hop popping. ¿Qué recibe PE2?',
    choices: [
      'La pila [511][72], con las dos etiquetas',
      'La pila [511], solo con la etiqueta de túnel',
      'La pila [72], solo con la etiqueta de la VPN',
      'El paquete IP, ya sin ninguna etiqueta',
    ],
    answer: 2,
    explain:
      'Con penultimate hop popping, el último P antes del PE de salida quita la etiqueta exterior, la de túnel, y a PE2 le llega solo la interior, la 72, que le dice en qué VRF buscar. Sin esa etiqueta, PE2 no sabría a qué cliente pertenece el paquete, así que no puede llegarle sin ninguna. La pila completa es lo que recibiría sin ese atajo.',
  },
  {
    id: 'ob-op2-040',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Otra red: dos CPD comparten una misma VLAN unida por VPLS con señalización LDP. Un bucle en la LAN de uno de ellos provoca una tormenta de difusión. ¿Qué ocurre en el otro CPD?',
    choices: [
      'Nada: la regla de split horizon detiene la difusión en el PE de entrada',
      'Le llega la tormenta: VPLS forma un único dominio de difusión entre sitios',
      'Nada: los P la descartan, porque no guardan información de las VPN',
      'Nada: cada PE aprende las MAC por BGP y no inunda tramas de difusión',
    ],
    answer: 1,
    explain:
      'VPLS crea un único dominio de difusión: lo que entra por el circuito de acceso de una sede se inunda por los pseudocables hacia los demás PE. El split horizon solo impide reenviar de un pseudocable a otro, no que la difusión llegue a las demás sedes, y aprender las MAC por BGP es propio de EVPN. Por eso conviene preguntarse si de verdad hace falta la misma LAN.',
  },
];
