# Revisión de exactitud · G11 `fuentes-analista` (s1m6) · 01-12-2026

Revisor de solo lectura. Se contrastaron `video/fuentes-analista/narration.json` y `storyboard.json` (versión de las 20:29,
md5 `16d3dd05…` y `e67f70a6…`), `video.json`, `lexicon.json` y la ficha `docs/superpowers/plans/fichas-gcti/G11-fuentes-analista.md`
con lo siguiente:
- la lección entera, `src/data/s1-m6.ts`;
- el mapa `docs/superpowers/plans/2026-11-30-gcti-mapa-objetivos.md` (§4.6 `:194-218`; regla [H] `:82-84`; dominio `:86-88`);
- el dosier `docs/superpowers/sources/2026-11-30-gcti-fuentes.md` ([F8], [F11]–[F19], [F23], [F24]);
- el canon `docs/superpowers/canon/velvet-cicada.md` (§2, §3, §4, §5 puntos 1, 3, 5, 12 y 19, §7 V8 y V13);
- `src/data/course-gcti.ts:15-41`;
- `src/data/s3.ts:60-72`;
- el quiz y los checks de s1m6, el banco `src/data/gcti-bank/s1.ts` (leídos enteros los ítems 001–012, 034 y 035) y `src/data/placement-gcti-s1.ts`.

**Comprobaciones mecánicas (por script):**
- **Tarjetas:** 7, de 52 a 57 caracteres; **pausas para pensar:** 2, de 47 y 46; **mensajes:** 3, de 68, 64 y 66. Todo dentro de los límites del perfil.
- **Estimación:** `build-timeline --estimate` da **561,2 s**, con 1.256 palabras en 60 segmentos.
- **Fugas:** `VC`, plantillas, `winhlp`, E7, `MER-2026`, PDB, GLASS VIPER, `kazuo`, Orbital, «tres minutos» y «hoy» solo salen dentro de
  negaciones o de preguntas abiertas del storyboard. El «Hoy» de `s01-04` es «hoy ves…».
- **Mensajes de EMBER FOX:** ninguno repite los nueve de G01–G03. Los tres tutean y ninguno dice «analista».
- **Ítems [H]:** ninguno. §4.6 del mapa no marca ninguna fila con [H], así que ninguna tarjeta ni afirmación tajante depende de uno.
- **«Requirements» en las tarjetas y en la tarjeta final:** es correcto. El mapa fija ese dominio para todo s1, también s1m6, con
  `objectiveIds: ['GCTI-5']` (`:86-88`). No es un hallazgo.

**Efecto secundario de esta revisión, ya deshecho.** `--estimate` escribió `video/fuentes-analista/src/timeline.json`,
`video/fuentes-analista/public/sfx/*` y `public/videos/fuentes-analista-{transcript.txt,captions.vtt}`. Antes de la ejecución la
carpeta solo tenía los cuatro JSON. Los borré todos, y `git status` vuelve a estar como antes. Son ficheros que se regeneran.

**Números rehechos (script con `node -e`):**
- **Retención desde el 2026-07-02:** 90 días atrás da el **2026-04-03** y 30 días atrás, el **2026-06-02**. Coincide con `s09-05`,
  con la lección (`:96`) y con la pantalla de V8.
- **El hueco:** va del 27-02 al 02-04, 35 días con los dos extremos incluidos. Entre el registro del dominio y el 02-07 hay 125 días.
- **Correo frente a cadena:** el correo es de las 09:41:07Z (`src/data/s2.ts:72`) y la cadena empieza a las 09:44:12, sin zona.
  | Si la cadena estuviera en… | Diferencia con el correo |
  |---|---|
  | UTC | +3 min 05 s |
  | UTC+1 | −56 min 55 s: la cadena quedaría **antes** del correo y el orden se invertiría |
  | UTC+2 | −1 h 57 min |
  | UTC−5 | +5 h 03 min |
  | UTC−8 | +8 h 03 min |

  El vídeo hace bien en no dar ningún número. Solo el signo ya depende de la zona.
- **Marcas de tiempo de los logs de s05 («otro caso»):** la de Squid, `1731398440.512`, es 2024-11-12 08:00:40.512Z; la de Zeek,
  `1731398431.20`, es 08:00:31.2Z del mismo día. El orden DNS → HTTP es coherente. Si la escena descodifica la marca en pantalla,
  tiene que poner esa fecha de 2024 y no una de 2026.

---

## BLOQUEA

### 1 · Dos tarjetas son, palabra por palabra, la clave de una pregunta del quiz

- **Segmentos:** `s02-06` y `s05-05`.
- **La prueba aplicada:** se pone cada tarjeta junto al enunciado y la clave de su ítem más cercano, y se mira si la tarjeta sola basta
  para contestarlo. Que una tarjeta resuma una nota de examen no basta para suspenderla: lo que cuenta es si encaja con el par
  «enunciado → clave» de un ítem concreto.

| Tarjeta | Ítem | ¿La tarjeta sola lo responde? |
|---|---|---|
| «Hash y regex: computed. Behavioral: hechos con lógica» | `s1m6q1` (`s1-m6.ts:363-368`): ¿qué tipo de indicador es una regex? → Computed (también `s1m6q2`, elementos 2 y 3) | Sí: el objeto y la clave coinciden |
| «DNS: qué equipo buscó el nombre. Sysmon 22: qué proceso» | `s1m6q8` (`:476-486`): ¿qué fuente da el programa que hizo la consulta? → Sysmon event 22 | Sí: el objeto y la clave coinciden |

- **Qué falla:** la regla del encargo dice que las tarjetas no pueden copiar ni parafrasear un check o una pregunta del quiz. Estas dos
  son la clave de su ítem en castellano.
- **Ninguna enseña nada falso.** El problema es solo la regla de los ítems.
- **Textos propuestos** (cumplen la prueba y el límite de 58 caracteres):
  - `s02`: «Ciclo del indicador: revealed, matured, utilized» (48), con `exam.at` en `cycle`.
    - Cerca está `gb-s1-001`, pero ese ítem pide aplicar la definición de matured a un caso; el orden solo no basta para contestarlo.
  - `s05`: quitar la tarjeta.
    - Todas las reglas de la escena son la clave de algún ítem: proxy de dos conexiones (check `:184`), URL (`s1m6q7`), lo que no
      cruza el proxy (`gb-s1-004`), TLS sin descifrar (`gb-s1-010`), DNS (`gb-s1-035`) y Sysmon 22 (`s1m6q8`).
    - La idea de la tarjeta la repite la de `s10-02` (ver el hallazgo 2).
    - Sin ella quedan 6 tarjetas, dentro del perfil (5–8).
- **Fuentes:** el encargo; la ficha `:119-131`; `s1-m6.ts:357-550`; `gcti-bank/s1.ts:10-200`, `:562-577`.

---

## MEDIA

### 2 · Las otras cinco tarjetas dicen la regla que una pregunta del quiz tiene como clave

| Tarjeta | Ítem más cercano |
|---|---|
| «Flujo típico: quién, con quién, cuándo, puerto y cuánto» (`s03-03`) | `s1m6q5` (`:426-436`) |
| «Equipo encendido: primero lo volátil, luego el disco» (`s07-05`) | `s1m6q12` (`:539-549`) |
| «Línea de tiempo: relojes sincronizados y todo en UTC» (`s08-07`) | `s1m6q10` (`:505-515`) |
| «Fuera de la retención: «sin datos», nunca «sin actividad»» (`s09-07`) | `s1m6q4` (`:409-419`); para la clave hacen falta además las fechas |
| «Red: qué equipos hablaron. Host: qué proceso lo hizo» (`s10-02`) | `s1m6q3` (`:392-402`) |

- **Qué falla:** ninguna copia el enunciado ni las opciones. Pero cada una resume una nota de examen (`:134`, `:340`, `:248`, `:102`) que
  una pregunta tiene como clave.
- **Es lo que pasa con cualquier tarjeta de esta lección:** las doce preguntas cubren todas sus notas de examen.
- **El precedente es G10:** sus tarjetas siguen a propósito las preguntas de la lección (ficha de G10, `:93-94`). Esta misma lectura es la
  pregunta 10 de la ficha de G11, que Lidia aún no ha contestado.
- **Además, la de `s10-02` repite la idea de la de `s05-05`.**
- **Ninguna enseña nada falso.**
- **Propuesta:** que Lidia conteste la pregunta 10 antes de congelar.
  - **(a) Vale la lectura de G10:** se quedan las cinco y se deja escrito en la ficha.
  - **(b) Regla estricta:** se cambian por datos que ningún ítem tiene como clave (las cinco son correctas y caben en 58 caracteres):

| Escena (cue) | Tarjeta | Caracteres | Notas |
|---|---|---|---|
| `s04` (`shared`) | «IP compartida: hablar con ella no es hablar con el C2» | 53 | Ningún ítem lo usa (ficha `:149-151`). Sustituye a la tarjeta de s03 |
| `s06` (`edr`) | «EDR: procesos y conexiones de los equipos con agente» | 52 | Dice «con agente» para no enseñar el distractor de `s1m6q3` (EDR = todo equipo; `:89`) |
| `s08` (`siem`) | «SIEM: filtrar, agregar y normalizar a un formato común» | 54 | `gb-s1-007` pide reconocer la agregación por su definición; la lista sola no la da. `exam.at` pasa a `siem` |
| `s09` (`keep`) | «Retención en Meridian: EDR 90 días; proxy y flujos, 30» | 54 | Es un dato del caso, no materia de examen; en `s1m6q4` son datos del enunciado |

  - Con la opción (b) y el hallazgo 1 quedan 5 tarjetas (ciclo, IP compartida, EDR, SIEM y retención), el mínimo del perfil. La voz no
    cambia.

### 3 · `s02-03` dice «un correo» donde la lección dice «dirección de correo»

- **Qué dice:** «…como la IP del servidor o un correo. Son los atomic.»
- **Qué falla:** el indicador atomic del artículo es la **dirección** de correo. Así lo dicen la tabla de la lección (`s1-m6.ts:37`), el
  check (`:59-71`, clave «The email address…») y el dosier ([F8]). «Un correo» se entiende sobre todo como el mensaje, y un mensaje
  sí se puede descomponer: remitente, asunto, adjunto. La pantalla dice bien «dirección de correo», pero la voz enseña otra cosa.
- **Texto propuesto:** «Los primeros no se pueden partir sin que pierdan el sentido, como la IP del servidor o una dirección de correo.
  Son los atomic.» (+2 palabras)

### 4 · `s05-05` contradice `s06-04` sobre qué apunta Sysmon

- **Qué dice:** «Allí, una herramienta de Windows llamada Sysmon apunta cada consulta junto al proceso que la hizo.» Y en `s06-04`:
  «Sysmon… solo apunta lo que su configuración le pide».
- **Qué falla:**
  - «Apunta cada consulta» es tajante, y el mismo vídeo dice después que depende de la configuración.
  - La lección condiciona el evento 22: «si ese equipo registra el evento 22» (`:175`), y Sysmon registra «lo que su configuración le
    pide» (`:291`; [F14]).
  - «Herramienta de Windows» además suena a algo que viene con el sistema. La lección dice «servicio y controlador de Windows» de
    Microsoft Sysinternals (`:291`), y [F14] lo describe como una herramienta de Sysinternals.
- **Texto propuesto:** «Para eso hay que bajar al equipo. Allí, una herramienta para Windows llamada Sysmon puede apuntar cada consulta
  junto al proceso que la hizo. Es su evento veintidós.» (+1 palabra)

---

## BAJA

### 5 · El rótulo del hueco en s09 frente a los datos del 02-03 que el vídeo ya enseñó

- **Qué dice:** `s09-06`, «Y del final de febrero al dos de abril, no queda ninguna fuente interna», y el rótulo del `gap`, «ninguna fuente
  interna».
- **Qué falla:**
  - El mismo vídeo cuenta que el EDR registró la cadena del 02-03 (`s01-03`, la escena s06) y enseña el correo de las 09:41 de ese día
    (`s08-03`). Las dos cosas caen dentro del hueco.
  - El dominio que se busca es el relay de ese correo (canon §3; `src/data/s2.ts:70-72`).
  - V8 ya dejó en pantalla «incidente propio · correo del 02-03» en el mismo nodo (canon §7 V8).
  - Lo que se ha perdido es la telemetría que se puede buscar, no lo que se guardó con el incidente.
- **Por qué no se toca la voz:** copia literalmente la lección (`:96`) y la explicación de `s1m6q4`. La tensión es de la lección (`:25`
  frente a `:96`).
- **Texto propuesto:**
  - rótulo del `gap`: «sin telemetría retenida»;
  - una nota pequeña: «lo guardado con el caso del 02-03 va aparte».
- **Para la lección:** en `:96`, «ninguna fuente interna conserva telemetría de ese periodo».

### 6 · `s02-08`: «O sea» enlaza el tipo con el ciclo, y «cómo está hecho» es vago

- **Qué dice:** «En inglés, revealed, matured y utilized. O sea, que el tipo lo marca cómo está hecho el indicador, no lo que parece
  describir.»
- **Qué falla:**
  - El «o sea» presenta la regla del tipo como si saliera del ciclo, y no sale de ahí.
  - «Cómo está hecho» sirve mal para el atomic, que se define por no poder partirse (ficha, glosa a).
  - La nota de la lección habla de cómo se **obtiene**: «se obtiene calculándolo» (`:38`, `:56`).
- **Texto propuesto:** «En inglés, revealed, matured y utilized. Y el tipo lo marca cómo se obtiene el indicador, no lo que parece
  describir.» (−2 palabras)

### 7 · `s03-05`: «ese punto de la red» no tiene antecedente

- **Qué dice:** «…cuyo tráfico cruza ese punto de la red…»
- **Qué falla:** la voz no ha hablado antes de ningún punto. La lección dice «el punto de observación» (`:122`).
- **Texto propuesto:** «A cambio, sale barato de guardar. Y ve a todos los equipos cuyo tráfico cruza el punto de la red donde se
  recoge, tengan algo instalado o no.» (+3 palabras)

### 8 · `s03-06`: «el estándar oficial»

- **Qué falla:** RFC 7011 es Standards Track, STD 77 (`:122`; [F12]). «Oficial» no dice de quién. El número STD corresponde a un
  estándar de internet, así que esa es la forma exacta sin nombrar al organismo (punto dudoso 4 de la ficha).
- **Texto propuesto:** «…e IPFIX, el estándar de internet. No son lo mismo.» (+1 palabra)

### 9 · `s07-02`: «no se guarda sola en ningún sitio»

- **Qué falla:** el propio vídeo acaba de contar que el EDR recoge las conexiones y los procesos (`s06-02`; `:281`). Algo de esa foto
  sí queda guardado fuera del equipo. Lo que la lección dice es que solo existe mientras el equipo está encendido (`:334`; [F17]).
- **Texto propuesto:** «Es la foto de lo que pasa en ese momento, y no queda escrita en el disco.» (−1 palabra)

### 10 · `s08-07`: «se sincronizan los relojes», dicho justo después del caso de Meridian

- **Qué falla:** la frase es correcta como práctica preventiva (`:248`; [F16]). Pero viene tras unos datos ya registrados (`s08-05`), y
  los relojes no se pueden sincronizar a posteriori: ahí se mide y se corrige el desfase.
- **Recomendación:** dejar la frase como está, porque es literal de `:248` y de [F16]. La tarjeta tampoco cambia.
- **Alternativa, si se quiere cubrir el caso de datos ya registrados:** «Por eso, antes de montar una línea de tiempo, se corrigen los
  desfases y todo se pasa a UTC.» (19 palabras frente a 19, ±0).
  - Ojo: «corregir los desfases» no está en la lección ni en [F16]; es una glosa.

### 11 · `s09-04`: la voz no dice el día de julio

- **Qué falla:** `s09-05` da el 3 de abril y el 2 de junio, que salen de contar 90 y 30 días hacia atrás desde el **2 de julio**. Ese
  día solo aparece en pantalla, así que quien solo escucha no puede comprobar las fechas (`:96`).
- **Texto propuesto:** «Meses después, el dos de julio, llega un aviso sobre un dominio registrado a finales de febrero, y lo buscas
  hacia atrás.» (+2 palabras)

### 12 · Storyboard de s06: cerrar las preguntas abiertas sobre `winhlp.exe` y el dosier de BROKEN CHAIN

- **Qué dice:** el `goal` de `only-host` remite a «preguntas abiertas de la ficha sobre… si se rotula `winhlp.exe`».
- **Qué falla:** una instrucción abierta para quien monte la escena.
- **Veredicto sobre `winhlp.exe`:** no rotularlo. Hay cuatro motivos:
  - el canon §5 punto 1 enfrenta dos ficheros: `winhlp.exe` el 2-3 y `UpdSvc\updsvc.exe` el 5-3, que es lo que vio el SOC en E7 según V3;
  - el punto 19 deja abierto qué proceso escribe `winhlp.exe`, y V13 no lo dice en voz;
  - V14 decidió que el dato de que `winhlp.exe` lleva la ruta del PDB es solo para el registro y no sale nunca en pantalla ni en voz,
    por el dosier de BROKEN CHAIN (canon §3 «Capacidades», `velvet-cicada.md:163`). Rotular el nombre del fichero acerca la escena a ese
    dato;
  - la escena s02 ya va «sin nombre de fichero».
- **Veredicto sobre BROKEN CHAIN** (`course-gcti.ts:40`): enseñar la cadena de **un solo equipo** no destripa nada. Ya está en la
  lección de S1 (`:50` y `:287`) y en V13. El dosier desbloquea otra cosa: que esos TTP se repiten en los playbooks («LNK →
  PowerShell → loader propio» como patrón) y que hay un PDB en tres muestras. Nada de eso está ni en la voz ni en el storyboard.
- **Texto propuesto para el goal:** «…tarea programada · primer beacon» (s1-m6.ts:287), **sin nombre de fichero ni hash y sin rótulos
  como "patrón", "TTP del grupo" o "como siempre"; nunca "el PowerShell lo escribió"**.
- **FIRST LIGHT:** nada del dosier (plantillas, lista de objetivos, «VC») sale fuera de las negaciones del storyboard.

### 13 · La lección se contradice sobre si los flujos llevan contenido

Se señala aquí aunque se arregla en la lección, no en el guion.
- **`s1-m6.ts:348`** («Lo esencial»): «Flujos: quién, con quién, cuándo, puerto y cuánto; **nunca contenido**».
- **`s1-m6.ts:122`**: «IPFIX tiene elementos opcionales que pueden llevar trozos del paquete o el host y la ruta HTTP (… IE 314 y
  460–461)».
- **La tabla de `:83`:** «Normalmente, contenido, URL y nombre de dominio».
- **El dosier:** [F12] dice que «IPFIX nunca lleva contenido» **no** se puede afirmar con esa fuente, y [F23] documenta los IE 314,
  315, 460 y 461.

El guion acierta: dice «normalmente», «un flujo típico» y «un flujo normal» (`s03-04`, tarjeta de `s03-03`, `s10-03`), y el storyboard
de s10 pide explícitamente «sin «nunca»».

- **Texto propuesto para `:348`:** «**Flujos**: quién, con quién, cuándo, puerto y cuánto; normalmente sin contenido.…»

**De paso, otras dos frases de la lección:**
- `:287` dice que `winhlp.exe` es «el ejecutable que escribió el PowerShell», lo que toma partido por la versión de s2m1 en un punto que el canon
  §5 punto 19 deja abierto (el árbol de s2m5 incluye `wcssvc.exe`). Propuesta: «el ejecutable escrito en `C:\ProgramData`».
- `:25` frente a `:96`: ver el hallazgo 5.

### 14 · La ficha: falta un ítem en la tabla de mensajes y tarjetas, y una nota sobre s05

- **El mensaje de s09** («Si tu búsqueda no encuentra nada, es que no pasó nada») tiene la misma trampa que `gb-s1-034`
  (`gcti-bank/s1.ts:546-561`, «no matching… entries» → cerrar el PIR como «no threat»). La clave de ese ítem es otra (un EEI no cierra
  el PIR), y los mensajes no son tarjetas, así que no hay que cambiar nada. Conviene añadirlo a la tabla de la ficha (`:123-131`)
  para que la lista de coincidencias esté completa.
- **Las marcas de tiempo de s05:** ver «Números rehechos». Si se descodifican en pantalla, la fecha es 2024-11-12.

---

## Lo que se comprobó y está bien (sin hallazgo)

- **Atomic, computed y behavioral, la trampa de la regex y el ciclo** (`s02-01`…`s02-07`): coinciden con `:31-56` y [F8].
  «Madura como búsqueda guardada» sale de la lista «firma, regla, consulta» de `:44`.
- **Flujos** (`s03-01`…`s03-04`, `s04-01`…`s04-05`): coinciden con `:108`, `:122`, `:128` y `:134`.
- **El hosting compartido** con «miles» de dominios: coincide con `:128` y con el canon §3, unos 14.000. El punto §5.12 («hundreds»)
  no se toca.
- **Los tiempos relativos** del storyboard de s04 (+0, +61 y +118 s) van rotulados como ejemplo ilustrativo y encajan con «60 s con
  jitter» (canon §5 punto 3).
- **Proxy, CONNECT y DNS** (`s05-01`…`s05-04`): coinciden con `:150`, `:154` y `:169`, [F16], [F17] y [F24].
- **EDR, Sysmon 3 apagado por defecto y 4688 vacío salvo política** (`s06-02`…`s06-06`): coinciden con `:281`, `:298` y `:306`, [F14],
  [F15] y [F19].
- **Datos volátiles** (`s07-03`…`s07-05`): coinciden con `:328`, `:334` y `:340` y [F17]. La voz dice «suele», como la fuente.
- **SIEM y relojes** (`s08-01`…`s08-06`): coinciden con `:244`, `:248` y `:254` y [F16]. El ejemplo del storyboard (A parece 45 s antes y
  ocurrió 2 min después) es el de [F16]. **No se da ningún número de minutos** entre el correo y la cadena (canon §7 V13). Si se
  enseñan las horas de V13 rotuladas «sin zona», la tabla de desfases de arriba confirma que la pregunta no tiene respuesta numérica.
- **Retención** (`s09-02`, `s09-05`, `s09-07`): coincide con `:25`, `:96` y `:102` y con `src/data/s3.ts:68-69`.
- **El gancho** (`s01-01`…`s01-03`): coincide con `:25` y con el canon §2 y §3; el beacon va en pasado.
- **El examen y el cierre** (`s10-01`…`s11-04`): coinciden con `:80-102` y `:181`. Las «doce preguntas» son las 12 del quiz (`:357-550`).

## Duración

Cambios de voz propuestos (contados por script):

| Hallazgo | Cambio |
|---|---|
| 3 | +2 palabras |
| 4 | +1 |
| 6 | −2 |
| 7 | +3 |
| 8 | +1 |
| 9 | −1 |
| 11 | +2 |

Neto: **+6 palabras**, unos **2 s a 2,7 palabras/s**. La estimación pasaría de 561,2 s a unos **563 s**, por debajo del tope de 600 del
perfil.
- El hallazgo 10 recomienda no tocar la voz; su alternativa es ±0.
- Los hallazgos 1, 2 y 5 solo cambian tarjetas o pantalla.

## Recuento

- **BLOQUEA: 1.** Las tarjetas de `s02-06` y `s05-05` son, palabra por palabra, la clave de `s1m6q1` y `s1m6q8`.
- **MEDIA: 3.**
  - las otras cinco tarjetas dicen reglas que son clave del quiz (decide la pregunta 10 de la ficha; el precedente es G10);
  - «un correo»;
  - «Sysmon apunta cada consulta».
- **BAJA: 10.**
  - rótulo del hueco de s09;
  - glosa del tipo;
  - «ese punto»;
  - «estándar oficial»;
  - «no se guarda sola»;
  - «se sincronizan»;
  - el día de julio;
  - cerrar `winhlp.exe` y BROKEN CHAIN en s06;
  - la contradicción de la lección `:348`/`:122` (con `:287` y `:25`/`:96`);
  - notas a la ficha.
- **Ninguna tarjeta enseña nada falso**, no sale nada de los dosieres de FIRST LIGHT ni de BROKEN CHAIN, y no hay ítems [H].
