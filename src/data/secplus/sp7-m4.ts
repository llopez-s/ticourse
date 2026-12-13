import type { Module } from '../../lib/types';

/**
 * sp7m4 — Vectores e indicadores nuevos (optional SY0-801 complement).
 * Based on the pre-launch draft objectives (v2.0): 2.3, 2.5 and 5.6.
 * Original wording; fictional examples only, no new Halden canon facts.
 */
export const SP7M4: Module = {
  id: 'sp7m4',
  sectionId: 'sp7',
  title: 'Vectores e indicadores nuevos',
  minutes: 20,
  objectives: [
    'Reconocer los vectores de mensaje, imagen y navegador que el borrador del SY0-801 nombra de forma explícita: RCS, collaboration tools, QR codes, CAPTCHA, extensions y session tokens',
    'Explicar qué son las living-off-the-land tools y por qué el indicador es el comportamiento, no el fichero',
    'Describir los vectores signal-based (Bluetooth, RF y NFC) y el hábito de defensa que corresponde a cada uno',
    'Interpretar indicadores como quishing, deepfake, impossible travel, concurrent sessions, log manipulation y MFA bypass',
    'Guiar un caso de quishing paso a paso desde el punto de vista de quien defiende',
    'Relacionar BEC y el personnel behavior risk scoring con la formación de concienciación',
  ],
  blocks: [
    {
      t: 'callout',
      kind: 'warn',
      title: 'Fuera del SY0-701 · novedad del SY0-801',
      md: 'Esta lección forma parte del **complemento opcional sobre el SY0-801**. La preparación principal de Alertópolis sigue el SY0-701. El complemento resume cambios seleccionados de los **objetivos del SY0-801 publicados por CompTIA (v2.0)**. Leer la lección suma XP y progreso. Sus comprobaciones son opcionales y se quedan en la lección, fuera de la prueba de nivel, los jefes y el simulacro del SY0-701. Material independiente, sin afiliación con CompTIA.',
    },
    {
      t: 'p',
      md: 'Las lecciones del Dominio 2 te dieron el catálogo clásico de **threat vectors** y de **indicators of malicious activity**. Según el borrador de objetivos del 801, el catálogo crece en tres sitios: el vector se vuelve más concreto (ya no basta «mensajes», se nombran RCS y las herramientas de colaboración), aparecen superficies que antes se daban por supuestas (el navegador y, bajo la etiqueta *signal-based*, Bluetooth, RF y NFC; el 701 ya tocó el Bluetooth (`sp2m2`), las tarjetas RFID/NFC (`sp1m4`) y el RFID cloning (`sp2m7`)) y entran indicadores que hablan de **identidad y confianza** más que de malware. Para cada novedad vas a ver tres cosas: qué es, cómo se reconoce y qué hábito o control la frena.',
    },
    { t: 'h', text: 'Mensajes, imágenes y herramientas de colaboración' },
    {
      t: 'p',
      md: 'Dentro de los vectores **message-based**, además del correo, **SMS** y mensajería instantánea, el borrador nombra **Rich Communication Services (RCS)**, el sucesor del SMS en muchos móviles: admite imágenes, grupos y enlaces enriquecidos, así que un engaño por RCS se ve más «real» que un SMS plano. También nombra las **collaboration tools** (chats de equipo, canales compartidos, videollamadas): el mensaje llega desde una plataforma que la persona considera interna y por eso baja la guardia. El indicador común es un mensaje inesperado, con urgencia, que empuja a salir del canal para abrir un enlace o a saltarse un procedimiento. El hábito de defensa es tratar un chat interno con la misma desconfianza que el correo, verificar por otro canal las peticiones inusuales y restringir qué invitados externos pueden escribir en los canales.',
    },
    {
      t: 'p',
      md: 'Los vectores **image-based** incluyen los **QR codes**, el **embedded content** (imágenes o bloques incrustados en un mensaje que cargan contenido remoto o esconden un enlace) y el **CAPTCHA**. Un código QR es una URL que tus ojos no pueden leer, así que el filtro de enlaces del correo puede no verla si va en una imagen, y la persona no la inspecciona antes de escanearla. El CAPTCHA entra como señuelo: una página falsa imita la comprobación de «no soy un robot» para dar apariencia de legitimidad o para pedir un gesto extraño al usuario. Regla práctica: un CAPTCHA legítimo se resuelve dentro de la página (marcar una casilla, elegir imágenes); si te pide copiar un texto, pegarlo en una ventana del sistema o ejecutar algo, es un engaño.',
    },
    {
      t: 'check',
      q: {
        optional: true,
        q: 'An employee receives a chat message in the company collaboration platform from an external guest who joined a shared channel. The message uses an urgent tone and asks her to open a document through a link outside the platform. What is the BEST first reaction?',
        choices: [
          'Open the link, because the platform is internal and therefore trusted',
          'Reply in the channel asking the guest to confirm that the link is safe before anyone opens it',
          'Disable the platform notifications for the channel',
          'Verify the request through a separate, known channel, and report it',
        ],
        answer: 3,
        explain:
          'A collaboration tool is a message-based vector, and guests in shared channels do not inherit the trust of internal staff. Verifying out of band and reporting is the habit that breaks the attack. Asking the sender to resend through the same channel proves nothing, and muting notifications hides the problem instead of handling it.',
      },
    },
    { t: 'h', text: 'El navegador: extensions, cookies y session tokens' },
    {
      t: 'p',
      md: 'Los vectores **browser-based** del borrador son las **extensions**, el **JavaScript**, los **password managers**, las **cookies** y los **session tokens**. Piensa en el navegador como un sistema operativo pequeño donde la persona ya está autenticada en todo. Una extensión maliciosa, o una legítima que cambia de manos y recibe una actualización hostil, puede leer lo que ves en cada página. Los **session tokens** son la prueba de que ya iniciaste sesión: quien los copia puede hacerse pasar por ti **sin conocer tu contraseña ni pasar de nuevo por el MFA**, que es justo el atractivo para el atacante. El **JavaScript** de una página corre con los permisos de esa página y puede leer lo que muestra; las **cookies** de sesión se protegen con tres atributos: *Secure* (solo viajan por HTTPS), *HttpOnly* (el JavaScript no puede leerlas) y *SameSite* (limita que se envíen desde otros sitios). Un password manager concentra las credenciales, así que protegerlo con una clave maestra fuerte, MFA y un navegador actualizado importa más que en cualquier otra aplicación.',
    },
    {
      t: 'p',
      md: 'Los indicadores de este vector son extensiones que nadie instaló a propósito, permisos desmedidos («leer y cambiar todos tus datos en todos los sitios»), sesiones que continúan desde un dispositivo o lugar distinto del habitual y sitios que piden volver a iniciar sesión sin motivo. Los controles: allowlist de extensiones gestionada por la organización, caducidad corta de las sesiones y reautenticación para acciones sensibles, cookies con los atributos Secure, HttpOnly y SameSite activados, cerrar sesión en equipos compartidos y revocar los tokens de una cuenta en cuanto haya sospecha.',
    },
    { t: 'h', text: 'Endpoint: living-off-the-land' },
    {
      t: 'p',
      md: 'En los vectores **endpoint-based** (workstations, servidores, tablets, dispositivos móviles) el borrador lista **trusted devices** (equipos que la organización ya da por fiables, y por eso sus acciones levantan menos sospechas) y **built-in tools**, entre ellas las **living-off-the-land tools**. La idea es sencilla y contraintuitiva: el atacante no trae malware propio, sino que usa herramientas que ya vienen con el sistema (intérpretes de comandos, utilidades de administración, planificadores de tareas). Como esas herramientas están firmadas y son legítimas, el antivirus basado en firmas no tiene nada que marcar. Un **fileless malware** vive en memoria y encaja con esta idea, pero la técnica es más amplia que el malware sin fichero.',
    },
    {
      t: 'p',
      md: 'Aquí el indicador no es un hash ni un nombre de archivo, sino el **comportamiento**: una herramienta de administración lanzada por un proceso que nunca debería lanzarla, a una hora rara, con parámetros que ofuscan su contenido, desde la cuenta de un usuario que no es administrador. El control es **baseline + telemetría**: saber qué hace normalmente cada herramienta, registrar la línea de comandos de los procesos, restringir qué herramientas puede usar cada rol (**least privilege**, listas de aplicaciones permitidas) y alertar sobre las combinaciones raras, no solo sobre ficheros.',
    },
    { t: 'h', text: 'Vectores signal-based' },
    {
      t: 'p',
      md: 'El grupo **signal-based** del borrador reúne **Bluetooth**, **radio frequency (RF)** y **near-field communications (NFC)**. No hay cable ni enlace que hacer clic: el atacante necesita estar físicamente cerca (o tener una antena potente) y explotar un emparejamiento débil, una señal sin autenticar o una tarjeta que acepta cualquier lector. En un puerto, donde conviven mandos de grúa por radio, tarjetas de acceso y móviles con auriculares, la superficie es real. Indicadores: dispositivos emparejados que el usuario no reconoce, interferencias o pérdidas de control sin causa, lecturas de tarjeta registradas fuera de su puerta habitual. Hábitos y controles: desactivar Bluetooth y NFC cuando no se usan, no aceptar emparejamientos inesperados, exigir autenticación y cifrado en los enlaces de radio de los sistemas de control y usar credenciales con challenge-response en lugar de identificadores estáticos.',
    },
    {
      t: 'table',
      headers: ['Vector / ataque', 'Indicador', 'Control principal'],
      rows: [
        ['RCS o collaboration tools como canal de engaño', 'Mensaje urgente e inesperado, enlace que saca de la plataforma', 'Verificar por otro canal; limitar invitados externos'],
        ['QR codes (quishing)', 'Código impreso o pegado sobre otro, destino que pide credenciales', 'Previsualizar la URL, formación, MFA resistente al phishing'],
        ['Browser extensions', 'Extensión no solicitada, permisos desmedidos', 'Lista de extensiones permitidas y gestionadas'],
        ['Session tokens robados', 'Sesión activa desde dispositivo o lugar nuevo sin nuevo MFA', 'Caducidad corta, reautenticación, revocación de tokens'],
        ['Living-off-the-land tools', 'Herramienta legítima con parámetros y padre inusuales', 'Baseline, registro de línea de comandos, allowlisting'],
        ['Bluetooth, RF, NFC', 'Emparejamientos desconocidos, lecturas fuera de lugar', 'Desactivar si no se usa, cifrado y autenticación del enlace'],
        ['Deepfake de voz o vídeo', 'Petición excepcional que no admite verificación habitual', 'Contraseña verbal acordada, callback a un número conocido'],
        ['Impossible travel', 'Dos accesos válidos en lugares inalcanzables en ese tiempo', 'Revocar sesiones, restablecer credenciales, acceso condicional'],
        ['Log manipulation', 'Huecos, horas incoherentes o borrados en los registros', 'Logs enviados a un SIEM aparte, inmutables y con hora sincronizada'],
      ],
    },
    { t: 'h', text: 'Indicadores: quishing, deepfake y señales de identidad' },
    {
      t: 'p',
      md: 'En los ataques de ingeniería social el borrador nombra **quishing** (phishing cuyo señuelo es un código QR) y **deepfake**, que son lo nuevo respecto al 701, junto a **impersonation**, que ya conocías. Un deepfake es audio, imagen o vídeo generados o alterados para imitar a una persona real. El deepfake no cambia el patrón (autoridad, urgencia, secreto) sino su credibilidad: ya no basta con reconocer la voz de la directora. Lo que lo delata es lo que pide, no cómo suena: una acción excepcional, fuera del proceso, que se resiste a la verificación. El control es de proceso: una segunda vía de confirmación acordada de antemano, doble aprobación de pagos y cambios sensibles, y una cultura donde comprobar no sea una falta de respeto.',
    },
    {
      t: 'p',
      md: 'Entre los **indicators of compromise** hay dos que ya trabajaste en la lección de malware e indicadores (`sp2m6`) y un tercero que amplía otro que ya conoces; el 801 no los inventa, los pone junto a quishing y deepfake. **Impossible travel**: dos inicios de sesión correctos desde lugares que no se pueden recorrer en el tiempo que separa los eventos; la lectura más probable es que alguien más usa una credencial o un token, aunque una VPN o un proxy corporativo pueden producir falsos positivos que se descartan con contexto. **Concurrent sessions**: la misma cuenta activa a la vez en dos sitios incompatibles con un único usuario. **Log manipulation**: amplía los «missing logs» de `sp2m6` con la idea de edición deliberada de la evidencia; el atacante borra o edita registros para ocultar su paso, y se delata por huecos de tiempo, entradas fuera de orden, un servicio de logging detenido o un tamaño de fichero que no cuadra. La defensa es sacar los logs del equipo comprometido casi en tiempo real hacia un almacén de solo escritura. El borrador también lista **MFA bypass** como ataque a credenciales: ya no se roba la contraseña, se roba el segundo factor ya validado (un token de sesión) o se agota al usuario con peticiones hasta que acepta una. Resistir exige factores resistentes al phishing y límites en las notificaciones push.',
    },
    {
      t: 'check',
      q: {
        optional: true,
        q: 'A cloud identity log shows a successful sign-in for one account from a city on one continent. Eleven minutes later the same account signs in successfully from a city on another continent, and no MFA prompt appears for the second event. What is the MOST likely explanation and best immediate action?',
        choices: [
          'The user traveled quickly between the two cities; no action is needed',
          'A stolen token or credential is in use; revoke sessions and reset credentials',
          'The log clock is out of sync; restart the logging service and ignore the alert',
          'The user enabled a corporate VPN; close the alert as a false positive',
        ],
        answer: 1,
        explain:
          'Two valid sign-ins that cannot be physically reached in the elapsed time are the classic impossible travel pattern, and the missing MFA prompt hints at a reused token. A VPN can explain some cases, but it should be confirmed with context before closing the alert, not assumed.',
      },
    },
    { t: 'h', text: 'Escenario guiado: un cartel con un QR en una garita' },
    {
      t: 'p',
      md: 'Imagina este caso ficticio en la Autoridad Portuaria de Halden. Alguien pega un cartel junto a una garita de acceso: «Escanea para consultar el estado de tu trámite». El código lleva a una página con el aspecto del acceso web de la Autoridad Portuaria que pide usuario, contraseña y el código del segundo factor. El defensor lo trabaja así.',
    },
    {
      t: 'list',
      ordered: true,
      items: [
        '**Detectar.** Un conductor avisa de que el cartel «estaba pegado encima de otro». Es la señal humana más valiosa: se registra como incidente aunque nadie haya perdido nada todavía.',
        '**Contener lo físico.** Se retira el cartel, se conserva como prueba y se revisa el CCTV de la zona para saber cuándo apareció y si hay más carteles en otras garitas.',
        '**Analizar el destino sin escanearlo con un móvil de trabajo.** El equipo de seguridad decodifica el QR en un entorno aislado y lee la URL. Marca de alarma: un dominio que se parece al real pero no lo es, o un acortador que oculta el destino.',
        '**Buscar víctimas.** Se cruzan los registros del proxy y del DNS con ese dominio para saber quién lo visitó, y los de autenticación para ver si alguna cuenta inició sesión poco después desde un lugar nuevo.',
        '**Cerrar la puerta.** Se bloquea el dominio, se obliga a cambiar la credencial y se revocan los session tokens de las cuentas que introdujeron sus datos (las que solo visitaron la página se vigilan). Si el atacante reenvió el segundo factor en tiempo real, solo la revocación corta el acceso.',
        '**Aprender.** Se avisa a quienes usan esa entrada por los canales oficiales, se añaden controles para inspeccionar las garitas y se pasa a MFA resistente al phishing, que no se deja engañar por una página falsa.',
      ],
    },
    {
      t: 'p',
      md: 'Antes de las comprobaciones, el caso del cartel contado en cuatro minutos.',
    },
    {
      t: 'video',
      title: 'Un cartel con un código',
      youtube: 'kOotP93kQn8',
      poster: 'videos/vectores-nuevos-poster.png',
      transcript: 'videos/vectores-nuevos-transcript.txt',
    },
    {
      t: 'check',
      q: {
        optional: true,
        q: 'After removing a fake QR poster from a gate, the analyst finds that several drivers entered their credentials on the look-alike login page. Which action BEST limits the damage for those accounts?',
        choices: [
          'Send a reminder email asking all drivers not to scan unknown QR codes in the future',
          'Only block the look-alike domain at the web proxy and keep monitoring the logs',
          'Reset the credentials and revoke active sessions and tokens for those accounts',
          'Wait until the affected accounts show suspicious activity before acting',
        ],
        answer: 2,
        explain:
          'Blocking the domain stops new victims but does nothing for credentials and tokens that were already captured. Resetting passwords and revoking sessions is what cuts the attacker off. Awareness messages are useful afterwards, not as the containment step.',
      },
    },
    {
      t: 'check',
      q: {
        optional: true,
        q: 'During an investigation, an analyst notices that a legitimate, signed administration utility ran at an unusual hour, launched by a document-reader process, with an obfuscated argument. No unknown file was found on disk. Which concept does this BEST describe?',
        choices: [
          'A zero-day in the utility',
          'A rogue device on the network',
          'A watering hole attack',
          'Living-off-the-land tool abuse',
        ],
        answer: 3,
        explain:
          'The attacker used a tool that was already on the system, so no new file exists to detect. The anomaly is in the parent process, the time and the arguments, which is the behavior-based indicator of living-off-the-land activity.',
      },
    },
    { t: 'h', text: 'BEC y personnel behavior risk scoring en la formación' },
    {
      t: 'p',
      md: 'El apartado de concienciación del borrador (5.6) incluye **business email compromise (BEC)** entre los temas de formación habituales, junto a ingeniería social, gestión de credenciales, teletrabajo, BYOD, soportes extraíbles y **situational awareness**. Ya viste el BEC en Dominio 2 como ataque; aquí se plantea como tema que hay que enseñar: el patrón es una petición creíble de pago o de cambio de datos bancarios que parece venir de un directivo o de un proveedor, y lo que lo frena no es un filtro sino un procedimiento (doble aprobación, devolución de llamada a un número ya registrado, nada de cambios de cuenta por correo).',
    },
    {
      t: 'p',
      md: 'Para medir si la formación funciona, el borrador menciona **metrics**, **managerial reports** y el **personnel behavior risk scoring**: una puntuación de riesgo por persona o por grupo basada en conductas observables, como hacer clic en simulacros de phishing, reportar mensajes sospechosos, completar la formación o infringir políticas. Bien usada, sirve para dirigir **targeted training** a quien más lo necesita. Mal usada, castiga y desincentiva reportar. Tres precauciones: puntuar conductas y no personalidades, usar los datos para formar y no para sancionar sin más, y respetar la privacidad y la normativa laboral y de protección de datos.',
    },
    {
      t: 'check',
      q: {
        optional: true,
        q: 'A security team wants to use a personnel behavior risk scoring program to reduce phishing incidents. Which approach is the MOST appropriate?',
        choices: [
          'Publish a ranking of the highest-risk employees to motivate them to improve',
          'Use observed behaviors to assign targeted training and report aggregated trends',
          'Automatically dismiss anyone who fails two phishing simulations in a quarter',
          'Score employees only on how fast they complete their training modules',
        ],
        answer: 1,
        explain:
          'Behavior-based scores are most useful to steer targeted training and to feed aggregated managerial reports. Public rankings and automatic dismissals punish people and discourage reporting, and completion speed alone says little about real risk.',
      },
    },
    {
      t: 'callout',
      kind: 'tip',
      title: 'Cómo estudiar estas novedades',
      md: 'Si te presentas al SY0-701, esta lección no sustituye nada: es un mapa de lo que viene. Lo útil para ambos exámenes es el método: ante cualquier vector nuevo pregúntate **qué es, qué rastro deja y qué hábito o control lo frena**. Esta lección solo recoge lo que el borrador añade o refuerza en el 2.3; los demás vectores que nombra (como los dispositivos IoT) siguen siendo materia del 701, en las lecciones del Dominio 2. Y recuerda que las fuentes pueden cambiar: contrasta siempre con el listado de objetivos oficial vigente de CompTIA.',
    },
    {
      t: 'callout',
      kind: 'tip',
      title: 'Tarea breve',
      md: 'Escribe la primera comprobación que harías ante un QR sospechoso y ante una llamada con la voz de tu directora, y por qué canal.',
    },
    {
      t: 'links',
      title: 'Complementa',
      items: [
        { label: 'Objetivos del SY0-801 publicados por CompTIA (v2.0)', href: 'https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/efe4d00ab0b7980a594b83edf67db802/CompTIA_Security__SY0-801_Exam_Objectives__2.0_.pdf' },
        { label: 'Actores de amenaza y motivaciones', href: '/learn/sp2m1' },
        { label: 'Vectores de amenaza y superficie de ataque', href: '/learn/sp2m2' },
        { label: 'Ingeniería social', href: '/learn/sp2m3' },
        { label: 'Malware e indicadores de actividad maliciosa', href: '/learn/sp2m6' },
        { label: 'Ataques de red, aplicación, criptográficos y de contraseña', href: '/learn/sp2m7' },
      ],
    },
  ],
  quiz: [
    {
      id: 'sp7m4q1',
      domain: 'Threats, Vulnerabilities & Mitigations',
      cognitiveLevel: 'apply',
      prompt:
        'A user follows a link from an email and lands on a page with a "verify you are human" check. Instead of a checkbox or an image grid, the page tells her to copy a line of text, paste it into a system window and press Enter. What is the BEST interpretation?',
      choices: [
        'A fake CAPTCHA used as a lure to make the user run something',
        'A legitimate CAPTCHA with an accessibility fallback for screen readers',
        'A browser extension asking for permission to read site data',
        'An expired session token forcing the user to sign in again',
      ],
      answer: 0,
      explain:
        'CAPTCHA is listed as an image-based vector because attackers imitate the "I am not a robot" check to look legitimate. A real CAPTCHA is solved inside the page; one that asks you to paste text into a system window or run something is a lure. The accessibility option is tempting, but no legitimate fallback asks the user to execute commands.',
      choiceExplanations: [
        'Correct. A legitimate CAPTCHA is solved inside the page; asking the user to paste text into a system window or run something is the sign of a fake one.',
        'Incorrect. Accessibility alternatives still work inside the page; none of them asks the user to execute text in a system window.',
        'Incorrect. An extension permission request comes from the browser itself, not from a web page posing as a human check.',
        'Incorrect. An expired session simply asks you to sign in again; it never asks you to paste and run text.',
      ],
    },
    {
      id: 'sp7m4q2',
      domain: 'Threats, Vulnerabilities & Mitigations',
      cognitiveLevel: 'apply',
      prompt:
        'After a malicious browser extension is found on a laptop, the analyst sees that someone accessed the user\'s webmail from another country. The attacker never knew the password and the user never received an MFA prompt. Which item was MOST likely stolen from the browser?',
      choices: [
        'The browser\'s saved autofill form history',
        'The hash of the user\'s password',
        'An active session token for the webmail',
        'The TLS certificate of the webmail site',
      ],
      answer: 2,
      explain:
        'A session token is the proof that the user already signed in, so whoever copies it can impersonate the user without the password and without passing MFA again. A password hash would still have to be cracked and then used in a normal sign-in, which would trigger the MFA prompt.',
      choiceExplanations: [
        'Incorrect. Autofill history may reveal personal data, but it does not grant an authenticated session.',
        'Incorrect. A password hash would need to be cracked and used in a new sign-in, which would still face MFA.',
        'Correct. A stolen session token lets the attacker reuse an existing authenticated session, skipping both the password and MFA.',
        'Incorrect. The site\'s public certificate is not a secret and does not authenticate the user.',
      ],
    },
    {
      id: 'sp7m4q3',
      domain: 'Threats, Vulnerabilities & Mitigations',
      cognitiveLevel: 'understand',
      prompt:
        'A web developer is concerned that malicious JavaScript running on a page could read the session cookie and send it to an attacker. Which cookie attribute addresses this specific risk?',
      choices: ['Secure', 'HttpOnly', 'SameSite', 'Max-Age'],
      answer: 1,
      explain:
        'HttpOnly prevents JavaScript from reading the cookie, which is exactly the risk described. Secure is tempting because it sounds protective, but it only ensures the cookie travels over HTTPS; SameSite limits sending the cookie from other sites.',
      choiceExplanations: [
        'Incorrect. Secure only makes the cookie travel over HTTPS; script on the page can still read it.',
        'Correct. HttpOnly stops JavaScript from reading the cookie.',
        'Incorrect. SameSite limits whether the cookie is sent from other sites; it does not stop script on the page from reading it.',
        'Incorrect. Max-Age only sets how long the cookie lives; it does not control script access.',
      ],
    },
    {
      id: 'sp7m4q4',
      domain: 'Threats, Vulnerabilities & Mitigations',
      cognitiveLevel: 'apply',
      prompt:
        'A finance clerk joins a video call with someone who looks and sounds exactly like the CEO. The caller asks for an urgent, confidential transfer that skips the normal approval process and says there is no time to check with anyone. Which control BEST counters this attack?',
      choices: [
        'Train staff to recognize the CEO\'s voice and face more reliably',
        'Scan the recording of the call with an antivirus tool',
        'Ask the caller to repeat the request by email from the CEO account',
        'Confirm through a callback to a known, pre-agreed number',
      ],
      answer: 3,
      explain:
        'This is the deepfake pattern: what gives it away is the exceptional request that resists verification, not how the caller sounds. The control is a process one, a second confirmation channel agreed in advance such as a callback to a known number. Training people to recognize the voice fails because a deepfake makes the voice and face credible.',
      choiceExplanations: [
        'Incorrect. A deepfake imitates the voice and face, so recognizing them is no longer enough.',
        'Incorrect. A deepfake is generated media, not malware; an antivirus scan does not verify who is asking.',
        'Incorrect. An email request does not use an independent channel and could come from a compromised or spoofed account.',
        'Correct. A pre-agreed second channel, such as a callback to a known number, verifies the request outside the attacker\'s control.',
      ],
    },
    {
      id: 'sp7m4q5',
      domain: 'Threats, Vulnerabilities & Mitigations',
      cognitiveLevel: 'analyze',
      prompt:
        'While investigating a compromised server, an analyst finds a 40-minute gap in the security log, several entries out of chronological order and a record showing the logging service was stopped briefly. Which indicator is this, and which control would have BEST preserved the evidence?',
      choices: [
        'Log manipulation; forward logs in near real time to a separate write-only store',
        'Impossible travel; enforce conditional access policies for all administrator accounts',
        'Concurrent sessions; limit each account to a single active session',
        'Log rotation; increase the maximum log file size on the server',
      ],
      answer: 0,
      explain:
        'Time gaps, out-of-order entries and a stopped logging service are the classic signs of log manipulation, where the attacker edits or deletes records to hide activity. The defense is to get logs off the compromised host almost in real time, into an immutable store. Increasing the local file size is tempting but leaves the evidence on the machine the attacker controls.',
      choiceExplanations: [
        'Correct. These are signs of deliberate log editing, and shipping logs to a separate write-only store keeps a copy the attacker cannot alter.',
        'Incorrect. Impossible travel concerns sign-ins from unreachable locations, not gaps in a server log.',
        'Incorrect. Concurrent sessions describe one account active in two places at once, which does not explain missing or reordered entries.',
        'Incorrect. Normal rotation does not stop the logging service or reorder entries, and a bigger local file stays within the attacker\'s reach.',
      ],
    },
    {
      id: 'sp7m4q6',
      domain: 'Threats, Vulnerabilities & Mitigations',
      cognitiveLevel: 'analyze',
      prompt:
        'An employee reports that she received dozens of MFA push notifications late at night and finally approved one just to make them stop. The next morning, her account shows a sign-in from an unfamiliar location. Which attack is this, and which control BEST prevents it?',
      choices: [
        'Password spraying; enforce longer passwords and account lockout',
        'Session hijacking; set the SameSite attribute on all cookies',
        'MFA bypass; phishing-resistant MFA and push prompt limits',
        'Credential stuffing; require users to rotate passwords every 30 days',
      ],
      answer: 2,
      explain:
        'Flooding the user with requests until she accepts one is a form of MFA bypass: the attacker already has the password and wears down the second factor. Resisting it requires phishing-resistant factors and limits on push notifications. Password-focused controls are tempting but miss the point, because the password was already compromised. This push-flooding technique is also commonly called MFA fatigue.',
      choiceExplanations: [
        'Incorrect. Password spraying guesses common passwords; it does not explain repeated MFA prompts after the password is known.',
        'Incorrect. Session hijacking reuses an existing token and would not generate a flood of push prompts.',
        'Correct. Exhausting the user with push requests is MFA bypass, countered by phishing-resistant factors and limits on push prompts.',
        'Incorrect. Credential stuffing reuses leaked passwords, and forcing rotation does nothing about the user approving a push prompt.',
      ],
    },
    {
      id: 'sp7m4q7',
      domain: 'Threats, Vulnerabilities & Mitigations',
      cognitiveLevel: 'apply',
      prompt:
        'The access control system shows a contractor\'s badge being read at a door on the far side of the site while she was in a meeting, and the badge never left her pocket. The badges carry a static identifier. Which control would MOST effectively prevent this?',
      choices: [
        'Turn off Bluetooth on all contractor phones during working hours',
        'Replace static-ID badges with challenge-response credentials',
        'Add more CCTV cameras near the main entrance gate',
        'Require contractors to change their network password monthly',
      ],
      answer: 1,
      explain:
        'A card read far from its usual door is a signal-based indicator, consistent with a cloned static identifier. Challenge-response credentials cannot be replayed by simply copying the identifier. Disabling Bluetooth is a good habit for another signal-based vector, but it does nothing for a badge.',
      choiceExplanations: [
        'Incorrect. Disabling Bluetooth when unused is a good habit, but the issue here is a badge, not a phone.',
        'Correct. Challenge-response credentials stop an attacker from reusing a copied static identifier.',
        'Incorrect. More cameras may help investigate, but they do not stop a cloned badge from opening doors.',
        'Incorrect. Network passwords are unrelated to physical badge credentials.',
      ],
    },
    {
      id: 'sp7m4q8',
      domain: 'Security Program Management & Oversight',
      cognitiveLevel: 'apply',
      prompt:
        'A company is updating its security awareness program. Accounts payable recently received an email, apparently from a long-standing supplier, asking them to update the supplier\'s bank details before the next invoice. Which practice should the training teach as the MAIN defense against this business email compromise pattern?',
      choices: [
        'Check that the signature and logo match previous invoices',
        'Reply to the email asking the supplier to confirm the change',
        'Rely on the email gateway to quarantine spoofed supplier mail',
        'Call back on the number already on file before any change',
      ],
      answer: 3,
      explain:
        'BEC is stopped by a procedure, not a filter: a callback to a number already registered, dual approval and no bank-account changes by email. Relying on the email gateway is tempting, but a BEC message often contains no malicious link or attachment and may even come from a real, compromised mailbox.',
      choiceExplanations: [
        'Incorrect. Signatures and logos are easy to copy, so a matching look proves nothing.',
        'Incorrect. Replying goes back to the attacker\'s channel, who will simply confirm the change.',
        'Incorrect. BEC messages often carry no malicious content and can come from a genuine compromised account, so a filter is not enough.',
        'Correct. Calling back on a number already on file verifies the request through an independent channel before any change.',
      ],
    },
  ],
};
