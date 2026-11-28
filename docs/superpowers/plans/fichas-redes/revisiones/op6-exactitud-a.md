# Revisión de exactitud · op6 (A): ens-arcedo, categoria-arcedo

Revisor de exactitud, 2026-11-28. Solo lectura: no he tocado guiones, fichas ni registro.
Rutas: `op/` = `src/data/opo/`, `reg` = `docs/superpowers/canon/arcedo.md`, `dos` =
`docs/superpowers/sources/2026-11-26-op6-fuentes.md`, `BOE` = texto consolidado del RD 311/2022 (BOE-A-2022-7191),
leído hoy con la API de datos abiertos del BOE (`/datosabiertos/api/legislacion-consolidada/id/BOE-A-2022-7191/texto`),
versión vigente de cada precepto. He cotejado en el BOE los arts. 2, 3, 11, 12, 13, 25, 28, 30, 31, 40 y 41 y el
anexo I completo.

Resumen: **ningún hallazgo BLOQUEA**. Las diez respuestas marcadas son correctas y únicas, y todos los artículos,
apartados y letras que dicen la voz, los rótulos y las tarjetas coinciden con la lección, con el dosier y con el BOE.
Lo que más importa:

- **categoria-arcedo, s03-03:** «perjuicio grave, de difícil reparación» aplicado a una persona es, al pie de la letra,
  la redacción del nivel **ALTO** (anexo I, 3.c.4.º), no del MEDIO (C1).
- **ens-arcedo, s06-06 y pregunta 3:** «cada organización necesita la suya» choca con el propio art. 12 (12.2, último
  inciso, y 12.5), que permite cubrirse con la política de otra entidad (E1).
- **ens-arcedo, pregunta 5:** el técnico «administra» los sistemas; el 13.3 habla del **responsable** del sistema, y un
  administrador puede ser solo un delegado (E2).

---

## ens-arcedo (op6m1, R21)

**Cálculos rehechos** (Python):

```
letras a)…ñ) = 15 ; a)=13 … m)=25 … ñ)=27
principios a)…g) = 7 ; artículos 6…11 = 6
```

Cuadran con s04-04, s04-07, s05-02 y la tarjeta de s05. El BOE confirma que el art. 25 es «Incidentes de seguridad» y
que el 12.6.m) es «Incidentes de seguridad».

**Cotejo artículo por artículo** (todo correcto salvo lo que va en los hallazgos):

| Lo que dice el vídeo | Dónde | Lección / dosier | BOE |
|---|---|---|---|
| Ley 40/2015, art. 156.2; el 156.1 es interoperabilidad | s02-01, tarjeta, goal s02 | `op/op6-m1.ts:28` | art. 1 y art. 2.1 («de acuerdo con lo previsto en el artículo 156.2») |
| RD 311/2022, de 3 de mayo; en vigor el 5-5-2022; deroga el RD 3/2010 | s02-02, goal | `op/op6-m1.ts:28`, `dos:43-45` | df 3.ª, dd única |
| Sector público (art. 2 Ley 40/2015) e información clasificada | s02-03 | `op/op6-m1.ts:28` | art. 2.1 y 2.2 |
| Privados por contrato, política propia aprobada por el órgano de «máximas competencias ejecutivas», pliegos | s02-04/06, goal | `op/op6-m1.ts:28` | art. 2.3 |
| Cadena de suministro «en la medida que sea necesario» según el análisis de riesgos | pregunta 1, s03-02, tarjeta | `op/op6-m1.ts:28` | art. 2.3, último inciso (el BOE dice «cautela», la lección «exigencia»: da igual) |
| Datos personales: RGPD, LOPDGDD; prevalecen las medidas más exigentes (art. 24 RGPD, EIPD art. 35) | s02-07, goal | `op/op6-m1.ts:28` | art. 3.1-3.3 |
| 41 artículos, 7 capítulos, 4 anexos; tabla de capítulos; anexo II con 73 medidas | s04-01/02, goal | `op/op6-m1.ts:48-66`, `dos:48-64`, `dos:282-283` | preámbulo |
| 7 principios (art. 5) en arts. 6-11; el 10 junta e) y f) | s04-04/05, tarjeta | `op/op6-m1.ts:72-84` | — (dosier §1.1) |
| 15 requisitos, art. 12.6 a)-ñ), arts. 13-27 en orden | s04-06/07, pregunta 2 | `op/op6-m1.ts:103` | art. 12.6 |
| Política: 12.1 a)-f); org.1 repite a)-e); 12.2 aprobación; 12.5 municipios | s06, s07, goals | `op/op6-m1.ts:103` | art. 12.1, 12.2, 12.5 |
| Funciones de los cuatro responsables (13.2 a-d), delegación en administradores u operadores | s08-03/04/05 | `op/op6-m1.ts:131` | art. 13.2 |
| Valoran información y servicio; determina seguridad (41); firma la DdA (28.2) | s08-06, tarjeta | `op/op6-m1.ts:131` | art. 41.1-41.2, art. 28.2 |
| POC en servicio externalizado, salvo causa justificada y documentada | pregunta 4, rule-d | `op/op6-m1.ts:131` | art. 13.5 |
| 13.3: distintos y sin dependencia jerárquica; excepción por «ausencia justificada de recursos» con compensatorias | s10-02, pregunta 5, tarjetas | `op/op6-m1.ts:131` | art. 13.3 (la excepción cubre también «distintas personas entre las que exista relación jerárquica»; el vídeo no lo niega) |
| Seguridad separada de la explotación (art. 11) | s10-05, goal | `op/op6-m1.ts:82` | art. 11.2 |
| Roles del Consorcio y la Unidad bajo la Gerencia | s08-07, s10-04, goals | `op/op6-m1.ts:137-148` | — (`reg` §7b, coincide) |

**Preguntas:** las cinco tienen una sola respuesta defendible. Ninguna repite un `check` ni un ítem del `quiz`; la 1
roza la explicación de `op6m1q4` (`op/op6-m1.ts:267`, que menciona la cadena de suministro de pasada) y la 5 roza
`op6m1q2` (`op/op6-m1.ts:230`, cuya opción correcta nombra la excepción). Las dos preguntan otra cosa (el eslabón
siguiente y aplicar la excepción a un caso), así que no pido cambiarlas. Ninguna se contesta copiando el enunciado:
la 2 obliga a contar.

### Hallazgos

**E1 · MEDIA · s06-06, s07-03 y `trapWhy` de la pregunta 3 · «cada organización necesita la suya».**
- Qué dice: s06-06 «Cada organización del ámbito necesita la suya.»; s07-03 «Pero la política la necesita cada
  organización, sea cual sea la categoría.»; `trapWhy` «La política la necesita cada organización, sea cual sea la
  categoría».
- Qué está mal: el propio art. 12 permite que una organización **no** tenga una política suya. El 12.2 (último inciso)
  deja que entidades del sector público institucional queden incluidas en la política de la Administración de la que
  dependen, y el 12.5, que es justo la respuesta de la pregunta 3, deja a los municipios usar una política común
  elaborada por otra entidad. Decir «la suya» y, un minuto después, dar por buena la política común es contradictorio. Lo
  que sí es cierto, y es lo que la trampa necesita, es que **ninguna categoría libra de tener política**: org.1 «aplica»
  en BÁSICA, MEDIA y ALTA (`dos:191`) y el 12.2 obliga a «contar con» una política.
- Fuente: BOE art. 12.2 y 12.5; `op/op6-m1.ts:103`; `dos:191`.
- Arreglo (mismo número de palabras, aprox.):
  - s06-06: «Toda organización del ámbito tiene que tener una política. Y la norma se acuerda también de las más
    pequeñas.»
  - s07-03: «{trap-3}Librarse por tener sistemas sencillos suena razonable. {rule-c}Pero ninguna categoría libra de tener
    política.»
  - `trapWhy`: «Ninguna categoría libra de tener política: org.1 se aplica también en BÁSICA».

**E2 · MEDIA · pregunta 5 (s11-01 y `scenario`) · el técnico «administra» los sistemas.**
- Qué dice: «Una mancomunidad pequeña tiene un solo técnico, que administra sus sistemas. Quiere nombrarlo también
  responsable de la seguridad.»
- Qué está mal: el 13.3 separa al responsable de la seguridad del **responsable del sistema**. Un administrador puede
  ser solo un delegado del responsable del sistema (art. 13.2.d: «pudiendo delegar en administradores u operadores»),
  y entonces el 13.3, tal cual, no se aplicaría a esa persona. Quien conozca el 13.2.d puede dudar de la premisa. Hay que
  decir que el técnico **es** el responsable del sistema.
- Fuente: BOE art. 13.2.d y 13.3; `op/op6-m1.ts:131`.
- Arreglo:
  - `scenario`: «Una mancomunidad pequeña, que no es el Consorcio, tiene un solo técnico, que es el responsable de sus
    sistemas. Quiere nombrarlo también responsable de la seguridad.»
  - s11-01: «… Una mancomunidad pequeña tiene un solo técnico, que es el responsable de sus sistemas. Quiere que lo sea
    también de la seguridad. ¿Puede?» (+1 palabra).

**E3 · BAJA · s02-07 · «su análisis de riesgos».**
- Qué dice: «Si su análisis de riesgos pide medidas más exigentes, prevalecen esas.»
- Qué está mal: el sistema tiene también el análisis de riesgos del propio ENS (art. 14). «Su» se puede oír como ese, y
  entonces la frase no dice nada. El art. 3 habla del análisis del art. 24 del RGPD, que hace el responsable o encargado
  del tratamiento.
- Fuente: BOE art. 3.2-3.3; `op/op6-m1.ts:28`.
- Arreglo: «Si el análisis de riesgos de esos datos pide medidas más exigentes, prevalecen esas.» (+1 palabra).

**E4 · BAJA · s04-08 y goal de s04 · las medidas «según la categoría».**
- Qué dice: voz «Con las medidas del anexo dos, según la categoría del sistema.»; rótulo «art. 28 · se cumplen con las
  medidas del anexo II, según la categoría».
- Qué está mal: es una simplificación que la lección hace igual (`op/op6-m1.ts:103`), pero el art. 28.1 añade los
  activos y las decisiones sobre los riesgos, y muchas medidas van por el **nivel de una dimensión**, no por la
  categoría. `categoria-arcedo` (s11-01) lo dice bien («unas van por la categoría, y otras, por el nivel de una
  dimensión»), y los dos vídeos van seguidos.
- Fuente: BOE art. 28.1; `dos:97`, `dos:174-176`; `op/op6-m2.ts:193`.
- Arreglo: voz «Con las medidas del anexo dos, según la categoría y los niveles del sistema.» (+3 palabras); rótulo
  «art. 28 · se cumplen con las medidas del anexo II, según los activos, la categoría y los riesgos».

**E5 · BAJA · goal de s07 (`rule-c`) · la condición del 12.5.**
- Qué dice: «art. 12.5 · los municipios pueden apoyarse en una política común elaborada por la entidad comarcal o
  provincial».
- Qué falta: el BOE añade «que asuma la responsabilidad de la seguridad de la información de los sistemas
  municipales». La lección no lo dice, así que no es un error, pero si alguien busca el artículo verá la condición.
  Solo en pantalla, la voz no cambia.
- Fuente: BOE art. 12.5.
- Arreglo (opcional): «art. 12.5 · los municipios pueden disponer de una política común elaborada por la entidad local
  comarcal o provincial que asuma la seguridad de sus sistemas».

**E6 · BAJA · goal de s10 (`gerencia`) · quién es el responsable del sistema.**
- Qué dice: «Servicio de Informática y Comunicaciones (responsable del sistema)».
- Qué está mal: en el Consorcio el responsable del sistema es la **jefatura** del Servicio, no el Servicio entero
  (`op/op6-m1.ts:140`, `reg` §7b). La propia s08 lo rotula bien.
- Arreglo: «Servicio de Informática y Comunicaciones (su jefatura, responsable del sistema)».

**E7 · BAJA · pregunta 4 (s09-01 y `scenario`) · ¿contrato vigente o nuevo?**
- Qué dice: «El Consorcio le contrata la vigilancia de su red».
- Qué pasa: `op/op6-m6.ts:54` habla del pliego de un «nuevo contrato de vigilancia de la red» (la ficha R21 ya lo
  señala para el §9). La pregunta funciona igual con el contrato nuevo, y así no abre un hueco en el canon.
- Arreglo: `scenario` «El Consorcio adjudica a una empresa el nuevo contrato de vigilancia de su red. No hay ninguna
  causa justificada y documentada para una excepción.»; s09-01 «… El Consorcio adjudica a una empresa el nuevo contrato
  de vigilancia de su red, y no hay causa para una excepción. …» (+3 palabras).

**E8 · BAJA · s12-01 · «a quien le presta servicios».**
- Qué dice: «Obliga al sector público y a quien le presta servicios, con su propia política.»
- Qué falta: el art. 2.3 pide una relación contractual. El rótulo lo dice («privados con contrato»), la voz no.
- Arreglo (opcional): «Obliga al sector público y a quien le presta servicios por contrato, con su propia política.»
  (+2 palabras).

Cuenta de palabras si se aplica todo: +10 aprox. sobre 1203 (la estimación de 547 s queda de sobra dentro de 600).
Si hay que compensar, E8 es prescindible.

---

## categoria-arcedo (op6m2, R22)

**Cálculos rehechos** (Python, con la tabla de `op/op6-m2.ts:130-139`):

```
nóminas: sistema C MEDIO · I MEDIO · T BAJO · A MEDIO · D BAJO -> MEDIA ; dimensiones en MEDIO = 3
nóminas + información nueva con C ALTO: C ALTO · I MEDIO · T BAJO · A MEDIO · D BAJO -> ALTA
web: C — · I BAJO · A BAJO · D BAJO -> BÁSICA
```

Cuadran con s05-06 («tres dimensiones en medio»), la pregunta 4 y la pregunta 2. `op.cont.1` es n.a. con D BAJO y se
exige desde D MEDIO (`dos:228`), como dice s05-07.

**Cotejo con el BOE** (todo correcto salvo lo que va en los hallazgos): cinco dimensiones con sus iniciales (anexo I, 2);
«no se adscribirá a ningún nivel» (anexo I, 3); BAJO limitado, MEDIO grave, ALTO muy grave, con «anulación efectiva» y
«muy grave, e incluso irreparable» (anexo I, 3.a-c); el mayor por dimensión (anexo I, 3, último párrafo); regla de la
categoría (4.1); la categoría no altera las dimensiones que no influyeron (4.2); dos pasos (5); reevaluación
«Anualmente, o siempre que se produzcan modificaciones significativas» (anexo I, 1); auditoría «al menos cada dos años»
y extraordinaria por modificaciones «sustanciales» (art. 31.1); valorar y modificar la valoración (41.1); determinar
(41.2); mínimos, adicionales y DdA firmada por seguridad (28.2); compensatorias «igual o mejor», capítulos II y III,
aprobación formal de seguridad (28.3); perfiles para «determinadas entidades o sectores» y «una concreta categoría»,
validados y publicados por el CCN (art. 30.1 y 30.3); siete propiedades del art. 1. Datos del Consorcio (web, nóminas,
tabla, roles, Unidad bajo la Gerencia): coinciden con `op/op6-m2.ts:124-168` y `reg` §7b.

**Preguntas:** las cinco tienen una sola respuesta defendible. La 4 es el ejemplo del párrafo `op/op6-m2.ts:173` (la
nueva información que obliga a revisar «sin esperar al año»), pero ese párrafo no es un `check` ni un ítem del `quiz`.
La 2 toca lo mismo que el `check` de `op/op6-m2.ts:60-72` en su opción B (información pública: sin nivel, no BAJO) y
que la callout `op/op6-m2.ts:57`, que da literalmente la trampa «un sistema de nivel medio»; no repite ninguno, así que
no pido cambiarla (ver C4 si se quiere separar más).

### Hallazgos

**C1 · MEDIA · s03-03 y goal de s03 (`mid`) · «perjuicio grave, de difícil reparación» es la letra del nivel ALTO para
una persona.**
- Qué dice: voz «Un perjuicio grave, de difícil reparación, es nivel medio. Como que se filtren los importes y las
  cuentas bancarias de cada persona.»; rótulo «MEDIO · perjuicio grave · de difícil reparación».
- Qué está mal: en el anexo I, «de difícil reparación» es el rasgo del MEDIO **para las personas**, pero con perjuicio
  «significativo» (3.b.4.º). El ALTO para las personas es «Causar un perjuicio **grave** a algún individuo, de difícil
  o imposible reparación» (3.c.4.º). La frase de la voz, aplicada a un ejemplo de personas, junta «grave» y «de difícil
  reparación», que es casi literalmente el nivel ALTO. Quien se sepa el anexo verá el cruce, y quien lo aprenda del
  vídeo lo aprenderá mal. La lección lo tiene bien («perjuicio significativo y de difícil reparación», C MEDIO,
  `op/op6-m2.ts:49` y `:124`).
- Fuente: BOE anexo I, 3.b.4.º y 3.c.4.º; `dos:152-153`; `op/op6-m2.ts:48-50`, `:124`.
- Arreglo:
  - Voz: «{mid}Un perjuicio grave es nivel medio. Como que se filtren los importes y las cuentas bancarias de cada
    persona, un daño significativo y difícil de reparar.» (+3 palabras).
  - Rótulo: «MEDIO · perjuicio grave · a una persona: significativo, de difícil reparación».
  - El peldaño ALTO puede seguir como está (s03-04 y su rótulo son correctos).

**C2 · BAJA · s05-03 · «con que una sola información esté en medio».**
- Qué dice: «Con que una sola información esté en medio, esa dimensión está en medio.»
- Qué está mal: la regla del mayor va por informaciones **y servicios**, y si otra información o servicio está en ALTO
  la dimensión queda en ALTO, no en medio. En nóminas la A sube a MEDIO por un **servicio** (cálculo y pago), justo lo
  contrario de lo que dice la frase.
- Fuente: BOE anexo I, 3, último párrafo; tabla `op/op6-m2.ts:130-136`.
- Arreglo: «Con que una sola información o un solo servicio esté en medio, esa dimensión ya no baja de medio.» (+4
  palabras).

**C3 · BAJA · pregunta 1 y `rule-a` · «grave es medio» como regla absoluta.**
- Qué dice: `rule-a` «O sea, limitado es bajo, grave es medio y muy grave es alto.»; `trapWhy` «Grave suena a lo peor,
  pero en el anexo I lo peor es «muy grave»».
- Valoración: correcto, porque es la palabra con la que el anexo encabeza cada nivel y el escenario habla del perjuicio
  al Consorcio con las funciones en marcha (MEDIO, 3.b.1.º). La pregunta tiene una sola respuesta. Solo lo anoto porque,
  con C1 sin arreglar, la regla de s04-03 y el ejemplo de s03-03 se contradirían; con C1 aplicado no hace falta tocar
  nada aquí.

**C4 · BAJA (opcional) · pregunta 2, opción B · solape con el `check` de la lección.**
- Qué dice: «Es de categoría BÁSICA y su confidencialidad tiene nivel BAJO».
- Qué pasa: es el mismo punto que el `check` de `op/op6-m2.ts:60-72` (información pública: «Ninguno», no BAJO). No es
  una repetición del ítem, pero si se quiere que la pregunta pruebe solo el vocabulario, la opción B puede cambiarse por
  «Es de categoría BAJA y su integridad tiene nivel BÁSICO» (dos palabras cruzadas a la vez). Si se cambia, el `why`
  sigue valiendo.

**C5 · BAJA (opcional) · `rule-c` · «Lo que vale cada cosa lo dice su dueño».**
- Qué pasa: enlaza bien con la dueña de la mudanza, pero la norma no habla de dueños sino de responsables de la
  información o del servicio (41.1), y en la pista «propietario» tiene otro sentido (Security+, `data owner`). Si se
  quiere evitar el cruce: «Lo que vale cada cosa lo dice su responsable.» (mismo número de palabras).

Cuenta de palabras si se aplica todo: +7 aprox. sobre 1294 (583,6 s de estimación; con la lectura real de Lidia queda
por debajo de 600). Si hay que compensar, la ficha ya prevé quitar s05-08.

---

## Lo que está bien y no hay que tocar

- **ens-arcedo:** la base legal y la vigencia (s02-01/02); el ámbito y la cadena de suministro con su límite (s02-03 a
  s02-06 y pregunta 1); el mapa del real decreto, la tabla de capítulos y los anexos en orden (s04); la cuenta de la eme
  (pregunta 2, el 25 y la trampa del 33, que el BOE confirma como «Incidentes de seguridad» frente a la capacidad de
  respuesta del capítulo IV); el contenido mínimo de la política con sus seis letras y la aprobación del 12.2 (s06); las
  funciones de los cuatro responsables con el texto del 13.2 (s08); el reparto del 41 y la firma del 28.2 (s08-06); el
  POC del 13.5 y su trampa (pregunta 4); el 13.3 «en ningún sentido» y la excepción «y solo esa» (s10, pregunta 5); la
  tabla y el organigrama del Consorcio. Todas las tarjetas son exactas.
- **categoria-arcedo:** las cinco dimensiones y la trampa de las siete propiedades (s02); los niveles BAJO y ALTO
  (s03-02, s03-04) y la dimensión sin nivel (s03-05); la tabla de nóminas, la regla de los dos pasos y el resultado MEDIA
  con tres dimensiones en MEDIO (s05); la D que sigue en BAJO y el `op.cont.1` n.a. (s05-07); las preguntas 1 a 5 con
  sus respuestas y trampas; el reparto del 41 (valorar y modificar, determinar) y el 13.3 en el Consorcio (s07, s08);
  los dos relojes, anual o por modificaciones significativas frente a la auditoría de dos años, con «significativas» y
  «sustanciales» bien separadas (s09); mínimos, adicionales, compensatorias, DdA y perfiles del art. 30 (s11). Todas las
  tarjetas son exactas.
