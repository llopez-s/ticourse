### G11 · s1m6 · Principal · «Las fuentes de datos del analista: qué ve cada una y qué se le escapa»

> **Reescrito y partido en dos el 2026-12-24.** Este apartado manda sobre todo lo que viene debajo. `fuentes-analista` se
> queda con lo que ve cada fuente, siguiendo un beacon; lo volátil, el SIEM, los relojes, los indicadores, la retención y el
> informe pasan a `evidencia-analista` (ficha G12). Guion **sin congelar**. La versión vigente es
> `video/fuentes-analista/narration.json` + `storyboard.json`. Las citas `:N` sin archivo son de `src/data/s1-m6.ts`.

- **Perfil** `principal-yt` · 10 escenas, 5 capítulos, 6 tarjetas («Requirements»), 2 preguntas para pensar, 3 mensajes de
  EMBER FOX · estimación 8:46 (526 s, 1.187 palabras).
- **Hilo:** el CISO pregunta «¿Eso cómo lo sabemos?». Quedan tres huecos (si ha llamado alguien más, qué pidió el programa y
  qué programa fue) y se sigue el beacon por flujos, proxy, DNS y equipo hasta poder contestar con la fuente delante.
- **Imagen:** el extracto del banco, como antes. G12 usa otra, un chat que borra mensajes.
- **Conceptos (5):** el flujo y su ritmo; la IP compartida; el proxy; el DNS; el equipo (EDR, Sysmon y el 4688).

**Qué explica y de dónde sale**

| Escena | Dato | Fuente |
|---|---|---|
| s02 | Lo que se sabe del EDR y del SOC; cada fuente registra una parte | `:19`, `:25` |
| s03 | Campos del flujo, «normalmente» sin contenido, punto de observación, NetFlow v9 e IPFIX | `:83`, `:108`, `:114`, `:122`; dosier F11, F12, F23 |
| s04 | Filas hacia el 443, regularidad, hosting compartido con miles de dominios | `:128` |
| s05 | Dos conexiones, línea de Squid («otro caso»), hora Unix en UTC, `CONNECT` sin ruta | `:150`, `:154`, `:158`, `:164`; dosier F18, F24 |
| s06 | Qué equipo resolvió qué, no qué proceso | `:169` |
| s07 | EDR y cadena de `ENG-WS-041`, como caso de un equipo | `:281`, `:287` |
| s08 | Sysmon no analiza; eventos 22, 11 y 3; el 4688 sin línea de órdenes | `:291`, `:294-302`, `:306` |
| s09 | «¿Algún equipo habló con X?», red; «¿qué proceso?», equipo | `:80-90`, `:102` |

**Tarjetas y su ítem más cercano.** Comprobadas con los quizzes y checks de `s1-m1.ts` a `s1-m6.ts`, `gcti-bank/s1.ts`,
`placement-gcti-s1.ts` y las tarjetas de estudio `fc101`–`fc140`.

| Tarjeta | Lo más cercano | Por qué no es la respuesta |
|---|---|---|
| Cada fuente registra una parte: elígela por la pregunta | `s1m6q3`, `q7`, `q8` | No señala ninguna fuente |
| Observation Point: donde se observan los paquetes | check de IPFIX (`:137-145`) | El check pregunta quién crea y envía los registros, y la clave es Exporter. La tarjeta solo descarta una opción |
| IP compartida: hablar con ella no prueba hablar con el C2 | `gb-s1-003` | Ese ítem va del volumen y del contenido. Ninguno de s1 usa la IP compartida |
| access.log de Squid: la hora, en segundos Unix y en UTC | `s1m6q7`, `s1m6q10` | El primero pide elegir el log del proxy; el segundo, comprobar relojes. Ninguno pregunta el formato de la hora |
| Buscar un nombre en el DNS no prueba que hubo conexión | `s1m6q8`, `gb-s1-035` | Preguntan qué proceso consultó y qué fuente sirve. La idea sale en la explicación de `q8`, no en su respuesta |
| Sysmon 11, FileCreate: fichero creado o sobrescrito | check de Sysmon 3, `gb-s1-009` | El evento 11 es ahí una opción falsa. `fc139` recoge el 1, el 3 y el 22, no el 11 |

La voz sí enseña reglas que contestan ítems, igual que el guion anterior (proxy sin descifrar, Sysmon 22 y 3, 4688, salida
sin proxy de `gb-s1-004`). La regla se aplica a las tarjetas y a las preguntas.

**Preguntas para pensar**

1. «Otro equipo habla con esa IP. ¿Con el atacante?» Es la del guion anterior; ahora la respuesta sigue hasta el paso
   siguiente (mirar el ritmo y buscar el nombre) y se resuelve en el DNS.
2. «Buscó el nombre y no hay conexión. ¿Infectado?» Nueva. Todavía no se sabe: pudo ser el programa del atacante o alguien
   del SOC consultando el dominio. Ningún ítem de s1 la plantea.

**Mensajes.** El de los flujos se conserva con otro texto: «En los flujos sale hasta la página que abrió cada equipo. Y listo.» Hay dos nuevos: «¿No sale en el proxy? Pues ahí no ha salido nadie. Caso
cerrado.» (s05) y «Con un EDR ya lo ves todo. Relájate, que no se te escapa nada.» (s08).

**Deducciones y ejemplos propios** (no están escritos en la lección)

- Un programa que busca actualizaciones también llama con regularidad; una persona navegando, no.
- La impresora como equipo sin agente, y la tienda alojada en la misma IP.
- «Un error de principiante es abrir la herramienta que mejor conoces»: consejo, no dato.
- Con el nombre que deja el proxy o el DNS se separa el dominio del C2 de sus vecinos de IP.
- Alguien del SOC que consulta el dominio y deja rastro en el DNS.

**Para el registro (canon §7, sin tocar).** La pregunta del CISO se mantiene. Los tres huecos son el encargo del vídeo. El
segundo ordenador (s04) y el equipo que buscó el nombre (s06) son supuestos sin nombre. No se dice por dónde salió el beacon
ni si el proxy de Meridian descifra. No se dan resultados. Las notas de canon de G11 que citan «el correo trampa», el equipo
que se apaga y el 2 de julio pasan a G12. Siguen fuera `winhlp.exe`, el hash, los 90 s y los dosieres de los jefes.
La cadena de `ENG-WS-041`, que el 2026-12-01 iba solo en pantalla, ahora también se cuenta en voz (s07), como caso de un equipo
y sin nombrar PowerShell.

**Revisión del 2026-12-24, aplicada.** El proxy va en condicional («si pasó por ahí», «si no lo descifra»), porque el curso no aclara
por dónde salió el beacon. «Mira lo que apuntó el equipo» sustituye a «entra en el equipo». El cierre deja las doce preguntas
para después de G12. Queda como nota, sin voz ni pantalla: con un proxy configurado, el nombre puede resolverlo el proxy, y en
el DNS saldría él y no el equipo.

**Erratas de la lección, para el registro (sin tocar `src/`).** Las cuatro (L1 a L4), con el texto propuesto, están en G12. Las que
afectan a este vídeo son L3 (`:348`) y L4 (`:287`). Al congelar hay que rehacer las citas del canon §5 (puntos 73–78) y §7 a escenas
del guion anterior.

**Para `estado.md` y el inventario (sin tocar).** G11 pasa a 8:46 (526 s, 1.187 palabras), 6 tarjetas, 3 mensajes y 2 preguntas. `tags[1]` es
ahora «qué ve cada fuente de datos», así que hay que regenerar `video-inventory.ts`.

**Preguntas abiertas para Lidia**

1. Cómo dices «IPFIX» (el léxico lleva «i pe fix»), «Sysmon», «beacon», «observation point», «which host» y «which process».
2. Dónde va cada vídeo en la lección. Propuesta: este, tras el callout de VELVET CICADA (`:21-26`), y G12, antes de «Lo esencial».
3. Zeek y la captura de paquetes siguen sin voz. ¿Lo dejamos así?

**Historia: ficha de la versión anterior (2026-12-01)**

> Borrador del 2026-12-01, con las revisiones de exactitud y de naturalidad del mismo día ya aplicadas (ver «Revisiones aplicadas»);
> pendiente de que Lidia diga qué cambia. **No está congelado** (`video.json` sin `"frozen"`). Rama `video-guiones-op3m6-s1m6`, al día con
> `origin/main`. La versión vigente de escenas y guion es `video/fuentes-analista/storyboard.json` + `narration.json`. Las citas
> `:N` sin archivo son de `src/data/s1-m6.ts` en esa rama.
>
> **Por qué esta lección.** `s1m6` es nueva (profundización de s1, PR #157): es toda la parte técnica de Fundamentals (`GCTI-5`),
> que antes no estaba en el curso (mapa de objetivos, `docs/superpowers/plans/2026-11-30-gcti-mapa-objetivos.md:38` y §4.6,
> `:194-216`). Ningún vídeo la cubre: G01–G03 son de s1m1–s1m5, y V8 (`stix-isac`) solo usa la búsqueda hacia atrás como escena de s3m5.

- **Carpeta:** `fuentes-analista` · perfil **`principal-yt`** (380–600 s renderizados) · estimado de `build-timeline --estimate`:
  **9:26 (566,0 s)**, que con la lectura de Lidia al 88–93 % queda en **~8:18–8:46**.
- **Objetivo GCTI Requirements.** Es el dominio de todas las preguntas de s1, también las de s1m6 (`:360-550`); el mapa lo explica en `:86-88`. Las cinco
  tarjetas llevan `"objective": "Requirements"` e insignia «GCTI» (`examBadge`).
- **Adversario EMBER FOX**, el de la sección (`src/data/course-gcti.ts:17-19`), con tres mensajes interceptados. Su voz ya existe:
  `"adversaryVoice": { "voice": "sapi/Microsoft Pablo", "rate": 0, "fx": "machine" }`, la de G01–G03.
- **Voz y música:** `recording/lidia` y `Go On Going - Stayloose.mp3`.
- **Principal y no cápsula.** La lección tiene ocho apartados con nota de examen (`:28-341`) y doce preguntas. Seis conceptos se
  cuentan con ejemplo y respuesta, sin relleno. Aun así se quedan fuera Zeek, la captura de paquetes, el log de Squid y los términos de
  IPFIX (ver «Se queda fuera»). Una cápsula dejaría fuera la mitad de lo que pregunta el examen.
- **`recording`** lleva solo `"maxPauseMs": 250`, sin `"tempo"`: tempo 1, decisión de Lidia del 2026-10-24, como G10.
- **`narration.json` no lleva `"lexicon"`.** El único léxico es `lexicon.json`, que `build-timeline` lee por defecto. G01–G03 y G10
  traen además un `lexicon.chatterbox.json` idéntico (comprobado con `diff` en `ciclo-pir`); si Chatterbox lo necesita, es una copia.
- **`video.json`:**
  - `"profile": "principal-yt"`, `"track": "gcti"`, `"adversary": "EMBER FOX"`, `"lesson": "s1m6"`, la música y `"examBadge": "GCTI"`;
  - `"youtubeTitle": "Las fuentes de datos del analista CTI"` y 16 `"tags"`;
  - sin `"frozen"`.

  El descargo «Simulación educativa… no afiliado a SANS/GIAC» va en `notice` del storyboard y en la tarjeta final.
- **Ritmo:** `"examTiming": "sentence-end"`; preguntas con `think.holdMs` 4500; tarjetas con `holdSec` 5; mensajes con
  `intercept.holdMs` 3500, como G03. Hay un mensaje en cada uno de los capítulos 2, 3 y 4 y ninguno en la escena final. Ningún
  segmento lleva a la vez pregunta y mensaje.
- **Efectos (`sfx`):** cinco ids únicos, con sonidos que existen en `video/engine/sfx/`.
  - `ask` («mail»): llega la pregunta del CISO (s01).
  - `rhythm` («ping2»): los flujos se alinean en un pulso (s04).
  - `match` («check»): Sysmon 22 une la consulta con el proceso (s05).
  - `off` («error»): alguien apaga el equipo (s07).
  - `gap` («block»): el tramo sin datos (s09).
- **Léxico** (`lexicon.json`):
  - copiado de vídeos que ya existen: `CISO` «císo», `SOC` «soc», `IP` «i pe», `EDR` «e de erre», `DNS` «de ene ese», `UTC`
    «u te ce», `SIEM` «síem», `NetFlow` «net flou» (de `video/siem`), `hash` «jash» (de `capa4-arcedo`), `EMBER` «émber» y `FOX` «foks»;
  - **nueva:** `IPFIX` «i pe fix» (pregunta 1);
  - sin entrada, siguiendo el precedente de G03 y G10: `Sysmon`, `atomic`, `computed`, `behavioral`, `revealed`, `matured`,
    `utilized`, `beacon`, `proxy`, `hosting` y `Kill Chain` (pregunta 2).
- **Lo que se lee no se deletrea.** La voz no dice ningún equipo, dominio, IP, hash ni fichero: dice «una estación de ingeniería», «la IP
  del servidor» y «el hash del programa». Solo dice dos cifras:
  - el puerto, `[443|cuatro cuatro tres]`, como en `abrir-web`;
  - la hora del correo, `[09:41|nueve y cuarenta y uno]`, que es la pista de la segunda pregunta.

#### Historia e imagen

**Historia.** Eres la analista de Meridian. El rótulo es el de siempre, sin fecha ni hora. Ya sabes que una estación de ingeniería
*llamaba* a un servidor de fuera cada minuto (en pasado: el pDNS de ese dominio acaba el 07-03, canon §2). El CISO te hace «la
pregunta buena»: «¿Eso cómo lo sabemos?».

La respuesta es la frase con la que abre la lección: cada fuente registra solo una parte (`:19`), y lo de Meridian salió del EDR y del
SOC (`:25`). El vídeo recorre las fuentes con los ejemplos resueltos de la lección sobre el caso:
- el beacon en los flujos;
- la cadena del host;
- el correo frente a la cadena sin zona;
- la búsqueda hacia atrás de julio («meses después»).

Los ejemplos de «otro caso» salen solo en pantalla. EMBER FOX vende tres atajos de método: los flujos lo cuentan todo, apaga y copia el
disco, y una búsqueda vacía quiere decir que no pasó nada.

**Imagen conductora, una sola: el extracto del banco.** Pone a quién pagaste, cuándo y cuánto, pero no qué compraste: es un registro
de flujo (s03). Vuelve en s09 como la web del banco, que no enseña los movimientos de hace años: es la retención. Lo volátil (s07) va
sin analogía propia, con la «foto de lo que pasa en ese momento» de la lección (`:334`), para no amontonar imágenes.

**Regla de la imagen:** un extracto genérico, sin banco, titular, comercio ni cifras reales.

**Comprobado libre en GCTI.** El extracto no está en ningún `narration.json` ni `storyboard.json` de los vídeos con `"track": "gcti"`
(`grep` de «banco», «bancari», «tarjeta de cr» sin `head`). En el canon, «extracto» solo aparece como «extracto de la lección».

**Por qué no el teléfono, que fue la primera opción:**
- la **factura del teléfono** se descartó porque V15 (`sandbox-muestra`, s04-03) ya usa «un teléfono prestado» con su «libreta de
  llamadas» (su `storyboard.json`): sería la misma imagen, una lista de llamadas, con otro sentido;
- la **centralita** está ocupada en la pista de Redes (fichas R02 y R08).

**No es** ninguna de las imágenes ya ocupadas:

| Imagen | Vídeo |
|---|---|
| el capitán sin GPS | G01 |
| los sobres, el fútbol y la casa | G02 |
| el restaurante | G03 |
| la báscula | G04 |
| la tormenta | G05 |
| el expediente y el perchero | G06 |
| las páginas de índice | G07 |
| el festival, la foto del camerino y los cromos | G08 |
| el boli rojo | G09 |
| el autobús | G10 |
| el aeropuerto | V27 |
| la cocina | V9 |
| el teléfono prestado | V15 |

**Qué no falsea la imagen.** El extracto no dice qué compraste, igual que un flujo típico no lleva contenido (`:122`, `:134`). La voz
dice «normalmente» porque IPFIX tiene elementos opcionales que pueden llevar trozos del paquete (`:122`; dosier F12).

**Dónde se queda corta.** Un extracto no tiene puerto ni dice «quién habló con quién» en las dos direcciones. Por eso la pantalla pasa
a las columnas reales del flujo en cuanto entra `fields`.

#### Conceptos (6) y tarjetas

| # | Concepto | Escena | Fuente en la lección | Tarjeta (caracteres) |
|---|---|---|---|---|
| 1 | **Tres clases de indicador y su ciclo.** Indicador = información que describe objetivamente una intrusión. Atomic: IP, dirección de correo, CVE. Computed: hash, regex. Behavioral: combinación con lógica. La trampa de la regex. Ciclo revealed → matured → utilized | s02 | `:31`, tabla `:35-40`, ciclo `:44`, ejemplo `:50`, nota `:56` | «Ciclo del indicador: revealed, matured, utilized» (48) |
| 2 | **Qué ve un flujo y qué no.** Quién, con quién, cuándo, puerto y cuánto; normalmente sin contenido, URL ni dominio. Es barato y ve a todo equipo que cruce el punto de observación. NetFlow v9 (de un fabricante) no es IPFIX (el estándar). El beacon en flujos y el hosting compartido | s03, s04 | `:108`, `:122`, ejemplo `:128`, nota `:134`; tabla `:83` | «IP compartida: hablar con ella no prueba hablar con el C2» (57) |
| 3 | **Del nombre al proceso.** El proxy hace dos conexiones y guarda la URL completa, salvo con HTTPS sin inspección (solo nombre y puerto). El DNS dice qué equipo resolvió qué. Sysmon 22, si está activo, dice qué proceso hizo la consulta | s05 | `:150`, `:154`, `:169`, ejemplo `:175`, nota `:181` | ninguna |
| 4 | **El equipo y lo volátil.** La red ve conversaciones; el host, quién las empezó. EDR (definición genérica). Sysmon no analiza. Su evento 3 viene apagado por defecto. El 4688 llega sin línea de comandos salvo política. Lo volátil va antes que el disco | s06, s07 | `:281`, ejemplo `:287`, `:291`, tabla `:294-302`, `:306`, nota `:312`; `:328`, ejemplo `:334`, nota `:340` | ninguna |
| 5 | **Juntar fuentes sin que el reloj mienta.** El SIEM filtra, agrega y normaliza. Los relojes sin sincronizar invierten el orden (ejemplo de los 45 s y los 2 min). El correo en UTC frente a la cadena sin zona. Se sincroniza y se pasa todo a UTC | s08 | `:244`, `:248`, ejemplo `:254`, nota `:260`; resumen `:351` | «SIEM: filtrar, agregar y normalizar a un formato común» (54) |
| 6 | **Retención: sin datos no es sin actividad.** EDR 90 días, proxy/netflow 30. La búsqueda del 2 de julio deja un hueco del 27-02 al 02-04, y el informe lo dice como limitación | s09 | callout `:25`, ejemplo `:96`, nota `:102`; CMF `src/data/s3.ts:68-69` | «Retención en Meridian: EDR 90 días · proxy y flujos, 30» (55) |
| — | Cierre del mapa de fuentes (s10) | s10 | `:19`, tabla `:80-90` | «Cada fuente registra una parte: elígela por la pregunta» (55) |

**Cinco tarjetas** (el mínimo del perfil, 5–8), todas «Requirements», como mucho una por escena. Llevan tarjeta s02, s04, s08, s09 y
s10. Los conceptos 3 y 4 se quedan sin tarjeta: todas sus reglas son la clave de algún ítem (ver abajo).

**Regla aplicada (decisión del coordinador del 2026-12-01, opción (b) de la revisión de exactitud; responde a la antigua pregunta
10).** Ninguna tarjeta puede ser la clave de un ítem de s1: los quizzes y checks de `s1-m1.ts` a `s1-m6.ts`, el banco
`src/data/gcti-bank/s1.ts` y la colocación `src/data/placement-gcti-s1.ts`. La prueba es la de la revisión: con la tarjeta sola, ¿se
contesta el ítem? Cada tarjeta, con su ítem más cercano:

| Tarjeta | Ítem más cercano | Por qué no es su clave |
|---|---|---|
| «Ciclo del indicador: revealed, matured, utilized» (`s02-08`) | `gb-s1-001` (`src/data/gcti-bank/s1.ts:11-26`): una consulta del EDR preparada y sin lanzar, ¿en qué etapa está? Clave: matured | La tarjeta da el orden de las etapas, no qué significa cada una; para contestar hay que saber que matured es «convertido en algo utilizable» (`:44`). Ningún ítem de s1 pregunta el orden |
| «IP compartida: hablar con ella no prueba hablar con el C2» (`s04-04`) | `gb-s1-003` (`:45-61`): 2 GB a una IP desde un servidor sin agente; clave: solo prueba una transferencia | Ningún ítem de s1 usa el hosting compartido (`grep -i "shared\|hosting"` en s1, banco y colocación, más la lectura de los 12 ítems y 6 checks de s1m6). La clave de gb-s1-003 es que el flujo no dice el contenido, no la IP compartida |
| «SIEM: filtrar, agregar y normalizar a un formato común» (`s08-01`) | `gb-s1-007` (`:108-119`): juntar 12.000 entradas iguales en una con un contador; clave: Aggregation | La tarjeta nombra las tres funciones sin definir ninguna. Para elegir Aggregation hay que saber que es agrupar entradas iguales (`:244`). El check de recogida sin agente (`:263-276`) pide otra cosa |
| «Retención en Meridian: EDR 90 días · proxy y flujos, 30» (`s09-02`) | `s1m6q4` (`:404-420`) y `s1m5q11` (`src/data/s1-m5.ts:510-526`): conclusión de una búsqueda vacía; check de s1m5 (`:310-321`) cuya explicación cita los 90 días del EDR | Las cifras son datos del enunciado de esos ítems, no su clave (las claves son «solo se cubre la ventana retenida» y «el EDR registra la ejecución»). Es un dato del caso, no una regla de examen |
| «Cada fuente registra una parte: elígela por la pregunta» (`s10-02`) | `s1m6q3` (`:387-403`), `s1m6q7` y `s1m6q8`: qué fuente responde a una pregunta concreta; `gb-s1-011` (`:161-177`): correlación IDS, host y cuenta | Es la idea de apertura de la lección (`:19`) y no señala ninguna fuente: no basta para elegir la opción de ningún ítem |

**Lo que siguen enseñando las escenas (en voz y en pantalla, no en tarjeta).** Las escenas cuentan los ejemplos resueltos de la
lección, y algunos son a la vez material de un ítem. Se acepta porque la regla del coordinador se aplica a las tarjetas:
- **s02:** las tres piezas del callout `:50` con su tipo, que son las de `s1m6q2`; la trampa de la regex, clave de `s1m6q1`.
- **s03 y s04:** lo que ve un flujo (`:128`, `:134`), clave de `s1m6q5`; «esa regularidad ya justifica investigar», idea que también
  está en la explicación de `gb-s1-003`.
- **s05:** el proxy sin inspección TLS (`:154`), clave de `gb-s1-010`; lo que no pasa por el proxy (`:150`), clave de `gb-s1-004`; Sysmon
  22 (`:169`), clave de `s1m6q8`.
- **s06 y s07:** Sysmon 3 (check `:315-323`), el 4688 (`s1m6q11`) y lo volátil primero (`s1m6q12`).
- **s08:** relojes y zona (`s1m6q10`).
- **s09:** la búsqueda del 2-7 (`:96`), escenario de `s1m6q4`; V8 ya publicó esa misma pantalla.
- **El mensaje de s09** («Si tu búsqueda no encuentra nada, es que no pasó nada») lleva la misma trampa que `gb-s1-034`
  (`src/data/gcti-bank/s1.ts:546-561`, cerrar un PIR como «no threat» por no encontrar nada); la clave de ese ítem es otra (un EEI no
  cierra el PIR) y los mensajes no son tarjetas.

Ninguna escena pone en pantalla el enunciado ni las opciones de un ítem.

**Pausas para pensar (2), ninguna es un ítem:**
- **s04:** «Otro equipo habla con esa IP. ¿Con el atacante?» (47 caracteres; `holdMs` 4500). La voz dice «otro ordenador de la casa»
  para que «equipo» no se oiga como un grupo de personas; la tarjeta se queda con «equipo», como el resto del vídeo.
  - Respuesta: no tiene por qué. La IP es un hosting compartido con miles de dominios (`:128`).
  - Ningún ítem de s1 usa el hosting compartido (ver la tabla de tarjetas).
  - El título de la escena, «Un ritmo que llama la atención», no da la respuesta.
- **s08:** «Correo en UTC, EDR sin zona. ¿Cuántos minutos?» (46 caracteres; `holdMs` 4500).
  - Respuesta: todavía no se puede decir. Primero hay que saber la zona de cada fuente y si los relojes iban en hora; mientras tanto,
    solo vale el orden dentro de cada fuente (`:254`).
  - Con las horas de V13 (09:44:12, sin zona) frente a las 09:41:07Z del correo, la diferencia va de +3 min si la cadena estuviera en
    UTC a −57 min si estuviera en UTC+1, es decir, antes del correo (cálculo de la revisión de exactitud). Por eso el vídeo no da ningún número.
  - Se distingue de `s1m6q10`, que es otro caso (un proceso 45 s antes que el cortafuegos) y pregunta qué hacer primero. También de
    `gb-s1-011` (`:161`), que va de correlacionar IDS, host y cuenta.
  - El título, «Dos horas que no cuadran», no da la respuesta.

**Mensajes interceptados (EMBER FOX).** Tutea, no dice «analista», propone un atajo de método y cierra como un vendedor suave, sin
contar ningún hecho. Ninguno repite los nueve de G01–G03 ni usa «no te compliques», que G03 ya dijo cuatro veces.

| Escena (capítulo) | Mensaje | Error que corrige | Respuesta de la narradora |
|---|---|---|---|
| s03 (cap. 2) | «Mira los flujos, que ahí sale hasta la web que visitó. Sin líos.» (64) | el flujo no lleva URL | «Ojalá, EMBER FOX. Pero un flujo no guarda la conversación, solo la resume.» |
| s07 (cap. 3) | «¿Equipo raro? Apágalo ya y copia el disco con calma. Así de fácil.» (66) | apagar primero, la trampa de `:340` | «Apagar a la primera es perder justo lo mejor…» |
| s09 (cap. 4) | «Si tu búsqueda no encuentra nada, es que no pasó nada. Y a dormir.» (66) | tomar la falta de resultados fuera de la retención como prueba | «Que no salga nada no siempre quiere decir eso. A veces es que ya no quedan datos.» |

#### Se queda fuera (y dónde está)

- **Zeek como fuente propia** (pasivo, no bloquea, `uid`, sus logs, la historia Bro → Zeek; `:202-223`, check `:226-239`, `s1m6q9`).
  Solo sale en pantalla, como «el `dns.log` de Zeek» (s05) y en la tabla de s10.
- **La captura de paquetes** (`:217`): solo en la tabla de s10.
- **El formato del `access.log` de Squid** (`:158-165`): una línea de ejemplo en pantalla, sin voz.
- **Observation Point, Flow Keys, Exporter y Collector** (`:111-118`, check `:137-145`): solo en pantalla, en s03.
- **Los IE 314 y 460–461 de IPFIX** (`:122`).
- **La recogida con y sin agente** (`:244`, check `:263-276`): solo en pantalla.
- **Filtrar y agregar en el SIEM:** en pantalla y en la tarjeta de s08; la voz solo dice «los pasa a un formato común».
- **`ProcessGuid` y los eventos 11 y 12–14** (`:291-302`): en pantalla.
- **El estatus Informational / STD 77 y los RFC:** en pantalla, en s03. La voz dice «el formato de un fabricante» y «el estándar de internet».
- **NIST SP 800-92 y 800-86 por su nombre:** en pantalla.

Si Lidia quiere Zeek en voz, cabe como segunda frase de `s10-03`, unos 4 s más (pregunta 5).

#### Escenas (once, en cinco capítulos: De dónde sale lo que sabes · La red: quién habló con quién · El equipo: quién lo hizo · Juntar las fuentes · Para el examen)

| Escena | Cap. | s (obj.) | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «¿Eso cómo lo sabemos?» | 1 | 32 | Rótulo de Meridian; `ENG-WS-041` con un pulso hacia fuera, en pasado («lo que ya sabes»), que la voz llama beacon; el título, que llega a los 9,8 s; la tira del CISO; dos piezas de puzle, «EDR · cadena del 02-03» y «SOC · después, el beacon a `update-svc-cdn.com`»; tres chips | La pregunta y la promesa · `meridian, title, ask, pieces, promise` |
| s02-indicadores «Tres clases de indicador» | 1 | 66 | La definición, con la fuente en pequeño (Hutchins, Cloppert y Amin · Lockheed Martin); tres columnas; la ficha de la regex, que amaga con irse a behavioral y vuelve a computed; el ejemplo behavioral en tres cajas; el anillo revealed · matured · utilized; **tarjeta** del ciclo | Concepto 1 · `paper, atomic, computed, regex, behavioral, cycle, wrap-i` |
| s03-flujos «Un extracto sin la compra» | 2 | 42 | **Mensaje**; el extracto que se convierte en registro de flujo; casillas vacías con «normalmente no»; el punto de observación; NetFlow v9 frente a IPFIX. Sin tarjeta | Concepto 2 · `reply-i, statement, fields, everyone, names` · **intercept** |
| s04-ritmo «Un ritmo que llama la atención» | 2 | 39 | Flujos de `ENG-WS-041` a `185.220.x.x:443` con tiempos relativos («ejemplo ilustrativo») y el pulso; **pregunta**; la IP como un edificio de muchos buzones; **tarjeta** de la IP compartida | Concepto 2 · `beacon, rhythm, shared, wrap-ii` · **think** |
| s05-nombre «Del nombre al proceso» | 2 | 49 | El proxy en dos tramos; la línea de Squid de la lección («otro caso»; si se descodifica la marca, es del 12-11-2024); `CONNECT dominio:443`; un `dns.log`; Sysmon 22 en `FIN-WS-07` («otro caso»). Sin tarjeta | Concepto 3 · `proxy, url, tls, dns, match` |
| s06-equipo «Lo que solo ve el equipo» | 3 | 51 | Red frente a equipo; la definición genérica de EDR (fuente de fabricante en pequeño), que cierra el «software de seguridad» del gancho; una sola línea de flujo frente a la cadena del host del 02-03, como caso de este equipo, sin `winhlp.exe` ni rótulos de patrón; la tabla de Sysmon con la fila 3 apagada; un 4688 con la línea de comandos vacía. Sin tarjeta | Concepto 4 · `inside, edr, only-host, sysmon, defaults, cmdline` |
| s07-volatil «Antes de pulsar el botón» | 3 | 40 | **Mensaje**; un equipo «como `ENG-WS-041`» en dos capas; la capa volátil como foto instantánea, que se funde a negro al apagar. Sin tarjeta | Concepto 4 · `reply-ii, live, off, disk, volatile` · **intercept** |
| s08-juntar «Dos horas que no cuadran» | 4 | 52 | El embudo del SIEM con **tarjeta**; el ejemplo A/B de NIST; las tiras «correo · 09:41 UTC» y «cadena del EDR · mismo día · sin zona»; **pregunta**; la interrogación entre las dos; relojes a UTC | Concepto 5 · `siem, clocks, mail, answer, utc` · **think** |
| s09-retencion «Hasta dónde llega la búsqueda» | 4 | 51 | **Mensaje**; las retenciones con **tarjeta**; la web del banco sin movimientos antiguos; el calendario de V8 con «02-07-2026 · meses después»; dos barras, «desde el 03-04» y «desde el 02-06»; el tramo rayado «sin telemetría retenida» con la nota «lo guardado con el caso del 02-03 va aparte»; los dos sellos | Concepto 6 · `reply-iii, keep, july, reach, gap, limit` · **intercept** |
| s10-examen «Qué te están preguntando» | 5 | 23 | La tabla de fuentes de la lección (`:80-90`) en dos grupos con **tarjeta**; la fila de flujos con «normalmente no» | Conceptos 2 y 4 · `split, distractor` |
| s11-cierre «Tres reglas» | 5 | 27 | Tres reglas, la tarea «s1m6 · 12 preguntas» y la tarjeta final | `recap, rule-1, rule-2, rule-3, next, endcard` |

**Cierre:** tres reglas y una tarea.
1. Cada fuente contesta a su pregunta: pregúntale a la que toca.
2. Antes de ordenar hechos de fuentes distintas, mira relojes y zonas.
3. Lo que no se pudo ver va al informe como límite.

La tarea son las doce preguntas de s1m6. Sin laboratorio.

#### Números calculados (comprobados con `node -e`)

- **Retención desde el 2026-07-02:** 90 días atrás da el 2026-04-03 y 30 días atrás, el 2026-06-02 (`new Date('2026-07-02')` menos 90 y
  30 días).
  - Coincide con la lección (`:96`) y con la pantalla de V8 («EDR · 90 días · desde el 03-04», «proxy · 30 días · desde el 02-06»;
    canon §7, V8).
  - El hueco va del 27-02 al 02-04, los dos días incluidos (35 días). La voz dice «del final de febrero al dos de abril».
- **Marcas Unix de los logs de «otro caso» (s05):** `1731398440.512` (Squid) es el 2024-11-12 y `1731398431.20` (Zeek), nueve segundos antes
  (comprobado en la revisión de exactitud). Si la escena las descodifica, pone 2024, no 2026.
- No se calcula nada más: el vídeo **no** da minutos entre el correo y la cadena (ver «Canon»).

#### Canon

**Canon nuevo que fijaría G11.** Va a `docs/superpowers/canon/velvet-cicada.md`, §3 y §7, al cerrar el vídeo; el registro no se ha tocado.
- **El marco no tiene fecha ni hora**, como en G02 y G10. El beacon del gancho va en pasado. Las fechas que salen son de la lección: el
  02-03 (la cadena y el correo) y el 02-07 («meses después, el dos de julio», la búsqueda hacia atrás, que en V8 era «hoy»).
- **El CISO pregunta «¿Eso cómo lo sabemos?»**: es el CISO de §3, sin nombre, que pregunta y no decide.
- **Tres mensajes nuevos de EMBER FOX** (arriba), con la ficha de G02: «EMBER FOX · célula de acceso inicial · spearphishing».
- **«El correo trampa»** (s08): la voz llama así al spearphish del 02-03, sin decir a quién llegó ni quién lo abrió.
- **Los flujos del beacon** llevan tiempos relativos y el rótulo «ejemplo ilustrativo». No añaden ninguna hora absoluta.
- **El segundo equipo de s04** («otro ordenador de la casa», sin nombre) es el supuesto de la pregunta. No se dice que exista ni que
  hablara con la IP.
- **Alguien apaga un equipo** (s07): es un supuesto sobre «un equipo así», con el rótulo «ejemplo ilustrativo» (`:334`). No se dice que
  pasara en Meridian.
- **El extracto del banco** queda ocupado como imagen de «metadatos sin contenido» y de la retención.

#### Para el registro

Nada nuevo de la intrusión. Esto es lo que el vídeo repite, con su fuente:

| Dato | Fuente |
|---|---|
| `ENG-WS-041` | canon §3 |
| `update-svc-cdn.com` | canon §3 |
| `185.220.x.x`, hosting compartido («miles»; V3 y V4 dicen unos 14.000) | canon §3 |
| el correo del 02-03 a las 09:41 UTC | canon §2; cabecera `+0000` de V13 |
| la cadena «mismo día», sin zona | canon §2, §5 punto 19 y §7 V13 |
| las retenciones del CMF | `src/data/s3.ts:68-69` |
| la búsqueda del 2-7 | canon §7, V8 |

`canon-check` da 13 nombres, los 13 ya usados en la campaña y ninguno nuevo (`out/canon-refs.md`, ignorado por git).

**No se toca:**
- **El dosier de FIRST LIGHT** (`src/data/course-gcti.ts:20-21`): ni plantillas, ni lista de objetivos, ni «VC».
- **Los minutos entre el correo y la cadena:** nunca «tres minutos después» (canon §7, V13). La pregunta de s08 está hecha justo para eso.
- **El hash del loader:** sale como «SHA-256», sin valor, porque el canon §5 punto 1 sigue abierto entre `4c81...b3` y `9f3a...e1`.
- **`winhlp.exe`:** no se rotula (decisión del coordinador, revisión de exactitud 12). La cadena de s06 va con la ruta `C:\ProgramData`
  sin nombre de fichero, sin hash y sin «el PowerShell lo escribió» (canon §5 puntos 1 y 19; §3 «Capacidades», PDB solo para el registro).
- **Quién abrió el adjunto** (§5 punto 5): no se dice. Salen el EDR y la estación, sin persona.
- **El intervalo del beacon:** «cada minuto, más o menos», como la lección (`:128`), sin los 90 s del Lab 2A (§5 punto 3).
- **`vc_pipe`, `UpdSvc\updsvc.exe`, E7 y MER-2026-019:** no salen; la lección no los usa.
- **El dosier de BROKEN CHAIN** (`src/data/course-gcti.ts:40`): la cadena de un solo equipo sale como caso, nunca como patrón del grupo;
  ni «los TTP se repiten en sus playbooks», ni «patrón», «como siempre» o «TTP del grupo», ni el PDB en tres muestras.

**Contradicciones y puntos dudosos (seguimiento en la lección; `src/` no se ha tocado):**
1. **«Nunca contenido» o «normalmente».** El resumen de la lección dice «Flujos: … nunca contenido» (`:348`), pero el párrafo de IPFIX
   (`:122`), la tabla (`:83`) y el dosier dicen que hay elementos opcionales (F12, F23). El vídeo dice «normalmente» y «un flujo normal».
   **Follow-up en la lección:** `:348` → «normalmente sin contenido».
2. **`:25` frente a `:96`.** El callout dice que el EDR registró la cadena del 02-03, y el ejemplo de `:96` dice que del 27-02 al 02-04
   «no queda ninguna fuente interna». Lo que se pierde es la telemetría que se puede buscar, no lo guardado con el incidente. El vídeo
   rotula el hueco «sin telemetría retenida», con la nota «lo guardado con el caso del 02-03 va aparte», y la voz dice «ya no queda nada
   que buscar». **Follow-up en la lección:** `:96` → «ninguna fuente interna conserva telemetría de ese periodo».
3. **`:287` y el canon §5 punto 19.** La lección dice que `winhlp.exe` es «el ejecutable que escribió el PowerShell», y eso toma partido en un
   punto que el canon deja abierto (el árbol de s2m5 incluye `wcssvc.exe`). El vídeo no lo dice. **Follow-up en la lección:** «el
   ejecutable escrito en `C:\ProgramData`».
4. **«Proxy/netflow» como una sola fuente.** El CMF tiene una fila «Proxy / netflow · 30 días» (`src/data/s3.ts:69`), mientras que la
   lección enseña el proxy y los flujos como fuentes distintas. El vídeo dice «el proxy y los flujos, treinta»: no contradice.
5. **El beacon en los flujos (s04).** La lección no da horas, así que el vídeo usa tiempos relativos con el rótulo «ejemplo ilustrativo».
6. **Dos «hoy».** V8 rotula el 02-07 como «hoy»; aquí es «meses después, el dos de julio». No hay choque, siempre que las escenas no
   pongan «hoy» en s09.

#### Notas de exactitud (para el revisor)

**De dónde sale lo que dice la voz:**

| Lo que dice la voz | Fuente |
|---|---|
| «Era un beacon» (llamar a un servidor de fuera cada minuto) | `:25`, `:128` |
| «Un dato objetivo de la intrusión… no es una opinión» | `:31` |
| «El artículo que presentó la Kill Chain» | `:31` (Hutchins et al.) |
| Atomic (IP, dirección de correo), computed y behavioral | tabla `:35-40` y `:50` |
| La trampa de la regex | `:56` |
| «Se revela… madura… se utiliza» | `:44`, `:50` |
| «El tipo dice cómo se obtiene el indicador» | `:38`, `:56` |
| «Un flujo no guarda la conversación, solo la resume» | `:108` («resume una conversación sin guardarla») |
| «Quién habló con quién, cuándo, por qué puerto y cuántos datos» | `:134` |
| «Ve a todos los equipos que pasan por el punto de la red donde se recoge» | `:122` |
| «NetFlow, el formato de un fabricante, e IPFIX, el estándar de internet» | `:122` (STD 77) |
| «La regularidad ya justifica investigar» | `:128` |
| «Hosting compartido, con miles de dominios» | `:128` |
| «Dos conexiones» | `:150` |
| «Suele apuntar cada dirección completa» | `:150` («suelen registrar todas las URL») |
| «Solo ve el nombre del servidor y el puerto» | `:154` |
| «Qué equipo buscó un nombre, no qué programa» | `:169` |
| «Sysmon puede apuntar cada consulta… evento veintidós» | `:169`, `:175`, `:291`, `:301` |
| «Las del equipo ven quién las empezó» | `:281` |
| EDR: «apunta sin parar los procesos y las conexiones de cada equipo donde está instalado» | `:281`, tabla `:89` («equipos sin agente» es lo que no ve) |
| «Qué programa la abrió, y tras qué cadena de procesos, solo lo cuenta el equipo» | `:287` |
| «No analiza nada… siempre en hora UTC» | `:291` |
| Conexiones por proceso apagadas por defecto | `:298` |
| El 4688 vacío salvo política | `:306` |
| «No queda escrita en el disco» y lo volátil | `:328`, `:334` |
| «Se recoge primero… y el disco, después» | `:328`, `:340` |
| El SIEM y el formato común | `:244` |
| «Un evento puede parecer anterior… y haber pasado después» | `:248` |
| El correo en UTC y la cadena sin zona | `:254` |
| «Solo vale el orden de los hechos dentro de cada fuente» | `:254` |
| Sincronizar y pasar a UTC | `:248` |
| 90 y 30 días; «ese plazo es la retención» | `:25`, `:353` |
| El dos de julio, 27-02, 03-04, 02-06 y la limitación | `:96` |
| La tabla de s10 | `:80-90`, `:102` |

**Glosas propias que conviene mirar:**
- (a) «El tipo dice cómo se obtiene el indicador» (`s02-08`). Síntesis de `:38` y `:56`. Cubre bien computed frente a behavioral; con
  atomic es más floja, porque atomic se define por no poder descomponerse.
- (b) «Madura cuando lo guardas como búsqueda» (`s02-07`). La lección dice «madura como consulta en el EDR» (`:50`); la lista general de
  `:44` («firma, regla, consulta») lo permite.
- (c) «IPFIX, el estándar de internet» (`s03-06`): RFC 7011 es Standards Track, STD 77 (`:122`); el organismo solo en pantalla.
- (d) «El DNS, la agenda que traduce nombres a direcciones» (`s05-04`): imagen de una frase, no la del vídeo (`:169`).
- (e) «Una herramienta para Windows llamada Sysmon» (`s05-05`). La lección dice «servicio y controlador de Windows» de Microsoft
  Sysinternals (`:291`); «para» Windows, no «de» Windows, para que no suene a algo que viene con el sistema.
- (f) «El correo trampa» (`s08-03`) para el spearphish del 02-03 (canon §2).
- (g) «En el examen, fíjate en lo que te preguntan» (`s10-01`): técnica de lectura, sin cifras del examen.

#### Revisiones aplicadas (2026-12-01)

Informes: `docs/reviews/2026-12-01-guion-g11/exactitud.md` (1 BLOQUEA, 3 MEDIA, 10 BAJA) y `naturalidad.md` (0 BLOQUEA, 11 MEDIA, 10 BAJA).
Decisiones del coordinador: opción (b) para exactitud 1 y 2; todas las MEDIA; de las BAJA, las que no alargan; no se rotula `winhlp.exe`;
erratas de la lección solo como seguimiento; sin léxico nuevo.

**Exactitud:**
- **1 (BLOQUEA) y 2 (MEDIA), tarjetas:** opción (b). Fuera las siete tarjetas anteriores, que eran la clave de `s1m6q1`, `q3`, `q4`, `q5`,
  `q8`, `q10` y `q12`. Quedan cinco que no son clave de ningún ítem de s1: ciclo (`s02-08`), IP compartida (`s04-04`), SIEM (`s08-01`),
  retención (`s09-02`) y «cada fuente registra una parte» (`s10-02`). La tarjeta EDR que proponía la revisión no se usa: casi es la clave
  del check de s1m5 (`src/data/s1-m5.ts:310-321`, «el EDR registra la ejecución en cada equipo»). En su lugar va la de s10 (`:19`).
- **3:** «una dirección de correo» (`s02-03`).
- **4:** «una herramienta para Windows llamada Sysmon **puede** apuntar cada consulta» (`s05-05`).
- **5:** rótulo del hueco «sin telemetría retenida» y nota «lo guardado con el caso del 02-03 va aparte» (storyboard s09); en voz, «ya no
  queda nada que buscar».
- **6:** «el tipo dice cómo se obtiene el indicador» (`s02-08`), unido al ciclo con el «o sea» de la naturalidad M6.
- **7:** «el punto de la red donde se recoge» (`s03-05`).
- **8:** «el estándar de internet» (`s03-06`).
- **9:** «no queda escrita en el disco» (`s07-02`).
- **11:** «Meses después, el dos de julio» (`s09-04`).
- **12:** cerrado en el storyboard de s06: caso de un equipo, sin `winhlp.exe`, sin hash ni rótulos de patrón.
- **13:** anotado como seguimiento de la lección (contradicciones 1 a 3).
- **14:** el mensaje de s09 frente a `gb-s1-034` y las marcas Unix de 2024, añadidos a la ficha.

**Naturalidad:**
- **M1:** «el correo trampa» y «la cadena de procesos que vio el EDR… sin zona horaria» (`s08-03`), recortado para no pasar de 26 palabras.
- **M2:** «la propia estación» (`s01-03`) y «otro ordenador de la casa también conecta» (`s04-03`).
- **M3:** «Antes de las fuentes, mira qué sacas de ellas» (`s02-01`).
- **M4:** igual que exactitud 3.
- **M5:** el beacon se nombra en el gancho («Era un beacon», `s01-01`), después de la idea (llamar cada minuto); la regex se explica como «un
  patrón de texto» (`s02-05`).
- **M6:** el ciclo en tres frases cortas (`s02-07`) y el «o sea» que resume tipo y ciclo (`s02-08`).
- **M7:** «tras qué cadena de procesos» (`s06-03`).
- **M8:** el EDR cierra el «software de seguridad del principio» y se nombra después (`s06-02`).
- **M9:** «Eso sí, hay cosas que vienen apagadas…» (`s06-05`).
- **M10:** «Eso que se pierde al apagar es lo volátil» (`s07-05`).
- **M11:** el SIEM como el sitio donde se juntan (`s08-01`) y «Ese plazo es la retención» (`s09-03`).
- **BAJA aplicadas:** B1 (solo el mensaje: «la web que visitó»), B2 («que pasan por»), B3 (`s04-01` y `s04-02`), B4, B5, B6 («Apagar a la
  primera…» y «Así de fácil»), B7 (`s08-07` con «O sea, que…»), B8 («Quédate con tres reglas · La primera · La segunda · Y la tercera»),
  B10 («Es como el extracto», «guarda sus datos un tiempo», «Y siempre en hora UTC», `s10-03` sin «Y»).
- **Recortes de la propia revisión, para no pasar de 580 s:** `s02-02` sin «y cada uno tiene su nombre en inglés»; `s03-06` sin «No son lo
  mismo»; `s04-04` sin «Y el flujo no te dice a cuál iba»; `s09-06` más corto; `s06-02` sin «y busca ahí señales de ataque».

#### No aplicado, y por qué

- **Exactitud 10** («se corrigen los desfases» en `s08-07`): el revisor recomienda dejar la frase, que es literal de `:248`; «corregir
  desfases» no está en la lección.
- **Naturalidad B9** («Hoy vas a ver…» en `s01-04`): alarga y la propia revisión dice que puede quedarse.
- **Naturalidad B1, la parte de la voz** («Un flujo es el apunte que deja cada conversación…»): +8 palabras; solo se cambió el mensaje.
- **Naturalidad M2, tarjeta de pensar** («Otro ordenador conecta con esa IP. ¿Con el atacante?»): 51 caracteres, pasa del máximo de 48;
  se queda «Otro equipo habla con esa IP. ¿Con el atacante?».
- **Exactitud 2, tarjeta EDR** («EDR: procesos y conexiones de los equipos con agente»): ver arriba, roza la clave del check de s1m5.
- **Naturalidad M8, «y busca ahí señales de ataque»:** se quitó al recortar; la definición genérica de EDR sigue entera en pantalla.

#### Segunda revisión (2026-12-01)

Informe: `docs/reviews/2026-12-01-guion-g11/exactitud-2.md` (0 BLOQUEA, 2 MEDIA, 5 BAJA). Se aplicaron los siete hallazgos tal como se proponían:
- **1 (MEDIA):** la tarjeta de `s04-04` pasa a «IP compartida: hablar con ella no prueba hablar con el C2» (57). Dicha en absoluto valía también para `ENG-WS-041`, que sí hablaba con el C2.
- **2 (MEDIA):** `s08-07` dice «compruebas los relojes» en vez de «sincronizas» (la nota de examen `:260`: «comprobar sincronización»). El rótulo del cierre de s08 pasa a «relojes comprobados · todo a «UTC»».
- **3:** el rótulo de `live` en s07 pasa a «lo que pasa ahora · no queda en el disco», como la voz.
- **4:** `s07-05` recupera el «suele»: «En un equipo encendido suele recogerse primero…» (`:328`).
- **5:** `s09-06` dice «ya no queda telemetría que buscar»: lo perdido es la telemetría retenida, no lo guardado con el caso del 02-03.
- **6:** en el storyboard de s09, `keep` trae las retenciones y la tarjeta, y la web del banco llega en la frase siguiente, en el orden de la voz.
- **7:** en s06, bajo la definición del EDR («todos los endpoints», literal de `:281`), una línea pequeña: «solo donde está instalado el agente» (`:89`).

Los cambios de voz son de ±0 palabras.

#### Preguntas para Lidia (ninguna bloquea; recomendadas entre paréntesis)

1. ¿Cómo dices **IPFIX**: «i pe fix» (**recomendado**, es lo que lleva el léxico) o «i pe efe i equis»? Sale una vez en voz (`s03-06`).
2. ¿Y **Sysmon**, **atomic / computed / behavioral**, **revealed / matured / utilized**, **beacon** y **Kill Chain**? No llevan entrada
   de léxico, igual que «feedback» y «requirements» en G03 y G10. Los dices como te salga y el léxico se completa con lo que grabes.
   Sysmon es un nombre de producto que la lección exige (`:291`); la voz lo dice dos veces (`s05-05` y `s06-04`).
3. ¿Te encaja **el extracto del banco** (**recomendado**)? Alternativas descartadas:
   - la factura del teléfono, demasiado cerca del teléfono prestado de V15;
   - los testigos de un suceso, que no dan la retención sin inventar.
4. **¿Horas de la cadena en s08?** La lección solo dice «mismo día», sin zona (`:254`); V13 enseñó las horas (09:44:12…) con el rótulo
   «sin zona». **Recomendado:** enseñarlas, también «sin zona», porque son las que tientan a restar. La voz no las dice.
5. ¿**Zeek en voz**, con una frase en `s10-03`? **Recomendado: no**, para no pasar de seis conceptos; sale en pantalla.
6. `recording.tempo` va **ausente** (tempo 1). ¿Lo confirmas?
7. **Inserción en la lección** (aquí no se toca):
   - **Recomendado:** después de la nota de examen de volatilidad (`:337-341`) y antes de «Lo esencial» (`:343`), con el bloque
     `{ t: 'video', title: 'Las fuentes de datos del analista', youtube: '<id>', poster: 'videos/fuentes-analista-poster.png', transcript:
     'videos/fuentes-analista-transcript.txt' }`.
   - Alternativa: al principio, tras el callout de VELVET CICADA (`:21-26`).

Resueltas por el coordinador el 2026-12-01: la cadena del host en pantalla (como caso de un equipo, nunca como patrón), `winhlp.exe` (no se
rotula) y la regla de las tarjetas (ninguna puede ser clave de un ítem de s1).

#### Comprobación de límites (perfil `principal-yt`, `video/engine/scripts/lib/profiles.mjs`)

- **Duración:** la suma de `targetSec` es 472 s y el estimado, **566,0 s (9:26)**; la ventana es de 380 a 600 y el objetivo del coordinador,
  ≤ 580. Con la lectura de Lidia al 88–93 %, unos 8:18–8:46.
- **Estructura:** 5 capítulos (máximo 5) y 11 escenas.
- **Conceptos:** 6 (4–6).
- **Tarjetas:** 5 (5–8), de 48 a 57 caracteres (máximo 58); como mucho una por escena y ninguna en la última.
- **Pausas para pensar:** 2, de 47 y 46 caracteres (máximo 48), con `holdMs` 4500.
- **Mensajes:** 3 (2–4), de 64, 66 y 66 caracteres (máximo 70), con `holdMs` 3500; uno por capítulo (2, 3 y 4) y ninguno en la escena final.
- **Segmentos:** 60, con 1.268 palabras.
- **`build-timeline --estimate`:** **sin avisos.** El cue `title` llega a los 9,8 s.
- **`canon-check`:** 13 nombres, 13 ya usados y ninguno nuevo (una versión intermedia del storyboard añadía «08:00» al describir la marca de
  Squid; se reescribió como «12 de noviembre de 2024»).
