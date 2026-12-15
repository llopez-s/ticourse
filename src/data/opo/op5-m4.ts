import type { Module } from '../../lib/types';

// ---------------------------------------------------------------------------
// OP5M4 — Identidad en la nube y federación: Microsoft Entra ID (inquilino, lo que
// no trae frente a AD DS, Entra Domain Services), identidad híbrida (Connect Sync,
// Cloud Sync, PHS, PTA, federación con AD FS, inicio de sesión único de conexión directa y PRT), SAML 2.0, OAuth 2.0
// con PKCE y la RFC 9700 (BCP 240), OpenID Connect, JWT y SCIM 2.0; Cl@ve solo como
// puntero a op6m7.
// Fuentes únicas: docs/superpowers/sources/2026-11-29-op5-fuentes.md (§6–§11) y
// 2026-11-29-op5-fuentes-microsoft.md (§D, §E, «Cambios recientes», «Discrepancias»).
// Escenario: canon arcedo.md §7f. El Consorcio NO tiene inquilino de Entra ID: todo
// ejemplo en Entra ID va rotulado «supuesto».
// ---------------------------------------------------------------------------
export const OP5_M4: Module = {
  id: 'op5m4',
  sectionId: 'op5',
  title: 'Identidad en la nube y federación',
  minutes: 32,
  objectives: [
    'Explicar qué es un inquilino de Microsoft Entra ID y deducir de la documentación de Microsoft qué no trae frente a Active Directory (OU, directiva de grupo, LDAP y Kerberos), y cuándo entra Microsoft Entra Domain Services, que es un servicio aparte',
    'Comparar Connect Sync y Cloud Sync, y la sincronización de hash de contraseñas (PHS), la autenticación de paso a través (PTA) y la federación, con sus valores del fabricante: ciclos de 2 y 30 minutos, mínimo de 3 agentes PTA y AD FS sin fecha de retirada',
    'Leer una aserción SAML 2.0 (emisor, sujeto, condiciones, audiencia y sentencias) y seguir el perfil Web Browser SSO con los enlaces HTTP Redirect, POST y Artifact y los metadatos',
    'Recorrer paso a paso el flujo de código de autorización con PKCE (método S256) y aplicar lo que la RFC 9700 (BCP 240) exige o desaconseja, sabiendo que OAuth 2.1 sigue siendo un borrador',
    'Distinguir el token de acceso, el token de refresco y el ID Token de OpenID Connect (un JWT con *claims* obligatorios), y usar SCIM 2.0 para dar de alta y, sobre todo, de baja las cuentas en las aplicaciones',
  ],
  blocks: [
    {
      t: 'p',
      md: 'Hoy el Consorcio Provincial de Arcedo no tiene nada de su identidad en la nube: un solo bosque con el dominio `ad.arcedo.example`, dos controladores (DC1 y DC2) y un correo propio, `correo.arcedo.example`, publicado con reenvío de puertos. **No tiene inquilino de Microsoft Entra ID.** Pero la pregunta llega tarde o temprano a cualquier organización: ¿qué pasa si el correo y la ofimática se van a la nube? Habría que decidir qué directorio manda, cómo se copian las cuentas, dónde se comprueba la contraseña y cómo entran las personas en aplicaciones que ya no están en el CPD. Esta lección da las piezas para esa decisión: Entra ID y la identidad híbrida (con valores del fabricante, siempre rotulados), y los estándares abiertos que hacen posible la **federación**: SAML 2.0, OAuth 2.0, OpenID Connect y SCIM 2.0. Todo ejemplo en Entra ID es un **supuesto**; el caso completo de esa migración es el supuesto `op5s1`.',
    },
    {
      t: 'links',
      title: 'Antes de seguir',
      items: [
        { label: 'Security+: identidades, federación, control de acceso y MFA (sp4m8)', href: '/learn/sp4m8' },
        { label: 'Active Directory: bosque, dominio, OU, grupos y GPO (lección op5m2)', href: '/learn/op5m2' },
        { label: 'La zona pública arcedo.example y su proveedor de DNS (lección op3m1)', href: '/learn/op3m1' },
        { label: 'eIDAS, firma e identificación ante las administraciones, Cl@ve incluida (lección op6m7)', href: '/learn/op6m7' },
      ],
    },
    { t: 'h', text: 'Microsoft Entra ID: un directorio en la nube que no es Active Directory' },
    {
      t: 'p',
      md: '**Microsoft Entra ID** es el nombre actual de lo que se llamó **Azure Active Directory** (Azure AD). Con el cambio también se renombraron las licencias (Microsoft Entra ID Free, P1 y P2) y productos como Microsoft Entra Connect o Microsoft Entra Domain Services; en cambio, el **Active Directory** de Windows Server (AD DS y AD FS) conserva su nombre. Microsoft lo define como un servicio de **gestión de identidades y accesos en la nube**, y todo inquilino de Microsoft 365, Azure o Dynamics CRM Online es un **inquilino** (*tenant*) de Microsoft Entra. Cada inquilino nace con un dominio inicial `nombre.onmicrosoft.com`, que **no se puede cambiar ni borrar**; los dominios propios se añaden como **dominios personalizados** y se verifican con un registro **TXT o MX** en la zona pública (TTL sugerido, **3600 s**). Todo esto es **valor del fabricante: Microsoft**, no una norma.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Supuesto: si el Consorcio abriera un inquilino',
      md: 'Las cuentas personales del Consorcio ya tienen un UPN (nombre principal de usuario) con el sufijo `arcedo.example` (`nombre.apellido@arcedo.example`, igual que el correo), y la zona pública `arcedo.example` está en el proveedor de DNS externo (lección `op3m1`). En el supuesto de un inquilino, `arcedo.example` sería el dominio personalizado, y el registro TXT de verificación iría en esa zona del proveedor, no en el DNS interno de DC1 y DC2. Nada de esto existe hoy: es el punto de partida del supuesto `op5s1`.',
    },
    {
      t: 'p',
      md: 'Lo que más confunde es pensar que Entra ID es «Active Directory en la nube». La documentación de Microsoft que compara los dos productos dice otra cosa: en AD la administración se delega con **dominios, OU y grupos**, y en Entra ID con **roles integrados** (control de acceso basado en roles); AD gestiona los equipos con **directiva de grupo**, y Entra ID los une y los gestiona con **Intune** (gestión de dispositivos móviles, MDM) y acceso condicional; los equipos unidos a Entra se autentican con **OAuth y OpenID Connect**; y las aplicaciones locales que hablan **LDAP, NTLM o Kerberos** se publican a través de **Microsoft Entra application proxy**. Quien necesita esas piezas clásicas tiene un producto distinto: **Microsoft Entra Domain Services**, un dominio administrado con unión a dominio, directiva de grupo, LDAP y autenticación Kerberos/NTLM, sin desplegar ni parchear controladores.',
    },
    {
      t: 'table',
      headers: ['Valor del fabricante: Microsoft', 'AD DS (el del Consorcio)', 'Microsoft Entra ID', 'Microsoft Entra Domain Services'],
      rows: [
        ['**Delegar la administración**', 'Dominios, OU y grupos (lección `op5m2`)', 'Roles integrados, como Global Administrator o Hybrid Identity Administrator', 'OU personalizadas sí, pero sin privilegios de Domain Admins ni Enterprise Admins'],
        ['**Gestionar los equipos**', 'Directiva de grupo', 'Unión a Entra, Intune (MDM) y acceso condicional', 'Directiva de grupo; los equipos deben estar en la red virtual del dominio administrado'],
        ['**Autenticación de los equipos**', 'Kerberos y NTLM (lección `op5m3`)', 'OAuth y OpenID Connect; funcionan por Internet', 'Kerberos y NTLM'],
        ['**LDAP**', 'Sí, 389 y LDAPS en 636 (lección `op5m1`)', 'No se presenta con LDAP: las aplicaciones LDAP locales se publican con application proxy', 'LDAP y LDAPS'],
        ['**Esquema y confianzas**', 'Propios del bosque', '—', 'Sin extensiones de esquema; confianzas de bosque con la edición (SKU) Enterprise; delegación restringida solo basada en recursos'],
      ],
    },
    {
      t: 'callout',
      kind: 'warn',
      title: '«Entra ID no tiene OU, GPO, LDAP ni Kerberos»: deducción, no cita',
      md: 'Esa frase no aparece tal cual en Microsoft Learn: se **deduce** de las dos páginas de comparación (una de 2022, ya con el nombre nuevo, y otra de 2025). Y Microsoft presenta Entra Domain Services como un **servicio aparte**, pensado para trasladar aplicaciones heredadas («lift-and-shift») como capacidad transitoria, **no** como sustituto del Active Directory local. En ese dominio administrado, la fuente de autoridad de las cuentas es Entra ID.',
    },
    {
      t: 'check',
      q: {
        q: 'Supuesto: el Consorcio abre un inquilino de Entra ID y alguien propone apuntar `NOM-APP`, que valida a las personas haciendo bind LDAP contra el directorio, «al LDAP de Entra ID». ¿Qué es correcto según la documentación de Microsoft?',
        choices: [
          'Cada inquilino de Entra ID ofrece un servicio LDAP en el puerto 389, igual que un controlador de dominio, y admite bind simple',
          'Entra ID no ofrece LDAP: Microsoft remite a Entra Domain Services, un servicio aparte, o a publicar la aplicación con application proxy',
          'Basta con crear en el inquilino una OU `Cuentas de servicio`, mover allí `svc-nominas` y apuntar NOM-APP al inquilino',
          'Entra ID traduce automáticamente cada bind LDAP en una aserción SAML, así que NOM-APP no necesita cambios',
        ],
        answer: 1,
        explain:
          'Las páginas de comparación de Microsoft asocian LDAP, NTLM y Kerberos a AD DS y a Entra Domain Services, y dicen que las aplicaciones locales con esos protocolos se publican con Microsoft Entra application proxy. En Entra ID la administración se delega con roles, no con OU. Ninguna fuente habla de una traducción de LDAP a SAML.',
      },
    },
    { t: 'h', text: 'Identidad híbrida: copiar las cuentas y decidir dónde se comprueba la contraseña' },
    {
      t: 'p',
      md: 'Una organización con AD DS que empieza a usar Entra ID no crea las cuentas dos veces: las **sincroniza**. Ahí hay dos decisiones separadas que conviene no mezclar. La primera es **con qué herramienta** se copian usuarios y grupos de AD a Entra: **Microsoft Entra Connect Sync** o **Microsoft Entra Cloud Sync**. La segunda es **dónde se comprueba la contraseña** cuando alguien inicia sesión en la nube: en la propia nube (PHS), en el AD local a través de agentes (PTA) o en un sistema federado (AD FS). Antes de nada, un dato de fecha: **Azure AD Connect V1 se retiró el 31-8-2022**; lo actual es Microsoft Entra Connect V2.',
    },
    {
      t: 'table',
      headers: ['Valor del fabricante: Microsoft', 'Connect Sync', 'Cloud Sync'],
      rows: [
        ['**Dónde corre**', 'Un servidor local con su propia base de datos SQL', 'El Microsoft Entra provisioning agent: ligero, solo conexiones salientes, se actualiza solo; la configuración vive en la nube'],
        ['**Cada cuánto**', 'Ciclo por defecto cada **30 minutos** (`CustomizedSyncCycleInterval` lo cambia); al menos un ciclo cada **7 días**', 'El servicio de aprovisionamiento sincroniza **cada dos minutos** y usa **SCIM**'],
        ['**Reserva**', 'Un segundo servidor en **modo provisional** (*staging mode*): importa y sincroniza, pero no exporta ni sincroniza contraseñas', '**Varios agentes activos** a la vez'],
        ['**Las dos**', 'Sincronización de hash de contraseñas (paridad completa), escritura de contraseñas de vuelta al directorio, filtrado por unidad organizativa e inicio de sesión único de conexión directa (Seamless SSO)', 'Lo mismo: según la guía de decisión de Microsoft, las cuatro funciones están en las dos herramientas'],
        ['**Solo esta herramienta**', 'Configurar **PTA** y **AD FS**, reglas de sincronización avanzadas, escritura diferida de dispositivos hacia AD (*device writeback*)', 'Bosques desconectados, aprovisionamiento de grupos hacia AD, aprovisionamiento a demanda'],
        ['**Límites citados**', 'Sin límite de objetos por dominio; grupos de hasta **250.000** miembros', '**150.000** objetos por dominio y grupos de **50.000** miembros'],
      ],
    },
    { t: 'h', text: 'Dónde se comprueba la contraseña (PHS, PTA, federación) y el inicio de sesión único' },
    {
      t: 'p',
      md: 'Con la **sincronización de hash de contraseñas** (PHS, *password hash synchronization*), Entra ID comprueba la contraseña él mismo. Según Microsoft, el proceso se ejecuta **cada 2 minutos**, más a menudo que la sincronización del resto de atributos. El agente pide a AD el hash **MD4** de la contraseña (`unicodePwd`), le añade una **sal de 10 bytes** por usuario y lo pasa por **PBKDF2 con 1.000 iteraciones de HMAC-SHA256**. A Entra ID viaja **el hash del hash**, nunca el MD4 original, así que lo que hay en la nube no sirve para un *pass-the-hash* contra el dominio local (lección `op5m3`). Microsoft lo dice sin rodeos: «We recommend using PHS for cloud authentication». Añade dos razones: el informe de credenciales filtradas de ID Protection necesita PHS sea cual sea el método elegido, y PHS sirve de respaldo si se configuró **antes** de un fallo del otro método.',
    },
    {
      t: 'p',
      md: 'Con la **autenticación de paso a través** (PTA, *pass-through authentication*), la contraseña se comprueba contra el AD local. Lo hacen unos **agentes** ligeros instalados en servidores de la organización, que solo abren conexiones **salientes** (puerto **443**). Microsoft pide **al menos 3 agentes** en producción, admite hasta **40** por inquilino y pide tratar sus servidores como sistemas **Tier 0**, endurecidos como un controlador. Con la **federación**, Entra ID delega la autenticación en un sistema externo de confianza, típicamente **AD FS**. Sobre AD FS, Microsoft «recomienda encarecidamente» (*highly recommends*) migrar a Entra ID en lugar de actualizarlo, y publica guías para pasar de federación a PHS o PTA con un **despliegue por fases** (*staged rollout*, por grupos piloto); en lo leído **no hay fecha de retirada**.',
    },
    {
      t: 'table',
      headers: ['Método (valor del fabricante: Microsoft)', 'Quién comprueba la contraseña', 'Qué hay que tener en local', 'Cifras y matices'],
      rows: [
        ['**PHS**', 'Entra ID, contra el hash del hash', 'El servidor o agente de sincronización', 'Cada 2 min; sal de 10 bytes; PBKDF2 con 1.000 iteraciones de HMAC-SHA256; es la recomendación de Microsoft'],
        ['**PTA**', 'El AD local, a través de los agentes', 'Agentes con salida por 443', 'Mínimo 3 en producción, máximo 40 por inquilino; servidores Tier 0; solo se configura con Connect Sync'],
        ['**Federación (AD FS)**', 'El sistema federado', 'La granja de AD FS', 'Microsoft recomienda encarecidamente migrar; sin fecha de retirada en lo leído'],
      ],
    },
    {
      t: 'p',
      md: 'Queda el inicio de sesión sin volver a escribir la contraseña. El **inicio de sesión único de conexión directa** (*Microsoft Entra seamless single sign-on*, Seamless SSO) inicia la sesión automáticamente en equipos **unidos al dominio** dentro de la red corporativa; funciona con **PHS o PTA**, **no** con AD FS. Para Windows 10 y Windows Server 2016 o posteriores, Microsoft recomienda en su lugar el SSO mediante el **PRT** (*Primary Refresh Token*), un artefacto que se emite a los agentes de tokens de Microsoft en el dispositivo, con claves ligadas al TPM (módulo de plataforma segura) si lo hay, **válido 90 días** y renovado **cada 4 horas** mientras se usa el equipo. El inicio de sesión único de conexión directa sigue documentado y **sin anuncio de retirada**.',
    },
    {
      t: 'callout',
      kind: 'warn',
      title: 'Tres detalles de Microsoft que se mezclan',
      md: '**Caducidad.** La página de directivas de contraseña de Entra da 90 días de caducidad por defecto para las cuentas creadas en la nube; pero un usuario sincronizado con PHS queda en la nube como «Never Expire» salvo que se active `CloudPasswordPolicyForPasswordSyncedUsersEnabled`. Son dos casos distintos. **Bloqueo.** El bloqueo inteligente (*smart lockout*) de Entra bloquea por defecto tras **10** intentos fallidos en Azure público y el primer bloqueo dura **un minuto**. Se puede integrar con PHS o con PTA, pero la regla de ajuste es **solo de la autenticación de paso a través (PTA)**, donde la contraseña se comprueba en el AD: el umbral de Entra tiene que ser **menor** que el de AD DS (el de AD DS, al menos dos o tres veces mayor) y la duración del bloqueo de Entra, **más larga** que la del AD. Con PHS la contraseña se comprueba en la nube y los fallos no llegan al dominio, así que esa regla no se aplica. **Qué decide cada método.** Microsoft dice que aplicar en cada inicio de sesión las directivas de AD a nivel de usuario (cuenta deshabilitada, bloqueada o fuera de horario) exige componentes locales; que eso apunte a PTA o a la federación es una deducción, no una frase de la fuente.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Supuesto: el umbral de bloqueo del Consorcio y el de la nube',
      md: 'La directiva del dominio del Consorcio bloquea una cuenta tras **10** intentos fallidos durante 15 minutos (dato del Consorcio, no el valor por defecto de Microsoft). Con PHS, que es lo que diseña el supuesto `op5s1`, la regla de Microsoft no entra en juego: los intentos fallidos en la nube no llegan al dominio. Si un día se eligiera **PTA**, el valor por defecto del bloqueo inteligente (también 10) **no** la cumpliría: el umbral de Entra tiene que quedar por debajo del de AD DS, que debe ser al menos dos o tres veces mayor, así que con 10 en el dominio habría que bajarlo a 5 o menos (o subir el del dominio). Y tampoco cuadraría la duración: el primer bloqueo de Entra dura 60 segundos y el del dominio, 15 minutos, cuando Microsoft pide que el de Entra sea más largo.',
    },
    {
      t: 'check',
      q: {
        q: 'Con la sincronización de hash de contraseñas (PHS), según la documentación de Microsoft, ¿qué llega a Entra ID?',
        choices: [
          'El hash MD4 de `unicodePwd` tal cual, sin transformar, protegido solo por el cifrado TLS del canal',
          'La contraseña en claro, que Entra ID vuelve a cifrar con su propia clave al recibirla',
          'El MD4 con una sal de 10 bytes por usuario, pasado por PBKDF2 (1.000 iteraciones de HMAC-SHA256)',
          'Nada: con PHS la contraseña se sigue comprobando en el AD local a través de un agente',
        ],
        answer: 2,
        explain:
          'Microsoft documenta que el agente pide el MD4, lo amplía, le añade una sal de 10 bytes y lo pasa por PBKDF2 con 1.000 iteraciones de HMAC-SHA256; a Entra ID viaja ese resultado, nunca el MD4 original. Comprobar la contraseña en el AD local es lo que hace PTA, no PHS.',
      },
    },
    { t: 'h', text: 'SAML 2.0: una aserción firmada que viaja por el navegador' },
    {
      t: 'p',
      md: '**SAML** (*Security Assertion Markup Language*) **2.0** es una norma de **OASIS** formada por varios documentos, todos **OASIS Standard de 15 de marzo de 2005**: Core (aserciones y protocolos), Bindings, Profiles y Metadata. La última fe de erratas aprobada es la **Errata 05**, de 1 de mayo de 2012, y la norma está aprobada también como **UIT-T X.1141**. Reparte dos papeles: el **proveedor de identidad** (IdP, *identity provider*), que autentica a la persona y afirma cosas de ella, y el **proveedor de servicio** (SP en la terminología de SAML, *service provider*), la aplicación que se fía de esa afirmación. La afirmación es la **aserción** (`<Assertion>`): un documento XML firmado. Este es su esqueleto con los elementos de Core:',
    },
    {
      t: 'code',
      lang: 'xml',
      title: 'Aserción SAML 2.0 esquemática (Core §2.3.3; sin espacios de nombres; emisor, audiencia y horas de ejemplo)',
      text: [
        '<Assertion Version="2.0" ID="_a1b2c3d4" IssueInstant="2026-11-29T08:00:00Z">',
        '  <Issuer>https://idp.example.net</Issuer>         <!-- obligatorio: la autoridad que afirma -->',
        '  <ds:Signature>...</ds:Signature>                  <!-- opcional en Core; si está, el SP la verifica -->',
        '  <Subject>',
        '    <!-- identificador del sujeto -->',
        '    <SubjectConfirmation Method="urn:oasis:names:tc:SAML:2.0:cm:bearer"/>',
        '  </Subject>',
        '  <Conditions NotBefore="2026-11-29T08:00:00Z" NotOnOrAfter="2026-11-29T08:05:00Z">',
        '    <AudienceRestriction>',
        '      <Audience>https://app.example.com</Audience>  <!-- solo vale para este receptor -->',
        '    </AudienceRestriction>',
        '    <OneTimeUse/>                                   <!-- usar ahora y no guardar -->',
        '  </Conditions>',
        '  <AuthnStatement AuthnInstant="2026-11-29T07:59:58Z">',
        '    <AuthnContext>...</AuthnContext>                 <!-- cómo se autenticó -->',
        '  </AuthnStatement>',
        '  <AttributeStatement>',
        '    <Attribute>...</Attribute>                       <!-- uno o más atributos -->',
        '  </AttributeStatement>',
        '</Assertion>',
      ].join('\n'),
    },
    {
      t: 'p',
      md: 'Se lee así (Core §2.3.3 y siguientes). `Version`, `ID`, `IssueInstant` (en UTC) e `<Issuer>` son **obligatorios**. Las **condiciones** acotan la validez: `NotBefore` es el primer instante válido y `NotOnOrAfter` el instante en que **caduca**; `<AudienceRestriction>` hace que la aserción solo valga para quien figure en `<Audience>`, y `<OneTimeUse>` pide usarla en el momento sin guardarla. `<SubjectConfirmation>` dice cómo confirma el receptor que quien le habla es el sujeto; Profiles define tres métodos: `holder-of-key`, `sender-vouches` y `bearer` (el del navegador: quien la presenta, la usa). Hay tres **sentencias**: `<AuthnStatement>` (el sujeto se autenticó por cierto medio en cierto instante, `AuthnInstant`), `<AttributeStatement>` (tiene estos atributos) y `<AuthzDecisionStatement>` (decisión `Permit`, `Deny` o `Indeterminate` sobre un recurso), esta última **congelada** desde SAML 2.0: para decisiones de autorización, la norma remite a XACML (*eXtensible Access Control Markup Language*). Si la aserción va firmada, el receptor **debe** verificar la firma y no fiarse de ella si no es válida.',
    },
    {
      t: 'p',
      md: 'La norma define seis **enlaces** (*bindings*), que son las formas de transportar los mensajes: SAML SOAP, Reverse SOAP (PAOS), HTTP Redirect, HTTP POST, HTTP Artifact y SAML URI; HTTP Redirect usa además la codificación DEFLATE para la URL (Bindings §3.4.4.1). En el inicio de sesión web importan tres:',
    },
    {
      t: 'table',
      headers: ['Enlace (Bindings)', 'Qué viaja por el navegador', 'Datos que fija la norma'],
      rows: [
        ['**HTTP Redirect** (§3.4)', 'El mensaje dentro de la URL, comprimido con DEFLATE, en base64 y codificado para URL, en el parámetro `SAMLRequest` o `SAMLResponse`; la firma, en los parámetros `SigAlg` y `Signature`', 'La longitud de una URL está «unpredictably limited in practice»; `RelayState` no puede pasar de **80 bytes** y conviene protegerlo en integridad (§3.4.3)'],
        ['**HTTP POST** (§3.5)', 'El mensaje en base64, en un campo oculto de un formulario HTML que se envía solo', 'En el perfil de SSO, las aserciones que van por POST **deben** ir firmadas (Profiles §4.1.4.5)'],
        ['**HTTP Artifact** (§3.6)', 'Solo una referencia, `SAMLart`; el mensaje real se recoge por un canal directo con `<ArtifactResolve>`', 'Artefacto de tipo **0x0004**: `TypeCode`, `EndpointIndex`, `SourceID` de **20 bytes** y `MessageHandle`'],
      ],
    },
    {
      t: 'list',
      ordered: true,
      items: [
        'El navegador de la persona pide un recurso al SP (perfil Web Browser SSO, Profiles §4.1).',
        'El SP decide a qué IdP enviarla.',
        'El SP emite un `<AuthnRequest>` por HTTP Redirect, POST o Artifact.',
        'El IdP identifica a la persona (con contraseña, segundo factor o una sesión que ya tenía).',
        'El IdP emite una `<Response>` con la aserción, solo por **HTTP POST o HTTP Artifact**: por Redirect **no puede** (MUST NOT), porque no cabe en una URL. El método de confirmación es `bearer`.',
        'El SP valida firma, audiencia y condiciones y concede o deniega el acceso. Para evitar repeticiones, guarda los `ID` usados hasta su `NotOnOrAfter`.',
      ],
    },
    {
      t: 'callout',
      kind: 'warn',
      title: '«SP-initiated» e «IdP-initiated» no son términos de la norma',
      md: 'Los verás en la documentación de casi todos los productos, pero SAML 2.0 no los usa. El flujo que empieza en el SP es el de Profiles §4.1.2, el de la lista anterior. Lo que los productos llaman «iniciado por el IdP» es, en la norma, una **`<Response>` no solicitada** (*unsolicited*): el IdP **puede** (MAY) empezar el perfil enviando una respuesta sin `InResponseTo`, porque no responde a ningún `<AuthnRequest>` (Profiles §4.1.5).',
    },
    {
      t: 'p',
      md: 'Para que IdP y SP se fíen uno del otro sin configurar todo a mano, intercambian **metadatos** (Metadata §2.4): un `<EntityDescriptor>` con el papel de cada uno. El del IdP es `<IDPSSODescriptor>`, con `<SingleSignOnService>` (dónde recibe las peticiones) y `WantAuthnRequestsSigned` (si exige peticiones firmadas; por defecto, false). El del SP es `<SPSSODescriptor>`, con `AuthnRequestsSigned` y `WantAssertionsSigned`. Las claves públicas viajan en `<KeyDescriptor use="signing">` o `use="encryption"`; por eso, si el IdP cambia su clave de firma, el SP necesita los metadatos nuevos: sin ellos no podrá verificar la firma y, como manda Core, no debe fiarse de la aserción.',
    },
    {
      t: 'check',
      q: {
        q: 'Un SP recibe por HTTP POST una `<Response>` del perfil Web Browser SSO cuya aserción no va firmada. ¿Qué dice SAML 2.0?',
        choices: [
          'Es válida: la firma es opcional en Core, así que también lo es en este perfil',
          'Es válida si llega por TLS, porque TLS sustituye a la firma',
          'Es válida si `NotOnOrAfter` todavía no ha pasado',
          'No es aceptable: con HTTP POST, el perfil exige que las aserciones vayan firmadas',
        ],
        answer: 3,
        explain:
          'Profiles §4.1.4.5: con el enlace HTTP POST, las aserciones del SSO deben ir firmadas. Es verdad que en Core la firma de la aserción es opcional; precisamente por eso lo exige el perfil. Ni TLS ni las condiciones de tiempo sustituyen esa firma.',
      },
    },
    { t: 'h', text: 'OAuth 2.0: autorizar sin entregar la contraseña' },
    {
      t: 'p',
      md: 'SAML resuelve el inicio de sesión en aplicaciones web. **OAuth 2.0** resuelve otra cosa: que una aplicación actúe en nombre de alguien **sin conocer su contraseña**. Es la **RFC 6749** (octubre de 2012), actualizada por la 8252, la 8996 y la **9700**; el uso de tokens portadores es la **RFC 6750**, y PKCE, la **RFC 7636**. Define cuatro papeles: el **propietario del recurso** (*resource owner*, normalmente la persona), el **servidor de recursos** (*resource server*, que guarda los datos y acepta tokens), el **cliente** (la aplicación que pide acceso) y el **servidor de autorización** (*authorization server*, que autentica al propietario, obtiene su consentimiento y emite los tokens). Los clientes son **confidenciales** si pueden guardar un secreto (una aplicación de servidor) o **públicos** si no (una aplicación nativa o de navegador). Y hay cuatro concesiones (*grants*): código de autorización, implícita, credenciales de contraseña del propietario y credenciales de cliente; esta última, para un cliente que actúa en su propio nombre y que tiene que ser confidencial.',
    },
    {
      t: 'p',
      md: 'Lo que se obtiene son **tokens**. El **token de acceso** es una cadena, normalmente opaca para el cliente, con un ámbito (`scope`, una lista de cadenas separadas por espacios) y una duración; puede ser una referencia o llevar dentro la información firmada. El **token de refresco**, opcional, sirve para pedir tokens de acceso nuevos y **solo se presenta al servidor de autorización, nunca al servidor de recursos** (6749 §1.5). Casi todos los tokens de acceso son **portadores** (*bearer*): quien lo tiene, lo usa, sin demostrar que posee ninguna clave (6750 §1.2). Por eso la RFC 6750 pide enviarlos en la cabecera `Authorization: Bearer <token>`, no en la URL (queda en los registros), usar siempre TLS y emitirlos **de vida corta, «one hour or less»**; si fallan, el servidor de recursos responde `invalid_request` (**400**), `invalid_token` (**401**) o `insufficient_scope` (**403**).',
    },
    { t: 'h', text: 'El código de autorización con PKCE, paso a paso' },
    {
      t: 'p',
      md: 'El flujo de **código de autorización** es el recomendado porque las credenciales del propietario nunca llegan al cliente y el token no pasa por el navegador (6749 §1.3.1). Su punto débil es el código, que sí pasa por el navegador: quien lo intercepte podría canjearlo. **PKCE** (*Proof Key for Code Exchange*, RFC 7636) lo cierra con un secreto de un solo uso que solo conoce el cliente:',
    },
    {
      t: 'table',
      headers: ['Paso', 'Quién y hacia dónde', 'Qué viaja o qué se hace', 'Regla y fuente'],
      rows: [
        ['1', 'El cliente, para sí', 'Genera un `code_verifier` aleatorio y calcula `code_challenge = BASE64URL-ENCODE(SHA256(ASCII(code_verifier)))`', 'De **43 a 128** caracteres `[A-Z] [a-z] [0-9] - . _ ~` (RFC 7636 §4.1 y §4.2)'],
        ['2', 'Cliente → navegador → punto de autorización', '`response_type=code`, `client_id`, la URI de redirección (`redirect_uri`), `scope`, `state`, `code_challenge` y `code_challenge_method=S256`', 'El punto de autorización va con TLS (6749 §3.1); `state` es RECOMMENDED (§4.1); si el cliente puede usar S256, debe usarlo (7636 §4.2)'],
        ['3', 'Servidor de autorización ↔ persona', 'Autentica al propietario del recurso (aquí entra el segundo factor) y le pide consentimiento; guarda el `code_challenge` junto al código', 'Las credenciales no las ve el cliente (6749 §1.3.1)'],
        ['4', 'Servidor de autorización → navegador → URI de redirección', '`code` y `state`', 'La URI se compara **por cadena exacta** (RFC 9700 §2.1); el código es de **un solo uso** y su vida máxima recomendada es de **10 minutos** (6749 §4.1)'],
        ['5', 'El cliente, para sí', 'Comprueba que `state` es el que envió', 'Protección frente a la falsificación de peticiones entre sitios (CSRF, *cross-site request forgery*): PKCE, `nonce` de OIDC o `state` de un solo uso (9700 §2.1)'],
        ['6', 'Cliente → punto de token, por canal directo', '`grant_type=authorization_code`, `code`, la URI de redirección y el `code_verifier` (más la autenticación del cliente, si es confidencial)', 'Quien robó el código no tiene el verificador y no puede canjearlo (7636 §1.1)'],
        ['7', 'Servidor de autorización → cliente', 'Recalcula S256 sobre el verificador, lo compara con el desafío guardado y entrega el token de acceso (y, si procede, el de refresco; con `scope` `openid`, también el ID Token)', 'Si un código se reutiliza, debe denegar (MUST) y debería revocar los tokens emitidos con él (6749 §4.1)'],
        ['8', 'Cliente → servidor de recursos', '`Authorization: Bearer <token>`', 'Tokens de vida corta (6750 §5.3); el servidor de recursos debe rechazar los que no son para él (9700 §2.3)'],
      ],
    },
    {
      t: 'callout',
      kind: 'tip',
      title: 'El valor por defecto de PKCE es el malo',
      md: 'En la RFC 7636 §4.3, `code_challenge_method` es opcional y, si falta, **vale `plain`**: el desafío es el propio verificador, que entonces viaja por el navegador. Envía siempre `S256`. La RFC 9700 lo remata: hay que usar métodos que no expongan el verificador, y «Currently, S256 is the only such method». Además, el servidor de autorización debe soportar PKCE, debe impedir que un atacante lo degrade y debe permitir saber si lo soporta (se recomienda `code_challenge_methods_supported` en sus metadatos, RFC 8414).',
    },
    {
      t: 'p',
      md: 'La **RFC 9700**, *Best Current Practice for OAuth 2.0 Security*, es de enero de 2025, tiene el rango de **BCP 240** (*Best Current Practice*, mejor práctica actual) y **actualiza** las RFC 6749, 6750 y 6819. Recoge lo aprendido en doce años de ataques, y su fuerza normativa cambia de una regla a otra, así que hay que citarla con la palabra exacta:',
    },
    {
      t: 'table',
      headers: ['Regla (RFC 9700 §2)', 'Fuerza'],
      rows: [
        ['URI de redirección comparadas por cadena exacta; nada de redirectores abiertos', 'MUST / MUST NOT'],
        ['PKCE en clientes **públicos**', 'MUST'],
        ['PKCE en clientes confidenciales (o `nonce` de OIDC, con precauciones)', 'RECOMMENDED'],
        ['Concesión **implícita** (`response_type=token`) y cualquier otra que entregue tokens en la respuesta de autorización', '**SHOULD NOT**'],
        ['Concesión de **contraseña** del propietario: expone las credenciales y no encaja con MFA ni WebAuthn', '**MUST NOT**'],
        ['Tokens de acceso ligados al remitente (*sender-constrained*: solo los puede usar el cliente que demuestra poseer una clave): TLS mutuo, mTLS (RFC 8705), o DPoP, *Demonstrating Proof of Possession* (RFC 9449)', 'SHOULD'],
        ['Tokens de refresco de clientes públicos: ligados al remitente **o** con rotación', 'MUST'],
        ['Privilegio mínimo y audiencia restringida en los tokens; el servidor de recursos rechaza los que no son para él', 'SHOULD / MUST'],
      ],
    },
    {
      t: 'callout',
      kind: 'warn',
      title: 'OAuth 2.1 todavía no existe como RFC',
      md: '*The OAuth 2.1 Authorization Framework* es el borrador `draft-ietf-oauth-v2-1`, en su revisión **-17** (31-10-2026). En el Datatracker de la IETF figura como «WG Document» e «I-D Exists», y caduca el 4-5-2027. **Un borrador no es norma.** Lo vigente es la RFC 6749 corregida por la RFC 9700. Por eso, si alguien dice «OAuth 2.1 prohíbe la implícita», lo exacto es: la RFC 9700 dice que los clientes **no deberían** usarla (SHOULD NOT), y la de contraseña **no debe** usarse (MUST NOT).',
    },
    {
      t: 'p',
      md: 'Una concesión más merece una línea: la de **dispositivo** (RFC 8628), para equipos sin navegador o con entrada limitada, como un televisor de una sala de reuniones. La persona autoriza desde **otro dispositivo** mientras el equipo pregunta periódicamente al servidor de autorización; si no se indica intervalo, el cliente debe esperar **5 segundos** entre consultas, y cada `slow_down` le suma otros 5.',
    },
    {
      t: 'check',
      q: {
        q: 'Supuesto: una empresa ofrece al Consorcio una aplicación móvil (cliente público) que pide usuario y contraseña en su propia pantalla y los manda al servidor de autorización con `grant_type=password`. ¿Qué dice la RFC 9700?',
        choices: [
          'Que no debe usarse (MUST NOT); un cliente público debe usar el código de autorización con PKCE (MUST) y S256',
          'Que está permitida si la aplicación es de confianza, porque así lo dice la RFC 6749 y la 9700 no la cambia en nada',
          'Que solo está desaconsejada (SHOULD NOT), igual que la implícita',
          'Que es correcta si la aplicación usa OAuth 2.1, que la vuelve a permitir para clientes públicos',
        ],
        answer: 0,
        explain:
          'La RFC 9700 §2.4 dice que la concesión de contraseña «MUST NOT be used», y §2.1.1 hace obligatorio PKCE en los clientes públicos, con S256 como único método que no expone el verificador. La RFC 6749 la admitía con mucha confianza, pero la 9700 la actualiza. SHOULD NOT es el trato de la implícita. Y OAuth 2.1 es un borrador, no una RFC.',
      },
    },
    { t: 'h', text: 'OpenID Connect: la identidad encima de OAuth' },
    {
      t: 'p',
      md: 'OAuth autoriza, pero no dice **quién** es la persona: un token de acceso es para el servidor de recursos, no para el cliente. **OpenID Connect** (OIDC) añade esa pieza: es, en palabras de su especificación, una «simple identity layer on top of the OAuth 2.0 protocol». La versión vigente es *OpenID Connect Core 1.0 incorporating errata set 2*, **final** desde el **15-12-2023** (OpenID Foundation), y desde 2024 es también la norma **ISO/IEC 26131:2024**, anunciada el 1-10-2024 junto con el resto de la serie **26131–26139** (Discovery, registro dinámico de clientes, cierres de sesión, etc.). En OIDC el cliente se llama **parte que confía** (RP, *Relying Party*). Lo que hace OIDC es pedir `openid` en el `scope` (obligatorio: sin él el comportamiento queda «entirely unspecified») y recibir, además del token de acceso, un **ID Token**.',
    },
    {
      t: 'p',
      md: 'El ID Token es un **JWT** (*JSON Web Token*, RFC 7519): una forma compacta y segura para URL de transportar *claims* (afirmaciones), con sus partes en base64url separadas por puntos. En OIDC tiene que ir **firmado con JWS** (*JSON Web Signature*) y, si se quiere, también cifrado con JWE (*JSON Web Encryption*). Sus *claims* obligatorios son `iss` (el emisor, una URL `https` sin consulta ni fragmento), `sub` (el sujeto: único dentro del emisor, **nunca reasignado** y de **255** caracteres ASCII como mucho), `aud` (debe contener el `client_id` del RP), `exp` e `iat`. Si la petición llevaba `nonce`, el ID Token tiene que incluirlo y el RP tiene que comprobarlo: liga la respuesta a su sesión y evita repeticiones. La configuración del proveedor se publica en `/.well-known/openid-configuration` (OIDC Discovery), y los datos del usuario se piden al punto **UserInfo** con el token de acceso.',
    },
    {
      t: 'code',
      lang: 'json',
      title: 'Carga útil de un ID Token (ejemplo genérico; emisor, cliente y valores inventados)',
      text: [
        '{',
        '  "iss": "https://idp.example.net",',
        '  "sub": "7f3c9a2e-0d41",',
        '  "aud": "cliente-expedientes",',
        '  "exp": 1796036400,',
        '  "iat": 1796032800,',
        '  "nonce": "x7Kq2vLm9Rt",',
        '  "email": "ana.ruiz@arcedo.example"',
        '}',
      ].join('\n'),
    },
    {
      t: 'table',
      headers: ['', 'ID Token (OIDC Core)', 'Token de acceso en JWT (RFC 9068)', 'Token de refresco (RFC 6749)'],
      rows: [
        ['**Para quién es**', 'Para el RP: `aud` contiene su `client_id`', 'Para el servidor de recursos: `aud` lo identifica', 'Solo para el servidor de autorización; nunca va al servidor de recursos'],
        ['**Formato**', 'JWT firmado con JWS', 'JWT firmado; prohibido `alg` = `none`; cabecera `typ` = `at+jwt`', 'Emitirlo es opcional (6749 §1.5)'],
        ['**Claims obligatorios**', '`iss`, `sub`, `aud`, `exp`, `iat`', '`iss`, `exp`, `aud`, `sub`, `client_id`, `iat`, `jti`', '—'],
        ['**Qué comprueba quien lo recibe**', 'Firma, `iss`, `aud`, `exp` y `nonce` si lo pidió', 'Que `typ` sea `at+jwt` y que `alg` no sea `none`; RS256 lo deben soportar todos', 'En clientes públicos, ligado al remitente o con rotación (RFC 9700 §2.2.2)'],
      ],
    },
    {
      t: 'callout',
      kind: 'warn',
      title: 'Un ID Token no abre puertas',
      md: 'El ID Token le cuenta al RP quién se ha autenticado; no autoriza nada ante un servidor de recursos. Para eso está el token de acceso. La RFC 9068 pide la cabecera `typ` `at+jwt` en los tokens de acceso en JWT precisamente para que no se confundan con los ID Token. En la RFC 7519 todos los *claims* registrados son opcionales; son los perfiles (OIDC Core, RFC 9068) los que los vuelven obligatorios.',
    },
    {
      t: 'check',
      q: {
        q: 'Una aplicación recibe un JWT con `typ` `at+jwt` y `aud` igual al identificador de otra API. ¿Qué debe hacer?',
        choices: [
          'Aceptarlo como ID Token, porque está firmado y lleva un `typ` válido',
          'Usarlo para saber quién es la persona y abrirle sesión',
          'Rechazarlo: es un token de acceso y su audiencia no es ella',
          'Aceptarlo si `alg` es `none`, porque así no hay que verificar firmas',
        ],
        answer: 2,
        explain:
          '`typ` `at+jwt` identifica un token de acceso según la RFC 9068, no un ID Token. La RFC 9700 §2.3 dice que el servidor de recursos debe rechazar los tokens que no son para él, y la RFC 7519 manda rechazar el JWT a quien no figure en `aud`. Y `alg` `none` está prohibido en los tokens de acceso (RFC 9068).',
      },
    },
    { t: 'h', text: 'SCIM 2.0: dar de alta y, sobre todo, dar de baja' },
    {
      t: 'p',
      md: 'Con SAML u OIDC la persona entra en una aplicación de la nube, pero la cuenta tiene que existir allí, y tiene que desaparecer cuando la persona se marcha. Eso es **aprovisionar**, y el estándar es **SCIM 2.0** (*System for Cross-domain Identity Management*): la RFC 7642 (conceptos, informativa), la **7643** (esquema) y la **7644** (protocolo), de septiembre de 2015. Ojo con el estado: la 7643 y la 7644 están **actualizadas por la RFC 9865** (paginación por cursor, octubre de 2025) **y la RFC 9967** (perfil SCIM para *Security Event Tokens*, mayo de 2026). En SCIM, el **cliente** gestiona los datos e inicia las peticiones, y el **proveedor de servicio** es la aplicación web que expone las identidades por HTTP. El recurso `User` exige `userName` (único e insensible a mayúsculas) y tiene, entre otros, `active` (el estado administrativo: true suele permitir el acceso), `externalId` (lo pone el cliente) e `id` (lo asigna el proveedor y el cliente no lo puede fijar). El recurso `Group` exige `displayName` y lista sus `members`. Microsoft usa SCIM para aprovisionar aplicaciones desde Entra ID, combinado con SAML u OIDC para el inicio de sesión, con un ciclo inicial y después ciclos incrementales (valor del fabricante: Microsoft; el intervalo depende de cada aplicación).',
    },
    {
      t: 'code',
      lang: 'http',
      title: 'El ciclo de vida de una cuenta en SCIM (RFC 7644 §3; persona de ejercicio, cuerpos omitidos)',
      text: [
        'POST   /Users                                        -> 201 Created   (409 Conflict si ya existe)',
        'GET    /Users?filter=userName eq "ana.ruiz@arcedo.example"',
        'PATCH  /Users/{id}   PatchOp, "op": "replace" sobre active -> false   (la baja administrativa)',
        'DELETE /Users/{id}                                   -> 204 No Content',
      ].join('\n'),
    },
    {
      t: 'p',
      md: 'Los métodos son los de HTTP (RFC 7644 §3.2): **GET** lee, **POST** crea (o busca con `/.search`), **PUT** reemplaza y nunca crea, **PATCH** cambia una parte y **DELETE** borra. PATCH es **opcional** en el servidor; cuando existe, su cuerpo declara el esquema `urn:ietf:params:scim:api:messages:2.0:PatchOp` y una lista `Operations` con `add`, `remove` o `replace`. Los filtros usan `eq`, `ne`, `co`, `sw`, `ew`, `pr`, `gt`, `ge`, `lt` y `le`, con `and`, `or` y `not`. La contraseña, si se envía, **nunca se devuelve**. Lo importante para una organización es el último renglón del ciclo: si la baja en el directorio no llega a cada aplicación, la persona que se fue sigue teniendo cuenta allí. Es exactamente el adversario de este bloque, **la cuenta que nadie dio de baja**.',
    },
    {
      t: 'check',
      q: {
        q: 'Un cliente SCIM intenta crear con `POST /Users` a una persona cuyo `userName` ya existe en la aplicación. ¿Qué respuesta prevé la RFC 7644?',
        choices: [
          '201 (Created), y la aplicación sobrescribe la cuenta existente',
          '409 (Conflict)',
          '204 (No Content)',
          '403 (`insufficient_scope`)',
        ],
        answer: 1,
        explain:
          'La RFC 7644 §3.3 prevé 201 cuando el alta sale bien y 409 cuando el recurso ya existe. El 204 es la respuesta a un borrado correcto (§3.6), y `insufficient_scope` con 403 es un error de los tokens portadores de la RFC 6750, no de SCIM.',
      },
    },
    { t: 'h', text: 'Y en las administraciones: Cl@ve' },
    {
      t: 'p',
      md: 'Entre administraciones y ciudadanía también hay una plataforma común de identificación. La lección `op6m7` la presenta así: **Cl@ve** es el «sistema de identificación, autenticación y firma electrónica común para todo el Sector Público Administrativo Estatal», aprobado en 2014 y basado en **claves concertadas** con registro previo como usuario; se cita como ejemplo de clave concertada de la Administración General del Estado (AGE). Ni esa lección ni las fuentes de este bloque describen con qué protocolo se integra un servicio con Cl@ve ni sus modalidades actuales, así que aquí no se afirma: la idea que se lleva de esta lección es la general, un proveedor de identidad común en el que confían muchos servicios.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Lo que se confunde a menudo',
      md: '**Entra ID no es AD en la nube**: sin OU, directiva de grupo, LDAP ni Kerberos (deducción de Microsoft Learn); eso lo da Entra Domain Services, un servicio aparte. **Ciclos (valor del fabricante: Microsoft)**: PHS cada **2 min**, Cloud Sync cada **dos minutos**, Connect Sync cada **30 min**; PTA con **3** agentes como mínimo y **40** como máximo; AD FS: migrar, «recomienda encarecidamente», **sin fecha**; inicio de sesión único de conexión directa, sin retirada anunciada. **SAML**: la `<Response>` del SSO va por POST o Artifact, **nunca** por Redirect; con POST, aserción firmada; `RelayState` ≤ **80 bytes**; «IdP-initiated» = `<Response>` no solicitada. **OAuth**: RFC 9700 = **BCP 240**; implícita **SHOULD NOT**, contraseña **MUST NOT**, PKCE **MUST** en clientes públicos; código de un solo uso y **10 min** recomendados; `code_verifier` de **43 a 128** caracteres; sin método, PKCE vale `plain`. **OAuth 2.1** es un **borrador** (-17). **OIDC** = ISO/IEC 26131:2024; `scope` `openid`; `sub` ≤ **255**. **SCIM**: 7643 y 7644 actualizadas por la 9865 y la 9967; **201** alta, **409** conflicto, **204** borrado.',
    },
  ],
  quiz: [
    {
      choiceExplanations: [
        "El directorio de identidades en la nube puede ser el origen de las cuentas. Por sí solo no proporciona la unión tradicional y los servicios LDAP que se piden.",
        "Domain Services ofrece un dominio administrado con los servicios clásicos de directorio. La pista es que la entidad no mantiene los controladores.",
        "Connect Sync transmite información entre directorios. Copiar identidades no crea un dominio administrado para las aplicaciones.",
        "Cloud Sync también se ocupa de sincronización. Que su administración esté en la nube no lo convierte en un servicio de dominio.",
      ],
      id: 'op5m4q1',
      domain: 'Identidad corporativa',
      prompt:
        'Según la documentación de Microsoft, ¿qué servicio ofrece unión a dominio, directiva de grupo, LDAP y autenticación Kerberos/NTLM sin tener que desplegar ni parchear controladores de dominio?',
      choices: [
        'Microsoft Entra ID, en cualquier inquilino',
        'Microsoft Entra Domain Services',
        'Microsoft Entra Connect Sync',
        'Microsoft Entra Cloud Sync',
      ],
      answer: 1,
      explain:
        'Microsoft Learn describe Entra Domain Services como un dominio administrado con unión a dominio, directiva de grupo, LDAP y Kerberos/NTLM, pensado como capacidad transitoria para aplicaciones heredadas. Entra ID delega con roles y gestiona equipos con Intune; Connect Sync y Cloud Sync solo sincronizan objetos entre AD y Entra ID. Valor del fabricante: Microsoft.',
    },
    {
      id: 'op5m4q2',
      domain: 'Identidad corporativa',
      prompt:
        'Supuesto: el Consorcio sincroniza su directorio con un inquilino de Entra ID usando PHS. Una persona cambia su contraseña en el dominio. Según Microsoft, ¿cada cuánto se ejecuta la sincronización de hash de contraseñas?',
      choices: [
        'Cada 30 minutos, junto con el ciclo general de Connect Sync',
        'Una vez al día',
        'Cada 2 minutos, más a menudo que el resto de atributos',
        'Solo cuando un administrador lanza un ciclo manual',
      ],
      answer: 2,
      choiceExplanations: [
        'Media hora es el intervalo predeterminado del programador general de objetos y atributos. El caso pregunta por un proceso que se ejecuta con mayor frecuencia.',
        'Una ventana diaria puede resultar familiar en tareas administrativas por lotes. La sincronización de contraseñas está diseñada para reflejar cambios durante la jornada.',
        'El agente comprueba los cambios cada dos minutos. Una modificación justo antes de una comprobación puede esperar menos que otra hecha justo después.',
        'Un administrador puede iniciar una sincronización de directorio fuera del horario ordinario. La operación habitual de PHS ya es periódica.',
      ],
      explain:
        'En Microsoft Entra Connect Sync hay dos ritmos que conviene distinguir. La sincronización de hash de contraseñas tiene su propio ciclo de dos minutos. El intervalo describe la frecuencia del proceso y no garantiza que todo cambio sea visible al cabo de exactamente dos minutos.',
    },
    {
      id: 'op5m4q3',
      domain: 'Identidad corporativa',
      prompt:
        'Un diseño de identidad híbrida propone un único agente de autenticación de paso a través (PTA) para producción. ¿Qué dice Microsoft?',
      choices: [
        'Que recomienda al menos 3 agentes en producción y proteger sus servidores como Tier 0, con un límite de 40 agentes por inquilino',
        'Que basta uno, porque si falla Entra ID pasa solo a PHS aunque no se hubiera configurado antes',
        'Que los agentes necesitan el puerto 443 abierto en entrada desde Internet para recibir las validaciones',
        'Que PTA se configura con Cloud Sync y no admite más de un agente activo',
      ],
      answer: 0,
      choiceExplanations: [
        'El mínimo de tres es una recomendación de diseño para producción. Un agente puede funcionar, pero su parada dejaría al sistema sin otro agente que atienda las solicitudes.',
        'Contar con otra modalidad de autenticación exige planificación previa. Una interrupción del único agente no configura ni activa automáticamente PHS.',
        'El agente inicia la comunicación hacia el servicio en la nube. El uso de HTTPS no implica que deba publicarse un servicio de entrada desde Internet.',
        'La guía de PTA contempla varios agentes de autenticación en el mismo inquilino. La existencia de otros productos de sincronización no limita el diseño a una instancia activa.',
      ],
      explain:
        'Clasifica cada cifra antes de memorizarla. La guía de Microsoft recomienda un mínimo de tres agentes en producción por disponibilidad. Cuarenta es el límite por inquilino. Tier 0 expresa la importancia de proteger los servidores que realizan esta tarea.',
    },
    {
      id: 'op5m4q4',
      domain: 'Identidad corporativa',
      prompt:
        'En el perfil Web Browser SSO de SAML 2.0, ¿por qué enlace (binding) puede el IdP enviar la `<Response>` con la aserción?',
      choices: [
        'Solo por HTTP Redirect, que es el más sencillo y el que usa también la petición',
        'Por cualquiera de los seis enlaces de la norma, a elección del IdP',
        'Solo por SAML SOAP, porque la respuesta no debe pasar por el navegador de la persona',
        'Por HTTP POST o HTTP Artifact. El perfil excluye HTTP Redirect por las limitaciones de tamaño de la URL',
      ],
      answer: 3,
      choiceExplanations: [
        'El proveedor de servicios puede enviar su petición mediante Redirect. El proveedor de identidad debe aplicar las reglas del mensaje de respuesta, que son distintas.',
        'SAML define varios mecanismos de transporte para perfiles y mensajes diferentes. Hay que consultar el subconjunto permitido por el perfil concreto.',
        'SOAP puede intervenir al resolver un artefacto entre servidores. Es una fase posterior y no la única forma de entregar la respuesta en el perfil web.',
        'Con POST el navegador transporta la respuesta. Con Artifact transporta una referencia y el proveedor de servicios recupera después el mensaje correspondiente.',
      ],
      explain:
        'Separa el viaje de la petición del viaje de la respuesta en Web Browser SSO. El perfil permite Redirect para la petición, pero exige otra vía para la respuesta con aserción. El tamaño potencial de la URL explica la restricción, que se aplica aunque un mensaje concreto sea breve.',
    },
    {
      id: 'op5m4q5',
      domain: 'Identidad corporativa',
      prompt:
        'La documentación de un producto ofrece «SSO iniciado por el IdP». ¿Cómo describe ese caso la norma SAML 2.0?',
      choices: [
        'Como «IdP-initiated SSO», un perfil propio que define Core aparte del Web Browser SSO',
        'Como una `<Response>` no solicitada, sin `InResponseTo`, que inicia el perfil',
        'Como un `<AuthnRequest>` firmado que el IdP se envía a sí mismo para arrancar el perfil',
        'Como un artefacto de tipo 0x0004 que el SP resuelve después contra el IdP',
      ],
      answer: 1,
      choiceExplanations: [
        'El nombre comercial describe quién empieza. La norma trata esta variante dentro del mismo perfil Web Browser SSO.',
        'Al faltar una petición previa del proveedor de servicios, la respuesta no solicitada debe omitir InResponseTo. Esa ausencia refleja el origen del intercambio.',
        'Una petición dirigida al propio proveedor de identidad inventaría un paso innecesario. La variante prevista comienza directamente con la respuesta.',
        'Un artefacto indica cómo se referencia el mensaje. Eso es independiente de quién puso en marcha el intercambio.',
      ],
      explain:
        'Entra en la aplicación desde el portal del proveedor de identidad. Si el proveedor de servicios no inició el intercambio con una petición, no existe un identificador de petición al que responder. El apartado 4.1.5 de los perfiles SAML llama a este caso respuesta no solicitada.',
    },
    {
      id: 'op5m4q6',
      domain: 'Identidad corporativa',
      prompt:
        'Según la RFC 9700 (BCP 240), ¿qué trato reciben la concesión implícita y la concesión de contraseña del propietario?',
      choices: [
        'Las dos están prohibidas (MUST NOT)',
        'Las dos están solo desaconsejadas (SHOULD NOT)',
        'La implícita, SHOULD NOT; la de contraseña, MUST NOT',
        'La implícita, MUST NOT; la de contraseña, permitida para aplicaciones propias',
      ],
      answer: 2,
      choiceExplanations: [
        'La norma desaconseja la concesión implícita con una condición de excepción. Convertir esa recomendación en una prohibición absoluta borra el matiz de la pregunta.',
        'La concesión de contraseña del propietario recibe un tratamiento más estricto. La aplicación tendría que recibir directamente la contraseña del usuario.',
        'La implícita recibe SHOULD NOT y la de contraseña MUST NOT. Para recordar la diferencia piensa en qué concesión obliga al usuario a entregar su contraseña a la aplicación.',
        'Que la aplicación sea de la propia organización no crea una excepción para la concesión de contraseña. El apartado 2.4 también contempla el riesgo en clientes legítimos.',
      ],
      explain:
        'Compara la fuerza normativa de los apartados 2.1.2 y 2.4 de la RFC 9700. SHOULD NOT expresa una recomendación fuerte en contra y requiere valorar las excepciones previstas. MUST NOT prohíbe el uso dentro de esa práctica recomendada.',
    },
    {
      id: 'op5m4q7',
      domain: 'Identidad corporativa',
      prompt:
        'Un cliente público envía `code_challenge` en la petición de autorización, pero omite `code_challenge_method`. ¿Qué ocurre según la RFC 7636 y qué debería hacer el cliente?',
      choices: [
        'El método por defecto es `plain` (el desafío es el propio verificador); el cliente debe enviar `S256`',
        'El servidor asume `S256`, que es el método obligatorio de implementar en el servidor',
        'El servidor debe rechazar la petición, porque el método es obligatorio desde la RFC 7636',
        'No pasa nada: el método solo importa en los clientes confidenciales, no en los públicos',
      ],
      answer: 0,
      choiceExplanations: [
        'El valor implícito sigue siendo plain. Para un cliente con capacidad de usar S256, la norma exige indicar esa elección y aplicarla.',
        'La obligación de admitir un método y el tratamiento de un parámetro ausente son reglas distintas. La compatibilidad del servidor con S256 no lo convierte en el valor predeterminado.',
        'El apartado 4.3 define el parámetro como opcional y da significado a su ausencia. Una política de servicio más estricta sería una condición adicional.',
        'La RFC plantea precisamente el caso de clientes públicos. Su clasificación no elimina la diferencia entre el método indicado y el predeterminado.',
      ],
      explain:
        'La RFC 7636 responde a dos preguntas distintas. Al omitir el método se interpreta plain. Un cliente capaz de usar S256 debe elegirlo expresamente. La decisión que corresponde al cliente no se deduce del valor predeterminado del campo.',
    },
    {
      id: 'op5m4q8',
      domain: 'Identidad corporativa',
      prompt:
        'Una parte que confía (RP) recibe un ID Token de OpenID Connect. ¿Qué es correcto según OpenID Connect Core 1.0?',
      choices: [
        'Puede ir sin firmar si viaja por TLS, porque el canal ya garantiza quién lo emite',
        'Su `aud` debe contener la URL del servidor de recursos al que va a llamar el RP',
        'El `scope` `openid` es opcional: basta con `profile` para recibir el ID Token',
        'Va firmado con JWS, lleva el `client_id` del RP en `aud` y, si hubo `nonce`, el RP lo comprueba',
      ],
      answer: 3,
      choiceExplanations: [
        'TLS protege el transporte. Por sí solo no autoriza a omitir la firma. La excepción limitada de OpenID Connect Core exige condiciones adicionales de registro y de flujo.',
        'El servidor de recursos interviene al usar un token de acceso. La audiencia del ID Token debe incluir el identificador de la aplicación cliente que confía en el proveedor.',
        'El ámbito openid identifica una petición de OpenID Connect. Profile solicita información adicional de perfil y no sustituye al ámbito que establece el protocolo.',
        'La regla general utiliza JWS. La audiencia incluye el identificador del cliente y el valor nonce, si se solicitó, debe coincidir con el enviado por ese cliente.',
      ],
      explain:
        'Identifica primero al destinatario. El ID Token informa al cliente sobre la autenticación del usuario. Revisa la firma según el perfil acordado, la audiencia del cliente y la correspondencia del nonce cuando se envió. El token de acceso cumple otra función.',
    },
  ],
};
