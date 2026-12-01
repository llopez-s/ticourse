import type { Question } from '../../../lib/types';

// Preguntas reservadas del simulacro para el bloque op5: nunca salen en el
// test de una lección. Ids ob-op5-NNN.
// Ocho por lección: op5m1 (001–008), op5m2 (009–016), op5m3 (017–024),
// op5m4 (025–032), op5m5 (033–040). Cada clave sale de las lecciones op5-m1…m5
// y del canon (arcedo.md §7f). Lo de Microsoft va siempre
// rotulado («según Microsoft», valor del fabricante); todo Entra ID es supuesto.
export const OP5_BANK: Question[] = [
  // ── op5m1 · Directorios y LDAP ─────────────────────────────────────────────
  {
    id: 'ob-op5-001',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt: 'Señale la afirmación FALSA sobre las operaciones de LDAPv3.',
    choices: [
      'ModifyDN puede mover una entrada bajo un `newSuperior` que aún no existe',
      'Las modificaciones de una petición Modify se aplican en orden y de forma atómica',
      'Abandon no tiene respuesta y no puede abandonar un Bind, un Unbind ni un StartTLS',
      'Un Bind nuevo dentro de la misma sesión sustituye la autenticación anterior',
    ],
    answer: 0,
    explain:
      'Es falso que el nuevo superior pueda no existir: la RFC 4511 §4.9 exige que el nuevo superior (`newSuperior`) de un ModifyDN exista. Las otras tres son ciertas: Modify aplica `add`, `delete` y `replace` en orden y de forma atómica (§4.6), Abandon no tiene respuesta ni admite esas operaciones (§4.11) y un Bind nuevo reemplaza la identidad de la sesión (§4.2).',
  },
  {
    id: 'ob-op5-002',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt:
      'Una aplicación quiere saber si un atributo de una entrada tiene un valor concreto sin tener que leer el atributo. ¿Qué operación de LDAPv3 está pensada para eso y con qué códigos responde?',
    choices: [
      'Search con `typesOnly` a TRUE, que responde `success` (0) si el valor está',
      'Compare, que responde `compareTrue` (6) o `compareFalse` (5)',
      'Extended con un OID propio, que responde `success` (0) o `protocolError` (2)',
      'Compare, que responde `compareTrue` (5) o `compareFalse` (6)',
    ],
    answer: 1,
    explain:
      'La RFC 4511 §4.10 define Compare: comprueba si un atributo tiene un valor y responde `compareTrue` (6) o `compareFalse` (5), dos de los tres códigos que indican que la operación salió bien. Algunos directorios la usan para comprobar `userPassword` sin dejarlo leer. La variante con 5 para `compareTrue` y 6 para `compareFalse` invierte los números, y `typesOnly` solo devuelve nombres de atributos, sin valores.',
  },
  {
    id: 'ob-op5-003',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: NOM-APP, tras el Bind de `svc-nominas`, lanza una búsqueda con base `OU=Nominas,OU=Personal,DC=ad,DC=arcedo,DC=example` y el `SearchResultDone` llega con el código 32. Según la definición de ese código en la RFC 4511, ¿qué indica?',
    choices: [
      'Que `svc-nominas` no tiene derecho de lectura sobre los atributos pedidos',
      'Que la búsqueda encontró más entradas que el `sizeLimit` que pidió',
      'Que la base no existe en el DIT: esa OU no está en el árbol del dominio',
      'Que la contraseña de `svc-nominas` ha cambiado en el directorio',
    ],
    answer: 2,
    explain:
      'El 32 es `noSuchObject`: la entrada indicada, aquí la base, no existe en el DIT. En el árbol del Consorcio no hay ninguna `OU=Nominas` bajo `OU=Personal`, solo `OU=Sede` y `OU=Oficinas`. Según la RFC, la falta de permisos sería `insufficientAccessRights` (50), aunque un servidor puede sustituir códigos para no revelar información; superar el límite, `sizeLimitExceeded` (4); y una contraseña que ya no vale daría `invalidCredentials` (49) en el Bind.',
  },
  {
    id: 'ob-op5-004',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt: 'Señale la respuesta INCORRECTA sobre los códigos de resultado de LDAPv3.',
    choices: [
      '`unwillingToPerform` (53) es la respuesta recomendada a un bind no autenticado',
      '`entryAlreadyExists` (68) responde a un Add sobre un DN que ya existe',
      '`inappropriateAuthentication` (48) sale con SASL EXTERNAL sin credenciales de TLS',
      '`confidentialityRequired` (8) indica que el servidor exige confidencialidad',
    ],
    answer: 3,
    explain:
      'Lo falso es el número: `confidentialityRequired` es el 13; el 8 es `strongerAuthRequired`, que pide una autenticación más fuerte. Las otras tres son ciertas según el apéndice A de la RFC 4511 y la RFC 4513: 53 para rechazar por defecto el bind no autenticado, 68 para un Add duplicado y 48 para SASL EXTERNAL sin credenciales de la capa inferior.',
  },
  {
    id: 'ob-op5-005',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'apply',
    prompt:
      'Una herramienta recibe la URL `ldap://10.20.72.11/OU=Personal,DC=ad,DC=arcedo,DC=example`, sin atributos, ámbito ni filtro. Con los valores por defecto de la URL LDAP, ¿qué búsqueda hace?',
    choices: [
      'Ámbito `sub` y filtro `(objectClass=*)`: todo lo que cuelga de `OU=Personal`',
      'Ámbito `base` y filtro `(objectClass=*)`: solo la entrada `OU=Personal`',
      'Ámbito `one` y filtro `(objectClass=*)`: solo `OU=Sede` y `OU=Oficinas`',
      'Ninguna: sin un filtro explícito la URL no es válida y se rechaza',
    ],
    answer: 1,
    explain:
      'La RFC 4516 fija como valores por defecto el ámbito `base`, el filtro `(objectClass=*)`, todos los atributos de usuario y el puerto 389. Por eso esa URL lee solo la entrada `OU=Personal`. Tienta `sub` porque es el ámbito habitual para buscar personas, pero en la URL hay que pedirlo de forma explícita.',
  },
  {
    id: 'ob-op5-006',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt:
      'Señale la afirmación FALSA sobre las clases de objeto y los atributos del modelo de datos de LDAP.',
    choices: [
      '`dcObject` es una clase estructural que obliga a tener el atributo `dc`',
      '`top` es una clase abstracta que obliga a tener el atributo `objectClass`',
      'La clase estructural de una entrada no puede cambiar a lo largo de su vida',
      'El atributo `objectClass` puede modificarse, pero nunca puede borrarse',
    ],
    answer: 0,
    explain:
      '`dcObject` (OID `1.3.6.1.4.1.1466.344`) es una clase auxiliar, no estructural, aunque sí obliga a tener `dc` (RFC 4519). Lo demás es cierto según la RFC 4512: `top` es abstracta y exige `objectClass`, la clase estructural de una entrada no puede cambiar (§2.4.2) y `objectClass` se modifica, pero no se borra (§3.3).',
  },
  {
    id: 'ob-op5-007',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt:
      'En una búsqueda de ámbito `wholeSubtree`, el servidor ya ha localizado la base, pero una parte del subárbol la guarda otro servidor. ¿Qué recibe el cliente?',
    choices: [
      'Un `SearchResultDone` con el código `referral` (10) y ninguna entrada',
      'Una notificación de desconexión con la dirección del otro servidor',
      'Un `SearchResultDone` con `unavailable` (52) para la parte que falta',
      'Referencias de continuación (`SearchResultReference`) entre las entradas',
    ],
    answer: 3,
    explain:
      'La RFC 4511 separa los dos casos: si la operación entera la podría hacer otro servidor, la respuesta es `referral` (10); si la base se ha localizado y solo parte del subárbol vive fuera, llegan referencias de continuación, `[APPLICATION 19]`, mezcladas con las entradas. El cliente debe evitar los bucles y aguantar al menos 10 referencias anidadas.',
  },
  {
    id: 'ob-op5-008',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt:
      'Sobre los mínimos de autenticación que la especificación de LDAPv3 impone a un servidor, señale la respuesta INCORRECTA.',
    choices: [
      'Debe admitir el bind anónimo',
      'Si admite otro mecanismo, debe admitir el de nombre y contraseña',
      'Debe admitir SASL EXTERNAL con el certificado de cliente TLS',
      'Debe poder proteger el de nombre y contraseña con StartTLS',
    ],
    answer: 2,
    explain:
      'La RFC 4513 §2 dice que el servidor debería (SHOULD), no que deba, admitir SASL EXTERNAL. Sí son obligatorios (MUST) el bind anónimo, el mecanismo de nombre y contraseña si admite cualquier otro, y poder protegerlo con TLS mediante StartTLS. Además, debería impedir nombre y contraseña por defecto mientras no haya protección de los datos.',
  },

  // ── op5m2 · Active Directory ───────────────────────────────────────────────
  {
    id: 'ob-op5-009',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: el Consorcio crea una carpeta para el área de Registro, en la que sus personas deben poder escribir. Siguiendo la convención de grupos del Consorcio, ¿a qué grupo se da el permiso en la carpeta?',
    choices: [
      'A `GG-Registro`, el grupo global del área, para no crear más grupos',
      'A cada cuenta del área, para poder auditar quién tiene el acceso',
      'A `DL-REG-Modificacion`, local de dominio, con `GG-Registro` dentro',
      'A un grupo universal, porque es el único que admite cuentas de usuario',
    ],
    answer: 2,
    explain:
      'En la convención del Consorcio (la práctica habitual AGDLP), las cuentas van al global del área, `GG-<área>`; ese global entra en un local de dominio `DL-<recurso>-<permiso>`, y el permiso se da solo al local. Dar el permiso al global o a las cuentas rompe la convención, y los globales también admiten cuentas de su dominio.',
  },
  {
    id: 'ob-op5-010',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt:
      'Según la documentación de Microsoft sobre el procesamiento de la directiva de grupo, señale la afirmación FALSA.',
    choices: [
      'Si un contenedor tiene varias GPO, prevalece la de orden de vínculo más bajo',
      'Si chocan un ajuste de equipo y uno de usuario, prevalece el de equipo',
      'Cada GPO admite un solo filtro WMI, que se evalúa en el equipo de destino',
      'El filtrado de seguridad puede aplicar a un grupo solo parte de una GPO',
    ],
    answer: 3,
    explain:
      'Es falso lo de aplicar solo parte de una GPO: el filtrado de seguridad (por grupos, usuarios o equipos) actúa siempre sobre la GPO entera; para ajustes distintos hacen falta GPO distintas. Las otras tres son reglas que documenta Microsoft: prevalece el orden de vínculo más bajo, el ajuste de equipo gana al de usuario y hay un filtro WMI por GPO, evaluado en el destino (valor del fabricante).',
  },
  {
    id: 'ob-op5-011',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt:
      'En una petición Search de LDAPv3, ¿qué significa poner `sizeLimit` a 0?',
    choices: [
      'Que el cliente no pide límite, aunque el servidor puede imponer el suyo',
      'Que el servidor no devuelve entradas, solo el `SearchResultDone`',
      'Que el servidor devuelve solo la primera entrada que encuentre',
      'Que se aplica el límite por defecto de 1.000 entradas de la norma',
    ],
    answer: 0,
    explain:
      'La RFC 4511 §4.5.1.4–5 dice que, tanto en `sizeLimit` como en `timeLimit` (este en segundos), 0 significa que el cliente no pide límite, aunque el servidor puede aplicar los suyos. Para recibir solo una entrada habría que pedir 1, y la norma no fija ningún límite por defecto de entradas. Si se supera el límite pedido, el resultado es `sizeLimitExceeded` (4).',
  },
  {
    id: 'ob-op5-012',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'apply',
    prompt:
      'Se borra por error la cuenta de una persona y al día siguiente se crea otra con el mismo `sAMAccountName` y el mismo UPN. Una carpeta daba permiso directamente a la cuenta antigua. Según Microsoft, ¿qué ocurre con ese permiso?',
    choices: [
      'La cuenta nueva lo conserva, porque el nombre de inicio de sesión es el mismo',
      'No lo conserva: tiene otro SID, porque un SID nunca se reutiliza',
      'Lo conserva si se crea en la misma OU, porque su DN coincide con el antiguo',
      'No lo conserva hasta que caduca la lápida de 180 días de la cuenta borrada',
    ],
    answer: 1,
    explain:
      'En una cuenta de dominio el SID es el del dominio más un RID, y un SID nunca se reutiliza (valor del fabricante: Microsoft): la cuenta recreada es otra entidad de seguridad. Ni el nombre, ni el DN, ni el *tombstone* de 180 días le devuelven el permiso. Es una razón más para dar los permisos a grupos y no a cuentas.',
  },
  {
    id: 'ob-op5-013',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt:
      'Según Microsoft, señale la afirmación FALSA sobre los tipos y ámbitos de los grupos de Active Directory.',
    choices: [
      'Un grupo global admite cuentas y otros grupos globales de su mismo dominio',
      'Un grupo local de dominio solo da permisos dentro de su propio dominio',
      'Un grupo de distribución no puede usarse para conceder permisos',
      'Un grupo universal solo admite como miembros cuentas de su propio dominio',
    ],
    answer: 3,
    explain:
      'Es falso lo del universal: admite cuentas, grupos globales y universales de cualquier dominio del bosque, y da permisos en cualquier dominio del bosque y en bosques que confían. Limitarse a su mismo dominio es lo que hace el global. Las otras tres frases son ciertas (valor del fabricante: Microsoft).',
  },
  {
    id: 'ob-op5-014',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt:
      'Dos administradores cambian casi a la vez el mismo atributo de una cuenta, uno en DC1 y otro en DC2. Según Microsoft, ¿cómo se resuelve el conflicto al replicar?',
    choices: [
      'Gana siempre DC1, porque tiene los cinco roles FSMO del dominio',
      'Se rechazan los dos cambios y el atributo vuelve a su valor anterior',
      'Gana la última escritura, porque la base de datos es multimaestro',
      'Gana el cambio hecho en el catálogo global con más réplicas',
    ],
    answer: 2,
    explain:
      'AD DS es multimaestro: cualquier DC acepta cambios y los replica, y si dos chocan gana la última escritura («last writer wins», KB 197132). Los roles FSMO solo cubren las operaciones que no admiten dos escritores, como el esquema o el reparto de RID, no los cambios corrientes de atributos. Ser catálogo global no da prioridad.',
  },
  {
    id: 'ob-op5-015',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt:
      '¿Qué aporta FAST (Flexible Authentication Secure Tunneling) a la preautenticación de Kerberos?',
    choices: [
      'Preautenticación con criptografía de clave pública y certificados',
      'Un canal protegido entre el cliente y el KDC para la preautenticación',
      'La marca de tiempo cifrada con la clave del cliente, como padata 2',
      'El cifrado AES obligatorio en todos los tickets de servicio',
    ],
    answer: 1,
    explain:
      'La RFC 6113 recuerda que `PA-ENC-TIMESTAMP` solo mitiga los ataques de diccionario fuera de línea y define FAST, un canal protegido entre cliente y KDC para la preautenticación. La preautenticación con clave pública es PKINIT (RFC 4556), la marca de tiempo cifrada es el propio `PA-ENC-TIMESTAMP` (padata 2) y el cifrado obligatorio lo fija la RFC 4120.',
  },
  {
    id: 'ob-op5-016',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'analyze',
    prompt:
      'Supón que se cortan a la vez el enlace principal y el de respaldo de una oficina comarcal del Consorcio. Según el escenario, ¿qué pasa con la autenticación de sus puestos contra el dominio?',
    choices: [
      'No llegan a ningún controlador: la oficina no tiene DC y DC1 y DC2 están en la sede',
      'Se autentican contra el controlador que cada oficina tiene en su propio sitio',
      'No llegan a la sede, pero se autentican contra un DC de solo lectura local',
      'Se autentican contra el catálogo global, que tiene una copia en cada oficina',
    ],
    answer: 0,
    explain:
      'El Consorcio tiene un único sitio de Active Directory, la sede con su CPD, donde están DC1 y DC2; las oficinas comarcales no tienen controlador y se autentican a través de la WAN. Sin WAN no queda ningún DC al que llegar, y los SRV por sitio no ayudan porque solo hay un sitio. Añadir controladores por oficina sería un supuesto.',
  },

  // ── op5m3 · Kerberos y la seguridad del dominio ────────────────────────────
  {
    id: 'ob-op5-017',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt:
      'En el intercambio con el TGS, ¿con qué clave va cifrada la nueva clave de sesión que el `KRB_TGS_REP` entrega al cliente?',
    choices: [
      'Con la clave derivada de la contraseña del usuario, como en el `KRB_AS_REP`',
      'Con la clave de sesión que acompañaba al TGT',
      'Con la clave de la cuenta `krbtgt` del dominio',
      'Con la clave de la cuenta del servicio de destino',
    ],
    answer: 1,
    explain:
      'La RFC 4120 §3.3 cifra la parte del `KRB_TGS_REP` destinada al cliente con la clave de sesión del TGT, no con la del usuario: así la contraseña solo interviene en el primer intercambio. La clave de `krbtgt` cifra el TGT, y la de la cuenta del servicio cifra el ticket de servicio, que el cliente no puede leer.',
  },
  {
    id: 'ob-op5-018',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'apply',
    prompt:
      'Ana Ruiz teclea `ana.ruis`, con una errata, al iniciar sesión en su puesto de la sede. En la captura, el KDC responde a su `AS-REQ` con un `KRB_ERROR`. ¿Qué código es el esperable?',
    choices: [
      '6, `KDC_ERR_C_PRINCIPAL_UNKNOWN`',
      '24, `KDC_ERR_PREAUTH_FAILED`',
      '25, `KDC_ERR_PREAUTH_REQUIRED`',
      '32, `KRB_AP_ERR_TKT_EXPIRED`',
    ],
    answer: 0,
    explain:
      'El 6 dice que el cliente no está en la base de datos de Kerberos, la lectura habitual de un nombre mal escrito. El 24 es una preautenticación no válida, normalmente la contraseña equivocada de una cuenta que sí existe; el 25 solo pide preautenticación y es normal; y el 32 indica un ticket caducado.',
  },
  {
    id: 'ob-op5-019',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt: 'Señale la afirmación FALSA sobre Kerberos versión 5.',
    choices: [
      'El `KRB_AP_REP` es opcional y solo se envía si se pide autenticación mutua',
      'El `KRB_ERROR` no va cifrado ni protegido en integridad',
      'El KDC tiene que aceptar peticiones tanto por UDP como por TCP',
      'El cambio de contraseña de Kerberos usa también el puerto 88',
    ],
    answer: 3,
    explain:
      'El cambio de contraseña va por su propio puerto, el 464 (`kpasswd`), aunque el KDC escuche en el 88. Lo demás es cierto según la RFC 4120: el `KRB_AP_REP` (15) solo se envía con `MUTUAL-REQUIRED`, el `KRB_ERROR` (30) no lleva cifrado ni integridad, y el KDC debe aceptar UDP y TCP (§7.2.1–2).',
  },
  {
    id: 'ob-op5-020',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt: 'Señale la respuesta INCORRECTA sobre los tipos de cifrado de Kerberos.',
    choices: [
      'La RFC 6649 desaconseja implementar y desplegar los tipos DES',
      'La RFC 8429 desaconseja los tipos 3DES y también RC4-HMAC (23)',
      'El tipo obligatorio de la RFC 4120 es AES128-CTS-HMAC-SHA1-96',
      'Los tipos 19 y 20, con SHA-256 y SHA-384, los define la RFC 8009',
    ],
    answer: 2,
    explain:
      'La RFC 4120 §8.1 hace obligatorio AES256-CTS-HMAC-SHA1-96, no la variante de 128 bits; las dos (tipos 17 y 18) vienen de la RFC 3962. Las otras son ciertas: la 6649 retira DES, la 8429 desaconseja 3DES y RC4-HMAC y pasa la 4757 a HISTORIC, y la 8009 define los tipos 19 y 20.',
  },
  {
    id: 'ob-op5-021',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt:
      'Un atacante captura un `KRB_AP_REQ` válido y lo reenvía tal cual al mismo servidor. ¿Qué pieza del mensaje lo delata y con qué error se rechaza?',
    choices: [
      'El autenticador, que ya se usó: `KRB_AP_ERR_REPEAT` (34)',
      'El ticket, que es de un solo uso: `KRB_AP_ERR_TKT_EXPIRED` (32)',
      'El PAC de Kerberos, que caduca al usarse: `KDC_ERR_PREAUTH_FAILED` (24)',
      'El nonce del `KRB_AS_REQ`: `KRB_ERR_RESPONSE_TOO_BIG` (52)',
    ],
    answer: 0,
    explain:
      'El ticket viaja dentro de la petición y puede reutilizarse durante su vida; por eso va acompañado de un autenticador con marca de tiempo, cifrado con la clave de sesión. Un autenticador repetido se rechaza con `KRB_AP_ERR_REPEAT` (34, «Request is a replay»). El ticket no es de un solo uso: el 32 indica que ha caducado.',
  },
  {
    id: 'ob-op5-022',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: la cuenta `adm-*` de un técnico entra en el grupo Protected Users, y él intenta administrar con ella un equipo antiguo que solo admite NTLM. Según Microsoft, ¿qué ocurre?',
    choices: [
      'No puede usar NTLMv1, pero sí NTLMv2, que el grupo sigue permitiendo',
      'Funciona, pero la sesión se protege con RC4 en lugar de AES',
      'Funciona, pero sin delegación y con un TGT de 4 horas',
      'No puede autenticarse: los miembros del grupo no usan NTLM',
    ],
    answer: 3,
    explain:
      'Los miembros de Protected Users no pueden usar NTLM, ni DES o RC4 en la preautenticación, no se delegan y su TGT no se renueva más allá de 4 horas (valor del fabricante: Microsoft). Un equipo que solo habla NTLM los deja fuera. «Sin delegación y con un TGT de 4 horas» tienta: mezcla dos restricciones ciertas con un acceso que no llega a producirse.',
  },
  {
    id: 'ob-op5-023',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'analyze',
    prompt:
      'Supuesto: NOM-APP valida a las personas con un bind simple por el puerto 389, sin StartTLS. Alguien propone resolverlo exigiendo la firma LDAP en DC1 y DC2. ¿Qué es correcto, según Microsoft?',
    choices: [
      'Basta: con la firma exigida, la contraseña del bind simple viaja cifrada',
      'No basta: la firma solo se aplica a SASL y no protege los binds simples',
      'Basta si además se pone el enlace de canal en «When supported»',
      'No hace falta: desde Windows Server 2025 el 389 cifra los binds simples',
    ],
    answer: 1,
    explain:
      'Según Microsoft, la firma LDAP da integridad, no confidencialidad, y solo se aplica a sesiones SASL sin TLS en el 389; los binds simples necesitan TLS, por StartTLS en el 389 o por LDAPS en el 636. El enlace de canal ata la autenticación a una sesión TLS concreta, así que sin TLS no aporta nada.',
  },
  {
    id: 'ob-op5-024',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: una auditoría descubre que todos los puestos de `OU=Puestos` tienen la misma contraseña en la cuenta de administrador local. ¿Qué medida documentada por Microsoft ataca justo ese problema?',
    choices: [
      'Meter la cuenta de administrador local en el grupo Protected Users',
      'Convertirla en una cuenta de servicio administrada de grupo (gMSA)',
      'Windows LAPS, que rota y guarda la contraseña del administrador local',
      'Restablecer dos veces la contraseña de `krbtgt`, con 10 horas entre ambas',
    ],
    answer: 2,
    explain:
      'Windows LAPS rota y guarda la contraseña de una cuenta de administrador local, con copia en Active Directory (`BackupDirectory` 2) o en Entra ID, y Microsoft la presenta como defensa frente al *pass-the-hash* y el movimiento lateral. Protected Users es un grupo del dominio, la gMSA es para servicios y restablecer `krbtgt` protege los TGT, no las cuentas locales.',
  },

  // ── op5m4 · Identidad en la nube y federación ──────────────────────────────
  {
    id: 'ob-op5-025',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt: 'Señale la afirmación FALSA sobre los enlaces (bindings) de SAML 2.0.',
    choices: [
      'HTTP Redirect comprime el mensaje con DEFLATE antes de meterlo en la URL',
      'HTTP Artifact envía solo una referencia, `SAMLart`, resuelta por canal directo',
      'HTTP POST lleva el mensaje en base64 en un campo oculto de un formulario',
      'En HTTP Redirect, el `RelayState` puede ocupar hasta 256 bytes',
    ],
    answer: 3,
    explain:
      'La norma limita el `RelayState` a 80 bytes en HTTP Redirect y recomienda protegerlo en integridad (Bindings §3.4.3). Las otras tres son ciertas: Redirect usa DEFLATE, base64 y codificación para URL; Artifact solo transporta `SAMLart`, que se recoge con `<ArtifactResolve>`; y POST viaja en un formulario HTML que se envía solo.',
  },
  {
    id: 'ob-op5-026',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'apply',
    prompt:
      'Un SP recibe una aserción SAML con `NotBefore="2026-11-29T08:00:00Z"` y `NotOnOrAfter="2026-11-29T08:05:00Z"`, y la procesa exactamente a las 08:05:00 UTC. ¿Qué debe hacer?',
    choices: [
      'Aceptarla, porque el minuto 08:05 todavía está dentro de la ventana',
      'Aceptarla, porque `NotBefore` ya ha pasado y con eso basta',
      'Rechazarla: `NotOnOrAfter` es el instante en que la aserción caduca',
      'Rechazarla, porque sin `<OneTimeUse>` ninguna aserción es válida',
    ],
    answer: 2,
    explain:
      'En SAML Core, `NotBefore` es el primer instante válido y `NotOnOrAfter` el instante en que la aserción deja de valer, así que a las 08:05:00 en punto ya ha caducado. Que `NotBefore` haya pasado es necesario, pero no suficiente, y `<OneTimeUse>` pide usarla en el momento sin guardarla: no alarga nada.',
  },
  {
    id: 'ob-op5-027',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'analyze',
    prompt:
      'Supuesto: el IdP con el que federa una aplicación del Consorcio cambia su clave de firma y, desde ese momento, el SP no consigue verificar la firma de las aserciones. ¿Qué falta y qué debe hacer el SP mientras tanto?',
    choices: [
      'Cargar los metadatos nuevos del IdP y, entretanto, no fiarse de esas aserciones',
      'Aceptar las aserciones sin verificar, porque en Core la firma es opcional',
      'Pedir al IdP que envíe las respuestas por HTTP Redirect, sin firma',
      'Poner `WantAuthnRequestsSigned` a false en sus propios metadatos de SP',
    ],
    answer: 0,
    explain:
      'Las claves públicas del IdP viajan en sus metadatos, en `<KeyDescriptor use="signing">`; sin los nuevos, el SP no puede verificar y, como manda Core, no debe fiarse de una aserción cuya firma no valida. Con POST el perfil exige firma, la `<Response>` nunca va por Redirect y `WantAuthnRequestsSigned` es un atributo del IdP, no del SP.',
  },
  {
    id: 'ob-op5-028',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt: 'Señale la respuesta INCORRECTA sobre OAuth 2.0.',
    choices: [
      'El token de refresco solo se presenta al servidor de autorización',
      'La concesión de credenciales de cliente puede usarla un cliente público',
      'El código de autorización es de un solo uso y conviene que dure 10 minutos como mucho',
      'Conviene enviar los tokens portadores en la cabecera `Authorization`, no en la URL',
    ],
    answer: 1,
    explain:
      'La concesión de credenciales de cliente sirve a un cliente que actúa en su propio nombre, y ese cliente tiene que ser confidencial: uno público no puede guardar un secreto. Lo demás es cierto: el token de refresco nunca va al servidor de recursos (RFC 6749 §1.5), el código es de un solo uso con 10 minutos recomendados (§4.1) y la RFC 6750 pide la cabecera.',
  },
  {
    id: 'ob-op5-029',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'apply',
    prompt:
      'Una organización quiere llegar a AAL2 combinando dos autenticadores de un solo factor. Según la NIST SP 800-63B-4, ¿qué combinación vale?',
    choices: [
      'Una contraseña y un biométrico, sin ningún elemento físico',
      'Dos contraseñas distintas, una de 15 y otra de 8 caracteres',
      'Un biométrico de huella dactilar por sí solo',
      'Una contraseña y un OTP generado en un dispositivo físico',
    ],
    answer: 3,
    explain:
      'La 63B-4 §2.2.1 dice que, si se combinan dos autenticadores de un solo factor, uno debe ser físico, algo que se tiene (un OTP, un fuera de banda, un secreto de consulta o un criptográfico), y el otro una contraseña o un biométrico. Contraseña más biométrico no tiene nada físico, dos contraseñas son el mismo factor y un biométrico nunca es un autenticador por sí solo.',
  },
  {
    id: 'ob-op5-030',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'apply',
    prompt:
      'Un televisor de una sala de reuniones usa la concesión de dispositivo de OAuth. El servidor no indicó intervalo de consulta y, tras una consulta, responde `slow_down`. ¿Cuánto debe esperar ahora el televisor entre consultas?',
    choices: [
      '10 segundos: 5 por defecto más 5 por el `slow_down`',
      '5 segundos, porque `slow_down` es solo un aviso',
      '30 segundos, el paso por defecto de los códigos TOTP',
      '60 segundos, hasta que la persona autorice desde otro equipo',
    ],
    answer: 0,
    explain:
      'La RFC 8628 fija 5 segundos entre consultas si el servidor no indica intervalo, y cada `slow_down` suma otros 5: el televisor pasa a 10. Ignorar el aviso no es lo previsto. Los 30 segundos son el paso de TOTP, de otra norma, y la persona autoriza desde otro dispositivo mientras el equipo sigue consultando.',
  },
  {
    id: 'ob-op5-031',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt: 'Señale la afirmación FALSA sobre OpenID Connect y los JWT.',
    choices: [
      'En el ID Token, `sub` es único dentro del emisor y nunca se reasigna',
      'El `iss` del ID Token es una URL `https` sin consulta ni fragmento',
      'La RFC 7519 hace obligatorios `iss`, `sub` y `aud` en todo JWT',
      'OpenID Connect Core se ha publicado también como ISO/IEC 26131:2024',
    ],
    answer: 2,
    explain:
      'En la RFC 7519 todos los claims registrados son opcionales; son los perfiles, como OIDC Core o la RFC 9068, los que los vuelven obligatorios. Las demás son ciertas: `sub` es único en el emisor, nunca se reasigna y tiene 255 caracteres ASCII como mucho; `iss` es una URL `https` sin consulta ni fragmento; y OIDC Core es ISO/IEC 26131:2024.',
  },
  {
    id: 'ob-op5-032',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: una persona deja el Consorcio y hay que cortar su acceso a una aplicación en la nube aprovisionada con SCIM 2.0, pero conservando allí su cuenta para la auditoría. ¿Qué petición encaja?',
    choices: [
      '`DELETE /Users/{id}`, que responde 204 y solo deshabilita la cuenta',
      '`PATCH /Users/{id}` con una operación `replace` que pone `active` a false',
      '`PUT /Users/{id}` sin cuerpo, que vacía la cuenta y la deja inactiva',
      '`POST /Users` con el mismo `userName`, que responde 409 y la bloquea',
    ],
    answer: 1,
    explain:
      '`active` es el estado administrativo del recurso `User`, y un PATCH con `replace` a false es la baja administrativa que conserva la cuenta. DELETE la borra (204 No Content), PUT reemplaza el recurso entero y nunca crea, y un POST con un `userName` existente solo devuelve 409 Conflict, sin cambiar nada. PATCH es opcional en el servidor.',
  },

  // ── op5m5 · MFA, modelos de control de acceso y acceso condicional ─────────
  {
    id: 'ob-op5-033',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt:
      'Según la NIST SP 800-63B-4, señale la respuesta INCORRECTA sobre los tiempos de reautenticación.',
    choices: [
      'En AAL3, la inactividad SHOULD ser como mucho de 30 minutos',
      'En AAL2, la inactividad SHOULD ser como mucho de una hora (60 minutos)',
      'En AAL3, el tiempo total SHALL ser como mucho de 12 horas',
      'En AAL1, el tiempo total SHOULD ser como mucho de 30 días',
    ],
    answer: 0,
    explain:
      'En AAL3 la inactividad SHOULD no pasar de 15 minutos, no de 30. Las otras tres son las cifras de la guía: en AAL1, tiempo total SHOULD ≤ 30 días; en AAL2, tiempo total SHOULD ≤ 24 horas e inactividad SHOULD ≤ 1 hora; en AAL3, tiempo total SHALL ≤ 12 horas.',
  },
  {
    id: 'ob-op5-034',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: un organismo que dice seguir la NIST SP 800-63B-4 obliga a cambiar la contraseña cada 90 días y a incluir un símbolo y una mayúscula. ¿Qué dice la guía de esas dos reglas?',
    choices: [
      'Que las dos son correctas, pero solo para las cuentas de administración',
      'Que las dos son recomendables (SHOULD) si la contraseña es corta',
      'Que la composición está prohibida, pero el cambio periódico es obligatorio',
      'Que las dos están prohibidas; el cambio se fuerza solo si hay compromiso',
    ],
    answer: 3,
    explain:
      'La 63B-4 §3.1.1.2 prohíbe (SHALL NOT) tanto las reglas de composición como el cambio periódico obligatorio, y pide forzar el cambio solo cuando haya indicios de compromiso. Lo que sí exige es longitud (15 como factor único, 8 dentro de MFA) y comparar la contraseña entera con una lista de bloqueo.',
  },
  {
    id: 'ob-op5-035',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt: 'Señale la afirmación FALSA sobre HOTP.',
    choices: [
      'Usa un contador de 8 bytes que generador y validador llevan sincronizado',
      'El truncado dinámico se queda con 31 bits y da al menos 6 dígitos',
      'La RFC fija en 3 valores la ventana de anticipación del validador',
      'El secreto compartido debe tener al menos 128 bits; se recomiendan 160',
    ],
    answer: 2,
    explain:
      'La RFC 4226 recomienda una ventana de anticipación `s` para tolerar pulsaciones que no se usaron, pero no le da ninguna cifra (§7.4). Las demás son ciertas: contador `C` de 8 bytes (§5), truncado a 31 bits con 6 dígitos como mínimo y hasta 8 (§5.3), y secreto de al menos 128 bits, con 160 recomendados (§4).',
  },
  {
    id: 'ob-op5-036',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'apply',
    prompt:
      'Se evalúan cuatro tokens OTP para un servicio que sigue la NIST SP 800-63B-4. ¿Cuál cumple los mínimos que la guía fija para cualquier OTP?',
    choices: [
      'Clave de 80 bits, 6 dígitos y un código nuevo cada 30 segundos',
      'Clave de 128 bits, 6 dígitos y un código nuevo cada 60 segundos',
      'Clave de 160 bits, 4 dígitos y un código nuevo cada 30 segundos',
      'Clave de 128 bits, 6 dígitos y un código nuevo cada 5 minutos',
    ],
    answer: 1,
    explain:
      'La 63B-4 §3.1.4 pide para un OTP una clave con al menos 112 bits de seguridad, una salida de al menos 6 dígitos y, si depende del reloj, un código nuevo al menos cada 2 minutos. Al de 80 bits le falla la clave, al de 4 dígitos la salida y al de 5 minutos la frecuencia. Cumplirlos no lo hace resistente al phishing.',
  },
  {
    id: 'ob-op5-037',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'apply',
    prompt:
      'A diferencia de op.acc.6, ¿qué ocurre en op.acc.5 (usuarios externos) al pasar del nivel BAJO al MEDIO en las dimensiones C, I, T y A?',
    choices: [
      'R1 sale del corchete: ya no bastan las contraseñas, y se añade R5',
      'Se añaden R8 y R9, como en la medida de usuarios de la organización',
      'Se añaden R6, limitación de la ventana de acceso, y R7, suspensión',
      'Nada: op.acc.5 exige en MEDIO lo mismo que en el nivel BAJO',
    ],
    answer: 0,
    explain:
      'La celda BAJO de op.acc.5 es «+ [R1 o R2 o R3 o R4]» y la de MEDIO, «+ [R2 o R3 o R4] + R5»: la contraseña sola (R1) desaparece y se añade el registro. En op.acc.6, en cambio, R1 sigue en el corchete en todos los niveles. R8 y R9 solo existen en op.acc.6, y R6 y R7 aparecen allí en el nivel ALTO.',
  },
  {
    id: 'ob-op5-038',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt:
      'Según la NISTIR 7316, ¿qué dos debilidades tiene el control de acceso discrecional (DAC)?',
    choices: [
      'El propietario no puede cambiar los derechos y todo depende de etiquetas',
      'Exige definir roles, y un tercer rol puede romper la separación de funciones',
      'Depende de condiciones del entorno y necesita una fuente de atributos fiable',
      'La lectura es transitiva, porque quien lee copia, y es vulnerable a troyanos',
    ],
    answer: 3,
    explain:
      'La NISTIR 7316 §2.2.1 dice que en DAC conceder lectura es transitivo (quien lee puede copiar) y que los troyanos actúan con los permisos de quien los ejecuta. La autoridad central y las etiquetas describen el control de acceso obligatorio; el tercer rol que rompe la separación es la debilidad que NIST señala en RBAC, y el entorno y los atributos son de ABAC.',
  },
  {
    id: 'ob-op5-039',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'understand',
    prompt: 'Señale la afirmación FALSA sobre los modelos de control de acceso según NIST.',
    choices: [
      'En el control de acceso obligatorio decide una autoridad central, no el propietario',
      'En el RBAC núcleo, cada permiso puede asignarse a un solo rol',
      'En ABAC, las condiciones del entorno son independientes del sujeto y del objeto',
      'Técnicamente, RBAC también es una forma de control no discrecional',
    ],
    answer: 1,
    explain:
      'En el RBAC núcleo las asignaciones de permisos a roles, y de personas a roles, son de muchos a muchos: un mismo permiso puede estar en varios roles. Las otras tres son ciertas: el control obligatorio lo decide una autoridad central (SP 800-192), ABAC usa condiciones del entorno como la hora o la ubicación (SP 800-162) y la NISTIR 7316 §2.2.2 sitúa RBAC entre los no discrecionales.',
  },
  {
    id: 'ob-op5-040',
    domain: 'Identidad corporativa',
    cognitiveLevel: 'analyze',
    prompt:
      'Supuesto: en un inquilino de Entra ID con evaluación continua de acceso (CAE), un administrador deshabilita la cuenta de una persona que tiene abierta una sesión de Exchange Online con un token emitido hace dos horas. Según Microsoft, ¿qué ocurre?',
    choices: [
      'Nada hasta que el token caduque, lo que con CAE puede tardar hasta 28 horas',
      'Nada hasta la hora siguiente, porque el token dura una hora por defecto',
      'Exchange Online recibe el evento crítico casi al momento y corta el acceso',
      'Solo se bloquean los inicios de sesión nuevos; las sesiones abiertas siguen',
    ],
    answer: 2,
    explain:
      'Con CAE, servicios como Exchange Online, SharePoint Online y Teams reciben casi en tiempo real eventos críticos, entre ellos una cuenta deshabilitada; por eso Microsoft permite que esos tokens duren hasta 28 horas. Pensar que nada cambia hasta las 28 horas olvida que esa vida larga solo es posible gracias a los eventos. Sin CAE, el token duraría una hora por defecto (valor del fabricante: Microsoft).',
  },
];
