import type { Flashcard, GlossaryEntry } from '../../../lib/types';
import type { LessonExpansion } from '../../practical/shared';
import { check, h, p, table } from '../../practical/shared';

/** Siglas oficiales SY0-701 del dominio 1: bloques añadidos al final de sus lecciones, tarjetas y glosario. */

const HEAD = ['Sigla', 'Qué es', 'Qué te puede preguntar el examen'];

export const SP1_ACRONYM_EXPANSIONS: Record<string, LessonExpansion> = {
  sp1m4: {
    minutes: 1,
    objectives: ['Reconocer PTZ y UAV como siglas de la vigilancia física'],
    blocks: [
      h('Siglas de la lista oficial: vigilancia física'),
      p('Dos siglas más que acompañan a la **video surveillance** de esta lección. Las dos amplían lo que ve el sistema de vigilancia; ninguna sustituye a un guardia que razona.'),
      table(HEAD, [
        ['**PTZ** (Pan-tilt-zoom)', 'Cámara que gira en horizontal, se inclina en vertical y acerca la imagen a distancia; una sola cubre una zona amplia y puede seguir a una persona.', 'Que la reconozcas como control detectivo de vigilancia. Mientras mira a un lado deja de ver el otro, así que no sustituye a varias cámaras fijas en un punto crítico.'],
        ['**UAV** (Unmanned Aerial Vehicle)', 'Dron: aeronave sin piloto a bordo. Puede patrullar un perímetro grande con cámara, pero también es una amenaza que sobrevuela vallas y graba o deja caer dispositivos.', 'Que aparezca como vigilancia de perímetros extensos (un puerto, un parque solar) o como riesgo que las vallas y los bollards no paran.'],
      ]),
    ],
  },
  sp1m5: {
    minutes: 1,
    objectives: ['Situar la UAT dentro de los test results de un cambio'],
    blocks: [
      h('Siglas de la lista oficial: pruebas antes del cambio'),
      p('Los **test results** que pide el CAB no son solo pruebas técnicas en staging. Cuando el cambio afecta a lo que hacen las personas, falta una prueba más: que quien va a usarlo confirme que le sirve.'),
      table(HEAD, [
        ['**UAT** (User Acceptance Testing)', 'Prueba final en la que usuarias reales del negocio comprueban, en un entorno de pruebas, que el cambio hace lo que necesitan antes de pasarlo a producción.', 'Que la sitúes al final de las pruebas y antes de la aprobación o el despliegue: si el negocio no la ha validado, el cambio no está listo aunque los tests técnicos pasen.'],
      ]),
    ],
  },
  sp1m6: {
    minutes: 4,
    objectives: ['Reconocer las siglas oficiales de modos de cifrado, integridad, firmas e intercambio efímero de claves'],
    blocks: [
      h('Siglas de la lista oficial: modos de cifrado de bloque'),
      p('AES cifra en bloques de 128 bits. Lo que decide si el resultado es seguro no es solo el algoritmo, sino **cómo se encadenan esos bloques**: el modo de operación. Todos se apoyan en una operación muy simple, el XOR, que combina los datos con una clave o con el bloque anterior.'),
      table(HEAD, [
        ['**XOR** (Exclusive Or)', 'Operación bit a bit que da 1 cuando los bits son distintos. Aplicarla dos veces con la misma clave devuelve el original, por eso los cifrados la usan para mezclar datos y clave.', 'Sigla de la lista que rara vez sale como pregunta; sí puede aparecer como «ofuscación con XOR» en malware, que no es cifrado serio.'],
        ['**ECB** (Electronic Code Book)', 'Cada bloque se cifra por separado con la misma clave: dos bloques iguales en claro dan dos bloques iguales cifrados, y los patrones se ven.', 'Que lo identifiques como el modo inseguro: si en el escenario «se ve la forma de la imagen» en el cifrado, es ECB.'],
        ['**CBC** (Cipher Block Chaining)', 'Cada bloque se combina con XOR con el bloque cifrado anterior; el primero usa un vector de inicialización (IV). Oculta patrones, pero cifra en serie y no protege la integridad por sí solo.', 'Que lo distingas de ECB por el encadenamiento y el IV, y de GCM porque no autentica los datos.'],
        ['**CFB** (Cipher Feedback)', 'Convierte el cifrado de bloque en algo parecido a un cifrado de flujo: cifra el bloque cifrado anterior y lo mezcla con XOR con el texto en claro.', 'Sigla de contexto: basta con saber que es un modo de operación encadenado, como CBC.'],
        ['**CTM** (Counter Mode)', 'Cifra un contador que aumenta en cada bloque y mezcla el resultado con XOR con los datos. Fuera de CompTIA casi siempre se escribe CTR.', 'Que sepas que permite cifrar bloques en paralelo y que es la base de GCM; en preguntas suele aparecer como «counter mode».'],
        ['**GCM** (Galois Counter Mode)', 'Counter mode más una etiqueta de autenticación: cifra y a la vez detecta cualquier modificación. AES-GCM es el modo habitual de TLS 1.3.', 'Que lo elijas cuando piden confidencialidad **e** integridad con buen rendimiento; frente a CBC, añade la autenticación.'],
      ]),
      check(
        'An analyst encrypts a bitmap image with AES and notices that the outline of the original picture is still visible in the encrypted file. Which block cipher mode was MOST likely used?',
        ['GCM', 'CBC', 'ECB', 'Counter mode'],
        2,
        'ECB cifra cada bloque por separado, así que los bloques iguales del original salen iguales y el dibujo se intuye. CBC encadena cada bloque con el anterior y counter mode y GCM mezclan un contador distinto en cada bloque, así que ninguno deja ver los patrones.',
      ),
      h('Siglas de la lista oficial: integridad, firmas y claves efímeras'),
      p('El hash de la lección responde a «¿ha cambiado?». Estas siglas afinan la pregunta: ¿un error accidental o una manipulación?, ¿quién puede comprobarlo?, ¿qué pasa con el tráfico de ayer si mañana roban la clave del servidor?'),
      table(HEAD, [
        ['**CRC** (Cyclic Redundancy Check)', 'Suma de control que detecta errores accidentales de transmisión o de disco. No tiene clave: quien modifica los datos recalcula el CRC y nadie lo nota.', 'Que no lo confundas con un control de seguridad: detecta ruido, no manipulación intencionada.'],
        ['**HMAC** (Hash-based Message Authentication Code)', 'Hash calculado con una clave secreta compartida. Quien tiene la clave puede comprobar que el mensaje no cambió y que lo generó alguien que también la tiene.', 'Que lo elijas para integridad y autenticidad entre dos partes con clave compartida. No da non-repudiation: las dos partes tienen la misma clave, así que cualquiera de ellas pudo generarlo.'],
        ['**DSA** (Digital Signature Algorithm)', 'Estándar del NIST pensado solo para firmar y verificar, no para cifrar datos.', 'Que lo reconozcas como algoritmo de firma digital: integridad, autenticidad y non-repudiation.'],
        ['**ECDSA** (Elliptic Curve Digital Signature Algorithm)', 'La versión de DSA sobre curvas elípticas: firmas con la misma fortaleza y claves mucho más cortas.', 'Que lo prefieras para firmar en dispositivos con pocos recursos (IoT, móviles) y en certificados modernos.'],
        ['**DHE** (Diffie-Hellman Ephemeral)', 'Diffie-Hellman con claves nuevas en cada sesión que se descartan al terminar.', 'Que lo asocies con perfect forward secrecy.'],
        ['**ECDHE** (Elliptic Curve Diffie-Hellman Ephemeral)', 'Lo mismo sobre curvas elípticas; es el key exchange que usa TLS 1.3 en casi todas las conexiones.', 'Igual que DHE: elección correcta cuando piden PFS con buen rendimiento.'],
        ['**PFS** (Perfect Forward Secrecy)', 'Propiedad por la que robar hoy la private key del servidor no permite descifrar sesiones grabadas en el pasado, porque cada sesión usó claves efímeras ya destruidas.', 'El escenario típico: alguien graba tráfico durante meses y luego roba la clave. Con DHE / ECDHE las sesiones antiguas siguen protegidas; con intercambio RSA sin claves efímeras, no.'],
      ]),
      check(
        'Two internal microservices share a secret key. Each API message must be verifiable as unaltered and as coming from a holder of that key. Which mechanism BEST meets this requirement?',
        ['A CRC appended to each message', 'An HMAC computed with the shared key', 'A plain SHA-256 hash of each message', 'AES-256 in ECB mode'],
        1,
        'El HMAC mezcla el hash con la clave compartida, así que solo quien tiene la clave puede generarlo o comprobarlo. Un CRC o un SHA-256 sin clave los recalcula cualquiera que modifique el mensaje, y AES en ECB da confidencialidad, no integridad.',
      ),
      check(
        'An attacker has recorded months of a company\'s TLS traffic and later steals the web server\'s private key. Which configuration would have kept the recorded sessions from being decrypted?',
        ['A 4096-bit RSA key used for key transport', 'OCSP stapling on the web server', 'A wildcard certificate for the domain', 'ECDHE key exchange'],
        3,
        'ECDHE genera claves efímeras en cada sesión y las destruye, lo que da perfect forward secrecy: la private key robada no sirve para el tráfico grabado. Con RSA como transporte de la clave de sesión, esa private key descifra todo lo grabado; OCSP stapling y el wildcard no influyen en el cifrado de la sesión.',
      ),
      h('Siglas de la lista oficial: cifrado en disco y algoritmos veteranos'),
      table(HEAD, [
        ['**AES-256** (Advanced Encryption Standard 256-bit)', 'AES con clave de 256 bits; el bloque sigue siendo de 128 bits. Es la opción simétrica más fuerte del estándar.', 'Que lo elijas cuando piden el cifrado simétrico más robusto para datos en reposo o en tránsito.'],
        ['**SED** (Self-encrypting Drive)', 'Disco cuyo propio controlador cifra todo lo que se escribe, sin gastar CPU del equipo; la clave nunca sale del disco y se desbloquea al arrancar.', 'Que lo reconozcas como cifrado completo en hardware: protege los datos en reposo si roban el disco apagado, igual que FDE, pero sin coste de rendimiento.'],
        ['**IDEA** (International Data Encryption Algorithm)', 'Cifrado simétrico de bloque de los años noventa (bloque de 64 bits, clave de 128) que usaban las primeras versiones de PGP.', 'Sigla de la lista que rara vez sale como pregunta; si aparece, es un algoritmo simétrico heredado, no una opción moderna.'],
        ['**RACE** (Research and Development in Advanced Communications Technologies in Europe)', 'Programa europeo de investigación en telecomunicaciones de finales de los ochenta y principios de los noventa; de él salió RIPEMD.', 'Sigla de la lista que rara vez sale como pregunta: solo explica el nombre de RIPEMD.'],
        ['**RIPEMD** (RACE Integrity Primitives Evaluation Message Digest)', 'Familia de funciones hash europea; la variante RIPEMD-160 da un digest de 160 bits y aún se usa en las direcciones de Bitcoin.', 'Sigla de la lista que rara vez sale como pregunta; si aparece, es un hash (integridad), no un cifrado.'],
      ]),
      check(
        'A company wants every laptop drive encrypted at rest without consuming host CPU, with the encryption key never leaving the storage device. Which solution BEST fits?',
        ['Self-encrypting drives', 'EFS on each user folder', 'TLS for all file transfers', 'Tokenization of stored files'],
        0,
        'Un self-encrypting drive cifra en su propio controlador y guarda la clave dentro del disco, sin gastar CPU del equipo. EFS cifra solo ficheros concretos usando el sistema operativo, TLS protege datos en tránsito y la tokenización sustituye datos sensibles, no cifra discos.',
      ),
    ],
  },
  sp1m7: {
    minutes: 3,
    objectives: ['Reconocer los formatos, estándares y protocolos de certificados de la lista oficial de siglas'],
    blocks: [
      h('Siglas de la lista oficial: formatos y estándares de certificados'),
      p('Ya sabes qué es un certificado y quién lo firma. En el día a día, además, toca moverlo de un servidor a otro, entender sus campos y emitirlo en cientos de dispositivos. Para eso están estas siglas.'),
      table(HEAD, [
        ['**PKCS** (Public Key Cryptography Standards)', 'Familia de estándares numerados nacida en RSA Laboratories: PKCS #1 define RSA, PKCS #7 empaqueta mensajes firmados y cadenas de certificados, PKCS #10 es el formato del CSR y PKCS #12 el contenedor con la clave privada.', 'Que asocies cada número a su uso, sobre todo #10 (la solicitud) frente a #12 (certificado con su clave privada).'],
        ['**P12** (PKCS #12)', 'Fichero binario (.p12, en Windows también .pfx) que guarda el certificado, su clave privada y a menudo la cadena, protegido con contraseña.', 'Que lo elijas cuando hay que exportar o mover un certificado **junto con su clave privada** en un solo fichero.'],
        ['**PEM** (Privacy Enhanced Mail)', 'Formato de texto en Base64 entre líneas «-----BEGIN CERTIFICATE-----»; el nombre viene de un antiguo estándar de correo. Puede contener un certificado, una cadena o una clave.', 'Que lo reconozcas como el formato de texto que se abre con un editor y se pega en la configuración de un servidor web, frente al binario P12.'],
        ['**OID** (Object Identifier)', 'Identificador numérico con puntos que nombra campos y usos dentro de un certificado; por ejemplo, 1.3.6.1.5.5.7.3.1 indica autenticación de servidor TLS.', 'Que sepas que las extensiones y políticas del certificado se identifican por OID.'],
        ['**SCEP** (Simple Certificate Enrollment Protocol)', 'Protocolo para que routers, móviles y equipos gestionados pidan y reciban certificados automáticamente, sin que nadie genere un CSR a mano.', 'Que lo elijas cuando hay que emitir certificados a muchos dispositivos, por ejemplo desde una plataforma de gestión de móviles.'],
        ['**PGP** (Pretty Good Privacy)', 'Sistema para cifrar y firmar correos y ficheros que no depende de una CA: cada persona firma las claves de quien conoce (**web of trust**). GPG es su implementación libre.', 'Que distingas la confianza descentralizada de PGP de la jerarquía de CAs de una PKI.'],
        ['**KEK** (Key Encryption Key)', 'Clave que solo sirve para cifrar otras claves. Los datos se cifran con su propia clave y esta se guarda cifrada con la KEK, que vive en un KMS o un HSM.', 'Que la reconozcas en la gestión de claves: rotar la KEK obliga a volver a cifrar solo las claves, no todos los datos.'],
        ['**RA** (Recovery Agent)', 'Cuenta autorizada para recuperar datos o claves cifradas de otra persona, por ejemplo el agente de recuperación de EFS en un dominio Windows.', 'Que no la confundas con la Registration Authority: esta RA recupera claves, va de la mano del key escrow y no verifica identidades.'],
        ['**SAN** (Storage Area Network)', 'Red dedicada de almacenamiento por bloques que comparten varios servidores.', 'Una trampa de lectura: el SAN de un certificado es el Subject Alternative Name; si el enunciado habla de discos y cabinas, es la red de almacenamiento.'],
      ]),
      check(
        'An administrator must move a web server\'s certificate together with its private key to a new Windows server, using a single password-protected file. Which format should be used?',
        ['A PEM file with only the certificate', 'A PKCS #10 request', 'A PKCS #12 (.p12/.pfx) file', 'A DER-encoded .cer file'],
        2,
        'PKCS #12 es el contenedor binario protegido con contraseña que lleva el certificado y su clave privada juntos. Un PEM o un .cer con solo el certificado no llevan la clave privada, y PKCS #10 es el formato de la solicitud (CSR), no de un certificado emitido.',
      ),
    ],
  },
};

export const SP1_ACRONYM_CARDS: Flashcard[] = [
  { id: 'fcpa101', sectionId: 'sp1', front: 'ECB vs CBC vs GCM: which mode leaks patterns, which chains blocks, and which also authenticates?', back: 'ECB encrypts each block independently and leaks patterns. CBC chains each block with the previous one using an IV, and GCM is counter mode plus an authentication tag (confidentiality and integrity).' },
  { id: 'fcpa102', sectionId: 'sp1', front: 'HMAC vs digital signature: which one provides non-repudiation?', back: 'Only the digital signature. An HMAC uses a shared secret key, so either party could have produced it: integrity and authenticity, but no non-repudiation.' },
  { id: 'fcpa103', sectionId: 'sp1', front: 'What does CRC detect, and why is it not a security control?', back: 'Accidental errors in transmission or storage. It has no key, so an attacker who changes the data can simply recalculate it.' },
  { id: 'fcpa104', sectionId: 'sp1', front: 'What is Perfect Forward Secrecy (PFS) and which key exchanges provide it?', back: 'Stealing the server\'s long-term private key does not decrypt previously recorded sessions. It comes from ephemeral exchanges such as DHE and ECDHE.' },
  { id: 'fcpa105', sectionId: 'sp1', front: 'DSA and ECDSA: what are they used for?', back: 'Digital signatures only, not data encryption. ECDSA reaches the same strength with much shorter keys, which suits IoT and mobile devices.' },
  { id: 'fcpa106', sectionId: 'sp1', front: 'What is a self-encrypting drive (SED)?', back: 'A drive whose own controller encrypts everything written to it, with no host CPU cost. The key stays inside the drive.' },
  { id: 'fcpa107', sectionId: 'sp1', front: 'What is a Key Encryption Key (KEK)?', back: 'A key used only to encrypt other keys, usually held in a KMS or HSM. Rotating it means re-encrypting the keys, not all the data.' },
  { id: 'fcpa108', sectionId: 'sp1', front: 'PKCS #10 vs PKCS #12?', back: 'PKCS #10 is the format of a certificate signing request (CSR). PKCS #12 (.p12/.pfx) is a password-protected bundle with the certificate and its private key.' },
  { id: 'fcpa109', sectionId: 'sp1', front: 'PEM vs P12: how do they differ?', back: 'PEM is Base64 text between BEGIN/END lines and can hold a certificate, a chain or a key. P12 is a binary, password-protected container meant to move a certificate together with its private key.' },
  { id: 'fcpa110', sectionId: 'sp1', front: 'What is an OID in a certificate?', back: 'An Object Identifier: a dotted number that names a field, extension or policy, such as 1.3.6.1.5.5.7.3.1 for TLS server authentication.' },
  { id: 'fcpa111', sectionId: 'sp1', front: 'Which protocol lets routers and managed mobile devices request certificates automatically?', back: 'SCEP (Simple Certificate Enrollment Protocol), often driven by a mobile device management platform.' },
  { id: 'fcpa112', sectionId: 'sp1', front: 'PGP trust model vs PKI trust model?', back: 'PGP uses a decentralized web of trust where users sign each other\'s keys. A PKI relies on a hierarchy of certificate authorities.' },
  { id: 'fcpa113', sectionId: 'sp1', front: 'Where does User Acceptance Testing (UAT) fit in change management?', back: 'After the technical tests and before production: business users confirm the change does what they need.' },
];

export const SP1_ACRONYM_GLOSSARY: GlossaryEntry[] = [
  { sectionId: 'sp1', term: 'Advanced Encryption Standard 256-bit (AES-256)', def: 'AES con clave de 256 bits (el bloque sigue siendo de 128). Es la variante simétrica más robusta del estándar.' },
  { sectionId: 'sp1', term: 'Cyclic Redundancy Check (CRC)', def: 'Suma de control que detecta errores accidentales de transmisión o almacenamiento. Sin clave, no protege frente a manipulación: quien cambia los datos la recalcula.' },
  { sectionId: 'sp1', term: 'Counter Mode (CTM, CTR)', def: 'Modo de cifrado de bloque que cifra un contador y lo combina con XOR con los datos; permite trabajar en paralelo. Fuera de CompTIA se escribe CTR (counter).' },
  { sectionId: 'sp1', term: 'Diffie-Hellman Ephemeral (DHE)', def: 'Diffie-Hellman con claves nuevas en cada sesión que se descartan al terminar; aporta perfect forward secrecy.' },
  { sectionId: 'sp1', term: 'Cipher Block Chaining (CBC)', def: 'Modo de cifrado de bloque que combina cada bloque con el cifrado anterior mediante XOR y arranca con un vector de inicialización. Oculta patrones, pero no autentica los datos.' },
  { sectionId: 'sp1', term: 'Cipher Feedback (CFB)', def: 'Modo de cifrado de bloque que cifra el bloque cifrado anterior y lo mezcla con el texto en claro, de forma parecida a un cifrado de flujo.' },
  { sectionId: 'sp1', term: 'Digital Signature Algorithm (DSA)', def: 'Estándar del NIST para firmar y verificar firmas digitales; no se usa para cifrar datos.' },
  { sectionId: 'sp1', term: 'Electronic Code Book (ECB)', def: 'Modo de cifrado de bloque que cifra cada bloque por separado: bloques iguales dan resultados iguales y se ven los patrones. Se considera inseguro.' },
  { sectionId: 'sp1', term: 'Elliptic Curve Digital Signature Algorithm (ECDSA)', def: 'Versión de DSA sobre curvas elípticas: firmas digitales con claves mucho más cortas, útil en IoT, móviles y certificados modernos.' },
  { sectionId: 'sp1', term: 'Incident Response (IR)', def: 'Respuesta a incidentes: el proceso organizado para preparar, detectar, contener, erradicar, recuperar y aprender de un incidente de seguridad. No confundir con IR de infrarrojos en los sensores.' },
  { sectionId: 'sp1', term: 'Key Encryption Key (KEK)', def: 'Clave que solo cifra otras claves; las claves de datos se guardan cifradas con ella, normalmente dentro de un KMS o un HSM.' },
  { sectionId: 'sp1', term: 'Galois Counter Mode (GCM, AES-GCM)', def: 'Counter mode con una etiqueta de autenticación: cifra y detecta modificaciones a la vez. AES-GCM es el modo habitual de TLS 1.3.' },
  { sectionId: 'sp1', term: 'Hash-based Message Authentication Code (HMAC)', def: 'Hash calculado con una clave secreta compartida: da integridad y autenticidad entre quienes tienen la clave, pero no non-repudiation.' },
  { sectionId: 'sp1', term: 'International Data Encryption Algorithm (IDEA)', def: 'Cifrado simétrico de bloque de los años noventa (bloque de 64 bits, clave de 128) que usaban las primeras versiones de PGP. Hoy es heredado.' },
  { sectionId: 'sp1', term: 'Pan-tilt-zoom (PTZ)', def: 'Cámara de vigilancia que gira, se inclina y acerca la imagen por control remoto; cubre una zona amplia, pero solo ve hacia donde apunta.' },
  { sectionId: 'sp1', term: 'Recovery Agent (RA)', def: 'Cuenta autorizada para recuperar datos o claves cifradas de otra persona (por ejemplo, el agente de recuperación de EFS). No es la Registration Authority de la PKI.' },
  { sectionId: 'sp1', term: 'New Technology File System (NTFS)', def: 'Sistema de ficheros de Windows con permisos por fichero y cifrado EFS; al copiar ficheros a FAT o exFAT se pierden esos permisos y el cifrado EFS.' },
  { sectionId: 'sp1', term: 'Research and Development in Advanced Communications Technologies in Europe (RACE)', def: 'Programa europeo de investigación en telecomunicaciones del que salió la función hash RIPEMD.' },
  { sectionId: 'sp1', term: 'Object Identifier (OID)', def: 'Identificador numérico con puntos que nombra campos, extensiones y políticas de un certificado, como 1.3.6.1.5.5.7.3.1 para autenticación de servidor TLS.' },
  { sectionId: 'sp1', term: 'PKCS #12 file (P12)', def: 'Contenedor binario (.p12 o .pfx) protegido con contraseña que guarda un certificado con su clave privada y, a menudo, la cadena.' },
  { sectionId: 'sp1', term: 'RACE Integrity Primitives Evaluation Message Digest (RIPEMD)', def: 'Familia de funciones hash europea; RIPEMD-160 da un digest de 160 bits y se usa todavía en direcciones de Bitcoin.' },
  { sectionId: 'sp1', term: 'Storage Area Network (SAN)', def: 'Red dedicada de almacenamiento por bloques compartida por varios servidores. No confundir con el Subject Alternative Name de un certificado.' },
  { sectionId: 'sp1', term: 'Privacy Enhanced Mail (PEM)', def: 'Formato de texto Base64 entre líneas BEGIN/END para certificados, cadenas y claves; toma el nombre de un antiguo estándar de correo seguro.' },
  { sectionId: 'sp1', term: 'Perfect Forward Secrecy (PFS)', def: 'Propiedad por la que robar la clave privada de un servidor no descifra sesiones pasadas, porque cada sesión usó claves efímeras (DHE, ECDHE) ya destruidas.' },
  { sectionId: 'sp1', term: 'Pretty Good Privacy (PGP)', def: 'Sistema para cifrar y firmar correos y ficheros con un modelo de confianza descentralizado (web of trust) en lugar de CAs. GPG es su implementación libre.' },
  { sectionId: 'sp1', term: 'Simple Certificate Enrollment Protocol (SCEP)', def: 'Protocolo con el que routers, móviles y equipos gestionados piden y reciben certificados automáticamente, a menudo desde una plataforma de gestión de móviles.' },
  { sectionId: 'sp1', term: 'Public Key Cryptography Standards (PKCS)', def: 'Familia de estándares numerados de criptografía de clave pública: PKCS #1 (RSA), #7 (mensajes firmados y cadenas), #10 (CSR) y #12 (certificado con clave privada).' },
  { sectionId: 'sp1', term: 'Self-encrypting Drive (SED)', def: 'Disco que cifra en su propio controlador todo lo que se escribe, sin coste de CPU para el equipo; la clave no sale del disco.' },
  { sectionId: 'sp1', term: 'Secure Hashing Algorithm (SHA)', def: 'Familia de funciones hash publicada por el NIST: SHA-1 (obsoleta), SHA-2 (SHA-256, SHA-512) y SHA-3. Dan integridad, no confidencialidad.' },
  { sectionId: 'sp1', term: 'User Acceptance Testing (UAT)', def: 'Prueba final en la que usuarias del negocio confirman, en un entorno de pruebas, que un cambio hace lo que necesitan antes de llevarlo a producción.' },
  { sectionId: 'sp1', term: 'Unmanned Aerial Vehicle (UAV)', def: 'Dron sin piloto a bordo. Puede vigilar perímetros extensos y también es una amenaza que sobrevuela vallas para grabar o dejar dispositivos.' },
  { sectionId: 'sp1', term: 'Exclusive Or (XOR)', def: 'Operación bit a bit que da 1 cuando los bits son distintos; los cifrados la usan para combinar datos y clave, y aplicada dos veces devuelve el original.' },
  { sectionId: 'sp1', term: 'Distinguished Encoding Rules (DER)', def: 'Codificación binaria de certificados y claves; es el mismo contenido que PEM, pero sin Base64 ni líneas BEGIN/END.' },
  { sectionId: 'sp1', term: 'File Allocation Table (FAT)', def: 'Sistema de archivos antiguo (FAT32, exFAT) sin permisos por usuario ni cifrado EFS; al copiar a FAT se pierden las protecciones de NTFS.' },
];
