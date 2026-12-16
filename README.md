# ◆ Alertópolis — Preparación GCTI · Security+

*Antes IntelForge Academy. Las claves de guardado del navegador (`intelforge-v1`, `intelforge-sync`) conservan el nombre antiguo a propósito, para no perder el progreso.*

Curso web interactivo y gamificado con **dos itinerarios** de certificación y un tercer itinerario de
redes y normativa para la administración pública, que comparten el mismo motor (XP, rachas, flashcards SM-2, bosses, simulacros):

| Track | Certificación | Estado |
|---|---|---|
| **CTI · GCTI** | GIAC GCTI (asociada a SANS FOR578: Cyber Threat Intelligence) | Cinco dominios, prueba de nivel y ampliaciones prácticas |
| **Security+** | CompTIA Security+ (SY0-701) | Cinco dominios, preparación guiada, laboratorios y simulacros |
| **Redes y ENS** | Temarios TIC de la administración pública (sin certificación asociada) | Seis bloques: redes de comunicaciones, infraestructuras, servicios de red, balanceo y alta disponibilidad, identidad corporativa, y ENS y normativa — laboratorios, flashcards, glosario con el catalán donde está confirmado, supuestos prácticos y simulacro con penalización (cada fallo resta un tercio) |

**▶ En vivo: https://llopez-s.github.io/ticourse/** — se despliega solo en cada
push a `main` (GitHub Actions: tests → build → Pages).

**Identidad visual.** La misma que la del canal de YouTube `@Alertopolis`, *ciberseguridad en español, con
chispa*: el rombo cian con la baliza rosa (favicon), el logotipo ALERT·ÓPOLIS de la barra lateral y la ciudad
nocturna del Panel, donde cada ventana es un evento (gris = rutina, cian = dato, ámbar = aviso) y la baliza de
la torre es la alerta que importa. `public/apple-touch-icon.png` y `public/og-image.png` (la vista previa al
compartir el enlace) son el avatar y un recorte del banner del canal.

Cambia de track con el selector de la barra lateral. El progreso de lecciones,
quizzes, labs, bosses y cartas es independiente por track; XP, nivel, racha y
misiones diarias son un único perfil compartido.

> **Material no oficial e independiente.** Todo el contenido es original, escrito
> desde cero y mapeado a los temas *públicos* de cada temario. No reproduce
> material de SANS, GIAC ni CompTIA, y no está afiliado a ninguna de ellas.
> FOR578 y GCTI son marcas de sus respectivos propietarios; CompTIA y Security+
> son marcas de CompTIA, Inc.

## 🚀 Arrancar

```bash
npm install
npm run dev      # → http://localhost:5173
```

Producción: `npm run build` (salida estática en `dist/`). Se publica en **GitHub
Pages** desde `.github/workflows/deploy.yml`: cada push a `main` ejecuta los
tests, construye y despliega. Ejecuta `npm run check` antes de hacer commit si
quieres pasar los mismos tests y generar el build en local. El flujo de Pages
solo descarga los archivos que necesitan los tests y el build. Si añades una
dependencia de otra ruta del repositorio, inclúyela en `sparse-checkout`.

El HashRouter evita reglas de reescritura en el
servidor. El build asume la ruta `/ticourse/`; para servir desde la raíz de un
dominio, usa `BASE_PATH=/ npm run build`.

Tu progreso se guarda **en el navegador** (`localStorage`): sin cuentas y sin
registro. Puedes resetearlo desde *Perfil → Zona de peligro*.

### 🔄 Sincronizar entre dispositivos (opcional)

Por defecto **no sale nada de tu navegador**. Si quieres seguir estudiando en
otro dispositivo, en *Perfil → Sincronización* escribe un código privado; con el
mismo código en el otro dispositivo, ambos combinan su progreso.

- El código **no se envía nunca**: tu navegador calcula un hash SHA-256 y solo
  manda ese hash. El servidor no ve el código y guarda únicamente tu progreso de
  estudio (lecciones, puntuaciones, XP, racha, flashcards). Sin nombre, sin
  correo.
- **Trátalo como una contraseña**: quien lo conozca puede leer y sobrescribir ese
  progreso. Usa el botón *Generar* en lugar de inventarte uno corto.
- La combinación **nunca resta**: las lecciones y labs completados se unen, y las
  mejores puntuaciones, el XP y la racha se quedan con el valor más alto, así que
  sincronizar en cualquier orden no puede perder lo que ya habías ganado.
- El almacenamiento es **eventualmente consistente**: al conectar por primera vez
  en un dispositivo nuevo, dale unos segundos y pulsa *Sincronizar ahora* otra
  vez si aún no ves tu progreso.

## 📚 Qué incluye

Las lecciones están en español. GCTI y Security+ usan la terminología del examen en inglés, también en quizzes y flashcards. Redes y ENS presenta preguntas y tarjetas en español.

<!-- course-statistics:start -->

| | CTI · GCTI | Security+ (SY0-701) | Security+ (SY0-801) · ampliación | Redes y ENS |
|---|---:|---:|---:|---:|
| Lecciones | 28 | 42 | 7 | 33 |
| Preguntas de quiz | 251 | 308 | 56 | 264 |
| Checkpoints obligatorios | 103 | 135 | 0 | 175 |
| Checkpoints opcionales | 15 | 37 | 36 | 0 |
| Laboratorios | 12 | 15 | 0 | 17 |
| Flashcards | 133 | 226 | 73 | 206 |
| Entradas de glosario | 248 | 696 | 102 | 501 |
| Jefes | 5 | 5 | 0 | 6 |
| Preguntas de nivel | 60 | 60 | 0 | 0 |
| Supuestos prácticos | 0 | 0 | 0 | 11 |

<!-- course-statistics:end -->

Las cifras proceden del catálogo activo. Las preguntas de quiz corresponden a
las lecciones. Los bancos reservados para simulacros y los ejercicios de la
ruta de fundamentos tienen su propio alcance. El total SY0-701 incluye la
lección de preparación del examen. Regenera la tabla después de editar el
catálogo con `node scripts/course-statistics.mjs --write`.

- **Labs GCTI**: kill chain mapping, Diamond, Courses of Action, Pivot Hunt
  (grafo de infraestructura), YARA Forge, CMF, caza de sesgos, matriz ACH,
  calibración ICD 203, Report Forge.
- **Labs Security+**: matriz de controles, flujo de cambios, criptografía,
  actores de amenaza, triaje de vectores, mitigaciones, zonas de red, protección
  de datos, escalera de continuidad, caza en logs, respuesta a incidentes,
  triaje de vulnerabilidades, documentos de gobernanza, acuerdos con
  proveedores y cálculo de riesgo (SLE/ALE).
- **Examen de práctica**: cronometrado, sin feedback hasta el final, con
  muestreo por dominio (los pesos **oficiales** 12/22/18/28/20 en Security+),
  desglose de resultados por dominio e historial.
- **Prueba de nivel** (los dos tracks, opcional): un bloque de 12 preguntas
  propias por sección, nunca repetidas del temario. Supera el 80% y puedes convalidar
  la teoría de esa sección entera de un golpe — los labs y el boss siguen
  esperándote igual, nunca se dan por hechos. Es totalmente reversible: puedes
  anular una convalidación cuando quieras desde el perfil o desde la propia
  sección.

## Ampliaciones prácticas de identidad y CTI

Doce lecciones incorporan material nuevo: identidad, OAuth y sesiones (sp4m8),
infostealers y respuesta (sp2m6/sp4m10), evaluación de feeds (s3m1), pivoting
desde muestras (s3m2/s3m3), reporting e independencia de fuentes (s3m4/s4m2),
escritura y entrega de YARA (s3m5/s5m3), y métricas de infostealers en S4
(s4m4, conectada con s5m5). Incluyen casos resueltos, decisiones explicadas,
enlaces oficiales, objetivos y tiempos actualizados.

Los fundamentos de identidad y respuesta defensiva son base. Los detalles
Microsoft y las prácticas profesionales se identifican como **complementarios**:
sus checkpoints son opcionales y no se incorporan a simulacros, bosses ni pruebas
de nivel. Se conservan IDs, pesos, enlaces y progreso guardado.

**YARA Forge es una simulación por etiquetas.** La práctica de escritura libre
de s3m5 incorpora editor, descarga del borrador y un ZIP con corpus sintético
inerte, tres reglas de referencia y un verificador con YARA real. El navegador
no compila ni ejecuta las reglas. No se necesitan muestras maliciosas ni cuentas.

### Laboratorios: práctica guiada y retos

Los 27 labs incluyen objetivos, lecciones de apoyo, autoguardado local, exportación
del trabajo y un resumen que conserva el primer resultado y las correcciones.
Puedes reanudar al volver o empezar otro intento; se conservan hasta diez
intentos anteriores por laboratorio y caso. El editor YARA también conserva su
borrador en este dispositivo.

**Pivot Hunt, Report Forge y Log Hunt** añaden «Reto práctico · opcional», con dos
casos originales cada uno (20–30 minutos): investigación con presupuesto y citas,
informe escrito, y correlación de 32 registros con filtros y cronología editable.
Los checks corrigen datos verificables; el texto se revisa con una rúbrica de
autoevaluación y una solución comentada. «Entregado» no equivale a dominio
acreditado. Los retos no otorgan XP ni alteran el progreso de certificación.

**Borradores e historial solo se guardan en este navegador y dispositivo.** No
forman parte de la sincronización del perfil. Descarga el JSON del trabajo o la
entrega Markdown del reto para conservar una copia. Los casos son públicos y
sintéticos: sus variantes sirven para practicar, no como evaluación ciega.

Consulta la [guía de laboratorios](docs/laboratories.md).

Consulta el [mapa, las fuentes y el itinerario de 5 sesiones](docs/practical-curriculum.md)
y los [resultados de verificación](docs/reviews/2026-10-19-practical-curriculum.md).

## Novedades del SY0-801 (sección opcional de Security+)

CompTIA sitúa el lanzamiento del [SY0-801 (Security+ V8)](https://www.comptia.org/en-us/certifications/security/v8/)
el 17 de noviembre de 2026. La preparación principal de Alertópolis sigue el SY0-701. La sección **S7 · SY0-801** recorre el mapa
701 → 801, un bloque nuevo de IA (riesgos y ataques, e IA en las operaciones),
vectores e indicadores nuevos, código, repositorios y credenciales, arquitectura
y datos, y operaciones y gobierno.

Es **opcional y queda fuera de todo cálculo del 701**: no entra en el simulacro,
la prueba de nivel, los bosses, la campaña ni la preparación por dominio, y el
botón «Continuar» del panel nunca lleva a ella. Sus comprobaciones son opcionales
y no dan XP; leer una lección sí cuenta como lección. Sus quizzes dan XP como
cualquier otro y suben el dominio de la propia sección, pero sus preguntas nunca
entran en el simulacro del SY0-701. Consulta los [objetivos publicados por CompTIA (v2.0)](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/efe4d00ab0b7980a594b83edf67db802/CompTIA_Security__SY0-801_Exam_Objectives__2.0_.pdf).
Diseño y plan en
`docs/superpowers/specs/2026-10-20-sy0-801-novedades-design.md` y
`docs/superpowers/plans/2026-10-21-sy0-801-novedades.md`.

## Redes y ENS (tercera pista)

Pista para temarios de técnico/a TIC de la administración pública: redes, servicios de red,
infraestructuras, identidad corporativa y Esquema Nacional de Seguridad. **Material no oficial**: no está
afiliado a ninguna administración ni tribunal de selección y no sustituye a las bases de ninguna convocatoria.

- **Disponible:** bloque 1, *Redes de comunicaciones* (`op1`): modelos OSI y TCP/IP, direccionamiento IPv4 e
  IPv6 con cálculo de subredes, conmutación y VLAN 802.1Q, encaminamiento (estático, OSPF, BGP, VRRP) y
  arquitecturas WAN y WLAN. Dos labs: reparto VLSM y el recorrido de un paquete entre dos VLAN.
- **Disponible:** bloque 2, *Infraestructuras de comunicaciones* (`op2`, 2026-11-27): 5 lecciones (redes corporativas:
  diseño jerárquico, campus y CPD; VPN IPsec e IKEv2; acceso remoto y confianza cero; SD-WAN; conectividad entre centros:
  VPN MPLS de capa 3 y de capa 2, y la Red SARA), 40 preguntas, 28 checkpoints, 30 flashcards, 65 términos de glosario y
  tres labs (ordenar el arranque de IKEv2 con NAT-T, clasificar formas de unir sedes y decisiones de acceso remoto). Jefe:
  TÚNEL APAGADO / EL RESPALDO QUE NADIE PROBÓ. Dos supuestos: *Teletrabajar sin abrir la puerta* y *La excavadora y el
  túnel*. Fuentes: RFC (IKEv1 es histórico por la RFC 9395; la 9329 deja obsoleta la 8229; SD-WAN tiene la RFC 10090),
  NIST SP 800-207, 800-77r1 y 800-46r2, MEF 70.2 (hoy Mplify), la Red SARA en el PAe, el Real Decreto 4/2010 y su NTI.
- **Disponible:** bloque 3, *Servicios de red* (`op3`): DNS, DHCP, NTP, servicios de conectividad y monitorización de red (SNMP, syslog y NetFlow/IPFIX). Incluye tres labs (ordenar el intercambio DORA con relay, clasificar registros DNS y clasificar averías
  por servicio). Jefe: NOMBRE EQUIVOCADO / EL RELOJ QUE ADELANTA. Dos supuestos: *El edificio anexo de la sede* y
  *Un lunes sin hora ni nombres*. Las fuentes son RFC (rfc-editor.org, IANA); DHCPv6 es la RFC 9915, que deja obsoleta
  la 8415, el failover de DHCPv4 y WPAD son borradores caducados y los valores de Microsoft e ISC se rotulan como tales
  (dossier en `docs/superpowers/sources/`).
- **Disponible:** bloque 4, *Balanceo y alta disponibilidad* (`op4`, 2026-11-27): 5 lecciones (alta disponibilidad:
  conceptos y cálculo; balanceo en capa 4; balanceo en capa 7 y persistencia de sesión; comprobaciones de salud;
  descarga de TLS y publicación de aplicaciones), 40 preguntas, 27 checkpoints, 30 flashcards, 59 términos de glosario
  y tres labs (¿capa 4 o capa 7?, ordenar la caída y la vuelta de un servidor, persistencia y modo de TLS). Jefe: SESIÓN
  PERDIDA / EL NODO QUE MIENTE. Dos supuestos: *El registro, sin una sola caída* y *El último día de plazo*. Fuentes:
  RFC (TLS 1.3 es ya la RFC 9846, ECH la 9849 y VRRP la 9568) y documentación oficial de HAProxy, NGINX, AWS y
  Microsoft, rotulada como valor del fabricante, porque casi nada del balanceo está normalizado.
- **Disponible:** bloque 5, *Identidad corporativa* (`op5`, 2026-11-29): 5 lecciones (directorios y LDAP; Active
  Directory: bosque, OU, roles FSMO, grupos y GPO; Kerberos y la seguridad del dominio; identidad en la nube y
  federación: Entra ID, SAML, OAuth, OIDC y SCIM; MFA, modelos de control de acceso y acceso condicional), 40 preguntas,
  31 checkpoints, 32 flashcards, 82 términos de glosario y tres labs (ordenar un inicio de sesión Kerberos, clasificar
  requisitos por modelo de acceso y situaciones por protocolo de identidad). Jefe: LLAVE MAESTRA / LA CUENTA QUE NADIE
  DIO DE BAJA. Dos supuestos: *El correo se muda a la nube* y *La cuenta que bloquea a todos*. Fuentes: RFC de LDAPv3,
  Kerberos, OAuth (con la BCP 240, RFC 9700), JWT y SCIM; OASIS SAML 2.0; OpenID Connect; W3C WebAuthn nivel 3; NIST
  SP 800-63-4, SP 800-162 y NISTIR 7316; y Microsoft Learn para Active Directory y Entra ID, rotulado como valor del
  fabricante. En el escenario, la nube es siempre un supuesto: el Consorcio no tiene inquilino de Entra ID.
- **Disponible:** bloque 6, *ENS y normativa* (`op6`, 2026-11-26): 7 lecciones (marco del ENS y roles,
  categorización, medidas del anexo II, conformidad, auditoría e incidentes, protección de datos RGPD/LOPDGDD,
  gobierno de la seguridad, firma e identificación electrónicas eIDAS), 56 preguntas con nivel de artículo y anexo,
  37 checkpoints, 48 flashcards, 104 términos de glosario y tres labs de clasificar (categorías, a quién se
  notifica, medidas del anexo II). Jefe: PAPEL MOJADO / EL CUMPLIMIENTO DE FACHADA. Toda la normativa sale de textos
  consolidados del BOE y EUR-Lex consultados el 2026-11-26 (dossier en `docs/superpowers/sources/`); NIS2 estaba
  pendiente de transposición a esa fecha y de las guías CCN-STIC no se afirma contenido alguno.
- A diferencia de las otras dos pistas, **todo está en español**, también las preguntas. El glosario añade el
  término en catalán (`cat.`) cuando está confirmado en TERMCAT o en la Viquipèdia, y se puede buscar por él.
- Lo que ya enseña Security+ (seguridad wifi, 802.1X, VPN) no se repite: las lecciones lo enlazan.
- **Supuestos prácticos**: casos con expediente de documentos y 4–6 fases encadenadas (cálculo, tablas, citar
  documentos, ordenar, redactar), en modo práctica o simulacro con reloj y nota sobre 10. Hay once, dos por bloque
  (salvo el bloque 1, con uno), entre ellos *La oficina comarcal nueva*, *La excavadora y el túnel*, *El último día de plazo*,
  *La cuenta que bloquea a todos* y *La sede electrónica del Consorcio*. Guía para escribirlos: `docs/supuestos.md`.
- No tiene prueba de nivel y solo un logro propio, el de los supuestos (`sup-first-exam`). El simulacro reparte las preguntas entre los seis dominios
  del temario (*Redes de comunicaciones*, *Infraestructuras de comunicaciones*, *Servicios de red*, *Balanceo y alta
  disponibilidad*, *Identidad corporativa*, *ENS y normativa*) con pesos iguales (1/6); no existen pesos oficiales.

## 🎮 Gamificación

- **Apuestas de confianza** ⭐. En quizzes y jefes se elige entre
  *Possible / Likely / Almost certain* (+5/0 · +10/−5 · +20/−15 XP base).
  El perfil compara los aciertos por nivel entre todos los itinerarios.
  En simulacros comunes la confianza se registra sin cambiar nota ni XP.
  Las metas internas de práctica son distintas de la escala de probabilidad
  de la [ICD 203](https://archive.dni.gov/files/documents/ICD/ICD-203.pdf#page=5).
- **XP, niveles y 7 rangos** de analista: Trainee → … → CTI Director.
- **Campaña narrativa "Operación VELVET CICADA"**: eres la primera analista CTI
  de Meridian Dynamics; 5 labs son misiones y cada boss derrotado desbloquea un
  fragmento del dossier del caso.
- **Boss battles**: quiz cronometrado de 12 preguntas al final de cada sección
  (≥80% para vencer) con barra de vida del adversario. Recompensa: +200 XP y un
  *streak freeze*.
- **Racha diaria** con freezes, heatmap de actividad de 28 días.
- **Misiones diarias** rotatorias (3/día + bonus por completarlas todas).
- **29 logros** (23 generales + 3 de Security+ + 2 de la prueba de nivel + 1 de supuestos) y medidor de
  **exam readiness** por sección.
- **Campaña "Operación GLASS HARBOR"** en el track Security+: eres la primera
  analista de seguridad de la Autoridad Portuaria de Halden; 5 misiones y 5
  bosses (NULL CIPHER → RED MARROW → BLIND ARCHITECT → SILENT PAGER → PAPER
  GOVERNOR).

## 🗺️ Itinerario sugerido

**GCTI**
1. Secciones S1→S5 en orden: lecciones → quiz de cada lección → labs → boss.
2. Flashcards **todos los días** (es lo que mantiene la racha y la memoria).
3. S6: estrategia open-book + imprime el glosario como índice.
4. Simulacros de examen hasta superar el **85%** de forma estable
   (el corte real del GCTI ronda el 71% — verifica los datos vigentes en giac.org).

**Security+ (SY0-701)**
1. S1 Conceptos generales (12%): 7 lecciones → quizzes → 3 labs → boss NULL CIPHER.
2. S2 Amenazas, vulnerabilidades y mitigaciones (22%): 8 lecciones → quizzes → 3 labs → boss RED MARROW.
3. S3 Arquitectura de seguridad (18%): 7 lecciones → quizzes → 3 labs → boss BLIND ARCHITECT.
4. S4 Operaciones de seguridad (28%, el dominio más grande): 11 lecciones → quizzes → 3 labs → boss SILENT PAGER.
5. S5 Gestión y supervisión del programa (20%): 8 lecciones → quizzes → 3 labs → boss PAPER GOVERNOR.
6. S6: formato del examen y estrategia con PBQs.
7. Tres simulacros independientes de 90 elementos en 90 minutos, con PBQs y selección múltiple. El objetivo interno es 85% global y 80% por dominio y práctico; no equivale a puntos del examen oficial. Consulta los criterios de preparación del recorrido.

## Producción de vídeos

Para producir el próximo vídeo, sigue el [procedimiento de producción y control de calidad](video/engine/docs/produccion-blender.md)
y completa la [ficha de revisión](video/engine/docs/ficha-calidad.md).
La referencia mínima para las tres pistas es [«NTP y la hora»](https://llopez-s.github.io/ticourse/#/learn/op3m4?video=hora-arcedo&start=0).

## 🧪 Tests

```bash
npm test         # vitest: integridad de contenido, muestreo de examen, migración del store
```

## 🛠️ Stack

Vite 7 · React 19 · TypeScript (strict) · Tailwind CSS 4 · Zustand (persist) ·
react-router 7 (HashRouter). El curso funciona **sin backend**; la sincronización
opcional usa un Worker de Cloudflare de ~100 líneas (`worker/`) que solo guarda
un blob de progreso por hash de código.

```
src/
  lib/         motor: tipos, XP/rangos, SRS SM-2, store persistente (v3, con track activo y prueba de nivel), markdown-lite
  data/        tracks.ts (registro de tracks), course.ts (helpers), course-gcti.ts + s1–s6 (GCTI),
               secplus/ (sections, sp1–sp6 en ficheros spN-partK, cards, glossary, labs por dominio),
               labs, achievements, quests
  components/  Layout (selector de track), Toasts, BlockRenderer, QuizEngine, labs/ (8 motores)
  pages/       Dashboard, Section, Module, Quiz, Lab, Boss, Exam, Cards, Glossary, Achievements, Profile
```

## Security+ desde cero: recorrido con vídeos

En el selector Security+, abre **Recorrido con vídeos** (`#/security/study`). Incluye un itinerario de 24 semanas a 5–6 horas semanales, doce fundamentos y cuatro prácticas iniciales; 52 vídeos localizados, de los cuales 45 están integrados con prerrequisitos, capítulos y dos actividades posteriores; un mapa de 28 objetivos y casos de aplicación; doce prácticas de seis familias y tres simulacros independientes de 90 elementos.

El panel separa **progreso de estudio** y **evidencias de preparación**. Repetir, consultar ayudas o importar intentos sirve para practicar y no genera evidencia nueva. Las notas internas no se convierten a puntos CompTIA. Los nuevos cuadernos son locales y exportables; la sincronización general y el progreso GCTI se conservan.

[Guía del recorrido y verificación](docs/security-learning.md). [Protocolo del piloto voluntario, pendiente de ejecución](docs/security-learning-pilot.md).
