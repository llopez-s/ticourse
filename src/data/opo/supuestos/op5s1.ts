import type { Supuesto } from '../../../lib/supuesto';

// ---------------------------------------------------------------------------
// op5s1 — «El correo se muda a la nube» (bloque 5, Identidad corporativa;
// diseño). TODO el caso es un SUPUESTO: el canon (§7f) dice que hoy el
// Consorcio no tiene inquilino de Microsoft Entra ID ni correo en la nube.
//
// Fuentes únicas de cifras y valores:
// - docs/superpowers/sources/2026-11-29-op5-fuentes-microsoft.md (Microsoft
//   Learn; todo rotulado «valor del fabricante: Microsoft»): E1–E9, E11 (identidad
//   híbrida, Connect Sync / Cloud Sync, AD FS), D3 (dominio personalizado), D9–D13
//   y D18 (roles, emergencia, PIM, licencias), F1–F3, F7 (métodos, SMS,
//   intensidades), G1–G9 (acceso condicional), C1 (modelo de acceso empresarial).
// - docs/superpowers/sources/2026-11-29-op5-fuentes.md: §14 (NIST SP 800-63B-4)
//   y §17 (ENS, solo lo que copia del dossier de op6).
// Canon: docs/superpowers/canon/arcedo.md §7f (directorio, OU, convenciones de
// cuentas, directiva de contraseñas y bloqueo, SYNC1 10.20.72.13 solo en este
// supuesto), §7c (zona pública en el proveedor DNS, MX a correo.arcedo.example,
// cortafuegos de salida, DC1 y DC2), §7e (una sola línea a Internet de un
// operador, política del teletrabajo), §7b (Gerencia, Unidad de Seguridad de la
// Información, adm-reg).
//
// Hechos nuevos, solo dentro de este supuesto (a registrar en el canon):
// - Recuento de cuentas de usuario por OU: OU=Sede 214, OU=Oficinas 131,
//   OU=Cuentas de servicio 18, OU=Administracion 7 (los siete técnicos del
//   Servicio). Se sincronizan 345; quedan fuera 25.
// - La Unidad de Seguridad determina para el servicio de correo y ofimática en la
//   nube la categoría MEDIA (C, I y A en MEDIO; T en BAJO).
// - Propuesta inicial del Servicio: los siete técnicos como Global Administrator
//   permanente con su cuenta personal. Diseño resultante: dos cuentas de
//   emergencia solo en la nube con Global Administrator activo permanente y dos
//   técnicos con Global Administrator elegible en PIM (4 en total, menos de 5).
// - Algunas personas de las oficinas usan aún un programa de correo antiguo que
//   solo sabe pedir usuario y contraseña.
//
// Lo que no está en los dossiers y por eso no se pregunta: la duración por defecto de la activación en PIM y
// qué exige por dentro cada refuerzo del ENS. La regla del umbral del bloqueo inteligente frente al del AD sí
// está en el dossier de Microsoft (D20), pero es solo de PTA y este supuesto diseña PHS.
// ---------------------------------------------------------------------------

const L_AD = { label: 'Lección: Active Directory: dominio, roles, grupos y directivas', href: '/learn/op5m2' };
const L_NUBE = { label: 'Lección: Identidad en la nube y federación', href: '/learn/op5m4' };
const L_MFA = { label: 'Lección: MFA, modelos de control de acceso y acceso condicional', href: '/learn/op5m5' };
const L_DNS = { label: 'Lección: DNS: cómo funciona', href: '/learn/op3m1' };
const L_ENS = { label: 'Lección: Las medidas del anexo II', href: '/learn/op6m3' };

const MS_CONNECT = { label: 'Microsoft Learn (valor del fabricante): What is Microsoft Entra Connect', href: 'https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/whatis-azure-ad-connect' };
const MS_CLOUDSYNC = { label: 'Microsoft Learn (valor del fabricante): What is Microsoft Entra Cloud Sync', href: 'https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/what-is-cloud-sync' };
const MS_SYNCGUIDE = { label: 'Microsoft Learn (valor del fabricante): Connect Sync frente a Cloud Sync, guía de decisión', href: 'https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/connect-to-cloud-sync-decision-guide' };
const MS_STAGING = { label: 'Microsoft Learn (valor del fabricante): servidor en modo provisional de Connect Sync', href: 'https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-sync-staging-server' };
const MS_PHS = { label: 'Microsoft Learn (valor del fabricante): sincronización de hash de contraseñas', href: 'https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization' };
const MS_PTA = { label: 'Microsoft Learn (valor del fabricante): autenticación de paso a través, inicio rápido', href: 'https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-pta-quick-start' };
const MS_AUTHN = { label: 'Microsoft Learn (valor del fabricante): elegir el método de autenticación híbrida', href: 'https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/choose-ad-authn' };
const MS_ADFS = { label: 'Microsoft Learn (valor del fabricante): AD FS overview', href: 'https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/ad-fs-overview' };
const MS_DOMAIN = { label: 'Microsoft Learn (valor del fabricante): añadir un dominio personalizado', href: 'https://learn.microsoft.com/en-us/entra/fundamentals/add-custom-domain' };
const MS_ACCESS = { label: 'Microsoft Learn (valor del fabricante): modelo de acceso empresarial', href: 'https://learn.microsoft.com/en-us/security/privileged-access-workstations/privileged-access-access-model' };
const MS_METHODS = { label: 'Microsoft Learn (valor del fabricante): métodos de autenticación', href: 'https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-methods' };
const MS_PHONE = { label: 'Microsoft Learn (valor del fabricante): opciones de teléfono (SMS y voz)', href: 'https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-phone-options' };
const MS_NUMBER = { label: 'Microsoft Learn (valor del fabricante): coincidencia de número', href: 'https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-mfa-number-match' };
const MS_STRENGTH = { label: 'Microsoft Learn (valor del fabricante): intensidades de autenticación', href: 'https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-strengths' };
const MS_CA = { label: 'Microsoft Learn (valor del fabricante): qué es el acceso condicional', href: 'https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview' };
const MS_CAPOL = { label: 'Microsoft Learn (valor del fabricante): cómo se construyen las directivas de acceso condicional', href: 'https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-policies' };
const MS_COND = { label: 'Microsoft Learn (valor del fabricante): condiciones del acceso condicional', href: 'https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-conditions' };
const MS_GRANT = { label: 'Microsoft Learn (valor del fabricante): controles de concesión', href: 'https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-grant' };
const MS_LOC = { label: 'Microsoft Learn (valor del fabricante): ubicaciones de red', href: 'https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-assignment-network' };
const MS_REPORT = { label: 'Microsoft Learn (valor del fabricante): modo solo informe', href: 'https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-report-only' };
const MS_WHATIF = { label: 'Microsoft Learn (valor del fabricante): herramienta What If', href: 'https://learn.microsoft.com/en-us/entra/identity/conditional-access/what-if-tool' };
const MS_LEGACY = { label: 'Microsoft Learn (valor del fabricante): bloquear la autenticación heredada', href: 'https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-block-legacy-authentication' };
const MS_EMERG = { label: 'Microsoft Learn (valor del fabricante): cuentas de acceso de emergencia', href: 'https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access' };
const MS_BEST = { label: 'Microsoft Learn (valor del fabricante): buenas prácticas con los roles de Microsoft Entra', href: 'https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/best-practices' };
const MS_ROLES = { label: 'Microsoft Learn (valor del fabricante): roles integrados de Microsoft Entra', href: 'https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference' };
const MS_PIM = { label: 'Microsoft Learn (valor del fabricante): qué es Privileged Identity Management', href: 'https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure' };
const MS_PIMSET = { label: 'Microsoft Learn (valor del fabricante): ajustes de los roles en PIM', href: 'https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings' };
const MS_PROTECT = { label: 'Microsoft Learn (valor del fabricante): proteger Microsoft 365 de los ataques desde el entorno local (cuentas solo en la nube para los roles privilegiados)', href: 'https://learn.microsoft.com/en-us/entra/architecture/protect-m365-from-on-premises-attacks' };
const MS_TEMPLATES = { label: 'Microsoft Learn (valor del fabricante): plantillas de acceso condicional («Secure foundation»)', href: 'https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-policy-common' };
const MS_LIC = { label: 'Microsoft Learn (valor del fabricante): licencias de Microsoft Entra', href: 'https://learn.microsoft.com/en-us/entra/fundamentals/licensing' };
const NIST63B = { label: 'NIST SP 800-63B-4 (julio de 2025): contraseñas §3.1.1.2, OTP §3.1.4, PSTN §3.1.3.3 y §3.2.9, resistencia al phishing §3.2.5, AAL2 §2.2.2', href: 'https://csrc.nist.gov/pubs/sp/800/63/b/4/final' };
const ENS = { label: 'Real Decreto 311/2022 (ENS), anexo II: op.acc.3, op.acc.5 y op.acc.6', href: 'https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191' };

const op5s1: Supuesto = {
  id: 'op5s1',
  track: 'opo',
  sectionIds: ['op5'],
  version: 1,
  title: 'El correo se muda a la nube',
  brief: 'Supuesto: el Consorcio estudia llevar el correo y la ofimática a un servicio en la nube con Microsoft Entra ID «sin que cambie nada para nadie». Decide quién valida las contraseñas, qué se sincroniza desde el directorio y qué no debe salir nunca de él, qué segundo factor usa cada cual, qué directivas de acceso condicional se ponen y en qué orden, cuántos administradores globales hacen falta y cómo encaja todo con el ENS.',
  minutes: 60,
  prerequisites: ['op5m2', 'op5m4', 'op5m5'],
  dossier: [
    {
      id: 'd-encargo',
      title: 'Encargo de la Gerencia: el correo y la ofimática en la nube (supuesto)',
      kind: 'memo',
      body: [
        { t: 'callout', kind: 'warn', title: 'Supuesto', md: 'Todo este caso es un **supuesto**. Hoy el Consorcio no tiene inquilino de Microsoft Entra ID ni correo en la nube: su correo es propio, `correo.arcedo.example`. Los datos de Microsoft que aparecen son **valores del fabricante: Microsoft**, no de ninguna norma.' },
        { t: 'p', md: '**De:** Gerencia · **Para:** jefatura del Servicio de Informática y Comunicaciones · **Asunto:** estudio para llevar el correo y la ofimática a la nube' },
        {
          t: 'p',
          md: 'Queremos estudiar el paso del correo y de la ofimática a un servicio en la nube de Microsoft, que usa **Microsoft Entra ID** para las identidades. Antes de decidir nada, quiero vuestro diseño de la parte de identidad, con estas condiciones:',
        },
        {
          t: 'list',
          items: [
            '**Que no cambie nada para nadie**: cada persona tiene que entrar en el correo nuevo con el mismo nombre (`nombre.apellido@arcedo.example`) y la misma contraseña que usa hoy en su puesto. Las altas, las bajas y los cambios de contraseña se siguen haciendo en un solo sitio, el directorio del Consorcio.',
            '**Que el correo no dependa de la sede**: la sede tiene una sola línea a Internet, de un solo operador. Si un día se cae esa línea, o el CPD, quien esté trabajando desde casa o de viaje tiene que poder seguir entrando en el correo.',
            '**Ningún servidor nuevo** salvo el de sincronización, para el que el Servicio ya ha reservado `SYNC1` en el CPD. Nada que publicar en nuestra dirección pública.',
          ],
        },
      ],
    },
    {
      id: 'd-unidad',
      title: 'Lo que pide la Unidad de Seguridad de la Información (supuesto)',
      kind: 'memo',
      body: [
        { t: 'p', md: '**De:** Unidad de Seguridad de la Información · **Para:** Servicio de Informática y Comunicaciones · **Asunto:** condiciones de seguridad para el correo en la nube' },
        {
          t: 'list',
          items: [
            'Lo del lunes del registro empezó con la contraseña de una cuenta de administración, `adm-reg`, que según el análisis se robó con un correo de suplantación. No queremos que **ninguna contraseña que abre el dominio o una aplicación interna** se pueda probar también desde Internet.',
            'Queremos **enterarnos si la contraseña de alguien del Consorcio aparece en una filtración**, para obligar a cambiarla.',
            'Todo el mundo entrará al correo desde Internet: **segundo factor para todas las personas**, y para quien administre, uno que no se pueda robar con una página falsa.',
            'Cualquier diseño tiene que encajar con el ENS. La categoría del servicio la determinaremos nosotros cuando esté definido.',
          ],
        },
      ],
    },
    {
      id: 'd-directorio',
      title: 'Ficha del directorio y de la red actuales',
      kind: 'table',
      body: [
        { t: 'p', md: 'Datos del Servicio. Lo de Active Directory es comportamiento del fabricante (**valor del fabricante: Microsoft**). Los recuentos de cuentas son de hoy y **son datos de este supuesto**.' },
        {
          t: 'table',
          headers: ['Aspecto', 'Dato'],
          rows: [
            ['Bosque y dominio', 'Un bosque con un solo dominio, `ad.arcedo.example` (NetBIOS `ARCEDO`); DN base `DC=ad,DC=arcedo,DC=example`. Sin dominios hijos ni confianzas con otras organizaciones.'],
            ['Controladores', 'DC1 `10.20.72.11` (los cinco roles FSMO) y DC2 `10.20.72.12`; los dos son catálogo global y DNS interno. Un solo sitio: la sede con su CPD. Las oficinas comarcales autentican contra DC1 y DC2 a través de la WAN.'],
            ['Federación', 'No hay AD FS ni ningún otro servidor de federación.'],
            ['Nube', 'No hay inquilino de Microsoft Entra ID. `SYNC1`, `10.20.72.13`, en el CPD, está reservado para la sincronización y todavía no tiene nada instalado.'],
            ['Cuentas personales', '`sAMAccountName` `nombre.apellido`; UPN `nombre.apellido@arcedo.example` (sufijo UPN alternativo `arcedo.example`, igual que el correo).'],
            ['Cuentas de administración', 'Separadas de las personales: `adm-<nombre>`, en `OU=Administracion`.'],
            ['Cuentas de servicio', '`svc-<aplicación>`, como `svc-nominas`, con la que la aplicación de nóminas consulta el directorio por LDAP, en `OU=Cuentas de servicio`.'],
            ['Directiva de contraseñas y bloqueo del dominio', 'Longitud mínima **12**, historial **24**, umbral de bloqueo **10** intentos fallidos, duración del bloqueo **15 min**, restablecer el contador tras **15 min**. Las cuentas `adm-*` tienen una directiva específica con longitud mínima **15**.'],
            ['DNS público', 'La zona `arcedo.example` está en el proveedor de DNS externo (`ns1.proveedor-dns.example` y `ns2.proveedor-dns.example`). Su MX apunta a `correo.arcedo.example`.'],
            ['Salida a Internet', 'Una sola línea de un operador. Una única dirección pública, `203.0.113.10`, con reenvío de puertos. El cortafuegos de salida solo deja salir el tráfico web desde el proxy.'],
          ],
        },
        {
          t: 'table',
          headers: ['Unidad organizativa (bajo el DN base)', 'Qué contiene', 'Cuentas de usuario hoy (dato del supuesto)'],
          rows: [
            ['`OU=Sede` (dentro de `OU=Personal`)', 'Personal de la sede', '214'],
            ['`OU=Oficinas` (dentro de `OU=Personal`)', 'Personal de las tres oficinas comarcales', '131'],
            ['`OU=Cuentas de servicio`', 'Cuentas `svc-*` de las aplicaciones', '18'],
            ['`OU=Administracion`', 'Cuentas `adm-*` de los siete técnicos del Servicio', '7'],
            ['`OU=Equipos` y `OU=Grupos`', 'Puestos, servidores y grupos `GG-*` y `DL-*`', '—'],
          ],
        },
      ],
    },
    {
      id: 'd-hibrida',
      title: 'Extractos de la documentación de Microsoft: métodos de autenticación híbrida',
      kind: 'table',
      body: [
        { t: 'p', md: 'Paráfrasis de Microsoft Learn, consultado el 2026-11-29. **Valor del fabricante: Microsoft**, no de ninguna norma.' },
        {
          t: 'table',
          headers: ['Método', 'Qué dice la documentación'],
          rows: [
            ['Sincronización de hash de contraseñas (*password hash synchronization*, PHS)', 'Se ejecuta cada **2 minutos**. El agente toma del directorio el hash MD4 de la contraseña, le añade una sal de **10 bytes** por usuario y lo pasa por PBKDF2 con **1.000** iteraciones de HMAC-SHA256. A Entra ID viaja el hash de ese hash, nunca el MD4 original. La contraseña la comprueba Entra ID.'],
            ['Autenticación de paso a través (*pass-through authentication*, PTA)', 'Unos agentes ligeros instalados en servidores locales comprueban cada contraseña contra el directorio. Solo abren conexiones salientes (puerto 443). En producción, **3 agentes como mínimo**; como mucho, **40** por inquilino. Sus servidores se tratan como sistemas de nivel 0 (*Tier 0*) y se endurecen como un controlador de dominio.'],
            ['Federación', 'Entra ID delega la autenticación en un sistema externo de confianza, por ejemplo AD FS. Sobre AD FS, Microsoft dice que, en lugar de actualizarlo a su última versión, recomienda encarecidamente migrar a Microsoft Entra ID. La página no da fecha de retirada.'],
            ['Microsoft Entra ID Protection', 'Su informe de usuarios con credenciales filtradas (*Users with leaked credentials*) necesita PHS, sea cual sea el método con el que se inicia sesión.'],
          ],
        },
        { t: 'p', md: 'Notas del árbol de decisión de Microsoft (el árbol es una imagen; estas son sus cinco notas, resumidas):' },
        {
          t: 'list',
          ordered: true,
          items: [
            'Entra ID puede comprobar las credenciales sin ningún componente local.',
            'Entra ID puede delegar la autenticación en un proveedor de confianza, como AD FS.',
            'Aplicar en cada inicio de sesión las directivas del AD de cada usuario (cuenta caducada o deshabilitada, contraseña caducada, cuenta bloqueada, horario permitido) exige componentes locales.',
            'Algunas funciones de inicio de sesión no son nativas de Entra ID.',
            'ID Protection necesita PHS.',
          ],
        },
      ],
    },
    {
      id: 'd-sync',
      title: 'Nota del Servicio sobre SYNC1 y extractos de Microsoft sobre las dos herramientas de sincronización',
      kind: 'table',
      unlockedBy: 'f1',
      body: [
        { t: 'p', md: '**Nota del Servicio.** Con la sincronización de hash elegida, en `SYNC1` queremos lo más sencillo de mantener: un componente que se actualice solo y se configure desde la nube, y que si mañana hace falta una reserva podamos añadir otra instancia **activa** en otro servidor sin cambiar de herramienta.' },
        { t: 'p', md: 'Extractos de Microsoft Learn (paráfrasis). **Valor del fabricante: Microsoft.**' },
        {
          t: 'table',
          headers: ['Herramienta', 'Qué dice la documentación'],
          rows: [
            ['Microsoft Entra Connect Sync', 'Azure AD Connect V1 se retiró el **31-8-2022**: hay que usar Microsoft Entra Connect V2. Ciclo de sincronización por defecto cada **30 minutos**. Un servidor en **modo provisional** (*staging mode*) importa y sincroniza pero **no exporta**, ni sincroniza contraseñas: sirve de reserva lista para tomar el relevo y tiene su propia base de datos SQL.'],
            ['Microsoft Entra Cloud Sync', 'Usa el **agente de aprovisionamiento** de Microsoft Entra: ligero, **solo conexiones salientes** y actualización automática. El servicio de aprovisionamiento sincroniza **cada dos minutos** y usa SCIM. Admite **varios agentes activos** y bosques desconectados. Límites: **150.000** objetos por dominio y grupos de **50.000** miembros (Connect Sync: grupos de hasta 250.000 miembros y sin límite de objetos por dominio).'],
            ['Lo que tienen las dos (guía de decisión)', 'Sincronización de hash de contraseñas (paridad completa), escritura de contraseñas de vuelta al directorio, filtrado por unidad organizativa e inicio de sesión único de conexión directa (Seamless SSO).'],
            ['Lo que solo tiene Connect Sync (guía de decisión)', 'Configurar PTA y AD FS, reglas de sincronización avanzadas, referencias entre bosques, fusión de atributos de varios dominios y escritura de dispositivos de vuelta al directorio.'],
            ['Lo que solo tiene Cloud Sync (guía de decisión)', 'Bosques desconectados, varias instancias activas, aprovisionamiento de grupos hacia el AD, aprovisionamiento a demanda y configuración desde la nube.'],
            ['Migración', 'Microsoft ofrece una herramienta guiada para pasar de Connect Sync a Cloud Sync; si un escenario no está soportado, recomienda seguir con Connect Sync.'],
          ],
        },
      ],
    },
    {
      id: 'd-acta',
      title: 'Acta de la reunión del Servicio con la Unidad de Seguridad (supuesto)',
      kind: 'acta',
      unlockedBy: 'f2',
      body: [
        { t: 'p', md: 'Reunión para preparar el segundo factor y las reglas de acceso del correo en la nube. Puntos tratados:' },
        {
          t: 'list',
          ordered: true,
          items: [
            'Para el teletrabajo, la política actual ya pide la contraseña del dominio y un segundo factor en otro dispositivo.',
            'El Servicio propone que el segundo factor de todo el mundo sea **un código por SMS**, «porque todo el mundo tiene móvil y no hay que explicar nada».',
            'Los siete técnicos administrarán el inquilino también desde casa.',
            'Algunas personas de las oficinas usan todavía un **programa de correo antiguo que solo sabe pedir usuario y contraseña**.',
            'La Unidad insiste: nadie del Servicio puede quedarse sin poder entrar en el inquilino si una regla sale mal, y antes de cortarle el acceso a nadie hay que saber a quién afecta.',
          ],
        },
      ],
    },
    {
      id: 'd-ca',
      title: 'Extractos de Microsoft sobre el acceso condicional',
      kind: 'table',
      unlockedBy: 'f3',
      body: [
        { t: 'p', md: 'Paráfrasis de Microsoft Learn. **Valor del fabricante: Microsoft.** El acceso condicional necesita licencia **Microsoft Entra ID P1**.' },
        {
          t: 'table',
          headers: ['Aspecto', 'Qué dice la documentación'],
          rows: [
            ['Qué es', 'El motor de directivas de confianza cero de Microsoft: reúne señales, decide y aplica. En su forma más simple, sentencias «si… entonces…». Se aplica **después** de la autenticación de primer factor.'],
            ['Señales', 'Usuario, grupo o agente; ubicación IP; dispositivo; aplicación; riesgo.'],
            ['Asignaciones y condiciones', 'Usuarios y grupos (incluidos y excluidos), recursos de destino, red (ubicaciones), riesgo, plataformas de dispositivo y **aplicaciones cliente**: navegador; aplicaciones móviles y de escritorio; y las heredadas, **clientes de Exchange ActiveSync** y **otros clientes**.'],
            ['Controles de concesión', '**Bloquear el acceso**, o conceder exigiendo: autenticación multifactor, una **intensidad de autenticación**, dispositivo marcado como conforme, dispositivo unido de forma híbrida, directiva de protección de aplicaciones, cambio de contraseña, corrección del riesgo o condiciones de uso.'],
            ['Modo solo informe (*report-only*)', 'La directiva se evalúa y queda registrado lo que habría hecho, pero no se aplica.'],
            ['Herramienta What If', 'Simula un inicio de sesión y muestra qué directivas se aplicarían a un usuario.'],
            ['Cuentas de emergencia', 'Se excluyen de las directivas que bloquean o restringen el acceso; hay que probarlas con regularidad (por ejemplo, cada trimestre) y vigilar sus registros de inicio de sesión y de auditoría.'],
          ],
        },
      ],
    },
    {
      id: 'd-propuesta',
      title: 'Propuesta inicial del Servicio para administrar el inquilino (supuesto)',
      kind: 'memo',
      unlockedBy: 'f4',
      body: [
        { t: 'p', md: 'Borrador que el Servicio escribió antes de empezar este estudio:' },
        {
          t: 'quote',
          md: 'Los siete técnicos del Servicio tendrán el rol **Global Administrator de forma permanente**, cada uno con su cuenta personal `nombre.apellido@arcedo.example`, la misma con la que leen su correo. Así cualquiera puede resolver una urgencia a cualquier hora. Con el segundo factor, va protegido.',
        },
      ],
    },
    {
      id: 'd-roles',
      title: 'Extractos de Microsoft sobre roles, PIM y licencias',
      kind: 'table',
      unlockedBy: 'f4',
      body: [
        { t: 'p', md: 'Paráfrasis de Microsoft Learn. **Valor del fabricante: Microsoft.**' },
        {
          t: 'table',
          headers: ['Aspecto', 'Qué dice la documentación'],
          rows: [
            ['Global Administrator', 'Rol privilegiado con acceso a todas las funciones administrativas de Entra ID y de los servicios que usan sus identidades.'],
            ['Otros roles integrados', '**Global Reader**: la contrapartida de solo lectura. **Privileged Role Administrator**: gestiona las asignaciones de roles y PIM. **Conditional Access Administrator**: gestiona el acceso condicional. **Hybrid Identity Administrator**: gestiona la sincronización desde el AD y los métodos de autenticación híbrida.'],
            ['PIM (*Privileged Identity Management*)', 'Acceso privilegiado **justo a tiempo** (*just-in-time*); asignaciones con fecha de inicio y de fin; asignaciones **elegibles** (hay que activarlas) y **activas**; aprobación, justificación y notificaciones; revisiones de acceso. Impide quitar la última asignación activa de Global Administrator y de Privileged Role Administrator.'],
            ['Ajustes de activación en PIM', 'Duración máxima de la activación: de **1 a 24 horas**. Al activar se puede exigir MFA, un contexto de autenticación del acceso condicional, una justificación y una aprobación.'],
            ['Licencias', 'Acceso condicional: **Microsoft Entra ID P1**. PIM: **Microsoft Entra ID P2**, Microsoft Entra ID Governance, Microsoft Entra Suite o Microsoft 365 E7. Acceso condicional basado en riesgo: **P2**.'],
          ],
        },
      ],
    },
    {
      id: 'd-ens',
      title: 'ENS: valoración del servicio (supuesto) y filas del anexo II',
      kind: 'norma',
      unlockedBy: 'f4',
      body: [
        { t: 'p', md: '**Supuesto:** la Unidad de Seguridad de la Información determina para el servicio de correo y ofimática en la nube la categoría **MEDIA**, con C, I y A en MEDIO y T en BAJO. Cada medida se lee en la columna del nivel de las dimensiones por las que se exige.' },
        {
          t: 'table',
          headers: ['Medida', 'Se exige por', 'BAJO', 'MEDIO', 'ALTO'],
          rows: [
            ['op.acc.3 Segregación de funciones y tareas', 'C I T A', 'n.a.', 'aplica', '+ R1'],
            ['op.acc.5 Mecanismo de autenticación (usuarios externos)', 'C I T A', '+ [R1 o R2 o R3 o R4]', '+ [R2 o R3 o R4] + R5', '+ [R2 o R3 o R4] + R5'],
            ['op.acc.6 Mecanismo de autenticación (usuarios de la organización)', 'C I T A', '+ [R1 o R2 o R3 o R4] + R8 + R9', '+ [R1 o R2 o R3 o R4] + R5 + R8 + R9', '+ [R1 o R2 o R3 o R4] + R5 + R6 + R7 + R8 + R9'],
          ],
        },
        { t: 'p', md: 'Refuerzos de op.acc.6: R1 Contraseñas · R2 Contraseña + otro factor de autenticación · R3 Certificados · R4 Certificados en dispositivo físico · R5 Registro · R6 Limitación de la ventana de acceso · R7 Suspensión por no utilización · R8 Doble factor para acceso desde o a través de zonas no controladas · R9 Acceso remoto. «n.a.» = no aplica a efectos de cumplimiento; `[Rn o Rm]` = elegir uno.' },
      ],
    },
  ],
  phases: [
    // -----------------------------------------------------------------------
    {
      id: 'f1',
      title: 'Quién comprueba la contraseña',
      context:
        'Supuesto. Lo primero es decidir cómo se comprueba la contraseña de cada persona cuando entre en el correo de la nube. Lee el encargo de la Gerencia, lo que pide la Unidad de Seguridad, la ficha del directorio y los extractos de Microsoft sobre los tres métodos de autenticación híbrida.',
      carry:
        'Se elige la sincronización de hash de contraseñas (PHS): Entra ID comprueba la contraseña con el hash del hash que le llega desde el directorio, así que el correo sigue funcionando aunque se caiga la línea de la sede o el CPD, no hace falta ningún servidor más que el de sincronización y el informe de credenciales filtradas queda disponible. PTA y la federación quedan descartadas. El precio: Entra ID no consulta el directorio en cada inicio de sesión.',
      tasks: [
        {
          id: 'f1t1',
          kind: 'choice',
          topic: 'op5m4',
          prompt: '¿Con qué método se comprobará la contraseña de cada persona al entrar en el correo de la nube?',
          options: [
            { id: 'a', text: 'Autenticación de paso a través (PTA): agentes en servidores del CPD comprueban cada contraseña contra el directorio en el momento' },
            { id: 'b', text: 'Federación con un AD FS nuevo en el CPD, para que la contraseña no salga nunca del Consorcio' },
            { id: 'c', text: 'Sincronización de hash de contraseñas (PHS): Entra ID comprueba la contraseña con el hash del hash que le llega desde el directorio' },
            { id: 'd', text: 'Cuentas creadas solo en la nube, cada una con una contraseña propia distinta de la del dominio' },
          ],
          answer: 'c',
          points: 8,
          hint: { text: 'Para cada método, pregúntate qué pasa con el correo de quien está en casa si se cae la línea de la sede.', cost: 2 },
          explain:
            'Valor del fabricante: Microsoft. Con PHS la contraseña la comprueba Entra ID, sin ningún componente local en cada inicio de sesión (nota 1 del árbol de decisión): si se cae la línea de la sede o el CPD, quien esté en casa sigue entrando, y solo hace falta `SYNC1`. Además, el informe de credenciales filtradas que pide la Unidad necesita PHS sea cual sea el método, y la propia guía de Microsoft recomienda PHS para la autenticación en la nube. PTA tienta porque cada inicio de sesión mira el directorio en el momento, pero depende de agentes en el CPD que salen por la única línea de la sede: si cae, nadie entra al correo, tampoco desde casa; y Microsoft pide al menos 3 agentes en producción, en servidores de nivel 0. La federación necesita servidores nuevos de AD FS, que hoy no existen, depende igual del CPD, y Microsoft recomienda dejar AD FS y migrar a Entra ID. Las cuentas solo en la nube rompen la primera condición: otra contraseña y otro sitio para las altas y las bajas. Asociar cada nota del árbol a un método concreto es deducción del curso: Microsoft solo publica las notas.',
          refs: [L_NUBE, MS_AUTHN, MS_PHS, MS_PTA, MS_ADFS],
        },
        {
          id: 'f1t2',
          kind: 'cite',
          topic: 'op5m4',
          prompt: 'Señala los documentos que, juntos, justifican descartar PTA y la federación y quedarse con PHS.',
          answerSets: [
            ['d-encargo', 'd-hibrida'],
            ['d-encargo', 'd-hibrida', 'd-unidad'],
            ['d-encargo', 'd-hibrida', 'd-directorio'],
            ['d-encargo', 'd-hibrida', 'd-unidad', 'd-directorio'],
          ],
          points: 4,
          explain:
            'El encargo pone las dos condiciones que descartan PTA y la federación: el correo no puede depender de la sede y no se admite ningún servidor nuevo salvo el de sincronización. Los extractos de Microsoft dicen por qué chocan: PTA necesita agentes locales (3 como mínimo) y la federación, un sistema de federación como AD FS; y que ID Protection necesita PHS. Con uno solo no basta: el encargo no dice nada de cómo funciona cada método, y los extractos no dicen qué necesita el Consorcio. Pueden acompañarlos lo que pide la Unidad (enterarse de las contraseñas filtradas) y la ficha del directorio (hoy no hay ningún AD FS).',
          refs: [L_NUBE, MS_AUTHN],
        },
        {
          id: 'f1t3',
          kind: 'multi',
          topic: 'op5m4',
          prompt: 'Sobre la decisión, marca **todas** las afirmaciones ciertas (valor del fabricante: Microsoft).',
          options: [
            { id: 'a', text: 'Con PHS, a Entra ID no llega el hash MD4 del directorio, sino un hash de ese hash, con sal de 10 bytes y 1.000 iteraciones de HMAC-SHA256 en PBKDF2' },
            { id: 'b', text: 'Con PHS, Entra ID no consulta el directorio en cada inicio de sesión: aplicar en cada entrada el estado de la cuenta en el AD (bloqueada, deshabilitada, fuera de horario) exige componentes locales' },
            { id: 'c', text: 'Los agentes de PTA solo abren conexiones salientes, pero dependen de que el CPD y su salida a Internet estén en pie' },
            { id: 'd', text: 'Con PHS hay que abrir en `203.0.113.10` un puerto de entrada para que Entra ID pregunte al directorio' },
            { id: 'e', text: 'Para tener el informe de credenciales filtradas con PTA basta con PTA: ID Protection lo saca de los agentes' },
            { id: 'f', text: 'Microsoft fija una fecha de retirada de AD FS, y por eso se descarta la federación' },
          ],
          answer: ['a', 'b', 'c'],
          points: 8,
          explain:
            'La primera y la tercera salen de la documentación de Microsoft, y la segunda se deduce de sus notas 1 y 3: el agente amplía el hash MD4, le añade la sal de 10 bytes y lo pasa por PBKDF2 con 1.000 iteraciones de HMAC-SHA256, así que a Entra ID viaja el hash del hash; la nota 3 del árbol de decisión dice que aplicar en cada inicio de sesión las directivas del AD de cada usuario exige componentes locales, y con PHS no los hay; y los agentes de PTA solo salen hacia fuera, pero si cae el CPD o la línea de la sede no hay quién compruebe las contraseñas. Lo falso: PHS no abre ningún puerto de entrada, porque Entra ID no pregunta nada al directorio; ID Protection necesita PHS para ese informe sea cual sea el método, también con PTA; y Microsoft no da fecha de retirada de AD FS: recomienda migrar a Entra ID en lugar de actualizarlo, que es otra cosa.',
          refs: [L_NUBE, MS_PHS, MS_PTA, MS_AUTHN, MS_ADFS],
        },
      ],
    },
    // -----------------------------------------------------------------------
    {
      id: 'f2',
      title: 'Qué se sincroniza y qué no sale nunca',
      context:
        'Supuesto. Ahora, qué copia el directorio a la nube y con qué herramienta. Mira la nota del Servicio sobre `SYNC1` y los extractos de Microsoft sobre las dos herramientas. Aquí se decide **qué unidades organizativas entran en la sincronización**, no cómo se configura el filtro en cada herramienta. Los equipos y los grupos se dejan para una segunda fase.',
      carry:
        'Se instala Microsoft Entra Cloud Sync, con su agente de aprovisionamiento en `SYNC1` (`10.20.72.13`), y se le prevé la salida hacia Microsoft. Entran en la sincronización `OU=Sede` y `OU=Oficinas`: 345 cuentas de personas. Las cuentas `adm-*` y las `svc-*` no salen nunca del directorio. El dominio `arcedo.example` se añade al inquilino y se verifica con un registro TXT en la zona del proveedor DNS, sin tocar el MX.',
      tasks: [
        {
          id: 'f2t1',
          kind: 'choice',
          topic: 'op5m4',
          prompt: '¿Qué herramienta de sincronización se instala?',
          options: [
            { id: 'a', text: 'Azure AD Connect V1 en `SYNC1`, que es la versión más probada' },
            { id: 'b', text: 'Microsoft Entra Connect Sync en `SYNC1`, en modo provisional (staging mode) hasta la migración, para que vaya copiando las cuentas a la nube sin riesgo' },
            { id: 'c', text: 'Microsoft Entra Connect Sync en `SYNC1`, porque hay que configurar PTA' },
            { id: 'd', text: 'Microsoft Entra Cloud Sync, con su agente de aprovisionamiento en `SYNC1`' },
          ],
          answer: 'd',
          points: 6,
          hint: { text: 'Compara la nota del Servicio con la fila de lo que solo tiene cada herramienta.', cost: 2 },
          explain:
            'Valor del fabricante: Microsoft. El Servicio pide un componente que se actualice solo, que se configure desde la nube y al que se pueda añadir otra instancia activa: es lo que Microsoft describe para Cloud Sync (agente ligero, solo conexiones salientes, actualización automática, varios agentes activos, configuración desde la nube). Y la sincronización de hash de contraseñas, la decisión de la fase 1, la tienen las dos herramientas por igual. En Connect Sync, la reserva es un servidor en modo provisional, con su propia base de datos SQL, que no exporta: no es otra instancia activa. Y nada de lo que solo tiene Connect Sync hace falta aquí: no hay PTA ni AD FS, no hay varios bosques ni varios dominios, y 345 cuentas están lejísimos de los 150.000 objetos por dominio de Cloud Sync. Azure AD Connect V1 se retiró el 31-8-2022. Un servidor de Connect Sync en modo provisional no exporta nada ni sincroniza contraseñas: no copiaría ni una cuenta a la nube. Y PTA ya se descartó.',
          refs: [L_NUBE, MS_CLOUDSYNC, MS_SYNCGUIDE, MS_CONNECT, MS_STAGING],
        },
        {
          id: 'f2t2',
          kind: 'table',
          topic: 'op5m4',
          prompt: 'Decide qué unidades organizativas entran en la sincronización.',
          fields: [{ id: 'sync', label: '¿Entra en la sincronización?', options: ['Sí', 'No'] }],
          rows: [
            { id: 'sede', label: '`OU=Sede` (dentro de `OU=Personal`)', answer: { sync: 'Sí' } },
            { id: 'admin', label: '`OU=Administracion`', answer: { sync: 'No' } },
            { id: 'ofi', label: '`OU=Oficinas` (dentro de `OU=Personal`)', answer: { sync: 'Sí' } },
            { id: 'svc', label: '`OU=Cuentas de servicio`', answer: { sync: 'No' } },
          ],
          points: 4,
          explain:
            'Las personas de la sede y de las oficinas tienen que entrar al correo con su nombre y su contraseña: sus unidades entran. Las cuentas `adm-*` abren el dominio: con PHS, su contraseña serviría también en Internet, que es justo lo que la Unidad no quiere después de lo de `adm-reg`; y el modelo de acceso empresarial de Microsoft pide que desde un plano inferior no se pueda controlar uno superior. Las `svc-*` no son personas ni leen correo; si se sincronizaran, la contraseña de, por ejemplo, `svc-nominas` se podría probar desde Internet. Es mínimo privilegio: a la nube solo va lo que hace falta allí. Según la guía de decisión de Microsoft, las dos herramientas admiten filtrar por unidad organizativa (valor del fabricante); aquí solo se decide qué entra, no cómo se configura.',
          refs: [L_NUBE, L_AD, MS_ACCESS, MS_SYNCGUIDE],
        },
        {
          id: 'f2t3',
          kind: 'numeric',
          topic: 'op5m4',
          prompt: 'Con esa decisión, ¿cuántas cuentas de usuario se sincronizan hoy?',
          answer: 345,
          unit: 'cuentas',
          points: 4,
          explain:
            'Solo `OU=Sede` y `OU=Oficinas`: 214 + 131 = 345 cuentas. Quedan fuera las 18 `svc-*` y las 7 `adm-*`, 25 en total. Tienta sumar todo (370), pero eso subiría a la nube justo las cuentas que la Unidad quiere dentro. Y 345 objetos están muy por debajo del límite de Cloud Sync, 150.000 por dominio (valor del fabricante: Microsoft).',
          refs: [L_NUBE, MS_SYNCGUIDE],
        },
        {
          id: 'f2t4',
          kind: 'multi',
          topic: 'op5m4',
          prompt: 'Para que las personas entren con `nombre.apellido@arcedo.example` y la sincronización funcione, marca **todo** lo que hay que hacer o es cierto.',
          options: [
            { id: 'a', text: 'Añadir `arcedo.example` al inquilino como dominio personalizado y verificarlo con un registro TXT en la zona pública, que está en el proveedor de DNS externo' },
            { id: 'b', text: 'Sustituir el dominio inicial `<inquilino>.onmicrosoft.com` por `arcedo.example`' },
            { id: 'c', text: 'Verificar el dominio cambiando ya el MX de `arcedo.example` para que apunte a la nube' },
            { id: 'd', text: 'El agente de `SYNC1` solo abre conexiones salientes: no hay que abrir ningún puerto de entrada en `203.0.113.10`' },
            { id: 'e', text: 'Prever la salida de `SYNC1` hacia Microsoft, porque hoy el cortafuegos de salida solo deja salir el tráfico web desde el proxy' },
            { id: 'f', text: 'Con la sincronización en marcha, DC1 y DC2 dejan de hacer falta para entrar en los puestos' },
          ],
          answer: ['a', 'd', 'e'],
          points: 6,
          explain:
            'Valor del fabricante: Microsoft. Un inquilino nace con un dominio inicial `<inquilino>.onmicrosoft.com` que no se puede cambiar ni borrar: se añaden dominios personalizados y se verifican con un registro TXT o MX en el DNS. Aquí, la zona está en el proveedor externo, y TXT es lo prudente: el MX de hoy lleva el correo a `correo.arcedo.example`, y cambiarlo ahora mandaría el correo a la nube antes de migrar. El agente de Cloud Sync solo abre conexiones salientes, así que no se abre nada en la dirección pública; pero sale a Internet, y el cortafuegos de salida del Consorcio solo deja salir el tráfico web desde el proxy, así que hay que prever esa salida. Y la sincronización copia cuentas a la nube: los puestos siguen autenticándose contra DC1 y DC2.',
          refs: [L_NUBE, L_DNS, MS_DOMAIN, MS_CLOUDSYNC],
        },
      ],
    },
    // -----------------------------------------------------------------------
    {
      id: 'f3',
      title: 'El segundo factor',
      context:
        'Supuesto. Todas las personas entrarán al correo desde Internet. Lee el acta de la reunión del Servicio con la Unidad y decide qué segundo factor usa cada cual.',
      carry:
        'Segundo factor para todas las personas. Quien administre usa métodos resistentes al *phishing* (llave FIDO2, Windows Hello para empresas o autenticación basada en certificados). El resto, Microsoft Authenticator con coincidencia de número, con la opción de una llave para quien la quiera. El SMS no es el método general: solo como excepción documentada, con alternativa y plan para dejarlo. En la nube, la contraseña del dominio, de 12 caracteres como mínimo, se usa siempre dentro de MFA.',
      tasks: [
        {
          id: 'f3t1',
          kind: 'choice',
          topic: 'op5m5',
          prompt: '¿Qué segundo factor deben usar las cuentas con roles de administración en la nube?',
          options: [
            { id: 'a', text: 'Microsoft Authenticator con notificación y coincidencia de número, que es lo más cómodo para administrar desde casa' },
            { id: 'b', text: 'Un método resistente al phishing: llave de seguridad FIDO2, Windows Hello para empresas o autenticación basada en certificados' },
            { id: 'c', text: 'Un código por SMS al móvil corporativo de cada técnico' },
            { id: 'd', text: 'Un código TOTP de un token físico, porque es hardware' },
          ],
          answer: 'b',
          points: 6,
          hint: { text: 'La Unidad pide un factor «que no se pueda robar con una página falsa». ¿Cuál de estos se teclea a mano o se aprueba sin saber dónde?', cost: 2 },
          explain:
            'Microsoft recomienda métodos resistentes al *phishing* y da su lista: Windows Hello para empresas, credencial de plataforma de macOS, claves de acceso (*passkeys*) FIDO2 y llaves FIDO2, claves de acceso en Authenticator y autenticación basada en certificados (valor del fabricante). La NIST SP 800-63B-4 explica por qué: la resistencia al *phishing* exige autenticación criptográfica que no dependa de la atención de la persona, como el enlace al nombre del verificador de WebAuthn y FIDO2; lo que se teclea a mano, un OTP o un código fuera de banda, no cuenta (§3.2.5). Por eso el TOTP cae aunque venga en un token físico (§3.1.4), y el SMS también. Authenticator con coincidencia de número mejora la notificación simple, pero Microsoft no lo pone entre los resistentes: es lo que tienta. Y la contraseña de `adm-reg` se robó con un correo de suplantación: justo el ataque que estos métodos están pensados para frenar.',
          refs: [L_MFA, MS_METHODS, MS_NUMBER, NIST63B],
        },
        {
          id: 'f3t2',
          kind: 'table',
          topic: 'op5m5',
          prompt: 'Clasifica cada método según sea o no resistente al *phishing*.',
          fields: [{ id: 'res', label: '¿Resistente al phishing?', options: ['Sí', 'No'] }],
          rows: [
            { id: 'sms', label: 'Código por SMS', answer: { res: 'No' } },
            { id: 'fido', label: 'Llave de seguridad FIDO2', answer: { res: 'Sí' } },
            { id: 'push', label: 'Microsoft Authenticator: notificación con coincidencia de número', answer: { res: 'No' } },
            { id: 'whfb', label: 'Windows Hello para empresas', answer: { res: 'Sí' } },
            { id: 'totp', label: 'Código TOTP de una aplicación o de un token', answer: { res: 'No' } },
            { id: 'cba', label: 'Autenticación basada en certificados', answer: { res: 'Sí' } },
          ],
          points: 6,
          explain:
            'Resistentes, en la lista de Microsoft (valor del fabricante): Windows Hello para empresas, las llaves FIDO2 y la autenticación basada en certificados. Microsoft dice que el SMS, el OTP por correo y las aplicaciones de autenticación son vulnerables al *phishing* remoto. La NIST SP 800-63B-4 llega a lo mismo por otro lado: un OTP no es resistente (§3.1.4), y lo que se introduce a mano no se considera resistente (§3.2.5). La coincidencia de número es la trampa: está activada para todas las notificaciones de Authenticator, pero Microsoft no pone esas notificaciones entre los métodos resistentes, y no impide que una página falsa reciba la aprobación.',
          refs: [L_MFA, MS_METHODS, MS_NUMBER, NIST63B],
        },
        {
          id: 'f3t3',
          kind: 'multi',
          topic: 'op5m5',
          prompt: 'Sobre la propuesta del SMS para todos y sobre las contraseñas, marca **todas** las afirmaciones ciertas.',
          options: [
            { id: 'a', text: 'Microsoft recomienda dejar el SMS y las llamadas de voz como MFA y usar métodos más modernos' },
            { id: 'b', text: 'La NIST SP 800-63B-4 trata la red telefónica (SMS o voz) como autenticador restringido: quien lo acepte debe ofrecer una alternativa, avisar de los riesgos, evaluarlos y tener un plan para dejarlo' },
            { id: 'c', text: 'El inicio de sesión solo con SMS, sin contraseña, no cumple ninguna de las intensidades de autenticación integradas de Microsoft' },
            { id: 'd', text: 'La longitud mínima del dominio, 12, cumple el mínimo de la NIST SP 800-63B-4 para una contraseña usada dentro de MFA (8), aunque no el de una contraseña como único factor (15)' },
            { id: 'e', text: 'La NIST SP 800-63B-4 prohíbe el SMS como autenticador' },
            { id: 'f', text: 'Un código por SMS es resistente al phishing, porque llega a otro dispositivo' },
            { id: 'g', text: 'La NIST SP 800-63B-4 exige cambiar la contraseña periódicamente' },
          ],
          answer: ['a', 'b', 'c', 'd'],
          points: 6,
          explain:
            'Microsoft recomienda abandonar el SMS y la voz como MFA (valor del fabricante), y ninguna de sus intensidades de autenticación integradas acepta el inicio de sesión solo con SMS, aunque contraseña más SMS sí cumple la intensidad «Multifactor authentication strength». La 63B-4 no prohíbe la red telefónica: la llama autenticador restringido, el único en la fecha de publicación, y pide alternativa, aviso, evaluación del riesgo y plan de migración (§3.1.3.3 y §3.2.9). En contraseñas, pide 15 caracteres como mínimo si son el único factor y 8 si van dentro de MFA, y prohíbe exigir cambios periódicos si no hay indicios de compromiso (§3.1.1.2). Que el código llegue a otro dispositivo no lo hace resistente: se teclea a mano en la página, sea la buena o la falsa.',
          refs: [L_MFA, MS_PHONE, MS_STRENGTH, NIST63B],
        },
      ],
    },
    // -----------------------------------------------------------------------
    {
      id: 'f4',
      title: 'Las reglas del acceso condicional',
      context:
        'Supuesto. Con el segundo factor decidido, toca escribir las directivas de acceso condicional y decidir cómo se ponen en marcha sin dejar a nadie fuera. Repasa el acta y los extractos de Microsoft sobre el acceso condicional.',
      carry:
        'Directivas: bloquear la autenticación heredada (clientes de Exchange ActiveSync y otros clientes), MFA para todas las personas y la intensidad resistente al *phishing* para los roles de administración. Todas empiezan en modo solo informe y se revisan con los registros y con What If antes de activarlas. Las cuentas de emergencia quedan excluidas de las directivas que bloquean o restringen, y se prueban y vigilan con regularidad. Si a alguien le aplican varias directivas, tiene que cumplirlas todas.',
      tasks: [
        {
          id: 'f4t1',
          kind: 'match',
          topic: 'op5m5',
          prompt: 'Empareja cada pieza del diseño con cómo se configura.',
          left: [
            { id: 'l1', text: 'Bloquear la autenticación heredada' },
            { id: 'l2', text: 'MFA para todas las personas' },
            { id: 'l3', text: 'Administración resistente al phishing' },
            { id: 'l4', text: 'Cuentas de emergencia' },
            { id: 'l5', text: 'Cualquier directiva nueva' },
          ],
          right: [
            { id: 'r1', text: 'Roles de administración; conceder exigiendo la intensidad «Phishing-resistant MFA strength»' },
            { id: 'r2', text: 'Empieza en modo solo informe y se revisa con los registros y con What If antes de activarla' },
            { id: 'r3', text: 'Ubicación: solo la red de la sede, porque una directiva sin ubicación no se aplica en ninguna' },
            { id: 'r4', text: 'Aplicaciones cliente: clientes de Exchange ActiveSync y otros clientes; control: bloquear el acceso' },
            { id: 'r5', text: 'Excluidas de las directivas que bloquean o restringen; se prueban y se vigilan con regularidad' },
            { id: 'r6', text: 'Todos los usuarios, con el grupo de emergencia excluido; conceder exigiendo autenticación multifactor' },
            { id: 'r7', text: 'Control «Require approved client app»' },
          ],
          answer: { l1: 'r4', l2: 'r6', l3: 'r1', l4: 'r5', l5: 'r2' },
          points: 6,
          explain:
            'Valor del fabricante: Microsoft. Las aplicaciones cliente heredadas son los clientes de Exchange ActiveSync y los otros clientes, y se bloquean con «Bloquear el acceso». La MFA para todos se concede exigiendo autenticación multifactor; para administración, la intensidad «Phishing-resistant MFA strength», que solo cumplen las llaves FIDO2, Windows Hello para empresas o credencial de plataforma y la autenticación basada en certificados multifactor. Las cuentas de emergencia se excluyen de lo que bloquea o restringe y se prueban, por ejemplo, cada trimestre. Y lo nuevo se prueba antes en solo informe. Sobran dos: por defecto una directiva se aplica en cualquier ubicación, no en ninguna; y Microsoft anunció la retirada del control «Require approved client app» en favor de la directiva de protección de aplicaciones.',
          refs: [L_MFA, MS_COND, MS_GRANT, MS_STRENGTH, MS_REPORT, MS_EMERG, MS_LOC],
        },
        {
          id: 'f4t2',
          kind: 'choice',
          topic: 'op5m5',
          prompt: '¿Por qué hay que bloquear la autenticación heredada aunque moleste a quien usa el programa de correo antiguo?',
          options: [
            { id: 'a', text: 'Porque el acceso condicional se aplica antes del primer factor y la autenticación heredada se lo salta' },
            { id: 'b', text: 'Porque no admite MFA: con una contraseña robada se entraría sin segundo factor, y según Microsoft más del 97 % de los ataques de relleno de credenciales y más del 99 % de los de password spray la usan' },
            { id: 'c', text: 'Porque las cuentas de emergencia solo funcionan si está bloqueada' },
            { id: 'd', text: 'Porque Microsoft ya la ha retirado y no funciona en ningún inquilino' },
          ],
          answer: 'b',
          points: 5,
          explain:
            'Valor del fabricante: Microsoft. La autenticación heredada no admite MFA, así que deja una puerta en la que basta la contraseña, y Microsoft da las cifras: más del 97 % del relleno de credenciales y más del 99 % del *password spray* van por ella. Por eso está en las plantillas básicas («Secure foundation»). El acceso condicional se aplica después del primer factor, no antes. Las cuentas de emergencia no tienen nada que ver. Y si estuviera retirada en todas partes, Microsoft no recomendaría bloquearla: lo que hay que hacer con quien usa el programa antiguo es pasarle a uno que admita MFA, y el modo solo informe dice quién es.',
          refs: [L_MFA, MS_LEGACY, MS_TEMPLATES, MS_CA],
        },
        {
          id: 'f4t3',
          kind: 'choice',
          topic: 'op5m5',
          prompt: 'Una técnica con un rol de administración entra en el portal desde casa y aprueba una notificación de Authenticator con coincidencia de número. Le aplican «MFA para todos» y «Administración resistente al *phishing*». ¿Qué pasa?',
          options: [
            { id: 'a', text: 'Entra: le basta con cumplir una de las directivas que le aplican' },
            { id: 'b', text: 'Entra, porque gana la directiva que se creó primero' },
            { id: 'c', text: 'No se le concede el acceso hasta que use un método resistente, como su llave FIDO2: tiene que cumplir todas las directivas que le aplican, y la notificación no cumple la intensidad resistente' },
            { id: 'd', text: 'Su cuenta se bloquea en el directorio tras el intento' },
          ],
          answer: 'c',
          points: 5,
          explain:
            'Valor del fabricante: Microsoft. Cuando aplican varias directivas, hay que cumplirlas todas. La notificación cumple la MFA, pero la intensidad «Phishing-resistant MFA strength» solo la cumplen las llaves FIDO2, Windows Hello para empresas o credencial de plataforma y la autenticación basada en certificados multifactor. No hay orden de creación que valga, y una directiva de acceso condicional no toca la cuenta en el directorio.',
          refs: [L_MFA, MS_CAPOL, MS_STRENGTH],
        },
        {
          id: 'f4t4',
          kind: 'multi',
          topic: 'op5m5',
          prompt: 'Sobre la puesta en marcha, marca **todas** las afirmaciones ciertas (valor del fabricante: Microsoft).',
          options: [
            { id: 'a', text: 'En modo solo informe, la directiva se evalúa y queda registrado lo que habría hecho, pero no se aplica' },
            { id: 'b', text: 'Las directivas en modo solo informe no necesitan excluir las cuentas de emergencia' },
            { id: 'c', text: 'Una directiva sin condición de ubicación se aplica en cualquier ubicación' },
            { id: 'd', text: 'Las cuentas de emergencia deben quedar dentro de la directiva que bloquea, para no dejar huecos' },
            { id: 'e', text: 'El acceso condicional funciona con Microsoft Entra ID Free, sin licencia adicional' },
          ],
          answer: ['a', 'b', 'c'],
          points: 4,
          explain:
            'El modo solo informe evalúa sin aplicar: por eso sirve para saber a quién afectaría una regla antes de cortar a nadie, como pide la Unidad, y por eso no hace falta excluir de él las cuentas de emergencia. Por defecto, una directiva se aplica en cualquier ubicación. Lo falso: las cuentas de emergencia se excluyen de lo que bloquea, porque son las que permiten entrar si una regla sale mal; y el acceso condicional necesita Microsoft Entra ID P1. Sin esa licencia, lo que hay son los valores predeterminados de seguridad.',
          refs: [L_MFA, MS_REPORT, MS_EMERG, MS_LOC, MS_CA],
        },
      ],
    },
    // -----------------------------------------------------------------------
    {
      id: 'f5',
      title: 'Administradores, PIM y ENS',
      context:
        'Supuesto. Queda quién administra el inquilino y con qué permisos, y cómo encaja el diseño con el ENS. En el expediente tienes la propuesta inicial del Servicio, los extractos de Microsoft sobre roles, PIM y licencias, y la valoración del servicio con las filas del anexo II.',
      tasks: [
        {
          id: 'f5t1',
          kind: 'choice',
          topic: 'op5m5',
          prompt: '¿Cómo queda la administración del inquilino?',
          options: [
            { id: 'a', text: 'Como en la propuesta: los siete técnicos con Global Administrator permanente en su cuenta personal; el segundo factor lo protege' },
            { id: 'b', text: 'Una sola cuenta de emergencia compartida por el Servicio y las siete cuentas `adm-*` sincronizadas, con Global Administrator' },
            { id: 'c', text: 'Ningún Global Administrator permanente, ni siquiera de emergencia: todo elegible en PIM' },
            { id: 'd', text: 'Dos cuentas de emergencia solo en la nube, en `<inquilino>.onmicrosoft.com`, con Global Administrator activo permanente y un método sin contraseña resistente al phishing; dos técnicos con Global Administrator elegible en PIM, cada uno con una cuenta de administración solo en la nube; el resto, roles concretos (Conditional Access Administrator, Hybrid Identity Administrator, Global Reader), también elegibles' },
          ],
          answer: 'd',
          points: 6,
          hint: { text: 'Cuenta cuántos Global Administrator deja cada opción y piensa qué cuenta lee el correo.', cost: 2 },
          explain:
            'Valor del fabricante: Microsoft. Microsoft recomienda menos de cinco Global Administrator (con cinco o más aparece una alerta), PIM para el acceso justo a tiempo y repartir el trabajo en roles concretos; las cuentas con roles privilegiados, solo en la nube: ninguna cuenta del directorio local debe tener privilegios en la nube (coherente con no sincronizar las `adm-*` en la fase 2); y al menos dos cuentas de emergencia solo en la nube, con dominio `*.onmicrosoft.com`, ni sincronizadas ni federadas, con Global Administrator activo permanente y un método sin contraseña resistente al *phishing*. La opción elegida deja cuatro: dos de emergencia y dos elegibles. La propuesta deja siete, permanentes y en la cuenta con la que se lee el correo, la más expuesta a una página falsa. Sincronizar las `adm-*` deshace lo decidido en la fase 2, y una sola cuenta de emergencia compartida se queda corta. Tampoco vale dejarlo todo elegible: Microsoft pide que las de emergencia sean permanentes, y PIM no deja quitar la última asignación activa de Global Administrator.',
          refs: [L_MFA, MS_BEST, MS_PROTECT, MS_EMERG, MS_ROLES, MS_PIM],
        },
        {
          id: 'f5t2',
          kind: 'multi',
          topic: 'op5m5',
          prompt: 'Sobre PIM y las licencias, marca **todas** las afirmaciones ciertas (valor del fabricante: Microsoft).',
          options: [
            { id: 'a', text: 'La duración máxima de una activación se configura entre 1 y 24 horas' },
            { id: 'b', text: 'Al activar un rol se puede exigir MFA, una justificación y una aprobación' },
            { id: 'c', text: 'PIM impide quitar la última asignación activa de Global Administrator' },
            { id: 'd', text: 'El acceso condicional necesita Microsoft Entra ID P1, y PIM, P2 o Microsoft Entra ID Governance (o Entra Suite o Microsoft 365 E7)' },
            { id: 'e', text: 'Una asignación elegible da los permisos desde que se asigna, sin activarla' },
            { id: 'f', text: 'Con PIM, las cuentas de emergencia deben ser elegibles, como las demás' },
          ],
          answer: ['a', 'b', 'c', 'd'],
          points: 5,
          explain:
            'La activación dura como máximo lo que se configure, entre 1 y 24 horas, y puede pedir MFA, justificación y aprobación; PIM protege la última asignación activa de Global Administrator y de Privileged Role Administrator; y las licencias son esas. Lo falso: una asignación elegible no da nada hasta que se activa, que es la gracia de PIM; y las cuentas de emergencia van con Global Administrator activo permanente, no elegible, porque tienen que funcionar cuando falla todo lo demás.',
          refs: [L_MFA, MS_PIM, MS_PIMSET, MS_LIC, MS_EMERG],
        },
        {
          id: 'f5t3',
          kind: 'multi',
          topic: 'op5m5',
          prompt: 'Con la valoración del servicio que ha hecho la Unidad (supuesto), marca **todas** las afirmaciones ciertas sobre el ENS.',
          options: [
            { id: 'a', text: 'Al personal del Consorcio se le aplica op.acc.6 (usuarios de la organización), no op.acc.5 (usuarios externos)' },
            { id: 'b', text: 'R8, doble factor para acceso desde o a través de zonas no controladas, encaja con un servicio al que se entra desde Internet' },
            { id: 'c', text: 'op.acc.3, segregación de funciones y tareas, se aplica en la columna MEDIO, mientras que en BAJO figura como «n.a.»' },
            { id: 'd', text: 'En MEDIO, op.acc.6 exige también R6 (limitación de la ventana de acceso) y R7 (suspensión por no utilización)' },
            { id: 'e', text: 'En MEDIO, a op.acc.6 le basta con R1, contraseñas, sin ningún otro refuerzo' },
          ],
          answer: ['a', 'b', 'c'],
          points: 4,
          explain:
            'op.acc.6 es la del personal de la organización, y op.acc.5, la de los usuarios externos. Las dos se exigen por C, I, T y A; con C, I y A en MEDIO se lee la columna MEDIO. Ahí, op.acc.6 pide uno de R1 a R4 más R5, R8 y R9, así que no basta con R1 sola; R6 y R7 solo aparecen en ALTO. R8 lleva en el nombre la situación de este servicio, al que se entra desde redes que el Consorcio no controla. op.acc.3 figura como «n.a.» en BAJO y «aplica» en MEDIO; separar las cuentas personales de las de administración y repartir roles es coherente con su nombre, aunque lo que exige su ficha por dentro no está en las fuentes de este bloque, como tampoco qué método concreto corresponde a cada refuerzo.',
          refs: [L_ENS, L_MFA, ENS],
        },
        {
          id: 'f5t4',
          kind: 'written',
          topic: 'op5m4',
          prompt: 'La Gerencia pidió que «no cambie nada para nadie». Escribe una nota de **120 a 180 palabras** que le explique qué cambia de verdad para las personas y para el Servicio, y qué queda pendiente. Compárala con el modelo.',
          words: 180,
          model:
            'Cada persona entrará en el correo nuevo con el mismo nombre y la misma contraseña de siempre: el directorio del Consorcio sigue siendo el único sitio de altas, bajas y cambios, y la nube comprueba la contraseña por su cuenta, así que el correo funcionará aunque se caiga la línea de la sede. Lo que sí cambia es que todo el mundo usará un segundo factor en el móvil.\n\n' +
            'Las cuentas de administración y las de las aplicaciones no salen del directorio. Unas reglas de acceso bloquearán los programas antiguos que no admiten segundo factor; antes de activarlas, se verá a quién afectan. Dos cuentas de emergencia, guardadas y vigiladas, evitan quedarse fuera.\n\n' +
            'Solo dos técnicos podrán ser administradores globales, y únicamente cuando lo activen para una tarea, con un método que no se puede robar con una página falsa, como una llave de seguridad.\n\n' +
            'Queda pendiente: comprar las licencias necesarias, cambiar los programas de correo antiguos, permitir la salida del servidor de sincronización y decidir cuándo se mueve el correo.',
          rubric: [
            { id: 'r1', text: 'Dice que se entra con el mismo nombre y contraseña, que todo sigue gestionándose en el directorio y que el correo no depende de la línea de la sede', points: 2 },
            { id: 'r2', text: 'Reconoce que lo que cambia para todos es el segundo factor', points: 1 },
            { id: 'r3', text: 'Explica que las cuentas de administración y de servicio no salen del directorio, que se bloquean los programas sin segundo factor tras ver a quién afecta, y menciona las cuentas de emergencia', points: 2 },
            { id: 'r4', text: 'Cuenta que habrá pocos administradores globales, solo cuando lo activen y con un método resistente', points: 1 },
            { id: 'r5', text: 'Señala lo pendiente (licencias, programas antiguos, salida del servidor de sincronización) y está escrita para la Gerencia: entre 120 y 180 palabras y sin detalles de configuración', points: 1 },
          ],
          points: 7,
          explain:
            'La nota contesta a «no cambia nada» con honestidad: casi nada cambia, salvo el segundo factor. Sobran los nombres de las directivas, los algoritmos y las direcciones. Tienta prometer que nadie notará nada; no es verdad, y una Gerencia avisada recibe mejor el segundo factor y el bloqueo del programa antiguo.',
          refs: [L_NUBE, L_MFA, MS_LIC],
        },
      ],
    },
  ],
  sources: [
    L_AD, L_NUBE, L_MFA, L_DNS, L_ENS,
    MS_CONNECT, MS_CLOUDSYNC, MS_SYNCGUIDE, MS_STAGING, MS_PHS, MS_PTA, MS_AUTHN, MS_ADFS, MS_DOMAIN, MS_ACCESS,
    MS_METHODS, MS_PHONE, MS_NUMBER, MS_STRENGTH,
    MS_CA, MS_CAPOL, MS_COND, MS_GRANT, MS_LOC, MS_REPORT, MS_WHATIF, MS_LEGACY, MS_TEMPLATES,
    MS_EMERG, MS_BEST, MS_PROTECT, MS_ROLES, MS_PIM, MS_PIMSET, MS_LIC,
    NIST63B, ENS,
  ],
};

export default op5s1;
