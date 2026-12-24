### G12 · s1m6 (segunda parte) · Principal · «Del dato al informe»

> **Guion sin congelar** (2026-12-24). Es la segunda mitad del antiguo `fuentes-analista` (G11), partido en dos por decisión
> de Lidia. La versión vigente es `video/evidencia-analista/narration.json` + `storyboard.json`. Las citas `:N` sin archivo
> son de `src/data/s1-m6.ts`; `canon` es `docs/superpowers/canon/velvet-cicada.md`.

- **Carpeta:** `evidencia-analista` · perfil `principal-yt` · pista `gcti` · lección `s1m6` · adversario EMBER FOX · 10
  escenas, 5 capítulos, 5 tarjetas («Requirements»), 2 preguntas para pensar, 3 mensajes · estimación 8:56 (536 s, 1.218 palabras).
- **Hilo:** un técnico quiere apagar un ordenador que llama a un servidor raro. De ahí, a qué recoger antes, a juntar las
  fuentes, a buscar en los demás equipos, a mirar hacia atrás meses después y al párrafo del informe que dice lo que no se
  pudo ver. El cierre vuelve al técnico.
- **Imagen:** un chat que borra los mensajes al mes (retención). El banco se queda solo en G11, para el flujo.
- **Conceptos (6):** lo volátil; el SIEM; los relojes; los tipos de indicador y su ciclo; la retención; la limitación escrita.
- **Por qué los indicadores van aquí:** el ciclo acaba en una búsqueda contra los demás equipos, y esa búsqueda lleva a la
  pregunta de hasta dónde llegan los datos. En G11 cortarían el recorrido por las fuentes.

**Qué explica y de dónde sale**

| Escena | Dato | Fuente |
|---|---|---|
| s02 | Volátil antes que disco; qué se pierde y qué queda; el plan de respuesta puede cambiar el orden | `:328`, `:334`, `:340`; explicación de `s1m6q12` |
| s03 | El SIEM filtra, agrega y normaliza; no ve lo que nadie le envía; «remotehost» (Squid) e «id.orig_h» (Zeek) | `:88`, `:244`, `:158-165`, `:202-216` |
| s04 | Ejemplo de los 45 s y los 2 min; correo a las 09:41 UTC; primer paso en el EDR a las 09:44, sin zona | `:248`, `:254`; `src/data/s2.ts:77`; canon §2 |
| s05 | Definición, tres tipos, trampa de la expresión regular; la IP compartida trae vecinos | `:31`, `:35-40`, `:50`, `:56`, `:128` |
| s06 | revealed, matured, utilized, y vuelta a empezar | `:44`, `:50` |
| s07, s08 | 90 y 30 días; el DNS, sin plazo conocido (no está en el marco de recogida); aviso del 02-07; hueco del 27-02 al 02-04 | `:25`, `:96`; `src/data/s3.ts:68-69`; canon §5 punto 74 («telemetría», no «registros») |
| s09 | La falta de datos va al informe como limitación; el correo del 02-03 salió del dominio del aviso | `:96`, `:102`; `src/data/s2.ts:70-71`; canon §2 |

**Cuentas comprobadas con un script:** 2026-07-02 menos 90 días es 2026-04-03, y menos 30, 2026-06-02. Del 03-04 al 01-06
de esas tres fuentes solo queda el EDR.

**Tarjetas y su ítem más cercano.** Comprobadas con los mismos bancos que G11, tarjetas de estudio incluidas.

| Tarjeta | Lo más cercano | Por qué no es la respuesta |
|---|---|---|
| SIEM: filtrar, agregar y normalizar a un formato común | `gb-s1-007` | Nombra las tres funciones sin definirlas; el ítem pide reconocer la agregación |
| Indicator: describe de forma objetiva una intrusión | `gb-s1-002`, `fc137` | Preguntan por el tipo, y la tarjeta no nombra ninguno |
| Indicator life cycle: cada hallazgo lo vuelve a empezar | `gb-s1-001`, `fc137` | El ítem pide la etapa y `fc137` enumera las tres. La tarjeta anterior, con las tres etapas, se quitó por `fc137` |
| Retención en Meridian: EDR 90 días · proxy y flujos, 30 | `s1m6q4`, `s1m5q11` | Las cifras son datos del enunciado, no la conclusión |
| El informe dice qué fuente respalda cada afirmación | `gb-s1-043`, `gb-s1-036` | Piden explicar la confianza y declarar una falta de fuente |

Lo volátil, los relojes y la limitación se quedan sin tarjeta porque serían la respuesta de `s1m6q12`, `s1m6q10`, `s1m6q4` o
`fc140`. La voz sí los enseña, como el guion anterior.

**Preguntas para pensar**

1. «Correo en UTC, EDR sin zona. ¿Cuántos minutos?» Viene del guion anterior. `s1m6q10` es otro caso y pregunta qué hacer
   primero.
2. «Ya está apagado. ¿Has perdido la investigación?» Nueva (`:334` y tabla `:80-90`). Quedan el disco y los registros de la red; falta
   la foto del momento. `s1m6q12` y `fc140` preguntan qué recoger primero, no qué queda. Se descartó otra sobre qué indicador
   aguanta un cambio del atacante, porque repetía la de `attack-piramide` (s05-05). Comparada con las de todos los vídeos de GCTI.

**Mensajes.** Se conservan el del apagado (s02) y el de la búsqueda vacía (s08). Es nuevo «¿Para qué cuentas que faltan datos?
Solo vas a asustar al CISO.» (s09).

**Deducciones y ejemplos propios** (no están escritos en la lección)

- Apuntar la hora y el reloj de cada recogida.
- Si el EDR escribiera en hora local, el desfase podría ser de una hora o más. Se dicen las dos horas,
  pero nunca los minutos entre ellas, ni en voz ni en pantalla (canon §7, V13).
- Copiar aparte los registros al abrir un caso (consejo, sin tarjeta). Encaja con la nota «lo guardado con el caso del 02-03 va aparte».
- La redacción del párrafo, que supone una búsqueda sin resultados.

**Para el registro (canon §7, sin tocar)**

| Dato | Estado |
|---|---|
| Un técnico llama y quiere apagar un ordenador | Supuesto, sin nombres; no es `ENG-WS-041` ni un hecho de la campaña |
| El CISO quiere saber si el ataque de marzo llegó a más equipos, y decide con las limitaciones delante | Marco del vídeo; no se dice qué decide |
| Otro equipo aparece al lanzar la búsqueda | Ejemplo; no se dice que pasara en Meridian |
| La búsqueda del 2 de julio no encuentra nada | Supuesto. V8 no da resultados y este vídeo tampoco los da por ciertos |
| 02-03 09:41 UTC, 27-02, 02-07 y las retenciones | Ya están en el registro |
| 02-03 09:44, sin zona, el primer paso según el EDR | Al congelar, anotar en el canon §7 que G12 lo dice en voz, sin zona y sin minutos |
| El correo de marzo salió del dominio del aviso | Ya publicado en V13 y V8; se enseña en s2m1, después de esta lección |

**Erratas de la lección, para el registro (sin tocar `src/`)**

> **Antes de publicar este vídeo hay que corregir `s1-m4.ts:90` (L1).** La voz de s04 dice «09:44, sin zona». Si el EDR
> marcara en UTC, como dice esa línea, la resta valdría y la respuesta del vídeo sería falsa.

1. **L1 · `s1-m4.ts:90`** pone el EDR en UTC; `:254`, el artefacto de s2m1 y el canon §2 lo dejan sin zona. Propuesto: «Parsear los logs
   del proxy y llevarlos a un formato común, con todas las marcas de tiempo convertidas a UTC.» En `s1m4q12`, sin cambiar la clave:
   «…match them against EDR data already converted to UTC».
2. **L2 · `:96`** dice que no queda ninguna fuente interna y busca un dominio en el netflow. Propuesto: «…con 30, el proxy y el netflow solo
   hasta el 2 de junio (en el netflow se busca por las IP del dominio, no por el nombre). Del 27 de febrero al 2 de abril, esas
   fuentes ya no conservan telemetría; solo queda lo que se guardó con el caso. La conclusión no es «no hubo actividad», sino
   «no hay telemetría de ese periodo en estas fuentes», y el informe lo dice como limitación.» En `s1m6q4`, «no telemetry kept before
   it» en vez de «no internal data before it».
3. **L3 · `:348`** «nunca contenido» contradice `:83` y `:122`. Propuesto: «normalmente, sin contenido».
4. **L4 · `:287`** da por resuelto qué proceso escribió el ejecutable. Propuesto: «el ejecutable escrito en `C:\ProgramData`».

**Para `estado.md` y el inventario (sin tocar).** Fila nueva: G12 · `evidencia-analista` · s1m6 (segunda parte) ·
`principal-yt` · 8:56 (536 s, 1.218 palabras) · 5 tarjetas · 3 mensajes · 2 preguntas. `video-inventory.ts` se regenera con esta carpeta.

**Preguntas abiertas para Lidia**

1. Cómo dices «volatile data», «filtering», «aggregation», «normalization», «atomic», «computed», «behavioral», «revealed»,
   «matured» y «utilized». No llevan entrada de léxico.
2. ¿Te vale «Del dato al informe» como título en pantalla?
3. Dónde va en la lección. Propuesta: antes de «Lo esencial».
