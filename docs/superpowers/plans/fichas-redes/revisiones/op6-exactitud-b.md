# Revisión de exactitud · op6 (b): medidas-arcedo, conformidad-arcedo, gobierno-arcedo

Revisor de exactitud, 2026-11-28. Solo lectura. Rama `video-opo-guiones`.

Fuentes contrastadas: `video/<slug>/narration.json` y `storyboard.json`, fichas `R23-op6m3.md`, `R24-op6m4.md`,
`R26-op6m6.md`, lecciones `src/data/opo/op6-m3.ts`, `op6-m4.ts`, `op6-m6.ts`, dosier
`docs/superpowers/sources/2026-11-26-op6-fuentes.md` (`dos`), registro `docs/superpowers/canon/arcedo.md` (`reg`) y, para
las dudas, el **texto consolidado del RD 311/2022 en boe.es** (BOE-A-2022-7191, `act.php`, descargado hoy). Las citas
literales del BOE de abajo están copiadas de esa descarga.

Cálculos rehechos con un script contra la tabla del dosier (`dos:190-283`): 4 + 33 + 36 = 73 (73 filas: org 4, op 33,
mp 36); nóminas {MEDIA; C MEDIO, I MEDIO, T BAJO, A MEDIO, D BAJO}: `op.ext.1` → aplica, `mp.if.6` → n.a., `op.pl.1` →
+ R1, `mp.info.4` → n.a., `mp.if.1` → aplica. Conformidad, pregunta 2: trampa 24 − 14 = 10 meses; correcta, 24 meses
desde hoy (38 desde la ordinaria antigua). Todo cuadra con las fichas.

Ninguna pregunta tiene dos respuestas defendibles ni una clave errónea. No hay hallazgos **BLOQUEA**.

---

## 1. medidas-arcedo (op6m3, R23)

**1.1 · MEDIA · s06-02 (voz) — «cuando una medida no se puede aplicar».**
El art. 28.3 no pone esa condición. Literal BOE: «Las medidas de seguridad referenciadas en el anexo II podrán ser
reemplazadas por otras compensatorias, siempre y cuando se justifique documentalmente que protegen, igual o mejor, del
riesgo sobre los activos (anexo I) y se satisfacen los principios básicos y los requisitos mínimos previstos en los
capítulos II y III. […] El conjunto será objeto de la aprobación formal por parte del responsable de la seguridad.»
Que la medida «no se pueda aplicar» es el caso típico (lo dice la lección, `op6-m3.ts:115`, y el check `:126`), pero no
es requisito legal; dicho como definición en la voz, un opositor puede llevarlo al examen como condición del 28.3.
Arreglo (misma longitud):
> «El primero, cuando una medida de la tabla se cambia por otra que proteja igual o mejor. Eso es una medida
> compensatoria.»

El `goal` de s06 (`swap`: «una fila de la tabla tachada y otra medida que ocupa su sitio») ya encaja con esta
redacción; no hay que tocarlo. (Aviso aparte para quien mantenga la lección: `op6-m3.ts:115` dice «que no se puede
aplicar»; no es materia de este guion.)

**1.2 · BAJA · s02-06 (voz) — «Delante del código va el bloque, y luego el grupo y el número».**
Vale para op y mp, no para org (`org.1`–`org.4` no tienen grupo, `op6-m3.ts:34`). El ejemplo de pantalla es
`op.exp.8`, así que no induce a error grave. Si se quiere precisión sin alargar:
> «El código dice el bloque y, casi siempre, el grupo y el número.»

**1.3 · BAJA · s06-05 / s07-03 — «complementarias».** Correcto: en todo el RD la expresión «medidas complementarias»
solo sale en el art. 2.2 (comprobado en el texto consolidado). Ojo al reescribir: el anexo II, apartado 2.6.c, sí usa el
verbo («refuerzos adicionales que **complementan** a los requisitos de base»). Las frases actuales hablan del
**nombre** («ese nombre solo sale…», «el real decreto solo lo usa…») y por eso son exactas; no conviene cambiarlas por
algo como «el ENS solo complementa en lo clasificado».

**Verificado y correcto (no tocar):** 73 = 4 + 33 + 36 y los nombres de grupos del `goal` de s02 (`dos:190-283`); los
cuatro nombres org; `op.exp.8` Registro de la actividad; pregunta 1 (`mp.if.1` «Áreas separadas y con control de
acceso», Categoría; `op.acc` en el marco operacional), una sola respuesta; s04 (`op.pl.1` Categoría aplica / + R1 /
+ R2; `mp.info.4` T n.a. / n.a. / aplica; «cada medida, una sola vía» = apartado 2.1 literal); pregunta 2 (filas
idénticas `op.ext.1` Categoría y `mp.if.6` D, n.a. / aplica / aplica; clave «solo op.ext.1»); art. 28.2 («ampliables a
criterio del responsable de la seguridad, quien podrá incluir medidas adicionales») y anexo II apartado 2.6.e («Se
aplicarán como medidas adicionales cuando el análisis de riesgos así lo recomiende»), numeración 2.5 / 2.6 confirmada;
pregunta 3 y su `why`/`trapWhy`; datos de nóminas (`reg:225`); la nota bajo `mp.if.6` del `goal` de s05.

---

## 2. conformidad-arcedo (op6m4, R24)

**Comprobación pedida: ¿la extraordinaria reinicia el cómputo de los dos años?** **Sí**, literal del art. 31.1 (BOE):
«Con carácter extraordinario, deberá realizarse dicha auditoría siempre que se produzcan modificaciones sustanciales en
los sistemas de información, que puedan repercutir en las medidas de seguridad requeridas. **La realización de la
auditoria extraordinaria determinará la fecha de cómputo para el cálculo de los dos años, establecidos para la
realización de la siguiente auditoría regular ordinaria**, indicados en el párrafo anterior. El plazo de dos años
señalado en los párrafos anteriores podrá extenderse durante tres meses cuando concurran impedimentos de fuerza mayor no
imputables a la entidad titular del sistema». El anexo III no trata el cómputo (no fija plazos; 2.1 y 2.2 solo separan
BÁSICA de MEDIA/ALTA). s04-03, s04-04, s04-05, la pregunta 2, su `why`, su `trapWhy` y la tarjeta «Cambio sustancial:
extraordinaria, y el plazo a cero» son exactos. La clave «dentro de dos años» es la única correcta: el enunciado
excluye la fuerza mayor («Sin más cambios ni fuerza mayor»), así que no cabe «dos años y tres meses».

**2.1 · BAJA · s06-08 (tarjeta) — «Datos personales: también a la AEPD, sea cual sea el nivel».**
«El nivel» queda suelto en la tarjeta, que se memoriza sin la voz; la lección y el `goal` dicen «nivel **en el ENS**»
(`op6-m4.ts:163`, `:169`). Además el art. 33 RGPD exime de notificar cuando sea improbable que la brecha suponga un
riesgo; «sea cual sea el nivel» no debe leerse como «toda brecha se notifica siempre». Arreglo (sigue en una línea):
> Tarjeta: «Datos personales: también a la AEPD, sea cual sea el nivel en el ENS»

La voz s06-07 («Sea cual sea el nivel, …») va justo después de nombrar la escala del ENS y se entiende; si sobra
tiempo, «Sea cual sea su nivel en el Esquema, …».

**2.2 · BAJA · s06-02 — «Como entidad pública, el Consorcio avisa al CCN».** Dicho sin condición, y la condición llega
en la frase siguiente (s06-03). No es falso en conjunto, pero se puede unir sin alargar:
> s06-02: «Como entidad pública, el Consorcio avisa al CCN, el Centro Criptológico Nacional, si el incidente es grave.»
> (s06-03 sigue igual: «Es obligatorio si el impacto es alto, muy alto o crítico…»). Alternativa sin tocar s06-02:
> dejarlo, porque el rótulo `levels` aparece a la vez.

**2.3 · BAJA · pregunta 2 frente a `op6m4q3`.** La ficha la distingue bien (aquí se pide la fecha, allí qué
corresponde), pero la opción correcta de `op6m4q3` ya dice «el plazo de dos años vuelve a contarse desde cero» y la
trampa tiene la misma forma (24 − 8 = 16 allí, 24 − 14 = 10 aquí). No es paráfrasis, así que no obliga a cambiar; si se
quiere alejarla más, preguntar por la fecha **desde la ordinaria antigua** («¿cuántos meses habrán pasado desde aquella
ordinaria?»: 38) en vez de «desde hoy». No lo recomiendo si alarga la explicación.

**2.4 · BAJA · gancho (nóminas con distintivo de certificación).** Hecho nuevo del Consorcio, ya señalado por el
escritor en el §9 de la ficha. No contradice el registro (`reg:225`: «se acredita por certificación»). Si Lidia no
quiere fijar que ya está certificado, la alternativa de la ficha (hoja «pendiente de auditoría») obliga a cambiar
también s01-01 («Y las nóminas, otro distinto») y s02-05 («Su distintivo lo firma esa entidad»), que dan por hecho el
distintivo. Decisión de canon, no de exactitud.

**Verificado y correcto (no tocar):** art. 38 (MEDIA/ALTA «auditoría para la certificación», BÁSICA «autoevaluación
para su declaración», puede certificarse, publicación en portales o sedes, `dos:107`); anexo III 2.1 (autoevaluación
documentada por quien administra el sistema; la analiza el responsable de la seguridad) y 2.2 — literales en el BOE;
«como mucho cada dos años» para los dos caminos (art. 31 e ITS de Conformidad, `op6-m4.ts:27`); «siempre la
deseable»; distintivos del anexo IV (declaración firmada o sellada por la entidad; certificación firmada por la
entidad de certificación, `op6-m4.ts:38`, `:45`); pregunta 1, una sola respuesta; informe al responsable del sistema y
al de la seguridad (art. 31.5, literal) con los titulares del Consorcio; ALTA y suspensión; escala de seis niveles
(CCN-STIC 817), obligación «en el momento en que se produzcan» para ALTO, MUY ALTO y CRÍTICO; LUCIA e INES con sus
nombres; 33.2 y 33.7 (INCIBE-CERT → CCN-CERT); 72 h del RGPD; el recuadro gris de los plazos del RD 43/2021 «solo
para OSE y PSD»; pregunta 3 y su tarjeta.

---

## 3. gobierno-arcedo (op6m6, R26)

**Comprobación pedida 1: «semiformal / formal» en `op.pl.1`.** **Correcto**, literal del anexo II (BOE), ficha 4.1.1:
requisito base «Se realizará un análisis de riesgos informal, realizado en lenguaje natural»; «Refuerzo R1-Análisis de
riesgos semiformal. Se deberá realizar un análisis de riesgos semiformal, usando un lenguaje específico, con un
catálogo básico de amenazas y una semántica definida»; «Refuerzo R2-Análisis de riesgos formal. Se deberá realizar un
análisis formal, usando un lenguaje específico, con un fundamento matemático reconocido internacionalmente». Aplicación:
BÁSICA aplica · MEDIA + R1 · ALTA + R2. s06-03, el `goal` de s06 (`formal`), la pregunta 3 (clave, `why`, `trapWhy`) y
la tarjeta son exactos. (El dosier solo da «+ R1 / + R2»; la palabra sale del BOE y de la lección `op6-m6.ts:142`.)

**Comprobación pedida 2: ¿la revisión anual del análisis de riesgos aplica a BÁSICA?** **El RD no lo dice.** La única
fuente del «anual» es el anexo III, 1.1.d, que es el **objeto de la auditoría** («La seguridad de los sistemas de
información de una organización será auditada en los siguientes términos, al objeto de constatar: […] d) Que se ha
realizado un análisis de riesgos, con revisión y aprobación anual»). Un sistema BÁSICA «no necesitará realizar una
auditoría» (anexo III 2.1.a); su autoevaluación indica si cada medida está «implantada y sujeta a revisión regular», sin
periodicidad. La ficha de `op.pl.1` tampoco fija periodicidad (comprobado). El anexo I sí dice «Anualmente» pero para
**reevaluar la categoría**, no el análisis de riesgos. De ahí el hallazgo 3.1.

**3.1 · MEDIA · s06-04 y s08-02 (voz) y `goal` de s06 (`yearly`) — revisión anual dicha para todos.**
s06-04: «Cada año se revisa y se aprueba, y la auditoría lo comprueba.» s08-02: «Y los riesgos se revisan cada año».
Justo después viene la pregunta 3 con la web informativa BÁSICA (que no se audita), y el cierre lo repite como regla
general. Para BÁSICA no tiene respaldo en el RD (ver arriba). Arreglos (misma longitud o menos):
> s06-04: «Como la revisión del coche, no se pasa una vez y ya. Y en los sistemas que se auditan, la auditoría comprueba
> que se revisa y se aprueba cada año.»
>
> s08-02 (segunda frase): «{rule-3}Y el análisis de riesgos se mantiene vivo, y lo implantado se mide.»
>
> `goal` s06, rótulo de `yearly`: «revisión y aprobación anual · lo constata la auditoría (anexo III, 1.1.d) · MEDIA y
> ALTA»

La tarjeta de la pregunta 3 («Análisis de riesgos, siempre; el rigor, según la categoría») ya evita el problema; no
tocarla. (Aviso para quien mantenga las lecciones, fuera de este guion: `op6-m6.ts:164` y `op6-m4.ts:261` presentan la
revisión anual como plazo general.)

**3.2 · MEDIA · pregunta 1 — se contesta con lo que la voz acaba de decir.**
s02-06, unos 20 s antes: «Y la auditoría comprueba que esto está escrito, y que hay un procedimiento por si dos
responsables chocan»; el `goal` de s02 marca en pantalla las dos casillas «roles definidos en la política» y
«procedimiento para resolver conflictos entre responsables». El enunciado da la primera («ya ha visto que la política
define los papeles») y pregunta «qué más»: la clave es la otra casilla. Es exacto (anexo III 1.1.b, literal: «Que
existen procedimientos para resolución de conflictos entre dichos responsables»), pero la pregunta es de memoria
inmediata, no de comprensión. Arreglo recomendado (acorta):
> s02-06: «{audit}Y la auditoría comprueba que todo esto está escrito en la política.»
> `goal` s02 (`audit`): la lupa marca una sola casilla, «roles definidos en la política».

Así la pregunta 1 enseña el apartado 1.1.b en su `why`, que ya lo cita. Las opciones y la clave no cambian; siguen
siendo de una sola respuesta (la 0 choca con el art. 12.2, la 2 con el art. 13.3 y con `reg` —la Unidad depende de la
Gerencia—, la 3 no está en el RD).

**3.3 · MEDIA · s05-01 (voz) — «Ahora, un papel de verdad del Consorcio».**
El documento es inventado para la pregunta (la ficha lo registra como «Supuesto de la pregunta», R26 §8) y el sello del
vídeo dice «caso de ejemplo · datos ficticios». «De verdad» afirma lo contrario y crea un hecho de canon. Arreglo
(misma longitud):
> «Ahora, un papel con el membrete del Consorcio.» (encaja con el `goal` de s05: «con el membrete "Servicio de
> Informática y Comunicaciones"»)

**3.4 · BAJA · s02-02 — «La Gerencia y la Secretaría General responden de la información y de los servicios».**
La Secretaría General es responsable del servicio **de la sede electrónica y el registro electrónico**, no de todos
(`op6-m6.ts:29`; el `goal` lo precisa: «(sede electrónica y registro)»). Arreglo (+3 palabras):
> «La Gerencia responde de la información, y la Secretaría General, de la sede y el registro. Por eso son ellas quienes
> los valoran.»

**3.5 · BAJA · pregunta 3 repite un dato del vídeo de medidas.** `medidas-arcedo` s04-03 ya dice que a nóminas le toca
`op.pl.1` con R1 en MEDIA (rótulo `pl1`). La pregunta 3 de gobierno pregunta lo mismo del mismo sistema. Exacto, pero
quien vio op6m3 la contesta de memoria. Si se quiere variar, usar otro sistema MEDIA del registro, la **sede
electrónica** (`reg`: MEDIA), en enunciado, voz, opciones y fondo de s07:
> s07-01: «La última, con dos sistemas del Consorcio. La sede electrónica es de categoría media, y la web informativa,
> básica. ¿Qué análisis de riesgos le toca a cada uno?» · opción 0: «Los dos lo necesitan, y el de la sede, además,
> semiformal» · s07-02 igual.

**3.6 · BAJA · s02-05 y el registro.** «La política también nombra al Comité…, y tiene que decir quién lo forma» no
contradice `reg:238` (la auditoría de la sede anotó «org.1: la política no recoge la estructura del comité»), porque
la voz dice lo que la política *tiene que* decir. No reescribir como «la política ya dice quién lo forma».

**3.7 · BAJA (opcional) · `goal` s07, `rule-c` «BÁSICA: aplica · MEDIA: semiformal · ALTA: formal».** El BOE llama
«informal» al requisito base; «BÁSICA: informal» haría la escalera simétrica. La lección no usa la palabra, así que es
opcional; si se añade, citar el anexo II, `op.pl.1`.

**Verificado y correcto (no tocar):** art. 12.2 («formalmente aprobada por el órgano competente», literal) y que el
órgano no se nombre; art. 12.1.d (comité); art. 28.2 (Declaración firmada por el responsable de la seguridad); art. 41
(valoran / determina la categoría); 13.2 en el rótulo del responsable del sistema; los cuatro org en todas las
categorías; normativa, procedimientos y autorización (org.4.3 «Entrada de aplicaciones en producción» y org.4.4
«Establecimiento de enlaces de comunicaciones con otros sistemas», literales); pregunta 2 (clave org.3, trampa org.2,
una sola respuesta); arts. 7, 14 y 27; `op.mon.2` (grado de implantación); INES, responsable de la seguridad, «al menos
con carácter anual» (ITS) y «el art. 32 no fija periodicidad»; las cuatro tarjetas.

---

## Nota fuera de exactitud (para la revisión de naturalidad)

Las tres cápsulas comparten imagen de «revisión»: medidas s04-05 «Es como una revisión médica», conformidad s04-02 «Es
como un chequeo médico» (con el cue llamado `car`) y gobierno s06-04 «Como la revisión del coche». Dos imágenes médicas
seguidas en el mismo bloque, y la del coche choca con el nombre del cue de conformidad. Que lo valore quien revise la
naturalidad.

## Lo que está bien y no hay que tocar

- Todas las cifras, artículos y apartados de las tres cápsulas, salvo los matices de arriba: 73 medidas, 2.1, 2.5,
  2.6.e, 28.2, 28.3, 2.2, 31 (dos años, extraordinaria que reinicia, tres meses), 33.2, 33.7, 38, anexo III 1.1 y 2.x,
  anexo IV.
- Las nueve claves de las preguntas: todas únicas y respaldadas; ninguna se contesta copiando el enunciado salvo el
  caso 3.2.
- Los cálculos (rehechos con script).
- Los datos del Consorcio: nóminas MEDIA con T y D en BAJO; web BÁSICA; Unidad de Seguridad dependiente de la Gerencia;
  jefatura del Servicio de Informática y Comunicaciones como responsable del sistema; ninguno contradice `reg` §7b.
- Las trece tarjetas de examen (5 + 4 + 4), salvo el retoque 2.1.
