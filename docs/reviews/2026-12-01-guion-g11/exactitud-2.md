# Segunda pasada de exactitud · G11 `fuentes-analista` (s1m6) · 01-12-2026

Revisor de solo lectura, centrado en lo que cambió tras `exactitud.md` y `naturalidad.md` (ficha, «Revisiones aplicadas» y «No
aplicado», `G11-fuentes-analista.md:336-388`). Se leyeron enteros `narration.json` y `storyboard.json`, la lección `src/data/s1-m6.ts`,
el banco `src/data/gcti-bank/s1.ts` (los 44 enunciados con su clave), `placement-gcti-s1.ts`, los quizzes y checks de `s1-m1.ts`…`s1-m5.ts`
(en particular `s1-m5.ts:310-321` y `s1m5q11`) y el canon `velvet-cicada.md` §5 puntos 1 y 19 y §7 V8 y V13. No se ejecutó
`build-timeline`.

**Comprobaciones mecánicas (por script, sin escribir nada):**
- **Cues:** las 11 escenas tienen todos sus `requiredCues` en narration, en el mismo orden, y ningún cue sobrante (los `sfx` usan cues
  que también están en el storyboard).
- **Tarjetas:** 5, de 48 a 55 caracteres; cada `exam.at` está en su propio segmento. **Pausas:** 47 y 46. Coincide con la ficha (`:418-419`).
- **Palabras por escena:** dentro de ±5 del `wordBudget` (s08 es la más larga: 145 / 140).

---

## BLOQUEA

Ninguno.

## MEDIA

### 1 · La tarjeta de `s04-04` es falsa dicha así, en absoluto

- **Qué dice:** «IP compartida: hablar con ella no es hablar con el C2».
- **Qué falla:** dicho sin matiz, también vale para `ENG-WS-041`, que **sí** hablaba con el C2 por esa IP (`s04-01`, lección `:128`). La
  lección dice «no tiene por qué» (`:128`) y la voz también («No tiene por qué», `s04-04`), y el rótulo del storyboard ya lo dice bien.
  La tarjeta es lo que se queda en pantalla 5 s y pierde el matiz.
- **No es clave de ningún ítem** (comprobado contra el banco, el placement y los quizzes y checks de s1m1–s1m6; `gb-s1-003` trata de los
  flujos, pero su clave es «hubo una transferencia grande a esa IP»).
- **Texto propuesto:** «IP compartida: hablar con ella no prueba hablar con el C2» (57 caracteres).

### 2 · `s08-07`: «sincronizas los relojes» justo después de «mira si iban en hora»

- **Qué dice:** «O sea, que antes de montar una línea de tiempo, sincronizas los relojes y lo pasas todo a UTC.»
- **Qué falla:** el «o sea» nuevo (naturalidad B7) y la segunda persona convierten la práctica preventiva de `:248` en la conclusión del
  caso de Meridian, cuyos datos ya están registrados: los relojes de unos logs ya escritos no se sincronizan, se comprueban. Además choca con
  `s08-05` («ver… si sus relojes iban en hora»), dos frases antes. Es lo que el hallazgo 10 de la primera pasada dejaba en «se sincronizan»
  impersonal; con «o sea» y «sincronizas» ya no se lee como norma general.
- **La lección da la palabra exacta:** la nota de examen dice «lo **primero** es comprobar sincronización de relojes y zona horaria» (`:260`),
  y esa es la clave de `s1m6q10` solo en voz, que no cuenta para la regla de las tarjetas.
- **Texto propuesto (±0 palabras):** «O sea, que antes de montar una línea de tiempo, compruebas los relojes y lo pasas todo a UTC.»
- **Storyboard s08, cierre (`utc`):** cambiar «los relojes se sincronizan y todo pasa a «UTC»» por «relojes comprobados · todo a «UTC»».

## BAJA

### 3 · Storyboard s07: el rótulo de `live` repite la frase que se corrigió en la voz

- **Qué dice:** «la capa volátil se ilumina como una foto instantánea, «lo que pasa ahora · no se guarda solo»».
- **Qué falla:** es la idea que el hallazgo 9 quitó de la voz («no se guarda sola en ningún sitio» → «no queda escrita en el disco», `s07-02`),
  porque el EDR sí guarda fuera parte de esa foto (`s06-02`, `:281`). La pantalla no se actualizó.
- **Texto propuesto:** «lo que pasa ahora · no queda en el disco».

### 4 · `s07-05` perdió el «suele»

- **Qué dice:** «En un equipo encendido se recoge primero, memoria, conexiones y procesos. Y el disco, después.»
- **Qué falla:** la primera pasada daba por bueno que la voz dijera «suele», como la lección (`:328`, «suelen ir **primero**») y la
  explicación de `s1m6q12` («usually gets priority»). Con la reescritura (naturalidad M10) quedó tajante.
- **Texto propuesto (±0 palabras):** «En un equipo encendido suele recogerse primero, memoria, conexiones y procesos. Y el disco, después.»

### 5 · `s09-06`: «ya no queda nada que buscar» dice más que la lección

- **Qué dice:** «Del final de febrero al dos de abril, ya no queda nada que buscar.»
- **Qué falla:** lo perdido es la telemetría retenida, no todo. Lo guardado con el caso del 02-03 sigue ahí, y el correo de ese día lleva
  precisamente `mx1.cdn-sync-status.example` en `Return-Path` y `Received` (canon §7 V13; `src/data/s2.ts:70-72`), es decir, el dominio
  que se busca. La pantalla ya lo matiza («sin telemetría retenida» y «lo guardado con el caso del 02-03 va aparte»), pero la voz dice
  lo contrario de esa nota. La frase anterior, «no queda ninguna fuente interna», era literal de `:96`; la nueva no lo es.
- **Texto propuesto (±0 palabras):** «Del final de febrero al dos de abril, ya no queda telemetría que buscar.»
  - Si «telemetría» no gusta en voz: «…ya no queda ningún registro que buscar» (+1).

### 6 · Storyboard s09: el orden de `keep` no es el de la voz

- **Qué dice:** «El extracto vuelve (`keep` y la frase siguiente): la web de un banco genérico…; luego las retenciones del CMF…, con la
  tarjeta…».
- **Qué falla:** en la voz, `keep` cae en «En Meridian, el EDR guarda noventa días…» (`s09-02`) y la web del banco llega en la frase
  siguiente (`s09-03`). Tal como está, la tarjeta de retención saldría sobre la imagen del banco y los 90/30 días llegarían tarde.
- **Texto propuesto:** «`keep`: las retenciones del CMF de Meridian, «EDR · 90 días» y «proxy / netflow · 30 días», con la tarjeta…; en la
  frase siguiente, el extracto vuelve como la web de un banco genérico que no enseña movimientos de hace años».

### 7 · Storyboard s06: la definición del EDR en pantalla dice «todos los endpoints»

- **Qué dice:** «recoge de forma continua de todos los endpoints…», con la fuente «descripción genérica de un fabricante (IBM)».
- **Qué falla:** es literal de `:281`, pero la voz dice «cada equipo donde está instalado» (`s06-02`) y la tabla de la lección pone como
  límite «equipos sin agente» (`:89`). «Todos los endpoints» en pantalla es justo el distractor de `s1m6q3` (EDR = todos los equipos).
- **Texto propuesto:** dejar la cita y añadir debajo, pequeño: «solo donde está instalado el agente».

---

## Lo que se comprobó y está bien (sin hallazgo)

- **Las otras cuatro tarjetas nuevas son verdaderas y ninguna es la clave (ni una paráfrasis de la clave) de un ítem de s1:**
  - `s02-08` «Ciclo del indicador: revealed, matured, utilized»: `gb-s1-001` pide reconocer **matured** en un caso (consulta guardada y aún sin
    lanzar); el orden solo no lo contesta. Ningún ítem pregunta el orden.
  - `s08-01` «SIEM: filtrar, agregar y normalizar a un formato común»: `gb-s1-007` tiene las tres como opciones y pide distinguir la agregación
    por su definición; la lista no la da. `s1m4q12` (formatos y hora local) tiene como clave una categoría de JP 2-0, no esto.
  - `s09-02` «Retención en Meridian: EDR 90 días · proxy y flujos, 30»: son datos del caso. En `s1m6q4` y `s1m5q11` van en el enunciado, y en
    `s1m6q3` y el check de s1m5 (`s1-m5.ts:321`) solo en la explicación.
  - `s10-02` «Cada fuente registra una parte: elígela por la pregunta» (`:19`): no nombra ninguna fuente, así que no da la clave del check de
    s1m5 (EDR, `s1-m5.ts:310-321`) ni de `s1m6q3`, `q7` u `q8`.
- **Textos nuevos o reescritos, contra la lección y el dosier:** «una dirección de correo» (`s02-03`, `:37`); «puede apuntar» de Sysmon
  (`s05-05`, `:175`); «el tipo dice cómo se obtiene…» (`s02-08`, `:38`); «el punto de la red donde se recoge» (`s03-05`, `:122`); «el estándar
  de internet» (`s03-06`, STD 77); «no queda escrita en el disco» (`s07-02`, `:334`); «el dos de julio» (`s09-04`, `:96`); «la propia estación»
  y «el SOC vio después» (`s01-03`, `:25`); «Era un beacon» en pasado (`s01-01`); el EDR como «software de seguridad del principio» (`s06-02`);
  «tras qué cadena de procesos» (`s06-03`, `:287`); «hay cosas que vienen apagadas» (`s06-05`, `:298`); el correo «a las 09:41, hora UTC» y la
  cadena «sin zona» (`s08-03`, `:254`; canon §7 V13: `09:41:07 +0000`), sin minutos entre ambos; «Ese plazo es la retención» (`s09-03`).
  Ninguno depende de ítems [H] (§4.6 del mapa no tiene ninguno).
- **Escena s06 (canon §5 puntos 1 y 19):** la cadena sale como caso de `ENG-WS-041` el 02-03, «sin nombre de fichero (no se rotula `winhlp.exe`),
  sin hash y sin rótulos como «patrón», «TTP del grupo» o «como siempre»; nunca «el PowerShell lo escribió»». La caja dice «ejecutable escrito en
  `C:\ProgramData`», en pasiva, que no toma partido en el punto 19. s02 también va sin nombre de fichero y con el hash «sin valor». Nada del
  dosier de BROKEN CHAIN ni de FIRST LIGHT.
- **Recortes de la ficha** (`:376-377`): ninguno dejó una frase falsa. Sin «No son lo mismo», la diferencia NetFlow/IPFIX sigue en voz
  («el formato de un fabricante» frente a «el estándar de internet») y en pantalla (el «≠»).

## Duración

Los cambios de voz propuestos (2, 4 y 5) son de ±0 palabras. Las tarjetas y el storyboard no cambian la voz.

## Recuento

- **BLOQUEA: 0.**
- **MEDIA: 2.** Tarjeta de `s04-04` en absoluto; «sincronizas los relojes» en `s08-07` (con su rótulo).
- **BAJA: 5.** Rótulo `live` de s07; «suele» en `s07-05`; «nada que buscar» en `s09-06`; orden de `keep` en s09; «todos los endpoints» en s06.
