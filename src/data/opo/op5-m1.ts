import type { Module } from '../../lib/types';
import { VIDEO_INVENTORY } from '../security/video-inventory';

const chapters = VIDEO_INVENTORY.find(video => video.id === 'bind-arcedo')?.chapters ?? [];

// ---------------------------------------------------------------------------
// OP5M1 — Directorios y LDAP: modelo de datos (RFC 4512, 4514, 4519), LDAPv3
// (RFC 4511): operaciones, bind anónimo / no autenticado / simple / SASL (RFC 4513),
// búsqueda y filtros (RFC 4515), códigos de resultado, referencias, puertos 389 y 636
// (IANA), StartTLS frente a LDAPS, e integración de una aplicación (NOM-APP).
// Fuentes: docs/superpowers/sources/2026-11-29-op5-fuentes.md (§1, §2, §3, §18, §19)
// y, para lo de Microsoft, 2026-11-29-op5-fuentes-microsoft.md (A7, A14, A15, B20, B22).
// Escenario: canon docs/superpowers/canon/arcedo.md §7f y §7c.
// ---------------------------------------------------------------------------
export const OP5_M1: Module = {
  id: 'op5m1',
  sectionId: 'op5',
  title: 'Directorios y LDAP: modelo de datos, operaciones, búsqueda y conexión segura',
  minutes: 28,
  objectives: [
    'Describir el modelo de datos de LDAP según la RFC 4512 (DIT, entrada, atributos de usuario y operacionales, RDN y DN, clases abstractas, estructurales y auxiliares con su OID, esquema y DSE raíz) y escribir un DN del Consorcio con las reglas de la RFC 4514',
    'Enumerar las operaciones de LDAPv3 (RFC 4511) y distinguir los mecanismos de autenticación de la RFC 4513: bind anónimo, no autenticado, nombre y contraseña, y SASL, con el código de resultado que devuelve cada fallo',
    'Construir una búsqueda con su base, su ámbito (`baseObject` 0, `singleLevel` 1, `wholeSubtree` 2), un filtro de la RFC 4515 con sus escapes, sus límites y los atributos pedidos, y reconocer una referencia y una referencia de continuación',
    'Comparar StartTLS sobre el puerto 389 (RFC 4511 y 4513) con el puerto 636 «ldaps», que solo figura en el registro de IANA y en la documentación de Microsoft, no en las RFC de LDAPv3',
    'Explicar cómo se integra una aplicación como NOM-APP con el directorio (cuenta de consulta, búsqueda y bind como la persona) y por qué un bind simple sin TLS, una contraseña vacía o un valor sin escapar rompen la autenticación',
  ],
  blocks: [
    {
      t: 'p',
      md: 'La aplicación de gestión de nóminas del Consorcio Provincial de Arcedo, **NOM-APP** (`10.20.72.14`, en el CPD), no guarda contraseñas propias: cuando alguien entra, pregunta al **directorio**. Se conecta con la cuenta de servicio `svc-nominas`, busca a la persona y repite la autenticación con las credenciales que esa persona acaba de teclear. El directorio es el de Active Directory, `ad.arcedo.example`, que sirven DC1 (`10.20.72.11`) y DC2 (`10.20.72.12`), y el idioma en que NOM-APP le habla es **LDAP** (*Lightweight Directory Access Protocol*, protocolo ligero de acceso a directorios). Active Directory habla LDAP, pero tiene mucho más (dominios, grupos, directivas): eso es la lección `op5m2`. Aquí se baja al protocolo en sí, el que comparte cualquier directorio: cómo se nombran las entradas, qué operaciones existen, cómo se escribe una búsqueda, qué significa cada código de respuesta y cómo se protege la conexión.',
    },
    {
      t: 'links',
      title: 'Antes de seguir',
      items: [
        { label: 'Security+: identidades, federación, control de acceso y MFA, con LDAP frente a SAML y OAuth (sp4m8)', href: '/learn/sp4m8' },
        { label: 'DNS en la organización: los registros SRV `_ldap` que localizan los controladores de dominio (lección op3m2)', href: '/learn/op3m2' },
      ],
    },
    { t: 'h', text: 'Qué normas definen LDAP' },
    {
      t: 'p',
      md: 'LDAP nació como una forma sencilla de acceder a los directorios **X.500**, y la RFC 4510 lo sigue definiendo así: el servidor se comporta según X.500 (1993), aunque no necesita usar los protocolos X.500 (§2). La versión vigente es la 3, **LDAPv3**, y su especificación técnica no es una RFC sino **nueve**: la 4510 es la hoja de ruta y enumera las otras ocho (§1). Todas son *Proposed Standard* de junio de 2006 y siguen vigentes; la única con un cambio posterior es la **4513**, actualizada por la **RFC 8996** (2021), que retira TLS 1.0 y 1.1.',
    },
    {
      t: 'table',
      headers: ['RFC', 'Qué fija', 'Dónde se usa en esta lección'],
      rows: [
        ['**4510**', 'Hoja de ruta de la especificación técnica', 'Esta tabla'],
        ['**4511**', 'El protocolo: mensajes, operaciones, códigos de resultado, referencias, puerto 389, StartTLS', 'Operaciones, búsqueda, códigos, conexión'],
        ['**4512**', 'Modelos de información: entradas, DIT, atributos, clases de objeto, esquema, DSE raíz', 'Modelo de datos'],
        ['**4513**', 'Métodos de autenticación y mecanismos de seguridad: bind simple, SASL, StartTLS', 'Bind'],
        ['**4514**', 'Cómo se escribe un DN como cadena de texto', 'DN del Consorcio'],
        ['**4515**', 'Cómo se escribe un filtro de búsqueda como cadena', 'Filtros'],
        ['**4516**', 'La URL `ldap://`', 'Valores por defecto de la URL'],
        ['**4517**', 'Sintaxis y reglas de comparación', 'Solo se cita'],
        ['**4518**', 'Preparación de cadenas internacionalizadas', 'Solo se cita'],
        ['**4519**', 'Esquema para aplicaciones de usuario: `cn`, `ou`, `dc`, `person`, `groupOfNames`…', 'Clases y atributos'],
      ],
    },
    { t: 'h', text: 'El modelo de datos: entradas, DIT, RDN y DN' },
    {
      t: 'p',
      md: 'La unidad básica de un directorio es la **entrada** (*entry*), y las entradas se ordenan en un árbol, el **DIT** (*Directory Information Tree*, árbol de información del directorio): cada una tiene un padre (su superior inmediato), puede tener hijos y comparte padre con sus hermanas (RFC 4512 §2.1). Una entrada es un conjunto de **atributos**, cada uno con un tipo y uno o varios valores, y sin dos valores equivalentes según su regla de igualdad (§2.2). Hay atributos **de usuario**, los que se leen y escriben, y **operacionales**, que mantiene el servidor: `creatorsName`, `createTimestamp`, `modifiersName`, `modifyTimestamp` o `structuralObjectClass` (§3.4).',
    },
    {
      t: 'p',
      md: 'Cada entrada se nombra respecto a su padre con un **RDN** (*Relative Distinguished Name*, nombre distinguido relativo), único entre sus hermanas (§2.3.1). Si se encadena el RDN con el nombre del padre, y el del padre con el suyo, hasta la raíz, sale el **DN** (*Distinguished Name*, nombre distinguido), que identifica la entrada sin ambigüedad (§2.3.2). En el Consorcio, el DN base del dominio es `DC=ad,DC=arcedo,DC=example`: cada `DC` es un **componente de dominio** (atributo `dc`, *domainComponent*, una etiqueta del nombre DNS, RFC 4519). Ojo con la coincidencia de letras: ese `DC=` no tiene nada que ver con DC1 y DC2, que son **controladores de dominio**, los servidores que guardan el directorio.',
    },
    {
      t: 'code',
      lang: 'text',
      title: 'Árbol de unidades organizativas del Consorcio (canon) y un DN de ejemplo',
      text: `DC=ad,DC=arcedo,DC=example                     DN base del dominio ad.arcedo.example
├── OU=Personal
│   ├── OU=Sede
│   │   └── CN=Ana Ruiz                          persona de ejercicio
│   └── OU=Oficinas
├── OU=Equipos
│   ├── OU=Puestos
│   └── OU=Servidores
├── OU=Cuentas de servicio
│   └── CN=svc-nominas                           cuenta de servicio de NOM-APP
├── OU=Administracion                            cuentas adm-<nombre>, sin tilde en el DN
└── OU=Grupos

DN de Ana Ruiz:      CN=Ana Ruiz,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example
RDN de Ana Ruiz:     CN=Ana Ruiz
DN de su padre:      OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example`,
    },
    {
      t: 'p',
      md: 'La RFC 4514 fija cómo se escribe el DN como texto. Los RDN van **de la hoja a la raíz**, separados por comas (§2.1); en un RDN de varios valores, los pares se unen con `+` (§2.2), y el tipo se escribe con su nombre corto registrado (`CN`, `OU`, `DC`) o, si no lo tiene, con su OID (§2.3). Hay que **escapar** con una barra invertida un espacio o una almohadilla `#` al principio del valor, un espacio al final y, en cualquier sitio, los caracteres `"` `+` `,` `;` `<` `>` y la propia barra invertida, además del carácter nulo, que se escribe `\\00` (§2.4). Por eso `OU=Cuentas de servicio` se escribe tal cual: sus espacios están en medio. En cambio, una persona dada de alta como «Ruiz, Ana» tendría el RDN `CN=Ruiz\\, Ana`, porque esa coma no separa dos RDN. El ejemplo de la propia RFC es `CN=James \\"Jim\\" Smith\\, III,DC=example,DC=net`.',
    },
    {
      t: 'p',
      md: 'Qué atributos puede llevar una entrada lo deciden sus **clases de objeto**. Cada clase fija atributos **obligatorios** (MUST) y **permitidos** (MAY), hereda los de sus superclases y se identifica con un **OID** (*Object Identifier*, identificador de objeto), además de un nombre corto (RFC 4512 §2.4). Hay tres tipos. Las **abstractas** solo sirven para heredar: `top` (OID `2.5.6.0`) es la raíz de todas y obliga a tener `objectClass`. Las **estructurales** dicen qué es la entrada: cada entrada tiene exactamente **una** cadena estructural, y su clase estructural **no puede cambiar** (§2.4.2); no se convierte una persona en un país. Las **auxiliares** añaden atributos y pueden ir y venir, pero solo las que permita la *DIT content rule* (regla de contenido) de la clase estructural: **si no hay regla, la entrada no admite ninguna auxiliar** (§2.4.3). El atributo `objectClass` se puede modificar, nunca borrar (§3.3).',
    },
    {
      t: 'table',
      headers: ['Clase o atributo (RFC 4519)', 'Tipo', 'OID', 'Qué exige o qué guarda'],
      rows: [
        ['`top`', 'Clase abstracta (RFC 4512)', '`2.5.6.0`', 'MUST `objectClass`; todas las entradas pertenecen a ella'],
        ['`person`', 'Clase estructural', '`2.5.6.6`', 'MUST `sn` y `cn`'],
        ['`organizationalUnit`', 'Clase estructural', '`2.5.6.5`', 'MUST `ou`'],
        ['`groupOfNames`', 'Clase estructural', '`2.5.6.9`', 'MUST `member` y `cn`'],
        ['`dcObject`', 'Clase **auxiliar**', '`1.3.6.1.4.1.1466.344`', 'MUST `dc`'],
        ['`cn`', 'Atributo, multivalor', '`2.5.4.3`', 'Nombre común; en una persona, su nombre completo'],
        ['`dc`', 'Atributo, **un solo valor**', '`0.9.2342.19200300.100.1.25`', 'Una etiqueta DNS, sin distinguir mayúsculas'],
        ['`member`', 'Atributo, multivalor', '`2.5.4.31`', 'DN de cada miembro del grupo'],
        ['`userPassword`', 'Atributo, multivalor', '`2.5.4.35`', 'Octetos que conocen la persona y el sistema; la RFC advierte de que no van cifrados'],
      ],
    },
    {
      t: 'p',
      md: 'El conjunto de definiciones (clases, tipos de atributo, reglas de comparación, sintaxis, reglas de estructura y de contenido) es el **esquema** (RFC 4512 §4). Lo publica una **subentrada de subesquema**, a la que cada entrada modificable apunta con su atributo operacional `subschemaSubentry`. Y hay una entrada especial, el **DSE raíz** (*root DSE*): su DN es la cadena vacía, no pertenece a ningún contexto de nombres y no aparece en una búsqueda de subárbol. Se lee con base vacía, ámbito `baseObject` y filtro `(objectClass=*)`, y describe al servidor: `namingContexts` (los subárboles que sirve), `supportedLDAPVersion`, `supportedSASLMechanisms`, `supportedExtension`, `supportedControl`, `supportedFeatures` y `altServer` (§5.1). Es lo primero que conviene leer para saber con quién se está hablando. Qué clases usa Active Directory para sus personas y sus unidades organizativas es comportamiento del fabricante y no se da aquí: esta tabla es el modelo de la RFC 4519.',
    },
    {
      t: 'check',
      q: {
        q: '¿Cuál es el RDN de la entrada `CN=svc-nominas,OU=Cuentas de servicio,DC=ad,DC=arcedo,DC=example`?',
        choices: [
          '`DC=ad,DC=arcedo,DC=example`, porque es la parte que identifica el dominio',
          '`CN=svc-nominas`: el primer RDN de la cadena es el de la entrada',
          '`OU=Cuentas\\ de\\ servicio`, que además necesita escapar sus espacios',
          'El DN entero, porque en LDAP RDN y DN son lo mismo',
        ],
        answer: 1,
        explain:
          'La RFC 4514 §2.1 escribe los RDN de la hoja a la raíz, así que el primero es el de la entrada: `CN=svc-nominas`. El resto es el DN de su padre. Los espacios en medio de un valor no se escapan; solo un espacio inicial o final (§2.4). RDN y DN no son lo mismo: el DN es el RDN más el DN del padre (RFC 4512 §2.3.2).',
      },
    },
    { t: 'h', text: 'Las operaciones de LDAPv3' },
    {
      t: 'p',
      md: 'Un cliente LDAP abre una sesión, normalmente sobre TCP, y le envía peticiones con un número de mensaje; el servidor contesta a cada una con su resultado. La RFC 4511 define pocas operaciones, cada una con su etiqueta `[APPLICATION n]` en ASN.1 (la notación con la que se describen los mensajes).',
    },
    {
      t: 'table',
      headers: ['Operación', 'Etiqueta (petición / respuesta)', 'Qué hace (RFC 4511)'],
      rows: [
        ['**Bind**', '`[APPLICATION 0]` / `[1]`', 'Autentica la sesión (§4.2). Un Bind nuevo **sustituye** la autenticación anterior'],
        ['**Unbind**', '`[APPLICATION 2]`', 'Cierra la sesión: es el «salir». **No** es lo contrario de Bind; el nombre es histórico (§4.3)'],
        ['**Search**', '`[APPLICATION 3]` / `[4]` entrada, `[5]` fin, `[19]` referencia', 'Busca entradas (§4.5)'],
        ['**Modify**', '`[APPLICATION 6]` / `[7]`', 'Cambia atributos: `add` (0), `delete` (1), `replace` (2), aplicados **en orden y de forma atómica** (§4.6)'],
        ['**Add** / **Delete**', '`[8]` / `[9]` · `[10]` / `[11]`', 'Crea o borra una entrada (§4.7, §4.8)'],
        ['**ModifyDN**', '`[APPLICATION 12]`', 'Cambia el RDN (`newrdn`, `deleteoldrdn`) o mueve la entrada bajo otro padre (`newSuperior`, que tiene que existir) (§4.9)'],
        ['**Compare**', '`[APPLICATION 14]`', 'Comprueba si un atributo tiene un valor: `compareTrue` (6) o `compareFalse` (5) (§4.10)'],
        ['**Abandon**', '`[APPLICATION 16]`, sin respuesta', 'Pide abandonar una operación pendiente; no se pueden abandonar Abandon, Bind, Unbind ni StartTLS (§4.11)'],
        ['**Extended**', '`[APPLICATION 23]` / `[24]`', 'Operaciones extendidas identificadas por OID, como **StartTLS** (§4.12, §4.14)'],
      ],
    },
    {
      t: 'p',
      md: 'Dos detalles que se confunden a menudo. El primero: **Compare** permite que algunos directorios comprueben un valor de `userPassword` sin dejar leerlo (§4.10), es decir, comprobar una contraseña sin llegar a leerla. El segundo: el servidor también puede hablar sin que le pregunten. La **notificación de desconexión** (*Notice of Disconnection*, OID `1.3.6.1.4.1.1466.20036`) es un mensaje no solicitado, con número de mensaje 0, con el que avisa de que cierra la sesión; si va con `strongerAuthRequired`, indica que la asociación de seguridad ha fallado o está comprometida (§4.4.1).',
    },
    {
      t: 'check',
      q: {
        q: 'NOM-APP termina de validar a una persona y quiere cerrar la sesión con el controlador de dominio. ¿Qué operación usa?',
        choices: [
          'Abandon, que deshace el Bind y espera la confirmación del servidor',
          'Un segundo Bind vacío, porque Unbind no existe en LDAPv3',
          'Unbind, la operación de salir, que cierra la sesión LDAP',
          'Delete sobre su propio DN',
        ],
        answer: 2,
        explain:
          'Unbind (RFC 4511 §4.3) es la operación de salir: cierra la sesión y no es lo contrario de Bind pese a su nombre. Abandon cancela una operación pendiente y no tiene respuesta, y no puede abandonar un Bind (§4.11). Un Bind nuevo cambia la identidad de la sesión, no la cierra (§4.2.1). Delete borraría una entrada del directorio.',
      },
    },
    { t: 'h', text: 'Bind: anónimo, no autenticado, nombre y contraseña, SASL' },
    {
      t: 'p',
      md: 'La petición **Bind** lleva tres campos (RFC 4511 §4.2): `version`, `name` y `authentication`. La versión va de 1 a 127, pero se usa la 3 y **no hay negociación**: si el servidor no la admite, responde `protocolError` (2). La autenticación es de dos tipos: **simple** `[0]` o **SASL** `[3]` (*Simple Authentication and Security Layer*, un marco que admite distintos mecanismos; los valores 1 y 2 están reservados). La contraseña del bind simple viaja en UTF-8. Y mientras espera la respuesta a un Bind, el cliente no envía nada más (§4.2.1). La RFC 4513 desdobla el método simple en **tres mecanismos** distintos (§5.1), y la diferencia entre el segundo y el tercero es la que más fallos de seguridad provoca.',
    },
    {
      t: 'table',
      headers: ['Mecanismo (RFC 4513)', 'Nombre (`name`)', 'Contraseña', 'Resultado y riesgos'],
      rows: [
        ['**Anónimo** (§5.1.1)', 'Vacío', 'Vacía', 'Sesión anónima. Todo servidor debe admitirlo (§2), y conviene impedir que un cliente anónimo modifique nada (RFC 4511 §6)'],
        ['**No autenticado** (§5.1.2)', 'Un DN', '**Vacía**', 'El estado resultante es **anónimo**; el DN solo sirve para las trazas. Los servidores deberían (SHOULD) rechazarlo por defecto con `unwillingToPerform` (53)'],
        ['**Nombre y contraseña** (§5.1.3)', 'Un DN', 'No vacía', '`invalidDNSyntax` (34) si el DN está mal formado; `invalidCredentials` (49) si no vale o la contraseña no coincide. No es adecuado sin confidencialidad'],
        ['**SASL** (§5.2)', 'Vacío (la identidad va en el mecanismo)', 'Según el mecanismo', 'Nombre del servicio SASL: `"ldap"`. **EXTERNAL** (§5.2.3) usa credenciales de una capa inferior, como el certificado de cliente TLS; sin ellas, `inappropriateAuthentication` (48)'],
      ],
    },
    {
      t: 'callout',
      kind: 'warn',
      title: 'La contraseña vacía que abre la puerta',
      md: 'Una aplicación que hace el Bind con el DN de la persona y lo que haya en el campo de contraseña puede caer en el bind **no autenticado**: si la persona deja la contraseña en blanco y el servidor lo acepta, la respuesta es `success` (0) y la sesión es **anónima**, pero la aplicación cree que ha autenticado a alguien. La RFC 4513 lo señala como riesgo (§6.3.1) y pide dos defensas: el cliente debería impedir contraseñas vacías (§5.1.2) y comprobar que no lo están antes del Bind, y el servidor debería rechazar ese mecanismo por defecto con `unwillingToPerform` (53). No basta con mirar que el Bind haya salido bien.',
    },
    {
      t: 'p',
      md: 'La RFC 4513 fija además unos mínimos (§2): el servidor **debe** admitir el bind anónimo; si admite cualquier otro mecanismo, **debe** admitir el de nombre y contraseña y **debe** poder protegerlo con TLS mediante StartTLS; **debería** impedir nombre y contraseña por defecto mientras no haya protección de los datos, y **debería** admitir SASL EXTERNAL. El texto de 2006 nombraba como suite TLS obligatoria `TLS_RSA_WITH_3DES_EDE_CBC_SHA`; es un dato de entonces, no un requisito actual, porque la propia 4513 está actualizada por la RFC 8996.',
    },
    {
      t: 'check',
      q: {
        q: 'Un servidor recibe un Bind simple con el DN `CN=Ana Ruiz,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example` y la contraseña vacía, y lo acepta. ¿Qué estado tiene la sesión según la RFC 4513?',
        choices: [
          'Anónimo: es un bind no autenticado y el DN solo queda para las trazas',
          'Autenticada como Ana Ruiz, porque el DN existe y el servidor ha aceptado el Bind',
          'Autenticada como Ana Ruiz, pero solo con permisos de lectura',
          'Ninguno: el servidor está obligado a cerrar la conexión',
        ],
        answer: 0,
        explain:
          'DN no vacío y contraseña vacía es el mecanismo no autenticado de la RFC 4513 §5.1.2: el estado resultante es anónimo y el DN solo sirve para las trazas. Por eso los servidores deberían rechazarlo por defecto con `unwillingToPerform` (53), y la aplicación, comprobar que la contraseña no está vacía. La RFC no obliga a cerrar la conexión.',
      },
    },
    { t: 'h', text: 'La búsqueda: base, ámbito, filtro y atributos' },
    {
      t: 'p',
      md: 'La petición **Search** (RFC 4511 §4.5.1) tiene ocho campos. `baseObject` es el DN desde el que se busca. `scope` es el **ámbito**: `baseObject` (0), solo la entrada base; `singleLevel` (1), solo sus **hijos inmediatos**, sin la base; `wholeSubtree` (2), la base y todo lo que cuelga de ella (§4.5.1.2). `derefAliases` dice qué hacer con las entradas alias (de 0, nunca, a 3, siempre). `sizeLimit` limita el número de entradas y `timeLimit` el tiempo, en **segundos**; en los dos, 0 significa que el cliente no pide límite, aunque el servidor puede imponer los suyos (§4.5.1.4–5). `typesOnly` pide solo los nombres de los atributos, sin valores. Y quedan los dos que más se escriben a mano: `filter` y `attributes`, la lista de atributos que se quieren de vuelta. El servidor responde con una `SearchResultEntry` por cada entrada que encuentra y termina con un `SearchResultDone` que lleva el código de resultado (§4.5.2).',
    },
    {
      t: 'p',
      md: 'El **filtro** como texto lo define la RFC 4515 (§3). Va siempre entre paréntesis y en **notación prefija**: el operador delante, `&` (y), `|` (o), `!` (no). Las comparaciones son `=`, `~=` (aproximada), `>=` y `<=`; **no hay operador «distinto de»**, se escribe `(!(atributo=valor))`. `(atributo=*)` es una comprobación de **presencia**, y un asterisco dentro del valor la convierte en búsqueda por **subcadenas**, como `(cn=Babs J*)`. El ejemplo de la RFC (§4) combina todo: `(&(objectClass=Person)(|(sn=Jensen)(cn=Babs J*)))`. Dentro de un valor hay que escapar cinco caracteres: `*` como `\\2a`, `(` como `\\28`, `)` como `\\29`, la barra invertida como `\\5c` y el carácter nulo como `\\00`.',
    },
    {
      t: 'code',
      lang: 'text',
      title: 'Ejemplo: la búsqueda de una aplicación que localiza a Ana Ruiz (campos de la RFC 4511 §4.5.1)',
      text: `Operación Search (SearchRequest, [APPLICATION 3])
  baseObject    OU=Personal,DC=ad,DC=arcedo,DC=example
  scope         wholeSubtree (2)        Personal y todo lo que cuelga: Sede y Oficinas
  derefAliases  neverDerefAliases (0)
  sizeLimit     2                       se espera una; si llegan dos, algo va mal
  timeLimit     10                      segundos (valor de ejemplo)
  typesOnly     FALSE
  filter        (userPrincipalName=ana.ruiz@arcedo.example)
  attributes    cn

Respuesta
  SearchResultEntry   CN=Ana Ruiz,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example
                      cn: Ana Ruiz
  SearchResultDone    resultCode success (0)`,
    },
    {
      t: 'p',
      md: 'Dos decisiones de ese ejemplo merecen explicación. La base es `OU=Personal` y no el DN del dominio, para que la búsqueda no recorra equipos, grupos ni cuentas de servicio; con `singleLevel` no encontraría a Ana, que está dos niveles por debajo de la base (`OU=Personal`, luego `OU=Sede`, luego ella). Y el filtro usa `userPrincipalName`, un atributo **de Microsoft**, no de la RFC 4519: según su documentación, el UPN tiene la forma prefijo@sufijo y es **único en todo el bosque** (valor del fabricante: Microsoft), así que encaja para localizar a una sola persona. En el Consorcio el UPN es `nombre.apellido@arcedo.example` y el `sAMAccountName`, `nombre.apellido`; este último, también de Microsoft, admite **20 caracteres o menos**. Que la aplicación busque por uno o por otro es una decisión de quien la configura.',
    },
    {
      t: 'callout',
      kind: 'tip',
      title: 'Escapa lo que teclea la persona',
      md: 'La aplicación construye el filtro con lo que alguien escribe en el formulario. Si la persona teclea `ana*` y nadie lo escapa, el filtro `(userPrincipalName=ana*)` deja de ser una igualdad y pasa a ser una búsqueda por subcadenas que puede devolver varias entradas; con un paréntesis podría incluso cambiar la estructura del filtro. La RFC 4515 §3 da los escapes: el valor correcto es `ana\\2a`. Por eso el `sizeLimit` del ejemplo es 2 y no 0: si hay dos coincidencias llegan las dos y la aplicación, que cuenta las entradas, sabe que no ha localizado a una sola persona; si hay más, el servidor devuelve dos y termina con `sizeLimitExceeded` (4).',
    },
    {
      t: 'table',
      headers: ['Parámetro', 'En la operación Search (RFC 4511)', 'En la URL `ldap://` (RFC 4516)'],
      rows: [
        ['Ámbito', '`baseObject` 0 · `singleLevel` 1 · `wholeSubtree` 2', '`base` · `one` · `sub`; **por defecto**, `base`'],
        ['Filtro', 'Obligatorio en la petición', 'Por defecto `(objectClass=*)`'],
        ['Atributos', 'Lista de atributos pedidos', 'Por defecto, todos los de usuario'],
        ['Puerto', 'El 389, asignado por IANA, en el que se recomienda escuchar (RFC 4511 §5.2); el cliente debe poder usar cualquiera', 'Por defecto **389**'],
        ['Forma', 'Mensaje ASN.1', '`ldap://[host[:puerto]]/dn?atributos?ámbito?filtro?extensiones`'],
      ],
    },
    {
      t: 'check',
      q: {
        q: 'Una búsqueda con base `OU=Personal,DC=ad,DC=arcedo,DC=example` y ámbito `singleLevel` (1), ¿qué entradas puede devolver?',
        choices: [
          'Solo la entrada `OU=Personal`',
          '`OU=Personal` y sus hijos inmediatos, `OU=Sede` y `OU=Oficinas`, pero no los nietos',
          'Todo el subárbol, Ana Ruiz incluida',
          'Solo los hijos inmediatos, `OU=Sede` y `OU=Oficinas`, sin la base',
        ],
        answer: 3,
        explain:
          'La RFC 4511 §4.5.1.2 define `singleLevel` como los subordinados inmediatos de la base, y la base no se incluye. Solo la base es `baseObject` (0), y todo el subárbol con la base es `wholeSubtree` (2), que es el que encontraría a Ana Ruiz, dos niveles por debajo de la base, dentro de `OU=Sede`.',
      },
    },
    { t: 'h', text: 'Códigos de resultado' },
    {
      t: 'p',
      md: 'Cada respuesta que cierra una operación lleva un `resultCode` (RFC 4511 §4.1.9 y apéndice A). Solo tres códigos indican que la operación salió bien: `success`, `compareTrue` y `compareFalse`. El 9 está reservado, y el servidor puede sustituir un código por otro para no revelar información. Estos son los que más aparecen al integrar una aplicación:',
    },
    {
      t: 'table',
      headers: ['Código', 'Nombre', 'Cuándo aparece'],
      rows: [
        ['**0**', '`success`', 'Todo bien'],
        ['**1**', '`operationsError`', 'Error de secuencia; por ejemplo, un StartTLS fuera de lugar'],
        ['**2**', '`protocolError`', 'Error de protocolo, versión no admitida en el Bind o StartTLS sin soporte de TLS'],
        ['**4**', '`sizeLimitExceeded`', 'La búsqueda encontró más entradas que el límite'],
        ['**8**', '`strongerAuthRequired`', 'El servidor exige una autenticación más fuerte'],
        ['**10**', '`referral`', 'Otro servidor podría hacer la operación'],
        ['**13**', '`confidentialityRequired`', 'El servidor exige confidencialidad'],
        ['**32**', '`noSuchObject`', 'La entrada (por ejemplo, la base de la búsqueda) no existe en el DIT'],
        ['**34**', '`invalidDNSyntax`', 'DN mal formado'],
        ['**48**', '`inappropriateAuthentication`', 'Bind anónimo o sin credenciales cuando se exigen; SASL EXTERNAL sin credenciales de la capa inferior'],
        ['**49**', '`invalidCredentials`', 'El DN no vale o la contraseña no coincide'],
        ['**50**', '`insufficientAccessRights`', 'La identidad de la sesión no tiene permisos'],
        ['**53**', '`unwillingToPerform`', 'El servidor se niega; por ejemplo, a un bind no autenticado'],
        ['**68**', '`entryAlreadyExists`', 'Un Add sobre un DN que ya existe'],
      ],
    },
    {
      t: 'p',
      md: 'Qué código concreto devuelve Active Directory cuando una cuenta está bloqueada o cuando recibe un bind simple sin cifrar es comportamiento del fabricante y no está en las fuentes de este bloque: aquí solo se dan los significados de la RFC.',
    },
    { t: 'h', text: 'Referencias: cuando la respuesta está en otro servidor' },
    {
      t: 'p',
      md: 'Un servidor que no puede o no quiere hacer una operación, pero sabe que otro sí podría, responde con el código `referral` (10) y al menos una URI (RFC 4511 §4.1.10). En una búsqueda es distinto: una vez localizada la base, si parte del subárbol vive en otro servidor, lo que llega son **referencias de continuación** (*continuation references*, `SearchResultReference`, `[APPLICATION 19]`) mezcladas con las entradas, no un `referral`. Unbind y Abandon nunca llevan referencias. Los clientes deben evitar los bucles y, si cuentan saltos, aguantar al menos **10** referencias anidadas. Qué referencias devuelve Active Directory en una búsqueda desde la raíz del dominio es comportamiento del fabricante y no se da aquí; la búsqueda de NOM-APP parte de `OU=Personal`.',
    },
    { t: 'h', text: 'Proteger la conexión: StartTLS en el 389 frente al 636' },
    {
      t: 'p',
      md: 'El bind simple no protege nada por sí mismo. La RFC 4511 §6 lo dice sin rodeos: el bind simple usa la contraseña **en claro** y se desaconseja con fuerza si el transporte no garantiza confidencialidad. Quien capture el tráfico entre NOM-APP y un controlador de dominio verá el DN y la contraseña de cada persona que entra, y la de `svc-nominas`. Además, el método de nombre y contraseña revela siempre la contraseña al servidor (RFC 4513 §6.3.2). La solución normalizada es **StartTLS**: una operación extendida (OID `1.3.6.1.4.1.1466.20037`, RFC 4511 §4.14) que convierte la sesión que ya está abierta en el **389** en una sesión TLS. Si el servidor no admite TLS, responde `protocolError` (2); si llega a destiempo, `operationsError` (1). Se puede pedir en cualquier momento salvo con TLS ya activo, a mitad de un SASL de varias etapas o con respuestas pendientes, y si va a haber Bind y StartTLS, **primero StartTLS** (RFC 4513 §3.1.1).',
    },
    {
      t: 'p',
      md: 'La otra vía es el puerto **636**, con TLS desde el primer byte. Aquí está la trampa: el 636 **no está en ninguna RFC de LDAPv3** (ni la 4511, ni la 4513, ni la 4516, que tampoco define un esquema `ldaps://`). Solo figura en el registro de puertos de IANA, como `ldaps`, «ldap protocol over TLS/SSL (was sldap)», sin referencia a una RFC. Microsoft sí lo documenta entre los puertos de Active Directory como «LDAP SSL», TCP 636 (valor del fabricante: Microsoft), y exige al certificado del controlador la clave privada, el uso extendido *Server Authentication* (`1.3.6.1.5.5.7.3.1`) y el nombre del controlador en el sujeto o en el nombre alternativo. En el Consorcio, los DC tienen un certificado de servidor emitido por una CA (autoridad de certificación) interna, así que aceptan LDAPS en el 636.',
    },
    {
      t: 'table',
      headers: ['', 'StartTLS', 'LDAPS (636)'],
      rows: [
        ['**Puerto**', '389, el mismo de LDAP sin cifrar', '636'],
        ['**Norma**', 'RFC 4511 §4.14 y RFC 4513 §3 (actualizada por la 8996)', 'Ninguna RFC de LDAPv3: registro de IANA `ldaps`; documentado por Microsoft (valor del fabricante)'],
        ['**Cuándo empieza TLS**', 'Tras la operación extendida, dentro de la sesión ya abierta', 'Al conectar, antes de cualquier mensaje LDAP'],
        ['**Riesgo típico**', 'Que el cliente no pida StartTLS, o que haga el Bind antes, y la contraseña salga en claro por el 389', 'Que el certificado del servidor no se valide'],
        ['**Autenticar con el certificado del cliente**', 'Solo a través de SASL EXTERNAL (RFC 4513 §3)', 'Igual: TLS solo autentica para LDAP mediante SASL EXTERNAL'],
      ],
    },
    {
      t: 'callout',
      kind: 'warn',
      title: 'Firmar no es cifrar',
      md: 'Microsoft ofrece además la **firma LDAP**, que da integridad pero **no** confidencialidad, solo se aplica a sesiones SASL sin TLS en el 389 y **no protege los binds simples**, que necesitan TLS (valor del fabricante: Microsoft). La firma, el enlace de canal y lo que exige Windows Server por defecto se ven en la lección `op5m3`. Para esta lección basta la conclusión: un bind simple solo es aceptable dentro de TLS, sea por StartTLS o por el 636.',
    },
    {
      t: 'check',
      q: {
        q: '¿Qué afirmación sobre el puerto 636 es correcta?',
        choices: [
          'Lo define la RFC 4511 como el puerto de LDAP sobre TLS, junto al 389 sin cifrar',
          'Lo define la RFC 4516 junto con el esquema `ldaps://`',
          'Lo registra IANA como `ldaps`, sin RFC; el TLS normalizado de LDAPv3 es StartTLS',
          'Ya no se usa: la RFC 8996 lo retiró junto con TLS 1.0 y 1.1, y solo queda StartTLS',
        ],
        answer: 2,
        explain:
          'Ninguna RFC de la 4510 a la 4519 menciona el 636 ni `ldaps://`: solo está en el registro de IANA («ldap protocol over TLS/SSL (was sldap)»). LDAP sobre TLS normalizado es StartTLS (RFC 4511 §4.14, RFC 4513 §3). La RFC 8996 retira versiones de TLS, no un puerto. Microsoft lo documenta como valor del fabricante.',
      },
    },
    { t: 'h', text: 'Cómo se integra una aplicación con el directorio' },
    {
      t: 'p',
      md: 'NOM-APP no sabe el DN de cada persona: solo recibe lo que se teclea en su pantalla de entrada. Por eso el patrón es en dos tiempos, con una **cuenta de consulta** (`svc-nominas`, en `OU=Cuentas de servicio`) que busca y una segunda autenticación con las credenciales de la persona. La secuencia que sigue es un **ejemplo de cómo debe hacerse**, con DC1 como destino; cómo está configurada hoy NOM-APP, y la avería que eso provoca, es el supuesto `op5s2`.',
    },
    {
      t: 'list',
      ordered: true,
      items: [
        'Abrir la sesión con el controlador y proteger el canal: StartTLS en el 389 (o conexión al 636) **antes** de cualquier Bind, validando el certificado del servidor.',
        'Comprobar en la aplicación que la contraseña tecleada **no está vacía**, para no caer en un bind no autenticado.',
        'Hacer Bind con la cuenta de consulta `svc-nominas` (nombre y contraseña).',
        'Buscar a la persona con un filtro cuyo valor esté **escapado** (RFC 4515) y comprobar que llega exactamente una entrada.',
        'Hacer Bind con el DN encontrado y la contraseña tecleada: `success` (0) la autentica; `invalidCredentials` (49) la rechaza.',
        'Recordar que ese segundo Bind **sustituye** la identidad de la sesión (RFC 4511 §4.2.1): para la siguiente búsqueda hay que volver a autenticarse como `svc-nominas` o abrir otra sesión. Al terminar, Unbind.',
      ],
    },
    {
      t: 'code',
      lang: 'text',
      title: 'Ejemplo: secuencia de mensajes entre NOM-APP (10.20.72.14) y DC1 (10.20.72.11), TCP 389',
      text: `1  ExtendedRequest  StartTLS (1.3.6.1.4.1.1466.20037)
   ExtendedResponse resultCode success (0)          ... negociación TLS ...
2  BindRequest      version 3
                    name  CN=svc-nominas,OU=Cuentas de servicio,DC=ad,DC=arcedo,DC=example
                    authentication simple <contraseña de la cuenta de servicio>
   BindResponse     resultCode success (0)
3  SearchRequest    baseObject OU=Personal,DC=ad,DC=arcedo,DC=example
                    scope wholeSubtree (2), sizeLimit 2
                    filter (userPrincipalName=ana.ruiz@arcedo.example)
   SearchResultEntry CN=Ana Ruiz,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example
   SearchResultDone resultCode success (0)
4  BindRequest      version 3
                    name  CN=Ana Ruiz,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example
                    authentication simple <la contraseña que tecleó, comprobada no vacía>
   BindResponse     resultCode success (0)  ->  entra
                    resultCode invalidCredentials (49)  ->  no entra
5  UnbindRequest`,
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Qué puede salir mal, paso a paso',
      md: 'Ejemplo de razonamiento, no diagnóstico del Consorcio. Sin el StartTLS del mensaje 1, las contraseñas de los mensajes 2 y 4 viajan en claro por el 389 (RFC 4511 §6). Sin la comprobación de la contraseña vacía (paso 2 de la lista), una contraseña vacía puede dar `success` en una sesión anónima (RFC 4513 §6.3.1). Sin escapar el filtro, una persona puede convertir una igualdad en una búsqueda por subcadenas (RFC 4515 §3). Y si la contraseña de `svc-nominas` cambia en el directorio pero no en la aplicación, el Bind de `svc-nominas` (mensaje 2) empieza a devolver `invalidCredentials` (49): con la directiva de bloqueo del Consorcio (10 intentos fallidos), qué ocurre después lo cuenta el supuesto `op5s2`.',
    },
    {
      t: 'video',
      title: 'LDAP: qué hace una aplicación con tu contraseña',
      youtube: 'T6X4w4bbNG8',
      poster: 'videos/bind-arcedo-poster.png',
      transcript: 'videos/bind-arcedo-transcript.txt',
    },
    {
      t: 'links',
      title: 'Capítulos del vídeo',
      items: chapters.map(({ start, title }) => ({
        label: `${Math.floor(start / 60)}:${String(start % 60).padStart(2, '0')} · ${title}`,
        href: `/learn/op5m1?video=bind-arcedo&start=${start}`,
      })),
    },
  ],
  quiz: [
    {
      choiceExplanations: [
        "Que una clase sea auxiliar no la deja fuera de las restricciones del esquema. Comprueba qué admite la regla de contenido aplicable.",
        "En el modelo de la RFC 4512, la regla de contenido determina las clases auxiliares permitidas. Su ausencia no concede permiso general.",
        "La clase estructural da identidad a la entrada en el esquema. Una auxiliar aporta atributos dentro de lo permitido, sin sustituirla.",
        "La herencia y las reglas de contenido son comprobaciones distintas. Derivar de la clase superior no resuelve la falta de autorización en el esquema.",
      ],
      id: 'op5m1q1',
      domain: 'Identidad corporativa',
      prompt:
        'Según la RFC 4512, ¿qué ocurre si se intenta añadir una clase auxiliar a una entrada cuya clase estructural no tiene regla de contenido del DIT (DIT content rule)?',
      choices: [
        'Se añade sin más, porque las clases auxiliares pueden ir y venir siempre',
        'No se puede: sin regla de contenido, no admite ninguna clase auxiliar',
        'Se añade y sustituye a la clase estructural de la entrada',
        'Se añade, pero solo si la clase auxiliar deriva de `top`',
      ],
      answer: 1,
      explain:
        'La RFC 4512 §2.4.3 dice que las auxiliares pueden cambiar con el tiempo, pero solo las que permita la regla de contenido de la clase estructural; si no hay regla, ninguna. Por eso tienta la posibilidad de añadir clases sin restricciones: es verdad a medias. La clase estructural no puede cambiar (§2.4.2), y derivar de `top` no da permiso.',
    },
    {
      choiceExplanations: [
        "La coma entre el apellido y el nombre se interpretaría como separador de componentes. Hay que representar esa coma como parte del valor.",
        "La coma está protegida, pero los componentes se han escrito al revés. La cadena de la RFC 4514 comienza por la entrada más específica.",
        "Las comillas y los puntos y coma recuerdan otras convenciones. Aquí los componentes se separan por comas y se protege la coma literal.",
        "Empieza por el CN de la persona y continúa por las unidades y el dominio. La barra inversa ante la coma de Ruiz conserva el nombre completo en un solo valor.",
      ],
      id: 'op5m1q2',
      domain: 'Identidad corporativa',
      prompt:
        'Hay que dar de alta en `OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example` a una persona cuyo nombre común es «Ruiz, Ana». ¿Cómo se escribe su DN según la RFC 4514?',
      choices: [
        '`CN=Ruiz, Ana,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example`',
        '`DC=example,DC=arcedo,DC=ad,OU=Personal,OU=Sede,CN=Ruiz\\, Ana`',
        '`CN="Ruiz, Ana";OU=Sede;OU=Personal;DC=ad;DC=arcedo;DC=example`',
        '`CN=Ruiz\\, Ana,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example`',
      ],
      answer: 3,
      explain:
        'La RFC 4514 escribe los RDN de la hoja a la raíz separados por comas (§2.1), y una coma dentro de un valor se escapa con barra invertida (§2.4). Sin escapar, la coma partiría el RDN en dos; el orden inverso va de la raíz a la hoja, y el separador es la coma, no el punto y coma.',
    },
    {
      id: 'op5m1q3',
      domain: 'Identidad corporativa',
      prompt:
        'Un servidor LDAP recibe un Bind con versión 2 y no la admite. ¿Qué hace, según la RFC 4511?',
      choices: [
        'Responde `protocolError` (2): en LDAPv3 no hay negociación de versión',
        'Negocia automáticamente la versión 3 con el cliente y responde `success` (0)',
        'Responde `authMethodNotSupported` (7)',
        'Envía una notificación de desconexión con `strongerAuthRequired`',
      ],
      answer: 0,
      choiceExplanations: [
        'El cliente indica la versión que desea usar. Si el servidor no la admite, la RFC 4511 prescribe protocolError para ese Bind. Una conversación con otra versión requeriría una decisión posterior del cliente.',
        'La negociación automática es propia de otros protocolos. Aquí el cliente ha indicado una versión concreta y una respuesta de éxito daría por aceptada la petición tal como llegó.',
        'El código 7 sería pertinente si ambas partes entendieran la versión solicitada pero el servidor no admitiera el método elegido para autenticarse.',
        'La necesidad de una protección de autenticación más fuerte sería otro problema. El enunciado ya identifica la incompatibilidad que explica la respuesta, la versión 2.',
      ],
      explain:
        'Antes de interpretar el código de respuesta, localiza qué parte de la petición ha rechazado el servidor. La versión de LDAP y el método de autenticación son campos distintos de la misma operación.',
    },
    {
      id: 'op5m1q4',
      domain: 'Identidad corporativa',
      prompt:
        'Una aplicación localiza a la persona con el filtro `(userPrincipalName=` + lo tecleado + `)`. Alguien escribe `ana*`. ¿Qué valor debería haber puesto la aplicación en el filtro, según la RFC 4515?',
      choices: [
        '`ana*`, porque el asterisco es un carácter válido dentro de un UPN',
        '`ana\\*`, con la barra delante como en un DN',
        '`ana\\2a`, el asterisco escapado como barra invertida y su valor hexadecimal',
        '`(!(ana*))`, para negar la búsqueda por subcadenas',
      ],
      answer: 2,
      choiceExplanations: [
        'Aunque una aplicación acepte un carácter como parte de un nombre, el lenguaje del filtro le puede dar un significado especial. Validar el nombre y codificarlo para el filtro son tareas diferentes.',
        'Una barra seguida del propio símbolo parece una convención familiar. La representación textual de filtros LDAP requiere dos dígitos hexadecimales después de la barra invertida.',
        'El asterisco tiene el valor hexadecimal 2A. Representar ese octeto con el escape del filtro permite conservar el carácter literal en vez de pedir una coincidencia por subcadena.',
        'Negar una condición invierte qué entradas la satisfacen. Aquí se necesita mantener la condición de igualdad y representar fielmente el dato escrito.',
      ],
      explain:
        'Distingue el dato escrito por la persona de los símbolos que utiliza el filtro para expresar una condición. Si el dato contiene un carácter reservado, la aplicación debe conservar su valor literal al representarlo en el filtro.',
    },
    {
      id: 'op5m1q5',
      domain: 'Identidad corporativa',
      prompt:
        'Según la RFC 4513, ¿qué diferencia hay entre el bind anónimo y el bind no autenticado?',
      choices: [
        'Ninguna: son dos nombres del mismo mecanismo',
        'El anónimo lleva nombre y contraseña vacíos; el no autenticado, un DN con contraseña vacía, y ambos acaban en estado anónimo',
        'El no autenticado usa SASL ANONYMOUS y el anónimo, el método simple con nombre vacío',
        'El no autenticado da por autenticada a la persona sin contraseña si su DN existe en el directorio',
      ],
      answer: 1,
      choiceExplanations: [
        'El estado de autorización resultante coincide, pero las peticiones se distinguen por el contenido del campo de nombre. Por eso la norma les da nombres distintos.',
        'El anónimo deja ambos campos vacíos. En el no autenticado se aporta un nombre sin prueba de identidad. Incluso cuando la operación tiene éxito, la autorización sigue siendo anónima.',
        'SASL dispone de mecanismos propios. La distinción del ejercicio se establece dentro del método simple sin necesidad de cambiar a SASL.',
        'Que exista una entrada en el directorio permite identificar de quién se habla. No prueba quién hace la petición. Una aplicación no debe interpretar una contraseña vacía como una autenticación personal válida.',
      ],
      explain:
        'Separa el nombre que se declara de la identidad que se ha comprobado. La RFC 4513 distingue dos formas del método simple. Si se aceptan, ninguna acredita que quien envió el mensaje sea una persona concreta.',
    },
    {
      id: 'op5m1q6',
      domain: 'Identidad corporativa',
      prompt:
        'NOM-APP hace Bind como `svc-nominas`, busca a una persona y después hace Bind con el DN de esa persona en la misma sesión. Quiere buscar a la siguiente. ¿Qué tiene que tener en cuenta, según la RFC 4511?',
      choices: [
        'Nada: la sesión conserva las dos identidades y, en cada operación, usa la que tenga más privilegios',
        'Que tiene que hacer Unbind y Bind de nuevo, porque Unbind deshace solo el último Bind y devuelve la sesión a `svc-nominas`',
        'Que la segunda búsqueda fallará con `referral` (10)',
        'Que el segundo Bind sustituyó al primero: para buscar hace falta otro Bind como `svc-nominas` u otra sesión',
      ],
      answer: 3,
      choiceExplanations: [
        'Los permisos de los dos participantes no se acumulan. Si el segundo Bind falla, tampoco se recuperan automáticamente los permisos que había antes de iniciarlo.',
        'La operación Unbind termina la sesión LDAP. El nombre puede sugerir que deshace el último paso, pero no existe una pila de identidades anteriores a la que volver.',
        'Una remisión indica que la operación debe continuar en otro lugar del directorio. Un cambio de identidad no implica por sí mismo que la información solicitada haya cambiado de ubicación.',
        'La aplicación debe distinguir el contexto de búsqueda del contexto de la persona. Tras el segundo Bind ya no puede dar por activa su identidad inicial para la siguiente búsqueda.',
      ],
      explain:
        'Dibuja una línea temporal para una sola conexión. Cada Bind inicia una nueva comprobación de identidad y deja atrás el estado de autorización previo. La pregunta presupone que las búsquedas de la aplicación requieren su identidad de servicio.',
    },
    {
      id: 'op5m1q7',
      domain: 'Identidad corporativa',
      prompt:
        'Una aplicación va a usar StartTLS con un controlador de dominio. ¿En qué orden debería hacer las operaciones, según la RFC 4513?',
      choices: [
        'Primero StartTLS en el 389 y, con TLS ya activo, el Bind',
        'Primero el Bind, para que el servidor sepa quién pide TLS, y después StartTLS',
        'Primero StartTLS en el 636 y después el Bind en el 389',
        'Es indiferente: StartTLS protege también los mensajes enviados antes',
      ],
      answer: 0,
      choiceExplanations: [
        'En una conexión LDAP ordinaria se solicita StartTLS y se completa la negociación antes del Bind. La protección cubre así el intercambio de autenticación en esa misma conexión.',
        'El servidor puede negociar TLS sin conocer aún la identidad LDAP de la persona. Hacer primero el Bind dejaría ese intercambio fuera de la protección que se pretende establecer.',
        'El puerto 636 se asocia habitualmente con TLS desde el inicio. La protección establecida en una conexión no se traslada a otra que se abra en un puerto distinto.',
        'TLS protege los mensajes que se envían una vez establecida la capa segura. No puede cambiar cómo viajaron mensajes que ya se entregaron.',
      ],
      explain:
        'Piensa en el instante a partir del cual cada mensaje queda protegido. La petición StartTLS inicia la transición. Antes de enviar información sensible la aplicación debe comprobar que la negociación ha terminado correctamente y que confía en el servidor.',
    },
    {
      id: 'op5m1q8',
      domain: 'Identidad corporativa',
      prompt:
        'Para saber qué subárboles sirve un servidor LDAP y qué mecanismos SASL admite, ¿qué búsqueda se hace, según la RFC 4512?',
      choices: [
        'Base `DC=ad,DC=arcedo,DC=example`, ámbito `wholeSubtree` y filtro `(objectClass=*)`',
        'Base vacía, ámbito `wholeSubtree` y filtro `(objectClass=subschema)`',
        'Base vacía (el DSE raíz), ámbito `baseObject` y filtro `(objectClass=*)`',
        'Un Compare sobre el atributo `supportedLDAPVersion` del DSE raíz',
      ],
      answer: 2,
      explain:
        'La RFC 4512 §5.1 lee el DSE raíz con base vacía, ámbito `baseObject` y filtro `(objectClass=*)`; ahí están `namingContexts` y `supportedSASLMechanisms`. El DSE raíz no aparece en una búsqueda de subárbol. El filtro `(objectClass=subschema)` es para leer la subentrada de subesquema, con su DN como base (§4.4).',
    },
  ],
};
