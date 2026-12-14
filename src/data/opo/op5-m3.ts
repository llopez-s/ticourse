import type { Module } from '../../lib/types';

// ---------------------------------------------------------------------------
// OP5M3 — Kerberos y la seguridad del dominio: RFC 4120 (servicio de autenticación,
// TGS y cliente/servidor, mensajes, TGT, autenticador, krbtgt, preautenticación,
// puerto 88, errores), cifrados (RFC 3962, 8009, 6649, 8429), PAC de Kerberos y
// directiva Kerberos de Windows, NTLM y su retirada, firma LDAP y enlace de canal,
// delegación, y defensas (modelo de acceso empresarial, estación privilegiada,
// Windows LAPS, Protected Users, gMSA/dMSA, krbtgt).
// Fuentes: docs/superpowers/sources/2026-11-29-op5-fuentes.md (§3, §4, §5, §18, §19)
// y 2026-11-29-op5-fuentes-microsoft.md (B.1–B.7, C.1–C.3, «Cambios recientes»).
// Escenario: canon docs/superpowers/canon/arcedo.md §7f y §7c.
// ---------------------------------------------------------------------------
export const OP5_M3: Module = {
  id: 'op5m3',
  sectionId: 'op5',
  title: 'Kerberos y la seguridad del dominio',
  minutes: 30,
  objectives: [
    'Seguir un inicio de sesión en el dominio mensaje a mensaje según la RFC 4120: `KRB_AS_REQ`/`KRB_AS_REP` (10/11) con el servicio de autenticación, `KRB_TGS_REQ`/`KRB_TGS_REP` (12/13) con el TGS y `KRB_AP_REQ`/`KRB_AP_REP` (14/15) con el servidor, sabiendo qué clave cifra cada pieza y para qué sirven el TGT, el autenticador, el SPN y la cuenta `krbtgt`',
    'Explicar la preautenticación (`PA-ENC-TIMESTAMP`, tipo de padata 2), leer los códigos de error más útiles (6, 24, 25, 32, 34, 52) y distinguir los valores recomendados de la RFC 4120 §8.2 de los valores por defecto de la directiva Kerberos de Windows (valor del fabricante: Microsoft)',
    'Situar el estado de los cifrados de Kerberos (AES de las RFC 3962 y 8009; DES, 3DES y RC4-HMAC desaconsejados por las RFC 6649 y 8429) y el calendario de NTLM: NTLMv1 retirado en Windows 11 24H2 y Windows Server 2025, todo NTLM en desuso y las fases anunciadas por Microsoft',
    'Diferenciar firma LDAP, TLS y enlace de canal, y lo que Windows Server 2025 activa por defecto en un despliegue nuevo',
    'Comparar la delegación sin restricciones, la restringida y la basada en recursos, y elegir defensas documentadas por Microsoft para el dominio del Consorcio: cuentas `adm-*` separadas y estación privilegiada, Windows LAPS, Protected Users, cuentas de servicio administradas y restablecimiento de `krbtgt`',
  ],
  blocks: [
    {
      t: 'p',
      md: 'Son las ocho y cuarto en la sede central del Consorcio Provincial de Arcedo. Ana Ruiz (`CN=Ana Ruiz,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example`, persona de ejercicio) enciende su puesto de la VLAN 10, escribe `ana.ruiz` y su contraseña, y al cabo de un minuto abre una carpeta compartida sin que nadie le vuelva a pedir nada. Por debajo, su puesto ha hablado con DC1 o DC2 (`10.20.72.11` y `10.20.72.12`, los controladores del dominio `ad.arcedo.example`) usando **Kerberos**, y su contraseña no ha cruzado la red ni una sola vez. Esta lección abre ese minuto mensaje a mensaje, con los números de la RFC 4120, y luego mira lo que hace falta para que el dominio aguante: qué cifrados quedan, qué pasa con NTLM, cómo proteger LDAP, la delegación y las defensas de las cuentas privilegiadas. El servidor de archivos de la carpeta es un **supuesto**: el canon no lo fija.',
    },
    {
      t: 'links',
      title: 'Antes de seguir',
      items: [
        { label: 'Security+: identidades, Kerberos en un párrafo y sus ataques (sp4m8)', href: '/learn/sp4m8' },
        { label: 'La hora como servicio de seguridad y el error 37 de Kerberos (lección op3m4)', href: '/learn/op3m4' },
        { label: 'Active Directory: dominio, controladores, cuentas y directivas (lección op5m2)', href: '/learn/op5m2' },
      ],
    },
    { t: 'h', text: 'Tres intercambios y un tercero de confianza' },
    {
      t: 'p',
      md: 'La RFC 4120 (julio de 2005, vigente y actualizada por trece RFC posteriores) define Kerberos versión 5 como un **tercero de confianza** que verifica la identidad de los **principales** (personas, equipos y servicios) en una red abierta, con criptografía de **clave compartida**, suponiendo que cualquiera puede leer, modificar e insertar paquetes (§1.1). Ese tercero es el **KDC** (*Key Distribution Center*, centro de distribución de claves), que tiene dos entradas: el **servicio de autenticación**, que entrega el primer ticket, y el **TGS** (*Ticket-Granting Service*, servicio de concesión de tickets), que entrega los demás. En Windows, el KDC se ejecuta en **cada controlador de dominio** y usa la base de datos de Active Directory (valor del fabricante: Microsoft). Escucha en el **puerto 88**: la RFC obliga al KDC a aceptar **UDP y TCP** (§7.2.1–2) y el registro de IANA asigna el 88 a `kerberos`. El cambio de contraseña va aparte, por el **464** (`kpasswd`).',
    },
    {
      t: 'p',
      md: 'Antes de nada, el puesto de Ana tiene que encontrar un KDC. La RFC prevé registros **SRV** `_kerberos._udp` y `_kerberos._tcp` del *realm* (el ámbito de administración de Kerberos), y si se publican deben estar los dos (§7.2.3). Active Directory publica además los suyos bajo `_msdcs`, como `_kerberos._tcp.dc._msdcs.ad.arcedo.example`, que DC1 y DC2 sirven como DNS interno (valor del fabricante: Microsoft; lo viste en la lección `op3m2`). A partir de ahí, la conversación tiene **tres intercambios** y **seis mensajes**, más uno de error.',
    },
    {
      t: 'table',
      headers: ['Mensaje (RFC 4120 §7.5.7)', 'Tipo', 'Quién lo envía a quién', 'Qué lleva'],
      rows: [
        ['`KRB_AS_REQ` (abreviado `AS-REQ`)', '**10**', 'Puesto de Ana → KDC (servicio de autenticación)', 'El nombre del cliente, el del servicio pedido (el TGS), un **nonce** aleatorio y, si hay preautenticación, la marca de tiempo cifrada con la clave de Ana. La petición en sí va en claro (§3.1)'],
        ['`KRB_AS_REP` (abreviado `AS-REP`)', '**11**', 'KDC → puesto de Ana', 'El **TGT**, cifrado con la clave de `krbtgt`, y una **clave de sesión** cifrada con la clave de Ana, junto al nonce repetido'],
        ['`KRB_TGS_REQ`', '**12**', 'Puesto de Ana → KDC (TGS)', 'El TGT, un **autenticador** cifrado con la clave de sesión del TGT y el nombre del servicio de destino (su SPN)'],
        ['`KRB_TGS_REP`', '**13**', 'KDC → puesto de Ana', 'El **ticket de servicio**, cifrado con la clave de la cuenta del servicio, y una clave de sesión nueva, cifrada con la clave de sesión del TGT (no con la de Ana: §3.3)'],
        ['`KRB_AP_REQ`', '**14**', 'Puesto de Ana → servidor de archivos (supuesto)', 'El ticket de servicio y un autenticador nuevo, cifrado con la clave de sesión de ese ticket'],
        ['`KRB_AP_REP`', '**15**', 'Servidor de archivos → puesto de Ana', '**Opcional.** Solo con **autenticación mutua** (`MUTUAL-REQUIRED` en `ap-options`): va cifrado con la clave de sesión y repite la marca de tiempo del cliente (§3.2)'],
        ['`KRB_ERROR`', '**30**', 'KDC o servidor → cliente', 'El código de error. **No** va cifrado ni protegido en integridad (§3.1)'],
      ],
    },
    {
      t: 'p',
      md: 'Fíjate en lo que no aparece en ninguna fila: la contraseña. La clave de Ana se **deriva** de su contraseña en los dos extremos, y solo sirve para la preautenticación y para abrir la parte del `KRB_AS_REP` que le toca. El **TGT** (*ticket-granting ticket*, ticket para pedir tickets) va sellado con la clave del TGS, cuyo principal tiene como primera parte **`krbtgt`** y como segunda el *realm* que lo aceptará (§7.3; el ejemplo de la RFC es `("krbtgt", "ATHENA.MIT.EDU")`). En Active Directory es la cuenta **KRBTGT**: se crea con el dominio, no se puede borrar, renombrar ni habilitar, y de su contraseña sale la clave que cifra los TGT (valor del fabricante: Microsoft). Ana no puede leer su TGT; solo puede presentarlo.',
    },
    {
      t: 'p',
      md: 'El ticket viaja tal cual dentro de cada petición (la RFC dice que va *in the clear*: cifrado, pero sin nada que impida copiarlo), así que alguien podría reutilizarlo. Por eso cada vez se acompaña de un **autenticador**: un registro con una marca de tiempo, cifrado con la clave de sesión, que prueba que quien lo presenta conoce esa clave y que lo generó hace poco (§1.1 y §1.7). Un autenticador repetido se rechaza con `KRB_AP_ERR_REPEAT` (34, «Request is a replay»), y uno cuya hora se aleja demasiado de la del servidor, con el error **37**: ese caso, con su desfase de hora, está en la lección `op3m4` y no se repite aquí.',
    },
    {
      t: 'p',
      md: 'El servicio de destino se nombra con su **SPN** (*Service Principal Name*, nombre principal de servicio): el identificador único de una instancia de servicio, que Kerberos asocia a la cuenta con la que ese servicio inicia sesión. Microsoft añade una regla que da muchos disgustos: **un SPN solo puede registrarse en una cuenta**. Y el ticket de servicio trae, además, el **PAC de Kerberos** (*Privilege Attribute Certificate*, certificado de atributos de privilegio), la extensión de Microsoft que codifica los datos de autorización de Ana: sus grupos, credenciales adicionales, perfil y directiva. Gracias a él el servidor de archivos sabe a qué grupos pertenece Ana (por ejemplo, `GG-Nominas`, si fuera de esa área) sin preguntar al controlador en cada conexión, salvo para validar el PAC de Kerberos (valor del fabricante: Microsoft, especificación [MS-PAC]).',
    },
    {
      t: 'check',
      q: {
        q: 'El servidor de archivos recibe el `KRB_AP_REQ` de Ana. ¿Con qué clave está cifrado el ticket de servicio que contiene?',
        choices: [
          'Con la clave derivada de la contraseña de Ana',
          'Con la clave de la cuenta de `krbtgt`',
          'Con la clave de la cuenta que tiene registrado el SPN del servicio',
          'Con ninguna: el ticket va en claro y lo protege solo el autenticador',
        ],
        answer: 2,
        explain:
          'El KDC sella cada ticket con la clave del servidor al que va destinado (RFC 4120 §1.1), así que el ticket de servicio lo cifra la clave de la cuenta del servicio. La clave de `krbtgt` cifra el TGT, no los tickets de servicio, y la de Ana solo abre la parte del `KRB_AS_REP` que le corresponde. El ticket viaja dentro de la petición, pero va cifrado; el autenticador prueba que es fresco, no lo sustituye.',
      },
    },
    { t: 'h', text: 'Preautenticación y errores que conviene saber leer' },
    {
      t: 'p',
      md: 'El `KRB_AS_REQ` va en claro. Si el KDC contestara a cualquiera, un atacante podría pedir respuestas en nombre de cualquier cuenta y llevárselas para atacar **sin conexión** la clave derivada de la contraseña. Por eso la RFC dice que el campo de preautenticación **SHOULD** usarse (§3.1). El método básico es **`PA-ENC-TIMESTAMP`** (tipo de padata **2**): la marca de tiempo del cliente cifrada con su clave secreta (§5.2.7.2). Los clientes **MUST** soportarlo (si se exige por defecto lo decide cada *realm*), y cuando el KDC lo pide con `KDC_ERR_PREAUTH_REQUIRED` el cliente **SHOULD** reintentar con él (§8.1). Es una mitigación, no una solución: la RFC 6113 dice que `PA-ENC-TIMESTAMP` solo «ameliorates» los ataques de diccionario fuera de línea, y define **FAST** (*Flexible Authentication Secure Tunneling*), un canal protegido entre cliente y KDC para la preautenticación. Con criptografía de clave pública está **PKINIT** (RFC 4556).',
    },
    {
      t: 'table',
      headers: ['Código (RFC 4120 §7.5.9)', 'Nombre', 'Qué suele significar en el día a día'],
      rows: [
        ['**6**', '`KDC_ERR_C_PRINCIPAL_UNKNOWN`', '«Client not found in Kerberos database»: el KDC no conoce ese principal (lectura habitual, no de la RFC: un nombre mal escrito o una cuenta que ya no existe)'],
        ['**24**', '`KDC_ERR_PREAUTH_FAILED`', '«Pre-authentication information was invalid»: la preautenticación no es válida (lectura habitual, no de la RFC: una contraseña equivocada)'],
        ['**25**', '`KDC_ERR_PREAUTH_REQUIRED`', '«Additional pre-authentication required»: el primer intento llegó sin preautenticación; el cliente reintenta con ella. Es normal y no indica un fallo'],
        ['**32**', '`KRB_AP_ERR_TKT_EXPIRED`', 'El ticket ha caducado; el cliente pide otro'],
        ['**34**', '`KRB_AP_ERR_REPEAT`', 'Autenticador repetido: posible reutilización'],
        ['**52**', '`KRB_ERR_RESPONSE_TOO_BIG`', 'La respuesta no cabe en UDP: hay que repetir por TCP, que los clientes MUST soportar (§7.2.1)'],
      ],
    },
    {
      t: 'check',
      q: {
        q: 'En la captura del puesto de Ana se ve un `KRB_ERROR` con código 25 justo antes de un `KRB_AS_REP` correcto. ¿Qué ha pasado?',
        choices: [
          'Ana escribió mal la contraseña y el KDC la dejó pasar al segundo intento',
          'El primer `KRB_AS_REQ` iba sin preautenticación; el KDC la pidió y el cliente la añadió',
          'El reloj del puesto estaba desfasado y el KDC lo corrigió antes del reintento',
          'La respuesta no cabía en UDP y el cliente repitió la petición por TCP',
        ],
        answer: 1,
        explain:
          'El 25 es `KDC_ERR_PREAUTH_REQUIRED`: el KDC pide preautenticación y el cliente reintenta con ella (RFC 4120 §8.1). Una preautenticación no válida daría 24 (`KDC_ERR_PREAUTH_FAILED`), el desfase de hora es el 37 y la respuesta demasiado grande para UDP es el 52.',
      },
    },
    { t: 'h', text: 'Cuánto vale un ticket: la RFC y la directiva de Windows' },
    {
      t: 'p',
      md: 'La RFC 4120 §8.2 da unos **valores recomendados** para el KDC, y Windows trae los suyos en la **directiva Kerberos** de la *Default Domain Policy*. No coinciden, y conviene no mezclarlos: los primeros son una recomendación de la norma; los segundos, **valores del fabricante: Microsoft** (fichas de documentación archivada). La holgura de reloj merece una nota: la RFC dice que suele ser «typically on the order of 5 minutes» y que es configurable (§1.6); el valor de 5 minutos de la directiva es de Microsoft. El canon no fija la directiva Kerberos del Consorcio; en esta lección se trabaja con un **supuesto**: `ad.arcedo.example` conserva los valores por defecto de Windows.',
    },
    {
      t: 'table',
      headers: ['Ajuste', 'RFC 4120 §8.2 (recomendado)', 'Directiva Kerberos de Windows (valor del fabricante: Microsoft)'],
      rows: [
        ['Vida máxima del ticket', '**1 día**', '«Maximum lifetime for user ticket»: **10 horas**; «Maximum lifetime for service ticket»: **600 minutos**'],
        ['Vida renovable máxima', '**1 semana**', '«Maximum lifetime for user ticket renewal»: **7 días**'],
        ['Vida mínima del ticket', '**5 minutos**', '—'],
        ['Holgura de reloj', '**5 minutos** (y en §1.6, «typically on the order of 5 minutes»)', '«Maximum tolerance for computer clock synchronization»: **5 minutos** (de 1 a 99.999)'],
      ],
    },
    { t: 'h', text: 'Cifrados: lo que la RFC 4120 aún dice y lo que ya no vale' },
    {
      t: 'p',
      md: 'La RFC 4120 §8.1 hace obligatorio (MUST) **AES256-CTS-HMAC-SHA1-96**, pero su lista de recomendados todavía nombra **DES-CBC-MD5** y **DES3-CBC-SHA1-KD**. Eso está corregido. La **RFC 6649** (BCP 179, julio de 2012) retira DES, «long past its sell-by date»: SHOULD NOT implementar ni desplegar DES-CBC-CRC (tipo 1), DES-CBC-MD4 (2), DES-CBC-MD5 (3) ni RC4-HMAC-EXP (24). La **RFC 8429** (BCP 218, octubre de 2018) quita de la 4120 la recomendación de 3DES, declara SHOULD NOT los tipos 5, 7 y 16 y también **RC4-HMAC (23)**, y pasa la **RFC 4757**, la del RC4 «Used by Microsoft Windows», a **HISTORIC**. Lo que queda es AES: `aes128-cts-hmac-sha1-96` (**17**) y `aes256-cts-hmac-sha1-96` (**18**), de la RFC 3962, y `aes128-cts-hmac-sha256-128` (**19**) y `aes256-cts-hmac-sha384-192` (**20**), de la RFC 8009.',
    },
    {
      t: 'p',
      md: 'Windows ha ido detrás (valor del fabricante: Microsoft). Desde las actualizaciones del **8 de noviembre de 2022**, el cifrado por defecto pasó a **AES-SHA1** para las cuentas sin tipo explícito en `msDS-SupportedEncryptionTypes`. El KDC de **Windows Server 2025** ya **no emite TGT con RC4** e ignora la clave de registro `SupportedEncryptionTypes`: el tipo se configura por directiva de grupo. Y en una página de febrero de 2026 Microsoft **anunció** que dejaría de suponer RC4 por defecto en los controladores a finales del segundo trimestre de 2026; la fuente de esta lección no comprueba si ya ha ocurrido. La misma página es la que nombra el **kerberoasting**: capturar tickets de servicio y romper su cifrado sin conexión. La mitigación que documenta es pasar de RC4 a AES; el ataque está explicado en Security+ (`sp4m8`).',
    },
    { t: 'h', text: 'NTLM: en desuso, y con calendario' },
    {
      t: 'p',
      md: '**NTLM** es la familia de protocolos de desafío-respuesta que Windows conserva para grupos de trabajo e inicio de sesión local. En Active Directory el preferido es Kerberos, que además permite **autenticación mutua**: con NTLM el cliente no puede verificar al servidor (valor del fabricante: Microsoft). Su retirada tiene fechas, y hay que leerlas con cuidado, porque «retirado», «en desuso» y «deshabilitado por defecto» son tres cosas distintas.',
    },
    {
      t: 'table',
      headers: ['Estado', 'Qué abarca', 'Fuente (Microsoft)'],
      rows: [
        ['**En desuso** (*deprecated*) desde junio de 2024', 'Todas las versiones: LANMAN, NTLMv1 y NTLMv2. Sin desarrollo, pero siguen funcionando. Recomendación: sustituir las llamadas por **Negotiate**, que intenta Kerberos y solo cae a NTLM si hace falta', 'Deprecated features for Windows client (entrada de junio de 2024)'],
        ['**Retirado** (actualización de noviembre de 2024)', '**NTLMv1**, a partir de **Windows 11 24H2** y **Windows Server 2025**. NTLMv2 y LANMAN siguen en desuso y funcionando', 'Deprecated features; Removed or deprecated features in Windows Server'],
        ['Fase 1 «Building visibility and control»', 'Auditoría mejorada de NTLM, ya disponible en Windows Server 2025 y Windows 11 24H2 y posteriores', 'Blog oficial de Windows IT Pro «Advancing Windows security: Disabling NTLM by default» (29-1-2026, actualizado el 22-10-2026)'],
        ['Fase 2 «Addressing the top NTLM pain points» (**anunciada**)', '**IAKerb** (Kerberos aunque no haya conexión directa con un controlador) y **Local KDC** (las cuentas locales dejan de forzar NTLM), anunciados para el **segundo semestre de 2026**', 'Mismo blog, que advierte de que los plazos pueden cambiar'],
        ['Fase 3 «NTLM disabled by default» (**anunciada**, sin fecha)', 'NTLM de red **deshabilitado por defecto** en la próxima versión principal de Windows Server y sus clientes; habrá que rehabilitarlo con directivas nuevas', 'Mismo blog'],
      ],
    },
    {
      t: 'check',
      q: {
        q: 'Un técnico afirma: «NTLM ya está retirado en Windows Server 2025». ¿Qué corrección es la exacta según Microsoft?',
        choices: [
          'Solo NTLMv1 está retirado; NTLMv2 y LANMAN, en desuso, aún funcionan, y deshabilitar NTLM de red por defecto es una fase anunciada, sin fecha',
          'Es correcto: Windows Server 2025 ya no acepta ninguna versión de NTLM, ni siquiera para inicio de sesión local o grupos de trabajo',
          'Lo retirado es NTLMv2; NTLMv1 se mantiene por compatibilidad',
          'Ninguna versión está retirada: lo único que ha cambiado es una auditoría nueva de NTLM, disponible ya en Windows Server 2025 y Windows 11 24H2',
        ],
        answer: 0,
        explain:
          'Según las páginas de funciones en desuso de Microsoft, NTLMv1 se retiró en Windows 11 24H2 y Windows Server 2025, y todo NTLM está en desuso desde junio de 2024. El blog oficial sitúa el NTLM de red deshabilitado por defecto en la fase 3, en la próxima versión principal de Windows Server, sin fecha. La auditoría es la fase 1, que ya está disponible, pero no es lo único que ha cambiado.',
      },
    },
    { t: 'h', text: 'LDAP: firma, TLS y enlace de canal' },
    {
      t: 'p',
      md: 'El otro protocolo que todo controlador sirve es LDAP, y Microsoft documenta cuatro capas de protección (valor del fabricante: Microsoft). La **firma LDAP** da integridad y autenticidad, **no** confidencialidad, y solo se aplica a sesiones **SASL** (*Simple Authentication and Security Layer*) sin TLS en el puerto 389; **no protege los binds simples**, que necesitan TLS. El **sellado SASL** añade confidencialidad. **TLS** llega por **LDAPS en el 636** o por **StartTLS en el 389**. Y el **enlace de canal** (*channel binding*) ata la autenticación a la sesión TLS concreta, sobre todo contra la **retransmisión de NTLM**. Los controladores del Consorcio tienen certificado de servidor de una CA (*certification authority*, autoridad de certificación) interna y aceptan LDAPS (canon §7f); cómo se integra una aplicación con ellos lo viste en `op5m1` y lo verás en el supuesto `op5s2`.',
    },
    {
      t: 'list',
      items: [
        '**Windows Server 2025, despliegue nuevo:** la firma LDAP se **exige por defecto**, con las directivas «Domain controller: LDAP server signing requirements» y «… signing requirements enforcement». En una **actualización in situ** se conservan las directivas anteriores',
        '**Windows Server 2022 o anterior:** la firma es opcional; el controlador acepta enlaces firmados y sin firmar',
        '**Enlace de canal** («Domain controller: LDAP server channel binding token requirements», `LdapEnforceChannelBinding`): **0 Never**, **1 When supported**, **2 Always**. En Windows Server 2025 (despliegue nuevo) viene en **When supported** y con auditoría; en 2022 o anterior, en **Never**, con la auditoría activada por las actualizaciones de marzo de 2023',
        '**Eventos para saber quién se quedaría fuera** (registro Directory Service): **2887**, resumen de 24 horas de enlaces sin firma permitidos, y **2889**, el detalle por cliente con su dirección IP (exige subir el diagnóstico «16 LDAP Interface Events» a 2). Para el enlace de canal, **3074** (fallaría con la exigencia) y **3075** (el cliente no envía el enlace)',
      ],
    },
    {
      t: 'callout',
      kind: 'warn',
      title: 'El canon no dice qué versión de Windows Server tienen DC1 y DC2',
      md: 'Lo que un controlador hace «por defecto» depende de su versión y de si es un despliegue nuevo o una actualización. Antes de exigir firma o enlace de canal en el Consorcio, lo prudente es mirar los eventos 2887 y 2889 durante unos días para saber qué aplicaciones siguen haciendo enlaces sin firma. Es un procedimiento razonado con la documentación de Microsoft, no un hecho del canon.',
    },
    { t: 'h', text: 'Delegación: cuando un servicio actúa en nombre de Ana' },
    {
      t: 'p',
      md: 'A veces un servicio necesita llegar a otro **en nombre de la persona**: una aplicación web que lee una base de datos con la identidad de quien la usa. Eso es la **delegación**, y Windows tiene tres formas (valor del fabricante: Microsoft).',
    },
    {
      t: 'table',
      headers: ['Tipo', 'Quién la configura y dónde', 'Qué conviene saber'],
      rows: [
        ['**Sin restricciones** (*unconstrained delegation*)', '—', 'Microsoft la presenta como **la alternativa insegura** a la restringida. Su mecánica interna no está en las fuentes de esta lección'],
        ['**Restringida** (*constrained delegation*)', 'Tradicionalmente un administrador del dominio, en la cuenta del **servicio de entrada**', 'Limita a qué servicios puede delegar ese servidor; usa la extensión **S4U2Proxy**'],
        ['**Restringida basada en recursos** (*resource-based constrained delegation*)', 'El **propietario del recurso**, en la cuenta del **servicio de destino** (`PrincipalsAllowedToDelegateToAccount`)', 'Desde Windows Server 2012; funciona **entre dominios**'],
      ],
    },
    {
      t: 'p',
      md: 'Para que una cuenta sensible no se pueda delegar nunca, se marca la casilla **«Account is sensitive and cannot be delegated»**, o se mete la cuenta en **Protected Users**, cuyos miembros no pueden delegarse ni con delegación restringida ni sin restricciones.',
    },
    {
      t: 'check',
      q: {
        q: 'El responsable de un servidor de base de datos (supuesto) quiere decidir él, sin pedírselo a los administradores del dominio, qué servicio web puede llegar a su base de datos en nombre de las personas. ¿Qué forma de delegación encaja?',
        choices: [
          'La delegación sin restricciones, porque no hay que configurar nada en el servicio web',
          'La delegación restringida clásica, configurada en la cuenta del servicio web',
          'Ninguna: Kerberos no permite que un servicio actúe en nombre de una persona',
          'La delegación restringida basada en recursos, configurada en la cuenta del servicio de destino',
        ],
        answer: 3,
        explain:
          'En la delegación restringida basada en recursos decide el propietario del recurso, en la cuenta del servicio de destino (`PrincipalsAllowedToDelegateToAccount`), según Microsoft. La restringida clásica la configura tradicionalmente un administrador del dominio en la cuenta del servicio de entrada. La sin restricciones es la que Microsoft llama insegura.',
      },
    },
    { t: 'h', text: 'Defensas del dominio' },
    {
      t: 'p',
      md: 'Las cuentas que gestionan el dominio son el premio. El Consorcio ya tiene una costumbre que ayuda: las personas que administran usan una cuenta **`adm-<nombre>`** separada de la suya, en `OU=Administracion`, con una directiva de contraseña específica (PSO; la viste en `op5m2`) de longitud mínima **15** (la del dominio es de 12), y las aplicaciones usan cuentas `svc-<aplicación>` en `OU=Cuentas de servicio` (canon §7f). En el incidente del registro de entrada (`op6s2`), según el análisis preliminar, todo empezó con la contraseña robada de una de esas cuentas, `adm-reg`. Lo que sigue son las piezas que documenta Microsoft para ir más allá; cuáles adopta el Consorcio es **propuesta**, no hecho del canon.',
    },
    {
      t: 'table',
      headers: ['Defensa', 'Qué hace (valor del fabricante: Microsoft)', 'Para qué cuentas del Consorcio (propuesta)'],
      rows: [
        ['**Modelo de acceso empresarial** (*enterprise access model*)', 'Evoluciona del antiguo **modelo de niveles de AD** (Tier 0/1/2): el Tier 0 pasa a ser el **plano de control**, el Tier 1 se divide en plano de gestión y plano de datos y cargas, y el Tier 2 en acceso de usuarios y de aplicaciones. Regla: desde un plano inferior no se controla uno superior', 'Las `adm-*` que administran DC1 y DC2 pertenecen al plano de control y no inician sesión en puestos de uso diario'],
        ['**Estación de trabajo privilegiada** (*privileged workstation*; la sigla PAW sale de la ruta de esas páginas de Microsoft)', 'El perfil de dispositivo más endurecido: control de aplicaciones, Credential Guard, BitLocker, URL denegadas por defecto y sin derechos de administrador local', 'Los equipos desde los que se usan las `adm-*`'],
        ['**Windows LAPS** (*Local Administrator Password Solution*)', 'Rota y guarda la contraseña de una cuenta de administrador local; protege contra el **pass-the-hash** y el movimiento lateral. `BackupDirectory`: 0 deshabilitado (defecto), 1 Entra ID, 2 Active Directory; `PasswordAgeDays` **30**; `PasswordLength` **14**. La LAPS heredada está en desuso desde Windows 11 23H2', 'Todos los puestos de `OU=Puestos` y los servidores de `OU=Servidores`, con copia en Active Directory (valor 2)'],
        ['**Protected Users** (grupo global, RID 525)', 'Sus miembros no pueden usar NTLM, ni DES o RC4 en la preautenticación, no se delegan y su TGT no se renueva más allá de **4 horas**; no guardan verificador en caché (no hay inicio de sesión sin conexión). Microsoft pide **no** meter cuentas de servicio ni de equipo', 'Las `adm-*`; **nunca** las `svc-*`'],
        ['**Cuentas de servicio administradas** (gMSA y, desde Windows Server 2025, dMSA)', 'Windows gestiona la contraseña, que el controlador calcula con claves del Key Distribution Service; exige una **clave raíz KDS** (evento 4004) y el intervalo se fija con `-ManagedPasswordIntervalInDays`. La dMSA migra una cuenta tradicional y deshabilita su contraseña original', 'Las `svc-*` de servicios Windows que lo admitan; donde una aplicación de terceros no lo admita, otra medida'],
        ['**Restablecer `krbtgt`**', 'Cambiar con regularidad las contraseñas de KRBTGT y de las confianzas. En la guía de recuperación del bosque: **dos veces**, esperando **10 horas** entre ambas, porque el historial de `krbtgt` guarda **2** contraseñas', 'Plan de respuesta ante un compromiso de DC1 o DC2'],
      ],
    },
    {
      t: 'callout',
      kind: 'tip',
      title: 'Nombres de ataques: de uso común, no de la documentación',
      md: '*Kerberoasting* y *pass-the-hash* aparecen en páginas de Microsoft. Otro nombre que oirás, el **ticket dorado** (*golden ticket*, un TGT falsificado con la clave de `krbtgt`), es de **uso común**: la documentación que usa esta lección no lo define ni lo liga a una mitigación. El restablecimiento doble de `krbtgt` que ves en la tabla viene de la **guía de recuperación del bosque**. El detalle de los ataques está en Security+ (`sp4m8`); aquí importan las defensas.',
    },
    {
      t: 'check',
      q: {
        q: 'Tras un compromiso de un controlador, el equipo decide restablecer la contraseña de `krbtgt`. ¿Qué dice la guía de recuperación del bosque de Microsoft?',
        choices: [
          'Basta con un cambio, porque el controlador olvida la contraseña anterior al momento y los tickets viejos dejan de valer',
          'Dos cambios con 10 horas de espera entre ambos, porque el historial de `krbtgt` guarda 2 contraseñas',
          'Hay que borrar la cuenta `krbtgt` y crearla de nuevo, para que no quede rastro de la clave comprometida',
          'Tres cambios seguidos, sin esperar, para invalidar todos los tickets a la vez',
        ],
        answer: 1,
        explain:
          'La guía de recuperación del bosque pide restablecerla dos veces, con 10 horas entre ambas (la vida máxima de los tickets de usuario y de servicio), porque el historial de `krbtgt` es de 2. Un solo cambio deja válida la contraseña anterior, y la cuenta KRBTGT no se puede borrar ni renombrar.',
      },
    },
    {
      t: 'callout',
      kind: 'tip',
      title: 'Para repasar',
      md: '**Puerto** 88 UDP y TCP; 464 para el cambio de contraseña. **Mensajes:** `KRB_AS_REQ` 10, `KRB_AS_REP` 11, `KRB_TGS_REQ` 12, `KRB_TGS_REP` 13, `KRB_AP_REQ` 14, `KRB_AP_REP` 15 (opcional, autenticación mutua), `KRB_ERROR` 30 (sin cifrar). **Claves:** el TGT lo cifra `krbtgt`; el ticket de servicio, la cuenta del servicio. **Preautenticación:** `PA-ENC-TIMESTAMP` = padata 2; errores 24 (fallida) y 25 (requerida). **Holgura:** «typically on the order of 5 minutes» en la RFC; 5 minutos en la directiva de Windows (Microsoft). **Vidas:** RFC 1 día y 1 semana; Windows 10 horas, 7 días y 600 minutos. **Cifrados:** AES 17/18/19/20; SHOULD NOT DES (1, 2, 3), 3DES (5, 7, 16), RC4-HMAC (23); RFC 4757 HISTORIC. **NTLM:** v1 retirado (Windows 11 24H2, Server 2025); todo en desuso; deshabilitado por defecto = fase 3 anunciada. **LDAP:** la firma no protege los binds simples; Server 2025 nuevo exige firma y pone el enlace de canal en «When supported».',
    },
  ],
  quiz: [
    {
      id: 'op5m3q1',
      domain: 'Identidad corporativa',
      prompt:
        '¿Qué mensaje de Kerberos entrega al cliente su primer TGT, al iniciar sesión, y qué número de tipo le asigna la RFC 4120?',
      choices: [
        '`KRB_TGS_REP`, tipo 13',
        '`KRB_AS_REP`, tipo 11',
        '`KRB_AP_REP`, tipo 15',
        '`KRB_AS_REQ`, tipo 10',
      ],
      answer: 1,
      choiceExplanations: [
        'El tipo 13 responde a una petición al servicio de concesión de tickets. Es una fase posterior a la obtención inicial del TGT en el dominio del ejemplo.',
        'El servicio de autenticación devuelve el primer TGT en la respuesta AS. La tabla de mensajes de la RFC 4120 asigna el número 11 a KRB_AS_REP.',
        'El intercambio AP corresponde a la relación con una aplicación. Una respuesta del servidor de aplicación tiene otro propósito que la concesión del ticket inicial.',
        'El tipo 10 sí pertenece al intercambio inicial. La diferencia es el sentido de la comunicación, porque ese mensaje sale del cliente y el enunciado pide el que recibe.',
      ],
      explain:
        'Clasifica el mensaje por su función y su dirección. El caso pide la respuesta del servicio de autenticación inicial. En los nombres de Kerberos, REQ identifica una petición y REP la respuesta correspondiente.',
    },
    {
      id: 'op5m3q2',
      domain: 'Identidad corporativa',
      prompt:
        'Según la RFC 4120, ¿por qué el campo de preautenticación SHOULD usarse en el `KRB_AS_REQ`?',
      choices: [
        'Porque sin él el KDC no puede saber en qué puerto ni por qué transporte responder',
        'Porque cifra la contraseña con la clave del KDC para que pueda viajar por la red sin exponerse',
        'Porque sustituye al autenticador en el intercambio con el servidor, que así no tiene que comprobarlo',
        'Porque, sin él, cualquiera puede pedir respuestas para una cuenta y atacar sin conexión la clave derivada de su contraseña',
      ],
      answer: 3,
      explain:
        'La RFC 4120 §3.1 explica que, sin preautenticación, un atacante puede obtener respuestas del servicio de autenticación y atacar la clave derivada de la contraseña; `PA-ENC-TIMESTAMP` (padata 2) prueba antes que el cliente conoce esa clave. La contraseña nunca viaja, ni cifrada; el autenticador sigue siendo necesario en el `KRB_AP_REQ`, y el puerto no tiene nada que ver.',
    },
    {
      id: 'op5m3q3',
      domain: 'Identidad corporativa',
      prompt:
        'Supuesto: el dominio `ad.arcedo.example` conserva los valores por defecto de la directiva Kerberos. ¿Qué afirmación sobre la vida de sus tickets es correcta?',
      choices: [
        '10 horas, renovable hasta 7 días; la RFC 4120 solo recomienda 1 día y 1 semana',
        '1 día como máximo y renovable hasta 1 semana, porque la RFC 4120 lo impone',
        'No caducan: solo los invalida un cambio de contraseña de la cuenta o de `krbtgt`',
        '5 minutos, igual que la holgura de reloj que admite el KDC',
      ],
      answer: 0,
      choiceExplanations: [
        'La directiva predeterminada de Microsoft indica diez horas de vigencia y una ventana de renovación de siete días. La ventana no convierte el ticket inicial en un ticket válido durante siete días seguidos.',
        'Un día y una semana aparecen en el apartado 8.2 de la RFC 4120 como recomendaciones. El supuesto remite a los valores predeterminados del dominio de Windows, que pueden ser más restrictivos.',
        'La expiración está prevista desde la emisión. Un ticket puede llegar al final de su vigencia aunque nadie haya cambiado ninguna contraseña.',
        'La tolerancia entre relojes se mide en minutos para admitir pequeñas diferencias de hora entre equipos. Ese margen no expresa el tiempo durante el que vale el ticket de usuario.',
      ],
      explain:
        'Dibuja dos plazos distintos para el ticket de usuario. Uno limita la vigencia del ticket emitido y otro fija hasta cuándo puede renovarse si cumple las condiciones. La pregunta utiliza los valores de la directiva del dominio.',
    },
    {
      id: 'op5m3q4',
      domain: 'Identidad corporativa',
      prompt: '¿Cuál es hoy el estado de RC4-HMAC (tipo 23) en Kerberos según las RFC?',
      choices: [
        'Es el cifrado obligatorio de la RFC 4120, por compatibilidad con los dominios de Windows',
        'Sigue recomendado, porque la RFC 4120 §8.1 lo incluye entre los SHOULD',
        'La RFC 8429 lo declara SHOULD NOT y pasa la RFC 4757, que lo definía, a HISTORIC',
        'Lo retiró la RFC 6649 junto con DES, y la RFC 4757 que lo definía sigue vigente',
      ],
      answer: 2,
      choiceExplanations: [
        'Que un sistema antiguo admita un algoritmo por compatibilidad no lo convierte en un requisito universal de interoperabilidad. La referencia posterior trata expresamente el tipo 23.',
        'Una recomendación antigua debe leerse junto con los documentos que la actualizan. La RFC 8429 formula una recomendación explícita en sentido contrario para RC4-HMAC.',
        'La RFC 8429 desaconseja implementar o desplegar el tipo 23 con la expresión SHOULD NOT. También sitúa la RFC 4757 en la categoría histórica. Son dos datos relacionados pero distintos.',
        'La RFC 6649 trataba el caso de DES. Atribuirle la decisión sobre RC4 mezcla dos revisiones de la criptografía de Kerberos publicadas en momentos diferentes.',
      ],
      explain:
        'Cuando una pregunta pide el estado actual de un algoritmo, consulta las actualizaciones de la norma original. Distingue la recomendación de uso del algoritmo del estado documental de la RFC que lo describía.',
    },
    {
      id: 'op5m3q5',
      domain: 'Identidad corporativa',
      prompt:
        'Según la documentación de Microsoft, ¿qué versión de NTLM está retirada en Windows 11 24H2 y Windows Server 2025?',
      choices: [
        'Todas: NTLM ya no funciona en esas versiones',
        'NTLMv1; NTLMv2 y LANMAN siguen en desuso pero funcionan',
        'NTLMv2; se conserva NTLMv1 para equipos antiguos',
        'Ninguna: el retiro empieza en la fase 2, con IAKerb y Local KDC',
      ],
      answer: 1,
      choiceExplanations: [
        'El anuncio de desuso abarcó a toda la familia. Convertir ese anuncio en una retirada simultánea de todas las versiones adelanta el alcance del cambio.',
        'La actualización de noviembre de 2024 identifica a NTLMv1 como la versión retirada en esos dos productos. LANMAN y NTLMv2 figuran en desuso. Eso no garantiza que la política local permita utilizarlos.',
        'La retirada concreta afecta a la primera versión. Microsoft distingue la continuidad temporal de NTLMv2 del desarrollo activo de nuevas características.',
        'Una hoja de ruta puede describir cambios que aún están por llegar. Para estas versiones de Windows ya existe una entrada específica de retirada y no hay que esperar al final del plan.',
      ],
      explain:
        'Lee el historial de cambios de Microsoft por versión de producto. Una función en desuso puede seguir presente mientras se prepara su retirada. La compatibilidad efectiva de un equipo también depende de su directiva.',
    },
    {
      id: 'op5m3q6',
      domain: 'Identidad corporativa',
      prompt:
        'En un controlador de dominio de Windows Server 2025 instalado desde cero, ¿qué viene configurado por defecto para LDAP?',
      choices: [
        'Nada: la firma y el enlace de canal están en «None» y «Never», como en Windows Server 2022',
        'Enlace de canal en «Always» y firma opcional',
        'Firma exigida, que además protege los binds simples por el puerto 389',
        'Firma LDAP exigida y enlace de canal en «When supported», con auditoría',
      ],
      answer: 3,
      choiceExplanations: [
        'Una actualización puede conservar configuraciones anteriores. Usar esos valores como referencia de una instalación nueva pasa por alto el cambio de valores predeterminados.',
        'Always para el enlace de canal sería más estricto con los clientes que carecen de soporte. La política inicial de un despliegue nuevo sí exige firma, pero no establece ese modo de enlace.',
        'Exigir firma no transforma el método simple en uno firmado. Para proteger un Bind simple se necesita TLS. El número de puerto por sí solo no prueba que exista esa protección.',
        'En un despliegue nuevo se exige firma y el enlace de canal se establece en When supported con auditoría. La segunda política distingue a los clientes según admitan esa función.',
      ],
      explain:
        'Separa dos ajustes. La firma comprueba la integridad de los mensajes LDAP y el enlace de canal vincula la autenticación con la conexión TLS. El supuesto pide los valores iniciales de un despliegue nuevo, sin directivas heredadas.',
    },
    {
      id: 'op5m3q7',
      domain: 'Identidad corporativa',
      prompt:
        '¿Qué caracteriza a la delegación restringida basada en recursos, según Microsoft?',
      choices: [
        'La configura el propietario del recurso en la cuenta del destino, existe desde Windows Server 2012 y funciona entre dominios',
        'La configura un administrador del dominio en la cuenta del servicio de entrada',
        'Es la que Microsoft llama alternativa insegura, porque no limita a qué servicios de destino puede llegar el servidor en nombre de la persona',
        'Solo se puede usar con cuentas del grupo Protected Users, que es el único cuyos miembros admiten delegación entre dominios',
      ],
      answer: 0,
      choiceExplanations: [
        'Desde Windows Server 2012 se puede situar la decisión en el recurso de destino. Esa distribución de responsabilidades permite que intervengan servicios de dominios distintos.',
        'El enfoque clásico sitúa la administración en el lado del servicio de entrada. La expresión «basada en recursos» señala el cambio de perspectiva hacia quien administra el destino.',
        'La ausencia de límites de destino describe la delegación sin restricciones. En el modelo del caso importa precisamente que el responsable del recurso pueda acotar la confianza.',
        'Protected Users restringe la delegación de las cuentas protegidas. Ese grupo no es un requisito para que dos servicios de dominios distintos puedan relacionarse.',
      ],
      explain:
        'La pregunta trata de quién controla la decisión de delegar. En el modelo basado en recursos, el servicio que recibe la petición conserva la capacidad de decidir qué servicios pueden actuar en nombre de una persona.',
    },
    {
      id: 'op5m3q8',
      domain: 'Identidad corporativa',
      prompt:
        'Se propone meter en Protected Users las cuentas `adm-*` del Consorcio y también `svc-nominas`, la cuenta de servicio de la aplicación de nóminas. ¿Qué hay que responder, según Microsoft?',
      choices: [
        'Las dos sí: Protected Users es para cualquier cuenta, personal o de servicio, con acceso a un sistema de categoría MEDIA como las nóminas',
        'Ninguna: Protected Users solo admite cuentas de equipo',
        'Las `adm-*` sí, pero `svc-nominas` no, porque Microsoft pide no meter cuentas de servicio ni de equipo en ese grupo',
        'Solo `svc-nominas`, porque el grupo rota su contraseña automáticamente y las `adm-*` perderían el inicio de sesión sin conexión',
      ],
      answer: 2,
      choiceExplanations: [
        'La categoría del sistema ayuda a decidir qué medidas aplicar. No clasifica una cuenta como personal o de servicio ni sustituye las condiciones de uso del grupo.',
        'El grupo está pensado para proteger cuentas de usuario. Microsoft desaconseja precisamente incorporar las cuentas de equipo a este grupo.',
        'Las cuentas personales de administración son candidatas tras comprobar su compatibilidad. La aplicación de nóminas usa una cuenta de servicio, que Microsoft indica mantener fuera de Protected Users.',
        'La rotación automática es una característica de las cuentas de servicio administradas. Añadir una cuenta a un grupo de protección de usuarios no la convierte en una cuenta de servicio administrada.',
      ],
      explain:
        'Clasifica las cuentas según quién las utiliza. Una persona que administra sistemas y una aplicación que se ejecuta de forma automática tienen necesidades distintas. El prefijo del nombre solo sirve como pista en este ejemplo.',
    },
  ],
};
