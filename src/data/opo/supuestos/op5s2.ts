import type { Supuesto } from '../../../lib/supuesto';

// ---------------------------------------------------------------------------
// op5s2 — «La cuenta que bloquea a todos» (bloque 5, Identidad corporativa;
// avería de la cuenta de servicio con la que la aplicación de nóminas valida
// a las personas contra el directorio).
//
// Fuentes: docs/superpowers/sources/2026-11-29-op5-fuentes.md (RFC 4511 y 4513,
// registro de puertos de IANA, ENS por punteros a op6) y
// docs/superpowers/sources/2026-11-29-op5-fuentes-microsoft.md (A5 emulador de
// PDC y bloqueo, A.10 / A25–A27 directiva de bloqueo por defecto, B10 Protected Users,
// B12–B13 gMSA, B20 firma LDAP, B21 enlace de canal, B22 certificado LDAPS),
// más docs/superpowers/sources/2026-11-26-op6-fuentes.md (tabla del anexo II:
// op.acc.4, op.ext.2, op.ext.3).
// Canon: §7f (dominio ad.arcedo.example, DC1 emulador de PDC con los cinco
// roles, directiva 10 / 15 min / 15 min, CA interna y LDAPS en 636, NOM-APP en
// 10.20.72.14 mantenida por la empresa contratada de nóminas, cuenta
// svc-nominas con bind de consulta, búsqueda y bind como la persona, OU y
// convención de nombres), §7b (nóminas es MEDIA: C MEDIO, I MEDIO, T BAJO,
// A MEDIO, D BAJO; responsable del sistema = jefatura del Servicio de
// Informática y Comunicaciones; Unidad de Seguridad de la Información =
// responsable de la seguridad) y §7c (DC1 10.20.72.11, DC2 10.20.72.12).
// Hechos nuevos del caso (ver el informe de la tarea):
// - Un jueves sin fecha. 07:30:00 el Servicio restablece la contraseña de
//   svc-nominas (un técnico de la empresa que la conocía dejó el proyecto); la
//   empresa la pone en nomina.conf y reinicia solo nom-web. Comprobación: «la
//   página de inicio abre». El personal empieza a las 08:00.
// - Procesos de NOM-APP: nom-web (reinicio 07:30), nom-sync, nom-avisos y
//   nom-informes (arrancados el viernes 19:10; leen la contraseña al arrancar y
//   la guardan en memoria; reintentan el bind cada 120 s mientras falle) y la
//   tarea mensual nom-cierre, con la contraseña escrita en su script.
// - Ritmo de fallos: nom-sync a los :20 de los minutos pares (07:30:20…),
//   nom-avisos a los :00 de los impares (07:31:00…), nom-informes a los :40 de
//   los impares (07:31:40…): un fallo cada 40 s. Bloqueos 07:36:20 y 07:57:40,
//   desbloqueos 07:51:20 y 08:12:40. Dato del caso (registro de DC1): con la
//   cuenta bloqueada, los binds se rechazan sin contar como fallos.
// - NOM-APP usa ldap://10.20.72.11:389, sin cifrado, bind simple; filtro
//   (sAMAccountName=%u); svc-nominas es miembro de Domain Admins desde la
//   instalación. La Unidad exigirá firma LDAP y enlace de canal «Always» en DC1
//   y DC2 dentro de un mes. Eventos 2886/2887/2889 de DC1.
// - Contención: 08:31 reinicio de los tres procesos, 08:33 desbloqueo, 08:34
//   primera persona dentro. Personas de ejercicio: ana.ruiz (canon),
//   pablo.sanz y marta.gil.
// ---------------------------------------------------------------------------

const L_LDAP = { label: 'Lección: directorios y LDAP', href: '/learn/op5m1' };
const L_AD = { label: 'Lección: Active Directory (directiva de bloqueo, roles FSMO, grupos)', href: '/learn/op5m2' };
const L_SEG = { label: 'Lección: Kerberos y la seguridad del dominio (firma LDAP, enlace de canal, cuentas de servicio)', href: '/learn/op5m3' };
const L_ENS = { label: 'Lección: medidas del anexo II del ENS', href: '/learn/op6m3' };
const RFC4511 = { label: 'RFC 4511: LDAP, el protocolo (§4.1.9 códigos de resultado, §4.2 Bind, §4.14 StartTLS, §6)', href: 'https://www.rfc-editor.org/rfc/rfc4511' };
const RFC4513 = { label: 'RFC 4513: autenticación y seguridad en LDAP (§3.1.1, §5.1.3)', href: 'https://www.rfc-editor.org/rfc/rfc4513' };
const IANA = { label: 'IANA: registro de puertos (ldap 389, ldaps 636)', href: 'https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml' };
const MS_FSMO = { label: 'Microsoft Learn: roles FSMO (el bloqueo se procesa en el emulador de PDC)', href: 'https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/fsmo-roles' };
const MS_LOCKOUT = { label: 'Microsoft Learn (archivada): umbral de bloqueo de cuenta', href: 'https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-threshold' };
const MS_SIGNING = { label: 'Microsoft Learn: firma LDAP (eventos 2886–2889)', href: 'https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing' };
const MS_CBT = { label: 'Microsoft Learn: enlace de canal LDAP', href: 'https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-channel-binding' };
const MS_LDAPS = { label: 'Microsoft Learn: LDAPS con una CA (requisitos del certificado)', href: 'https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/enable-ldap-over-ssl-3rd-certification-authority' };
const MS_GMSA = { label: 'Microsoft Learn: cuentas de servicio administradas de grupo (gMSA)', href: 'https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-managed-service-accounts/group-managed-service-accounts/group-managed-service-accounts-overview' };
const MS_PROTECTED = { label: 'Microsoft Learn: grupo Protected Users', href: 'https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/protected-users-security-group' };
const ENS = { label: 'RD 311/2022 (ENS), anexo II', href: 'https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191' };

/** Cada conjunto base más cualquier combinación de documentos que solo suman. */
const withExtras = (base: string[], extras: string[]): string[][] =>
  Array.from({ length: 2 ** extras.length }, (_, mask) => [...base, ...extras.filter((_, i) => mask & (1 << i))]);

const op5s2: Supuesto = {
  id: 'op5s2',
  track: 'opo',
  sectionIds: ['op5'],
  version: 1,
  title: 'La cuenta que bloquea a todos',
  brief:
    'Tras rotar la contraseña de la cuenta con la que la aplicación de nóminas consulta el directorio, nadie consigue entrar. No es la contraseña de nadie: es la cuenta de servicio, que se bloquea una y otra vez. Calcula cuándo se bloquea y se desbloquea, contén la avería, descubre que las contraseñas viajan en claro por la red y deja escrito cómo se rota una credencial sin tumbar el servicio.',
  minutes: 60,
  prerequisites: ['op5m1', 'op5m2', 'op5m3'],
  dossier: [
    {
      id: 'd-avisos',
      title: 'Llamadas al Servicio de Informática y Comunicaciones · jueves de 08:01 a 08:09',
      kind: 'memo',
      body: [
        {
          t: 'list',
          items: [
            '**08:01** · Sede (`ana.ruiz`): «Nóminas me dice "Usuario o contraseña incorrectos". En el puesto he entrado sin problema hace un rato».',
            '**08:03** · Oficina comarcal (`marta.gil`): «Lo mismo. El correo sí me funciona».',
            '**08:06** · Sede (`pablo.sanz`): «He cambiado mi contraseña por si acaso y sigue igual».',
            '**08:09** · Sede, unidad de personal: «Somos cinco y no entra ninguno. Hoy hay que validar las incidencias del mes».',
          ],
        },
        { t: 'p', md: 'Los nombres de cuenta son de personas de ejercicio y siguen la convención del Consorcio (`nombre.apellido`).' },
      ],
    },
    {
      id: 'd-rotacion',
      title: 'Registro de cambios · aplicación de nóminas (NOM-APP, 10.20.72.14) · jueves 07:30',
      kind: 'table',
      body: [
        {
          t: 'table',
          headers: ['Cuándo', 'Cambio', 'Quién', 'Comprobación'],
          rows: [
            [
              'Jueves 07:30',
              'Rotación de la contraseña de la cuenta de servicio `svc-nominas` (`OU=Cuentas de servicio`). Motivo: un técnico de la empresa de nóminas que la conocía ha dejado el proyecto',
              'El Servicio de Informática y Comunicaciones la restablece en el directorio y se la dicta por teléfono a la empresa; la empresa la escribe en `nomina.conf` y reinicia el proceso `nom-web`',
              '«La página de inicio de NOM-APP abre». Nadie prueba un inicio de sesión: el personal empieza a las 08:00',
            ],
          ],
        },
        {
          t: 'p',
          md: 'NOM-APP es el servidor de la aplicación de gestión de nóminas (sistema de categoría MEDIA), en el CPD. La mantiene, por contrato, la empresa de nóminas. Valida a las personas contra el directorio por LDAP: se conecta con `svc-nominas`, busca a la persona y repite el bind con su usuario y su contraseña.',
        },
      ],
    },
    {
      id: 'd-directiva',
      title: 'Directiva de contraseñas y bloqueo del dominio ad.arcedo.example',
      kind: 'table',
      body: [
        {
          t: 'table',
          headers: ['Ajuste', 'Valor del Consorcio', 'Qué significa', 'Valor por defecto de Microsoft (Default Domain Policy)'],
          rows: [
            ['Longitud mínima', '12 caracteres', '—', '7 caracteres'],
            ['Historial', '24 contraseñas', '—', '24'],
            ['Umbral de bloqueo', '**10** intentos fallidos', 'Al décimo fallo contado, la cuenta queda bloqueada', '0 (sin bloqueo)'],
            ['Duración del bloqueo', '**15 min**', 'La cuenta se desbloquea sola 15 min después de bloquearse', 'Sin definir'],
            ['Restablecer el contador de bloqueo tras', '**15 min**', 'Si pasan 15 min desde el último fallo contado, el contador vuelve a 0', 'Sin definir'],
          ],
        },
        {
          t: 'p',
          md: 'La columna de la derecha es **valor del fabricante: Microsoft**, de sus fichas de directiva (documentación archivada); las líneas base de seguridad de Windows recomiendan un umbral de 10 y restablecer el contador a los 15 min, pero eso es una recomendación, no el valor por defecto. Las cuentas `adm-*` tienen además una directiva de contraseña específica con longitud mínima 15. El dominio tiene dos controladores: DC1 (`10.20.72.11`, con los cinco roles FSMO, emulador de PDC incluido) y DC2 (`10.20.72.12`).',
        },
      ],
    },
    {
      id: 'd-registro-app',
      title: 'Registro de NOM-APP · jueves de 07:30 a 08:09',
      kind: 'log',
      body: [
        {
          t: 'code',
          lang: 'text',
          title: 'Extracto sintético, sin formato de fabricante. Cada proceso repite su bind de servicio cada 120 s mientras falle',
          text: `07:30:00  nom-web       reinicio; configuración leída de nomina.conf (cuenta de servicio svc-nominas)
07:30:20  nom-sync      bind de svc-nominas en 10.20.72.11:389: resultado 49 invalidCredentials; reintento en 120 s
07:31:00  nom-avisos    bind de svc-nominas en 10.20.72.11:389: resultado 49 invalidCredentials; reintento en 120 s
07:31:40  nom-informes  bind de svc-nominas en 10.20.72.11:389: resultado 49 invalidCredentials; reintento en 120 s
07:32:20  nom-sync      bind de svc-nominas en 10.20.72.11:389: resultado 49 invalidCredentials; reintento en 120 s
07:33:00  nom-avisos    bind de svc-nominas en 10.20.72.11:389: resultado 49 invalidCredentials; reintento en 120 s
07:33:40  nom-informes  bind de svc-nominas en 10.20.72.11:389: resultado 49 invalidCredentials; reintento en 120 s
   ...    (los tres procesos siguen igual, cada uno cada 120 s, sin un solo bind correcto)
08:01:12  nom-web       inicio de sesión de «ana.ruiz»: bind de svc-nominas en 10.20.72.11:389: rechazado por el directorio; se muestra «Usuario o contraseña incorrectos»
08:03:27  nom-web       inicio de sesión de «marta.gil»: bind de svc-nominas en 10.20.72.11:389: rechazado por el directorio; se muestra «Usuario o contraseña incorrectos»
08:06:51  nom-web       inicio de sesión de «pablo.sanz»: bind de svc-nominas en 10.20.72.11:389: rechazado por el directorio; se muestra «Usuario o contraseña incorrectos»`,
        },
      ],
    },
    {
      id: 'd-estado',
      title: 'Estado de dos cuentas en el directorio · consulta de la guardia, jueves 08:08',
      kind: 'log',
      body: [
        {
          t: 'code',
          lang: 'text',
          title: 'Salida ilustrativa de la consola de administración, sin formato de fabricante',
          text: `svc-nominas   CN=svc-nominas,OU=Cuentas de servicio,DC=ad,DC=arcedo,DC=example
              habilitada: sí   bloqueada: SÍ

ana.ruiz      CN=Ana Ruiz,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example
              habilitada: sí   bloqueada: no   fallos acumulados: 0
              último inicio de sesión correcto: jueves 07:58, en su puesto`,
        },
      ],
    },
    // --- fase 2 -------------------------------------------------------------
    {
      id: 'd-registro-dc1',
      title: 'Registro de seguridad de DC1 (emulador de PDC) · cuenta svc-nominas, jueves de 07:30 a 08:21',
      kind: 'log',
      unlockedBy: 'f1',
      body: [
        {
          t: 'code',
          lang: 'text',
          title: 'Extracto sintético, sin formato ni números de evento de fabricante. Origen de todos los binds: 10.20.72.14 (NOM-APP)',
          text: `07:30:00  svc-nominas  contraseña restablecida por una cuenta de administración del Servicio
07:30:20  svc-nominas  bind con contraseña incorrecta (fallo 1 de 10)
07:31:00  svc-nominas  bind con contraseña incorrecta (fallo 2 de 10)
   ...    (un fallo cada 40 s)
07:36:20  svc-nominas  bind con contraseña incorrecta (fallo 10 de 10) -> CUENTA BLOQUEADA
07:37:00  svc-nominas  bind rechazado: cuenta bloqueada (no se cuenta como fallo)
   ...    (lo mismo cada 40 s)
07:51:20  svc-nominas  (fin de la duración del bloqueo: la cuenta vuelve a admitir binds; contador a 0)
07:51:40  svc-nominas  bind con contraseña incorrecta (fallo 1 de 10)
   ...    (un fallo cada 40 s)
07:57:40  svc-nominas  bind con contraseña incorrecta (fallo 10 de 10) -> CUENTA BLOQUEADA
08:01:12  svc-nominas  bind rechazado: cuenta bloqueada (no se cuenta como fallo)
   ...
08:12:40  svc-nominas  (fin de la duración del bloqueo: la cuenta vuelve a admitir binds; contador a 0)
08:13:00  svc-nominas  bind con contraseña incorrecta (fallo 1 de 10)
08:13:05  svc-nominas  bind correcto (contador a 0)
08:13:06  ana.ruiz     bind correcto
   ...    (más inicios de sesión de personas; el último bind correcto de svc-nominas, a las 08:14:10)
08:14:20  svc-nominas  bind con contraseña incorrecta (fallo 1 de 10)
   ...    (un fallo cada 40 s; nadie más intenta entrar)
08:20:20  svc-nominas  bind con contraseña incorrecta (fallo 10 de 10) -> CUENTA BLOQUEADA`,
        },
        {
          t: 'p',
          md: 'Cómo trata el controlador los intentos que llegan con la cuenta ya bloqueada es lo que **observó el Consorcio en este registro**; el caso no lo da como regla general del fabricante. Que el bloqueo se procese en el emulador de PDC y que un bind correcto devuelva el contador a 0 sí lo dice Microsoft (**valor del fabricante: Microsoft**). El controlador no anota el fin del bloqueo: las líneas entre paréntesis las añade el Consorcio al extracto.',
        },
      ],
    },
    {
      id: 'd-procesos',
      title: 'Correo de la empresa de nóminas · jueves 08:24 · «Procesos de NOM-APP que usan svc-nominas»',
      kind: 'email',
      unlockedBy: 'f1',
      body: [
        {
          t: 'p',
          md: '«Nos piden la lista de todo lo que usa la cuenta de servicio. No la teníamos escrita; la hemos sacado del servidor:»',
        },
        {
          t: 'table',
          headers: ['Proceso', 'Qué hace', 'De dónde saca la contraseña', 'Último arranque'],
          rows: [
            ['`nom-web`', 'Página de la aplicación: valida a cada persona que inicia sesión', 'De `nomina.conf`, al arrancar', 'Jueves 07:30 (tras el cambio)'],
            ['`nom-sync`', 'Lee del directorio las altas y bajas de personal', 'De `nomina.conf`, al arrancar; la guarda en memoria', 'Viernes 19:10 (actualización)'],
            ['`nom-avisos`', 'Avisa por correo de los recibos nuevos', 'De `nomina.conf`, al arrancar; la guarda en memoria', 'Viernes 19:10'],
            ['`nom-informes`', 'Genera los informes programados', 'De `nomina.conf`, al arrancar; la guarda en memoria', 'Viernes 19:10'],
            ['`nom-cierre`', 'Tarea programada del cierre mensual (el último día hábil)', '**Escrita en su propio script**, no en `nomina.conf`', 'El mes pasado'],
          ],
        },
        {
          t: 'p',
          md: '«El jueves solo reiniciamos `nom-web`, que es el que ve la gente. Los otros tres siguen arrancados desde el viernes y reintentan cada dos minutos si el directorio les dice que no.»',
        },
      ],
    },
    {
      id: 'd-avisos-2',
      title: 'Llamada de la unidad de personal · jueves 08:14',
      kind: 'memo',
      unlockedBy: 'f1',
      body: [
        {
          t: 'p',
          md: '«Ahora sí me ha dejado entrar. ¿Ya está arreglado, o puede volver a pasar?»',
        },
      ],
    },
    // --- fase 3 -------------------------------------------------------------
    {
      id: 'd-config',
      title: 'NOM-APP: apartado del directorio en nomina.conf (configuración actual)',
      kind: 'config',
      unlockedBy: 'f2',
      body: [
        {
          t: 'code',
          lang: 'text',
          title: 'Extracto (sintaxis ilustrativa de la aplicación)',
          text: `[directorio]
servidor          ldap://10.20.72.11:389
cifrado           ninguno
cuenta_servicio   CN=svc-nominas,OU=Cuentas de servicio,DC=ad,DC=arcedo,DC=example
contraseña        (escrita en este mismo archivo)
base_busqueda     OU=Personal,DC=ad,DC=arcedo,DC=example
ambito            sub
filtro            (sAMAccountName=%u)
paso_2            bind simple con el DN encontrado y la contraseña que teclea la persona`,
        },
      ],
    },
    {
      id: 'd-captura',
      title: 'Captura en la interfaz de NOM-APP · jueves 08:40 · inicio de sesión de ana.ruiz',
      kind: 'log',
      unlockedBy: 'f2',
      body: [
        {
          t: 'code',
          lang: 'text',
          title: 'Salida ilustrativa, sin sintaxis de fabricante. Las contraseñas se leen en la captura; aquí se ocultan',
          text: `08:40:11.201  10.20.72.14:51533 -> 10.20.72.11:389  BindRequest v3, simple
                 nombre: CN=svc-nominas,OU=Cuentas de servicio,DC=ad,DC=arcedo,DC=example
                 contraseña: legible en la captura [oculta en el expediente]
08:40:11.203  10.20.72.11:389 -> 10.20.72.14:51533  BindResponse: 0 success
08:40:11.205  10.20.72.14:51533 -> 10.20.72.11:389  SearchRequest base OU=Personal,DC=ad,DC=arcedo,DC=example
                 ámbito wholeSubtree (2) · filtro (sAMAccountName=ana.ruiz)
08:40:11.209  10.20.72.11:389 -> 10.20.72.14:51533  SearchResultEntry CN=Ana Ruiz,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example
08:40:11.210  10.20.72.11:389 -> 10.20.72.14:51533  SearchResultDone: 0 success
08:40:11.212  10.20.72.14:51533 -> 10.20.72.11:389  BindRequest v3, simple
                 nombre: CN=Ana Ruiz,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example
                 contraseña: legible en la captura [oculta en el expediente]
08:40:11.215  10.20.72.11:389 -> 10.20.72.14:51533  BindResponse: 0 success`,
        },
      ],
    },
    {
      id: 'd-eventos-dc1',
      title: 'Registro Directory Service de DC1 · últimas 24 h hasta el jueves 09:00',
      kind: 'log',
      unlockedBy: 'f2',
      body: [
        {
          t: 'code',
          lang: 'text',
          title: 'Eventos con su número de Microsoft (valor del fabricante: Microsoft). Nivel de diagnóstico «16 LDAP Interface Events» en 2, activado por la Unidad para ver el detalle por cliente',
          text: `2886  al arrancar: este controlador no rechaza los enlaces SASL sin firma ni los simples en claro
2887  resumen de 24 h: 3412 enlaces SASL sin firma o simples en claro permitidos
2889  cliente 10.20.72.14 · identidad CN=svc-nominas,OU=Cuentas de servicio,DC=ad,DC=arcedo,DC=example
2889  cliente 10.20.72.14 · identidad CN=Ana Ruiz,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example
2889  cliente 10.20.72.14 · identidad CN=Pablo Sanz,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example
   ...    (más 2889 del mismo cliente con otras personas; ningún otro cliente aparece)`,
        },
      ],
    },
    {
      id: 'd-plan-unidad',
      title: 'Nota de la Unidad de Seguridad de la Información · «Firma LDAP y enlace de canal en los controladores»',
      kind: 'memo',
      unlockedBy: 'f2',
      body: [
        {
          t: 'list',
          items: [
            'Dentro de un mes, DC1 y DC2 pasarán a **exigir la firma LDAP** (directiva «Domain controller: LDAP server signing requirements» en **Require signing**) y el **enlace de canal** en **Always** (`LdapEnforceChannelBinding` = 2). Nombres y valores: **valor del fabricante: Microsoft**.',
            'Recordatorio: DC1 y DC2 tienen certificado de servidor emitido por la **CA interna del Consorcio** y aceptan **LDAPS en el 636**.',
            'Cada aplicación que aparezca en los eventos 2889 tiene que estar corregida antes de esa fecha. Hoy solo aparece una.',
          ],
        },
      ],
    },
    {
      id: 'd-cuenta-svc',
      title: 'Ficha de la cuenta svc-nominas en el directorio',
      kind: 'table',
      unlockedBy: 'f2',
      body: [
        {
          t: 'table',
          headers: ['Campo', 'Valor'],
          rows: [
            ['DN', '`CN=svc-nominas,OU=Cuentas de servicio,DC=ad,DC=arcedo,DC=example`'],
            ['Miembro de', '**Domain Admins**, desde la instalación de NOM-APP. Nota de entonces: «la empresa lo pide para que la sincronización no falle por permisos»'],
            ['Qué hace NOM-APP con ella (según el contrato)', 'Buscar personas en `OU=Personal` y leer sus altas y bajas. **La aplicación no escribe nada en el directorio**'],
            ['Desde dónde se usa', 'Solo desde `10.20.72.14` (NOM-APP)'],
          ],
        },
      ],
    },
    // --- fase 4 -------------------------------------------------------------
    {
      id: 'd-contrato',
      title: 'Contrato de mantenimiento de la aplicación de nóminas · cláusulas de reparto (extracto)',
      kind: 'norma',
      unlockedBy: 'f3',
      body: [
        {
          t: 'list',
          ordered: true,
          items: [
            'El Consorcio, a través del Servicio de Informática y Comunicaciones, **administra el directorio** y todas sus cuentas, incluidas las de servicio de la aplicación, y vigila los controladores de dominio.',
            'La empresa **mantiene la aplicación**, su configuración y la **documentación de todos sus componentes**, incluida la lista de procesos, tareas y scripts que usan cada credencial.',
            'Los cambios de configuración de la aplicación los hace la empresa, en la ventana que acuerden las partes.',
            'La empresa comunica al Consorcio, en el día, la salida del proyecto de cualquier persona de su plantilla que conozca credenciales del Consorcio.',
            'La Unidad de Seguridad de la Información, como responsable de la seguridad, revisa los procedimientos que afectan a la seguridad del sistema de nóminas.',
          ],
        },
        { t: 'p', md: 'El reparto es del contrato de este caso, no de una norma.' },
      ],
    },
  ],
  phases: [
    // -----------------------------------------------------------------------
    {
      id: 'f1',
      title: 'Nadie entra en nóminas',
      context:
        'Jueves, 08:10. Desde que empezó la jornada nadie consigue entrar en la aplicación de nóminas, y la unidad de personal tiene prisa. Tienes las llamadas recibidas, el registro de cambios de NOM-APP, la directiva de bloqueo del dominio, el registro de la aplicación y la consulta que la guardia acaba de hacer en el directorio. Averigua qué está fallando y cuándo se bloquea y se desbloquea lo que falla.',
      carry:
        'No es la contraseña de nadie: la que se bloquea es `svc-nominas`. A las 07:30 se cambió su contraseña y solo se reinició `nom-web`; `nom-sync`, `nom-avisos` y `nom-informes` siguen enviando la vieja, un fallo cada 40 s entre los tres. Con la directiva del Consorcio (10 fallos, 15 min, 15 min), la cuenta se bloqueó a las 07:36:20, se desbloqueó a las 07:51:20, volvió a bloquearse a las 07:57:40 y se desbloquea a las 08:12:40: tras el desbloqueo de las 07:51:20, en 380 s volvió a estar bloqueada.',
      tasks: [
        {
          id: 'f1t1',
          kind: 'multi',
          topic: 'op5m1',
          prompt: 'Marca **todo** lo que demuestran los documentos.',
          options: [
            { id: 'a', text: 'La cuenta bloqueada es la de servicio, `svc-nominas`; las cuentas de las personas no tienen fallos y sirven para entrar en el puesto' },
            { id: 'b', text: 'Los procesos `nom-sync`, `nom-avisos` y `nom-informes` intentan el bind de `svc-nominas` con una contraseña que el directorio rechaza desde las 07:30:20, cada uno cada 120 s' },
            { id: 'c', text: 'Sin el bind de `svc-nominas`, `nom-web` no llega a buscar a la persona ni a probar su contraseña: el mensaje «Usuario o contraseña incorrectos» engaña' },
            { id: 'd', text: 'Cambiar la contraseña de las personas no arregla nada, como ya ha comprobado una de ellas' },
            { id: 'e', text: 'El código 49 que reciben los procesos demuestra por sí solo que la cuenta está bloqueada' },
            { id: 'f', text: 'Las personas no entran porque sus contraseñas han caducado esta noche' },
          ],
          answer: ['a', 'b', 'c', 'd'],
          points: 7,
          explain:
            'La consulta de la guardia lo dice: `svc-nominas` está bloqueada y `ana.ruiz` no tiene ningún fallo y entró en su puesto a las 07:58. El registro de la aplicación enseña quién falla: tres procesos, con el bind de servicio, desde las 07:30:20; y el registro de cambios, por qué: a las 07:30 cambió la contraseña y solo se reinició `nom-web`. Como la aplicación necesita ese bind para buscar a la persona antes de repetir el bind con sus credenciales (op5m1), sin él no llega a probar la contraseña de nadie, y el mensaje que ve la gente apunta a donde no es; por eso cambiar la contraseña propia, como hizo `pablo.sanz`, no sirve. La e cae: `invalidCredentials` (49, RFC 4511 §4.1.9) significa credenciales no válidas, y la misma RFC permite a un servidor devolver un código que no revele información; el código no distingue una contraseña vieja de una cuenta bloqueada: eso lo dice el estado de la cuenta en el directorio. La f no tiene apoyo: la caducidad periódica no está fijada en la directiva del Consorcio y las cuentas de las personas funcionan en el puesto.',
          refs: [L_LDAP, L_AD, RFC4511],
        },
        {
          id: 'f1t2',
          kind: 'table',
          topic: 'op5m2',
          prompt:
            'Con el ritmo de fallos del registro de NOM-APP y la directiva del Consorcio, calcula cuándo se bloquea y se desbloquea `svc-nominas` desde las 07:30. **Dato del caso** (lo confirmará el registro del controlador): mientras la cuenta está bloqueada, los binds se rechazan sin contar como fallos. Antes de las 08:00 no hay ningún bind correcto.',
          fields: [
            {
              id: 'hora',
              label: 'Hora',
              options: ['07:35:40', '07:36:20', '07:37:00', '07:51:20', '07:51:40', '07:52:20', '07:57:00', '07:57:40', '07:58:20', '08:12:40', '08:13:20'],
            },
          ],
          rows: [
            { id: 'b1', label: 'Primer bloqueo', answer: { hora: '07:36:20' } },
            { id: 'u1', label: 'Primer desbloqueo', answer: { hora: '07:51:20' } },
            { id: 'b2', label: 'Segundo bloqueo', answer: { hora: '07:57:40' } },
            { id: 'u2', label: 'Segundo desbloqueo', answer: { hora: '08:12:40' } },
          ],
          points: 8,
          hint: { text: 'Entre los tres procesos hay un fallo cada 40 s, y el décimo llega 9 intervalos después del primero. Al desbloquearse, ya han pasado 15 min desde el último fallo contado.', cost: 2 },
          explain:
            'Los tres procesos reintentan cada 120 s, desfasados 40 s (07:30:20, 07:31:00, 07:31:40…): un fallo cada 40 s. El décimo llega nueve intervalos después del primero, 07:30:20 + 9 × 40 s = **07:36:20**, y la cuenta queda bloqueada; contar diez intervalos da 07:37:00, y contar nueve fallos, 07:35:40. La duración del bloqueo la desbloquea 15 min después: **07:51:20**. En ese momento el último fallo contado tiene 15 min, así que el contador también está a 0. El siguiente intento no llega a la vez que el desbloqueo: 900 s no es múltiplo de 40, y el próximo cae 20 s después, a las 07:51:40; diez fallos más tarde, 07:51:40 + 360 s = **07:57:40**, segundo bloqueo, y a las **08:12:40** se desbloquea otra vez. Cuando la gente empieza a las 08:00, la cuenta lleva dos minutos bloqueada. Los umbrales son los del Consorcio: el valor por defecto de Microsoft es 0, sin bloqueo (valor del fabricante: Microsoft).',
          refs: [L_AD, MS_LOCKOUT],
        },
        {
          id: 'f1t3',
          kind: 'numeric',
          topic: 'op5m2',
          prompt: 'Con el mismo ritmo, ¿cuántos **segundos** pasan desde el primer desbloqueo automático hasta que la cuenta vuelve a bloquearse?',
          answer: 380,
          unit: 's',
          points: 4,
          explain:
            'Del desbloqueo de las 07:51:20 al primer fallo nuevo van 20 s (07:51:40), y del primero al décimo, 9 × 40 = 360 s: 380 s en total, 6 min 20 s. El ciclo completo dura 15 min bloqueada más 6 min 20 s abierta. Quien responde 360 se olvida del hueco entre el desbloqueo y el primer intento; quien responde 400 cuenta diez intervalos en vez de nueve.',
          refs: [L_AD],
        },
        {
          id: 'f1t4',
          kind: 'choice',
          topic: 'op5m2',
          prompt: '¿En qué controlador conviene mirar primero los fallos y bloqueos de `svc-nominas`?',
          options: [
            { id: 'a', text: 'En DC2, porque es el que menos carga tiene y responde antes' },
            { id: 'b', text: 'En DC1: es el emulador de PDC, y Microsoft documenta que los fallos por contraseña incorrecta se le reenvían y que el bloqueo de cuentas se procesa en él' },
            { id: 'c', text: 'En NOM-APP: el bloqueo de la cuenta lo decide la aplicación' },
            { id: 'd', text: 'En el servidor RADIUS `10.20.72.60`, que es el que autentica las cuentas de servicio' },
          ],
          answer: 'b',
          points: 3,
          explain:
            'Según la documentación de los roles FSMO (valor del fabricante: Microsoft), los fallos por contraseña incorrecta se reenvían al emulador de PDC antes de dar el error y el bloqueo se procesa en él; en el Consorcio, DC1 tiene los cinco roles. Aquí además la aplicación solo habla con `10.20.72.11`, que es DC1. La aplicación no decide el bloqueo: solo recibe la respuesta del directorio. El RADIUS sirve al 802.1X de los puestos, no a NOM-APP.',
          refs: [L_AD, MS_FSMO],
        },
        {
          id: 'f1t5',
          kind: 'cite',
          topic: 'op5m2',
          prompt: 'Señala los documentos que, juntos, prueban que la avería la provoca la contraseña vieja de la cuenta de servicio y no las cuentas de las personas.',
          answerSets: [
            ...withExtras(['d-registro-app', 'd-estado'], ['d-rotacion', 'd-avisos']),
          ],
          points: 4,
          explain:
            'La consulta de la guardia separa las dos cosas (la cuenta de servicio bloqueada, la persona sin fallos), y hace falta el registro de la aplicación, que enseña quién falla: los procesos con la contraseña rechazada desde las 07:30:20. El registro de cambios (la rotación de las 07:30, con un solo proceso reiniciado) explica el porqué y puede sumarse, igual que las llamadas, que solo cuentan lo que ve la gente. La directiva sirve para calcular, no prueba la causa.',
          refs: [L_LDAP, L_AD],
        },
      ],
    },
    // -----------------------------------------------------------------------
    {
      id: 'f2',
      title: 'Parar los reintentos',
      context:
        'Jueves, 08:25. Ya sabes qué se bloquea y por qué vuelve a bloquearse. Tienes el registro de DC1, la lista de procesos que te acaba de mandar la empresa de nóminas y una nueva llamada de la unidad de personal. Toca devolver el servicio sin que la cuenta vuelva a caer.',
      carry:
        'A las 08:31 la empresa reinició `nom-sync`, `nom-avisos` y `nom-informes`, que ya leen la contraseña nueva de `nomina.conf`; a las 08:33 el Servicio desbloqueó `svc-nominas`, y a las 08:34 la primera persona entró en nóminas. DC1 ya no registra fallos desde NOM-APP. La empresa ha cambiado también la contraseña escrita en el script de `nom-cierre`.',
      tasks: [
        {
          id: 'f2t1',
          kind: 'order',
          topic: 'op5m2',
          prompt: 'Ordena los pasos para devolver el servicio.',
          items: [
            { id: 'o4', text: 'Comprobar en DC1 que dejan de llegar binds fallidos desde `10.20.72.14` y que una persona entra en nóminas' },
            { id: 'o2', text: 'Reiniciar `nom-sync`, `nom-avisos` y `nom-informes` para que lean la contraseña nueva' },
            { id: 'o5', text: 'Avisar a la sede y a las oficinas de que nóminas vuelve a funcionar' },
            { id: 'o1', text: 'Repasar con la empresa su lista de todo lo que usa `svc-nominas` en NOM-APP' },
            { id: 'o3', text: 'Desbloquear `svc-nominas` en el directorio' },
          ],
          answer: ['o1', 'o2', 'o3', 'o4', 'o5'],
          points: 6,
          hint: { text: 'Si desbloqueas mientras queda algo enviando la contraseña vieja, ya has calculado cuánto dura.', cost: 2 },
          explain:
            'Primero hay que saber qué usa la credencial; si no, se reinicia lo que se ve y queda algo fuera, como ya pasó a las 07:30. Después se corta la fuente de fallos (los tres procesos, que leen la contraseña al arrancar), y solo entonces se desbloquea: al revés, la cuenta vuelve a bloquearse en unos seis minutos. La comprobación tiene dos partes, el registro del controlador y un inicio de sesión real, porque la del jueves («la página abre») no probaba nada. El aviso va al final, cuando se ha comprobado.',
          refs: [L_AD, L_SEG],
        },
        {
          id: 'f2t2',
          kind: 'choice',
          topic: 'op5m2',
          prompt: 'Alguien propone desbloquear la cuenta a mano en cuanto vuelva a bloquearse, «y mientras tanto que la empresa vaya mirando los procesos». ¿Qué pasará?',
          options: [
            { id: 'a', text: 'Nada malo: al desbloquear, el contador vuelve a 0 y harían falta 15 minutos de fallos para bloquearla otra vez' },
            { id: 'b', text: 'Que, con los tres procesos fallando cada 40 s entre todos, la cuenta vuelve a bloquearse en cuanto pasen poco más de seis minutos sin un inicio de sesión correcto, como pasó entre las 07:51:20 y las 07:57:40' },
            { id: 'c', text: 'Que se bloquearán también las cuentas de las personas que intenten entrar mientras tanto' },
            { id: 'd', text: 'Que el controlador dejará de contar los fallos de esa cuenta durante 15 minutos, por haberla desbloqueado a mano' },
          ],
          answer: 'b',
          points: 4,
          explain:
            'Los diez fallos llegan en menos de siete minutos (como mucho 40 s hasta el primero y 9 × 40 = 360 s hasta el décimo), muy por debajo de los 15 min que tendrían que pasar sin fallos para que el contador se reiniciara. Cada inicio de sesión correcto pone el contador a 0 (valor del fabricante: Microsoft), pero basta un rato sin ninguno, como de madrugada o entre las 08:14:10 y las 08:20:20. La a confunde el contador con el umbral: lo que se cuenta son fallos, no minutos. Las cuentas de las personas no acumulan nada, porque su bind ni siquiera llega a hacerse. Y la d se inventa una regla que no está en la directiva ni en el registro.',
          refs: [L_AD, MS_LOCKOUT],
        },
        {
          id: 'f2t3',
          kind: 'multi',
          topic: 'op5m3',
          prompt: 'Marca **todo** lo que muestra la lista de procesos de la empresa, junto con el resto del expediente.',
          options: [
            { id: 'a', text: '`nom-web` leyó la contraseña nueva al reiniciarse a las 07:30; los otros tres procesos la leyeron el viernes y la guardan en memoria, así que basta con reiniciarlos' },
            { id: 'b', text: '`nom-cierre` lleva la contraseña escrita en su propio script: si no se cambia, el día del cierre volverá a enviar la vieja y a sumar fallos' },
            { id: 'c', text: 'Nadie tenía escrita la lista de lo que usa la credencial, y la rotación se dio por buena sin probar un inicio de sesión' },
            { id: 'd', text: 'La empresa necesita permiso para restablecer contraseñas del dominio, porque el fallo es que no pudo cambiarla ella' },
            { id: 'e', text: 'Hay que reiniciar DC1 para que olvide los fallos de `svc-nominas`' },
            { id: 'f', text: 'Cada proceso usa una cuenta de servicio distinta' },
          ],
          answer: ['a', 'b', 'c'],
          points: 6,
          explain:
            'La lista explica el reparto: `nom-web` arrancó tras el cambio y los demás no, y por eso son esos tres los que fallan. El hallazgo que no estaba a la vista es `nom-cierre`: su contraseña no sale de `nomina.conf`, así que reiniciar no la cambia, y el último día hábil del mes volvería a bloquear la cuenta. La c es la causa de fondo: la empresa dice que no tenía la lista, y el registro de cambios solo comprobó que la página abría. La d va al revés: la contraseña la cambió el Servicio sin problema, y dar a la empresa más permisos sobre el directorio no corrige nada. Reiniciar un controlador no arregla una cuenta bloqueada (se desbloquea), y la f contradice la propia lista: todos usan `svc-nominas`.',
          refs: [L_SEG, L_AD],
        },
        {
          id: 'f2t4',
          kind: 'cite',
          topic: 'op5m2',
          prompt: 'Señala los documentos que, juntos, prueban que la cuenta se bloquea una y otra vez por los procesos que no se reiniciaron.',
          answerSets: [
            ...withExtras(['d-registro-dc1', 'd-procesos'], ['d-registro-app', 'd-rotacion', 'd-avisos', 'd-avisos-2', 'd-directiva', 'd-estado']),
          ],
          points: 4,
          explain:
            'El registro de DC1 es el que enseña el ciclo (bloqueo, desbloqueo y vuelta a bloquear, siempre desde `10.20.72.14`), y la lista de la empresa, por qué: tres procesos siguen con lo que leyeron el viernes. El registro de la aplicación, el de cambios, las llamadas (las de primera hora y la de las 08:14, en el hueco tras las 08:12:40), la directiva y la consulta de la guardia encajan y pueden sumarse, pero sin el registro del controlador no se ve que se bloquee más de una vez, y sin la lista no se sabe qué proceso tiene qué.',
          refs: [L_AD],
        },
      ],
    },
    // -----------------------------------------------------------------------
    {
      id: 'f3',
      title: 'El bind que viaja en claro',
      context:
        'Jueves, 09:00. Nóminas funciona. Al revisar la aplicación has pedido su configuración y una captura de un inicio de sesión, y la Unidad de Seguridad de la Información te recuerda su plan para los controladores. También tienes la ficha de la cuenta de servicio. Hay que corregir cómo se conecta NOM-APP al directorio y con qué permisos.',
      carry:
        'NOM-APP pasará a LDAPS por nombre contra DC1 y DC2, confiando en la CA interna del Consorcio y comprobando el certificado, antes de que la Unidad exija la firma y el enlace de canal. `svc-nominas` sale de Domain Admins y se queda con lo que necesita para leer las entradas que la aplicación busca. La empresa tiene que decir en qué sistema corren sus procesos antes de estudiar una gMSA.',
      tasks: [
        {
          id: 'f3t1',
          kind: 'multi',
          topic: 'op5m1',
          prompt: 'Marca **todo** lo que demuestran la configuración, la captura y los eventos de DC1.',
          options: [
            { id: 'a', text: 'NOM-APP hace binds simples por el 389 sin TLS: la contraseña de `svc-nominas` y la de **cada persona** que entra viajan en claro por la red' },
            { id: 'b', text: 'El flujo es el previsto: bind con la cuenta de servicio, búsqueda en `OU=Personal` con ámbito `wholeSubtree` y bind con el DN encontrado y la contraseña tecleada' },
            { id: 'c', text: 'NOM-APP es el único cliente que aparece en los eventos 2889 de DC1, con la cuenta de servicio y con personas' },
            { id: 'd', text: 'La contraseña de `svc-nominas` está escrita en `nomina.conf`' },
            { id: 'e', text: 'El riesgo está en el ámbito `wholeSubtree`: con `singleLevel` las contraseñas ya no viajarían en claro' },
            { id: 'f', text: 'Como la red es interna, un bind simple sin TLS no supone riesgo' },
          ],
          answer: ['a', 'b', 'c', 'd'],
          points: 6,
          explain:
            'La configuración dice `ldap://…:389` y «cifrado: ninguno», y la captura lo confirma: dos `BindRequest` simples con la contraseña legible, primero la de la cuenta de servicio y después la de la persona. El bind simple manda la contraseña tal cual, y la RFC 4511 §6 lo desaconseja con fuerza si el transporte no da confidencialidad (también la RFC 4513 §5.1.3). Los 2889 (valor del fabricante: Microsoft) enseñan el mismo cliente con varias identidades y ninguno más, y la configuración guarda la contraseña en el propio archivo. El ámbito de búsqueda (RFC 4511 §4.5.1.2) solo cambia qué entradas se miran, no cómo viaja el bind; y «la red es interna» es justo el supuesto que la RFC no acepta: cualquiera que vea el tráfico del CPD se lleva contraseñas.',
          refs: [L_LDAP, L_SEG, RFC4511, RFC4513, MS_SIGNING],
        },
        {
          id: 'f3t2',
          kind: 'table',
          topic: 'op5m3',
          prompt: 'Para cada mecanismo, di si protege por sí solo la contraseña de un bind simple como los de NOM-APP y de dónde sale.',
          fields: [
            { id: 'protege', label: '¿Protege la contraseña del bind simple?', options: ['Sí, la cifra', 'No, por sí solo'] },
            { id: 'fuente', label: 'De qué fuente del curso sale', options: ['RFC de LDAPv3 (4511, 4513)', 'Solo en el registro de IANA (Microsoft lo documenta)', 'Documentación de Microsoft'] },
          ],
          rows: [
            { id: 'r1', label: 'Firma LDAP (sesiones SASL sin TLS, en el 389)', answer: { protege: 'No, por sí solo', fuente: 'Documentación de Microsoft' } },
            { id: 'r2', label: 'StartTLS en el 389, antes del bind', answer: { protege: 'Sí, la cifra', fuente: 'RFC de LDAPv3 (4511, 4513)' } },
            { id: 'r3', label: 'LDAPS en el 636', answer: { protege: 'Sí, la cifra', fuente: 'Solo en el registro de IANA (Microsoft lo documenta)' } },
            { id: 'r4', label: 'Enlace de canal (*channel binding*)', answer: { protege: 'No, por sí solo', fuente: 'Documentación de Microsoft' } },
          ],
          points: 8,
          hint: { text: 'Microsoft dice expresamente que la firma no protege los binds simples. Y el 636 no aparece en ninguna RFC de LDAPv3.', cost: 2 },
          explain:
            'Según Microsoft (valor del fabricante: Microsoft), la firma LDAP da integridad y autenticidad, no confidencialidad, solo se aplica a sesiones SASL sin TLS y **no protege los binds simples**, que necesitan TLS; el enlace de canal ata la autenticación a una sesión TLS que ya existe, así que sin TLS no hay nada que atar. Lo que cifra es TLS: StartTLS es una operación extendida de la RFC 4511 (§4.14), y la RFC 4513 §3.1.1 pide hacerlo antes del bind; LDAPS en el 636 está registrado en IANA como «ldap protocol over TLS/SSL», pero ninguna RFC de LDAPv3 lo define, aunque Microsoft lo documente y lo use. La trampa es pensar que exigir la firma en los controladores arregla NOM-APP: no protege sus binds simples, y además Microsoft indica que exigirla rechaza los binds simples por conexiones sin cifrar, así que dejaría fuera a NOM-APP; lo que lo arregla es TLS.',
          refs: [L_LDAP, L_SEG, RFC4511, RFC4513, IANA, MS_SIGNING, MS_CBT],
        },
        {
          id: 'f3t3',
          kind: 'choice',
          topic: 'op5m3',
          prompt: '¿Qué configuración del directorio le pides a la empresa para NOM-APP?',
          options: [
            { id: 'a', text: '`ldaps://10.20.72.11:636`, con la comprobación del certificado desactivada: es una red interna y así no hay que tocar nada más' },
            { id: 'b', text: 'Seguir en `ldap://10.20.72.11:389` y activar la firma, que es lo que va a exigir la Unidad' },
            { id: 'c', text: 'Servidores `dc1.ad.arcedo.example` y `dc2.ad.arcedo.example` por LDAPS en el 636 (o StartTLS en el 389 antes de cualquier bind), con la raíz de la CA interna del Consorcio entre las de confianza de NOM-APP y la comprobación del certificado activada' },
            { id: 'd', text: 'Hacer el bind de `svc-nominas` en claro y pedir StartTLS justo después, para que al menos la búsqueda y el bind de la persona vayan cifrados' },
          ],
          answer: 'c',
          points: 5,
          explain:
            'Los certificados de DC1 y DC2 los emite la CA interna del Consorcio, así que NOM-APP tiene que confiar en esa raíz; y Microsoft pide que el certificado LDAPS lleve el nombre del controlador en el sujeto o en el nombre alternativo (valor del fabricante: Microsoft): por eso se conecta por nombre, no por dirección. Poner los dos controladores quita además el único punto de fallo de la configuración actual. La a cifra sin comprobar con quién se habla, con lo que cualquiera que se haga pasar por el controlador recibe las contraseñas. La b no protege un bind simple. La d manda en claro justo la contraseña de la cuenta de servicio, y la RFC 4513 §3.1.1 dice que StartTLS va primero.',
          refs: [L_LDAP, L_SEG, RFC4513, MS_LDAPS],
        },
        {
          id: 'f3t4',
          kind: 'multi',
          topic: 'op5m3',
          prompt: 'Marca **todas** las medidas que corrigen los privilegios de `svc-nominas`.',
          options: [
            { id: 'a', text: 'Sacarla de Domain Admins: para buscar personas y leer altas y bajas no necesita administrar el dominio' },
            { id: 'b', text: 'Dejarle solo lo necesario para leer las entradas que la aplicación busca en `OU=Personal`, sin permisos de escritura' },
            { id: 'c', text: 'Meterla en Protected Users, para que su contraseña quede mejor protegida' },
            { id: 'd', text: 'Quitarle el bloqueo con una directiva de contraseña específica de umbral 0, para que no vuelva a pasar lo de hoy' },
            { id: 'e', text: 'Darle permiso para restablecer contraseñas, así la empresa podrá rotarla sin llamar al Servicio' },
          ],
          answer: ['a', 'b'],
          points: 5,
          explain:
            'La ficha dice que NOM-APP solo busca y lee y que no escribe nada: ser miembro de Domain Admins (el grupo de administradores del dominio) es muchísimo más de lo que necesita, y es lo que choca con el requisito mínimo de «Mínimo privilegio» del ENS (art. 12.6 h). La c parece prudente, pero Microsoft advierte que en Protected Users **no** deben entrar cuentas de servicio ni de equipo (valor del fabricante: Microsoft). La d quita la protección contra quien pruebe contraseñas contra esa cuenta y esconde el siguiente fallo en vez de corregirlo. La e da más privilegio, no menos, y contradice el reparto del contrato: el directorio lo administra el Consorcio.',
          refs: [L_AD, L_SEG, MS_PROTECTED, ENS],
        },
        {
          id: 'f3t5',
          kind: 'choice',
          topic: 'op5m3',
          prompt: 'Alguien propone convertir `svc-nominas` en una cuenta de servicio administrada de grupo (gMSA) «para no tener que rotarla nunca más a mano». ¿Qué es correcto, según Microsoft?',
          options: [
            { id: 'a', text: 'Basta con crear la gMSA y escribir su contraseña en `nomina.conf`; Windows se encarga del resto' },
            { id: 'b', text: 'Solo encaja si los procesos de NOM-APP corren como servicios en servidores Windows (Windows Server 2012 o posterior) y se autentican con esa identidad: la contraseña la calcula el controlador y la gestiona Windows, así que una aplicación que guarda usuario y contraseña para un bind simple no puede usarla tal cual. Hay que preguntar a la empresa en qué sistema corre NOM-APP' },
            { id: 'c', text: 'No sirve porque las gMSA son cuentas de Microsoft Entra ID, no del directorio local' },
            { id: 'd', text: 'Obliga a meter la cuenta en Protected Users' },
          ],
          answer: 'b',
          points: 4,
          explain:
            'Microsoft describe la gMSA como una cuenta del directorio para servicios en uno o varios servidores Windows, cuya contraseña gestiona Windows y calcula el controlador a partir de las claves del Key Distribution Service (hace falta una clave raíz KDS en el dominio), y no aplica antes de Windows Server 2012 (valor del fabricante: Microsoft). Nadie conoce esa contraseña, y por eso la a no tiene sentido: no hay nada que copiar en un archivo. El canon no dice en qué sistema corre NOM-APP, así que la decisión depende de lo que conteste la empresa. La c confunde la gMSA con Entra ID, y la d se inventa un requisito.',
          refs: [L_SEG, MS_GMSA],
        },
      ],
    },
    // -----------------------------------------------------------------------
    {
      id: 'f4',
      title: 'Que la próxima rotación no tumbe nóminas',
      context:
        'Viernes. La avería está cerrada y NOM-APP tiene un plan para cifrar sus binds. Queda dejar escrito cómo se rota una credencial de servicio con la empresa, quién hace cada cosa y qué se vigila. Tienes las cláusulas de reparto del contrato de mantenimiento.',
      tasks: [
        {
          id: 'f4t1',
          kind: 'order',
          topic: 'op5m3',
          prompt: 'Ordena los pasos del procedimiento de rotación de la contraseña de una cuenta de servicio de NOM-APP.',
          items: [
            { id: 'p5', text: 'Poner la contraseña nueva en todos los sitios de la lista y arrancar los procesos' },
            { id: 'p2', text: 'Acordar la ventana con la empresa y avisar a quien usa nóminas' },
            { id: 'p7', text: 'Anotar el cambio en el registro y actualizar la lista si algo ha cambiado' },
            { id: 'p3', text: 'Detener todos los procesos y tareas de la lista' },
            { id: 'p1', text: 'Repasar con la empresa la lista de todo lo que usa la cuenta: procesos, tareas programadas y scripts' },
            { id: 'p6', text: 'Probar un inicio de sesión real y comprobar en DC1 que no llegan binds fallidos desde `10.20.72.14`' },
            { id: 'p4', text: 'Cambiar la contraseña en el directorio y entregarla a la empresa por el canal acordado' },
          ],
          answer: ['p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'p7'],
          points: 6,
          explain:
            'Cada paso tapa un agujero del jueves: sin la lista se reinició solo un proceso y `nom-cierre` ni se conocía; parar todo antes de cambiar la contraseña evita que algo siga enviando la vieja mientras tanto; y la prueba con un inicio de sesión real y el registro del controlador sustituye a «la página abre». La ventana se acuerda antes de parar nada, porque el contrato dice que los cambios de configuración van en la ventana que acuerden las partes. La lista va primero porque de ella sale qué hay que parar y cuánto tiene que durar la ventana. Y la contraseña no se dicta por teléfono a cualquiera: va por el canal que se acuerde.',
          refs: [L_SEG, L_AD],
        },
        {
          id: 'f4t2',
          kind: 'table',
          topic: 'op5m3',
          prompt: 'Según el contrato, ¿quién hace cada cosa?',
          fields: [
            { id: 'quien', label: 'Quién', options: ['Servicio de Informática y Comunicaciones', 'Empresa de nóminas', 'Unidad de Seguridad de la Información'] },
          ],
          rows: [
            { id: 'q1', label: 'Generar la contraseña nueva de `svc-nominas` en el directorio', answer: { quien: 'Servicio de Informática y Comunicaciones' } },
            { id: 'q2', label: 'Mantener al día la lista de procesos, tareas y scripts que usan la cuenta', answer: { quien: 'Empresa de nóminas' } },
            { id: 'q3', label: 'Cambiar la credencial en todos ellos y arrancarlos en la ventana acordada', answer: { quien: 'Empresa de nóminas' } },
            { id: 'q4', label: 'Vigilar en los controladores los bloqueos de las cuentas `svc-*` y avisar', answer: { quien: 'Servicio de Informática y Comunicaciones' } },
            { id: 'q5', label: 'Revisar el procedimiento de rotación, porque afecta a la seguridad del sistema de nóminas', answer: { quien: 'Unidad de Seguridad de la Información' } },
            { id: 'q6', label: 'Avisar en el día cuando deje el proyecto alguien que conoce la contraseña', answer: { quien: 'Empresa de nóminas' } },
          ],
          points: 6,
          explain:
            'El contrato separa el directorio de la aplicación: el Servicio administra las cuentas (incluida `svc-nominas`) y vigila los controladores; la empresa mantiene la aplicación, su configuración y la documentación de sus componentes, y avisa de las salidas de su personal. La Unidad, como responsable de la seguridad, revisa los procedimientos que afectan a la seguridad del sistema. La rotación del jueves falló justo en la parte de la empresa (la lista), pero también en el Servicio, que dio el cambio por bueno sin probar un inicio de sesión.',
          refs: [L_SEG, L_ENS],
        },
        {
          id: 'f4t3',
          kind: 'multi',
          topic: 'op6m3',
          prompt: 'Marca **todo** lo que conviene vigilar o tener en cuenta a partir de ahora. Nóminas es un sistema de categoría MEDIA, con la confidencialidad en nivel MEDIO.',
          options: [
            { id: 'a', text: 'Una alerta en DC1 cuando se bloquee cualquier cuenta `svc-*`: el bloqueo se procesa en el emulador de PDC (valor del fabricante: Microsoft)' },
            { id: 'b', text: 'Antes de que se exijan la firma y el enlace de canal, revisar los eventos 2887 y 2889 de los dos controladores hasta que no quede ningún cliente con enlaces sin firma o simples en claro' },
            { id: 'c', text: 'Medidas del anexo II que tocan el caso, por su nombre: `op.acc.4` «Proceso de gestión de derechos de acceso» (por C I T A, en todos los niveles) y `op.ext.2` «Gestión diaria» (del grupo de recursos externos; por categoría, desde MEDIA) aplican a nóminas' },
            { id: 'd', text: '`op.ext.3` «Protección de la cadena de suministro» obliga ya en MEDIA' },
            { id: 'e', text: 'Quitar el bloqueo de cuenta a todas las cuentas `svc-*` para que una rotación no vuelva a parar nada' },
            { id: 'f', text: 'Rotar las contraseñas de servicio solo cuando la empresa lo pida' },
          ],
          answer: ['a', 'b', 'c'],
          points: 4,
          explain:
            'La alerta de bloqueo habría avisado a las 07:36, casi veinticinco minutos antes de la primera llamada, y va en DC1 porque allí se procesan los bloqueos. Los eventos 2887 (resumen) y 2889 (detalle por cliente) son los que Microsoft da para encontrar quién hace enlaces sin firma o simples en claro antes de exigirla; hoy solo aparece NOM-APP, pero hay que mirar los dos controladores. En la tabla del anexo II del RD 311/2022, `op.acc.4` (se exige por C I T A, en todos los niveles) y `op.ext.2` (por categoría, desde MEDIA) aplican a nóminas (los derechos de acceso de la cuenta y el trabajo diario con la empresa contratada); `op.ext.3`, en cambio, es «n.a.» en MEDIA y solo aplica en ALTA. Quitar el bloqueo a las cuentas de servicio deja sin protección justo las cuentas más valiosas, y rotar «cuando la empresa lo pida» es lo contrario de lo que pide el contrato (avisar cuando alguien se va) y de lo que hizo bien el Consorcio el jueves.',
          refs: [L_ENS, L_AD, L_SEG, ENS, MS_FSMO, MS_SIGNING],
        },
        {
          id: 'f4t4',
          kind: 'written',
          topic: 'op5m3',
          prompt:
            'Redacta en **150 a 230 palabras** el parte para la jefatura del Servicio de Informática y Comunicaciones: qué pasó, cuánto duró, qué se corrigió y qué propones. Después, compáralo con el modelo y marca los criterios que cumple.',
          words: 230,
          model:
            'El jueves a las 07:30 rotamos la contraseña de `svc-nominas`, la cuenta con la que NOM-APP consulta el directorio. La empresa solo reinició `nom-web`; otros tres procesos siguieron enviando la contraseña vieja, un fallo cada 40 segundos. Con nuestra directiva (diez fallos, quince minutos) la cuenta se bloqueó a las 07:36:20 y, tras desbloquearse sola a las 07:51:20, volvió a bloquearse 380 segundos después. Sin ese bind la aplicación no busca a nadie: nadie entró, aunque las cuentas de las personas estaban bien. A las 08:31 se reiniciaron los procesos y a las 08:33 se desbloqueó la cuenta: de 08:00 a 08:34, nóminas estuvo caída, salvo unos minutos tras el desbloqueo automático de las 08:12:40. También se corrigió la contraseña escrita en el script del cierre mensual.\n\nAl revisarlo vimos que la aplicación hace binds simples por el 389 sin cifrar: las contraseñas de todas las personas viajan en claro. Pasará a LDAPS por nombre contra los dos controladores, con la CA interna, antes de que la Unidad exija la firma y el enlace de canal. `svc-nominas` sale de Domain Admins.\n\nPropongo un procedimiento de rotación con la lista de usos que mantiene la empresa, parada previa y prueba de un inicio de sesión real, y una alerta en DC1 para los bloqueos de cuentas de servicio. La directiva de bloqueo y los eventos citados son de Microsoft.',
          rubric: [
            { id: 'r1', text: 'Explica la causa: rotación con un solo proceso reiniciado, tres procesos con la contraseña vieja y la cuenta de servicio bloqueada, no las de las personas', points: 3 },
            { id: 'r2', text: 'Da el alcance con cifras del expediente: bloqueo a las 07:36:20, 380 s hasta el nuevo bloqueo y nóminas caída de 08:00 a 08:34 (salvo el hueco tras las 08:12:40)', points: 2 },
            { id: 'r3', text: 'Dice qué se corrigió: procesos reiniciados antes del desbloqueo y la contraseña del script del cierre', points: 2 },
            { id: 'r4', text: 'Propone medidas concretas: LDAPS por nombre con la CA interna, salida de Domain Admins, procedimiento de rotación con lista y prueba real, alerta de bloqueos en DC1', points: 2 },
            { id: 'r5', text: 'Rotula lo que es del fabricante: la directiva de bloqueo y los eventos son de Microsoft', points: 1 },
          ],
          points: 10,
          explain:
            'El parte tiene que dejar claro que el fallo no fue «el directorio» ni «las contraseñas de la gente», sino una rotación sin inventario: la contraseña se cambió bien y la aplicación se actualizó a medias. La segunda parte es la que más importa a medio plazo: aunque nadie se hubiera quejado, la aplicación enseñaba desde su instalación las contraseñas del personal a cualquiera que mirara el tráfico. El alcance cuenta desde las 08:00, cuando empieza la jornada, hasta la primera persona dentro tras la contención, a las 08:34; en medio solo hubo el hueco que abrió el desbloqueo automático de las 08:12:40.',
          refs: [L_SEG, L_AD, L_LDAP],
        },
      ],
    },
  ],
  sources: [L_LDAP, L_AD, L_SEG, L_ENS, RFC4511, RFC4513, IANA, MS_FSMO, MS_LOCKOUT, MS_SIGNING, MS_CBT, MS_LDAPS, MS_GMSA, MS_PROTECTED, ENS],
};

export default op5s2;
