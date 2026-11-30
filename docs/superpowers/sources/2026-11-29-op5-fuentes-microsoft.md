# Dossier de fuentes · bloque `op5` «Identidad corporativa» · documentación oficial de Microsoft

> Consultado el **2026-11-29**. Mapa de estudio, no copia de la documentación: paráfrasis breves; solo se citan
> literalmente cifras, nombres de producto, de atributo, de rol, de evento y de opción. Todo lo de aquí se presenta en
> el curso como **«valor del fabricante: Microsoft»**, nunca como norma. Lo que lleva `⚠ sin fuente` no se pregunta
> como dato de Microsoft.
>
> **Cómo se leyó cada texto.**
>
> - **Microsoft Learn** (`learn.microsoft.com`, versión `en-us`): cada página se descargó entera con
>   `curl -H "Accept: text/markdown"`, que devuelve el markdown fuente con su cabecera de metadatos; la **fecha de
>   cada página es su campo `ms.date`** (fecha de la última revisión de contenido que declara Microsoft). Se leyó el
>   texto con búsquedas dirigidas (grep) y lectura de los apartados pertinentes, no con un resumidor. Tres URL
>   devolvieron la página «404 - Content not found» y no se citan.
> - **Páginas archivadas** (`/previous-versions/...`): las fichas de directiva de contraseñas, bloqueo y Kerberos
>   (Windows 10, fechas 2017-2023) y la explicación de confianzas de Windows Server 2003 (2017) son documentación
>   archivada de Microsoft. Siguen siendo la referencia oficial de los **valores por defecto**, pero se rotulan
>   «archivada».
> - **Blog oficial de Microsoft** (`techcommunity.microsoft.com`, Windows IT Pro Blog): solo para el calendario de
>   retirada de NTLM. Se leyó con un extractor (WebFetch) porque no está en Learn; sus frases son las que el extractor
>   citó entre comillas o resumió.
> - Nada procede de memoria ni de resúmenes de buscadores. Varios anuncios están escritos en futuro y su fecha ya ha
>   pasado hoy (RC4 «a finales del T2 2026», «approved client app» «marzo de 2026», NTLM fase 2 «segundo semestre de
>   2026»): se anotan como **«anunciado en página de fecha X»**, sin afirmar que se hayan cumplido.
> - «Fuente» en las tablas = identificador de la lista de páginas de cada sección; la URL completa está en esa lista.
>   Las citas entre comillas son literales en inglés.

## Índice

1. [A. Active Directory Domain Services](#a-active-directory-domain-services)
2. [B. Kerberos, NTLM y LDAP en Windows](#b-kerberos-ntlm-y-ldap-en-windows)
3. [C. Protección del acceso privilegiado](#c-protección-del-acceso-privilegiado)
4. [D. Microsoft Entra ID](#d-microsoft-entra-id)
5. [E. Identidad híbrida](#e-identidad-híbrida)
6. [F. MFA y métodos de autenticación](#f-mfa-y-métodos-de-autenticación)
7. [G. Acceso condicional](#g-acceso-condicional)
8. [Cifras clave](#cifras-clave)
9. [Cambios recientes (retiradas, renombres, fechas)](#cambios-recientes)
10. [Discrepancias y trampas](#discrepancias-y-trampas)
11. [Lista de `⚠ sin fuente`](#lista-de--sin-fuente)

---

## A. Active Directory Domain Services

### Páginas leídas

| Id | Página (URL) | `ms.date` |
|---|---|---|
| A1 | AD DS overview · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/virtual-dc/active-directory-domain-services-overview | 2025-03-10 |
| A2 | Understanding the Active Directory Logical Model · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/understanding-the-active-directory-logical-model | 2025-05-12 |
| A3 | Forest design models · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/forest-design-models | 2025-05-12 |
| A4 | Active Directory Replication Concepts · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/replication/active-directory-replication-concepts | 2025-05-12 |
| A5 | FSMO roles (KB 197132) · https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/fsmo-roles | 2026-02-12 |
| A6 | Managing RID Issuance · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/managing-rid-issuance | 2025-05-12 |
| A7 | Service overview and network port requirements · https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/service-overview-and-network-port-requirements | 2026-02-12 |
| A8 | Global Catalog (Win32) · https://learn.microsoft.com/en-us/windows/win32/ad/global-catalog | 2018-05-31 |
| A9 | AD DS Functional Levels · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/active-directory-functional-levels | 2025-10-30 |
| A10 | What's new in Windows Server 2025 · https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-windows-server-2025 | 2026-01-15 |
| A11 | How trust relationships work (Entra Domain Services) · https://learn.microsoft.com/en-us/entra/identity/domain-services/concepts-forest-trust | 2025-06-30 |
| A12 | How Domain and Forest Trusts Work (Windows Server 2003, **archivada**) · https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2003/cc773178(v=ws.10) | 2017-10-20 |
| A13 | Naming properties (Win32) · https://learn.microsoft.com/en-us/windows/win32/ad/naming-properties | 2024-09-10 |
| A14 | sAMAccountName · https://learn.microsoft.com/en-us/windows/win32/adschema/a-samaccountname | 2024-09-10 |
| A15 | userPrincipalName · https://learn.microsoft.com/en-us/windows/win32/adschema/a-userprincipalname | 2025-01-09 |
| A16 | Security identifiers · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-identifiers | 2025-06-26 |
| A17 | Lingering objects / tombstone lifetime · https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/information-lingering-objects | 2026-02-12 |
| A18 | Active Directory security groups · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups | 2025-07-02 |
| A19 | Group Policy processing · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing | 2025-06-16 |
| A20 | Minimum password length (**archivada**) · https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/minimum-password-length | 2022-03-30 |
| A21 | Enforce password history (**archivada**) · https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/enforce-password-history | 2017-04-19 |
| A22 | Maximum password age (**archivada**) · https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-password-age | 2017-04-19 |
| A23 | Minimum password age (**archivada**) · https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/minimum-password-age | 2018-11-13 |
| A24 | Password must meet complexity requirements (**archivada**) · https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/password-must-meet-complexity-requirements | 2023-06-07 |
| A25 | Account lockout threshold (**archivada**) · https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-threshold | 2018-11-02 |
| A26 | Account lockout duration (**archivada**) · https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-duration | 2021-08-16 |
| A27 | Reset account lockout counter after (**archivada**) · https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/reset-account-lockout-counter-after | 2018-11-02 |
| A28 | Fine grained password policies · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/adac/fine-grained-password-policies | 2025-06-16 |

### A.1 Estructura lógica: bosque, dominio, árbol, OU

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| A2 | El contenedor superior es el **bosque** (*forest*): uno o más dominios que comparten estructura lógica, **esquema** (definiciones de clases y atributos), **configuración** (sitios y réplica) y **catálogo global**. Los dominios del mismo bosque quedan unidos automáticamente por confianzas **bidireccionales y transitivas** | «two-way, transitive trust relationships» |
| A2 | El **dominio** es una **partición** del bosque: permite replicar los datos solo donde hacen falta. Funciones: identidad de usuario en toda la red, autenticación (los DC dan autenticación y datos de autorización, p. ej. pertenencia a grupos), confianzas hacia otros bosques y réplica (todos los DC de un dominio son iguales, «peers») | — |
| A2 | Las **OU** forman una jerarquía de contenedores dentro de un dominio para agrupar objetos con fines administrativos: **aplicar directiva de grupo** o **delegar autoridad**; el control lo dan las ACL de la OU y de sus objetos | — |
| A3 | Modelos de bosque: **organizativo** (autonomía o aislamiento de servicio o de datos), **de recursos** (aislamiento de servicio) y **de acceso restringido** (aislamiento de datos) | «organizational forest model», «Resource forests», «restricted access forest model» |
| A1 | AD DS incluye un **esquema**, un **catálogo global**, un mecanismo de consulta e índice y un **servicio de réplica**: todos los DC de un dominio guardan una copia completa de los datos de su dominio | — |
| — | Definición de **árbol** (*tree*) como espacio de nombres DNS contiguo | `⚠ sin fuente` (A2 no la define; A11 y A12 solo hablan de «Tree 1/Tree 2» en un diagrama) |

### A.2 Sitios, enlaces de sitio y réplica multimaestro (KCC)

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| A5 | AD es una base de datos **multimaestro**: los cambios pueden hacerse en cualquier DC. Conflictos: gana la última escritura | «last writer wins» |
| A4 | **Sitio**: objeto que representa una o más **subredes** TCP/IP con conexiones fiables y rápidas; cada DC se asocia a un sitio por su IP; un sitio puede alojar DC de varios dominios y un dominio puede estar en varios sitios | — |
| A4 | **Subred**: objeto que asigna direcciones de red a sitios | — |
| A4 | **KCC** (Knowledge Consistency Checker): proceso integrado que se ejecuta en **todos los DC** y genera la topología de réplica, distinta **dentro del sitio** (intrasitio) y **entre sitios** (intersitio); se ajusta solo a altas, bajas y fallos de DC | «Knowledge Consistency Checker (KCC)» |
| A4 | Intrasitio: los DC con escritura se conectan **siempre en anillo bidireccional**, con atajos extra en sitios grandes. Intersitio: capas de **árboles de expansión** (una conexión entre dos sitios por partición, en general sin atajos) | «bidirectional ring», «spanning trees» |
| A4 | **Objeto de conexión**: réplica entrante de un DC origen a uno destino, hijo del objeto **NTDS Settings** del destino; los que crea el KCC aparecen como «automatically generated» | — |
| A4 | **Enlace de sitio** (*site link*): ruta lógica con coste uniforme sobre un transporte; hay que crearlos a mano. Entre sitios unidos, la réplica la hacen los **servidores cabeza de puente** (*bridgehead servers*) | — |
| A4 | Por defecto **todos los enlaces de sitio son transitivos** («bridged»); un **puente de enlaces** (*site link bridge*) solo hace falta si la red no está totalmente enrutada. El coste de los enlaces encadenados se suma | «Bridge all site links» |
| A4 | La réplica **SMTP** no tendrá soporte en futuras versiones de AD DS: no se recomienda crear enlaces SMTP | — |
| A4 | **Caché de pertenencia a grupos universales**: evita necesitar un catálogo global en cada sitio | «Universal group membership caching» |
| A19 | La réplica de AD entre DC del mismo sitio suele tardar **menos de un minuto**; SYSVOL (DFSR) replica cada **15 minutos** dentro del sitio (y como mínimo 15 min entre sitios) | Cifras de la página de GPO |
| — | Coste por defecto de un enlace de sitio (100), intervalo por defecto (180 min), retardo de notificación intrasitio (15 s / 3 s), periodicidad del KCC (15 min) | `⚠ sin fuente` (la página de diseño de enlaces de sitio leída no da cifras) |

### A.3 Los cinco roles FSMO y el bloque de RID

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| A5 | Hay **cinco** roles FSMO | «Schema master», «Domain naming master», «RID master», «PDC emulator», «Infrastructure master» |
| A5 | **Maestro de esquema**: único DC que puede actualizar el esquema. **Uno por bosque** | «There's only one schema master per forest.» |
| A5 | **Maestro de nombres de dominio**: único DC que puede añadir o quitar dominios del bosque (contexto `CN=Partitions,CN=Configuration`) y referencias cruzadas a directorios externos; ámbito de bosque («forest-wide domain name space») | El texto no dice literalmente «uno por bosque»; lo deduce el «forest-wide» |
| A5 | **Maestro RID**: atiende las peticiones de reservas de RID de todos los DC del dominio y mueve objetos entre dominios. **Uno por dominio**. El SID = SID del dominio + **RID** único | «There's one RID master per domain in a directory.» |
| A5 | **Emulador de PDC**: autoridad horaria del dominio (el del dominio raíz del bosque, para toda la empresa, con fuente externa); recibe con preferencia los cambios de contraseña; los fallos por contraseña incorrecta se reenvían a él antes de dar el error; **el bloqueo de cuentas se procesa en él** | «Account lockout is processed on the PDC emulator.» |
| A5 | **Maestro de infraestructura**: actualiza SID y DN de las referencias a objetos de otro dominio. No debe estar en un **catálogo global** salvo que todos los DC lo sean; con la **Papelera de reciclaje** activada deja de tener tareas | El texto no dice literalmente «uno por dominio» (se deduce de «in that domain»); ver §Discrepancias |
| A6 | Un DC pide RID en bloques de **500**; se puede cambiar con el valor `RID Block Size` y, desde Windows Server 2012, el máximo es **15.000** (evento 16653 si se supera) | «blocks of 500 RIDs» · `HKLM\SYSTEM\CurrentControlSet\Services\NTDS\RID Values` |
| A6 | Espacio global de RID: **2^30** (1.073.741.823) por defecto, ampliable a **2^31** (2.147.483.648) desbloqueando el bit 31 (atributo `SidCompatibilityVersion`, irreversible). Techo artificial al **10 %** restante (eventos 16656/16657, atributo `msDS-RIDPoolAllocationEnabled`) | Avisos periódicos: evento **16658** |

### A.4 Catálogo global y puertos de los DC

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| A4, A8 | Un **catálogo global** es un DC que guarda réplica completa de su dominio, del esquema y la configuración, y una **réplica parcial de solo lectura** de todos los demás dominios del bosque (todos los objetos, pocos atributos) | «partial, read-only replica» |
| A7 | Puertos de Active Directory (servicio `LSASS`): **Global Catalog TCP 3268 y TCP 3269**; LDAP TCP/UDP **389**; **LDAP SSL TCP 636**; RPC TCP **135**; RPC dinámico **49152-65535**; SMB TCP **445**; ADWS TCP **9389**; IPsec UDP 500, NAT-T UDP 4500 | La tabla rotula 3268 y 3269 solo como «Global Catalog», **sin decir cuál es SSL** |
| A7 | Kerberos KDC **88** TCP/UDP; «Kerberos Password V5» **464** TCP/UDP; DNS **53**; Windows Time (NTP) UDP **123** | — |
| A7 | Rango de puertos efímeros desde Windows Server 2008/Vista: **49152-65535** (antes 1025-5000) | — |
| — | Que 3268 sea LDAP del GC en claro y 3269 el GC sobre SSL | `⚠ sin fuente` en lo leído (la asignación es la habitual, pero ni A7 ni A8 la escriben) |

### A.5 Niveles funcionales vigentes

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| A9 | Niveles de bosque y dominio **actualmente soportados**: **Windows Server 2025**, **Windows Server 2016** y **Windows Server 2012 R2**. Windows Server 2019 y 2022 **no tienen nivel propio**: usan el de 2016 | — |
| A9 | Un DC con **Windows Server 2025** admite los niveles 2025 y 2016, **no** el 2012 R2. El nivel 2025 solo admite DC con Windows Server 2025 | Matriz de interoperabilidad |
| A9 | El nivel de dominio puede ser **más alto** que el de bosque, nunca más bajo | — |
| A9 | Novedad del nivel 2025: función opcional **páginas de base de datos de 32k** | «Database 32k pages optional feature» |
| A10 | El nuevo nivel equivale a `DomainLevel 10` y `ForestLevel 10` en instalaciones desatendidas; Microsoft no retroadaptará niveles para 2019/2022. El paso a 32k es de todo el bosque | — |
| A9 | Nivel 2016: exige **DFSR** para SYSVOL (2016 es la última versión con FRS) | — |
| A9 | Nivel 2012 R2: protecciones de **Protected Users** en el DC, **directivas de autenticación** y **silos de directivas de autenticación** | «Authentication policies», «Authentication policy silos» |

### A.6 Confianzas

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| A11, A12 | Las confianzas pueden ser **unidireccionales** o **bidireccionales**, y **transitivas** o **no transitivas**. En una unidireccional de A a B (tal como la describe A11), los usuarios de A acceden a recursos de B y no al revés | «one-way», «two-way», «transitive», «non-transitive» |
| A11, A12 | Todas las confianzas entre dominios de un bosque son **bidireccionales y transitivas**; al crear un dominio hijo se crea sola con el padre | — |
| A12 (archivada) | Transitivas que se crean a mano: **de acceso directo** (*shortcut*: entre dominios del mismo árbol o bosque, acorta la ruta), **de bosque** (entre dominios raíz de dos bosques), **de territorio** (*realm*: con un territorio Kerberos V5) | «Shortcut trust», «Forest trust», «Realm trust» |
| A12 (archivada) | Las **no transitivas** son unidireccionales por defecto (bidireccional = dos unidireccionales); son la única forma posible con un dominio NT o con un dominio de otro bosque sin confianza de bosque. La página habla aparte de «external trusts» hacia dominios fuera del bosque; identificar esta no transitiva con la **externa** es deducción | «External trusts» |
| A11 | La **confianza de bosque** solo se crea entre dominios raíz de bosque y **no se extiende a un tercer bosque** | — |

### A.7 Objetos, atributos, SID y tombstone

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| A14 | `sAMAccountName`: nombre de inicio de sesión para clientes antiguos (NT 4.0, 9x, LAN Manager); **20 caracteres o menos**; no admite `" / \ [ ] : ;`, la barra vertical ni `= , + * ? < >` | «20 characters or fewer» |
| A13, A15 | `userPrincipalName`: nombre de inicio de sesión estilo Internet (RFC 822), **prefijo@sufijo**; único en todo el bosque; el sufijo debe ser un dominio del bosque o un sufijo alternativo de `upnSuffixes` | «UPN prefix», «UPN suffix» |
| A16 | El **SID** identifica de forma única a una entidad de seguridad; en cuentas de dominio = **SID del dominio + RID**; nunca se reutiliza. Estructura: revisión, autoridad, subautoridades; la **última subautoridad es el RID** | — |
| A18 | SID bien conocidos de ejemplo: Domain Admins `S-1-5-21-<domain>-512`, Enterprise Admins `S-1-5-21-<root domain>-519`, Protected Users `S-1-5-21-<domain>-525` | Literal de la página |
| A17 | **Tombstone lifetime**: al borrar un objeto queda un *tombstone*. En todas las versiones soportadas de Windows Server el valor por defecto es **180 días** (atributo `tombstoneLifetime` en `CN=Directory Service,CN=Windows NT,CN=Services,...`) | «the default TSL is 180 days» |
| — | Atributo `objectSid` por su nombre | `⚠ sin fuente` (no se abrió la ficha del atributo) |

### A.8 Grupos: tipos y ámbitos

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| A18 | Dos **tipos**: **seguridad** (permisos en DACL, derechos de usuario; también sirven como destino de correo) y **distribución** (solo listas de correo; no van en DACL) | «Security groups», «Distribution groups» |
| A18 | Tres **ámbitos**: **Universal**, **Global**, **Domain Local** (los grupos de `Builtin` tienen ámbito «Builtin Local», inmutable) | — |
| A18 | **Global** — miembros: cuentas y otros globales **del mismo dominio**. Puede ser miembro de: universales del bosque, globales del mismo dominio, locales de dominio de cualquier dominio del bosque o de dominios que confían. Permisos: en cualquier dominio del bosque o dominios/bosques que confían | — |
| A18 | **Universal** — miembros: cuentas, globales y universales de **cualquier dominio del mismo bosque**. Miembro de: universales y locales de dominio del bosque o de bosques que confían. Permisos: en cualquier dominio del bosque o bosques que confían | — |
| A18 | **Domain Local** — miembros: cuentas y globales de cualquier dominio o dominio de confianza, universales del bosque, otros locales de dominio **del mismo dominio**, y cuentas/grupos de otros bosques y dominios externos. Permisos: **solo en su dominio**. Miembro de: otros locales de dominio del mismo dominio y grupos locales de equipos del mismo dominio | — |
| A18 | Conversiones: Global → Universal si no es miembro de otro global; Universal → Global si no contiene universales; Universal → Domain Local si no es miembro de universales; Domain Local → Universal si no contiene locales de dominio | — |
| A18 | Grupos administrativos protegidos por **AdminSDHolder**; Domain Admins es Global; Enterprise Admins y Schema Admins son Universales en modo nativo y existen solo en el dominio raíz (Schema Admins) | — |
| — | Estrategia **AGDLP / AGUDLP** | `⚠ sin fuente` (no aparece en ninguna página de Learn leída) |

### A.9 Directiva de grupo (GPO)

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| A19 | Orden de procesamiento: **1) GPO local, 2) sitio, 3) dominio, 4) OU** (OU padre antes que OU hija); cada aplicación posterior puede sobrescribir la anterior: gana el contenedor más cercano | El acrónimo «LSDOU» **no** aparece en la página |
| A19 | Varios GPO en el mismo contenedor: tiene precedencia el de **orden de vínculo más bajo** | «lowest link order» |
| A19 | La configuración de **equipo** prevalece sobre la de **usuario** | — |
| A19 | **Exigido** (*Enforced*): impide que GPO de contenedores inferiores sobrescriban los de un vínculo superior. **Bloquear herencia** (atributo `GPOptions` en dominios y OU): corta los GPO de niveles superiores, pero **no afecta a los GPO con vínculo exigido**: «Enforced» es propiedad del vínculo y **prevalece** sobre el bloqueo, que es propiedad del contenedor | «Enforced is a link property and takes precedence over block policy inheritance» |
| A19 | Un GPO puede deshabilitarse entero o solo su parte de equipo o de usuario | — |
| A19 | **Filtrado de seguridad** (por grupos, usuarios o equipos; todo el GPO, no por ajuste) y **filtros WMI** (uno por GPO; el mismo filtro puede vincularse a varios GPO; se evalúa en el equipo destino) | — |
| A19 | **Procesamiento de bucle invertido** (*loopback*): modos **Merge** y **Replace** | — |
| A19 | Equipo: al arrancar; usuario: al iniciar sesión. Todo el procesamiento debe acabar en **60 minutos** (no configurable) | — |
| A19 | Actualización en segundo plano cada **90 minutos** con un desfase aleatorio de hasta **30 minutos**; valor 0 = **7 segundos**. Los **DC** buscan cambios cada **5 minutos** | «every 90 minutes», «up to 30 minutes» |
| A19 | Forzar: `gpupdate.exe`, `Invoke-GPUpdate`, GPMC → «Group Policy Update» | — |

### A.10 Directivas de contraseña y bloqueo por defecto (Default Domain Policy)

Todas proceden de fichas **archivadas** (Windows 10 «security policy settings»), fila «Default domain policy».

| Fuente | Ajuste | Valor por defecto en la Default Domain Policy | Rango / notas |
|---|---|---|---|
| A20 | Minimum password length | **7 caracteres** («Seven characters») | 0-14; recomienda **8** o más |
| A21 | Enforce password history | **24** contraseñas recordadas | — |
| A22 | Maximum password age | **42 días** | 1-999 (0 = no caduca) |
| A23 | Minimum password age | **1 día** | 0-998 |
| A24 | Password must meet complexity requirements | **Enabled** | — |
| A25 | Account lockout threshold | **0** intentos («0 invalid sign-in attempts» = sin bloqueo) | Las líneas base de seguridad de Windows **recomiendan 10** (recomendación, no defecto) |
| A26 | Account lockout duration | **Not defined** | 0-99.999 min; 0 = bloqueada hasta que la desbloquee un administrador |
| A27 | Reset account lockout counter after | **Not defined** | 1-99.999 min; líneas base **recomiendan 15** |

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| A28 | **Directivas de contraseña específicas** (*fine grained password policies*): varias directivas de contraseña y bloqueo dentro de un mismo dominio para distintos conjuntos de usuarios. Se aplican **solo a grupos de seguridad globales y a objetos de usuario**. Por defecto solo **Domain Admins** puede crearlas | — |
| A28 | Requisito: nivel funcional de dominio **Windows Server 2012 o superior** (según esta página) | Ver §Discrepancias |
| A28 | Se crean en ADAC: `System` → **Password Settings Container** → New → **Password Settings** (campos obligatorios **Name** y **Precedence**) o con `New-ADFineGrainedPasswordPolicy`; se asignan con `Add-ADFineGrainedPasswordPolicySubject`; resultado efectivo con «View Resultant Password Settings» o `Get-ADUserResultantPasswordPolicy` | Parámetros del ejemplo: `MinPasswordLength`, `PasswordHistoryCount`, `LockoutThreshold`, `Precedence`… (los valores del ejemplo son ilustrativos, no defectos) |
| — | Siglas «PSO» y regla «gana el valor de Precedence más bajo» | `⚠ sin fuente` (A28 no la explica) |

---

## B. Kerberos, NTLM y LDAP en Windows

### Páginas leídas

| Id | Página (URL) | `ms.date` |
|---|---|---|
| B1 | Kerberos authentication overview · https://learn.microsoft.com/en-us/windows-server/security/kerberos/kerberos-authentication-overview | 2026-09-14 |
| B2 | Maximum lifetime for user ticket (**archivada**) · https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-lifetime-for-user-ticket | 2017-04-19 |
| B3 | Maximum lifetime for user ticket renewal (**archivada**) · https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-lifetime-for-user-ticket-renewal | 2017-04-19 |
| B4 | Maximum lifetime for service ticket (**archivada**) · https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-lifetime-for-service-ticket | 2017-04-19 |
| B5 | Maximum tolerance for computer clock synchronization (**archivada**) · https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-tolerance-for-computer-clock-synchronization | 2017-04-19 |
| B6 | Service principal names · https://learn.microsoft.com/en-us/windows/win32/ad/service-principal-names | 2025-02-19 |
| B7 | Default user accounts (KRBTGT) · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-default-user-accounts | 2025-06-30 |
| B8 | [MS-PAC] · https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-pac/166d8064-c863-41e1-9c23-edaaa5f36962 | (especificación; sin `ms.date`) |
| B9 | Kerberos Constrained Delegation Overview · https://learn.microsoft.com/en-us/windows-server/security/kerberos/kerberos-constrained-delegation-overview | 2025-08-25 |
| B10 | Protected Users security group · https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/protected-users-security-group | 2025-06-27 |
| B11 | How to configure protected accounts · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/how-to-configure-protected-accounts | 2025-07-09 |
| B12 | Group Managed Service Accounts overview · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-managed-service-accounts/group-managed-service-accounts/group-managed-service-accounts-overview | 2025-07-01 |
| B13 | Getting started with gMSA · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-managed-service-accounts/group-managed-service-accounts/getting-started-with-group-managed-service-accounts | 2026-04-16 |
| B14 | Delegated Managed Service Accounts overview · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/delegated-managed-service-accounts/delegated-managed-service-accounts-overview | 2025-05-30 |
| B15 | NTLM overview · https://learn.microsoft.com/en-us/windows-server/security/kerberos/ntlm-overview | 2025-04-17 |
| B16 | Deprecated features for Windows client · https://learn.microsoft.com/en-us/windows/whats-new/deprecated-features | 2026-11-11 |
| B17 | Removed or deprecated features in Windows Server · https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server | 2026-11-16 |
| B18 | Blog «Advancing Windows security: Disabling NTLM by default» (Windows IT Pro Blog, 29-1-2026, actualizado 22-10-2026; **leído con extractor**) · https://techcommunity.microsoft.com/blog/windows-itpro-blog/advancing-windows-security-disabling-ntlm-by-default/4489526 | — |
| B19 | Detect and remediate RC4 usage in Kerberos · https://learn.microsoft.com/en-us/windows-server/security/kerberos/detect-remediate-rc4-kerberos | 2026-02-06 |
| B20 | LDAP signing overview · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing | 2026-10-02 |
| B21 | LDAP channel binding · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-channel-binding | 2026-10-02 |
| B22 | Enable LDAP over SSL with a third-party CA · https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/enable-ldap-over-ssl-3rd-certification-authority | 2026-02-12 |
| A7, A10 | (puertos y novedades de Windows Server 2025, ver sección A) | — |

### B.1 Kerberos: piezas y puertos

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| B1 | Windows implementa **Kerberos versión 5** con extensiones (clave pública, datos de autorización, delegación). El **KDC** se ejecuta en **cada DC** y usa la base de datos de AD DS. Tres partes: cliente, servicio y KDC | «Key Distribution Center (KDC)» |
| B1 | Al iniciar sesión se obtiene un **TGT** (*ticket-granting ticket*) y con él se piden **tickets de servicio**; el servicio no consulta al DC en cada conexión salvo para validar el **PAC** | «ticket-granting ticket (TGT)», «Privilege Attribute Certificate (PAC)» |
| B1 | Ventajas frente a NTLM: delegación, SSO, interoperabilidad, menos carga en el DC y **autenticación mutua** (NTLM no permite al cliente verificar al servidor) | — |
| B8 | El **PAC** codifica datos de autorización: pertenencias a grupos, credenciales adicionales, perfil y directiva | — |
| B6 | **SPN**: identificador único de una instancia de servicio; Kerberos lo usa para asociarla a su cuenta de inicio de sesión. Debe registrarse en la cuenta; **un SPN solo puede registrarse en una cuenta** | — |
| B7 | **KRBTGT**: cuenta de servicio del KDC; no se puede borrar, renombrar ni habilitar; se crea con el dominio. Su contraseña deriva la clave que cifra los TGT; tras restablecerla debe aparecer el **evento 9** del KDC | «KRBTGT» |
| A7 | Puertos: Kerberos **88** TCP/UDP, cambio de contraseña Kerberos **464** TCP/UDP | — |
| B1, A10 | Desde **Windows Server 2025**, Kerberos **ignora** la clave de registro `SupportedEncryptionTypes`; se configura por directiva de grupo. El KDC de 2025 **ya no emite TGT con RC4** | — |

### B.2 Valores por defecto de la directiva Kerberos (Default Domain Policy)

| Fuente | Ajuste | Defecto | Rango |
|---|---|---|---|
| B2 | Maximum lifetime for user ticket | **10 horas** (también «DC effective») | 0-99.999 h |
| B3 | Maximum lifetime for user ticket renewal | **7 días** | 0-99.999 días |
| B4 | Maximum lifetime for service ticket | **600 minutos** | — |
| B5 | Maximum tolerance for computer clock synchronization | **5 minutos** | 1-99.999 min |

### B.3 Delegación

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| B9 | **Delegación restringida**: limita a qué servicios puede delegar un servidor en nombre del usuario; tradicionalmente la configura un administrador de dominio en la cuenta del servicio de entrada (extensión **S4U2Proxy**) | «Kerberos constrained delegation», «S4U2Proxy» |
| B9 | **Delegación restringida basada en recursos** (desde Windows Server 2012): la decide el **propietario del recurso** en la cuenta del servicio de destino; funciona **entre dominios**; atributo/parámetro `PrincipalsAllowedToDelegateToAccount`. SID nuevos `S-1-18-1` (identidad afirmada por autoridad) y `S-1-18-2` (afirmada por servicio) | «Resource-based constrained delegation» |
| B9 | La alternativa insegura es la **delegación sin restricciones** («unconstrained delegation») | — |
| B11, B7 | Para impedir la delegación de una cuenta sensible: casilla **«Account is sensitive and cannot be delegated»** | Literal de la opción |
| — | Mecánica de la delegación sin restricciones (TGT reenviado guardado en el servidor) | `⚠ sin fuente` |

### B.4 Protected Users

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| B10, A18 | Grupo **global** de seguridad (RID **525**), introducido con Windows Server 2012 R2; protección **no configurable**; requiere nivel funcional de dominio **2012 R2** para la parte del DC | — |
| B10 | En el equipo: CredSSP y WDigest no guardan la contraseña en claro; NTLM no guarda la contraseña ni el **NTOWF**; Kerberos no crea claves **DES ni RC4**; no se guarda verificador en caché (**sin inicio de sesión sin conexión**) | — |
| B10 | En el DC, los miembros no pueden: autenticarse con **NTLM**; usar **DES o RC4** en la preautenticación; ser delegados con delegación **restringida o sin restricciones**; renovar el TGT más allá de las **4 horas** iniciales | «240 minutes» |
| B10 | **No** añadir cuentas de **servicio ni de equipo**. Solo funciona con **AES**: cuentas migradas o con contraseña antigua deben cambiarla | — |

### B.5 Cuentas de servicio administradas

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| B12 | **sMSA** (independiente) y **gMSA** (de grupo, varios servidores o granja con NLB): Windows gestiona la contraseña y simplifica los SPN; la contraseña la calcula el DC a partir de claves del **Key Distribution Service** (`kdssvc.dll`) que cambian periódicamente. No aplica antes de Windows Server 2012 | «group Managed Service Account (gMSA)» |
| B13 | Requisito: **clave raíz KDS** en el dominio (evento **4004** en el registro KdsSvc); el intervalo se fija con `-ManagedPasswordIntervalInDays` | — |
| B14 | **dMSA** (*delegated Managed Service Account*), nuevo en **Windows Server 2025**: migra una cuenta de servicio tradicional a una cuenta ligada a la identidad de la máquina, con claves aleatorias, y **deshabilita la contraseña original**; el secreto solo existe en el DC y puede protegerse con **Credential Guard**. No se puede migrar de MSA/gMSA a dMSA. Esperar al menos dos vidas de ticket (**14 días**) antes de completar la migración | Atributo `groupMSAMembership` |
| — | Intervalo por defecto de cambio de contraseña de una gMSA (30 días) | `⚠ sin fuente` |

### B.6 NTLM: estado y retirada

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| B15 | NTLM es una familia de protocolos de desafío-respuesta en `Msv1_0.dll` (LAN Manager v1/v2, NTLM v1/v2); sigue siendo necesario en grupos de trabajo y para inicio de sesión local; **Kerberos v5 es el preferido** en AD | — |
| B16 (entrada NTLM, fecha junio de 2024) | **Todas** las versiones de NTLM (LANMAN, NTLMv1, NTLMv2) están **en desuso** («deprecated») y sin desarrollo; seguirán funcionando en la próxima versión. Sustituir las llamadas por **Negotiate** (intenta Kerberos y solo cae a NTLM si hace falta). **Actualización de noviembre de 2024: NTLMv1 retirado** a partir de **Windows 11 24H2** y **Windows Server 2025** | «[Update - November 2024]» |
| B17 | En Windows Server: **NTLMv1 retirado**; LANMAN y NTLMv2 en desuso; NTLMv2 seguirá funcionando pero se retirará en una versión futura | — |
| B18 (blog, extractor) | Hoja de ruta en tres fases: **Fase 1** «Building visibility and control»: auditoría mejorada de NTLM, **disponible ya** en Windows Server 2025 y Windows 11 24H2+. **Fase 2** «Addressing the top NTLM pain points»: **IAKerb** y **Local KDC** (en preversión) y componentes que negocian Kerberos primero, **segundo semestre de 2026**. **Fase 3** «NTLM disabled by default»: NTLM de red **deshabilitado por defecto** en la **próxima versión principal de Windows Server** y clientes asociados; volver a usarlo exigirá rehabilitarlo con nuevas directivas | Sin fecha concreta para la fase 3; el blog advierte que los plazos pueden cambiar |
| B18 (blog, extractor) | **IAKerb**: Kerberos funciona aunque no haya conexión directa con un DC (antes forzaba NTLM). **Local KDC**: la autenticación de cuentas locales deja de forzar NTLM | — |
| B19 | **RC4 en Kerberos en desuso**. Desde las actualizaciones del 8-11-2022 (CVE-2022-37966), el cifrado por defecto pasó a **AES-SHA1** para cuentas sin tipo explícito. Microsoft **anunció** (página de 2026-02-06) que deshabilitará RC4 como tipo supuesto por defecto en los DC **a finales del segundo trimestre de 2026** (CVE-2026-20833, KB 5073381) | Atributo `msDS-SupportedEncryptionTypes` |

### B.7 Firma LDAP, enlace de canal y LDAPS

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| B20 | La **firma LDAP** da integridad y autenticidad, **no confidencialidad**; solo aplica a sesiones **SASL sin TLS** en el puerto 389; **no protege los enlaces simples** (*simple binds*), que necesitan TLS | — |
| B20 | Cuatro capas: firma LDAP · **sellado SASL** (confidencialidad) · **TLS (LDAPS 636 o STARTTLS en 389)** · **enlace de canal (CBT)**, que ata la autenticación a la sesión TLS (sobre todo contra **retransmisión NTLM**) | — |
| B20, A10 | **Windows Server 2025** exige firma LDAP **por defecto en despliegues nuevos**: directivas «Domain controller: LDAP server signing requirements» (**None** / **Require signing**) y «Domain controller: LDAP server signing requirements enforcement» (activada por defecto en despliegues nuevos). Los clientes de 2025 y de **Windows 11 24H2** cifran LDAP por defecto. En una **actualización in situ** se conservan las directivas previas | Literal de las directivas |
| B20 | **Windows Server 2022 o anterior**: firma opcional; el DC acepta enlaces firmados y sin firmar | — |
| B20 | Eventos (registro Directory Service): **2886** (al arrancar: el DC no rechaza enlaces sin firma), **2887** (resumen de 24 h de enlaces sin firma **permitidos**), **2888** (resumen de 24 h **rechazados**), **2889** (detalle por cliente con IP; exige el nivel de diagnóstico «16 LDAP Interface Events» = **2**) | — |
| B21 | Directiva «Domain controller: LDAP server channel binding token requirements» (`LdapEnforceChannelBinding`): **0 Never**, **1 When supported**, **2 Always** | — |
| B21 | **Windows Server 2025** (despliegue nuevo): **When supported** y auditoría activa por defecto. **2022 o anterior**: **Never**; las actualizaciones de **marzo de 2023** activan la auditoría de CBT | ADV190023 |
| B21 | Eventos: **3039** (enlace TLS que falla la validación CBT), **3040** (resumen de 24 h con política Never), **3041** (recordatorio para exigir CBT), **3074** (fallaría con la exigencia), **3075** (el cliente no envía CBT). 3039/3074/3075 solo con política 1 o 2; 3074/3075 requieren 2022 (ago. 2023) o 2019 (oct. 2023) y diagnóstico 2 | — |
| B22 | Requisitos del certificado **LDAPS**: en el almacén **Personal** del equipo local (si hay uno en el almacén **NTDS**, se usa ese), con su **clave privada** (sin protección fuerte), EKU **Server Authentication (1.3.6.1.5.5.7.3.1)**, y el nombre del DC en el **CN del Subject** o en una entrada DNS del **Subject Alternative Name** | «1.3.6.1.5.5.7.3.1» |
| A10 | Windows Server 2025: LDAP admite **TLS 1.3**; los atributos confidenciales solo se leen/escriben por conexión cifrada | — |

---

## C. Protección del acceso privilegiado

### Páginas leídas

| Id | Página (URL) | `ms.date` |
|---|---|---|
| C1 | Enterprise access model · https://learn.microsoft.com/en-us/security/privileged-access-workstations/privileged-access-access-model | 2026-11-10 |
| C2 | Why are privileged access devices important · https://learn.microsoft.com/en-us/security/privileged-access-workstations/privileged-access-devices | 2026-11-10 |
| C3 | Windows LAPS overview · https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview | 2026-09-14 |
| C4 | Windows LAPS policy settings · https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-management-policy-settings | 2025-06-26 |
| C5 | Windows LAPS technical reference (esquema) · https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-technical-reference | 2025-05-12 |
| C6 | Windows LAPS legacy emulation mode · https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-scenarios-legacy | 2025-05-12 |
| C7 | AD forest recovery: reset the krbtgt password · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-reset-the-krbtgt-password | 2025-05-21 |
| B7, B10, B19 | (KRBTGT, Protected Users, RC4; sección B) | — |

### C.1 Modelo de acceso empresarial y estaciones de acceso privilegiado

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| C1 | El **modelo de acceso empresarial** (*enterprise access model*) **evoluciona del modelo de niveles de AD** (*AD tier model*), centrado en contener la escalada en un AD local. Planos: **control plane**, **management plane**, **data/workload plane**, más vías de **user access**, **app access** y **privileged access** | «Evolution from the AD tier model» |
| C1 | **Tier 0** se amplía hasta convertirse en el **plano de control** (todo el control de acceso, incluida la red cuando es la única opción, p. ej. OT). **Tier 1** se divide en **management plane** y **data/workload plane**. **Tier 2** se divide en **user access** y **app access** | — |
| C1 | Principios: Zero Trust en todo acceso (suponer brecha, validación explícita, mínimo privilegio) y **jerarquía** que impida controlar planos superiores desde inferiores | — |
| C2 | Perfiles de dispositivo: **Enterprise**, **Specialized**, **Privileged**. El **privileged workstation** es el más endurecido: control de aplicaciones, Credential Guard, BitLocker, URL denegadas por defecto («Deny Default»), sin derechos de administrador, AppLocker aplicado, sin unir dispositivos personales | Tabla de perfiles |
| — | La sigla «PAW» como nombre vigente | Aparece en la ruta de la URL (`privileged-access-workstations`); el texto leído habla de «privileged access devices» y «secure workstation» |

### C.2 Windows LAPS

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| C3 | **Windows LAPS** (*Windows Local Administrator Password Solution*): función **nativa de Windows** que rota y guarda la contraseña de una cuenta de administrador local en equipos unidos a **Microsoft Entra** o a **Windows Server Active Directory**; también la de **DSRM** en los DC | — |
| C3 | Disponible desde la actualización del **11 de abril de 2023** (Windows 10/11, Server 2019/2022) e integrado en Windows 11 23H2+ y Windows Server 2025. Windows 10 llegó al fin de soporte el **14-10-2025** | — |
| C3 | Copia de seguridad en **Entra ID** (equipos unidos a Entra) o en **AD** (equipos unidos a AD); los híbridos eligen uno, **nunca los dos a la vez** | «You can't back up passwords to both» |
| C4 | `BackupDirectory`: **0** deshabilitado (defecto), **1** Microsoft Entra, **2** Windows Server AD | — |
| C4 | `PasswordAgeDays`: defecto **30 días** (mín. 1; **7** si el destino es Entra; máx. 365). `PasswordLength`: defecto **14**. `PasswordComplexity`: defecto **4**; valores 5-8 (frases de paso, legibilidad) solo en Windows 11 24H2 / Server 2025 | — |
| C5 (los `ms-Mcs-*` también en C6) | Atributos de esquema de Windows LAPS en AD: `msLAPS-Password`, `msLAPS-EncryptedPassword`, `msLAPS-EncryptedPasswordHistory`, `msLAPS-PasswordExpirationTime`, `msLAPS-EncryptedDSRMPassword`, `msLAPS-EncryptedDSRMPasswordHistory`, `msLAPS-CurrentPasswordVersion`. LAPS heredada: `ms-Mcs-AdmPwd`, `ms-Mcs-AdmPwdExpirationTime` | Literal |
| C3 | La **LAPS heredada** (*legacy Microsoft LAPS*, 2016) está **en desuso desde Windows 11 23H2**: los sistemas nuevos **bloquean su instalador MSI** y no recibirá cambios. Existe un **modo de emulación** transitorio que guarda la contraseña **en claro** en AD (sin cifrado ni historial) | «legacy Microsoft LAPS emulation mode» |
| A10 | Windows Server 2025 añade a LAPS: gestión automática de cuenta, detección de reversión de imagen (`msLAPS-CurrentPasswordVersion`), frases de paso y acción posautenticación que termina procesos | — |

### C.3 Mitigaciones que documenta Microsoft (solo lo leído)

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| C7 | Restablecer la contraseña de **krbtgt** (en la guía de **recuperación del bosque**): hacerlo **dos veces**, esperando **10 horas** entre ambas (la vida máxima de los tickets de usuario y de servicio); el historial de contraseñas de krbtgt es **2**, así que dos cambios eliminan las antiguas | Contexto: recuperación de bosque, no «golden ticket» |
| B7 | Cambiar las contraseñas de KRBTGT y de las confianzas **con regularidad**; ante sospecha de compromiso, respuesta profesional a incidentes; restablecerla equivale a renovar la clave de una CA raíz | — |
| B19 | **Kerberoasting**: los atacantes capturan tickets de servicio y rompen su cifrado sin conexión; la mitigación documentada es pasar de **RC4** a **AES-SHA1** | «Kerberoasting» |
| C3 | Windows LAPS protege frente a **pass-the-hash** y movimiento lateral (contraseñas de administrador local distintas y rotadas) | «Protection against pass-the-hash and lateral-traversal attacks» |
| B10 | Protected Users evita que queden en caché credenciales reutilizables (NTOWF, claves RC4/DES) | — |
| — | «Golden ticket» como término y su mitigación; contraseñas largas (p. ej. 25+ caracteres) en cuentas de servicio | `⚠ sin fuente` |

---

## D. Microsoft Entra ID

### Páginas leídas

| Id | Página (URL) | `ms.date` |
|---|---|---|
| D1 | New name for Azure Active Directory · https://learn.microsoft.com/en-us/entra/fundamentals/new-name | 2025-05-07 |
| D2 | What is Microsoft Entra · https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra | 2026-06-18 |
| D3 | Add a custom domain name · https://learn.microsoft.com/en-us/entra/fundamentals/add-custom-domain | 2026-06-18 |
| D4 | Learn about groups · https://learn.microsoft.com/en-us/entra/fundamentals/concept-learn-about-groups | 2026-05-27 |
| D5 | Dynamic membership rules · https://learn.microsoft.com/en-us/entra/identity/users/groups-dynamic-membership | 2026-11-16 |
| D6 | Compare Active Directory to Microsoft Entra ID · https://learn.microsoft.com/en-us/entra/fundamentals/compare | 2022-08-17 |
| D7 | Microsoft Entra Domain Services overview · https://learn.microsoft.com/en-us/entra/identity/domain-services/overview | 2026-02-16 |
| D8 | Compare identity solutions (AD DS / Entra ID / Domain Services) · https://learn.microsoft.com/en-us/entra/identity/domain-services/compare-identity-solutions | 2025-06-30 |
| D9 | Best practices for Microsoft Entra roles · https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/best-practices | 2026-06-01 |
| D10 | Built-in roles (permissions reference) · https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference | 2026-11-03 |
| D11 | Manage emergency access admin accounts · https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access | 2026-06-04 |
| D12 | What is Privileged Identity Management? · https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure | 2026-11-17 |
| D13 | Configure Microsoft Entra role settings in PIM · https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings | 2026-04-23 |
| D14 | Access reviews overview · https://learn.microsoft.com/en-us/entra/id-governance/access-reviews-overview | 2026-03-12 |
| D15 | What are Lifecycle Workflows? · https://learn.microsoft.com/en-us/entra/id-governance/what-are-lifecycle-workflows | 2026-11-03 |
| D16 | Automate app provisioning (SCIM) · https://learn.microsoft.com/en-us/entra/identity/app-provisioning/user-provisioning | 2026-04-01 |
| D17 | How provisioning works · https://learn.microsoft.com/en-us/entra/identity/app-provisioning/how-provisioning-works | 2026-11-03 |
| D18 | Microsoft Entra licensing · https://learn.microsoft.com/en-us/entra/fundamentals/licensing | 2026-10-07 |
| D19 | Password policies (combined policy) · https://learn.microsoft.com/en-us/entra/identity/authentication/concept-password-ban-bad-combined-policy | 2025-03-04 |
| D20 | Smart lockout · https://learn.microsoft.com/en-us/entra/identity/authentication/howto-password-smart-lockout | 2026-06-03 |
| D21 | Protect Microsoft 365 from on-premises attacks · https://learn.microsoft.com/en-us/entra/architecture/protect-m365-from-on-premises-attacks | 2025-01-03 |

### D.1 Nombre, inquilino, dominios

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| D1 | **Azure Active Directory (Azure AD, AAD)** pasó a llamarse **Microsoft Entra ID**. Licencias: Azure AD Free → **Microsoft Entra ID Free**; Premium P1 → **Microsoft Entra ID P1**; Premium P2 → **Microsoft Entra ID P2**. Windows Server **Active Directory** (AD DS, AD FS) **no** cambia de nombre | — |
| D1 | Renombres de producto: **Microsoft Entra Connect**, **Microsoft Entra Connect Sync**, **Microsoft Entra Domain Services**, **Microsoft Entra Conditional Access**, **Microsoft Entra ID Protection**, **Microsoft Entra ID Governance**, **Microsoft Entra Privileged Identity Management (PIM)**, **Microsoft Entra pass-through authentication**, **Microsoft Entra password hash synchronization**, **Microsoft Entra seamless single sign-on (SSO)** | Literal de la tabla de D1 |
| D1 | **ADAL** en desuso (sin parches de seguridad; migrar a **MSAL**); **Azure AD Graph** en desuso; Azure AD PowerShell «planned for deprecation on March 30, 2024» (anuncio; migrar a Microsoft Graph PowerShell) | — |
| D2 | Microsoft Entra ID es un servicio de **gestión de identidades y accesos en la nube**; todo inquilino de Microsoft 365, Azure o Dynamics CRM Online es un **inquilino de Microsoft Entra** | «tenant» |
| D3 | Cada inquilino nace con un dominio inicial `domainname.onmicrosoft.com`, que **no se puede cambiar ni borrar**; se añaden **dominios personalizados** y se verifican con un registro **TXT o MX** en el registrador (TTL sugerido **3600 s**) | — |

### D.2 Usuarios y grupos

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| D4 | Tipos de grupo: **Security** (usuarios, dispositivos, entidades de servicio; admite anidamiento) y **Microsoft 365** (solo usuarios). Pertenencia: **Assigned**, **Dynamic** de usuarios y **Dynamic** de dispositivos | «Assigned groups», «Dynamic membership group for users», «Dynamic membership group for devices» |
| D5 | Los **grupos dinámicos** se rellenan por reglas sobre atributos; una regla no puede mezclar usuarios y dispositivos. Máximo **15.000** grupos dinámicos por inquilino. Requieren licencia **Microsoft Entra ID P1** (o Intune for Education) por cada usuario miembro | «15,000 dynamic membership groups» |

### D.3 Qué no es Entra ID: AD DS frente a Entra ID frente a Entra Domain Services

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| D6 | Diferencias: en AD la administración se delega con **dominios, OU y grupos**; en Entra ID, con **roles integrados** (RBAC). AD gestiona equipos con **directiva de grupo**; Entra ID une dispositivos y los gestiona con **Intune** y acceso condicional. Las apps locales con **LDAP, NTLM y Kerberos** se publican mediante **Microsoft Entra application proxy** | Página de 2022 (con el nombre nuevo) |
| D8 | Equipos **unidos a Entra**: autenticación **OAuth / OpenID Connect**, gestión por **MDM (Intune)**, funcionan por Internet. Equipos **unidos a Domain Services**: **Kerberos y NTLM**, **directiva de grupo**, deben estar en la red virtual del dominio administrado | — |
| D7 | **Microsoft Entra Domain Services** (antes Azure AD Domain Services) es un **servicio aparte**: dominio administrado con unión a dominio, **directiva de grupo**, **LDAP** y autenticación **Kerberos/NTLM**, sin desplegar ni parchear DC. Entra ID es la fuente de autoridad. Pensado para apps heredadas («lift-and-shift»), como capacidad transitoria, **no** como sustituto del AD local | — |
| D8 | Dominio administrado frente a AD DS propio: sin privilegios de **Domain/Enterprise Admin**, sin **extensiones de esquema**, delegación restringida solo **basada en recursos**, **OU personalizadas** sí, **LDAPS** sí, **confianzas de bosque** sí (requiere SKU **Enterprise**) | — |
| — | Frase literal «Entra ID no tiene OU, GPO, LDAP ni Kerberos nativos» | `⚠ sin fuente` como cita; se deduce de D6 y D8 (enseñar como deducción) |

### D.4 Roles integrados y buenas prácticas

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| D10 | **Global Administrator**: rol privilegiado con acceso a todas las funciones administrativas de Entra ID y de servicios que usan identidades de Entra. **Global Reader**: contrapartida de solo lectura. **Privileged Role Administrator**: gestiona asignaciones de roles y PIM. **Conditional Access Administrator**: gestiona el acceso condicional. **Hybrid Identity Administrator**: configura el aprovisionamiento de AD a Entra con Cloud Provisioning y gestiona Microsoft Entra Connect, **PTA**, **PHS**, **seamless SSO** y la federación (no Connect Health). **Security Administrator**: funciones de seguridad en Defender, ID Protection y autenticación | Nombres de rol literales |
| D9 | Buenas prácticas: mínimo privilegio; **PIM** para acceso **just-in-time**; MFA para todos los administradores; **revisiones de acceso** periódicas; **menos de cinco** Global Administrators (con 5 o más aparece una tarjeta de alerta); **menos de 10** asignaciones de roles privilegiados (más de 10 = aviso); asignar roles a **grupos** | «fewer than five», «fewer than 10» |
| D9 | Recomienda **dos** cuentas de acceso de emergencia **solo en la nube** con Global Administrator **permanente** | «two cloud-only emergency access accounts» |
| D21 | Aislar las identidades privilegiadas: **cuentas solo en la nube** para los roles privilegiados de Entra ID y Microsoft 365; **ninguna cuenta local** debe tener privilegios administrativos en Microsoft 365; los objetos sincronizados no deben tener más privilegios que un usuario (añadido el 2026-11-29 tras la revisión de `op5s1`) | «Use cloud-only accounts for Microsoft Entra ID and Microsoft 365 privileged roles.» · «No on-premises accounts should have administrative privileges in Microsoft 365.» |

### D.5 Cuentas de acceso de emergencia («break glass»)

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| D11 | Crear **dos o más** cuentas de emergencia (resumen final: «at least two»); **solo en la nube**, con dominio `*.onmicrosoft.com`, ni federadas ni sincronizadas; rol **Global Administrator** asignado de forma **activa permanente** (no elegible) en PIM | «two or more», «at least two» |
| D11 | Método: **sin contraseña y resistente a phishing**, que cumpla la **MFA obligatoria**: **passkey (FIDO2)** (recomendado) o **autenticación basada en certificados**; distinto del método de las demás cuentas administrativas | — |
| D11 | **Excluirlas** de las directivas de acceso condicional que bloquean o restringen (grupo dedicado, p. ej. «EmergencyAccess»); las directivas en **solo informe** no necesitan exclusión. **Probar** el acceso periódicamente (p. ej. **cada trimestre**) y vigilar los registros de inicio de sesión y auditoría | — |

### D.6 PIM, revisiones de acceso, ciclo de vida y SCIM

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| D12 | **PIM**: acceso privilegiado **just-in-time**, asignaciones **con fecha de inicio y fin**, **aprobación** para activar, **justificación**, **notificaciones**, **revisiones de acceso**, impide quitar la última asignación activa de Global Administrator y Privileged Role Administrator. Asignaciones **eligible** (hay que activarlas) y **active** | «just-in-time», «time-bound», «eligible», «active» |
| D18 | Licencia de **PIM**: **Microsoft Entra ID P2**, **Microsoft Entra ID Governance**, Microsoft Entra Suite o Microsoft 365 E7 | — |
| D13 | «Activation maximum duration»: de **1 a 24 horas**. Opciones al activar: MFA, **contexto de autenticación de acceso condicional**, justificación, aprobación (al menos un aprobador; se recomiendan **dos**; si no se eligen, aprueban los Privileged Role Administrators / Global Administrators activos) | — |
| — | Duración de activación por defecto (8 h) y caducidad por defecto de asignaciones | `⚠ sin fuente` |
| D14 | **Revisiones de acceso**: revisar periódicamente pertenencias a grupos, acceso a aplicaciones y asignaciones de roles. Licencia: capacidades básicas con **P2**; las avanzadas, con **ID Governance** (D18) | — |
| D15 | **Lifecycle Workflows** automatizan las fases **Joiner / Mover / Leaver** (alta, cambio de puesto, baja). Licencia: **Microsoft Entra ID Governance** (D18) | «Joiner», «Mover», «Leaver» |
| D16 | Aprovisionamiento automático a aplicaciones con **SCIM** (*System for Cross-domain Identity Management*), esquema común de usuario; se combina con SAML u OIDC para el inicio de sesión | — |
| D17 | Ciclo **inicial** y luego ciclos **incrementales** continuos; el intervalo depende de cada aplicación | Intervalo fijo (40 min) `⚠ sin fuente` |

### D.7 Contraseñas y bloqueo en la nube

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| D19 | Contraseña de cuentas creadas en Entra ID: mínimo **8** y máximo **256** caracteres. Caducidad: valor por defecto **90 días** («Password expiry duration») y «Let passwords never expire» = **false** por defecto, según esta página | Ver §Discrepancias |
| D19 | La directiva de Entra **no** se aplica a usuarios sincronizados salvo que se active `CloudPasswordPolicyForPasswordSyncedUsersEnabled` | — |
| D20 | **Bloqueo inteligente** (*smart lockout*): por defecto bloquea tras **10** intentos fallidos (Azure público) o **3** (US Government); primer bloqueo de **un minuto**, luego más largo; no cuenta dos veces la misma contraseña errónea (recuerda las **3** últimas). Se integra con PHS o con PTA, pero la regla de ajuste va bajo «When using pass-through authentication»: **solo con PTA**, el umbral de Entra debe ser **menor** que el de AD DS (este, al menos 2-3 veces mayor) y la duración del bloqueo de Entra, **más larga** que la de AD DS. No se aplica a PHS (corregido 2026-11-30, canon §9 punto 122) | — |

---

## E. Identidad híbrida

### Páginas leídas

| Id | Página (URL) | `ms.date` |
|---|---|---|
| E1 | What is Microsoft Entra Connect · https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/whatis-azure-ad-connect | 2026-09-10 |
| E2 | What is Microsoft Entra Cloud Sync · https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/what-is-cloud-sync | 2026-10-21 |
| E3 | Connect Sync vs Cloud Sync decision guide · https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/connect-to-cloud-sync-decision-guide | 2026-10-21 |
| E4 | Connect Sync scheduler · https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-sync-feature-scheduler | 2025-04-09 |
| E5 | Staging server · https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-sync-staging-server | 2026-11-18 |
| E6 | Password hash synchronization · https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization | 2025-04-09 |
| E7 | Pass-through authentication · https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-pta | 2025-04-09 |
| E8 | PTA quick start · https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-pta-quick-start | 2025-09-09 |
| E9 | Choose the right authentication method · https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/choose-ad-authn | 2025-04-09 |
| E10 | Migrate from federation to cloud authentication · https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/migrate-from-federation-to-cloud-authentication | 2025-04-09 |
| E11 | AD FS overview · https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/ad-fs-overview | 2024-02-13 |
| E12 | Stages of migrating apps from AD FS · https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/migrate-adfs-apps-stages | 2025-04-29 |
| E13 | Seamless single sign-on · https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-sso | 2025-04-09 |
| E14 | Primary Refresh Token · https://learn.microsoft.com/en-us/entra/identity/devices/concept-primary-refresh-token | 2025-06-27 |

### E.1 Connect Sync frente a Cloud Sync

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| E1 | **Azure AD Connect V1** se retiró el **31-8-2022**; hay que usar **Microsoft Entra Connect** V2 | — |
| E4 | Connect Sync: ciclo de sincronización por defecto cada **30 minutos** (`CustomizedSyncCycleInterval` para cambiarlo; no más frecuente que `AllowedSyncCycleInterval`); debe haber al menos un ciclo cada **7 días**; historial de ejecuciones **7 días** | «By default every 30 minutes» |
| E5 | **Modo provisional** (*staging mode*): el servidor importa y sincroniza pero **no exporta**, ni sincroniza contraseñas ni hace writeback; sirve para previsualizar cambios y como reserva lista para tomar el relevo; tiene su propia base SQL (puede estar en otro CPD) | «staging mode» |
| E2 | **Microsoft Entra Cloud Sync**: sincronización gestionada desde la nube de usuarios, grupos y contactos (y equipos para unión híbrida); usa el **Microsoft Entra provisioning agent** (ligero, solo conexiones salientes, actualización automática) y el servicio de aprovisionamiento, que sincroniza **cada dos minutos** y usa **SCIM**. Admite **varios agentes activos** y **bosques desconectados** | «every two minutes» |
| E3 | Diferencias (tabla de la guía): solo Cloud Sync — bosques desconectados, varias instancias activas, aprovisionamiento de grupos a AD, aprovisionamiento a demanda, configuración en la nube. Solo Connect Sync — configuración de **PTA** y de **AD FS**, reglas de sincronización avanzadas, referencias entre bosques, fusión de atributos de varios dominios, writeback de dispositivos. Límites de Cloud Sync: **150.000 objetos por dominio** y grupos de **50.000 miembros** (Connect Sync: «Unlimited» objetos por dominio y grupos de hasta **250.000** miembros). **Las dos** (releído el 2026-11-29 en https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/connect-to-cloud-sync-decision-guide): PHS («Full parity for password synchronization capabilities»), password writeback (SSPR, «supported in both platforms»), filtrado por OU («Both support organizational unit scoping»), Seamless SSO («Both platforms support seamless SSO»); filtrado por atributos: Cloud Sync «Limited» | «Password Hash Synchronization ✓ ✓», «OU-based Filtering ✓ ✓» |
| E2, E3 | Microsoft ofrece una herramienta guiada de migración de Connect Sync a Cloud Sync; si el escenario no está soportado, **seguir con Connect Sync** | — |

### E.2 Métodos de autenticación híbrida

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| E6 | **PHS** (sincronización de hash de contraseñas): se ejecuta **cada 2 minutos**, más a menudo que la sincronización de otros atributos. El agente pide el hash **MD4** (`unicodePwd`) por MS-DRSR, lo amplía, le añade una sal de **10 bytes** por usuario y lo pasa por **PBKDF2** con **1.000 iteraciones de HMAC-SHA256**; a Entra ID viaja **el hash del hash**, nunca el MD4 original, así que no sirve para un pass-the-hash local. El hash nunca se guarda en SQL | «every 2 minutes», «1,000 iterations» |
| E6 | Por defecto, la contraseña en la nube de un usuario con PHS queda en «Never Expire» (`DisablePasswordExpiration`) salvo que se active `CloudPasswordPolicyForPasswordSyncedUsersEnabled` | — |
| E7, E8 | **PTA** (autenticación de paso a través): **agentes** locales ligeros que validan la contraseña contra AD; solo conexiones **salientes** (puerto **443**; 8080 opcional para estado cada 10 min). En producción, **mínimo 3 agentes**; límite de **40** por inquilino; tratar sus servidores como sistemas **Tier 0** y endurecerlos como un DC | «a minimum of 3 Authentication Agents», «40» |
| E9 | **Federación** (p. ej. **AD FS**): Entra ID delega la autenticación en un sistema externo de confianza | — |
| E9 | **Recomendación: PHS** para la autenticación en la nube. ID Protection necesita PHS para el informe **«Users with leaked credentials»** sea cual sea el método, y PHS sirve de respaldo si se configuró antes del fallo. Si no se pueden unir los equipos a Entra, **Seamless SSO con PHS** | «We recommend using PHS for cloud authentication.» |
| E9 | Notas del árbol de decisión (el árbol es una imagen; solo se leyeron sus cinco notas): (1) Entra puede validar sin componentes locales; (2) Entra puede delegar en un proveedor de confianza como AD FS; (3) aplicar en cada inicio de sesión directivas de AD a nivel de usuario (cuenta caducada, deshabilitada, contraseña caducada, bloqueada, horario) exige componentes locales; (4) funciones de inicio de sesión no nativas de Entra; (5) ID Protection necesita PHS. Asociar (1) con PHS, (2) con federación y (3) con PTA/federación es **deducción** | Paráfrasis de los cinco puntos |
| E11 | **AD FS**: «Instead of upgrading to the latest version of AD FS, Microsoft highly recommends migrating to Microsoft Entra ID» | Sin fecha de retirada en lo leído |
| E10, E12 | Guías de migración de federación a **PHS o PTA** con **staged rollout** (pilotaje por grupos) y de aplicaciones de AD FS a Entra ID | — |
| E13 | **Seamless SSO** (Microsoft Entra seamless single sign-on): inicia sesión automáticamente en equipos **unidos a dominio** dentro de la red corporativa; se combina con **PHS o PTA**, **no** con AD FS. Para **Windows 10 / Server 2016 o posterior** se recomienda **SSO mediante PRT**; Seamless SSO se recomienda para Windows 7 y 8.1 | Sin anuncio de retirada en la página |
| E14 | **PRT** (*Primary Refresh Token*): artefacto para SSO en Windows, iOS/macOS, Android y Linux, emitido a los agentes de tokens de Microsoft; claves ligadas al **TPM** si existe. Válido **90 días** y se renueva cada **4 horas** mientras se usa el dispositivo (CloudAP en Windows) | «valid for 90 days», «every 4 hours» |

---

## F. MFA y métodos de autenticación

### Páginas leídas

| Id | Página (URL) | `ms.date` |
|---|---|---|
| F1 | Authentication methods · https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-methods | 2026-10-08 |
| F2 | Phone (voice/SMS) options · https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-phone-options | 2025-10-26 |
| F3 | Number matching · https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-mfa-number-match | 2025-11-06 |
| F4 | OATH tokens · https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-oath-tokens | 2025-03-04 |
| F5 | Security defaults · https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults | 2025-07-21 |
| F6 | Mandatory MFA for Azure · https://learn.microsoft.com/en-us/entra/identity/authentication/concept-mandatory-multifactor-authentication | 2026-04-03 |
| F7 | Authentication strengths · https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-strengths | 2025-03-04 |
| F8 | Manage authentication methods (legacy MFA/SSPR policies) · https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-methods-manage | 2026-11-10 |
| F9 | Migrate to the Authentication methods policy · https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-authentication-methods-manage | 2026-01-15 |
| D18 | Licensing (tabla de autenticación) | 2026-10-07 |

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| F1 | Métodos y uso (primario / secundario / SSPR): Password (solo primario), **Microsoft Authenticator** (notificaciones push: MFA y SSPR; sin contraseña: primario), **Passkey (FIDO2)**, passkey en Authenticator, **synced passkey**, **Windows Hello for Business**, **Certificate-based authentication**, **Platform Credential for macOS**, **Software OATH tokens**, **Hardware OATH tokens (preview)**, **SMS sign-in**, **Voice call**, **Temporary Access Pass (TAP)**, Email OTP (solo SSPR), QR code, External MFA | Nombres literales de la tabla |
| F1 | Microsoft **recomienda** métodos **resistentes a phishing**: Windows Hello for Business, passkeys (FIDO2) y llaves FIDO2, o CBA. Lista resistente a phishing en Entra: **Windows Hello for Business, Platform Credential for macOS, Synced passkeys (FIDO2), FIDO2 security keys, Passkeys in Microsoft Authenticator, CBA**. SMS, OTP por correo y apps de autenticación son vulnerables a phishing remoto | — |
| F3 | La **coincidencia de número** (*number matching*) está activada para **todas** las notificaciones push de Authenticator (no en relojes) | «Number matching is enabled for all Authenticator push notifications.» |
| F4 | **OATH TOTP** por software o hardware; Entra ID **no admite OATH HOTP**. Tokens TOTP **SHA-1 y SHA-256** con códigos cada **30 o 60 segundos** | — |
| F2 | Microsoft **recomienda abandonar SMS y llamadas de voz** como MFA y usar métodos modernos como Authenticator. Los mensajes pueden llegar por SMS, **RCS** o **WhatsApp** | «move away from using text messages or voice calls» |
| F8 | Desde el **30-9-2025** los métodos **no pueden gestionarse** en las directivas heredadas de MFA y SSPR: todo pasa a la **Authentication methods policy** (anunciado en marzo de 2023) | — |
| F5 | **Valores predeterminados de seguridad** (*security defaults*): registrar MFA para todos, MFA para administradores, MFA cuando haga falta, **bloquear autenticación heredada**, **bloquear el flujo de código de dispositivo**, proteger actividades privilegiadas (p. ej. Azure portal). Para el nivel **gratuito**; quien tenga P1/P2 debería usar acceso condicional. Activados en inquilinos creados **desde el 22-10-2019**; 24 h de gracia antes de aplicarse; desde el **29-7-2024** se eliminó el periodo de **14 días** para registrar MFA. Requiere al menos **Conditional Access Administrator** para configurarlos. Microsoft avisa de su **activación automática** a inquilinos sin directivas de acceso condicional, sin licencias premium y sin clientes heredados activos | «October 22, 2019», «July 29, 2024» |
| F6 | **MFA obligatoria de Azure**. **Fase 1** (desde **octubre de 2024**): MFA para iniciar sesión en **Azure portal**, **Microsoft Entra admin center** y **Microsoft Intune admin center** para cualquier operación CRUD; desde **febrero de 2025**, **Microsoft 365 admin center**. **Fase 2** (desde el **1-10-2025**, gradual): **Azure CLI**, **Azure PowerShell**, app móvil de Azure, herramientas IaC, **REST API** del plano de control y Azure SDK, para operaciones de crear, actualizar o borrar (las lecturas no) | «October 1, 2025» |
| F6 | Las cuentas de **emergencia** también deben usar MFA (recomienda passkey FIDO2 o CBA). Las identidades de carga de trabajo (identidades administradas, entidades de servicio) no están afectadas | — |
| F7 | **Intensidades de autenticación** (*authentication strengths*): control de acceso condicional «Require authentication strength» (requiere **P1**). Tres integradas: **Multifactor authentication strength**, **Passwordless MFA strength**, **Phishing-resistant MFA strength**; y personalizadas | Literal |
| F7 | Phishing-resistant MFA strength = **FIDO2 security key**, **Windows Hello for Business or platform credential**, **CBA (multifactor)**. Passwordless añade Authenticator (phone sign-in). MFA strength añade TAP, contraseña + algo que se tiene (SMS, voz, push, OATH), federada multifactor. **SMS sign-in, contraseña y QR solos no cumplen ninguna** | — |
| D18 | Entra ID Free con security defaults solo permite **Microsoft Authenticator** para la MFA; acceso condicional: **P1**; acceso condicional basado en riesgo: **P2** | — |

---

## G. Acceso condicional

### Páginas leídas

| Id | Página (URL) | `ms.date` |
|---|---|---|
| G1 | What is Conditional Access · https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview | 2026-04-27 |
| G2 | Build Conditional Access policies · https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-policies | 2026-03-24 |
| G3 | Conditions · https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-conditions | 2026-06-02 |
| G4 | Grant controls · https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-grant | 2026-10-06 |
| G5 | Session controls · https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-session | 2026-11-04 |
| G6 | Network / named locations · https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-assignment-network | 2026-04-01 |
| G7 | Report-only mode · https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-report-only | 2026-06-01 |
| G8 | What If tool · https://learn.microsoft.com/en-us/entra/identity/conditional-access/what-if-tool | 2026-03-24 |
| G9 | Block legacy authentication · https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-block-legacy-authentication | 2026-03-24 |
| G10 | Conditional Access templates · https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-policy-common | 2026-03-24 |
| G11 | Session lifetime / sign-in frequency · https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-session-lifetime | 2026-11-01 |
| G12 | Continuous access evaluation · https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-continuous-access-evaluation | 2026-04-08 |
| G13 | Plan a Conditional Access deployment · https://learn.microsoft.com/en-us/entra/identity/conditional-access/plan-conditional-access | 2026-06-01 |
| G14 | ID Protection risk policies · https://learn.microsoft.com/en-us/entra/id-protection/concept-identity-protection-policies | 2026-11-03 |

| Fuente | Qué fija | Cifras y términos literales |
|---|---|---|
| G1 | El acceso condicional es el **motor de directivas Zero Trust** de Microsoft: reúne **señales**, toma **decisiones** y **aplica** directivas. En su forma más simple, sentencias **if-then** («si un usuario quiere acceder a X, entonces debe hacer Y»). Se aplica **después** de la autenticación de primer factor; no es la primera defensa contra DoS | «if-then statements» |
| G1 | Señales: **usuario, grupo o agente**; **ubicación IP**; **dispositivo**; **aplicación**; **riesgo** en tiempo real y calculado (ID Protection); Defender for Cloud Apps. Decisiones: **Block access** (la más restrictiva) y **Grant access** (con requisitos) | — |
| G1 | Licencia: **Microsoft Entra ID P1** (o Microsoft 365 Business Premium). Directivas de **riesgo de inicio de sesión y de usuario**: **ID Protection, función de P2**. Si caduca la licencia, las directivas no se borran ni deshabilitan, pero no se pueden editar | — |
| G2 | Una directiva = **asignaciones** + **controles de acceso**. Si aplican varias, **hay que cumplirlas todas** (p. ej. MFA y dispositivo conforme); las asignaciones se combinan con **AND**. Evaluación en dos fases: **recoger datos de sesión** y **aplicar** | «all applicable policies must be satisfied» |
| G2 | Usuarios recién añadidos a un grupo o rol no quedan sujetos hasta obtener un **token nuevo** | — |
| G2, G3 | Asignaciones y condiciones: usuarios y grupos, **recursos de destino**, **red** (ubicaciones), **riesgo de usuario**, **riesgo de inicio de sesión**, riesgo interno, **plataformas de dispositivo**, **aplicaciones cliente** (Browser; Mobile apps and desktop clients; heredadas: **Exchange ActiveSync clients** y **Other clients**), **filtro para dispositivos**, flujos de autenticación. «Device state» está **en desuso** | Literal de los encabezados |
| G6 | **Ubicaciones con nombre** (*named locations*): rangos IPv4/IPv6 o países/regiones (por IP o GPS de Authenticator); por defecto una directiva aplica a **todas** las ubicaciones («Any location»); puede excluir «All trusted networks and locations» | — |
| G4 | Controles de concesión: **Block access**; o conceder exigiendo **Require multifactor authentication**, **Require authentication strength**, **Require device to be marked as compliant** (Intune), **Require Microsoft Entra hybrid joined device**, **Require approved client app**, **Require app protection policy**, **Require password change**, **Require risk remediation**, **Terms of use**; con «Require all the selected controls» o «Require one of the selected controls» | Literal |
| G4 | **Require password change**: para riesgo de usuario; la directiva debe aplicarse a **All resources** y no se combina con otros controles | — |
| G4 | **«Require approved client app» se retira** a principios de **marzo de 2026** (anunciado en página de 2026-10-06): pasar a **Require app protection policy** | — |
| G2, G5 | Controles de sesión: restricciones aplicadas por la app (Exchange/SharePoint Online), **Conditional Access App Control** (Defender for Cloud Apps), **Sign-in frequency**, **Persistent browser session** | Literal |
| G11 | Frecuencia de inicio de sesión por defecto en Entra ID: **ventana deslizante de 90 días** | «a rolling window of 90 days» |
| G7 | **Modo solo informe** (*report-only*): las directivas se evalúan pero **no se aplican**; sirve para medir el impacto (no admite «User Actions») | — |
| G8 | Herramienta **What If** (y su API): simula un inicio de sesión y muestra qué directivas aplicarían a un usuario, identidad de agente o entidad de servicio | «What If» |
| G9 | Microsoft recomienda **bloquear la autenticación heredada** (no admite MFA): más del **97 %** de los ataques de relleno de credenciales y más del **99 %** de los de *password spray* la usan. Sin licencia de acceso condicional: usar **security defaults** | «97 percent», «99 percent» |
| G10 | **Plantillas** por categorías; «Secure foundation» (base para todos): MFA para administradores, proteger el registro de información de seguridad, **bloquear autenticación heredada**, MFA para portales de administración, MFA para todos, MFA para gestión de Azure, dispositivo conforme o híbrido o MFA | — |
| G14 | Directivas basadas en riesgo (**P2**): p. ej. MFA con riesgo de inicio de sesión **medio o alto**; con riesgo de usuario, **cambio de contraseña seguro**; la remediación cierra el riesgo | — |
| G12 | **CAE** (*continuous access evaluation*): los tokens de acceso duran por defecto **una hora**; con CAE los servicios (Exchange Online, SharePoint Online, Teams) reciben **eventos críticos** casi en tiempo real: cuenta **borrada o deshabilitada**, **contraseña cambiada o restablecida**, **revocación** de tokens por un administrador, **riesgo de usuario alto**; y cambios de **ubicación de red**. En sesiones CAE los tokens pueden durar hasta **28 horas**. La evaluación de eventos críticos no depende del acceso condicional | «one hour», «up to 28 hours» |
| G13 | **Block access** es potente: probar antes con solo informe; excluir cuentas de emergencia | — |
| — | «Si una directiva bloquea, gana el bloqueo» | **Deducción** de G2 («hay que cumplir todas») + G1 («Block access is the most restrictive»); no hay frase literal |

---

## Cifras clave

| # | Valor | Dato | URL |
|---|---|---|---|
| 1 | **5** | Roles FSMO | https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/fsmo-roles |
| 2 | **1 por bosque / 1 por dominio** | Maestro de esquema / maestro RID (literal) | https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/fsmo-roles |
| 3 | **500** | RID por bloque que pide un DC | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/managing-rid-issuance |
| 4 | **15.000** | Máximo de `RID Block Size` | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/managing-rid-issuance |
| 5 | **2^30 (1.073.741.823)** | Espacio global de RID por defecto | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/managing-rid-issuance |
| 6 | **TCP 3268 / 3269** | Global Catalog | https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/service-overview-and-network-port-requirements |
| 7 | **389 / 636** | LDAP / LDAP SSL | ídem |
| 8 | **88 / 464** | Kerberos / cambio de contraseña Kerberos | ídem |
| 9 | **49152-65535** | RPC dinámico | ídem |
| 10 | **2025, 2016, 2012 R2** | Niveles funcionales soportados | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/active-directory-functional-levels |
| 11 | **180 días** | Tombstone lifetime por defecto | https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/information-lingering-objects |
| 12 | **20** | Caracteres máximos de `sAMAccountName` | https://learn.microsoft.com/en-us/windows/win32/adschema/a-samaccountname |
| 13 | **-512 / -519 / -525** | RID de Domain Admins / Enterprise Admins / Protected Users | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups |
| 14 | **L → S → D → OU** | Orden de aplicación de GPO | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing |
| 15 | **90 min + 0-30 min** | Actualización de GPO en clientes | ídem |
| 16 | **5 min** | Actualización de GPO en DC | ídem |
| 17 | **60 min** | Límite del procesamiento de GPO | ídem |
| 18 | **7** | Longitud mínima de contraseña (Default Domain Policy) | https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/minimum-password-length |
| 19 | **24** | Historial de contraseñas | https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/enforce-password-history |
| 20 | **42 días** | Vigencia máxima de contraseña | https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-password-age |
| 21 | **1 día** | Vigencia mínima de contraseña | https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/minimum-password-age |
| 22 | **0** | Umbral de bloqueo de cuenta (sin bloqueo) | https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-threshold |
| 23 | **Not defined** | Duración del bloqueo y restablecer contador | https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-duration |
| 24 | **10 / 15** | Recomendación de las líneas base (no defecto): umbral 10, restablecer contador 15 min | https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-threshold · https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/reset-account-lockout-counter-after |
| 25 | **10 h** | Vida máxima del ticket de usuario | https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-lifetime-for-user-ticket |
| 26 | **7 días** | Renovación máxima del ticket de usuario | https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-lifetime-for-user-ticket-renewal |
| 27 | **600 min** | Vida máxima del ticket de servicio | https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-lifetime-for-service-ticket |
| 28 | **5 min** | Tolerancia de reloj Kerberos | https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-tolerance-for-computer-clock-synchronization |
| 29 | **4 h (240 min)** | TGT de miembros de Protected Users | https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/protected-users-security-group |
| 30 | **2 veces, 10 h** | Restablecer krbtgt (recuperación de bosque) | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-reset-the-krbtgt-password |
| 31 | **2886-2889** | Eventos de firma LDAP | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing |
| 32 | **3039-3041, 3074, 3075** | Eventos de enlace de canal LDAP | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-channel-binding |
| 33 | **1.3.6.1.5.5.7.3.1** | EKU Server Authentication del certificado LDAPS | https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/enable-ldap-over-ssl-3rd-certification-authority |
| 34 | **30 días / 14 caracteres** | Windows LAPS: `PasswordAgeDays` / `PasswordLength` por defecto | https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-management-policy-settings |
| 35 | **menos de 5** | Global Administrators recomendados | https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/best-practices |
| 36 | **menos de 10** | Asignaciones de roles privilegiados | ídem |
| 37 | **2 (o más)** | Cuentas de acceso de emergencia | https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access |
| 38 | **1-24 h** | Duración máxima de activación en PIM | https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings |
| 39 | **15.000** | Grupos dinámicos por inquilino | https://learn.microsoft.com/en-us/entra/identity/users/groups-dynamic-membership |
| 40 | **30 min** | Ciclo de Entra Connect Sync | https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-sync-feature-scheduler |
| 41 | **2 min** | Ciclo de PHS y del servicio de Cloud Sync | https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization · https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/what-is-cloud-sync |
| 42 | **1.000** | Iteraciones HMAC-SHA256 (PBKDF2) en PHS | https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization |
| 43 | **3 / 40** | Agentes PTA mínimos recomendados / máximo por inquilino | https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-pta-quick-start |
| 44 | **150.000 / 50.000** | Cloud Sync: objetos por dominio / miembros por grupo | https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/connect-to-cloud-sync-decision-guide |
| 45 | **90 días / 4 h** | Validez del PRT / renovación | https://learn.microsoft.com/en-us/entra/identity/devices/concept-primary-refresh-token |
| 46 | **30 o 60 s** | Periodo de los códigos OATH TOTP | https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-oath-tokens |
| 47 | **10 intentos / 1 min** | Bloqueo inteligente de Entra (Azure público) | https://learn.microsoft.com/en-us/entra/identity/authentication/howto-password-smart-lockout |
| 48 | **8-256** | Longitud de contraseña en Entra ID | https://learn.microsoft.com/en-us/entra/identity/authentication/concept-password-ban-bad-combined-policy |
| 49 | **90 días** | Frecuencia de inicio de sesión por defecto (ventana deslizante) | https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-session-lifetime |
| 50 | **1 h / 28 h** | Token de acceso por defecto / máximo con CAE | https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-continuous-access-evaluation |
| 51 | **P1 / P2** | Acceso condicional / acceso condicional por riesgo y PIM | https://learn.microsoft.com/en-us/entra/fundamentals/licensing |
| 52 | **97 % / 99 %** | Relleno de credenciales / *password spray* con autenticación heredada | https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-block-legacy-authentication |

---

## Cambios recientes

| Fecha (según la página) | Cambio | Fuente |
|---|---|---|
| — (D1, 2025-05-07) | **Azure AD → Microsoft Entra ID**; Azure AD Connect → **Microsoft Entra Connect / Connect Sync**; nombre actual **Microsoft Entra Cloud Sync** (E2; el nombre antiguo no se leyó); Azure AD Domain Services → **Microsoft Entra Domain Services**; Premium P1/P2 → **Microsoft Entra ID P1/P2**; Identity Protection → **Microsoft Entra ID Protection**; PIM → **Microsoft Entra Privileged Identity Management** | https://learn.microsoft.com/en-us/entra/fundamentals/new-name |
| 31-8-2022 | **Azure AD Connect V1 retirado** | https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/whatis-azure-ad-connect |
| 8-11-2022 | Kerberos usa **AES-SHA1** por defecto en cuentas sin tipo explícito (CVE-2022-37966) | https://learn.microsoft.com/en-us/windows-server/security/kerberos/detect-remediate-rc4-kerberos |
| Marzo de 2023 | Auditoría de **enlace de canal LDAP** activada por defecto en DC 2019/2022 | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-channel-binding |
| 11-4-2023 | Llega **Windows LAPS** nativo; la **LAPS heredada** queda en desuso desde **Windows 11 23H2** (instalador bloqueado) | https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview |
| 30-3-2024 (anunciado) | Azure AD PowerShell «planned for deprecation» | https://learn.microsoft.com/en-us/entra/fundamentals/new-name |
| Junio de 2024 / nov. 2024 | **NTLM (todas las versiones) en desuso**; **NTLMv1 retirado** en **Windows 11 24H2** y **Windows Server 2025** | https://learn.microsoft.com/en-us/windows/whats-new/deprecated-features · https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server |
| 29-7-2024 | Security defaults: eliminado el plazo de **14 días** para registrar MFA | https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults |
| Oct. 2024 / feb. 2025 / 1-10-2025 | **MFA obligatoria de Azure**: fase 1 (portales Azure, Entra, Intune; luego Microsoft 365 admin center) y fase 2 (CLI, PowerShell, IaC, REST API) | https://learn.microsoft.com/en-us/entra/identity/authentication/concept-mandatory-multifactor-authentication |
| Windows Server 2025 | Nuevo **nivel funcional 2025** (32k páginas); **firma LDAP exigida** por defecto en despliegues nuevos; CBT «When supported»; **dMSA**; KDC sin TGT **RC4**; se ignora `SupportedEncryptionTypes` en registro; LDAP con **TLS 1.3** | https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-windows-server-2025 · https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing |
| 30-9-2025 | Fin de la gestión de métodos en las **directivas heredadas de MFA y SSPR** (todo en la Authentication methods policy) | https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-methods-manage |
| 14-10-2025 | Fin de soporte de Windows 10 (LAPS solo con ESU) | https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview |
| Anunciado (página 2026-02-06): «finales del T2 2026» | **RC4** deja de ser el tipo supuesto por defecto en los DC (CVE-2026-20833, KB 5073381). No se comprobó si ya ocurrió | https://learn.microsoft.com/en-us/windows-server/security/kerberos/detect-remediate-rc4-kerberos |
| Anunciado (página 2026-10-06): «principios de marzo de 2026» | Retirada del control **Require approved client app** → Require app protection policy | https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-grant |
| Anunciado (blog 29-1-2026, act. 22-10-2026) | NTLM: fase 1 (auditoría, ya disponible), fase 2 (**IAKerb**, **Local KDC**, 2.º semestre de 2026), fase 3 (**NTLM de red deshabilitado por defecto** en la próxima versión principal de Windows Server; sin fecha) | https://techcommunity.microsoft.com/blog/windows-itpro-blog/advancing-windows-security-disabling-ntlm-by-default/4489526 |
| Sin fecha de retirada | **AD FS**: Microsoft «highly recommends» migrar a Entra ID en vez de actualizar AD FS | https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/ad-fs-overview |
| Sin anuncio de retirada (página 2025-04-09) | **Seamless SSO** sigue documentado; para Windows 10+/Server 2016+ se recomienda **SSO por PRT** | https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-sso |
| — | **SMS y voz**: Microsoft recomienda abandonarlos para MFA (sin fecha de retirada en lo leído) | https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-phone-options |
| — | Réplica **SMTP** de AD sin soporte en versiones futuras; «Device state» de acceso condicional en desuso | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/replication/active-directory-replication-concepts · https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-conditions |

---

## Discrepancias y trampas

1. **Modelo de niveles (Tier 0/1/2).** Microsoft ya no lo presenta como modelo vigente: el **modelo de acceso empresarial** «builds on» el modelo de niveles de AD y redistribuye los niveles en planos (C1). En el curso: «el modelo de niveles es el antecedente; Microsoft hoy habla de planos de control, gestión y datos».
2. **Bloqueo de cuenta.** El **defecto** de la Default Domain Policy es **0 = sin bloqueo**, y duración y contador están **«Not defined»**. Los 10 intentos y 15 minutos son una **recomendación de las líneas base**, y los 30 minutos del ejemplo de PowerShell de FGPP son un **ejemplo**. No confundir.
3. **FSMO por dominio o por bosque.** Literal solo para el esquema («one per forest») y el RID («one per domain»). Que el **maestro de nombres de dominio** sea de bosque y el **de infraestructura** y el **emulador de PDC** sean de dominio se **deduce** del texto (contexto de bosque `CN=Partitions`; «of a domain»/«in that domain»), no está escrito como regla.
4. **Puertos 3268/3269.** La tabla de Microsoft dice «Global Catalog» para ambos; **no** dice cuál es SSL.
5. **«Bloquear gana».** No es frase de Microsoft: lo que dice es que **hay que cumplir todas** las directivas que aplican; como Block access es la decisión más restrictiva, el bloqueo prevalece (deducción).
6. **Cuentas de emergencia: «dos» o «dos o más».** D9 dice **two**; D11 dice **two or more** / **at least two**.
7. **krbtgt dos veces.** La fuente es la guía de **recuperación del bosque** (historial de 2, espera de 10 h). No presentarlo como «mitigación de golden ticket de Microsoft» (no leído).
8. **FGPP y nivel funcional.** La página actual (A28) exige **Windows Server 2012 o superior**. No se buscó otra página de Microsoft que dé un nivel distinto: enseñar el de A28.
9. **Caducidad de contraseña en Entra ID.** D19 (2025-03-04) da **90 días** y «never expire = false» como defecto; pero con **PHS** el usuario sincronizado queda en «Never Expire» por defecto (E6). No mezclar los dos casos.
10. **Fichas archivadas.** Los valores por defecto de contraseña, bloqueo y Kerberos proceden de páginas **previous-versions** (2017-2023). Son los publicados por Microsoft, pero rotular «documentación archivada».
11. **Anuncios ya vencidos.** RC4 (T2 2026), approved client app (marzo de 2026) y NTLM fase 2 (2.º semestre de 2026) están en futuro en páginas cuya fecha prevista ya pasó; no afirmar que se cumplieron.
12. **NTLM «retirado» frente a «en desuso».** Retirado = **NTLMv1** (Windows 11 24H2 / Server 2025). NTLMv2 y LANMAN = **en desuso**, siguen funcionando. «Deshabilitado por defecto» = fase 3, **futura**.
13. **«LSDOU» y «AGDLP».** Términos clásicos que **no aparecen** en las páginas de Learn leídas: si se usan, rotularlos como regla mnemotécnica del curso, no de Microsoft.

## Lista de `⚠ sin fuente`

- Definición de **árbol** de dominios (espacio de nombres contiguo).
- Coste (100) e intervalo (180 min) por defecto de los **enlaces de sitio**; retardo de notificación intrasitio; periodicidad del KCC.
- Asignación explícita **3268 = GC LDAP / 3269 = GC SSL**.
- Atributo `objectSid` por su nombre.
- Estrategia **AGDLP / AGUDLP**.
- Siglas **PSO** y regla de **Precedence** más baja gana.
- Intervalo por defecto de contraseña de **gMSA** (30 días).
- Mecánica de la **delegación sin restricciones**.
- **Golden ticket** y su mitigación; contraseñas largas en cuentas de servicio como recomendación de Microsoft.
- Duración por defecto de activación en **PIM** (8 h) y caducidad por defecto de asignaciones.
- Intervalo fijo del ciclo de **aprovisionamiento SCIM** (40 min).
- Frase literal «Entra ID no tiene OU, GPO, LDAP ni Kerberos» (solo deducción de D6 y D8).
- Fecha de retirada de **AD FS**, de **Seamless SSO** o de **SMS/voz** como MFA: no hay ninguna en lo leído.
