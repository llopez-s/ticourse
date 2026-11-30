import type { Flashcard, GlossaryEntry } from '../../../lib/types';
import type { LessonExpansion } from '../../practical/shared';
import { check, h, p, table } from '../../practical/shared';

/** Siglas oficiales SY0-701 del dominio 4: bloques añadidos al final de sus lecciones, tarjetas y glosario. */

const COLS = ['Sigla', 'Qué es', 'Qué te puede preguntar el examen'];
const RARE = 'Sigla de la lista oficial que rara vez aparece en las preguntas.';

export const SP4_ACRONYM_EXPANSIONS: Record<string, LessonExpansion> = {
  // ---- 4.1 Hardening: dispositivos móviles y equipos de oficina ------------------------------
  sp4m1: {
    minutes: 3,
    objectives: ['Siglas oficiales: distinguir UEM de MDM y reconocer OTA, USB OTG, ESN, PED, MFD y MFP al endurecer dispositivos'],
    blocks: [
      h('Siglas de la lista oficial: móviles, consolas y equipos de oficina'),
      p('El MDM que has visto endurece teléfonos y tabletas, pero no es la única consola posible, y alrededor de los móviles y de los aparatos de oficina aparecen varias siglas más. Ninguna cambia lo aprendido: si el dispositivo puede inscribirse en una consola, la baseline se impone desde ahí; si es un equipo embebido, se endurece como tal.'),
      table(COLS, [
        ['**UEM** (Unified Endpoint Management)', 'Una sola consola que gestiona y aplica la baseline a todos los endpoints: portátiles, sobremesas, móviles, tabletas y parte del IoT. Es la evolución del MDM, que se limita a móviles.', '«Una única plataforma para todos los tipos de dispositivo» → **UEM**; «solo teléfonos y tabletas» → **MDM**.'],
        ['**OTA** (Over the Air)', 'Actualizaciones del sistema o del firmware que llegan por la red móvil o por Wi-Fi, sin cable. La consola puede forzarlas o aplazarlas.', 'Mantener el parque al día y exigir que la actualización vaya firmada; un modelo que ya no recibe actualizaciones OTA está fuera de soporte.'],
        ['**USB OTG** (USB On the Go)', 'Función que deja al móvil actuar como anfitrión USB y montar memorias, teclados o lectores.', 'Vía de exfiltración o de entrada de malware que el MDM puede desactivar por política.'],
        ['**ESN** (Electronic Serial Number)', 'Identificador de fábrica de los teléfonos móviles de generaciones antiguas, sustituido después por otros identificadores de dispositivo.', `${RARE} Sirve para identificar un terminal en el inventario o ante el operador.`],
        ['**PED** (Personal Electronic Device)', 'Nombre genérico de cualquier aparato personal que entra en las instalaciones: móvil, tableta, reloj, auriculares.', 'Contexto de las políticas BYOD y de las zonas donde se prohíben aparatos personales, como una sala segura.'],
        ['**MFD** (Multifunction Device)', 'Impresora, escáner, copiadora y fax en un solo equipo, con sistema embebido, disco interno y servicios de red propios.', 'Se endurece como un sistema embebido: credenciales por defecto, servicios que sobran (telnet, FTP) y firmware al día.'],
        ['**MFP** (Multifunction Printer)', 'El mismo equipo visto como impresora: guarda en su disco copias de lo que imprime y escanea.', 'Al retirarlo, su disco se sanitiza como el de cualquier servidor; es un activo con datos, no un electrodoméstico.'],
      ]),
      check(
        'The port authority manages phones in one console, Windows laptops with group policy and Mac laptops with a third tool. The CISO wants one platform that enforces a single baseline on phones, tablets and laptops. Which solution fits BEST?',
        ['Mobile device management', 'Unified endpoint management', 'Network access control', 'Group policy objects'],
        1,
        'La UEM lleva la idea del MDM a todos los endpoints desde una sola consola, que es justo lo que se pide. El MDM se queda en móviles y tabletas, el NAC decide quién entra en la red pero no configura los equipos, y una GPO solo alcanza a los Windows del dominio.',
      ),
    ],
  },

  // ---- 4.1 Wireless y aplicaciones ----------------------------------------------------------
  sp4m2: {
    minutes: 4,
    objectives: ['Siglas oficiales: ordenar WPA, TKIP, CCMP y WPS, retirar LEAP y WTLS, y situar WAP, SDK y OWASP'],
    blocks: [
      h('Siglas de la lista oficial: generaciones Wi-Fi y desarrollo de aplicaciones'),
      p('WPA3 es la respuesta de hoy, pero el examen te enseña las generaciones anteriores para que sepas reconocer lo que hay que retirar. La secuencia es sencilla: **WPA** con **TKIP** (heredado), **WPA2** con **CCMP** sobre AES (aceptable) y **WPA3** con SAE (lo vigente). En la parte de aplicaciones, dos siglas nombran el código ajeno que metes en tu app y la referencia abierta sobre desarrollo seguro.'),
      table(COLS, [
        ['**WPA** (Wi-Fi Protected Access)', 'Primera generación, un apaño urgente sobre WEP pensado para el hardware de entonces; cifra con TKIP.', 'Legado. Si un escenario muestra WPA, la respuesta es migrar a WPA2 con CCMP o, mejor, a WPA3.'],
        ['**TKIP** (Temporal Key Integrity Protocol)', 'Mecanismo de cifrado de WPA: sigue usando RC4 y cambia la clave en cada paquete. Hoy está obsoleto.', 'Nunca es la opción segura. **TKIP frente a CCMP** es la pareja clásica: lo viejo frente a lo basado en AES.'],
        ['**CCMP** (Counter Mode/CBC-MAC Protocol)', 'Protocolo de WPA2 (y de WPA3-Personal) basado en AES: modo contador para la confidencialidad y CBC-MAC para la integridad.', '«AES en WPA2» es CCMP. Si te piden la opción fuerte entre TKIP y CCMP, es CCMP.'],
        ['**WPS** (Wi-Fi Protected Setup)', 'Emparejamiento con un PIN de ocho cifras o un botón. El PIN se valida en dos mitades, así que cae por fuerza bruta en horas.', 'Desactivar WPS en todo punto de acceso: con WPS encendido, la clave cae aunque sea larguísima.'],
        ['**WAP** (Wireless Access Point)', 'El punto de acceso: el equipo que une a los clientes Wi-Fi con la red cableada. El site survey decide dónde va cada uno.', 'Un WAP que nadie autorizó y que alguien enchufó a la red es un rogue access point. Cuidado: en textos antiguos WAP también era el Wireless Application Protocol.'],
        ['**LEAP** (Lightweight Extensible Authentication Protocol)', 'Uno de los primeros métodos EAP para 802.1X, propietario de Cisco y basado en MS-CHAP. Sus credenciales caen con ataques de diccionario y está obsoleto.', `${RARE} Si aparece, se sustituye por EAP-TLS o PEAP.`],
        ['**WTLS** (Wireless TLS)', 'Capa de seguridad del antiguo Wireless Application Protocol de los móviles de principios de siglo; una adaptación de TLS a redes lentas.', `${RARE} Es histórica: los móviles actuales usan TLS normal.`],
        ['**SDK** (Software Development Kit)', 'Bibliotecas y herramientas que da un fabricante para construir aplicaciones. Las apps móviles incluyen SDK de terceros de analítica, publicidad o pagos.', 'Cada SDK es código ajeno dentro de tu app: se inventaría y se vigila como cualquier dependencia, y puede filtrar datos.'],
        ['**OWASP** (Open Worldwide Application Security Project)', 'Fundación abierta que publica el OWASP Top 10, guías de verificación y hojas de buenas prácticas sobre desarrollo seguro.', 'Referencia de los riesgos web más comunes: inyección, XSS, control de acceso roto. «Guía abierta de desarrollo seguro» → OWASP. No figura en la lista oficial de siglas, pero es la referencia habitual de seguridad web.'],
      ]),
      check(
        'An audit of a legacy warehouse network finds access points configured for WPA with TKIP. Which change BEST addresses the weakness?',
        ['Keep WPA but lengthen the passphrase to 20 characters', 'Hide the SSID and enable MAC filtering', 'Migrate to WPA2 with CCMP or to WPA3', 'Enable WPS so devices pair with a PIN'],
        2,
        'TKIP se apoya todavía en RC4 y es un cifrado heredado; el arreglo es cambiar de generación a CCMP con AES (WPA2) o a WPA3. Una clave más larga no corrige el cifrado, ocultar el SSID y filtrar por MAC no son controles reales, y WPS añade un PIN que se rompe por fuerza bruta.',
      ),
      check(
        'A tester recovers the passphrase of a WPA2 network protected by a random 25-character key in a few hours, without capturing any handshake. Which setting MOST likely made this possible?',
        ['WPS left enabled', 'Management frame protection set to optional', 'CCMP chosen instead of TKIP', 'SSID broadcast left enabled'],
        0,
        'El PIN de WPS se comprueba en dos mitades, así que bastan unas once mil pruebas para acertarlo y el punto de acceso entrega la clave, sea cual sea su longitud. La protección de tramas de gestión no guarda la clave, CCMP es la opción fuerte y emitir el SSID no revela ninguna contraseña.',
      ),
    ],
  },

  // ---- 4.3 Threat feeds y comprobaciones ----------------------------------------------------
  sp4m4: {
    minutes: 3,
    objectives: ['Siglas oficiales: separar STIX (formato) de TAXII (transporte), situar AIS y reconocer OVAL dentro de SCAP'],
    blocks: [
      h('Siglas de la lista oficial: compartir inteligencia y describir comprobaciones'),
      p('Los threat feeds de esta lección solo escalan si una máquina puede leerlos sin que nadie copie indicadores a mano. Para eso hay un idioma común, **STIX**, y un cartero común, **TAXII**; es la forma habitual en que un ISAC entrega su feed a plataformas como la de Halden. Los escáneres, por su parte, necesitan otro idioma para describir qué comprueban en cada equipo.'),
      table(COLS, [
        ['**STIX** (Structured Threat Information eXchange)', 'Lenguaje estructurado (JSON en la versión 2) para describir inteligencia: indicadores, actores, campañas, malware y las relaciones entre ellos.', 'STIX es **el formato**: qué se cuenta y cómo se escribe.'],
        ['**TAXII** (Trusted Automated eXchange of Indicator Information)', 'Protocolo sobre HTTPS para publicar y consumir colecciones de inteligencia entre servidores y clientes.', 'TAXII es **el transporte**: cómo viaja. La pareja STIX/TAXII sale junta casi siempre.'],
        ['**AIS** (Automated Indicator Sharing)', 'Programa gratuito de la agencia de ciberseguridad estadounidense que intercambia indicadores de máquina a máquina con empresas y administraciones, usando STIX y TAXII.', 'Ejemplo de intercambio público y automatizado de indicadores, junto a los ISAC sectoriales.'],
        ['**OVAL** (Open Vulnerability Assessment Language)', 'Lenguaje en XML que describe comprobaciones del estado de un sistema: versión instalada, valor de configuración, parche presente o ausente.', 'OVAL expresa la comprobación; **SCAP** es el conjunto de estándares que la incluye y que permite comparar resultados entre escáneres.'],
      ]),
      check(
        'Halden wants its threat intelligence platform to pull indicators automatically from the maritime ISAC server over HTTPS. Which standard defines that exchange, as opposed to the format of the indicators themselves?',
        ['STIX', 'OVAL', 'SCAP', 'TAXII'],
        3,
        'TAXII define cómo se piden y se entregan las colecciones de inteligencia entre cliente y servidor sobre HTTPS. STIX es el formato de los indicadores que viajan dentro, y OVAL y SCAP describen comprobaciones de configuración y vulnerabilidades, no el intercambio de inteligencia.',
      ),
    ],
  },

  // ---- 4.4 Monitorización asistida por modelos ----------------------------------------------
  sp4m6: {
    minutes: 2,
    objectives: ['Siglas oficiales: saber qué aportan y qué no la AI y el ML en la detección'],
    blocks: [
      h('Siglas de la lista oficial: detección asistida por modelos'),
      p('Casi todas las herramientas de esta lección se anuncian como «inteligentes». Conviene saber qué hay debajo para no comprar humo, pero tampoco despreciar lo que sí funciona: la detección por anomalías del SIEM, el UEBA y muchos EDR se apoyan en modelos que aprenden lo normal.'),
      table(COLS, [
        ['**AI** (Artificial Intelligence)', 'Campo amplio de sistemas que hacen tareas asociadas al juicio humano: clasificar, resumir, predecir. En SIEM y SOAR aparece como asistentes que resumen alertas o proponen consultas.', 'Ayuda en el triaje, pero sus conclusiones se verifican antes de actuar; además es superficie de ataque nueva (datos de entrenamiento, instrucciones manipuladas).'],
        ['**ML** (Machine Learning)', 'Rama de la AI que aprende patrones a partir de datos; es la base de la detección por anomalías.', 'Necesita una línea base limpia y ajuste continuo: si aprende durante una intrusión, normaliza lo malicioso, y como toda detección por anomalías produce falsos positivos.'],
      ]),
    ],
  },

  // ---- 4.5 Capacidades de red, sistema operativo, correo y DNS -------------------------------
  sp4m7: {
    minutes: 4,
    objectives: ['Siglas oficiales: distinguir NIDS de NIPS, reconocer RTBH, GPO, FACL y TSIG, y asociar SMTPS, IMAP y POP a sus versiones seguras'],
    blocks: [
      h('Siglas de la lista oficial: red, sistema operativo, correo y DNS'),
      p('El catálogo del 4.5 viene con su propia sopa de letras. Las dos primeras afinan lo que ya sabes del IDS y del IPS: la «N» dice que el sensor mira la **red** y no un equipo. Las demás amplían el catálogo: la directiva de grupo que ya conoces, los permisos finos de ficheros, una defensa de enrutamiento contra el DDoS y los protocolos de correo y DNS que tienen versión segura o autenticada.'),
      table(COLS, [
        ['**NIDS** (Network-based Intrusion Detection System)', 'Sensor de red que recibe una copia del tráfico, por un puerto SPAN o un TAP, fuera del camino real, y genera alertas.', 'Solo avisa: no puede parar el paquete. Si la alerta saltó y el ataque llegó igualmente, era un NIDS.'],
        ['**NIPS** (Network-based Intrusion Prevention System)', 'Sensor colocado en línea, en el camino del tráfico, que puede descartar paquetes y cortar sesiones.', 'Bloquea. El precio: si se cae o se equivoca, afecta al tráfico legítimo, de ahí la decisión entre fallar abierto o cerrado.'],
        ['**RTBH** (Remotely Triggered Black Hole)', 'Técnica de enrutamiento: se anuncia la dirección atacada (o la de origen) hacia una ruta nula para que los routers del borde o del proveedor descarten ese tráfico antes de que sature el enlace.', 'Mitigación de un DDoS volumétrico: se sacrifica la dirección atacada para salvar el resto de servicios.'],
        ['**GPO** (Group Policy Object)', 'Paquete de ajustes de group policy que se vincula a un sitio, un dominio o una unidad organizativa de Active Directory.', '«Cambiar una configuración de seguridad en miles de equipos Windows del dominio» → GPO. Así se impone y se mantiene la baseline.'],
        ['**FACL** (File System Access Control List)', 'Lista de permisos del sistema de archivos que da acceso a usuarias o grupos concretos más allá de propietario, grupo y resto (en Linux, `getfacl` y `setfacl`).', 'Permisos finos sobre ficheros; se revisan para que no dejen más acceso del necesario.'],
        ['**ICMP** (Internet Control Message Protocol)', 'Mensajes de control y error de IP: el ping, «destino inalcanzable», «tiempo agotado».', 'En el firewall se filtra por tipo de mensaje en vez de bloquearlo entero, porque cortarlo del todo rompe el diagnóstico.'],
        ['**URI** (Uniform Resource Identifier)', 'Cadena que identifica un recurso; una URL es un URI que además dice dónde está y cómo llegar.', 'El URL scanning del web filter analiza el URI completo, ruta incluida, y no solo el dominio.'],
        ['**SMTPS** (Simple Mail Transfer Protocol Secure)', 'SMTP protegido con TLS desde el primer byte, en el puerto 465. El envío desde clientes también se protege en el 587 con STARTTLS.', 'Versión segura del envío de correo (SMTP en claro: 25).'],
        ['**IMAP** (Internet Message Access Protocol)', 'Protocolo con el que el cliente lee el correo, que se queda en el servidor y se sincroniza entre dispositivos.', 'En claro va por el 143; la versión segura, IMAPS, por el 993.'],
        ['**POP** (Post Office Protocol)', 'Protocolo (POP3 en su versión actual) que descarga el correo al equipo y normalmente lo borra del servidor.', 'En claro va por el 110; la versión segura, POP3S, por el 995.'],
        ['**TSIG** (Transaction Signature)', 'Firma con un secreto compartido (HMAC) que autentica mensajes DNS entre dos servidores concretos: transferencias de zona y actualizaciones dinámicas.', 'TSIG protege la conversación entre servidores que comparten clave; DNSSEC firma los registros para que cualquier resolutor los verifique.'],
      ]),
      check(
        'Halden wants a network sensor that can drop exploit traffic aimed at the berth-scheduling servers before it arrives, not just report it. How must the sensor be deployed?',
        ['Out of band on a SPAN port, as a NIDS', 'Inline on the traffic path, as a NIPS', 'On each server, as a file integrity monitor', 'On the mail gateway, as a DMARC policy'],
        1,
        'Solo un sensor en línea puede descartar paquetes, porque el tráfico tiene que atravesarlo: eso es un NIPS. Un NIDS en un puerto SPAN recibe una copia y solo puede avisar, el FIM detecta cambios en ficheros después del hecho y DMARC trata el correo, no exploits de red.',
      ),
      check(
        'A volumetric DDoS against one public IP address is saturating the port authority uplink and taking down every other service. The provider offers to discard, at its edge, all traffic sent to that single address. What is this technique called?',
        ['Remotely triggered black hole', 'DNS sinkholing', 'Implicit deny', 'Geographic blocking on the web proxy'],
        0,
        'El RTBH anuncia la dirección atacada hacia una ruta nula para que el tráfico se descarte en el borde del proveedor, antes de saturar el enlace; se sacrifica esa IP para salvar el resto. El sinkhole DNS redirige resoluciones de dominios, el implicit deny no frena volumen que ya llena el enlace y un proxy web está detrás de ese enlace saturado.',
      ),
    ],
  },

  // ---- 4.6 IAM: AAA, OTP, tarjetas y biometría ---------------------------------------------
  sp4m8: {
    minutes: 4,
    objectives: ['Siglas oficiales: elegir entre TACACS+ y RADIUS, ordenar PAP, CHAP y MS-CHAP, distinguir HOTP de TOTP e interpretar la FRR'],
    blocks: [
      h('Siglas de la lista oficial: AAA, códigos de un solo uso, tarjetas y biometría'),
      p('Ya sabes quién decide el acceso y cómo se demuestra la identidad. Estas siglas son las que el examen usa para afinar esas preguntas: qué protocolo AAA usar para administrar la electrónica de red, qué métodos de autenticación antiguos hay que retirar, cómo funciona por dentro el código del token y qué mide un lector biométrico cuando falla. Al final, dos siglas que se leen de dos maneras (PAM y RBAC) y el desarrollo de OAuth.'),
      table(COLS, [
        ['**TACACS+** (Terminal Access Controller Access-Control System Plus)', 'Protocolo AAA nacido en Cisco para administrar equipos de red. Va sobre TCP 49, cifra el cuerpo completo del paquete y separa autenticación, autorización y registro, así que puede autorizar comando a comando.', 'Frente a **RADIUS** (UDP 1812/1813, solo oculta la contraseña y junta autenticación y autorización, pensado para el acceso a la red: Wi-Fi, VPN, 802.1X). «Administradores de switches con autorización por comando» → TACACS+.'],
        ['**PAP** (Password Authentication Protocol)', 'Envía usuario y contraseña en claro.', 'Nunca aceptable fuera de un túnel cifrado; es la respuesta a «qué método expone la contraseña».'],
        ['**CHAP** (Challenge Handshake Authentication Protocol)', 'El servidor envía un reto y el cliente responde con un hash del reto y del secreto compartido; la contraseña no viaja y el reto se repite durante la sesión.', 'Mejora sobre PAP, pero se apoya en MD5 y el servidor guarda el secreto de forma recuperable.'],
        ['**MS-CHAP** (Microsoft Challenge Handshake Authentication Protocol)', 'Variante de Microsoft; la versión 2 añade autenticación mutua y sigue viva dentro de PEAP.', 'Por sí sola cae con ataques de diccionario: solo se tolera dentro de un túnel TLS y validando el certificado del servidor.'],
        ['**HOTP** (HMAC-based One-time Password)', 'Código de un solo uso calculado con HMAC sobre un contador que avanza con cada código; vale hasta que se usa.', 'Contador, no reloj: no caduca con el tiempo y se desincroniza si se generan códigos que nunca llegan al servidor.'],
        ['**TOTP** (Time-based One-time Password)', 'El mismo cálculo, pero el contador es la hora, en ventanas de unos 30 segundos; es el de las apps autenticadoras.', 'Caduca solo y exige relojes sincronizados. **HOTP = evento, TOTP = tiempo.**'],
        ['**PIV** (Personal Identity Verification)', 'Tarjeta inteligente del Gobierno federal estadounidense con certificados para iniciar sesión, firmar y abrir puertas.', 'Es «algo que tienes» con la clave privada protegida en un chip: una tarjeta inteligente con certificado, no un código.'],
        ['**FRR** (False Rejection Rate)', 'Porcentaje de personas legítimas que el lector biométrico rechaza (error de tipo I). Su contrario, la FAR (False Acceptance Rate), mide impostores aceptados (tipo II), y el punto donde ambas coinciden es el CER (Crossover Error Rate).', 'Subir la sensibilidad baja la FAR y sube la FRR; «empleadas rechazadas cada día» = FRR alta. El sistema con menor CER es el más preciso.'],
        ['**CAPTCHA** (Completely Automated Public Turing Test to Tell Computers and Humans Apart)', 'Prueba que distingue a una persona de un programa en formularios de acceso o de registro.', 'Frena el relleno automático de credenciales y las altas masivas, pero no es un factor de autenticación.'],
        ['**GPS** (Global Positioning System)', 'Sistema de posicionamiento por satélite que da la ubicación del dispositivo.', 'Alimenta el factor «somewhere you are», las geocercas y la detección de viajes imposibles; se puede falsear, así que nunca va solo.'],
        ['**PAM** (Pluggable Authentication Modules)', 'Marco modular de Linux con el que cada servicio delega su autenticación; por ejemplo, para añadir MFA a SSH.', 'No es la PAM de privileged access management de esta lección: lee el contexto.'],
        ['**OAuth** (Open Authorization)', 'El marco de autorización delegada con tokens que has visto en federación.', 'Autoriza el acceso a un recurso; la identidad la añade OpenID Connect.'],
        ['**RBAC** (Rule-based Access Control)', 'La misma sigla que role-based, leída como el modelo de reglas iguales para todo el mundo.', 'Si la pista son reglas generales (horario, subred de origen) es rule-based; si son puestos de trabajo, role-based.'],
      ]),
      check(
        'The network team needs every administrator authenticated centrally on switches and routers, with authorization decided command by command and the whole session payload encrypted. Which protocol fits BEST?',
        ['RADIUS', 'TACACS+', 'LDAP', 'Kerberos'],
        1,
        'TACACS+ separa autenticación, autorización y registro, permite autorizar cada comando y cifra el cuerpo completo sobre TCP 49. RADIUS junta autenticación y autorización y solo oculta la contraseña, LDAP es un directorio y Kerberos emite tickets de servicio, no autoriza comandos en un switch.',
      ),
      check(
        'A hardware token issued to a crane technician shows a code that remains valid until it is used, and it drifts out of sync when the button is pressed several times without logging in. What kind of token is it?',
        ['TOTP', 'PIV smart card', 'SMS one-time code', 'HOTP'],
        3,
        'El HOTP calcula cada código con un contador que solo avanza al pulsar, así que el código no caduca con el tiempo y se desincroniza si se generan códigos que el servidor nunca ve. El TOTP usa la hora y caduca en segundos, la PIV es una tarjeta con certificados y el SMS lo genera y envía el servidor.',
      ),
      check(
        'After the biometric gate at the crane depot was set to its strictest sensitivity, no impostor has got through, but operators complain they are turned away several times per shift. Which metric has increased?',
        ['False acceptance rate', 'Crossover error rate', 'False rejection rate', 'Recovery time objective'],
        2,
        'Rechazar a personas legítimas es la tasa de falsos rechazos, que crece al subir la sensibilidad mientras baja la de falsas aceptaciones. La FAR mide impostores admitidos, y aquí ha bajado; el CER es un punto fijo del sistema que sirve para compararlo, y el RTO pertenece a la continuidad de negocio.',
      ),
    ],
  },

  // ---- 4.7 Lenguajes de la automatización ---------------------------------------------------
  sp4m9: {
    minutes: 2,
    objectives: ['Siglas oficiales: reconocer BASH, VBA y SOAP como lenguajes y protocolos de la automatización'],
    blocks: [
      h('Siglas de la lista oficial: los lenguajes de la automatización'),
      p('Los scripts y las integraciones de esta lección están escritos en algo. Tres siglas de la lista nombran esos lenguajes y protocolos, y las tres tienen doble cara: lo que automatiza el equipo de Halden también lo puede automatizar quien ataca.'),
      table(COLS, [
        ['**BASH** (Bourne Again Shell)', 'Intérprete de órdenes de Linux y macOS; sus scripts automatizan altas, copias, rotación de registros y despliegues.', `${RARE} Cuando sale, la idea es que un script ahorra tiempo pero hay que versionarlo, revisarlo y darle dueño, y que un atacante usa el mismo intérprete que ya está instalado.`],
        ['**VBA** (Visual Basic for Applications)', 'Lenguaje de macros de las aplicaciones de Office.', `${RARE} Automatiza documentos y hojas de cálculo, pero las macros son una vía clásica de malware: por eso se bloquean por política las que llegan de Internet.`],
        ['**SOAP** (Simple Object Access Protocol)', 'Protocolo de servicios web con mensajes XML y un contrato formal; la alternativa más ligera es REST con JSON.', 'El SOAR se integra con el resto de herramientas mediante API SOAP o REST, y las credenciales de esas API son secretos que hay que proteger y rotar.'],
      ]),
    ],
  },

  // ---- 4.8 Respuesta a incidentes -----------------------------------------------------------
  sp4m10: {
    minutes: 2,
    objectives: ['Siglas oficiales: distinguir el plan (IRP) del equipo (CIRT) y usar ATT&CK en el threat hunting'],
    blocks: [
      h('Siglas de la lista oficial: el plan, el equipo y el mapa del adversario'),
      p('La preparación de esta lección se resume en dos siglas, un documento y las personas que lo ejecutan, y el threat hunting en una tercera: el catálogo público del que salen las hipótesis.'),
      table(COLS, [
        ['**IRP** (Incident Response Plan)', 'Documento aprobado en la fase de preparación: roles y suplentes, criterios para declarar un incidente, escalado, contactos fuera de banda y comunicación.', 'Es lo que se prueba en un tabletop y lo que se corrige tras las lessons learned.'],
        ['**CIRT** (Computer Incident Response Team)', 'El equipo que ejecuta ese plan; según la organización también se le llama equipo de respuesta a incidentes de seguridad o CERT.', 'No es solo seguridad: incluye TI, asesoría jurídica, comunicación y dirección.'],
        ['**ATT&CK** (Adversarial Tactics, Techniques, and Common Knowledge)', 'Base de conocimiento pública de MITRE que cataloga tácticas (el objetivo del atacante) y técnicas (cómo lo consigue) observadas en ataques reales.', 'Sirve para formular hipótesis de threat hunting y para comprobar qué técnicas cubren ya tus detecciones.'],
      ]),
    ],
  },

  // ---- 4.9 Fuentes de datos ---------------------------------------------------------------
  sp4m11: {
    minutes: 1,
    objectives: ['Siglas oficiales: tratar un PCAP como fuente de contenido y como evidencia'],
    blocks: [
      h('Sigla de la lista oficial: la captura de paquetes'),
      table(COLS, [
        ['**PCAP** (Packet Capture)', 'La captura de paquetes completos y el formato de fichero en que la guardan herramientas como tcpdump o Wireshark.', 'Es la única fuente que contiene el contenido de la conversación, frente a NetFlow, que es metadato. Como evidencia se calcula su hash y entra en la cadena de custodia; si el tráfico iba cifrado, su valor baja mucho.'],
      ]),
    ],
  },
};

export const SP4_ACRONYM_CARDS: Flashcard[] = [
  { id: 'fcpa401', sectionId: 'sp4', front: 'UEM vs MDM', back: 'MDM manages and enforces policy on phones and tablets. UEM (Unified Endpoint Management) extends that to every endpoint type, laptops and desktops included, from a single console.' },
  { id: 'fcpa402', sectionId: 'sp4', front: 'WPA / TKIP vs WPA2 / CCMP vs WPA3', back: 'WPA used TKIP, still built on RC4 and now obsolete. WPA2 uses CCMP (Counter Mode/CBC-MAC Protocol) with AES, and WPA3 adds SAE in personal mode.' },
  { id: 'fcpa403', sectionId: 'sp4', front: 'Why disable WPS?', back: 'The Wi-Fi Protected Setup PIN is checked in two halves, so it falls to brute force in hours and the access point then hands over the passphrase, however long it is.' },
  { id: 'fcpa404', sectionId: 'sp4', front: 'What is OWASP?', back: 'The Open Worldwide Application Security Project, a non-profit that publishes the OWASP Top 10 web risks, verification standards and secure coding guidance.' },
  { id: 'fcpa405', sectionId: 'sp4', front: 'STIX vs TAXII vs AIS', back: 'STIX is the format that describes threat intelligence; TAXII is the HTTPS protocol that transports it. AIS is the free US government program that shares indicators automatically using both.' },
  { id: 'fcpa406', sectionId: 'sp4', front: 'OVAL vs SCAP', back: 'OVAL (Open Vulnerability Assessment Language) is the XML language that expresses a check of system state. SCAP is the wider suite of standards, OVAL included, that lets tools check and score configurations comparably.' },
  { id: 'fcpa407', sectionId: 'sp4', front: 'NIDS vs NIPS', back: 'A NIDS gets a copy of the traffic out of band (SPAN or TAP) and can only alert. A NIPS sits inline and can drop packets, at the cost of affecting legitimate traffic if it fails or misfires.' },
  { id: 'fcpa408', sectionId: 'sp4', front: 'What does RTBH do during a DDoS?', back: 'Remotely Triggered Black Hole routing sends traffic for the targeted (or source) address to a null route at the network or provider edge. It sacrifices that address to keep the uplink and other services alive.' },
  { id: 'fcpa409', sectionId: 'sp4', front: 'What is a GPO?', back: 'A Group Policy Object: a set of policy settings linked to a site, domain or organizational unit in Active Directory. It is how a security baseline is pushed to and kept on domain-joined Windows machines.' },
  { id: 'fcpa410', sectionId: 'sp4', front: 'Secure mail protocols and ports', back: 'SMTPS 465 (or submission on 587 with STARTTLS) replaces SMTP 25; IMAPS 993 replaces IMAP 143; POP3S 995 replaces POP3 110.' },
  { id: 'fcpa411', sectionId: 'sp4', front: 'TSIG vs DNSSEC', back: 'TSIG uses a shared secret (HMAC) to authenticate DNS messages between two specific servers, such as zone transfers and dynamic updates. DNSSEC signs the records themselves so any resolver can validate them.' },
  { id: 'fcpa412', sectionId: 'sp4', front: 'TACACS+ vs RADIUS', back: 'TACACS+ runs over TCP 49, encrypts the whole payload and separates authentication, authorization and accounting, which suits per-command device administration. RADIUS runs over UDP 1812/1813, hides only the password and combines authentication with authorization, which suits network access.' },
  { id: 'fcpa413', sectionId: 'sp4', front: 'PAP vs CHAP vs MS-CHAP', back: 'PAP sends the password in cleartext. CHAP answers a server challenge with a hash so the password never travels; MS-CHAP is the Microsoft variant, weak to dictionary attacks unless wrapped in a TLS tunnel such as PEAP.' },
  { id: 'fcpa414', sectionId: 'sp4', front: 'HOTP vs TOTP', back: 'HOTP derives each code from a counter that moves with every use, so a code stays valid until used. TOTP derives it from the current time, so each code expires within about 30 seconds.' },
  { id: 'fcpa415', sectionId: 'sp4', front: 'What is a PIV card?', back: 'A Personal Identity Verification smart card used across the US federal government. It holds certificates and keys for logon, signing and physical access: something you have.' },
  { id: 'fcpa416', sectionId: 'sp4', front: 'FRR vs FAR vs CER', back: 'FRR is the rate of legitimate users rejected; FAR is the rate of impostors accepted. Raising sensitivity lowers FAR and raises FRR, and the CER is the point where both meet: lower is better.' },
  { id: 'fcpa417', sectionId: 'sp4', front: 'How does MITRE ATT&CK help a threat hunter?', back: 'It catalogues real adversary tactics and techniques, so hunters can build hypotheses around specific techniques and check which ones their detections already cover.' },
  { id: 'fcpa418', sectionId: 'sp4', front: 'PCAP vs NetFlow in an investigation', back: 'A PCAP holds the full packets, so it shows what was actually sent, but it is large and kept briefly. NetFlow is metadata: who talked to whom, when and how much, with no content.' },
  { id: 'fcpa419', sectionId: 'sp4', front: 'IRP vs CIRT', back: 'The IRP (Incident Response Plan) is the approved document: roles, declaration criteria, escalation and contacts. The CIRT is the cross-functional team that carries it out.' },
];

export const SP4_ACRONYM_GLOSSARY: GlossaryEntry[] = [
  // 4.1 Móviles y oficina
  { sectionId: 'sp4', term: 'Unified Endpoint Management (UEM)', def: 'Plataforma que gestiona y aplica políticas a todos los tipos de endpoint (portátiles, sobremesas, móviles y parte del IoT) desde una sola consola; amplía el alcance del MDM, que se limita a móviles.' },
  { sectionId: 'sp4', term: 'Over the Air (OTA) updates', def: 'Actualizaciones de sistema o firmware que llegan por red móvil o Wi-Fi sin conexión por cable; la consola de gestión puede forzarlas y deben ir firmadas.' },
  { sectionId: 'sp4', term: 'USB On the Go (USB OTG)', def: 'Función que permite a un móvil actuar como anfitrión USB y conectar memorias o periféricos; es una vía de exfiltración o de malware que el MDM puede desactivar.' },
  { sectionId: 'sp4', term: 'Electronic Serial Number (ESN)', def: 'Identificador de fábrica de los teléfonos móviles de generaciones antiguas; sirve para identificar el terminal ante el operador o en el inventario.' },
  { sectionId: 'sp4', term: 'Personal Electronic Device (PED)', def: 'Cualquier aparato electrónico personal (móvil, tableta, reloj) que entra en las instalaciones; las políticas BYOD y las zonas restringidas regulan su uso.' },
  { sectionId: 'sp4', term: 'Multifunction Device (MFD)', def: 'Equipo que reúne impresora, escáner, copiadora y fax, con sistema embebido, disco y servicios de red; se endurece como un sistema embebido más.' },
  { sectionId: 'sp4', term: 'Multifunction Printer (MFP)', def: 'Impresora multifunción; guarda en su disco copias de lo que imprime y escanea, así que se sanitiza al retirarla como cualquier otro soporte.' },
  // 4.1 Wireless y aplicaciones
  { sectionId: 'sp4', term: 'Wi-Fi Protected Access (WPA)', def: 'Primera generación de seguridad Wi-Fi, diseñada como sustituto urgente de WEP; cifra con TKIP y hoy se considera heredada: se migra a WPA2 con CCMP o a WPA3.' },
  { sectionId: 'sp4', term: 'Temporal Key Integrity Protocol (TKIP)', def: 'Mecanismo de cifrado de WPA que sigue usando RC4 con claves por paquete; está obsoleto y nunca es la opción segura frente a CCMP.' },
  { sectionId: 'sp4', term: 'Counter Mode/CBC-MAC Protocol (CCMP)', def: 'Protocolo de cifrado de WPA2 basado en AES: modo contador para la confidencialidad y CBC-MAC para la integridad. Es la opción fuerte frente a TKIP.' },
  { sectionId: 'sp4', term: 'Wi-Fi Protected Setup (WPS)', def: 'Emparejamiento Wi-Fi con un PIN de ocho cifras o un botón; el PIN se valida en dos mitades y cae por fuerza bruta, así que se desactiva.' },
  { sectionId: 'sp4', term: 'Wireless Access Point (WAP)', def: 'Equipo que conecta a los clientes inalámbricos con la red cableada; uno instalado sin autorización es un rogue access point.' },
  { sectionId: 'sp4', term: 'Lightweight Extensible Authentication Protocol (LEAP)', def: 'Método EAP propietario de Cisco basado en MS-CHAP; sus credenciales caen con ataques de diccionario y está obsoleto en favor de EAP-TLS o PEAP.' },
  { sectionId: 'sp4', term: 'Wireless TLS (WTLS)', def: 'Capa de seguridad del antiguo Wireless Application Protocol de los primeros móviles con datos; es histórica y hoy se usa TLS normal.' },
  { sectionId: 'sp4', term: 'Software Development Kit (SDK)', def: 'Conjunto de bibliotecas y herramientas para crear aplicaciones; los SDK de terceros incluidos en una app son dependencias que se inventarían y vigilan.' },
  { sectionId: 'sp4', term: 'Open Worldwide Application Security Project (OWASP)', def: 'Fundación abierta que publica el OWASP Top 10 de riesgos web, estándares de verificación y guías de desarrollo seguro.' },
  // 4.3 Inteligencia y comprobaciones
  { sectionId: 'sp4', term: 'Structured Threat Information eXchange (STIX)', def: 'Formato estructurado para describir inteligencia de amenazas (indicadores, actores, campañas y sus relaciones) de modo que una máquina pueda leerla.' },
  { sectionId: 'sp4', term: 'Trusted Automated eXchange of Indicator Information (TAXII)', def: 'Protocolo sobre HTTPS para publicar y consumir colecciones de inteligencia, normalmente en formato STIX, entre servidores y clientes.' },
  { sectionId: 'sp4', term: 'Automated Indicator Sharing (AIS)', def: 'Programa gratuito de la agencia de ciberseguridad estadounidense que intercambia indicadores de máquina a máquina con empresas y administraciones mediante STIX y TAXII.' },
  { sectionId: 'sp4', term: 'Open Vulnerability Assessment Language (OVAL)', def: 'Lenguaje en XML que describe comprobaciones del estado de un sistema (versiones, parches, configuración); forma parte de SCAP.' },
  // 4.3–4.4 Escaneo y monitorización
  { sectionId: 'sp4', term: 'Antivirus (AV)', def: 'Software que detecta, bloquea o pone en cuarentena código malicioso conocido mediante firmas y heurística. No confundir con asset value ni attack vector.' },
  { sectionId: 'sp4', term: 'Artificial Intelligence (AI)', def: 'Campo de sistemas que realizan tareas asociadas al juicio humano, como clasificar o resumir; en seguridad asiste el triaje de alertas, pero sus conclusiones se verifican.' },
  { sectionId: 'sp4', term: 'Machine Learning (ML)', def: 'Rama de la inteligencia artificial que aprende patrones a partir de datos; sostiene la detección por anomalías y necesita una línea base limpia y ajuste continuo.' },
  { sectionId: 'sp4', term: 'Simple Network Management Protocol (SNMP)', def: 'Protocolo para consultar y gestionar equipos de red y recibir sus avisos (traps); las versiones 1 y 2c van en claro y la 3 añade autenticación y cifrado.' },
  // 4.5 Capacidades
  { sectionId: 'sp4', term: 'Network-based Intrusion Detection System (NIDS)', def: 'Sensor de red que analiza una copia del tráfico, fuera del camino real, y genera alertas sin poder bloquear.' },
  { sectionId: 'sp4', term: 'Network-based Intrusion Prevention System (NIPS)', def: 'Sensor de red colocado en línea que puede descartar paquetes y cortar sesiones; si falla o se equivoca, afecta al tráfico legítimo.' },
  { sectionId: 'sp4', term: 'Remotely Triggered Black Hole (RTBH)', def: 'Técnica de enrutamiento que envía a una ruta nula el tráfico hacia (o desde) una dirección concreta para descartarlo en el borde; mitiga un DDoS volumétrico sacrificando el destino atacado.' },
  { sectionId: 'sp4', term: 'Group Policy Object (GPO)', def: 'Conjunto de ajustes de directiva de grupo vinculado a un sitio, dominio o unidad organizativa de Active Directory; impone la baseline en los equipos Windows del dominio.' },
  { sectionId: 'sp4', term: 'File System Access Control List (FACL)', def: 'Lista de permisos de un sistema de archivos que concede acceso a usuarias o grupos concretos más allá de propietario, grupo y resto.' },
  { sectionId: 'sp4', term: 'Internet Control Message Protocol (ICMP)', def: 'Protocolo de mensajes de control y error de IP, como el ping o «destino inalcanzable»; en el firewall se filtra por tipo en lugar de bloquearse entero.' },
  { sectionId: 'sp4', term: 'Uniform Resource Identifier (URI)', def: 'Cadena que identifica un recurso; una URL es un tipo de URI que además indica dónde está y cómo acceder a él.' },
  { sectionId: 'sp4', term: 'Simple Mail Transfer Protocol Secure (SMTPS)', def: 'SMTP protegido con TLS desde el inicio de la conexión, en el puerto 465; sustituye al envío de los clientes en claro; el 25 queda para el relay entre servidores.' },
  { sectionId: 'sp4', term: 'Internet Message Access Protocol (IMAP, IMAPS)', def: 'Protocolo para leer el correo que permanece en el servidor; va en claro por el 143 y protegido con TLS (IMAPS) por el 993.' },
  { sectionId: 'sp4', term: 'Post Office Protocol (POP, POP3, POP3S)', def: 'Protocolo (POP3) que descarga el correo al equipo; va en claro por el 110 y protegido con TLS (POP3S) por el 995.' },
  { sectionId: 'sp4', term: 'Transaction Signature (TSIG)', def: 'Firma con secreto compartido (HMAC) que autentica mensajes DNS entre dos servidores, como transferencias de zona y actualizaciones dinámicas; DNSSEC, en cambio, firma los registros.' },
  // 4.6 IAM
  { sectionId: 'sp4', term: 'Terminal Access Controller Access-Control System Plus (TACACS+)', def: 'Protocolo AAA para administrar equipos de red: TCP 49, cifra todo el cuerpo y separa autenticación, autorización y registro. RADIUS, en cambio, usa UDP y solo oculta la contraseña.' },
  { sectionId: 'sp4', term: 'Password Authentication Protocol (PAP)', def: 'Método de autenticación que envía usuario y contraseña en claro; solo es tolerable dentro de un canal cifrado.' },
  { sectionId: 'sp4', term: 'Challenge Handshake Authentication Protocol (CHAP)', def: 'Autenticación por reto y respuesta: el cliente devuelve un hash del reto y del secreto compartido, así que la contraseña no viaja.' },
  { sectionId: 'sp4', term: 'Microsoft Challenge Handshake Authentication Protocol (MS-CHAP)', def: 'Variante de CHAP de Microsoft; la versión 2 añade autenticación mutua, pero cae con ataques de diccionario si no va dentro de un túnel TLS como PEAP.' },
  { sectionId: 'sp4', term: 'HMAC-based One-time Password (HOTP)', def: 'Código de un solo uso calculado con HMAC sobre un contador que avanza con cada código; no caduca con el tiempo, sino al usarse.' },
  { sectionId: 'sp4', term: 'Time-based One-time Password (TOTP)', def: 'Código de un solo uso calculado a partir de la hora, en ventanas de unos 30 segundos; es el de las apps autenticadoras y exige relojes sincronizados.' },
  { sectionId: 'sp4', term: 'Personal Identity Verification (PIV)', def: 'Tarjeta inteligente del Gobierno federal estadounidense con certificados para iniciar sesión, firmar y acceder a instalaciones.' },
  { sectionId: 'sp4', term: 'False Rejection Rate (FRR)', def: 'Proporción de personas legítimas que un sistema biométrico rechaza; sube cuando se aumenta la sensibilidad, mientras baja la tasa de falsas aceptaciones.' },
  { sectionId: 'sp4', term: 'False Acceptance Rate (FAR)', def: 'Proporción de impostores que un sistema biométrico acepta como legítimos; baja al aumentar la sensibilidad, a costa de más falsos rechazos.' },
  { sectionId: 'sp4', term: 'Crossover Error Rate (CER)', def: 'Punto en el que la tasa de falsas aceptaciones y la de falsos rechazos se igualan; cuanto más bajo, más preciso es el sistema biométrico, y sirve para comparar productos.' },
  { sectionId: 'sp4', term: 'Completely Automated Public Turing Test to Tell Computers and Humans Apart (CAPTCHA)', def: 'Prueba que distingue a una persona de un programa automático en formularios; frena el relleno automático de credenciales, pero no es un factor de autenticación.' },
  { sectionId: 'sp4', term: 'Global Positioning System (GPS)', def: 'Sistema de posicionamiento por satélite; aporta la ubicación para geocercas y para el factor «somewhere you are», aunque puede falsearse.' },
  { sectionId: 'sp4', term: 'Pluggable Authentication Modules (PAM)', def: 'Marco modular de Linux con el que los servicios delegan la autenticación, por ejemplo para añadir MFA a SSH. No confundir con privileged access management.' },
  { sectionId: 'sp4', term: 'Open Authorization (OAuth)', def: 'Marco de autorización delegada en el que una aplicación obtiene acceso limitado a un recurso mediante un token, sin recibir la contraseña.' },
  { sectionId: 'sp4', term: 'Rule-based Access Control (RBAC)', def: 'Control de acceso basado en reglas generales que se aplican a todo el mundo, como horarios o subred de origen; no confundir con role-based access control.' },
  // 4.7 Automatización
  { sectionId: 'sp4', term: 'Bourne Again Shell (BASH)', def: 'Intérprete de órdenes de Linux y macOS cuyos scripts automatizan tareas de administración; los atacantes usan el mismo intérprete ya instalado.' },
  { sectionId: 'sp4', term: 'Visual Basic for Applications (VBA)', def: 'Lenguaje de macros de Office; automatiza documentos, pero las macros son una vía clásica de malware y se bloquean por política las que llegan de Internet.' },
  { sectionId: 'sp4', term: 'Simple Object Access Protocol (SOAP)', def: 'Protocolo de servicios web con mensajes XML y contrato formal; junto con REST, es una de las formas de integrar herramientas por API.' },
  // 4.8 Respuesta a incidentes
  { sectionId: 'sp4', term: 'Computer Incident Response Team (CIRT)', def: 'Equipo multidisciplinar que ejecuta el plan de respuesta a incidentes; según la organización también se le llama CERT.' },
  { sectionId: 'sp4', term: 'Incident Response Plan (IRP)', def: 'Documento aprobado que fija roles, criterios de declaración, escalado, contactos fuera de banda y comunicación durante un incidente.' },
  { sectionId: 'sp4', term: 'MITRE ATT&CK (Adversarial Tactics, Techniques, and Common Knowledge)', def: 'Base de conocimiento pública de MITRE con las tácticas y técnicas de atacantes observadas en ataques reales; orienta el threat hunting y la cobertura de detecciones.' },
  { sectionId: 'sp4', term: 'STARTTLS', def: 'Orden que convierte una conexión de correo que empezó en claro (SMTP por el 587, IMAP, POP3) en una conexión cifrada con TLS; si un atacante la elimina, la sesión sigue en claro.' },
  { sectionId: 'sp4', term: 'Representational State Transfer (REST)', def: 'Estilo de API web sobre HTTP con recursos y verbos (GET, POST…), normalmente con JSON; hoy es más habitual que SOAP.' },
];
