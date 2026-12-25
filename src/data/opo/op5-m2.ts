import type { Module } from '../../lib/types';
import { VIDEO_INVENTORY } from '../security/video-inventory';

const chapters = VIDEO_INVENTORY.find(video => video.id === 'dominio-arcedo')?.chapters ?? [];

// ---------------------------------------------------------------------------
// OP5M2 — Active Directory: bosque, dominio y OU; controladores, réplica y sitios;
// los cinco roles FSMO; catálogo global y puertos; sAMAccountName, UPN y SID;
// grupos (tipos, ámbitos, AGDLP como práctica habitual); directiva de grupo
// (orden, exigir, bloquear herencia, filtrado); contraseñas y bloqueo por defecto
// frente a la directiva del Consorcio y sus directivas específicas; confianzas y
// niveles funcionales.
// Fuente: docs/superpowers/sources/2026-11-29-op5-fuentes-microsoft.md (§A, «valor
// del fabricante: Microsoft») y, para los puertos de IANA y la NIST SP 800-63B-4,
// 2026-11-29-op5-fuentes.md (§3, §19). Escenario: canon arcedo.md §7f y §7c.
// ---------------------------------------------------------------------------
export const OP5_M2: Module = {
  id: 'op5m2',
  sectionId: 'op5',
  title: 'Active Directory: dominio, roles, grupos y directivas',
  minutes: 28,
  objectives: [
    'Describir la estructura lógica de Active Directory Domain Services (bosque, dominio y unidades organizativas), la réplica multimaestro entre controladores de dominio y el papel de los sitios, y situar en ella el bosque de un solo dominio del Consorcio',
    'Explicar los cinco roles FSMO, el catálogo global y los identificadores de una cuenta (sAMAccountName, UPN, SID y RID), con los valores que documenta Microsoft y el reparto de roles entre DC1 y DC2',
    'Distinguir los tipos y ámbitos de grupo y aplicar la práctica habitual AGDLP a las convenciones GG- y DL- del Consorcio',
    'Predecir qué directiva de grupo gana según el orden local, sitio, dominio y OU, el orden de vínculo, la opción Exigido y el bloqueo de herencia',
    'Comparar los valores por defecto de contraseña y bloqueo de la Default Domain Policy (documentación archivada de Microsoft) con la directiva propia del Consorcio y saber a qué se pueden aplicar las directivas de contraseña específicas',
    'Reconocer los tipos de confianza y los niveles funcionales que Microsoft da hoy por soportados',
  ],
  blocks: [
    {
      t: 'p',
      md: 'Una persona empieza a trabajar en la sede del Consorcio Provincial de Arcedo. Antes de que encienda su puesto, alguien del Servicio de Informática y Comunicaciones le ha creado una cuenta en el directorio: un objeto `CN=Ana Ruiz,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example` con el nombre de inicio de sesión `ana.ruiz` y el UPN `ana.ruiz@arcedo.example`, y la ha metido en los grupos de su área. Con eso, al iniciar sesión, un controlador de dominio la autentica, su equipo recibe las directivas que le tocan y los permisos de las carpetas compartidas la reconocen. Todo ese engranaje es **Active Directory Domain Services** (AD DS), el servicio de directorio de Microsoft. Lo que la lección `op5m1` contó de LDAP en general aquí se concreta en un producto, así que casi todo lo que sigue es **valor del fabricante: Microsoft** (Microsoft Learn), no norma.',
    },
    {
      t: 'links',
      title: 'Antes de seguir',
      items: [
        { label: 'Directorios y LDAP: DN, búsquedas y bind (lección op5m1)', href: '/learn/op5m1' },
        { label: 'El DNS de Active Directory y los registros SRV _ldap y _kerberos (lección op3m2)', href: '/learn/op3m2' },
        { label: 'La hora del dominio y el emulador de PDC (lección op3m4)', href: '/learn/op3m4' },
        { label: 'Security+: identidades, federación, control de acceso y MFA (sp4m8)', href: '/learn/sp4m8' },
      ],
    },
    { t: 'h', text: 'Bosque, dominio y unidades organizativas' },
    {
      t: 'p',
      md: 'Microsoft describe la estructura lógica de AD DS de fuera hacia dentro (página «Understanding the Active Directory Logical Model»). El contenedor superior es el **bosque** (*forest*): uno o varios dominios que comparten la misma estructura lógica, el **esquema** (las definiciones de clases y atributos), la **configuración** (sitios y réplica) y el **catálogo global**. Los dominios de un mismo bosque quedan unidos automáticamente por confianzas **bidireccionales y transitivas**. El **dominio** es una **partición** del bosque, que permite replicar cada dato solo donde hace falta: da identidad a las personas en toda la red, las autentica, aporta datos de autorización (por ejemplo, la pertenencia a grupos) y todos sus controladores de dominio son iguales entre sí. Dentro del dominio, las **unidades organizativas** (OU, *organizational units*) forman una jerarquía de contenedores para agrupar objetos con dos fines administrativos: **aplicar directiva de grupo** y **delegar autoridad**, controlada con las listas de control de acceso de la OU y de sus objetos.',
    },
    {
      t: 'p',
      md: 'Entre el dominio y el bosque se suele hablar también de **árbol** de dominios. Las páginas de Microsoft que usa este bloque no lo definen (solo aparece en diagramas), así que aquí no se fija una definición. Para el Consorcio, además, no hace falta: su bosque tiene **un solo dominio**, `ad.arcedo.example`, con nombre NetBIOS `ARCEDO` y DN base `DC=ad,DC=arcedo,DC=example`, sin dominios hijos ni confianzas con otras organizaciones. El dominio es un subdominio del público `arcedo.example`, lo sirven solo DC1 y DC2 y no se publica fuera (lección `op3m2`). Bajo el DN base cuelga este árbol de OU:',
    },
    {
      t: 'code',
      title: 'Árbol de OU de ad.arcedo.example (el del Consorcio)',
      text: `DC=ad,DC=arcedo,DC=example
├── OU=Personal
│   ├── OU=Sede          (p. ej. CN=Ana Ruiz)
│   └── OU=Oficinas
├── OU=Equipos
│   ├── OU=Puestos
│   └── OU=Servidores
├── OU=Cuentas de servicio   (svc-<aplicación>, p. ej. svc-nominas)
├── OU=Administracion        (adm-<nombre>; sin tilde en el DN)
└── OU=Grupos                (GG-<área>, DL-<recurso>-<permiso>)`,
    },
    {
      t: 'p',
      md: 'El árbol separa a las personas, los equipos, las cuentas de servicio y las de administración porque así cada rama puede recibir directivas distintas y delegarse por separado. El DN se lee de la hoja a la raíz, como viste en `op5m1`: `CN=Ana Ruiz,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example` es Ana Ruiz, en la OU Sede, dentro de Personal, en el dominio `ad.arcedo.example`.',
    },
    {
      t: 'check',
      q: {
        q: 'El Servicio de Informática quiere que un técnico pueda restablecer contraseñas del personal de las oficinas comarcales y de nadie más. Según el modelo lógico que describe Microsoft, ¿dónde encaja mejor?',
        choices: [
          'Creando un dominio nuevo para las oficinas, porque el dominio es la unidad de administración',
          'Delegando ese permiso en la OU `OU=Oficinas`: las OU sirven para delegar autoridad',
          'Añadiendo al técnico al grupo Domain Admins, que es global',
          'Creando un sitio de Active Directory para las oficinas',
        ],
        answer: 1,
        explain:
          'Microsoft describe las OU como contenedores para aplicar directiva de grupo o delegar autoridad, con el control en las listas de acceso de la OU (valor del fabricante: Microsoft). Crear un dominio entero para esto es desproporcionado, y el Consorcio tiene un solo dominio. Domain Admins da muchísimo más de lo pedido. Un sitio representa subredes con buena conexión, no una frontera de administración.',
      },
    },
    { t: 'h', text: 'Controladores de dominio, réplica y sitios' },
    {
      t: 'p',
      md: 'Active Directory es una base de datos **multimaestro**: un cambio puede hacerse en **cualquier** controlador de dominio (DC) y luego se replica a los demás; si dos cambios chocan, **gana la última escritura** («last writer wins», KB 197132). Cada DC guarda una copia completa de los datos de su dominio. La topología de réplica no se dibuja a mano: la genera el **KCC** (*Knowledge Consistency Checker*), un proceso que se ejecuta en todos los DC y que se reajusta solo cuando se añade, se retira o falla un controlador. Dentro de un sitio conecta los DC con escritura **siempre en anillo bidireccional**; entre sitios usa árboles de expansión.',
    },
    {
      t: 'p',
      md: 'Un **sitio** es un objeto que representa una o varias **subredes** TCP/IP con conexiones fiables y rápidas; cada DC queda asociado a un sitio por su dirección IP. Entre sitios se crean a mano **enlaces de sitio** (*site links*) y la réplica la hacen unos **servidores cabeza de puente** (*bridgehead servers*). Según la página de directiva de grupo de Microsoft, la réplica del directorio entre DC del **mismo sitio** suele tardar **menos de un minuto**, y la carpeta SYSVOL de los controladores se replica cada **15 minutos** dentro del sitio. Microsoft avisa también de que la réplica por **SMTP** no tendrá soporte en versiones futuras.',
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'Un solo sitio y oficinas sin controlador',
      md: 'El Consorcio tiene **un único sitio** de Active Directory: la sede con su CPD, donde están DC1 (`10.20.72.11`) y DC2 (`10.20.72.12`). Las tres oficinas comarcales y el centro de formación de Valdecierzo **no tienen controlador**: sus puestos se autentican contra DC1 y DC2 a través de la WAN. Por eso los registros SRV por sitio (`_ldap._tcp.<sitio>._sites.dc._msdcs...`, lección `op3m2`) no cambian nada aquí, y por eso una caída de la WAN de una oficina deja a sus puestos sin ningún controlador al que llegar. Añadir un sitio por oficina, con o sin controlador, sería un **supuesto** de diseño, no un hecho del Consorcio.',
    },
    { t: 'h', text: 'Los cinco roles FSMO' },
    {
      t: 'p',
      md: 'Que todo sea multimaestro tiene excepciones: hay operaciones que no admiten dos escritores a la vez. Para ellas existen los **roles FSMO** (*Flexible Single Master Operations*, operaciones de maestro único): según Microsoft (KB 197132), son **cinco**. El texto dice literalmente que hay **un maestro de esquema por bosque** y **un maestro RID por dominio**; que el maestro de nombres de dominio actúe en todo el bosque y el maestro de infraestructura y el emulador de PDC en cada dominio se deduce de cómo los describe, no está escrito como regla.',
    },
    {
      t: 'table',
      headers: ['Rol (valor del fabricante: Microsoft)', 'Ámbito', 'Qué hace', 'En el Consorcio'],
      rows: [
        ['**Maestro de esquema** (*schema master*)', 'Bosque (literal: uno por bosque)', 'Único DC que puede modificar el esquema', 'DC1'],
        ['**Maestro de nombres de dominio** (*domain naming master*)', 'Bosque (deducido)', 'Único DC que puede añadir o quitar dominios del bosque', 'DC1'],
        ['**Maestro RID** (*RID master*)', 'Dominio (literal: uno por dominio)', 'Reparte bloques de identificadores relativos (RID) a los DC del dominio', 'DC1'],
        ['**Emulador de PDC** (*PDC emulator*, de *Primary Domain Controller*)', 'Dominio (deducido)', 'Autoridad horaria; recibe con preferencia los cambios de contraseña; los fallos por contraseña incorrecta se le reenvían antes de dar el error; **procesa el bloqueo de cuentas**', 'DC1, que toma la hora de NTP1 y NTP2'],
        ['**Maestro de infraestructura** (*infrastructure master*)', 'Dominio (deducido)', 'Actualiza el SID y el DN de las referencias a objetos de otro dominio', 'DC1'],
      ],
    },
    {
      t: 'p',
      md: 'El **maestro RID** existe porque cada cuenta nueva necesita un identificador que nadie más tenga. Un DC le pide los RID en **bloques de 500**; el tamaño puede cambiarse con el valor `RID Block Size`, con un máximo de **15.000** desde Windows Server 2012. El espacio global de RID es de **2^30** RID por defecto (Microsoft da la cifra 1.073.741.823), ampliable a 2^31 de forma irreversible (página «Managing RID Issuance»). Del **maestro de infraestructura** Microsoft dice algo que conviene recordar: no debe estar en un catálogo global **salvo que todos los DC lo sean**, y con la Papelera de reciclaje de Active Directory activada deja de tener tareas. En el Consorcio DC1 y DC2 son los dos catálogo global, así que tener ese rol en DC1 no plantea problema.',
    },
    {
      t: 'p',
      md: 'El **emulador de PDC** es el rol que más se nota en el día a día. Es la referencia horaria del dominio (la del dominio raíz del bosque, para toda la organización, con una fuente externa fiable), que en el Consorcio es DC1 apuntado a los servidores NTP del CPD: el detalle está en la lección `op3m4`. Y es donde se **procesa el bloqueo de cuentas**, lo que importa cuando una cuenta de servicio con la contraseña vieja empieza a fallar desde un servidor (lo verás en el supuesto `op5s2`). Pasar un rol a DC2 es una operación que existe, pero en el Consorcio solo aparece como **supuesto** o como paso de un supuesto.',
    },
    {
      t: 'check',
      q: {
        q: 'Una persona de una oficina comarcal se equivoca de contraseña varias veces y su puesto está hablando con DC2. Según Microsoft, ¿dónde se procesa el bloqueo de su cuenta en el Consorcio?',
        choices: [
          'En DC2, porque cada DC bloquea por su cuenta y después replica el bloqueo a los demás',
          'En el servidor RADIUS `10.20.72.60`, que es quien cuenta los intentos',
          'En DC1, que tiene el rol de emulador de PDC, donde se procesa el bloqueo',
          'En ningún sitio: los DC de un mismo sitio no comparten el contador',
        ],
        answer: 2,
        explain:
          'KB 197132 dice que el bloqueo de cuentas se procesa en el emulador de PDC y que los fallos por contraseña incorrecta se le reenvían antes de dar el error (valor del fabricante: Microsoft). En el Consorcio ese rol lo tiene DC1. El RADIUS autentica 802.1X, no lleva el bloqueo de las cuentas del dominio.',
      },
    },
    { t: 'h', text: 'Catálogo global y puertos de un controlador' },
    {
      t: 'p',
      md: 'Un **catálogo global** (*global catalog*) es un DC que guarda una réplica completa de su dominio, del esquema y de la configuración, y además una **réplica parcial de solo lectura** de **todos los demás dominios** del bosque: todos los objetos, pero pocos atributos de cada uno. Sirve para buscar en todo el bosque sin preguntar dominio por dominio. Para no necesitar un catálogo global en cada sitio existe la **caché de pertenencia a grupos universales**. En un bosque de un solo dominio como el del Consorcio la réplica parcial no tiene nada más que guardar, pero DC1 y DC2 son los dos catálogo global de todas formas.',
    },
    {
      t: 'table',
      headers: ['Servicio en un DC', 'Puerto', 'Notas'],
      rows: [
        ['LDAP', 'TCP/UDP **389**', 'También en el registro de IANA (`ldap`)'],
        ['LDAP sobre SSL/TLS (LDAPS)', 'TCP **636**', 'IANA lo registra como `ldaps`, pero ninguna RFC de LDAPv3 lo define (lección `op5m1`)'],
        ['Catálogo global', 'TCP **3268** y TCP **3269**', 'La tabla de Microsoft rotula los dos solo como «Global Catalog»; es el registro de **IANA** el que llama `msft-gc` al 3268 y `msft-gc-ssl` («with LDAP/SSL») al 3269'],
        ['Kerberos (centro de distribución de claves, KDC)', 'TCP/UDP **88**', 'RFC 4120 en IANA; el KDC corre en cada DC'],
        ['Cambio de contraseña de Kerberos', 'TCP/UDP **464**', '«Kerberos Password V5» en la tabla de Microsoft'],
        ['DNS', '**53**', 'DC1 y DC2 son además los DNS internos (lección `op3m2`)'],
        ['Hora (NTP)', 'UDP **123**', 'Windows Time'],
        ['RPC (*Remote Procedure Call*)', 'TCP **135** y dinámicos **49152-65535**', 'El intervalo efímero vale desde Windows Server 2008/Vista; antes era 1025-5000'],
        ['SMB', 'TCP **445**', '—'],
      ],
    },
    {
      t: 'p',
      md: 'La tabla es de la página «Service overview and network port requirements» de Microsoft, salvo la columna de IANA. Sirve como punto de partida para las reglas del cortafuegos entre las oficinas y el CPD, que tiene que dejar pasar hacia DC1 y DC2 los servicios que usen los puestos. Los DC del Consorcio tienen un certificado de servidor emitido por una **autoridad de certificación interna**, y por eso aceptan LDAPS en el 636. Cuándo exigirlo, junto con la firma LDAP, es tema de `op5m3`.',
    },
    { t: 'h', text: 'Cómo se llama una cuenta: sAMAccountName, UPN y SID' },
    {
      t: 'table',
      headers: ['Identificador', 'Qué es (valor del fabricante: Microsoft)', 'Reglas', 'En el Consorcio'],
      rows: [
        ['`sAMAccountName`', 'Nombre de inicio de sesión pensado para clientes antiguos (NT 4.0, 9x, LAN Manager)', '**20 caracteres o menos**; no admite `" / \\ [ ] : ;`, la barra vertical ni `= , + * ? < >`', '`nombre.apellido`, p. ej. `ana.ruiz`'],
        ['UPN (*user principal name*, atributo `userPrincipalName`)', 'Nombre de inicio de sesión al estilo de Internet: **prefijo@sufijo**', '**Único en todo el bosque**; el sufijo es un dominio del bosque o un sufijo alternativo de `upnSuffixes`', '`ana.ruiz@arcedo.example`, con `arcedo.example` como sufijo UPN alternativo, igual que el correo'],
        ['SID (*security identifier*)', 'Identifica de forma única a una entidad de seguridad', 'En cuentas de dominio = **SID del dominio + RID**; la última subautoridad es el RID; **nunca se reutiliza**', 'Lo asigna el DC con un RID de su bloque'],
      ],
    },
    {
      t: 'p',
      md: 'El sufijo alternativo explica por qué el UPN del Consorcio no termina en `ad.arcedo.example`: Microsoft exige que el sufijo sea un dominio del bosque **o** un sufijo alternativo registrado, y el Consorcio registró `arcedo.example` para que la persona inicie sesión con lo mismo que usa como dirección de correo. Como un SID **nunca se reutiliza**, una cuenta borrada y creada de nuevo con el mismo nombre es otra entidad de seguridad, con otro SID. Algunos grupos tienen RID bien conocidos: **Domain Admins** termina en **-512**, **Enterprise Admins** en **-519** (en el dominio raíz) y **Protected Users** en **-525**. Cuando se borra un objeto, queda un *tombstone* («lápida») que dura **180 días** por defecto en todas las versiones soportadas de Windows Server.',
    },
    {
      t: 'check',
      q: {
        q: 'Ejemplo de ejercicio: se incorpora una persona llamada María Fernández-Castellanos. Siguiendo la convención `nombre.apellido` del Consorcio, su `sAMAccountName` sería `maria.fernandez-castellanos`. ¿Qué problema hay?',
        choices: [
          'Ninguno: el guion es un carácter prohibido, pero el sistema lo escapa solo',
          'Que el UPN no puede llevar guion, así que tampoco el `sAMAccountName` que sale de él',
          'Que el `sAMAccountName` tiene que coincidir con el SID',
          'Que pasa de 20 caracteres, el máximo que documenta Microsoft para `sAMAccountName`',
        ],
        answer: 3,
        explain:
          '`maria.fernandez-castellanos` tiene 27 caracteres, y Microsoft limita `sAMAccountName` a 20 o menos (valor del fabricante: Microsoft). El guion no está en la lista de caracteres prohibidos que da Microsoft. El SID es un identificador numérico distinto del nombre. La convención del Consorcio no dice qué hacer con nombres largos: es una decisión pendiente.',
      },
    },
    { t: 'h', text: 'Grupos: tipo y ámbito' },
    {
      t: 'p',
      md: 'Un grupo de AD DS tiene un **tipo** y un **ámbito** (página «Active Directory security groups»). Hay dos tipos: los de **seguridad**, que entran en las listas de permisos y en los derechos de usuario (y sirven también como destino de correo), y los de **distribución**, que son solo listas de correo y **no** pueden dar permisos. El ámbito dice quién puede ser miembro y dónde puede usarse el grupo.',
    },
    {
      t: 'table',
      headers: ['Ámbito (valor del fabricante: Microsoft)', 'Miembros que admite', 'Dónde da permisos'],
      rows: [
        ['**Global**', 'Cuentas y otros grupos globales **del mismo dominio**', 'En cualquier dominio del bosque y en dominios o bosques que confían'],
        ['**Universal**', 'Cuentas, grupos globales y universales de **cualquier dominio del bosque**', 'En cualquier dominio del bosque y en bosques que confían'],
        ['**Local de dominio** (*domain local*)', 'Cuentas y grupos globales de cualquier dominio o dominio de confianza, universales del bosque y otros locales del **mismo dominio**', '**Solo en su dominio**'],
      ],
    },
    {
      t: 'p',
      md: 'De esas reglas sale una forma de trabajar que es **práctica habitual** y la convención del Consorcio, aunque su sigla, **AGDLP**, no aparece en las páginas de Microsoft que usa este bloque: las cuentas (*Accounts*) van en grupos **globales** por área, los globales en grupos **locales de dominio** por recurso y permiso, y los **permisos** (*Permissions*) se dan solo a los locales de dominio. En el Consorcio, los globales se llaman `GG-<área>` y los locales `DL-<recurso>-<permiso>`: `GG-Nominas` es miembro de `DL-NOM-Lectura`, y la carpeta de nóminas da lectura a `DL-NOM-Lectura`, no a personas. Cuando alguien entra o sale del área de nóminas, solo se toca `GG-Nominas`; los permisos de la carpeta no cambian. Las reglas de ámbito lo permiten: un local de dominio admite globales como miembros y da permisos en su dominio, que es justo donde está la carpeta.',
    },
    {
      t: 'check',
      q: {
        q: 'Una persona nueva del área de nóminas necesita leer la carpeta de nóminas. Siguiendo la convención del Consorcio, ¿qué se hace?',
        choices: [
          'Meterla en `GG-Nominas`, miembro ya de `DL-NOM-Lectura`, que tiene el permiso',
          'Dar a su cuenta permiso de lectura directamente en la carpeta de nóminas del servidor',
          'Meter su cuenta en `DL-NOM-Lectura` y quitar de ahí `GG-Nominas`',
          'Crear un grupo de distribución para nóminas y darle el permiso',
        ],
        answer: 0,
        explain:
          'En AGDLP (práctica habitual, convención del Consorcio) la cuenta va al global del área y el permiso lo tiene el local de dominio, así que basta con añadirla a `GG-Nominas`. El permiso directo a la cuenta es lo que la convención evita. Los grupos de distribución no pueden dar permisos según Microsoft (valor del fabricante).',
      },
    },
    { t: 'h', text: 'Directiva de grupo: qué se aplica y en qué orden' },
    {
      t: 'p',
      md: 'Un **objeto de directiva de grupo** (GPO, *Group Policy Object*) es un conjunto de ajustes que se **vincula** a un sitio, a un dominio o a una OU. Microsoft documenta el orden de procesamiento así (página «Group Policy processing»), y cada paso puede sobrescribir lo que dejó el anterior, de modo que **gana el contenedor más cercano** al objeto:',
    },
    {
      t: 'list',
      ordered: true,
      items: [
        'La directiva **local** del propio equipo',
        'Las GPO vinculadas al **sitio**',
        'Las GPO vinculadas al **dominio**',
        'Las GPO vinculadas a las **OU**, de la OU padre a la OU hija',
      ],
    },
    {
      t: 'p',
      md: 'Muchos lo recuerdan como **LSDOU**; es una regla mnemotécnica de uso común, no un término de la página de Microsoft. Sobre ese orden actúan varias reglas más, todas del fabricante. Si un contenedor tiene varias GPO, tiene precedencia la de **orden de vínculo más bajo**. Si chocan un ajuste de **equipo** y uno de **usuario**, prevalece el de equipo. El vínculo puede marcarse como **Exigido** (*Enforced*), y entonces las GPO de contenedores inferiores no pueden sobrescribirlo; una OU o un dominio puede **bloquear la herencia**, y entonces no recibe las GPO de niveles superiores, **salvo las de vínculo exigido**: Exigido es una propiedad del vínculo y prevalece sobre el bloqueo, que es propiedad del contenedor. Además, una GPO puede limitarse con **filtrado de seguridad** (por grupos, usuarios o equipos, y siempre la GPO entera) o con un **filtro WMI** (*Windows Management Instrumentation*), uno por GPO, que se evalúa en el equipo destino. Y existe el **procesamiento de bucle invertido** (*loopback*), con dos modos, Merge y Replace.',
    },
    {
      t: 'p',
      md: 'Cuándo llega cada cosa: la configuración de equipo se aplica al arrancar y la de usuario al iniciar sesión, y todo el procesamiento tiene que terminar en **60 minutos** (no configurable). Después, los clientes buscan cambios en segundo plano cada **90 minutos**, con un desfase aleatorio de hasta **30**, y los DC cada **5 minutos**. Para no esperar está `gpupdate`. En el Consorcio, la separación entre `OU=Puestos` y `OU=Servidores` es lo que permite vincular directivas distintas a cada tipo de equipo; qué GPO concretas tiene vinculadas no está fijado.',
    },
    {
      t: 'check',
      q: {
        q: 'Supón que una GPO vinculada al dominio `ad.arcedo.example` está marcada como Exigido y que la OU `OU=Servidores` tiene activado el bloqueo de herencia. ¿Qué pasa con esa GPO en los servidores?',
        choices: [
          'No se aplica, porque el bloqueo de herencia corta todo lo que viene de los contenedores de arriba',
          'Se aplica solo la parte de usuario',
          'Se aplica: Exigido, propiedad del vínculo, prevalece sobre el bloqueo de herencia',
          'Depende de qué DC tenga el rol de emulador de PDC',
        ],
        answer: 2,
        explain:
          'Microsoft lo dice expresamente: Exigido es una propiedad del vínculo y tiene precedencia sobre el bloqueo de herencia, que es propiedad del contenedor (valor del fabricante: Microsoft). Pensar que el bloqueo de herencia deja fuera esa GPO tienta porque el bloqueo corta las GPO superiores, pero no las de vínculo exigido. Los roles FSMO no intervienen en qué GPO se aplica.',
      },
    },
    { t: 'h', text: 'Contraseñas y bloqueo: valor por defecto frente a decisión del Consorcio' },
    {
      t: 'p',
      md: 'La directiva de contraseñas y bloqueo del dominio parte de unos **valores por defecto** que Microsoft publica en sus fichas de ajustes de seguridad, columna «Default domain policy». Son **documentación archivada** de Microsoft (fichas de Windows 10 de 2017 a 2023), pero siguen siendo la referencia oficial de esos valores. El Consorcio ha fijado **su propia directiva**, que no hay que confundir con ellos:',
    },
    {
      t: 'table',
      headers: ['Ajuste', 'Valor por defecto (valor del fabricante: Microsoft, documentación archivada)', 'Directiva del Consorcio (decisión propia)'],
      rows: [
        ['Longitud mínima de la contraseña', '**7** caracteres (Microsoft recomienda 8 o más)', '**12**; **15** para las cuentas `adm-*`, mediante una directiva específica (PSO)'],
        ['Historial de contraseñas', '**24** recordadas', '**24**'],
        ['Vigencia máxima', '**42 días**', 'Sin fijar'],
        ['Vigencia mínima', '**1 día**', 'Sin fijar'],
        ['Requisitos de complejidad', '**Habilitado**', 'Sin fijar'],
        ['Umbral de bloqueo', '**0** intentos = **la cuenta no se bloquea nunca**', '**10** intentos fallidos'],
        ['Duración del bloqueo', '**No definido**', '**15 min**'],
        ['Restablecer el contador de bloqueo tras', '**No definido**', '**15 min**'],
      ],
    },
    {
      t: 'p',
      md: 'Lo que más se confunde es el bloqueo. Por defecto **no hay bloqueo**: el umbral es 0 y la duración y el contador están sin definir. Los **10** intentos y los **15** minutos para restablecer el contador que aparecen a menudo son una **recomendación de las líneas base de seguridad** de Windows, que figura en las mismas fichas, no un valor por defecto. El Consorcio tiene un umbral de 10 y 15 minutos para el contador, y ha añadido una duración de 15 minutos: son **sus** valores. Fíjate también en la otra referencia de este bloque: la NIST SP 800-63B-4 pide **15** caracteres para una contraseña que sea factor único y prohíbe (SHALL NOT) las reglas de composición y la caducidad periódica; lo verás en `op5m5`.',
    },
    {
      t: 'p',
      md: 'Una sola directiva para todo el dominio se queda corta cuando unas cuentas valen más que otras. Para eso existen las **directivas de contraseña específicas** (*fine grained password policies*): varias directivas de contraseña y bloqueo dentro del mismo dominio. Según Microsoft (página «Fine grained password policies»), se aplican **solo a grupos de seguridad globales y a objetos de usuario**, por defecto solo **Domain Admins** puede crearlas y exigen un nivel funcional de dominio **Windows Server 2012 o superior**. Se crean en el *Active Directory Administrative Center*, en `System` → **Password Settings Container** → Password Settings (con **Name** y **Precedence** obligatorios), o con `New-ADFineGrainedPasswordPolicy`; se asignan con `Add-ADFineGrainedPasswordPolicySubject`, y el resultado efectivo para una cuenta se consulta con `Get-ADUserResultantPasswordPolicy`.',
    },
    {
      t: 'callout',
      kind: 'warn',
      title: 'La PSO de las cuentas adm-*',
      md: 'En el Consorcio, a ese objeto de configuración de contraseña se le llama **PSO** (*Password Settings Object*), sigla de uso común que no sale en la página de Microsoft leída. Las cuentas `adm-*` tienen una PSO con longitud mínima **15**. Ese 15 no cabría en la GPO del dominio: la ficha archivada de «Minimum password length» admite de 0 a 14 y dice que más de 14 no está soportado. En cambio, el atributo `msDS-MinimumPasswordLength` de una directiva específica admite de 0 a 255 (valor del fabricante: Microsoft). Un error frecuente es pensar que basta con que esas cuentas estén en `OU=Administracion`: una directiva de contraseña específica **no se aplica a una OU**, sino a cuentas de usuario o a grupos globales de seguridad. Hay que asignarla a las propias cuentas o a un grupo global que las reúna; no está fijado cuál de las dos cosas hace el Consorcio.',
    },
    {
      t: 'check',
      q: {
        q: 'Un técnico quiere que la directiva de contraseña específica de 15 caracteres se aplique a todas las cuentas de `OU=Administracion`. ¿Qué le dirías, según Microsoft?',
        choices: [
          'Que la vincule a la OU, como una GPO, y la herede todo lo que cuelga de ella',
          'Que no se puede: las directivas específicas solo se pueden asignar al grupo Domain Admins',
          'Que la asigne a un grupo de distribución con esas cuentas',
          'Que no se aplica a OU: va a usuarios o a un grupo global de seguridad que los contenga',
        ],
        answer: 3,
        explain:
          'La página de Microsoft dice que estas directivas se aplican solo a grupos de seguridad globales y a objetos de usuario (valor del fabricante: Microsoft). Vincular a una OU es cosa de las GPO. Domain Admins es quien puede crearlas por defecto, no el único destino. Un grupo de distribución no es de seguridad, así que no vale.',
      },
    },
    { t: 'h', text: 'Confianzas y niveles funcionales' },
    {
      t: 'p',
      md: 'Una **confianza** (*trust*) permite que las cuentas de un dominio usen recursos de otro. Puede ser **unidireccional** o **bidireccional**, y **transitiva** o **no transitiva**. Las confianzas que el bosque crea solas entre sus dominios (al crear un dominio hijo, con su padre) son bidireccionales y transitivas. A mano se crean, según la documentación archivada de Windows Server 2003, las de **acceso directo** (*shortcut*, para acortar el camino entre dominios del mismo bosque), las de **bosque** (entre los dominios raíz de dos bosques) y las de **ámbito Kerberos** (*realm trust*, con un ámbito de administración de Kerberos V5 que no es de Windows), además de las **externas** hacia dominios de fuera del bosque. La página actual de Microsoft Entra Domain Services añade que una confianza de bosque **no se extiende a un tercer bosque**. El Consorcio **no tiene ninguna** con otras organizaciones; un caso con confianzas sería un supuesto.',
    },
    {
      t: 'p',
      md: 'El **nivel funcional** de dominio y de bosque decide qué funciones están disponibles. Microsoft da hoy por soportados tres niveles: **Windows Server 2025**, **Windows Server 2016** y **Windows Server 2012 R2**. Windows Server 2019 y 2022 **no tienen nivel propio**: usan el de 2016. Un DC con Windows Server 2025 admite los niveles 2025 y 2016, pero **no** el 2012 R2, y el nivel 2025 solo admite DC con Windows Server 2025. El nivel de dominio puede ser más alto que el de bosque, nunca más bajo. Qué versión de Windows Server ejecutan DC1 y DC2, y con qué nivel funcional, no está fijado en el Consorcio.',
    },
    {
      t: 'p',
      md: 'Queda la pieza que une todo esto con el inicio de sesión: el **KDC de Kerberos corre en cada DC** y usa la base de datos de AD DS para emitir los tickets. Cómo funcionan esos tickets, NTLM y la protección de las cuentas privilegiadas se ve en la lección `op5m3`.',
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Lo que más se confunde',
      md: '**Todo esto es valor del fabricante: Microsoft**, no norma. **FSMO:** cinco roles; literal, **uno de esquema por bosque** y **un RID por dominio**; el **emulador de PDC** procesa el bloqueo y es la referencia horaria (DC1 en el Consorcio, con los cinco roles). **Infraestructura:** no en un catálogo global, salvo que todos los DC lo sean. **RID:** bloques de **500**. **Catálogo global:** réplica parcial de solo lectura de los demás dominios; puertos **3268/3269** (cuál lleva SSL lo dice IANA, no la tabla de Microsoft). **`sAMAccountName`:** **20** caracteres como mucho; **UPN** único en el bosque. **Grupos:** el local de dominio da permisos **solo en su dominio**; los de distribución no dan permisos; AGDLP es práctica habitual, no término de Microsoft. **GPO:** local, sitio, dominio, OU; gana lo más cercano; **Exigido gana al bloqueo de herencia**; equipo gana a usuario; clientes cada **90 + 0-30 min**, DC cada **5**. **Bloqueo por defecto: 0, sin bloqueo**; 10 y 15 son recomendación de las líneas base; 12/24/10/15/15 y la PSO de 15 son del Consorcio. **Directivas específicas:** a usuarios y grupos globales, nunca a OU. **Niveles funcionales:** 2025, 2016 y 2012 R2.',
    },
    {
      t: 'video',
      title: 'Active Directory por dentro: OU, SID, controladores y roles FSMO',
      youtube: '8gpdCmWsv-4',
      poster: 'videos/dominio-arcedo-poster.png',
      transcript: 'videos/dominio-arcedo-transcript.txt',
    },
    {
      t: 'links',
      title: 'Capítulos del vídeo',
      items: chapters.map(({ start, title }) => ({
        label: `${Math.floor(start / 60)}:${String(start % 60).padStart(2, '0')} · ${title}`,
        href: `/learn/op5m2?video=dominio-arcedo&start=${start}`,
      })),
    },
  ],
  quiz: [
    {
      id: 'op5m2q1',
      domain: 'Identidad corporativa',
      prompt:
        'Según la documentación de Microsoft sobre los roles FSMO, ¿de cuál dice literalmente que solo hay uno por bosque?',
      choices: [
        'El emulador de PDC',
        'El maestro RID',
        'El maestro de esquema',
        'El maestro de infraestructura',
      ],
      answer: 2,
      choiceExplanations: [
        'Cada dominio tiene su propio emulador de PDC. En el ejemplo de tres dominios habría tres titulares de este rol, aunque las personas usen el mismo directorio corporativo.',
        'El maestro RID distribuye a los controladores de su dominio los intervalos de identificadores relativos. Al cambiar de dominio cambia el responsable de ese reparto.',
        'Una clase nueva afecta al esquema común del bosque. Un solo titular coordina las modificaciones de esa definición compartida.',
        'El maestro de infraestructura mantiene referencias a objetos de otros dominios. Que las referencias crucen fronteras no convierte el cargo en único para el bosque.',
      ],
      explain:
        'Imagina un bosque con tres dominios. Comparten la definición de las clases y los atributos del directorio, de modo que hay un maestro de esquema para los tres. El maestro de nombres de dominio también es único por bosque, aunque no aparece entre las alternativas.',
    },
    {
      id: 'op5m2q2',
      domain: 'Identidad corporativa',
      prompt:
        'Una persona de una oficina comarcal acaba de cambiar su contraseña y, poco después, su puesto se autentica con la nueva contra DC2, que la da por incorrecta. Según Microsoft, ¿qué hace DC2 antes de devolver el error?',
      choices: [
        'Reenvía la autenticación fallida al emulador de PDC, que en el Consorcio es DC1',
        'Devuelve el error de inmediato, sin consultar a ningún otro DC',
        'Reenvía la petición al catálogo global más cercano, aunque esté fuera de su sitio',
        'Espera al siguiente ciclo de réplica del KCC',
      ],
      answer: 0,
      choiceExplanations: [
        'En el funcionamiento habitual, DC2 consulta al emulador de PDC antes de comunicar que la contraseña es incorrecta. DC1 desempeña ese rol en este supuesto.',
        'La copia local puede ir por detrás de un cambio reciente. Comunicar el fallo de inmediato descartaría la posibilidad de que otro controlador ya conozca la actualización.',
        'El catálogo global ayuda a localizar objetos del bosque. Aquí ya se conoce la cuenta y se trata de comprobar un cambio en su dominio.',
        'El KCC calcula la topología de replicación. La comprobación de una solicitud concreta tiene un mecanismo propio y puede resolverse sin esperar a la convergencia de las réplicas.',
      ],
      explain:
        'Compara el momento del cambio con el momento de la comprobación. Dos controladores pueden disponer temporalmente de información distinta. Microsoft da prioridad a la réplica de esos cambios hacia el emulador de PDC del dominio, de ahí su papel en la segunda comprobación.',
    },
    {
      id: 'op5m2q3',
      domain: 'Identidad corporativa',
      prompt:
        'Una GPO vinculada al dominio fija un ajuste de equipo con un valor, y otra GPO vinculada a `OU=Puestos` fija ese mismo ajuste con otro. Ninguna está exigida y no hay bloqueo de herencia. ¿Qué valor recibe un puesto de esa OU?',
      choices: [
        'El del dominio, porque el dominio está por encima de la OU',
        'El de la directiva local del puesto, que se procesa la primera y tiene preferencia',
        'Ninguno: los dos valores se anulan y queda el valor por defecto',
        'El de `OU=Puestos`: se procesa después que la del dominio y gana el más cercano',
      ],
      answer: 3,
      choiceExplanations: [
        'El dominio aporta una configuración común. Su posición superior en el árbol hace que se procese antes de la unidad organizativa, lo que permite concretar el valor después.',
        'La política local se procesa al principio. Otra directiva aplicable que llega después puede sustituir el valor inicial.',
        'La resolución de un conflicto usa el orden de precedencia. No hay una operación de cancelación que restaure por sí sola el valor de fábrica.',
        'La directiva de Puestos se aplica después de la del dominio. Como ninguna tiene un vínculo exigido, el valor específico del puesto prevalece en este caso.',
      ],
      explain:
        'Sigue el recorrido habitual de una directiva de equipo desde el ámbito más general hasta la unidad organizativa del puesto. Si dos directivas aplicables dan valores incompatibles al mismo ajuste, aquí prevalece la procesada después. Los ajustes que no entran en conflicto pueden acumularse.',
    },
    {
      id: 'op5m2q4',
      domain: 'Identidad corporativa',
      prompt:
        '¿Qué afirmación sobre el bloqueo de herencia y la opción Exigido de la directiva de grupo es correcta según Microsoft?',
      choices: [
        'El bloqueo de herencia se configura en el vínculo de la GPO y Exigido, en el contenedor',
        'Exigido es del vínculo y prevalece sobre el bloqueo de herencia, que es del contenedor',
        'El bloqueo de herencia impide aplicar todas las GPO superiores, también las exigidas',
        'Solo pueden usarse en GPO vinculadas a sitios',
      ],
      answer: 1,
      choiceExplanations: [
        'Las dos propiedades actúan sobre la herencia, pero se han intercambiado sus ubicaciones. Una unidad puede bloquear la herencia sin modificar cada vínculo superior.',
        'Exigido pertenece a un vínculo concreto. El bloqueo configurado en la unidad organizativa deja pasar las directivas superiores cuyo vínculo está exigido.',
        'El bloqueo permite apartarse de configuraciones superiores ordinarias. Una directiva exigida conserva su precedencia incluso en la unidad que activa el bloqueo.',
        'El ejemplo de un vínculo exigido en el dominio y una unidad con bloqueo ya ilustra el mecanismo sin necesidad de un vínculo de sitio.',
      ],
      explain:
        'Dibuja una directiva vinculada al dominio y dos unidades organizativas debajo. Exigir el vínculo determina cómo se hereda esa directiva. Bloquear la herencia en una unidad afecta a las directivas que le llegan desde arriba, con la excepción de los vínculos exigidos.',
    },
    {
      id: 'op5m2q5',
      domain: 'Identidad corporativa',
      prompt:
        '¿Cuál de estas frases sobre el bloqueo de cuentas distingue bien el valor por defecto de Microsoft de la directiva del Consorcio?',
      choices: [
        'Por defecto la cuenta se bloquea a los 10 intentos durante 15 minutos, y el Consorcio ha mantenido esos valores',
        'Por defecto la cuenta se bloquea a los 5 intentos fallidos, y el Consorcio ha subido ese umbral a 10',
        'En la Default Domain Policy el umbral es 0 (sin bloqueo); los 10 intentos y los 15 minutos de bloqueo y de contador los fija el Consorcio',
        'El bloqueo no puede configurarse en un dominio: solo existe en Microsoft Entra ID',
      ],
      answer: 2,
      choiceExplanations: [
        'Las cifras encajan con la política local. Que una línea base recomiende diez intentos no demuestra que esa sea la configuración inicial de la directiva de dominio.',
        'La ficha de Microsoft distingue la configuración inicial de la recomendada. No documenta una etapa inicial de cinco intentos para esta directiva.',
        'La tabla de la directiva de dominio predeterminada indica cero, que aquí significa que el umbral no activa el bloqueo. El Consorcio adopta diez intentos y fija por separado los dos plazos de quince minutos.',
        'Active Directory de dominio tiene su propia directiva de bloqueo de cuentas. Una política de identidad en la nube pertenece a otro ámbito de administración.',
      ],
      explain:
        'Separa el valor inicial documentado, la recomendación de una línea base y la decisión de la organización. Para este supuesto hay tres magnitudes distintas, el umbral de intentos, el tiempo de bloqueo y el plazo para reiniciar el contador. Que los dos plazos coincidan no los convierte en el mismo ajuste.',
    },
    {
      id: 'op5m2q6',
      domain: 'Identidad corporativa',
      prompt:
        'Con la convención AGDLP del Consorcio, el permiso de lectura de la carpeta de nóminas se da a `DL-NOM-Lectura` y no a `GG-Nominas`. ¿Qué regla de ámbito de Microsoft hace posible ese reparto?',
      choices: [
        'Que un grupo global no puede contener cuentas de usuario, solo otros grupos de su dominio',
        'Que un local de dominio admite grupos globales y da permisos en su dominio, el de la carpeta',
        'Que los grupos globales son siempre de distribución',
        'Que solo los grupos universales, y no los globales, pueden ser miembros de un local de dominio',
      ],
      answer: 1,
      choiceExplanations: [
        'Un grupo global admite cuentas de su propio dominio. Esa posibilidad permite reunir a las personas que desempeñan una función antes de asignarles acceso a recursos.',
        'El grupo local del dominio de la carpeta puede incluir al global de Nóminas. El permiso queda vinculado al recurso y la pertenencia al equipo se administra por separado.',
        'Global describe el ámbito. Seguridad y distribución describen el tipo de grupo. Un grupo global de seguridad puede participar en la asignación de permisos.',
        'Un grupo universal también puede pertenecer al local de dominio. Es una posibilidad adicional y no un paso obligatorio entre el grupo global y el recurso.',
      ],
      explain:
        'Lee AGDLP desde la persona hasta el recurso. La cuenta entra en el grupo global de Nóminas, ese grupo pertenece al local de dominio de lectura y la carpeta concede el permiso a este último. Así se puede cambiar de personal sin editar la lista de permisos de la carpeta.',
    },
    {
      id: 'op5m2q7',
      domain: 'Identidad corporativa',
      prompt: '¿Qué guarda un catálogo global, según Microsoft?',
      choices: [
        'Réplica completa de su dominio, del esquema y de la configuración, y parcial y de solo lectura de los demás dominios',
        'Solo las cuentas de los administradores del bosque, para autenticarlos en cualquier dominio',
        'Una copia completa y modificable de todos los dominios del bosque, que replica con los demás catálogos',
        'Los registros SRV del dominio, en lugar del DNS, para que los clientes localicen los DC',
      ],
      answer: 0,
      choiceExplanations: [
        'El servidor mantiene las particiones completas de su propio dominio, esquema y configuración. Para los demás dominios conserva réplicas parciales de solo lectura. Parcial se refiere a los atributos.',
        'El criterio de inclusión depende de las particiones y de los atributos publicados. Una persona sin funciones administrativas también puede aparecer en una búsqueda del bosque.',
        'Encontrar un objeto remoto no implica que todos sus atributos estén presentes ni que puedan modificarse en la réplica parcial. La escritura corresponde a una réplica modificable de su dominio.',
        'Los registros SRV permiten localizar servicios mediante DNS. El catálogo responde a otra pregunta, qué objetos del directorio coinciden con la búsqueda.',
      ],
      explain:
        'Piensa en una búsqueda de una persona cuyo dominio desconoces. El catálogo global permite localizar objetos por todo el bosque con un conjunto seleccionado de atributos. Si falta un detalle del objeto remoto, se consulta un controlador de su dominio.',
    },
    {
      id: 'op5m2q8',
      domain: 'Identidad corporativa',
      prompt:
        'Supuesto: el Consorcio instala un controlador de dominio con Windows Server 2025. Según la matriz de Microsoft, ¿qué niveles funcionales admite ese controlador?',
      choices: [
        'Cualquiera de los tres soportados: 2025, 2016 y 2012 R2',
        'Solo 2022, que es el nivel propio de Windows Server 2022 y 2025',
        '2019 o 2022, porque son los más recientes antes de 2025',
        'Los niveles 2025 o 2016, pero no el 2012 R2',
      ],
      answer: 3,
      choiceExplanations: [
        'Que la matriz incluya una columna para 2012 R2 indica que hay combinaciones compatibles con ese nivel. La celda correspondiente a un controlador de 2025 queda fuera de ellas.',
        'Windows Server 2022 es una versión del sistema operativo. La matriz carece de un nivel funcional propio con ese año.',
        '2019 y 2022 identifican versiones que pueden ejercer de controlador con el nivel 2016. Tomar los años de lanzamiento como nombres de niveles lleva a esta confusión.',
        'La fila de Windows Server 2025 admite los niveles 2016 y 2025. En una actualización hay que comprobar por separado el nivel del entorno y las versiones de los demás controladores.',
      ],
      explain:
        'En la matriz de Microsoft, busca la fila del sistema operativo instalado en el controlador y después las columnas de nivel funcional. Una versión de Windows Server puede trabajar en más de un nivel y varias versiones pueden compartir nivel.',
    },
  ],
};
