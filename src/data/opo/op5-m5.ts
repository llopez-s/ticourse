import type { Module } from '../../lib/types';

// ---------------------------------------------------------------------------
// OP5M5 — MFA, modelos de control de acceso y acceso condicional: NIST SP 800-63-4
// (AAL1–3, resistencia al phishing, contraseñas, PSTN), HOTP/TOTP, WebAuthn Level 3 y
// claves de acceso, punteros al ENS (op.acc.5 y op.acc.6), DAC, control de acceso
// obligatorio, RBAC (NISTIR 7316), ABAC (SP 800-162) y el acceso condicional de
// Microsoft Entra (valor del fabricante, siempre como supuesto en el Consorcio).
// Fuentes: docs/superpowers/sources/2026-11-29-op5-fuentes.md (§12, §13, §14, §15, §17)
// y 2026-11-29-op5-fuentes-microsoft.md (A.10, D.4, D.5, F, G). Escenario: canon §7f.
// ---------------------------------------------------------------------------
export const OP5_M5: Module = {
  id: 'op5m5',
  sectionId: 'op5',
  title: 'MFA, modelos de control de acceso y acceso condicional',
  minutes: 30,
  objectives: [
    'Explicar los niveles de garantía de autenticación AAL1, AAL2 y AAL3 de la NIST SP 800-63B-4 (final desde julio de 2025), qué es la resistencia al phishing y qué implica que la telefonía (SMS o voz) sea el único autenticador «restringido»',
    'Aplicar las reglas de contraseñas de la SP 800-63B-4 (15 caracteres como factor único, 8 dentro de MFA, sin reglas de composición ni cambio periódico, como mucho 100 fallos) y razonar con ellas la directiva de contraseñas del dominio del Consorcio',
    'Describir HOTP (RFC 4226) y TOTP (RFC 6238) con sus cifras, y WebAuthn Level 3 con sus claves de acceso (passkeys), relacionando cada término con el que usa NIST',
    'Distinguir DAC, control de acceso obligatorio, RBAC (núcleo, jerárquico y con separación de funciones estática o dinámica) y ABAC con sus cuatro componentes (PDP, PEP, PIP y PAP), y situar las medidas op.acc.5 y op.acc.6 del ENS',
    'Diseñar directivas de acceso condicional de Microsoft Entra ID (valor del fabricante: Microsoft) con señales, controles de concesión y de sesión, modo solo informe, la herramienta What If, cuentas de emergencia y bloqueo de la autenticación heredada',
  ],
  blocks: [
    {
      t: 'p',
      md: 'En el Consorcio Provincial de Arcedo hay dos datos que, puestos juntos, plantean toda esta lección. El primero es la directiva de contraseñas del dominio `ad.arcedo.example`: longitud mínima de **12** caracteres, historial de 24 y bloqueo tras **10** intentos fallidos; las cuentas de administración `adm-*` tienen una directiva propia con mínimo de **15**. El segundo es la política del teletrabajo: contraseña del dominio **y** un segundo factor en otro dispositivo, comprobados por el RADIUS `10.20.72.60` (supuesto `op2s1`). Las dos cosas son decisiones del Consorcio, no valores por defecto. Aquí se trata de saber **contra qué medirlas**: qué dice hoy la NIST SP 800-63-4 de contraseñas y segundos factores, cómo funcionan por dentro los códigos de un solo uso y las claves de acceso, qué modelo de control de acceso hay detrás de un grupo como `DL-NOM-Lectura`, y cómo sería el acceso condicional si un día el correo se mudara a la nube (supuesto `op5s1`).',
    },
    {
      t: 'links',
      title: 'Antes de seguir',
      items: [
        { label: 'Security+: identidades, federación, control de acceso y MFA (sp4m8)', href: '/learn/sp4m8' },
        { label: 'Acceso remoto, MFA de la VPN y confianza cero: PDP y PEP (lección op2m3)', href: '/learn/op2m3' },
        { label: 'Servicios de conectividad: 802.1X y el servidor RADIUS (lección op3m5)', href: '/learn/op3m5' },
        { label: 'Las medidas del anexo II del ENS, op.acc.5 y op.acc.6 incluidas (lección op6m3)', href: '/learn/op6m3' },
        { label: 'Active Directory: grupos y directivas de contraseña del dominio (lección op5m2)', href: '/learn/op5m2' },
      ],
    },
    { t: 'h', text: 'NIST SP 800-63-4: tres ejes con tres niveles cada uno' },
    {
      t: 'p',
      md: 'La serie *Digital Identity Guidelines* de NIST tiene revisión nueva: la **SP 800-63-4** y sus volúmenes 63A-4, 63B-4 y 63C-4 son **finales desde julio de 2025** y sustituyen a la revisión 3. Es una guía federal de Estados Unidos, no una norma española, pero sirve de vara técnica para medir cualquier diseño de autenticación. Separa tres decisiones que se toman por separado (63-4 §1.2): **IAL** (prueba de identidad: cuánta se pide al dar de alta a alguien), **AAL** (autenticación: cuánta garantía da) y **FAL** (federación: cómo de protegidas viajan las aserciones). Juntos, la guía los llama «xAL». Cada eje tiene **tres niveles**. Esta lección trabaja el AAL, que es el de la 63B-4; la federación se vio en la lección `op5m4`.',
    },
    {
      t: 'table',
      headers: ['Nivel (SP 800-63B-4)', 'Qué exige', 'Reautenticación'],
      rows: [
        ['**AAL1**', 'Uno o varios factores; el verificador SHOULD ofrecer autenticación multifactor, MFA (§2.1)', 'Tiempo total SHOULD ≤ **30 días**; inactividad opcional'],
        ['**AAL2**', 'Un autenticador multifactor o **dos factores distintos**; al menos uno resistente a la repetición; el verificador **SHALL ofrecer** al menos una opción resistente al *phishing* (§2.2)', 'Tiempo total SHOULD ≤ **24 h**; inactividad SHOULD ≤ **1 h**'],
        ['**AAL3**', 'Autenticador criptográfico con **clave privada no exportable**, **resistente al *phishing*** (SHALL), validación FIPS 140 **nivel 1** o superior; los **autenticadores sincronizables SHALL NOT** usarse (§2.3)', 'Tiempo total **SHALL** ≤ **12 h**; inactividad SHOULD ≤ **15 min**'],
      ],
    },
    {
      t: 'p',
      md: 'Dos detalles de AAL2 que conviene tener claros. Un **biométrico nunca** es un autenticador por sí solo. Y si se combinan dos autenticadores de un solo factor, uno debe ser físico, algo que se tiene (un secreto de consulta, un autenticador fuera de banda, un OTP o un autenticador criptográfico de un factor), y el otro una contraseña o un biométrico (§2.2.1). Y la palabra que más ha cambiado: lo que la revisión 3 llamaba resistencia a la suplantación del verificador ahora se llama **resistencia al *phishing*** (§3.2.5). Significa impedir que un verificador impostor obtenga secretos **sin depender de que la persona se dé cuenta**. Exige autenticación criptográfica, y la guía da dos maneras de lograrla: el **enlace al canal** (*channel binding*, por ejemplo TLS con autenticación de cliente; no confundir con el enlace de canal de LDAP de la lección `op5m3`) y el **enlace al nombre del verificador** (*verifier name binding*, cuyo ejemplo es WebAuthn/FIDO2). Lo que la persona teclea a mano, un OTP o un código recibido fuera de banda, **SHALL NOT** considerarse resistente. Las contraseñas no lo son, ni tampoco resistentes a la repetición (§3.1.1, §3.2.7).',
    },
    {
      t: 'p',
      md: 'Y una categoría nueva: el **autenticador restringido**. La telefonía conmutada (**PSTN**, *Public Switched Telephone Network*: códigos por SMS o por llamada de voz) es, a fecha de publicación, **el único** (§3.1.3.3, §3.2.9). Se puede aceptar, pero quien lo haga **SHALL** ofrecer una alternativa no restringida, avisar de los riesgos, evaluarlos y tener un plan para dejarlo; y SHOULD vigilar los cambios de SIM o de portabilidad. Para los autenticadores fuera de banda, el **correo electrónico SHALL NOT** usarse, y la autenticación es inválida si no se completa en **10 minutos** (§3.1.3).',
    },
    {
      t: 'check',
      q: {
        q: 'Según la NIST SP 800-63B-4, ¿cuál de estos autenticadores es resistente al phishing?',
        choices: [
          'Un código de seis dígitos que genera una aplicación TOTP en el móvil',
          'Un código enviado por SMS, si se completa en menos de 10 minutos',
          'Una contraseña de más de 15 caracteres comprobada contra una lista de bloqueo',
          'Una credencial WebAuthn, porque queda ligada al nombre del verificador',
        ],
        answer: 3,
        explain:
          'La 63B-4 §3.2.5 pone WebAuthn/FIDO2 como ejemplo de enlace al nombre del verificador, uno de los dos métodos de resistencia al phishing. Todo lo que se teclea a mano (OTP o código fuera de banda) SHALL NOT considerarse resistente, y el SMS además es un autenticador restringido. Una contraseña larga sigue sin ser resistente: la longitud no impide entregarla a un sitio falso.',
      },
    },
    { t: 'h', text: 'Contraseñas: lo que pide la SP 800-63B-4' },
    {
      t: 'p',
      md: 'El apartado §3.1.1.2 de la 63B-4 choca con buena parte de lo que se aplicaba hace unos años. Lo resume esta tabla, con la fuerza normativa literal de cada regla (SHALL = obligatorio para quien siga la guía; SHOULD = recomendado).',
    },
    {
      t: 'table',
      headers: ['Regla (SP 800-63B-4)', 'Valor', 'Fuerza'],
      rows: [
        ['Longitud mínima si la contraseña es el **único factor**', '**15** caracteres', 'SHALL (§3.1.1.2)'],
        ['Longitud mínima si solo se usa **dentro de MFA**', '**8** caracteres', 'SHALL (§3.1.1.2)'],
        ['Longitud máxima que se debe admitir', 'Al menos **64**', 'SHOULD (§3.1.1.2)'],
        ['Reglas de composición (mayúsculas, símbolos…)', 'Prohibidas', 'SHALL NOT (§3.1.1.2)'],
        ['Cambio periódico obligatorio', 'Prohibido; sí se fuerza el cambio si hay indicios de compromiso', 'SHALL NOT (§3.1.1.2)'],
        ['Lista de bloqueo (filtradas, de diccionario, de contexto)', 'Se compara la contraseña entera; si coincide, se pide otra y se explica el motivo', 'SHALL (§3.1.1.2)'],
        ['Gestores de contraseñas y autocompletado', 'Se permiten; pegar, SHOULD', 'SHALL (§3.1.1.2)'],
        ['Almacenamiento', 'Con sal de al menos **32 bits** y *hash* resistente a ataques fuera de línea; SHOULD una iteración más con una clave guardada aparte (HSM, TEE o TPM)', '— (§3.1.1.2)'],
        ['Fallos consecutivos por autenticador y cuenta', 'Como mucho **100**; después se deshabilita y hay que volver a vincularlo. Es un techo: se puede bajar', 'SHALL (§3.2.2)'],
      ],
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'La directiva del Consorcio frente a NIST: razonar, no sentenciar',
      md: 'La directiva del dominio es una decisión del Consorcio: mínimo **12**, historial de **24**, bloqueo tras **10** intentos durante **15 min**, contador que se restablece a los **15 min**, y **15** para las cuentas `adm-*`. Como referencia, la Default Domain Policy de Microsoft trae mínimo de **7** caracteres y umbral de bloqueo **0** (sin bloqueo) según su documentación archivada (valor del fabricante: Microsoft); el Consorcio la ha endurecido. ¿Y frente a NIST? La SP 800-63B-4 no obliga al Consorcio (su marco es el ENS), así que no se trata de declararla incorrecta, sino de leerla con esa vara. (1) Donde la contraseña vaya **dentro de MFA**, como en el teletrabajo, **12 supera el mínimo de 8**. (2) Donde la contraseña sea el **único factor**, NIST pediría **15**: el canon no dice qué inicios de sesión son de un solo factor, pero en esos casos 12 se queda corto, y las cuentas `adm-*`, con 15, sí llegan. (3) **10 intentos** cabe de sobra bajo el techo de 100. Una reflexión propia de esta lección, no de NIST: cuanto más bajo es el umbral, más fácil es que una cuenta quede bloqueada sin que nadie la ataque, por ejemplo por un programa que reintenta con una contraseña vieja. Lo leído de NIST para este bloque no recoge nada sobre el historial, y el escenario no dice si el dominio impone reglas de composición ni fija caducidad periódica, así que de eso no se puede concluir nada.',
    },
    {
      t: 'check',
      q: {
        q: 'El dominio del Consorcio exige contraseñas de al menos 12 caracteres. Leído con la NIST SP 800-63B-4, ¿qué conclusión es correcta?',
        choices: [
          'Es contraria a NIST en todos los casos, porque NIST exige siempre 15 caracteres como mínimo',
          'Supera los 8 de NIST dentro de MFA, pero no llega a los 15 que pide como factor único',
          'Es irrelevante, porque NIST solo regula los códigos de un solo uso y no las contraseñas',
          'Cumple siempre, porque NIST solo pide 8 caracteres en cualquier caso',
        ],
        answer: 1,
        explain:
          'La 63B-4 §3.1.1.2 da dos mínimos: 15 si la contraseña es factor único y 8 si solo se usa dentro de MFA. Con 12, el resultado depende de cómo se use. Las opciones de «siempre 15» o «siempre 8» se quedan con una sola de las dos cifras, y la guía regula contraseñas, no solo OTP.',
      },
    },
    { t: 'h', text: 'Contraseñas de un solo uso: HOTP y TOTP' },
    {
      t: 'p',
      md: 'Los códigos de un solo uso (OTP, *one-time password*) de las aplicaciones de autenticación y de muchos llaveros salen de dos RFC de categoría **INFORMATIONAL** (informativas), no de la vía de normas. **HOTP** (*HMAC-Based One-Time Password*, RFC 4226, diciembre de 2005) calcula `HOTP(K,C) = Truncate(HMAC-SHA-1(K,C))`: `K` es un secreto compartido distinto para cada generador y `C` un **contador** de **8 bytes** que generador y validador llevan sincronizado (§5). El truncado dinámico se queda con **31 bits**, de los que salen **al menos 6** dígitos, y hasta 7 u 8 (§5.3). El secreto debe tener **al menos 128 bits** y se recomiendan **160** (§4). Cada vez que un código coincide, el servidor suma 1 a su contador. Como el llavero puede haberse pulsado sin usar el código, el servidor prueba unos cuantos valores por delante, la **ventana de anticipación** `s`, que la RFC recomienda pero **no fija en ninguna cifra** (§7.4). Además recomienda limitar los intentos y, al llegar al máximo, bloquear la cuenta (§7.2, §7.3).',
    },
    {
      t: 'p',
      md: '**TOTP** (*Time-Based One-Time Password*, RFC 6238, mayo de 2011) es HOTP con el contador sustituido por el tiempo: `T = (hora Unix actual − T0) / X`, redondeado hacia abajo, con un paso `X` de **30 s** por defecto y `T0` = **0**, el inicio de la época Unix (§4). Permite HMAC-SHA-256 o HMAC-SHA-512 en lugar de SHA-1 (§1.2), recomienda aceptar como mucho **un paso** de retraso de red y prohíbe (MUST NOT) aceptar dos veces el mismo código ya validado (§5.2). También exige que `T` pueda pasar de 32 bits, por el desbordamiento de 2038. La NIST SP 800-63B-4 añade sus propios mínimos para cualquier OTP: clave con al menos **112 bits** de seguridad, salida de al menos **6** dígitos, cambio al menos **cada 2 minutos** si depende del reloj y un solo uso por código; y recuerda que un OTP **no** es resistente al *phishing* (§3.1.4).',
    },
    {
      t: 'table',
      headers: ['', 'HOTP (RFC 4226)', 'TOTP (RFC 6238)'],
      rows: [
        ['**Factor móvil**', 'Contador `C` de 8 bytes', 'Paso de tiempo `T`, con `X` = 30 s y `T0` = 0 por defecto'],
        ['**Función**', 'HMAC-SHA-1 y truncado dinámico a 31 bits', 'La de HOTP; puede usar HMAC-SHA-256 o SHA-512'],
        ['**Desincronización**', 'Ventana de anticipación `s` (sin cifra en la RFC) y resincronización', 'Como mucho un paso de retraso de red (recomendado); el desfase detectado se puede recordar'],
        ['**Reutilización**', 'El contador avanza tras cada código válido', 'MUST NOT aceptar dos veces el mismo código'],
        ['**En Microsoft Entra ID** (valor del fabricante)', 'No se admite', 'Tokens OATH TOTP por software o hardware, SHA-1 o SHA-256, códigos cada 30 o 60 s'],
      ],
    },
    {
      t: 'callout',
      kind: 'tip',
      title: 'Calcular el paso de tiempo',
      md: 'Con los valores por defecto, la hora Unix **1 800 000 059** da `T = ⌊1 800 000 059 / 30⌋ = 60 000 001`, porque 60 000 001 × 30 = 1 800 000 030 y el siguiente múltiplo, 1 800 000 060, todavía no ha llegado. Un segundo después, en 1 800 000 060, `T` pasa a 60 000 002 y el código cambia. Los **89 s** de desfase que aparecen en la RFC 6238 (§6) salen de un **ejemplo** con dos pasos hacia atrás, igual que los **5 intentos** de la RFC 4226 (§7.3) son un ejemplo de limitación de intentos: ninguno de los dos es un valor normativo.',
    },
    {
      t: 'check',
      q: {
        q: 'Un validador TOTP con los valores por defecto de la RFC 6238 acaba de aceptar un código. La misma persona vuelve a enviar ese código diez segundos después, dentro del mismo paso de 30 s. ¿Qué debe hacer el validador?',
        choices: [
          'Rechazarlo: la RFC prohíbe aceptar dos veces un código ya validado',
          'Aceptarlo, porque sigue dentro del mismo paso de tiempo de 30 segundos',
          'Aceptarlo y sumar 1 a su contador, como en HOTP',
          'Aceptarlo solo si la ventana de anticipación del validador lo permite',
        ],
        answer: 0,
        explain:
          'La RFC 6238 §5.2 dice que el verificador MUST NOT aceptar dos veces el mismo OTP tras validarlo, aunque el paso de tiempo no haya cambiado. Sumar 1 al contador es el comportamiento de HOTP, y la ventana de anticipación es también de HOTP; TOTP no usa contador.',
      },
    },
    { t: 'h', text: 'WebAuthn y las claves de acceso' },
    {
      t: 'p',
      md: 'Lo que NIST pone como ejemplo de resistencia al *phishing* es **WebAuthn**, la API web del W3C para autenticarse con credenciales de clave pública. Su versión vigente es **Web Authentication Level 3**, **W3C Recommendation desde el 25 de agosto de 2026**; sucede a la Level 2 (Recommendation de 8 de abril de 2021). Ojo: la dirección sin versión `/TR/webauthn/` ya apunta a la **Level 4**, que es un primer borrador público (15 de septiembre de 2026), así que hay que citar «Level 3». Las piezas (WebAuthn L3 §4): la **parte que confía** (*Relying Party*, RP) es quien registra y autentica a sus usuarios; el **autenticador** es la entidad criptográfica, en hardware o software, que guarda la credencial. Puede ser **de plataforma** (integrado en el equipo) o **itinerante** (*roaming*, una llave extraíble). Hay dos ceremonias: **registro**, con `navigator.credentials.create()`, y **autenticación**, con `navigator.credentials.get()`.',
    },
    {
      t: 'p',
      md: 'La clave de la resistencia al *phishing* es el **RP ID**: el dominio con el que se registró la credencial. La credencial solo sirve con ese mismo RP ID, de modo que un sitio falso con otro dominio no puede usarla, por mucho que la persona se equivoque. Otra distinción útil: la **verificación del usuario** (PIN, contraseña local o biometría, que distingue personas) no es lo mismo que la **prueba de presencia**, que es solo un toque. Y el término de moda tiene definición normativa: en WebAuthn L3, una **clave de acceso** (*passkey*) es una **credencial detectable** (*discoverable credential*). Los nombres antiguos, *resident credential* y *resident key*, están marcados como **en desuso**, aunque la API conserva la opción `residentKey` por compatibilidad. Una credencial que puede copiarse a otros dispositivos es **multidispositivo** (*multi-device*); si no, **de un solo dispositivo**. La FIDO Alliance lo dice con otras palabras: claves **sincronizadas** (*synced passkeys*) o **ligadas a un dispositivo** (*device-bound passkeys*). Sobre CTAP, el protocolo de la FIDO Alliance, las fuentes de este bloque solo recogen su versión: la última *Proposed Standard* es la **2.3** (febrero de 2026), según el extractor con el que se leyó su web.',
    },
    {
      t: 'table',
      headers: ['WebAuthn L3', 'FIDO Alliance', 'NIST SP 800-63B-4'],
      rows: [
        ['*Passkey* = credencial detectable (*resident key*, en desuso)', '*Passkey*', 'No usa la palabra *passkey*'],
        ['Credencial multidispositivo (puede copiarse)', '*Synced passkey*', '**Autenticador sincronizable** (apéndice B): claves siempre cifradas en el servicio de sincronización, operaciones con la clave privada en el dispositivo local, acceso al servicio con MFA equivalente a AAL2. **SHALL NOT** en AAL3, porque sus claves son exportables'],
        ['Credencial de un solo dispositivo', '*Device-bound passkey*', 'Puede llegar a AAL3 si cumple el resto: clave **no exportable** (elemento seguro, TEE o TPM, §3.2.13) y FIPS 140 nivel 1 o superior'],
      ],
    },
    {
      t: 'check',
      q: {
        q: 'Un proveedor anuncia que su producto admite «resident keys». ¿Cómo lo nombra hoy WebAuthn Level 3, y qué dice NIST de su versión sincronizada?',
        choices: [
          'WebAuthn L3 lo sigue llamando «resident key» como término preferente, y NIST lo admite en AAL3',
          'WebAuthn L3 lo llama «passkey» solo si es una llave física, y NIST no se pronuncia sobre su sincronización',
          'WebAuthn L3 lo llama credencial detectable o passkey y deja «resident key» en desuso; NIST prohíbe los sincronizables en AAL3',
          'WebAuthn L3 ha eliminado la opción residentKey de la API, y NIST exige que toda passkey sea sincronizable entre los dispositivos',
        ],
        answer: 2,
        explain:
          'WebAuthn L3 §4 llama a la credencial detectable también «passkey» y marca «resident credential» y «resident key» como DEPRECATED, aunque `residentKey` sigue en la API por compatibilidad. NIST no usa «passkey»: habla de autenticadores sincronizables y los prohíbe en AAL3 (SHALL NOT), porque sus claves son exportables.',
      },
    },
    { t: 'h', text: 'El ENS y la autenticación: dónde mirar' },
    {
      t: 'p',
      md: 'El Esquema Nacional de Seguridad (Real Decreto 311/2022) trata la autenticación en dos medidas del grupo de control de acceso del anexo II, que se ven en la lección `op6m3`: **op.acc.5** «Mecanismo de autenticación (usuarios externos)» y **op.acc.6** «Mecanismo de autenticación (usuarios de la organización)». Las dos se exigen **por dimensiones** (C I T A), así que cada celda se lee con el nivel de esas dimensiones; si tienen niveles distintos, la tabla no dice cuál manda (lección `op6m3`). Su anexo IV define la **autenticación multifactor** como la que usa «dos o más factores» y, al definir «factor de autenticación», dice que «hay 3 tipos»: algo que se sabe, algo que se tiene y algo que se es.',
    },
    {
      t: 'table',
      headers: ['Nivel (C I T A)', 'op.acc.5 (usuarios externos)', 'op.acc.6 (usuarios de la organización)'],
      rows: [
        ['**BAJO**', '+ [R1 o R2 o R3 o R4]', '+ [R1 o R2 o R3 o R4] + R8 + R9'],
        ['**MEDIO**', '+ [R2 o R3 o R4] + R5', '+ [R1 o R2 o R3 o R4] + R5 + R8 + R9'],
        ['**ALTO**', '+ [R2 o R3 o R4] + R5', '+ [R1 o R2 o R3 o R4] + R5 + R6 + R7 + R8 + R9'],
      ],
    },
    {
      t: 'p',
      md: 'Los refuerzos, por su nombre: en las dos medidas, R1 Contraseñas, R3 Certificados, R4 Certificados en dispositivo físico, R5 Registro, R6 Limitación de la ventana de acceso y R7 Suspensión por no utilización; R2 es «Contraseña + OTP» en op.acc.5 y «Contraseña + otro factor de autenticación» en op.acc.6; y op.acc.6 añade **R8 Doble factor para acceso desde o a través de zonas no controladas** y **R9 Acceso remoto (todos los niveles)**, que es lo que ya viste en la VPN (lección `op2m3`). Fíjate en una diferencia: para **usuarios externos**, a partir del nivel MEDIO la contraseña sola (R1) **desaparece del corchete**. Las fuentes de este bloque solo dan los nombres de los refuerzos y la tabla: cuánto deben medir las contraseñas de R1 o qué ventanas fija R6 no está resumido aquí, y tampoco el contenido de op.acc.1 a op.acc.4 (identificación, requisitos de acceso, segregación de funciones y tareas, y gestión de derechos de acceso), ni el texto del artículo 20, «Mínimo privilegio».',
    },
    {
      t: 'check',
      q: {
        q: 'Supón que el Consorcio abre a empresas colaboradoras un servicio cuyas dimensiones C, I, T y A están en nivel MEDIO. ¿Qué admite op.acc.5 como mecanismo de autenticación?',
        choices: [
          'Cualquiera entre R1 y R4, también solo contraseñas, sin requisito de registro',
          'Solo R8, el doble factor desde zonas no controladas',
          'Nada: op.acc.5 solo se aplica a sistemas con alguna dimensión de nivel ALTO',
          'Uno entre R2, R3 y R4, más R5 Registro: la contraseña sola ya no vale',
        ],
        answer: 3,
        explain:
          'La celda de MEDIO de op.acc.5 es «+ [R2 o R3 o R4] + R5»: R1 (solo contraseñas) sale del corchete y se añade el registro. R8 pertenece a op.acc.6, la medida de usuarios de la organización, y op.acc.5 se exige ya desde el nivel BAJO.',
      },
    },
    { t: 'h', text: 'Modelos de control de acceso según NIST' },
    {
      t: 'p',
      md: 'Autenticar dice quién eres; el control de acceso decide qué puedes hacer. La lección `sp4m8` los ordena por quién decide; aquí se bajan a la definición, al mecanismo y a la debilidad que da NIST. En el **control de acceso discrecional** (**DAC**, *Discretionary Access Control*), parte del control queda a la discreción del **propietario** del objeto, que decide quién accede y con qué derechos (glosario de NIST, de la SP 800-192); además, quien recibe acceso puede pasar la información o ceder privilegios (SP 800-53 Rev. 5). La NISTIR 7316 (2006, §2.2.1) explica por qué es débil: conceder lectura es **transitivo**, porque quien lee puede copiar, y es vulnerable a los **troyanos**, que actúan con los permisos de quien los ejecuta. Se implementa sobre todo con **listas de control de acceso** (ACL) y con los bits de propietario, grupo y otros.',
    },
    {
      t: 'p',
      md: 'En el **control de acceso obligatorio** (*mandatory access control*) decide una **autoridad central**, no el propietario, que no puede cambiar los derechos: el ejemplo de NIST es militar, el propietario no puede rebajar algo de *top secret* a *secret* (SP 800-192). Restringe según la **sensibilidad** del recurso, su etiqueta, y la **habilitación formal** (*clearance*) de la persona (SP 800-44 v2), y es una forma de control **no discrecional**. La NISTIR 7316 (§2.2.2) añade un matiz: todo lo que no es DAC es no discrecional, y técnicamente **RBAC** también lo es, aunque muchos textos lo presentan como una tercera política junto a las otras dos.',
    },
    {
      t: 'table',
      headers: ['Modelo', 'Definición (NIST)', 'Mecanismo', 'Lo que hay que recordar'],
      rows: [
        ['**DAC**', 'El propietario decide quién accede y con qué derechos (SP 800-192)', 'ACL; bits de propietario, grupo y otros', 'Lectura transitiva y troyanos (NISTIR 7316 §2.2.1)'],
        ['**Control de acceso obligatorio**', 'Decide una autoridad central; el propietario no puede cambiarlo (SP 800-192)', 'Etiquetas de sensibilidad y habilitación de la persona (SP 800-44 v2)', 'Forma de control no discrecional (SP 800-53 Rev. 5)'],
        ['**RBAC**', 'Permisos asignados a roles y personas asignadas a roles (NISTIR 7316 §3.4.1)', 'Usuarios, roles, permisos, operaciones y objetos', 'Un tercer rol con el permiso conflictivo rompe la separación de funciones (§3.4.5)'],
        ['**ABAC**', 'Decisión según atributos del sujeto, del objeto, del entorno y una política (SP 800-162 §2)', 'PEP, PDP, PIP y PAP', 'Incluye condiciones del entorno (hora, ubicación, nivel de amenaza), independientes del sujeto y del objeto'],
      ],
    },
    {
      t: 'p',
      md: 'La NISTIR 7316 (§3.4) divide **RBAC** (*Role-Based Access Control*) en cuatro modelos. El **núcleo** (*core*) tiene cinco conjuntos (usuarios, roles, permisos, operaciones y objetos); un permiso es una operación sobre un objeto, y las asignaciones de permisos a roles y de personas a roles son de muchos a muchos. El **jerárquico** añade herencia entre roles con un orden parcial. Los dos restantes añaden **separación de funciones**: la **estática** restringe la **asignación** de roles (nadie puede tener a la vez dos roles excluyentes, como cajero y supervisor de cajero), y la **dinámica** restringe su **activación** en una sesión (se pueden tener los roles de cajero y contable, pero no activarlos a la vez), lo que incluye la regla de las dos personas. El modelo de NIST se adoptó como norma ANSI/INCITS **359-2004** (11 de febrero de 2004) y se revisó en **359-2012**; esa norma es de pago y no se ha leído para este bloque, así que sus siglas propias no se usan aquí.',
    },
    {
      t: 'p',
      md: 'El Consorcio ya trabaja de forma parecida a un RBAC con sus grupos del directorio (lección `op5m2`): el grupo global `GG-Nominas` reúne a las personas del área y es miembro del grupo de dominio local `DL-NOM-Lectura`, que es el que tiene el permiso. Dar acceso a alguien es meterle en `GG-Nominas`, no tocar los permisos del recurso. Un ejemplo de separación de funciones, como **supuesto**: si la aplicación de nóminas tuviera un rol para preparar la nómina y otro para aprobarla, una separación estática impediría asignar los dos a la misma persona. Todo esto sirve al **mínimo privilegio**: limitar los privilegios de personas y procesos al mínimo necesario para sus tareas (glosario de NIST, de CNSSI 4009 y SP 800-12r1).',
    },
    {
      t: 'check',
      q: {
        q: 'Una persona tiene asignados los roles de cajero y de contable, pero el sistema le impide activar los dos en la misma sesión. Según la NISTIR 7316, ¿qué modelo RBAC se aplica?',
        choices: [
          'RBAC núcleo, porque en el caso solo intervienen usuarios, roles, permisos y sesiones',
          'RBAC jerárquico, porque contable hereda de cajero',
          'Separación de funciones estática, porque restringe la asignación de roles',
          'Separación de funciones dinámica: restringe la activación de roles en una sesión',
        ],
        answer: 3,
        explain:
          'La NISTIR 7316 §3.4 distingue la separación estática, que actúa sobre la asignación (no podría tener los dos roles), de la dinámica, que actúa sobre la activación en la sesión: puede tenerlos, pero no usarlos a la vez. El caso es justo el ejemplo de NIST de la dinámica. Nada indica herencia entre los roles.',
      },
    },
    {
      t: 'p',
      md: '**ABAC** (*Attribute-Based Access Control*) está en la **SP 800-162** (enero de 2014, con actualizaciones del 2 de agosto de 2019; la edición original figura como retirada). La decisión se toma con los atributos del **sujeto** (una persona o una entidad no personal), los del **objeto** (el recurso), las **condiciones del entorno** (contexto independiente de los dos: hora, día, ubicación, nivel de amenaza) y una **política** escrita en esos atributos (§2). Su arquitectura tiene cuatro piezas (§3): el **PEP** (*Policy Enforcement Point*) aplica la decisión, el **PDP** (*Policy Decision Point*) decide evaluando las políticas, el **PIP** (*Policy Information Point*) es la fuente de atributos y el **PAP** (*Policy Administration Point*) sirve para crear y gestionar las políticas. PDP y PEP tienen aquí el mismo sentido que en la confianza cero de la SP 800-207 (lección `op2m3`): uno decide y el otro aplica. XACML es un ejemplo de marco compatible con ABAC.',
    },
    {
      t: 'check',
      q: {
        q: 'Supón una arquitectura ABAC según la SP 800-162 en la que el directorio del Consorcio entrega al sistema que decide el departamento y el puesto de cada persona. ¿Qué papel cumple el directorio?',
        choices: [
          'PIP, porque es la fuente de atributos',
          'PEP, porque aplica la decisión de acceso',
          'PAP, porque guarda los permisos',
          'PDP, porque evalúa la política',
        ],
        answer: 0,
        explain:
          'La SP 800-162 §3 llama PIP (Policy Information Point) a la fuente de atributos. El PDP decide evaluando las políticas, el PEP aplica la decisión y el PAP sirve para crear y gestionar las políticas; el directorio, en este ejemplo, solo aporta datos.',
      },
    },
    { t: 'h', text: 'Acceso condicional de Microsoft Entra ID' },
    {
      t: 'p',
      md: 'Todo este apartado es **valor del fabricante: Microsoft**, y en el Consorcio es un **supuesto**: hoy no tiene inquilino de Microsoft Entra ID ni correo en la nube, y el estudio de esa migración es el supuesto `op5s1`. El **acceso condicional** es, en palabras de Microsoft, su motor de directivas de confianza cero: reúne **señales**, toma **decisiones** y **aplica** directivas. En su forma más simple son sentencias «si… entonces»: si alguien quiere acceder a tal recurso, debe hacer tal cosa. Dos precisiones de la propia documentación: se aplica **después** de la autenticación del primer factor, y no es la primera defensa contra la denegación de servicio. Las señales son la persona, el grupo o el agente; la ubicación IP; el dispositivo; la aplicación; y el **riesgo**, calculado en tiempo real por ID Protection. Las decisiones son **bloquear el acceso** (*Block access*, la más restrictiva) o **concederlo** con requisitos. Requiere licencia **Microsoft Entra ID P1**; las directivas basadas en riesgo de inicio de sesión y de usuario son de **P2**. Si la licencia caduca, las directivas no se borran ni se desactivan, pero ya no se pueden editar.',
    },
    {
      t: 'table',
      headers: ['Parte de la directiva', 'Qué contiene (valor del fabricante: Microsoft)'],
      rows: [
        ['**Asignaciones y condiciones**', 'Usuarios y grupos; recursos de destino; red (**ubicaciones con nombre**: rangos IPv4/IPv6 o países; por defecto, cualquier ubicación); riesgo de usuario y de inicio de sesión; plataformas del dispositivo; **aplicaciones cliente** (navegador, aplicaciones móviles y de escritorio y, como heredadas, *Exchange ActiveSync clients* y *Other clients*); filtro para dispositivos; flujos de autenticación. La condición «Device state» está en desuso'],
        ['**Controles de concesión**', '*Block access*, o conceder exigiendo MFA, una **intensidad de autenticación**, dispositivo **conforme** (Intune), dispositivo con unión híbrida a Entra, directiva de protección de aplicaciones, cambio de contraseña, corrección del riesgo o condiciones de uso; con «Require all the selected controls» o «Require one of the selected controls»'],
        ['**Controles de sesión**', 'Restricciones aplicadas por la aplicación (Exchange y SharePoint Online), *Conditional Access App Control* (Defender for Cloud Apps), **frecuencia de inicio de sesión** (por defecto, ventana deslizante de **90 días**) y sesión persistente del navegador'],
      ],
    },
    {
      t: 'p',
      md: 'La regla de evaluación que más se olvida: si a un inicio de sesión le aplican varias directivas, **hay que cumplirlas todas** (por ejemplo, MFA en una y dispositivo conforme en otra), y las asignaciones de una misma directiva se combinan como un **Y** lógico. Una deducción de esta lección, no una frase de Microsoft: como hay que cumplirlas todas y bloquear es la decisión más restrictiva, si una directiva que aplica bloquea, el acceso queda bloqueado aunque otra lo conceda con MFA. Otro detalle práctico: quien entra en un grupo o en un rol no queda sujeto a las directivas de ese grupo hasta obtener un **token nuevo**. El control **intensidad de autenticación** (*Require authentication strength*, licencia P1) trae tres intensidades integradas; la de **MFA resistente al *phishing*** admite llave de seguridad FIDO2, Windows Hello para empresas (*Windows Hello for Business*) o credencial de plataforma y autenticación por certificado multifactor. Un inicio de sesión por SMS, una contraseña o un código QR, solos, no cumplen ninguna de las tres.',
    },
    {
      t: 'check',
      q: {
        q: 'En un inquilino de Entra ID (supuesto), a un inicio de sesión le aplican dos directivas: una exige MFA y otra exige un dispositivo marcado como conforme. La persona completa la MFA desde un portátil no conforme. ¿Qué ocurre, según Microsoft?',
        choices: [
          'Entra, porque basta con cumplir una de las directivas que aplican',
          'No entra: hay que cumplir todas las directivas que aplican',
          'Entra, porque la MFA siempre prevalece sobre los requisitos del dispositivo',
          'Depende del orden en que se crearon las directivas',
        ],
        answer: 1,
        explain:
          'La documentación de Microsoft dice que, si aplican varias directivas, hay que cumplirlas todas («all applicable policies must be satisfied»). La opción de «basta con una» confunde las directivas con la opción «Require one of the selected controls», que funciona dentro de una sola directiva. No hay orden de creación ni prioridad de la MFA.',
      },
    },
    { t: 'h', text: 'Desplegar con cuidado y directivas recomendadas' },
    {
      t: 'p',
      md: 'Microsoft insiste en desplegar con cuidado, porque una directiva de bloqueo mal hecha puede dejar fuera a toda la organización. Las herramientas: el **modo solo informe** (*report-only*), en el que las directivas se evalúan pero **no se aplican**, para medir su impacto; y la herramienta **What If**, que simula un inicio de sesión y muestra qué directivas aplicarían. La red de seguridad son las **cuentas de acceso de emergencia**: al menos dos, **solo en la nube**, con el dominio `*.onmicrosoft.com`, ni federadas ni sincronizadas, con el rol Global Administrator asignado de forma activa permanente, protegidas con un método **sin contraseña y resistente al *phishing*** (una *passkey* FIDO2 o la autenticación por certificado), **excluidas** de las directivas que bloquean o restringen y probadas periódicamente, por ejemplo cada trimestre. Las directivas en solo informe no necesitan esa exclusión.',
    },
    {
      t: 'p',
      md: 'Entre las directivas que Microsoft recomienda a todos está **bloquear la autenticación heredada**, que no admite MFA: según su documentación, más del **97 %** de los ataques de relleno de credenciales y más del **99 %** de los de *password spray* la usan. Quien no tenga licencia de acceso condicional puede activar los **valores predeterminados de seguridad** (*security defaults*), pensados para el nivel gratuito, que entre otras cosas exigen registrar MFA y bloquean la autenticación heredada. Y una pieza que cambia cómo dura una sesión: la **evaluación continua de acceso** (CAE, *continuous access evaluation*). Sin ella, un token de acceso dura por defecto **una hora**; con ella, servicios como Exchange Online, SharePoint Online y Teams reciben casi en tiempo real **eventos críticos** (cuenta borrada o deshabilitada, contraseña cambiada o restablecida, tokens revocados por un administrador, riesgo de usuario alto, cambio de ubicación de red), y por eso los tokens de una sesión con CAE pueden durar hasta **28 horas**.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Supuesto: un punto de partida para el Consorcio en la nube',
      md: 'Ejemplo de razonamiento, no diseño del Consorcio, siguiendo la plantilla «Secure foundation» que Microsoft propone como base: (1) **bloquear la autenticación heredada**; (2) **MFA para las cuentas de administración** y para los portales de administración, mejor con la intensidad resistente al *phishing*, que apunta en la misma dirección que la resistencia al *phishing* de NIST; (3) **MFA para todos**; (4) **proteger el registro** de la información de seguridad. Cada directiva arranca en **solo informe**, se comprueba con **What If** y, cuando ya bloquea o restringe, excluye el grupo de las **cuentas de emergencia**. Las medidas op.acc.5 y op.acc.6 del ENS siguen aplicándose igual: el acceso condicional puede ser una de las herramientas para cumplirlas (lectura de esta lección), pero no las sustituye. El diseño completo, con método de identidad híbrida incluido, se hace en el supuesto `op5s1`.',
    },
    {
      t: 'check',
      q: {
        q: 'Un administrador va a activar en un inquilino de Entra ID (supuesto) una directiva que bloquea el acceso desde fuera de las ubicaciones con nombre. ¿Qué recomienda Microsoft antes de aplicarla?',
        choices: [
          'Aplicarla directamente a todos, incluidas las cuentas de emergencia, para no dejar huecos',
          'Ponerla en solo informe, simular con What If y excluir las cuentas de acceso de emergencia',
          'Desactivar primero la MFA, para que el bloqueo no se sume a otros requisitos',
          'Asignarla solo a las cuentas de emergencia para probarla con ellas antes que con nadie',
        ],
        answer: 1,
        explain:
          'Microsoft pide probar el bloqueo en modo solo informe, que evalúa sin aplicar, usar What If para simular inicios de sesión y excluir las cuentas de emergencia de las directivas que bloquean o restringen. Incluirlas o probar con ellas es justo lo que puede dejar el inquilino sin administración, y quitar la MFA no tiene relación con el bloqueo.',
      },
    },
  ],
  quiz: [
    {
      id: 'op5m5q1',
      domain: 'Identidad corporativa',
      prompt:
        'Según la NIST SP 800-63B-4, ¿qué longitud mínima de contraseña hay que exigir si la contraseña es el único factor de autenticación, y cuál si solo se usa dentro de MFA?',
      choices: [
        '15 caracteres como factor único y 8 si va dentro de MFA',
        '8 caracteres en los dos casos, con reglas de composición',
        '12 caracteres en los dos casos y cambio cada 90 días',
        '64 caracteres como factor único y 15 dentro de MFA',
      ],
      answer: 0,
      explain:
        "La SP 800-63B-4 distingue dos usos. Si se puede acceder solo con contraseña, exige al menos 15 caracteres. Si siempre forma parte de MFA, permite bajar el mínimo hasta 8. La organización puede exigir más.",
      choiceExplanations: [
        "Comprueba si existe alguna vía de acceso con la contraseña como único factor. En ese caso rige el mínimo de 15. La excepción de 8 requiere que siempre se combine con otro factor.",
        "Ocho caracteres pueden bastar dentro de MFA. Imponer tipos de caracteres no compensa una longitud insuficiente cuando se usa solo la contraseña.",
        "Los 12 caracteres de una política interna no fijan el mínimo de la guía. Además, NIST desaconseja la caducidad rutinaria y exige cambiar la contraseña si hay indicios de compromiso.",
        "El 64 se refiere a la longitud que se recomienda admitir como mínimo para el límite superior. Poder elegir una frase de 64 caracteres no obliga a todo el personal a escribir una tan larga.",
      ],
    },
    {
      id: 'op5m5q2',
      domain: 'Identidad corporativa',
      prompt:
        'Una organización quiere enviar los códigos de su segundo factor por SMS. Según la NIST SP 800-63B-4, ¿qué implica?',
      choices: [
        'Está prohibido en cualquier nivel de garantía: el SMS SHALL NOT usarse como segundo factor',
        'Es lo mismo que enviarlo por correo electrónico, que la guía también admite como fuera de banda',
        'Es un autenticador restringido: requiere alternativa no restringida, aviso de riesgos y un plan para dejarlo',
        'Es resistente al phishing si el código caduca en 10 minutos y se teclea en la misma sesión',
      ],
      answer: 2,
      explain:
        "La SP 800-63B-4 clasifica el uso de la red telefónica pública para autenticación fuera de banda como restringido. Su aceptación requiere evaluar y asumir los riesgos y prever cómo sustituirlo.",
      choiceExplanations: [
        "Una prohibición absoluta impediría ofrecer SMS incluso junto a métodos alternativos. La guía permite su uso con condiciones y exige valorar el riesgo.",
        "Aunque ambos mensajes llegan a otro buzón o dispositivo, NIST excluye el correo electrónico de la autenticación fuera de banda. Un aviso por correo tiene otra finalidad.",
        "Hay que ofrecer una alternativa sin esa restricción que satisfaga el nivel requerido, informar del riesgo y documentar la transición por si el método deja de admitirse.",
        "La caducidad limita el tiempo útil de un código. La resistencia al phishing exige además una vinculación verificable con el servicio o el canal de autenticación.",
      ],
    },
    {
      id: 'op5m5q3',
      domain: 'Identidad corporativa',
      prompt:
        'Un sistema necesita AAL3 según la NIST SP 800-63B-4. ¿Cuál de estos autenticadores no puede usarse?',
      choices: [
        'Una llave de seguridad con la clave privada no exportable y validación FIPS 140 de nivel 1',
        'Un autenticador criptográfico multifactor resistente al phishing',
        'Un autenticador criptográfico de un factor, con clave no exportable, acompañado de una contraseña',
        'Una passkey sincronizada entre los distintos dispositivos de la persona',
      ],
      answer: 3,
      explain:
        "Busca una incompatibilidad expresa. AAL3 exige una clave privada no exportable y protección mediante hardware. La sincronización entre dispositivos requiere poder exportar la clave y queda excluida por la SP 800-63B-4, apartado 2.3.",
      choiceExplanations: [
        "El nivel 1 global de FIPS 140 es el mínimo de validación indicado. Esa característica por sí sola no acredita AAL3, pero tampoco descarta una llave que reúna las demás condiciones.",
        "Un autenticador multifactor resistente al phishing puede servir si cumple también los requisitos de protección de la clave y validación. La pregunta pide el caso incompatible en todo supuesto.",
        "La contraseña puede aportar el segundo factor junto al autenticador criptográfico. Hay que comprobar además la resistencia al phishing y el resto de requisitos de AAL3.",
        "La distinción importante es si la clave privada puede salir de su dispositivo. La exclusión afecta a las claves sincronizables, no a todas las credenciales de acceso sin contraseña.",
      ],
    },
    {
      id: 'op5m5q4',
      domain: 'Identidad corporativa',
      prompt:
        'Con los valores por defecto de la RFC 6238 (X = 30 s, T0 = 0), ¿qué valor de T corresponde a la hora Unix 1 800 000 059?',
      choices: [
        '60 000 001, porque la división se redondea hacia abajo',
        '60 000 002, porque se redondea al entero más cercano',
        '1 800 000 059, porque TOTP usa directamente la hora Unix',
        '30 000 000, porque el paso por defecto es de 60 s',
      ],
      answer: 0,
      explain:
        "La RFC 6238 cuenta intervalos completos. T = ⌊(tiempo Unix − T0) / X⌋. Al dividir 1 800 000 059 entre 30 se obtienen 60 000 001 intervalos y sobran 29 segundos. Falta un segundo para pasar al contador siguiente.",
      choiceExplanations: [
        "Puedes comprobarlo multiplicando 60 000 001 por 30. El resultado es 1 800 000 030, el inicio del intervalo que contiene el instante de la pregunta.",
        "El resto de 29 segundos invita a redondear hacia arriba. Ese contador comenzaría en 1 800 000 060, todavía en el futuro.",
        "La hora Unix está en segundos. El contador mide cuántos pasos de duración X han transcurrido desde T0. Solo coincidirían numéricamente con pasos de un segundo y origen cero.",
        "Con ventanas de un minuto se contarían 30 000 000 intervalos completos. El enunciado fija ventanas de medio minuto, por lo que hay que usar 30 como divisor.",
      ],
    },
    {
      id: 'op5m5q5',
      domain: 'Identidad corporativa',
      prompt: '¿Qué afirmación sobre WebAuthn y las claves de acceso es correcta?',
      choices: [
        'La versión vigente es la Level 4, que es Recommendation desde septiembre de 2026',
        'En WebAuthn Level 3 una passkey es una credencial detectable, y «resident key» está en desuso',
        'Una credencial WebAuthn sirve en cualquier dominio, y por eso es cómoda de usar en varios sitios',
        'La prueba de presencia (un toque) es una forma de verificación del usuario',
      ],
      answer: 1,
      explain:
        "El glosario de WebAuthn Level 3 denomina passkey a una credencial detectable por el cliente. La terminología anterior persiste en nombres de la API por compatibilidad. Distingue el nombre de una propiedad del término recomendado en documentación.",
      choiceExplanations: [
        "El 15 de septiembre de 2026 se publicó el primer borrador público de Level 4. En la cabecera del W3C figura como borrador, mientras que Level 3 es recomendación desde el 25 de agosto de 2026.",
        "Una credencial detectable permite al cliente ofrecer la cuenta correspondiente al servicio. Los nombres heredados que contienen resident siguen apareciendo en la API.",
        "Sincronizar una clave entre dispositivos facilita usarla para el mismo servicio. La credencial sigue vinculada al identificador de la parte que confía en ella, conocido como RP ID.",
        "Tocar una llave puede confirmar que hay alguien presente. Para verificar al usuario hace falta una comprobación adicional, por ejemplo un PIN local o una verificación biométrica.",
      ],
    },
    {
      id: 'op5m5q6',
      domain: 'Identidad corporativa',
      prompt:
        'Según la NISTIR 7316, ¿qué diferencia hay entre la separación de funciones estática y la dinámica en RBAC?',
      choices: [
        'La estática se aplica a los objetos y la dinámica a las operaciones',
        'La estática es la del control de acceso obligatorio y la dinámica la de ABAC',
        'La estática restringe la asignación de roles y la dinámica su activación dentro de una sesión',
        'No hay diferencia: son dos nombres de la herencia entre roles',
      ],
      answer: 2,
      explain:
        "Pregunta en qué momento se impone la incompatibilidad. La separación estática impide asignar ciertos roles a la misma persona. La dinámica puede permitir que los tenga y restringe cuáles activa juntos en una sesión.",
      choiceExplanations: [
        "Un objeto puede ser una factura y una operación, aprobarla. Ambos forman parte del permiso. La separación de funciones se ocupa de quién reúne o ejerce esos permisos.",
        "RBAC admite ambos tipos de restricción. Para distinguirlos basta examinar las asignaciones y las sesiones, sin cambiar a otro modelo de acceso.",
        "Imagina dos roles incompatibles, caja y supervisión. Con separación estática no puedes tener ambos. Con separación dinámica podrías tenerlos asignados y activar solo uno por sesión.",
        "La herencia explica cómo un rol recibe permisos de otro. La separación de funciones restringe combinaciones que provocarían un conflicto de intereses.",
      ],
    },
    {
      id: 'op5m5q7',
      domain: 'Identidad corporativa',
      prompt:
        'En la arquitectura ABAC de la NIST SP 800-162, ¿qué componente sirve para crear y gestionar las políticas?',
      choices: [
        'El PEP',
        'El PIP',
        'El PDP',
        'El PAP',
      ],
      answer: 3,
      explain:
        "En ABAC conviene distinguir cuatro tareas. El PAP administra la regla, el PIP aporta información, el PDP decide y el PEP hace efectiva la decisión. Si cambia la regla escrita, busca la función de administración.",
      choiceExplanations: [
        "El PEP puede impedir que se abra un expediente tras recibir una denegación. Aplicar esa decisión es distinto de redactar la política.",
        "El PIP proporciona atributos, por ejemplo el departamento de una persona. Cambiar un dato de personal no modifica la norma que exige pertenecer a un departamento.",
        "El PDP evalúa la petición con las políticas y los atributos disponibles. Su producto es una decisión para esa petición.",
        "El PAP es la interfaz de administración. Aquí se crearía, por ejemplo, la regla que limita la consulta de nóminas al personal autorizado.",
      ],
    },
    {
      id: 'op5m5q8',
      domain: 'Identidad corporativa',
      prompt:
        'Sobre el acceso condicional de Microsoft Entra ID (valor del fabricante), ¿qué afirmación es correcta?',
      choices: [
        'Una directiva en modo solo informe bloquea los accesos, pero sin avisar a la persona',
        'Las cuentas de acceso de emergencia deben estar sincronizadas desde el directorio local, para que sigan sus mismas directivas',
        'Se evalúa antes de cualquier autenticación y es la primera defensa contra la denegación de servicio',
        'Requiere licencia P1, y las directivas basadas en riesgo de inicio de sesión y de usuario requieren P2',
      ],
      answer: 3,
      explain:
        "Microsoft sitúa el acceso condicional general en Entra ID P1. Si la directiva depende del riesgo de inicio de sesión o de usuario, incorpora ID Protection, una función de P2. Comprueba qué señal usa la regla antes de elegir la licencia.",
      choiceExplanations: [
        "El modo solo informe permite estudiar qué habría ocurrido. Un resultado que predice un bloqueo no significa que esa política lo haya aplicado.",
        "La recomendación de Microsoft es mantener las cuentas de emergencia en la nube y sin dependencia del directorio local. Así se preserva una vía de recuperación si falla la infraestructura local.",
        "La evaluación de acceso condicional se produce después de la autenticación del primer factor. La protección inicial frente a una denegación de servicio corresponde a otros controles.",
        "Una regla general y otra que depende del riesgo pueden parecer idénticas al usuario. El requisito adicional de P2 procede de la señal de riesgo que aporta ID Protection.",
      ],
    },
  ],
};
