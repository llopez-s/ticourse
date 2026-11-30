import type { Flashcard, GlossaryEntry } from '../../../lib/types';
import type { LessonExpansion } from '../../practical/shared';
import { check, h, p, table } from '../../practical/shared';

const HEAD = ['Sigla', 'Qué es', 'Qué te puede preguntar el examen'];

/** Siglas oficiales SY0-701 del dominio 2: bloques añadidos al final de sus lecciones, tarjetas y glosario. */
export const SP2_ACRONYM_EXPANSIONS: Record<string, LessonExpansion> = {
  sp2m2: {
    minutes: 2,
    objectives: ['Reconocer las siglas oficiales de los canales de mensajería y voz: IM, SPIM, MMS y VoIP'],
    blocks: [
      h('Siglas de la lista oficial: mensajería y voz'),
      p('Los vectores basados en mensajes y en llamadas tienen sus propias siglas en la lista oficial. No cambian lo que ya has visto: el canal es distinto, pero el truco es el mismo, llegar directamente a la persona con algo que parezca normal.'),
      table(HEAD, [
        ['**IM** (Instant Messaging)', 'Mensajería instantánea: chats corporativos o apps de mensajería del móvil.', 'Es uno de los canales del vector **message-based**, junto al correo y el SMS; los enlaces y adjuntos que llegan por chat se tratan igual que los del correo.'],
        ['**SPIM** (Spam over Internet Messaging)', 'Spam enviado por mensajería instantánea en lugar de por correo: mensajes masivos no pedidos con enlaces o anuncios.', 'Si el escenario habla de mensajes no solicitados **en un chat**, el término es SPIM; si llegan por SMS y buscan engañar, es smishing; por voz, vishing.'],
        ['**MMS** (Multimedia Message Service)', 'El servicio de mensajes del móvil que lleva imágenes, audio o vídeo, no solo texto.', 'Une el vector message-based con el **image-based** y el **file-based**: un fichero multimedia malformado puede atacar al programa que lo procesa (el caso Stagefright de Android, en 2015, se disparaba así). Es una sigla de la lista que rara vez protagoniza una pregunta.'],
        ['**VoIP** (Voice over IP)', 'Telefonía que viaja por redes IP en lugar de por la red telefónica clásica.', 'Hace barato el **vishing** y falsificar el número que aparece en pantalla; ante una llamada «de soporte», la defensa es verificar por otro canal, no fiarse del identificador.'],
      ]),
      check(
        'Several port authority employees receive unsolicited bulk messages in the corporate chat application, each one advertising a "free upgrade" with a link. Which term BEST describes this?',
        ['Smishing', 'Vishing', 'SPIM', 'Bluejacking'],
        2,
        'Mensajes masivos no pedidos que llegan por mensajería instantánea son SPIM. Smishing usa SMS, vishing usa llamadas de voz y bluejacking envía mensajes por Bluetooth a dispositivos cercanos, no por una aplicación de chat.',
      ),
    ],
  },
  sp2m4: {
    minutes: 3,
    objectives: ['Relacionar las siglas oficiales SEH, CMS, HTML, SQL y OS con las vulnerabilidades de aplicación, web y sistema operativo'],
    blocks: [
      h('Siglas de la lista oficial: memoria, web y sistema'),
      p('Varias siglas de la lista oficial viven justo en esta lección. Una es nueva y muy de examen, **SEH**, porque es otra forma de aprovechar un buffer overflow; las demás nombran las piezas en las que aparecen las vulnerabilidades que acabas de ver.'),
      table(HEAD, [
        ['**SEH** (Structured Exception Handler)', 'El mecanismo de Windows que decide qué código se ejecuta cuando un programa sufre un error; sus registros se guardan en la pila.', 'Un buffer overflow en la pila puede **sobrescribir el registro SEH** y, al provocar un error, saltar al código del atacante. Sigue siendo un problema de **memoria**: input validation y protecciones del compilador y del sistema (SafeSEH, SEHOP).'],
        ['**CMS** (Content Management System)', 'Plataforma para publicar webs sin programarlas (WordPress, Drupal, Joomla), ampliable con plugins.', 'Un CMS o un plugin sin actualizar es una vulnerabilidad **web** muy común; la respuesta es parchear núcleo y plugins y quitar los que no se usan.'],
        ['**HTML** (Hypertext Markup Language)', 'El lenguaje de marcas con el que se describe una página web.', 'El XSS consiste en colar script dentro del HTML que verá otra persona; el **output encoding** convierte los caracteres especiales para que el navegador los muestre como texto.'],
        ['**SQL** (Structured Query Language)', 'El lenguaje con el que las aplicaciones consultan y modifican una base de datos relacional.', 'Es la «SQL» de SQLi: si el input del usuario acaba dentro de la consulta, se ejecuta como SQL; la corrección son las **parameterized queries**.'],
        ['**OS** (Operating System)', 'El sistema operativo: núcleo, servicios y controladores sobre los que corre todo lo demás.', 'Las vulnerabilidades de **OS** se corrigen con parches del fabricante; un OS en end-of-life ya no los recibe, así que toca reemplazar o aislar.'],
      ]),
      check(
        'During a penetration test, an overly long string sent to a legacy Windows service overwrites the exception handler record on the stack, and the tester gains code execution when the service throws an error. Which vulnerability was exploited?',
        ['Buffer overflow', 'Race condition', 'Malicious update', 'SQL injection'],
        0,
        'Una entrada demasiado larga que sobrescribe memoria de la pila, aquí el registro SEH, es un buffer overflow. No hay dos operaciones compitiendo en el tiempo (race condition), ni una actualización envenenada, ni una consulta a base de datos (SQL injection).',
      ),
    ],
  },
  sp2m6: {
    minutes: 4,
    objectives: ['Explicar las siglas oficiales IoC, PUP, MBR, IRC y P2P y reconocerlas en un escenario de malware'],
    blocks: [
      h('Siglas de la lista oficial: malware y rastros'),
      p('Esta lección traducía síntomas a tipos de malware. Estas siglas completan esa tabla: cómo se llama el rastro que deja un ataque, cómo se etiqueta el software molesto que no llega a malware, dónde se esconde un rootkit de arranque y por qué canales recibe órdenes una botnet.'),
      table(HEAD, [
        ['**IoC** (Indicator of Compromise)', 'Un rastro concreto que demuestra o sugiere que hubo una intrusión: el hash de un fichero, una IP o un dominio de mando y control, una clave de registro.', 'Los IoC se buscan en logs y endpoints y se comparten entre organizaciones como threat intelligence; un IoC es un dato, la conclusión la sacas tú con contexto.'],
        ['**PUP** (Potentially Unwanted Program)', 'Software que la persona instaló, a menudo escondido en el instalador de otro programa gratuito: barras de herramientas, adware, «optimizadores».', 'Si el antivirus lo marca pero la persona «aceptó» instalarlo, es un **PUP**, no un trojan; se parece al bloatware, aunque el bloatware viene ya preinstalado de fábrica.'],
        ['**MBR** (Master Boot Record)', 'El primer sector del disco: contiene el código que arranca el sistema y la tabla de particiones.', 'Un **bootkit** (un rootkit de arranque) se instala en el MBR para ejecutarse **antes** que el sistema operativo; lo previene **secure boot** y se resuelve reconstruyendo desde medios de confianza.'],
        ['**IRC** (Internet Relay Chat)', 'Un protocolo de chat por canales, antiguo y aún vivo.', 'Fue el canal de mando y control clásico de las botnets: los bots se unían a un canal y esperaban órdenes. Tráfico IRC saliente desde un servidor corporativo es una señal de alarma. Sigla heredada de la lista: rara vez aparece en las preguntas.'],
        ['**P2P** (Peer to Peer)', 'Una red en la que cada equipo habla directamente con otros, sin servidor central.', 'Las botnets P2P no tienen un único servidor de mando que apagar, así que son más difíciles de desmantelar; las redes P2P de descargas, además, reparten troyanos.'],
      ]),
      check(
        'After installing a free PDF converter, a user\'s browser shows a new toolbar and a different home page. The installer listed these extras in small print and the user clicked "Accept". How will most antivirus products classify the extras?',
        ['Kernel-mode rootkit', 'Logic bomb with a date trigger', 'Remote access trojan', 'Potentially unwanted program'],
        3,
        'Software que la persona aceptó al instalar otro programa y que cambia el navegador sin causar daño claro es un PUP. Un rootkit se esconde dentro del sistema, una logic bomb espera una fecha o condición y un remote access trojan da control remoto a escondidas; aquí todo estaba a la vista y la persona lo aceptó.',
      ),
      check(
        'Malware on a port authority workstation rewrote the first sector of the disk so that its own code runs before the operating system starts. Which control would have BEST prevented this?',
        ['Account lockout policy', 'Secure boot', 'Input validation', 'Data loss prevention'],
        1,
        'Un bootkit en el MBR ataca la cadena de arranque, y secure boot verifica esa cadena antes de cargar el sistema. El bloqueo de cuentas frena intentos de contraseña, la validación de entradas protege aplicaciones y el DLP vigila la salida de datos: ninguno toca el arranque.',
      ),
    ],
  },
  sp2m7: {
    minutes: 3,
    objectives: ['Reconocer XSRF como otro nombre de CSRF y distinguir los dos sentidos de MAC que aparecen en ataques de red y criptográficos'],
    blocks: [
      h('Siglas de la lista oficial: falsificación de peticiones y las dos MAC'),
      p('Dos detalles de vocabulario que pueden costar una pregunta. El primero: CSRF tiene una segunda grafía en la lista oficial. El segundo: **MAC** significa tres cosas distintas en Security+; aquí salen dos de ellas (la tercera, mandatory access control, es del Dominio 4) y el contexto de la pregunta te dice cuál es.'),
      table(HEAD, [
        ['**XSRF** (Cross-site Request Forgery)', 'Otra forma de escribir **CSRF**: el navegador de una persona con sesión abierta envía una petición que ella no pidió.', 'Si ves XSRF, piensa en CSRF: mismo ataque, misma defensa (anti-CSRF tokens y cookies SameSite).'],
        ['**MAC** (Media Access Control)', 'La dirección física de 48 bits de una tarjeta de red, usada dentro de la red local (capa 2).', 'Aparece en **ARP poisoning** (la IP de la puerta de enlace asociada a la MAC del atacante), en MAC spoofing y en MAC flooding; filtrar por MAC protege poco porque se falsifica con facilidad.'],
        ['**MAC** (Message Authentication Code)', 'Un código que se calcula sobre un mensaje con una clave compartida y viaja junto a él.', 'Garantiza **integridad y autenticidad**: si alguien altera el mensaje sin la clave, el código ya no cuadra. HMAC es la versión basada en hash.'],
      ]),
      check(
        'A port authority API rejects any incoming message whose MAC, computed with a key shared with the client, does not match the one it recomputes. What does the MAC provide in this context?',
        [
          'The hardware address of the sender network card',
          'Integrity and authenticity of the message',
          'A label-based policy enforced by the operating system',
          'Confidentiality of the message payload through encryption',
        ],
        1,
        'En un contexto criptográfico, MAC es message authentication code: demuestra que el mensaje no cambió y que lo generó quien tiene la clave. La dirección de la tarjeta de red es la otra MAC (media access control), la política por etiquetas es mandatory access control, y el MAC no cifra nada.',
      ),
    ],
  },
};

export const SP2_ACRONYM_CARDS: Flashcard[] = [
  { id: 'fcpa201', sectionId: 'sp2', front: 'SPIM vs smishing vs vishing', back: 'SPIM: unsolicited bulk messages over instant messaging (IM). Smishing: phishing by SMS; vishing: phishing by voice call, often cheap VoIP with a spoofed caller ID.' },
  { id: 'fcpa202', sectionId: 'sp2', front: 'What is an SEH overwrite?', back: 'A stack buffer overflow that overwrites the Structured Exception Handler record, so triggering an error jumps to attacker code. Still a memory flaw: input validation, SafeSEH/SEHOP.' },
  { id: 'fcpa203', sectionId: 'sp2', front: 'IoC (Indicator of Compromise): examples', back: 'Concrete artefacts of an intrusion: file hashes, C2 IPs or domains, registry keys, unusual accounts. Hunted in logs and endpoints and shared as threat intelligence.' },
  { id: 'fcpa204', sectionId: 'sp2', front: 'PUP vs trojan', back: 'PUP: software the user technically agreed to install (bundled toolbars, adware); antivirus flags it as unwanted. Trojan: malware disguised as legitimate software with a hidden malicious payload.' },
  { id: 'fcpa205', sectionId: 'sp2', front: 'MBR bootkit: prevention and remediation', back: 'Malware in the Master Boot Record runs before the OS loads. Prevent with secure boot (and measured boot); remediate by rebuilding from trusted media.' },
  { id: 'fcpa206', sectionId: 'sp2', front: 'IRC vs P2P botnet command and control', back: 'IRC: classic centralized C2, bots join a chat channel and wait for orders. P2P: bots talk to each other with no central server, so the botnet is harder to take down.' },
  { id: 'fcpa207', sectionId: 'sp2', front: 'XSRF', back: 'Another spelling of CSRF (cross-site request forgery): the victim\'s authenticated browser sends an unwanted request. Defense: anti-CSRF tokens, SameSite cookies.' },
  { id: 'fcpa208', sectionId: 'sp2', front: 'The three meanings of MAC in Security+', back: 'Media access control: layer-2 hardware address (ARP poisoning, MAC spoofing); message authentication code: keyed integrity tag (HMAC); mandatory access control: label-based access model.' },
];

export const SP2_ACRONYM_GLOSSARY: GlossaryEntry[] = [
  { sectionId: 'sp2', term: 'Instant Messaging (IM)', def: 'Mensajería instantánea, corporativa o personal. Es un canal del vector message-based: enlaces y adjuntos por chat se tratan como los del correo.' },
  { sectionId: 'sp2', term: 'Spam over Internet Messaging (SPIM)', def: 'Spam que llega por mensajería instantánea en lugar de por correo: mensajes masivos no solicitados, a menudo con enlaces maliciosos.' },
  { sectionId: 'sp2', term: 'Multimedia Message Service (MMS)', def: 'Mensajes del móvil con imágenes, audio o vídeo. Un fichero multimedia malformado puede atacar al programa que lo procesa.' },
  { sectionId: 'sp2', term: 'Voice over IP (VoIP)', def: 'Telefonía sobre redes IP. Abarata el vishing y la falsificación del número llamante, así que una llamada no se verifica por el identificador.' },
  { sectionId: 'sp2', term: 'Uniform Resource Locator (URL)', def: 'La dirección completa de un recurso web. En ingeniería social, una URL con un dominio parecido al real (typosquatting) es la pista clásica de phishing.' },
  { sectionId: 'sp2', term: 'Structured Exception Handler (SEH; SafeSEH, SEHOP)', def: 'Mecanismo de Windows que gestiona los errores de un programa; sus registros están en la pila. Sobrescribirlos con un buffer overflow permite desviar la ejecución.' },
  { sectionId: 'sp2', term: 'Content Management System (CMS)', def: 'Plataforma para publicar y gestionar webs, como WordPress o Drupal. Un núcleo o un plugin sin parchear es una vulnerabilidad web muy frecuente.' },
  { sectionId: 'sp2', term: 'Hypertext Markup Language (HTML)', def: 'Lenguaje de marcas de las páginas web. El XSS cuela script dentro del HTML que verá otra persona; el output encoding lo neutraliza.' },
  { sectionId: 'sp2', term: 'Structured Query Language (SQL)', def: 'Lenguaje para consultar y modificar bases de datos relacionales. Si el input del usuario entra en la consulta sin parametrizar, aparece la SQL injection.' },
  { sectionId: 'sp2', term: 'Operating System (OS)', def: 'Sistema operativo: núcleo, servicios y controladores del equipo. Sus vulnerabilidades se corrigen con parches del fabricante; sin soporte, hay que reemplazar o aislar.' },
  { sectionId: 'sp2', term: 'Indicator of Compromise (IoC)', def: 'Rastro concreto de una intrusión, como un hash, una IP o un dominio de mando y control. Se busca en logs y endpoints y se comparte como threat intelligence.' },
  { sectionId: 'sp2', term: 'Potentially Unwanted Program (PUP)', def: 'Software que la persona aceptó instalar, a menudo junto a otro programa, pero que no quería: adware, barras de herramientas, optimizadores. El antivirus lo detecta con esa etiqueta propia, distinta de la de un troyano.' },
  { sectionId: 'sp2', term: 'Master Boot Record (MBR)', def: 'Primer sector del disco, con el código de arranque y la tabla de particiones. Un bootkit se aloja ahí para ejecutarse antes que el sistema; secure boot lo previene.' },
  { sectionId: 'sp2', term: 'Internet Relay Chat (IRC)', def: 'Protocolo de chat por canales. Fue el canal clásico de mando y control de las botnets, así que tráfico IRC saliente desde un servidor es sospechoso.' },
  { sectionId: 'sp2', term: 'Peer to Peer (P2P)', def: 'Red en la que los equipos se comunican directamente sin servidor central. Las botnets P2P son difíciles de desmantelar y las redes de descargas P2P reparten troyanos.' },
  { sectionId: 'sp2', term: 'Cross-site Request Forgery (XSRF)', def: 'Otra grafía de CSRF: el navegador de una persona autenticada envía, sin que ella lo sepa, una petición que la aplicación acepta por su sesión. Se frena con anti-CSRF tokens.' },
  { sectionId: 'sp2', term: 'Media Access Control (MAC)', def: 'Dirección física de 48 bits de una tarjeta de red, usada en la red local. Es la que se falsifica en MAC spoofing y la que el atacante asocia a una IP ajena en ARP poisoning.' },
  { sectionId: 'sp2', term: 'Message Authentication Code (MAC)', def: 'Código calculado sobre un mensaje con una clave compartida que garantiza su integridad y autenticidad. HMAC es la variante basada en una función hash.' },
];
