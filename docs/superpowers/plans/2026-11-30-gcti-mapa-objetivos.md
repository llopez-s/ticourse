# GCTI: mapa de objetivos → lecciones y esquema de `s1`

> Task 1 del plan `docs/superpowers/plans/2026-11-30-gcti-profundizar.md` (2026-11-30). Diseño:
> `docs/superpowers/specs/2026-11-30-gcti-profundizar-design.md`. Fuentes: dossier
> `docs/superpowers/sources/2026-11-30-gcti-fuentes.md` (las referencias `[Fn]` de este documento apuntan a él).
>
> Cómo se hizo: las 6 lecciones de `s1` se leyeron enteras (`src/data/s1.ts`). Las de `s2`–`s5` se leyeron **a nivel de
> título, objetivos, encabezados y búsqueda de términos** (`grep -i` sobre `src/data/s*.ts`, `src/data/practical/*.ts` y
> `src/data/glossary.ts`); cada tarea de sección (6–9) debe releer sus lecciones enteras antes de escribir su esquema.
> Los objetivos y su descripción salen de giac.org [F21] (solo como lista de temas); el temario de FOR578 en sans.org
> [F22] se usó solo para ver qué temas existen, nunca como texto.

## 1. Los nueve objetivos y su id

| Id | Objetivo oficial (giac.org) | Qué abarca (paráfrasis de la descripción pública) |
|---|---|---|
| `GCTI-1` | Analysis of Intelligence | Técnicas de análisis; reconocer y evitar falacias y sesgos |
| `GCTI-2` | Campaigns and Attribution | Perfilar intrusiones, enlazarlas en campañas; factores de la atribución |
| `GCTI-3` | Collecting and Storing Data Sets | Reunir y guardar datos de feeds, dominios, certificados TLS y fuentes internas |
| `GCTI-4` | Intelligence Application | Aplicar la recogida, el análisis y el uso de la inteligencia; aprender de ataques conocidos |
| `GCTI-5` | Intelligence Fundamentals | Conceptos de base de CTI y manejo práctico de indicadores de red, repositorios de logs y herramientas forenses |
| `GCTI-6` | Kill Chain, Diamond Model, and Courses of Action Matrix | Usar los tres modelos juntos para analizar intrusiones |
| `GCTI-7` | Malware as a Collection Source | Herramientas y técnicas de análisis de malware para producir inteligencia |
| `GCTI-8` | Pivoting | Ampliar la inteligencia con pivotes, análisis de enlaces y análisis de dominios |
| `GCTI-9` | Sharing Intelligence | Guardar y compartir inteligencia; informes claros para dirección |

## 2. Mapa objetivo → lecciones

«Hoy» cita `fichero:línea` del bloque o encabezado que lo enseña. «Falta» es lo que el examen puede preguntar y la pista no
enseña (o solo menciona). «Dónde va» es la lección que lo recibe.

| Objetivo | Lecciones que lo enseñan hoy | Falta | Dónde va |
|---|---|---|---|
| `GCTI-1` Analysis | `s4m1` sesgos (`s4.ts:6`); `s4m2` falacias (`s4.ts:192`); `s4m3` SATs y ACH (`s4.ts:377`, ACH `s4.ts:401`); `s5m2` lenguaje estimativo ICD 203 (`s5.ts:303`, `s5.ts:321`); `s1m1` Kent y juicio calibrado (`s1.ts:52-60`); la cápsula TaHiTI cita sesgos (`practical/hunting.ts:56`) | Los **5 Analytic Standards y 9 tradecraft standards de ICD 203** [F1] no están enumerados; la tabla de probabilidad de ICD 203 con sus 7 tramos [F1] y las 3 bases de la confianza de JP 2-0 App. A [F2]; la distinción **hecho / juicio / asunción** (ICD 203 estándar 3 [F1], Kent [F5]); Heuer cap. 5 «más información no mejora la exactitud, sí la confianza» [F4]; Key Assumptions Check y otras SATs con su paso a paso (verificar en Task 6 con el Tradecraft Primer) | Base conceptual en `s1m1` (hecho/juicio/asunción, Kent, incertidumbre) y `s1m4` (análisis dentro del ciclo); el núcleo en `s4m1`–`s4m3`; la escritura (tabla ICD 203, probabilidad ≠ confianza) en `s5m2` |
| `GCTI-2` Campaigns & Attribution | `s2m4` activity threads y activity groups (`s2.ts:825`); `s4m4` clustering y nombres entre vendors (`s4.ts:684`); `s4m5` niveles de atribución, campaign vs intrusion set, false flags (`s4.ts:984`, `s4.ts:1000`, `s4.ts:1024`, `s4.ts:1081`); `s5m4` casos históricos (`s5.ts:830`); campaign analysis en Hutchins [F8] no citado | Análisis de campaña según Hutchins et al. (indicadores clave de campaña, «centers of gravity») [F8]; criterios explícitos de cuándo **fusionar o separar** clusters con más de un ejemplo resuelto; el «human-operated ransomware» que el temario público de FOR578 lista como tema [F22] (ninguna lección lo trata; `s4` lo nombra 6 veces de pasada) | Campaign analysis → `s2m4` (puente con Hutchins) y `s4m4`; ransomware operado por humanos → `s4m4` o `s5m4` como caso (fuente pública por buscar en Task 6/8: avisos #StopRansomware de CISA, informes de fabricante citados como secundarios) |
| `GCTI-3` Collecting & Storing | `s3m1` CMF, fuentes, gaps (`s3.ts:6`, tabla `s3.ts:26-33`, CMF `s3.ts:60-78`); `s3m3` DNS, WHOIS, certificados (`s3.ts:576`); `s3m4` OSINT (`s3.ts:747`); `s3m5` STIX/TAXII (`s3.ts:1059`); MISP en `practical/platforms.ts:64`; fiabilidad de la fuente en `practical/collection.ts:11` | **Almacenar y estructurar** datos (temario público: «Storing and Structuring Data» [F22]): TIP como almacén, modelo de datos, retención, deduplicación, fechas first/last seen, **sincronía de relojes** en los logs [F16]; la relación **PIR → EEI → information requirement → RFI / collection requirement** de JP 2-0 [F2] (hoy `s1m5` solo dice «se descompone en preguntas más pequeñas», `s1.ts:774`); retención de cada fuente interna como límite de la colección | PIR → EEI → RFI → `s1m5`; qué guarda cada fuente interna y cuánto tiempo → `s1m6`; almacén / TIP / modelo de datos → `s3m1` y `s3m5` (Task 9) |
| `GCTI-4` Intelligence Application | `s1m3` niveles y equipos que consumen inteligencia (`s1.ts:362`, `s1.ts:445-454`); `s2m2` COA matrix (`s2.ts:269`); `s2m5` ATT&CK y Pyramid of Pain (`s2.ts:1118`); `s5m3` reglas y diseminación técnica (`s5.ts:474`); `s5m4` casos históricos (`s5.ts:830`); TaHiTI hunting (`practical/hunting.ts:16`) | Distinción **generar vs consumir** inteligencia (Lee: generar es Intelligence, consumir es Active Defense) [F3]; ciclo F3EAD con «Exploit» como paso más crítico [F7]; los **tres requisitos** de Lee para sacar partido a la threat intelligence (saber cuáles son tus amenazas, poder actuar, distinguir generar de consumir) [F3]; ataques conocidos más allá de los cinco de `s5m4` (ransomware operado por humanos, ver `GCTI-2`) | Generar vs consumir, requisitos de Lee → `s1m3`; F3EAD → `s1m4`; aplicación por equipos → `s1m3` y `s5m1`; casos → `s5m4` |
| `GCTI-5` Fundamentals | `s1m1`–`s1m5` (definiciones, amenaza, niveles, ciclo, PIRs); indicadores atómicos/computados/comportamentales **no** están; fuentes internas solo como filas del CMF (`s3.ts:26-33`) | **Toda la parte técnica de la descripción oficial**: indicadores de red (atómico, computado, comportamental, y su ciclo de vida revealed → matured → utilized [F8]); **NetFlow/IPFIX** [F11][F12]; logs de **proxy** [F16][F17][F18]; **DNS** (dns.log de Zeek [F13], Sysmon 22 [F14]); **Zeek** y su `uid` [F13]; **SIEM** como repositorio de logs [F16]; **EDR** [F19] y **Sysmon** / evento 4688 [F14][F15]; datos volátiles del host y orden de recogida [F17]; captura de paquetes [F17]; qué pregunta responde cada fuente y qué no ve. Hoy cero menciones de Zeek, Sysmon, IPFIX, PCAP en las lecciones base (`grep -i`); fuera de ellas, Zeek sale en `practical/platforms.ts:98` (exportación de MISP) y pcap en `practical/network-suricata.ts` | **`s1m6` nueva** «Las fuentes de datos del analista» (esquema en §4.6). Conceptos de base reforzados en `s1m1`–`s1m5` |
| `GCTI-6` Kill Chain, Diamond, COA | `s2m1` Kill Chain (`s2.ts:6`); `s2m2` COA matrix (`s2.ts:269`, gain/loss `s2.ts:306`); `s2m3` Diamond (`s2.ts:532`, ejes y meta-features `s2.ts:558`); `s2m4` threads (`s2.ts:825`) | Citas primarias: Hutchins et al. 2011 [F8] (acciones detect/deny/disrupt/degrade/deceive/destroy, «just one mitigation breaks the chain») y Caltagirone et al. 2013 (por consultar en Task 7); usar **los tres modelos a la vez sobre un mismo caso** (la descripción oficial lo pide explícitamente) con un ejemplo resuelto completo | `s2m1`–`s2m4` (Task 7); ejemplo integrado al final de `s2m4` |
| `GCTI-7` Malware as Collection | `s3m2` estático, dinámico, metadatos, imphash, fuzzy hashing, OPSEC (`s3.ts:280`, sandbox `s3.ts:318`); YARA `s3m5` (`s3.ts:1135`) y práctica `practical/analysis-yara.ts:4`; `s5m3` YARA y Sigma (`s5.ts:495`, `s5.ts:529`) | Extraer **configuración** de una familia (C2, claves, campaign id) como fuente de colección; PE: compile time, Rich header, recursos, firma (`Rich header`: 0 menciones); retrohunt / búsquedas en repositorios de muestras como colección (VirusTotal solo en `practical/`); límites del sandbox (evasión, ruido) — verificar qué ya cubre `s3m2` | `s3m2` (Task 9); YARA y su uso para colección en `s3m5` |
| `GCTI-8` Pivoting | `s3m3` passive DNS, WHOIS, certificados, pivotes ruidosos (`s3.ts:576`, `s3.ts:604`, ciclo de vida del dominio `s3.ts:623`); `s2m3` pivoting analítico entre vértices (`s2.ts:566`); Maltego en `practical/platforms.ts:22`; Lab 3A | **Análisis de enlaces** como técnica (grafo, nodos concentradores, pivote fuerte vs débil, documentar la cadena de pivotes); pivotes por **escaneos de Internet** (servicios, banners, huellas TLS: JARM/JA3/JA4 tienen 0 menciones), **RDAP** frente a WHOIS (0 menciones), CT logs consultables; pivote por hash/imphash hacia muestras hermanas | **`s3m6` nueva** «Pivoting y análisis de enlaces» (Task 9; fuentes RFC 6962/9162, RDAP 9082/9083 y documentación de los servicios). `s1m6` solo anticipa que un indicador de red es el punto de partida de un pivote |
| `GCTI-9` Sharing | `s3m4` TLP 2.0, ISACs (`s3.ts:747`, TLP `s3.ts:819`); `s3m5` STIX/TAXII (`s3.ts:1059`); `s5m1` productos por audiencia (`s5.ts:6`); `s5m2` BLUF (`s5.ts:303`); `s5m3` diseminación técnica (`s5.ts:474`); MISP en `practical/platforms.ts:64` | Etiquetado TLP en documentos y correos (cabecera/pie, asunto) [F6]; «community» por defecto en GREEN [F6]; estándar ICD 203 nº 6 «mensaje principal al principio» como base del BLUF [F1]; escribir para dirección con un ejemplo de informe estratégico completo | TLP → `s3m4` (Task 9) y `s5m3`; escritura → `s5m1`/`s5m2` (Task 8). En `s1` solo se menciona TLP como regla de diseminación (`s1m4`, fase Dissemination) |

### Lo que añade el temario público de FOR578 y la pista no tiene

[F22] lista, como temas, «Human-Operated Ransomware» y «Storing and Structuring Data» en la sección 4 y «Different Styles of
Analysis» en la 3. Los dos primeros quedan asignados arriba (`GCTI-2`/`GCTI-4` y `GCTI-3`). El tercero no tiene contenido
público que lo defina: no se enseña como tema propio; `s1m1` (tipos de afirmación) y `s4m3` (SATs) cubren los estilos de
análisis que sí tienen fuente.

## 3. Arreglos de la revisión de cobertura (2026-11-30)

Los once arreglos GCTI de `docs/reviews/2026-11-30-cobertura-preguntas.md` **ya están aplicados** en `main` (commit
`f8c59b95`, «fix(contenido): cerrar los huecos entre lecciones y preguntas»). Ninguno queda abierto. Lo que toca es
**conservarlos al reescribir** cada lección; el revisor de exactitud de cada sección debe comprobar que siguen.

| Id | Qué se arregló | Dónde está hoy | Lección que debe conservarlo |
|---|---|---|---|
| `pl-s1q5` | El nivel lo fija la pregunta y su horizonte, no el equipo; reglas de comportamiento = operational | `src/data/s1.ts:372` (párrafo inicial) y `:405` (callout «El error clásico») | `s1m3` (apartado 3.2; además lo respalda JP 2-0 [F2]: los niveles no van unidos al tamaño ni al tipo de unidad) |
| `pl-s1q2` | Filtrar o seleccionar un feed sigue siendo information | `src/data/s1.ts:45` (nota de examen) | `s1m1` (apartado 1.2) |
| `s2m3` «activity thread» | Se adelanta el término en `s2m3` | `src/data/s2.ts:558` | `s2m3` (Task 7) |
| `pl-s2q10` | Agrupar no es atribuir: misma mano ≠ quién encarga | `src/data/s2.ts:842` | `s2m4` (Task 7) |
| `s3m1q6` | Escala data → information → intelligence recordada en `s3m1` | `src/data/s3.ts:18` | `s3m1` (Task 9); la definición madre vive en `s1m1` |
| `pl-s3q7` | Señales de cada fase del ciclo de vida del dominio (MX + certificado en CT) | `src/data/s3.ts:623` | `s3m3` (Task 9) |
| `pl-s4q7` | ACH solo ordena las hipótesis que contiene | `src/data/s4.ts:410` | `s4m3` (Task 6) |
| `pl-s5q6` | Infraestructura compartida: el contexto decide bloquear o cazar | `src/data/s5.ts:485` | `s5m3` (Task 8) |
| `pl-s5q7` | Tabla YARA/Sigma: YARA anclada en artefactos estables sobrevive a recompilaciones | `src/data/s5.ts:571` | `s5m3` (Task 8) |
| `pl-s5q11` | La madurez se demuestra con decisiones que citan evaluaciones | `src/data/s5.ts:1140` | `s5m5` (Task 8) |
| `s4m4` control 2 | La remisión a S5M4 ya cuenta el caso DNC en el sitio | `src/data/s4.ts:762` | `s4m4` (Task 6) |
| `s3m4q2` (extra) | TLP:CLEAR sustituye a TLP:WHITE | `src/data/s3.ts:828,835` | `s3m4` (Task 9; respaldo [F6b]) |

Nota para el controlador: la tabla «Tasks 6–9» del plan (`2026-11-30-gcti-profundizar.md:151-156`) aún lista estos ids
como «Arreglos de la revisión»; deben leerse como «comprobar que siguen», no como trabajo pendiente.

## 4. Esquema de `s1` (seis lecciones)

Reglas comunes (del plan, *Global Constraints*): 1.800–3.000 palabras de texto propio por lección (sin contar checks,
código, vídeos ni ampliaciones prácticas); quiz de 10–12 preguntas, ≥ 60 % `apply`/`analyze` con escenario y
calificador; todas con `cognitiveLevel` y `objectiveIds`; texto en español con términos en inglés; ejemplos en el canon
de VELVET CICADA (Meridian Dynamics, `docs/superpowers/canon/velvet-cicada.md` §3); nada de SANS/FOR578.

**Marca [H] (heurística del curso).** Una fila o un dato marcado **[H]** es clasificación o criterio propio del curso, sin
fuente en el dossier. Se puede enseñar como ayuda («una forma útil de verlo»), pero **ninguna pregunta con clave (check,
quiz, banco) puede depender de él**: la respuesta correcta tiene que salir de lo que sí tiene fuente.

**Dominio (`Domain`) de las preguntas.** **todas las de `s1`, incluida `s1m6`: `'Requirements'`.** Motivo: el diseño
(«Decisiones tras la revisión del diseño») dice que no cambian `Domain` ni los medidores de preparación; meter `s1m6` en
`'Collection'` movería preguntas de `s1` al medidor de `s3`. El objetivo de `s1m6` va en `objectiveIds: ['GCTI-5']`
(la descripción oficial de Fundamentals nombra indicadores de red, repositorios de logs y herramientas forenses).
`'Collection'` queda como alternativa solo si el controlador la decide antes de Task 2.

**Vídeos que deben quedarse con su texto** (fijados en `content.test.ts`):

| Lección | Vídeo | Va justo después de | Y antes de |
|---|---|---|---|
| `s1m1` | `qNNJgHIN9KY` «De un dato a un juicio» | la lista «Lo esencial» (movido ahí en Task 5: resume también 1.3–1.4 y `s1m2`) | el párrafo de transición hacia la amenaza |
| `s1m3` | `FW0X9_djBv4` «Niveles de CTI y Sliding Scale» | la nota de examen de la Sliding Scale (apartado 3.4) | el aviso «Si comparas con el vídeo» y, tras él, el check «Threat hunting belongs to…» |
| `s1m4` | `rM8Syyp6JlM` «El ciclo de inteligencia y los PIRs» | el texto de F3EAD (apartado 4.5) | el aviso «Si comparas con el vídeo» y, tras él, el check de F3EAD |

**Ampliaciones prácticas que ya cuelgan de `s1`:** solo `s1m3` (enlace a TaHiTI, `practical/hunting.ts:8-13`). Se
mantiene; el texto nuevo de `s1m3` debe seguir encajando con «hunting = Active Defense».

**Reparto del banco de `s1` (`S1_BANK`, ≥ 40, `gb-s1-001…`):** `GCTI-5` 24 (de ellas ~12 de `s1m6`), `GCTI-3` 6
(PIR → EEI → RFI → plan de colección, retención y alcance de las fuentes internas), `GCTI-1` 6 (hecho/juicio/asunción,
confianza vs probabilidad, Heuer cap. 5), `GCTI-4` 4 (generar vs consumir, F3EAD, nivel correcto para cada decisión).
Reparto entre secciones para llegar a ≥ 15 por objetivo en el banco (≈ 40 por sección):

| Sección | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 | G9 |
|---|---|---|---|---|---|---|---|---|---|
| `s1` | 6 | – | 6 | 4 | 24 | – | – | – | – |
| `s2` | – | 8 | – | 6 | – | 22 | – | 4 | – |
| `s3` | – | – | 9 | – | – | – | 15 | 12 | 4 |
| `s4` | 22 | 18 | – | – | – | – | – | – | – |
| `s5` | 4 | 4 | – | 14 | – | – | – | – | 18 |
| **Total** | **32** | **30** | **15** | **24** | **24** | **22** | **15** | **16** | **22** |

`GCTI-3` y `GCTI-7` quedan justo en 15: si la pasada a ciegas obliga a retirar alguna de esas, reponerla antes de cerrar la
sección. Las 60 de nivelación no llevan `objectiveIds` hoy y no cuentan para el mínimo.

### 4.1 `s1m1` «¿Qué es inteligencia?» (hoy 435 palabras → 1.800–2.300)

| # | Apartado | Qué enseña | Obj. | Fuente | Preguntas de examen que debe permitir |
|---|---|---|---|---|---|
| 1.1 | Inteligencia: para qué sirve | Definición orientada a decisión; los dos rasgos que la separan de la información según JP 2-0 (permite anticipar y aclara la diferencia entre cursos de acción); «estimative nature» | G5 | [F2] I-1; [F3] | (a) Which feature MOST distinguishes intelligence from information? (b) Un párrafo de un informe: ¿anticipa algo o solo describe? |
| 1.2 | Data → information → intelligence | La cadena de JP 2-0 (entorno → data → collection → processing & exploitation → information → analysis & production → intelligence); por qué filtrar un feed sigue siendo information (**conservar el arreglo `pl-s1q2`**); «tools do not create intelligence, only analysts» | G5 | [F2] fig. I-1; [F3] «Intelligence» | (a) Clasificar tres salidas de un mismo feed (data / information / intelligence). (b) ¿Qué fase convierte data en information? |
| 1.3 | Tres tipos de afirmación | Hecho, juicio con evidencia, estimación sobre lo que aún no se puede saber (ejemplo de Kent con el aeródromo, contado con palabras propias); ICD 203: separar **información de base** de **asunciones** y **juicios** | G1 | [F5]; [F1] D.6.e(3) | (a) «It is almost certainly a military airfield» es ¿hecho, juicio o asunción? (b) Which statement in this report is an assumption? |
| 1.4 | Incertidumbre: probabilidad y confianza | Kent y la historia de «serious possibility» (NIE 29-51: lectores que entendían probabilidades muy distintas); de ahí la escala de ICD 203 (7 tramos, no mezclar filas) y la regla de no poner confianza y probabilidad en la misma frase; las tres bases de la confianza de JP 2-0 App. A (asunciones, fuentes, solidez del argumento). Solo lo básico: el detalle de escritura sigue en `s5m2` | G1 | [F5]; [F1] D.6.e(2); [F2] App. A | (a) Una frase mezcla «high confidence» y «likely» sobre el mismo hecho: ¿qué estándar rompe? (b) Two analysts read "serious possibility" differently — what practice prevents this? (c) Confianza baja: ¿qué la causa? |
| 1.5 | Proceso, producto y profesión | Mantener el apartado actual con la definición militar que recoge Lee (producto, actividad, organizaciones) | G5 | [F3] «Intelligence» (cita de JP 1-02) | "Intelligence" can refer to all EXCEPT… (conservar `s1m1q5`) |
| 1.6 | Las disciplinas de colección | JP 2-0 App. B enumera GEOINT (con IMINT), HUMINT, SIGINT, MASINT, OSINT, TECHINT y CI; el apartado actual solo tiene cinco: añadir TECHINT y CI y explicar que en CTI se mezclan con la telemetría propia; frontera OSINT/HUMINT en foros (conservar el matiz actual) | G5 | [F2] App. B | (a) Leer un foro abierto sin interactuar → OSINT (conservar `s1m1q4`). (b) Hablar con un broker a través de una persona ficticia → HUMINT |
| 1.7 | La fuente más valiosa: tu propia red | Por qué la telemetría interna describe a los adversarios que de verdad te tocan; enlace a `s1m6` | G5 | [F3] «Intelligence» (último ejemplo: datos de sistemas comprometidos de la propia red = threat intelligence) | Which source is the MOST valuable starting point… (conservar `s1m1q6`) |

- **Quitar** el bloque `quote` actual («Paráfrasis de la escuela de Sherman Kent»): no tiene fuente. Sustituirlo por el
  caso NIE 29-51 contado con palabras propias [F5]; si se quiere una cita textual, una frase corta de Kent con su
  referencia.
- Quiz: conservar `s1m1q2`, `q4`, `q5`, `q6`; `q3` se puede conservar si se reescribe el apartado 1.4 de modo que siga
  enseñándolo (sí). `q1` es pura definición: candidata a retirar (id no se reutiliza). Nuevas desde `s1m1q7`.

### 4.2 `s1m2` «Amenaza y riesgo» (hoy 362 → 1.800–2.300)

| # | Apartado | Qué enseña | Obj. | Fuente | Preguntas de examen que debe permitir |
|---|---|---|---|---|---|
| 2.1 | Qué es una threat y para qué la quiere CTI | Tríada opportunity + capability + intent (formulada así por Lee); contraste con el DHS Risk Lexicon, donde *adversary* puede tener solo intención y *threat* exige intención y capacidad: en CTI se añade la oportunidad porque la amenaza es **para ti**. Incluye lo que antes era 2.5: según Lee, para usar threat intelligence hay que saber qué adversarios son amenaza para ti, poder actuar y distinguir generar de consumir; sin conocer tu arquitectura no hay representación exacta del riesgo | G5, G4 | [F3] «Intelligence (continued)»; [F9] «ADVERSARY», «THREAT» | (a) ¿Qué componente falta? (conservar `s1m2q1`, check del aislamiento). (b) Un actor con intención y capacidad pero sin acceso: ¿adversary o threat según DHS? (c) A team receives reports on 30 groups but does not know its own exposure: what is missing FIRST? ([F3]) |
| 2.2 | Los tres componentes con ejemplos resueltos | Una tabla con 4–5 escenarios del canon y de otros casos (marcados) y qué componente cambia en cada uno. La parte «cómo se evidencia cada componente» (intención por victimología y objetivos, capacidad por herramientas observadas, oportunidad por exposición propia) es **[H]**: ayuda a razonar, pero la clave de las preguntas sale solo de la definición de la tríada [F3] | G5 | [F3]; evidencias [H] | Escenarios del tipo `s1m2q3`, `s1m2q6`, `pl-s1q3`: qué componente **cambió o falta** (clave por la definición de la tríada, no por el tipo de evidencia) |
| 2.3 | El malware no es la amenaza | Herramienta = capability; el actor es la amenaza; por eso se siguen comportamientos | G5 | [F3] «Active Defense (continued)» (el adversario adaptable detrás del teclado) | Why is malware on its own NOT a threat? (conservar `s1m2q2`) |
| 2.4 | Riesgo y dónde entra CTI | Definición del DHS (probabilidad y consecuencias; extendida como función de threat, vulnerability, consequence); Hutchins: las defensas clásicas atacan el factor vulnerabilidad, la defensa guiada por inteligencia también el factor amenaza. La tabla «qué equipo aporta cada factor» (gestión de vulnerabilidades, negocio/BIA) es **[H]** | G5 | [F9] «RISK»; [F8] resumen | In the risk equation, what does CTI primarily inform? (conservar `s1m2q4`; clave por [F8]: el componente threat). Sin pregunta con clave sobre qué función «posee» la consecuencia |
| 2.5 | La ventaja del defensor | Hutchins: el adversario tiene que completar cada fase; una sola mitigación rompe la cadena; la repetición del adversario es un pasivo para él; el atacante no tiene ventaja inherente. Segundo ejemplo resuelto con la cadena de Meridian del 2-3-2026 (canon §2): en qué eslabones había ocasión de cortarla | G6 (puente) | [F8] §1 y §3; canon | The "defender's advantage" rests on… (conservar `s1m2q5`); una pregunta de aplicación con una cadena incompleta |

- Quiz: conservar `s1m2q2`–`q6`; `q1` (enumerar la tríada) es definición pura: candidata a retirar. Nuevas desde `s1m2q7`.

### 4.3 `s1m3` «Niveles de CTI y la Sliding Scale» (hoy 479 → 2.000–2.600)

| # | Apartado | Qué enseña | Obj. | Fuente | Preguntas de examen que debe permitir |
|---|---|---|---|---|---|
| 3.1 | Tres niveles | Strategic / operational / tactical: origen militar (JP 1-02 vía INSA, JP 2-0) y adaptación a ciberseguridad de INSA 2013 (estratégico: qué tenemos que otros quieren, cuánto vale y cómo lo protegemos; operacional: donde el adversario planifica campañas y construye capacidades; táctico: donde ocurren las acciones en la red) | G5 | [F10]; [F2] I-7 | Clasificar productos (conservar `s1m3q1`, `q6`) |
| 3.2 | El nivel lo fija la pregunta | **Conservar el arreglo de `pl-s1q5`** con esta base: (1) JP 2-0: el nivel no lo da el tamaño ni el tipo de unidad, y medios «estratégicos» sirven a lo táctico y al revés; (2) INSA: los niveles se solapan; (3) INSA pone entre los ejemplos de inteligencia **operacional** la revelación de las tácticas, técnicas y procedimientos del adversario y las tendencias de sus capacidades, y entre las acciones **tácticas** del SOC la detección «signature or behavior». Por tanto: el *conocimiento* de los TTP de un grupo seguido en el tiempo es inteligencia operacional (de ahí salen las reglas de comportamiento); *ejecutar* la detección en el SOC es una acción táctica. La lección debe decir las dos cosas, para que nadie lea «toda regla de comportamiento es operacional» | G4 | [F2] I-7 (3); [F10] secciones operational y tactical | (a) Una ingeniera necesita saber cómo se comporta el grupo dentro de la red, seguido durante meses: ¿qué nivel de inteligencia? → operational (clave apoyada en [F10]: TTPs). (b) Un dato táctico con valor estratégico ([F2]) |
| 3.3 | Producto correcto para audiencia correcta | Audiencias **según INSA**: estratégica = consejero delegado, dirección ejecutiva y consejo (INSA dice que CIO y CISO normalmente *no* están en ese nivel porque no fijan los objetivos estratégicos); operacional = CIO y CISO, que planifican la defensa sabiendo quién ataca, por qué y con qué; táctica = NOC/SOC. Ejemplos de producto por nivel tomados de INSA (estratégico: un competidor o gobierno extranjero que entra en tu mercado o ya obtuvo tu propiedad intelectual; operacional: tendencias de capacidad, TTPs, vía de ataque elegida; táctico: alertas de host, detección por firmas o comportamiento). La columna **horizonte** (horas–días / semanas–meses / meses–años) y la asignación concreta de «feed de IOCs», «YARA/Sigma», «informe de campaña» a cada nivel son **[H]**. **Aviso:** la tabla actual pone al CISO en el nivel estratégico y a hunters e IR leads en el operacional; INSA pone al CISO en el operacional. Corregirla o marcar esa columna como [H] | G9 | [F10] secciones de cada nivel; [F1] estándar 5 (relevancia) | Which product BEST serves a strategic consumer? (check actual: vale, porque la clave es una evaluación de tendencias frente a listas de indicadores, en línea con los ejemplos de INSA). Ninguna pregunta con clave sobre horizontes en horas o meses ni sobre qué cargo concreto lee cada nivel salvo lo que dice INSA |
| 3.4 | Sliding Scale of Cyber Security | Las cinco categorías con las definiciones de Lee (Architecture: planificar, construir y mantener sistemas con la seguridad en mente; Passive Defense: sistemas añadidos sin interacción humana constante; Active Defense: analistas que vigilan, responden y aprenden de amenazas **dentro de la red**; Intelligence: recoger datos, convertirlos en información y producir una evaluación que cubre un hueco de conocimiento; Offense: contramedidas legales fuera de los sistemas propios en legítima defensa, que según el autor las organizaciones civiles no pueden hacer hoy); continuo, no casillas: parchear es Architecture cerca de Passive Defense; invertir de izquierda a derecha | G4 | [F3] fig. 1 y secciones de cada categoría | Ordenar la escala; parchear/EDR/hunting/informe de actor → categoría (conservar `s1m3q3`, `q4`, `q5`); `pl-s1q6` |
| 3.5 | Generar frente a consumir | **Corrige el texto actual**, que pone «consumir y producir» dentro de Intelligence: para Lee generar es Intelligence y **consumir es un papel de Active Defense**; operación de inteligencia en red ajena se acerca a Offense | G4 | [F3] «Non-Static…» e «Intelligence (continued)» | A SOC analyst applies a vendor's report to tune detections: which category? (Active Defense) |
| 3.6 | Quién usa la inteligencia | SOC, IR, gestión de vulnerabilidades, red team, dirección: la lista es **[H]**, salvo lo que apoya [F3] (consumir = Active Defense) y [F10] (audiencias por nivel). Se puede fundir con 3.3 si se queda corto | G4 | [F3]; [F10]; resto [H] | Sin pregunta con clave propia; sirve de ejemplo para 3.3 y 3.5 |

- La ampliación práctica (enlace a TaHiTI) sigue al final. El vídeo `FW0X9_djBv4` sigue tras la nota de examen de 3.4.
- Comprobar que la definición de Offense deja de decir «terreno casi exclusivo de estados»: Lee dice que la legalidad
  para organizaciones civiles está muy discutida y que, en su opinión, hoy no pueden hacerlo dentro del espíritu de la
  ley. Decirlo así.
- Quiz: conservar `s1m3q1`–`q6` (todos clasifican o razonan); revisar `q5` contra 3.5. Nuevas desde `s1m3q7`.

### 4.4 `s1m4` «El ciclo de inteligencia» (hoy 299 → 1.800–2.300)

| # | Apartado | Qué enseña | Obj. | Fuente | Preguntas de examen que debe permitir |
|---|---|---|---|---|---|
| 4.1 | Seis categorías, no seis pasos en fila | JP 2-0: planning & direction; collection; processing & exploitation; analysis & production; **dissemination and integration**; **evaluation and feedback**; ocurren casi a la vez, alguna se salta (una petición resuelta con datos ya explotados), lo urgente puede ir directo al decisor | G5 | [F2] I-3 | (a) A request is answered from imagery already exploited: which categories were bypassed? (b) Orden y nombre exactos |
| 4.2 | Planning & direction | Definición de JP 2-0 (requisitos, arquitectura, plan de colección, órdenes); el decisor aprueba los PIR; qué falla si se salta (la etiqueta «data hoarding» es vocabulario del curso, **[H]**) | G3 | [F2] I-3 «Key term» | `s1m4q1`, `s1m4q4` (conservar) |
| 4.3 | Collection y processing & exploitation | Qué es convertir lo crudo en utilizable (JP 2-0: conversión y correlación de datos, traducción, descifrado); en CTI (ejemplos del curso, **[H]**, que aplican la idea general de JP 2-0): parsear logs, normalizar, detonar muestras; Lee: herramientas de procesado son buena inversión, el análisis no lo hacen las herramientas | G5 | [F2] I-3c; [F3] «Intelligence» | Clasificar actividades por fase (conservar `s1m4q2`) |
| 4.4 | Analysis & production, dissemination & integration | Juicio calibrado (remite a 1.4); diseminar a tiempo (ICD 203 «Timely»); integrar = que el producto entre en la decisión; TLP como regla de quién puede recibir (nombrarlo y remitir a `s3m4`) | G9 | [F1] D.6.c; [F6] | `s1m4q6` (conservar); ¿qué estándar incumple un informe excelente que llega tarde? |
| 4.5 | Evaluation & feedback | JP 2-0: ocurre en todo el proceso; ejemplos (reformular un requisito, reasignar un sensor, revisar un producto); objetivo: detectar fallos pronto | G5 | [F2] I-3f | `s1m4q3` (conservar); un consumidor no usa un informe: ¿qué fase debió detectarlo? |
| 4.6 | F3EAD | Find, Fix, Finish, Exploit, Analyze, Disseminate según Faint y Harris: fusión de operaciones e inteligencia; **el esfuerzo principal es exploit-analyze-disseminate**, no el finish; «Exploit» es el paso más crítico; la explotación alimenta el siguiente Find; en CTI encaja con IR | G4 | [F7] | `s1m4q5` (conservar); Which F3EAD phase do the authors call the most critical? / ¿qué mitad es el esfuerzo principal? |
| 4.7 | Fallos típicos por fase | Callout actual ampliado con un caso de Meridian por fase | G5 | [F2]; canon | Asignar un síntoma a su fase |

- El vídeo `rM8Syyp6JlM` va tras 4.6, antes del check de F3EAD.
- Quiz: conservar `s1m4q1`–`q6`. Nuevas desde `s1m4q7`.

### 4.5 `s1m5` «Requirements y PIRs» (hoy 292 → 1.800–2.300)

| # | Apartado | Qué enseña | Obj. | Fuente | Preguntas de examen que debe permitir |
|---|---|---|---|---|---|
| 5.1 | Requisito, PIR y quién decide | Definición; en JP 2-0 el J-2 consolida y recomienda, **el decisor designa los PIR**; los PIR reciben más apoyo y se ordenan por prioridad; los demás «as time and resources allow» | G3 | [F2] I-3a | Who validates a PIR? (conservar `s1m5q6`, `q1`) |
| 5.2 | Qué hace bueno a un PIR | Lo que tiene fuente (JP 2-0): los PIR apoyan decisiones críticas, los designa el decisor, se ordenan por prioridad, se definen por fase, se actualizan o eliminan, y su número equilibra lo crítico con la capacidad de inteligencia. Los criterios actuales del curso (una sola pregunta, específico, factible, acotado en el tiempo) son **[H]**: útiles para redactar, pero ninguna clave puede depender solo de ellos | G3 | [F2] I-3a(a); criterios de redacción [H] | Elegir el mejor formado: conservar `s1m5q2` y `s1m5q5` solo si su clave se sostiene por «ligado a una decisión crítica concreta» ([F2]); si una opción solo pierde por «doble pregunta» o «no factible», reescribir la explicación para apoyarse en la decisión |
| 5.3 | De PIR a EEI, information requirement y RFI | La cadena de JP 2-0: PIR → information requirements → EEI (subconjunto que responde al PIR) → RFI; si el dato existe, **production requirement**; si no, **collection requirement**. Incluye lo que antes era 5.4: standing frente a ad hoc, y JP 2-0 define la RFI como requisito ad hoc urgente, distinto de los standing. Ejemplo completo con un PIR de Meridian | G3 | [F2] I-3a, I-3a(f) | (a) Si la información ya existe, ¿qué tipo de requisito se abre? (b) What is an EEI relative to a PIR? (c) `s1m5q4` (conservar); una petición urgente del CISO tras una fusión: ¿qué es? |
| 5.4 | Del requisito al plan de colección | Cada requisito se mapea a fuentes; fuente sin requisito sobra, requisito sin fuente = gap; anticipa `s3m1` (CMF) y `s1m6` (qué fuente responde qué) | G3 | [F2]; [F1] D.6.d («identify and address critical information gaps») | `s1m5q3` (conservar) |
| 5.5 | PIRs de Meridian | Callout de la campaña (actual) + ejemplo resuelto: el PIR-1 del CMF de `s3m1` (`s3.ts:62`) descompuesto en EEIs y fuentes | G3 | canon (`s3.ts:60-78`) | Escenario: qué fuente cierra qué EEI |

- Quiz: conservar `s1m5q1`–`q6`. Nuevas desde `s1m5q7`.

### 4.6 `s1m6` «Las fuentes de datos del analista» (nueva, 1.800–2.600)

Objetivo `GCTI-5` en todo (la parte técnica de Fundamentals), dominio `'Requirements'` (ver arriba). Ejemplos sobre Meridian: la
cadena del 2026-03-02 en `ENG-WS-041` y el beacon a `update-svc-cdn.com` (canon §2 y §3), y las retenciones del CMF
(EDR 90 días, proxy/netflow 30 días, `s3.ts:67-68`). Nada de horas nuevas ni datos que el canon no tenga: si un ejemplo
necesita un log que no existe en el canon, se marca «ejemplo ilustrativo, otro caso».

| # | Apartado | Qué enseña | Fuente | Preguntas de examen que debe permitir |
|---|---|---|---|---|
| 6.1 | Indicadores: qué son y de qué tipo | Indicador = información que describe objetivamente una intrusión; **atomic** (IP, correo, CVE), **computed** (hash, expresión regular), **behavioral** (combinación con lógica); ciclo de vida revealed → matured → utilized | [F8] §3.1 | (a) A regular expression matching beacon traffic is which indicator type? (b) Clasificar tres indicadores |
| 6.2 | Mapa de fuentes: qué pregunta responde cada una | Tabla fuente × qué registra × qué pregunta responde × qué **no** ve × retención típica en Meridian; aclara que el CMF (`s3m1`) gestiona estas mismas fuentes frente a los PIR | [F16]; [F17]; canon | Which source answers "did any host talk to X?" vs "which process did it?" |
| 6.3 | Flujos: NetFlow e IPFIX | Flujo = conjunto de paquetes con propiedades comunes que pasa por un punto de observación en un intervalo (IPFIX) / secuencia unidireccional (NetFlow v9); claves de flujo, exporter y collector; registra cabeceras y contadores, **no el contenido**; NetFlow v9 es Informational de Cisco, IPFIX es estándar IETF (STD 77) | [F11]; [F12]; [F17] 6.2.1 | (a) Flow records can show X but not Y. (b) ¿Qué ve un flujo de un beacon HTTPS? |
| 6.4 | Proxy y DNS | El proxy hace la petición en nombre del cliente y suele registrar cada URL (dos conexiones; en una red donde todo pasa por proxy su log vale mucho); campos de un access.log (Squid como ejemplo); DNS: el resolutor y el `dns.log` de Zeek (consulta, tipo, código de respuesta, respuestas, TTL); Sysmon 22 liga la consulta al proceso | [F16] §2; [F17] 6.2.1; [F18]; [F13]; [F14] | (a) Which log would show the full URL? (b) ¿Qué fuente liga una consulta DNS a un proceso? |
| 6.5 | Zeek y la captura de paquetes | Zeek: analizador de tráfico pasivo que no bloquea, escribe logs estructurados (conn, dns, http, ssl, files, x509…); el `uid` une el `conn.log` con los demás; no es un IDS de firmas (para eso Snort/Suricata); antes Bro (renombrado en 2018); PCAP con sniffers: todo el contenido, pero caro de guardar y poco tiempo | [F13]; [F17] 6.2.2–6.2.3 | (a) What field correlates a Zeek DNS entry with its connection record? (b) Una fuente que ve contenido pero se guarda poco tiempo |
| 6.6 | SIEM y repositorios de logs | Log = registro de eventos; SIEM: centraliza, normaliza, analiza (agente vs sin agente); problemas: relojes desincronizados (el ejemplo de 45 s antes que en realidad son 2 min después), formatos distintos, volumen; correlación entre fuentes (IDS → host → usuario) | [F16] §2, §3.4; [F17] §3 | (a) Two logs disagree on event order: FIRST thing to check? (b) Agent-based vs agentless |
| 6.7 | El host: EDR, Sysmon y eventos de Windows | EDR (fuente secundaria de fabricante, [F19]): recoge datos de forma continua de todos los endpoints (procesos, cambios de configuración, conexiones, descargas, comportamiento) y busca indicadores de compromiso y de ataque; nada de productos concretos; Sysmon (eventos 1 con línea de comandos completa y hash, 3 conexión con proceso —desactivado por defecto—, 11, 13, 22; ProcessGuid; no analiza nada); evento 4688 de Windows y que la línea de comandos **está vacía por defecto** salvo política | [F19]; [F14]; [F15] | (a) Which Sysmon event ties a network connection to a process? (b) 4688 sin línea de comandos: ¿por qué? |
| 6.8 | Forense del host y volatilidad | Datos volátiles (memoria, conexiones, procesos) se pierden al apagar: recoger antes que lo no volátil; correlación de fuentes para una línea de tiempo; qué aporta cada artefacto a CTI | [F17] §3, §5.1.2 | (a) Order of collection on a live host. (b) What is lost if the host is powered off first? |

- **Sin fuente todavía, no se enseña como hecho:** artefactos concretos de Windows (Prefetch, Amcache, ShimCache,
  registro como fuente forense), formatos JA3/JA4, y cualquier herramienta comercial concreta de SIEM o EDR. Si el
  escritor quiere usarlos, Task 4 debe añadir antes una fuente primaria al dossier (documentación de Microsoft o del
  proyecto). Las «data sources» de MITRE ATT&CK se dejaron obsoletas en la v18 (octubre de 2025) [F20]: no enseñarlas
  como el modelo vigente.
- Checks: 4–6. Quiz: 10–12, ids `s1m6q1…`. Tarjetas nuevas sugeridas: atomic/computed/behavioral, flow record, Zeek
  `uid`, Sysmon 1/3/22, 4688 sin línea de comandos, volatilidad. Glosario: IPFIX, NetFlow, PCAP, Zeek, Sysmon (con
  expansión si son siglas) — y añadirlas a `acronyms.test.ts` si aparecen siglas nuevas (IPFIX, PCAP).

## 5. Estado (para marcar al cerrar cada sección)

| Sección | Esquema | Dossier | Lecciones | Banco | Revisión |
|---|---|---|---|---|---|
| `s1` | hecho (este documento) | hecho | – | – | – |
| `s4` | – | – | – | – | – |
| `s2` | – | – | – | – | – |
| `s5` | – | – | – | – | – |
| `s3` | – | – | – | – | – |
