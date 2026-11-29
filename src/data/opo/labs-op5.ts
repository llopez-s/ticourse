import type { ClassifyData, LabMeta, OrderData } from '../labs';

// ---------------------------------------------------------------------------
// Redes y ENS · Bloque 5 (Identidad corporativa) — Consorcio Provincial de Arcedo
// Fuentes: docs/superpowers/sources/2026-11-29-op5-fuentes.md (estándares) y
// 2026-11-29-op5-fuentes-microsoft.md (Microsoft Learn, rotulado «valor del fabricante: Microsoft»).
// RADIUS y 802.1X, como los enseña op3m5; la VPN del personal, como la fija op2s1.
// Canon: docs/superpowers/canon/arcedo.md §7f (directorio, NOM-APP, la nube siempre «supuesto»),
// §7c (DC1/DC2, RADIUS 10.20.72.60) y §7e (VPN del personal contra el RADIUS).
// ---------------------------------------------------------------------------

export const OP5_LABS: LabMeta[] = [
  {
    id: 'opl5a',
    sectionId: 'op5',
    title: 'Del inicio de sesión a la carpeta compartida',
    icon: '🎟️',
    minutes: 10,
    xp: 75,
    kind: 'order',
    brief:
      'Una persona inicia sesión en su puesto del dominio ad.arcedo.example y abre una carpeta compartida. Ordena los 8 momentos de Kerberos, desde el AS-REQ que el controlador de dominio rechaza porque pide preautenticación hasta el AP-REP con el que el servidor se identifica y deja entrar. Los mensajes y sus números son de la RFC 4120; lo que añade Windows (el PAC de Kerberos, la cuenta krbtgt, las vidas de los tickets) va rotulado como valor del fabricante.',
  },
  {
    id: 'opl5b',
    sectionId: 'op5',
    title: '¿Quién decide el acceso?',
    icon: '🗝️',
    minutes: 12,
    xp: 100,
    kind: 'classify',
    brief:
      'Doce requisitos de acceso. Decide qué modelo los describe: discrecional (DAC, decide el propietario), control de acceso obligatorio (decide una autoridad central con etiquetas), basado en roles (RBAC) o basado en atributos (ABAC). Las definiciones son las de NIST: glosario de CSRC, NISTIR 7316 y SP 800-162. Ojo: para la NISTIR 7316, RBAC es técnicamente no discrecional, pero se estudia como modelo propio. Necesitas ≥80 %.',
  },
  {
    id: 'opl5c',
    sectionId: 'op5',
    title: '¿Qué protocolo resuelve esto?',
    icon: '🪪',
    minutes: 12,
    xp: 100,
    kind: 'classify',
    brief:
      'Doce situaciones de identidad. Elige el protocolo que las resuelve: LDAP (consultar el directorio y comprobar una contraseña), Kerberos (inicio de sesión único dentro del dominio), SAML 2.0 (aserciones firmadas para aplicaciones web), OIDC (OpenID Connect) y OAuth 2.0 (tokens para aplicaciones y API), SCIM 2.0 (System for Cross-domain Identity Management: alta y baja de cuentas en otra aplicación) o RADIUS (autenticar el acceso a la red). El Consorcio no tiene hoy servicios en la nube: las situaciones de nube son supuestos. Necesitas ≥80 %.',
  },
];

// ---------------------------------------------------------------------------
// Order labs
// ---------------------------------------------------------------------------

export const OP5_ORDER_DATA: Record<string, OrderData> = {
  opl5a: {
    prompt:
      'Ana Ruiz (persona de ejercicio, cuenta ana.ruiz) inicia sesión en un puesto de la VLAN 10 de la sede, 10.20.10.157, unido al dominio ad.arcedo.example, y abre una carpeta compartida. Contesta DC1, 10.20.72.11; podría hacerlo DC2, porque el KDC corre en cada controlador (valor del fabricante: Microsoft). Supuesto: la carpeta está en un servidor de archivos del dominio, y el dominio exige preautenticación (la RFC 4120 §8.1 deja a cada realm decidir si la activa por defecto). Toca los momentos en el orden en que ocurren.',
    steps: [
      {
        text: 'El puesto envía un AS-REQ sin preautenticación a DC1, por el puerto 88, pidiendo un TGT',
        detail:
          'Es el intercambio con el servicio de autenticación de la RFC 4120 §3.1: un KRB_AS_REQ (tipo de mensaje 10, §7.5.7) que viaja en claro, con un nonce aleatorio que la respuesta cifrada tendrá que repetir. Lo que pide es un TGT (ticket-granting ticket), es decir, un ticket para el principal krbtgt de su realm (§7.3). El KDC MUST aceptar UDP y TCP y SHOULD escuchar en el 88 (§7.2); el puesto lo localiza por los SRV _kerberos que publican DC1 y DC2 (op3m2).',
      },
      {
        text: 'DC1 contesta con un KRB_ERROR: KDC_ERR_PREAUTH_REQUIRED',
        detail:
          'El KDC rechaza la petición con un KRB_ERROR (tipo 30) y el código 25, KDC_ERR_PREAUTH_REQUIRED, «Additional pre-authentication required» (RFC 4120 §7.5.9). Ese mensaje de error no va cifrado ni protegido en integridad (§3.1). Exigir la preautenticación tiene sentido: sin ella, cualquiera podría pedir respuestas cifradas con la clave derivada de la contraseña de otra persona y atacarlas fuera de línea (§3.1).',
      },
      {
        text: 'El puesto repite el AS-REQ con PA-ENC-TIMESTAMP, su marca de tiempo cifrada con la clave de la persona',
        detail:
          'Los clientes MUST soportar PA-ENC-TIMESTAMP y, si llega KDC_ERR_PREAUTH_REQUIRED, SHOULD reintentar con él (RFC 4120 §8.1). Es el padata de tipo 2 (§7.5.2): la marca de tiempo del cliente cifrada con su clave secreta (§5.2.7.2). Solo mitiga los ataques de diccionario: FAST (RFC 6113) mete la preautenticación en un canal protegido. El cifrado que todo Kerberos MUST implementar es AES256-CTS-HMAC-SHA1-96, el tipo 18 (RFC 4120 §8.1 y RFC 3962); RC4-HMAC (23) es SHOULD NOT desde la RFC 8429.',
      },
      {
        text: 'DC1 envía el AS-REP con el TGT, sellado con la clave de la cuenta krbtgt',
        detail:
          'KRB_AS_REP (tipo 11). Lleva el ticket, sellado con la clave del servidor, que aquí es el servicio de concesión de tickets (krbtgt), y una parte, cifrada con la clave de la persona, que contiene la clave de sesión y el nonce repetido (RFC 4120 §1.1 y §3.1). En Windows, la clave que cifra los TGT deriva de la contraseña de la cuenta KRBTGT, que no se puede borrar ni renombrar (valor del fabricante: Microsoft). «Maximum lifetime for user ticket»: 10 horas, y su renovación, 7 días por defecto (valor del fabricante: Microsoft, fichas archivadas); la RFC 4120 §8.2 recomienda un día y una semana.',
      },
      {
        text: 'Con el TGT y un autenticador, el puesto envía un TGS-REQ para el SPN del servidor de archivos',
        detail:
          'KRB_TGS_REQ (tipo 12), dirigido al servicio de concesión de tickets (TGS, ticket-granting service): su formato es casi el del AS-REQ, pero va protegido con la clave de sesión del TGT, no con la de la persona (RFC 4120 §3.3). El puesto presenta el TGT junto a un autenticador fresco (§1.1); su padata es PA-TGS-REQ, el tipo 1 (§7.5.2). El servicio se nombra por su SPN, que solo puede estar registrado en una cuenta (valor del fabricante: Microsoft).',
      },
      {
        text: 'DC1 devuelve el TGS-REP con el ticket de servicio y una clave de sesión nueva para hablar con el servidor',
        detail:
          'KRB_TGS_REP (tipo 13). La parte para el cliente va cifrada con la clave de sesión del TGT (RFC 4120 §3.3) y trae la clave de sesión para el servicio; el ticket va sellado con la clave de la cuenta del servidor de archivos, así que el puesto no puede leerlo (§1.1). Vida máxima del ticket de servicio: 600 minutos por defecto (valor del fabricante: Microsoft).',
      },
      {
        text: 'El puesto presenta al servidor de archivos un AP-REQ con el ticket y un autenticador recién sellado',
        detail:
          'KRB_AP_REQ (tipo 14, RFC 4120 §3.2): el ticket más un autenticador cifrado con la clave de sesión, con una marca de tiempo. El ticket viaja tal cual en cada petición (cifrado, pero sin nada que impida copiarlo) y podría reutilizarse; el autenticador fresco es lo que lo impide (§1.1). El servidor descifra el ticket con su propia clave y comprueba la hora: si difiere más que la holgura permitida, típicamente 5 minutos, devuelve KRB_AP_ERR_SKEW, el 37 (§3.2.3), el caso de op3m4. Para exigir autenticación mutua, el puesto marca MUTUAL-REQUIRED en ap-options.',
      },
      {
        text: 'El servidor responde con un AP-REP (autenticación mutua) y abre la carpeta según los grupos del PAC de Kerberos',
        detail:
          'Con MUTUAL-REQUIRED, el servidor contesta un KRB_AP_REP (tipo 15) cifrado con la clave de sesión y que repite la marca de tiempo del cliente: así el puesto sabe que habla con el servidor de verdad (RFC 4120 §3.2); con NTLM, el cliente no puede verificar al servidor (valor del fabricante: Microsoft). Para decidir qué puede hacer Ana, el servidor usa el PAC de Kerberos (Privilege Attribute Certificate), con sus pertenencias a grupos, y no consulta al DC en cada conexión salvo para validarlo (valor del fabricante: Microsoft, MS-PAC).',
      },
    ],
  },
};

// ---------------------------------------------------------------------------
// Classify labs
// ---------------------------------------------------------------------------

export const OP5_CLASSIFY_DATA: Record<string, ClassifyData> = {
  opl5b: {
    passPct: 80,
    categories: [
      { id: 'dac', label: 'Discrecional (DAC)' },
      { id: 'obligatorio', label: 'Control de acceso obligatorio' },
      { id: 'rbac', label: 'Basado en roles (RBAC)' },
      { id: 'abac', label: 'Basado en atributos (ABAC)' },
    ],
    items: [
      {
        text: 'Quien crea una carpeta en el servidor decide a qué compañeros da lectura y a cuáles escritura',
        answer: 'dac',
        why: 'Es la definición del glosario de CSRC, tomada de NIST SP 800-192: parte del control queda a la discreción del propietario del objeto, que decide quién accede y con qué derechos.',
      },
      {
        text: 'Quien recibe permiso de lectura sobre un documento puede copiarlo y pasárselo a otra persona sin que el sistema lo impida',
        answer: 'dac',
        why: 'En el control discrecional, quien recibe acceso puede pasar la información o ceder privilegios (glosario de CSRC, de SP 800-53 Rev. 5). La NISTIR 7316 §2.2.1 lo cuenta como su debilidad: conceder lectura es transitivo, porque se puede copiar.',
      },
      {
        text: 'Cada archivo guarda una lista de control de acceso con los bits de propietario, grupo y otros, que el propietario cambia a voluntad',
        answer: 'dac',
        why: 'La NISTIR 7316 §2.2.1 dice que el control discrecional se implementa sobre todo con listas de control de acceso (ACL) y con bits de propietario, grupo y otros. También señala que es vulnerable a los troyanos.',
      },
      {
        text: 'Cada documento lleva una etiqueta de sensibilidad y cada persona una autorización formal: solo se lee si la autorización alcanza la etiqueta',
        answer: 'obligatorio',
        why: 'El glosario de CSRC, de SP 800-44 v2, define así el control obligatorio: restringe por la sensibilidad (etiqueta) del recurso y por la habilitación formal (clearance) del usuario.',
      },
      {
        text: 'El autor de un informe con la clasificación más alta no puede rebajarlo a una inferior: solo puede hacerlo la autoridad central',
        answer: 'obligatorio',
        why: 'En el control obligatorio decide una autoridad central, no el propietario, que no puede cambiar los derechos. El ejemplo del glosario de CSRC (de SP 800-192) es militar: el propietario no puede bajar algo de top-secret a secret.',
      },
      {
        text: 'Aunque sea su autor, quien puede leer un expediente etiquetado no puede cederle ese derecho a nadie ni cambiar su etiqueta de sensibilidad: lo impone el sistema',
        answer: 'obligatorio',
        why: 'El glosario de CSRC (de SP 800-53 Rev. 5) dice que el control obligatorio restringe precisamente lo que el discrecional permite: pasar la información, ceder privilegios y cambiar atributos de seguridad. Es una forma de control no discrecional.',
      },
      {
        text: 'Quien entra en el área de nóminas recibe el perfil del puesto y con él todos sus permisos; al cambiar de área se le retira el perfil, no permiso a permiso',
        answer: 'rbac',
        why: 'Es el núcleo de RBAC (NISTIR 7316 §3.4.1): los permisos (operación sobre objeto) se asignan a roles y las personas a roles. En el Consorcio, el grupo global GG-Nominas reúne a las personas de nóminas (canon §7f).',
      },
      {
        text: 'Quien prepara las nóminas no puede tener asignado también el perfil de quien las aprueba: los dos son mutuamente excluyentes',
        answer: 'rbac',
        why: 'Es la separación de funciones estática de RBAC, restricciones sobre la asignación de roles (SSOD en la NISTIR 7316 §3.4 y §5.2, con el ejemplo de cajero y supervisor). Nóminas es un sistema MEDIA (canon §7b), y op.acc.3, segregación de funciones, se exige por C I T A y aplica desde el nivel MEDIO (nóminas tiene C, I y A en MEDIO).',
      },
      {
        text: 'El perfil de jefatura de servicio incluye todos los permisos del perfil de técnico y añade los suyos',
        answer: 'rbac',
        why: 'Es RBAC jerárquico (NISTIR 7316 §3.4.2): un orden parcial con herencia, como el rol Specialist que contiene a Doctor e Intern. Es uno de los cuatro modelos de la taxonomía: núcleo, jerárquico, estático y dinámico.',
      },
      {
        text: 'Supuesto: la aplicación de nóminas solo se abre si la persona es del área de nóminas, el equipo es del Consorcio y es horario laboral',
        answer: 'abac',
        why: 'NIST SP 800-162 §2: se concede o deniega según atributos del sujeto (su área), del objeto, condiciones del entorno (la hora) y una política escrita con ellos. Cambia la hora y la misma persona queda fuera, aunque nadie le haya quitado un rol.',
      },
      {
        text: 'Antes de abrir un expediente, un componente evalúa la política con el área de la persona y la sensibilidad del expediente, que le sirve otra fuente, y otro aplica la decisión delante de la aplicación',
        answer: 'abac',
        why: 'Es la arquitectura de NIST SP 800-162 §3: el PDP decide evaluando las políticas, el PIP le sirve los atributos y el PEP aplica la decisión (el PAP gestiona las políticas). PDP y PEP tienen el mismo sentido que en la confianza cero de op2m3.',
      },
      {
        text: 'Si sube el nivel de amenaza, se deniega el acceso desde fuera de la sede, aunque la persona y el recurso sean los mismos',
        answer: 'abac',
        why: 'NIST SP 800-162 §2 llama condiciones del entorno al contexto que no depende del sujeto ni del objeto: hora, día, ubicación o nivel de amenaza. Ni un rol ni una etiqueta cambian con la amenaza; un atributo del entorno, sí.',
      },
    ],
  },
  opl5c: {
    passPct: 80,
    categories: [
      { id: 'ldap', label: 'LDAP' },
      { id: 'kerberos', label: 'Kerberos' },
      { id: 'saml', label: 'SAML 2.0' },
      { id: 'oidc', label: 'OIDC / OAuth 2.0' },
      { id: 'scim', label: 'SCIM 2.0' },
      { id: 'radius', label: 'RADIUS' },
    ],
    items: [
      {
        text: 'NOM-APP valida a cada persona contra el directorio: entra con la cuenta svc-nominas, busca la entrada de la persona y repite la conexión con sus credenciales',
        answer: 'ldap',
        why: 'Es la integración de NOM-APP que fija el canon §7f: una búsqueda (Search, RFC 4511 §4.5) y un bind de nombre y contraseña (RFC 4513 §5.1.3), que no es adecuado sin confidencialidad. Los DC aceptan LDAPS en 636 con el certificado de la autoridad de certificación interna del Consorcio; lo normalizado es StartTLS en el 389 (RFC 4511 §4.14).',
      },
      {
        text: 'Un script tiene que encontrar, en todo el subárbol OU=Personal,DC=ad,DC=arcedo,DC=example, las entradas cuyo apellido empiece por «Ruiz»',
        answer: 'ldap',
        why: 'Una búsqueda con base en ese DN, ámbito wholeSubtree (2, la base y todos sus subordinados, RFC 4511 §4.5.1.2) y el filtro de subcadenas (sn=Ruiz*) de la RFC 4515 §3. El árbol de OU es el del canon §7f.',
      },
      {
        text: 'Una persona inicia sesión en su puesto con su cuenta de ad.arcedo.example y abre carpetas y aplicaciones del dominio sin volver a escribir la contraseña',
        answer: 'kerberos',
        why: 'Con el TGT del inicio de sesión se piden tickets de servicio sin volver a teclear nada (RFC 4120 §1.1); en Active Directory, el KDC corre en cada DC, aquí DC1 y DC2 (valor del fabricante: Microsoft). Es el inicio de sesión único dentro del dominio.',
      },
      {
        text: 'Un servicio del dominio debe autenticar al puesto y demostrarle a su vez quién es, sin que la contraseña de la persona viaje por la red',
        answer: 'kerberos',
        why: 'Con MUTUAL-REQUIRED, el servidor responde un KRB_AP_REP que repite la marca de tiempo del cliente (RFC 4120 §3.2). Microsoft cuenta la autenticación mutua entre las ventajas de Kerberos frente a NTLM, que no deja al cliente verificar al servidor (valor del fabricante: Microsoft).',
      },
      {
        text: 'Supuesto: una plataforma de formación externa recibe por el navegador un documento XML firmado en el que el proveedor de identidad afirma quién es la persona y qué atributos tiene',
        answer: 'saml',
        why: 'Es una aserción SAML 2.0 con <AuthnStatement> y <AttributeStatement> (Core §2.3.3 y §2.7). En el perfil Web Browser SSO, con el enlace HTTP POST la aserción MUST ir firmada (Profiles §4.1.4.5). Supuesto: el Consorcio no tiene esa plataforma.',
      },
      {
        text: 'Supuesto: el proveedor de identidad debe entregar a la aplicación su respuesta XML firmada en un formulario HTML oculto, porque en la URL no cabe',
        answer: 'saml',
        why: 'En SAML Profiles §4.1, la <Response> va por HTTP POST o Artifact, y Redirect MUST NOT, porque no cabe en la URL. El enlace HTTP POST mete el mensaje en base64 en un control oculto de un formulario (Bindings §3.5).',
      },
      {
        text: 'Supuesto: una aplicación móvil del personal, que no puede guardar secretos, necesita un token para llamar a una API y lo canjea con un código de un solo uso y un verificador',
        answer: 'oidc',
        why: 'Es la concesión de código de autorización de OAuth 2.0 (RFC 6749 §4.1) con PKCE (RFC 7636). Una app nativa es un cliente público, y la RFC 9700 §2.1.1 (BCP 240) hace PKCE obligatorio para ellos, con S256.',
      },
      {
        text: 'Supuesto: una aplicación web quiere saber quién ha iniciado sesión y recibe un JWT firmado con iss, sub, aud, exp e iat, además del token de acceso',
        answer: 'oidc',
        why: 'Es el ID Token de OpenID Connect Core §2: un JWT firmado con JWS, con esos cinco claims obligatorios y aud con el client_id. OIDC es una capa de identidad sobre OAuth 2.0, y el scope debe incluir openid (§3.1.2.1).',
      },
      {
        text: 'Supuesto: al dar de alta a una persona en el directorio, su cuenta debe crearse sola en una aplicación de un proveedor en la nube, con un POST a /Users que responde 201',
        answer: 'scim',
        why: 'SCIM 2.0 crea usuarios con POST al endpoint /Users: 201 si se crea y 409 si ya existe (RFC 7644 §3.3); userName es obligatorio (RFC 7643 §4.1). Microsoft Entra ID aprovisiona aplicaciones con SCIM, junto a SAML u OIDC para el inicio de sesión (valor del fabricante: Microsoft).',
      },
      {
        text: 'Supuesto: cuando una persona deja el Consorcio, su cuenta en una aplicación en la nube debe quedar desactivada o borrarse sin que nadie entre a mano en ella',
        answer: 'scim',
        why: 'En SCIM, el atributo active es el estado administrativo de la cuenta (RFC 7643 §4.1) y un DELETE correcto responde 204 (RFC 7644 §3.6). Es el remedio para la cuenta que nadie dio de baja; el inicio de sesión lo resuelve otro protocolo.',
      },
      {
        text: 'Un puesto de la VLAN 10 se conecta a una toma de la planta y el conmutador no le deja pasar tráfico hasta que el servidor 10.20.72.60 acepta sus credenciales y le indica la VLAN',
        answer: 'radius',
        why: 'Es el 802.1X del Consorcio (canon §7c, op3m5): el conmutador hace de autenticador y pregunta por RADIUS (UDP 1812, RFC 2865) al servidor del CPD, que en el Access-Accept fija la VLAN (RFC 3580 §3.31). RADIUS sobre TLS existe como RFC 6614, pero solo EXPERIMENTAL; la versión que lo haría norma (RadSec, radiusdtls-bis) sigue en la cola del RFC Editor.',
      },
      {
        text: 'El encaminador central, donde termina la VPN del personal, debe pasar a un servidor del CPD la contraseña del dominio y el segundo factor de cada persona que teletrabaja',
        answer: 'radius',
        why: 'Es el diseño de op2s1 (canon §7e): el encaminador central pasa la autenticación al RADIUS 10.20.72.60, con una política propia del teletrabajo. RADIUS va por UDP 1812 (RFC 2865), y la RFC 9765, que quita MD5, es solo EXPERIMENTAL.',
      },
    ],
  },
};
