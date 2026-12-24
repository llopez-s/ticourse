# Cómo suena · op4m1 (nueves-arcedo y latido-arcedo)

Los textos propuestos van completos, con su emoción y sus marcas, listos para pegar. Si cambian las marcas o la pantalla, se
dice. `op4m1` es `src/data/opo/op4-m1.ts`. No he abierto fuentes de fuera del repo.

# nueves-arcedo

Revisado el 2026-12-24 sobre su `narration.json` y su `storyboard.json`, ya reescritos.

## ALTA

### A1 · nueves-arcedo · s11-01, s11-02 y s11-04 · la Gerencia pregunta si basta, y nadie le contesta
- **Qué falla:** el gancho es «te preguntan si con eso basta». El cierre da cuatro cifras y dos compras, pero nunca dice «no basta»,
  ni si el contrato se firma, ni qué tiene que decidir la Gerencia. s04-05 ya había dicho que la cifra la pone la organización, y
  ahí se queda.
- **Fuente:** `op4m1:235`, las cifras las decide cada organización. Lo de firmar es una propuesta del ejemplo.
- **s11-01:** `<cheerful> {answer}Ya puedes contestar a la Gerencia. Con ese contrato no basta. {line}Admite casi nueve horas al año, solo de la línea y sin contar los cortes avisados.`
- **s11-02:** `<steady> {sede}La sede depende de más piezas. Con estas cifras supuestas, estaría parada unas dieciocho horas al año. Se puede firmar, pero hay que hacer algo más.`
- **s11-04:** `<engaging> {second}Después, una segunda línea por otro camino. Si no comparten averías, te quedas en menos de dos horas.`
- **s11-05 (nuevo; el de hoy pasa a s11-06):** `<firm> {never}Siempre, no, porque el CPD sigue siendo uno solo. Que la Gerencia diga cuántas horas acepta, y así sabréis hasta dónde gastar.`
- **Pantalla:** en `answer`, la hoja lleva la respuesta escrita, «no basta». En `never`, se añade «decide la Gerencia: ¿cuántas horas al año?».

### A2 · nueves-arcedo · s08-01 y el `scenario` · dos respuestas defendibles
- **Qué falla:** s04 acaba de enseñar que los trabajos avisados no salen en el informe del operador. Cuatro escenas después, «el
  operador demuestra que su línea solo falló cuatro», y la clave es buscar las otras diez horas detrás de la línea. Quien haya
  atendido pensará en esos trabajos, y con razón. Además, de oído «solo falló cuatro» parece cuatro veces.
- **Fuente:** el propio guion, s04-01 y s04-02.
- **s08-01:** `<intrigued> {q3}Imagina que se firma el contrato y pasa un año. La sede ha estado parada catorce horas. Lo compruebas, y la línea solo estuvo cortada cuatro horas, trabajos incluidos. ¿Qué haces?`
- **scenario:** «Supuesto: el contrato promete un 99,9 % anual de la línea. En un año, la línea estuvo parada 4 h, trabajos incluidos, y la sede electrónica, 14 h.»

## MEDIA

### M1 · nueves-arcedo · s01-01, s01-02, s02-01 y s02-02 · «tres nueves» sale antes de saber qué es
- **Qué falla:** está en la segunda frase del vídeo, y se explica en la escena siguiente. Quien no conoce el tema oye un número sin
  sentido. Y en s02-03 aparece «la milésima parte» sin que se haya dicho que lo que falta es una milésima.
- **s01-01:** `<curious> {ask}La Gerencia de Arcedo quiere la sede electrónica siempre en marcha. {offer}Le ofrecen una línea de Internet que promete un noventa y nueve coma nueve por ciento.`
- **s01-02:** `<confident> {title}Son tres nueves, y te preguntan si con eso basta. {promise}Para contestar hay que saber cuántas horas puede fallar, de qué piezas depende la sede y en qué conviene gastar.`
- **s02-01:** `<clear> {percent}La disponibilidad es la parte del tiempo en que un servicio funciona. Se da en porcentaje, y se nombra por sus nueves. Noventa y nueve coma nueve son tres.`
- **s02-02:** `<thoughtful> {rest}Suena casi a siempre. Pero a ti te interesa lo que falta, una milésima parte, y pasarlo a horas.`
- **Pantalla:** el primer chip pasa a «cuántas horas puede fallar». El primer segmento crece tres palabras: hay que comprobar que
  `title` sigue entrando antes de los 12 s.

### M2 · nueves-arcedo · s09-02 y s09-03 · dos cuentas que de oído no salen
- **Qué falla:** de «una milésima del tiempo» se salta a «medio minuto al año» sin el paso de en medio. Y luego, diecisiete horas y
  media más medio minuto no dan «algo más de dieciocho». Falta decir que casi todo el resto viene de los servidores, a los que
  se les suponen más fallos.
- **Fuente:** `op4m1:123-140`. Los servidores van al 99 % cada uno, y su pareja pone unos 53 minutos.
- **s09-02:** `<steady> {both}Así solo paras si fallan los dos a la vez. Si cada balanceador falla una milésima del tiempo, los dos juntos fallan una milésima de esa milésima. Medio minuto al año.`
- **s09-03:** `<engaging> {bars}Mira ahora la cadena entera. A los servidores les suponemos más averías, y su pareja pone casi una hora. En total salen algo más de dieciocho, y diecisiete y media son de la línea y el encaminador.`
- **Pantalla:** en `bars`, añadir «servidores al 99 % · supuesto».

### M3 · nueves-arcedo · s02-06 y s07-03 · dos cifras inventadas que suenan a dato
- **Qué falla:** el rótulo dice «contrato supuesto» y «disponibilidades supuestas», pero la voz no. «Este cuenta por años» y «con la
  línea y el encaminador a tres nueves» se oyen como datos de Arcedo. En s05 y s08 la voz sí avisa.
- **s02-06:** `<firm> {base}Así que lo primero que buscas en el papel es eso, si cuenta por años o por meses. Este contrato, que es un ejemplo, cuenta por años.`
- **s07-03:** `<thoughtful> {sum}Supón que la línea y el encaminador tienen tres nueves cada uno. Las horas malas casi se suman. Ya no son nueve al año, son diecisiete y media.`

## BAJA

- **B1 · s03-01.** No se sabe a cuál de las dos ofertas pertenece la línea que se corta.
  `<intrigued> {q1}Hay otra oferta con los mismos tres nueves, pero por meses. Supón que, con cualquiera de ellas, la línea se corta cuatro horas seguidas y no falla más en el año. ¿Qué contrato se incumple?`
- **B2 · s04-03.** «Pide que cuenten» se oye como contar algo a alguien.
  `<firm> {stopped}Para quien quería presentar un escrito, parado es parado. Pide que esas horas cuenten, y si no lo aceptan, súmalas tú.`
- **B3 · s05-01 y s07-01.** Encaminador y balanceador salen sin decir qué hacen.
  `<clear> {router}Detrás de la línea está tu encaminador, el equipo que une la red de la casa con Internet. Supón que se avería una vez al año, y que tarda nueve horas en volver.`
  `<clear> {visit}Sigue ahora el camino de una vecina que abre la sede electrónica. Entra por la línea y pasa por el encaminador. Después, un balanceador le asigna uno de los servidores.`
- **B4 · s08-03.** «Eso va el primero en tu respuesta» no lo diría nadie.
  `<firm> {trap-3}Reclamar no serviría, porque la línea cumplió. {rule-c}El contrato promete los nueves de la línea, no los de la sede. Empieza tu respuesta por ahí.`
- **B5 · s10-01.** «Coinciden en fallar medio minuto» es forzado.
  `<curious> {q4}Otra organización tiene dos líneas, de operadores distintos. Sobre el papel, solo fallarían a la vez medio minuto al año. Este año han caído las dos juntas, tres horas. ¿Qué haces primero?`

## Lo que no hace falta tocar

- Fuera de lo dicho, las cuentas se siguen sin pantalla. Las de s02 y s05 llevan pocas cifras y repiten la misma, casi nueve horas.
  En el cierre bajan en orden, de dieciocho a once y a dos.
- MTBF y MTTR llegan después de su idea. El encargo avanza en cada capítulo, del papel a las averías, la cadena y el gasto.
- Ni la apertura, ni la hucha, ni las lámparas, ni el cierre se parecen a los de `latido-arcedo`, `wan-wifi-arcedo`,
  `sdwan-arcedo` o `capa4-arcedo`. Este guion ya no usa la radio, así que se puede quedar en `latido-arcedo`.

# latido-arcedo

Revisado el 2026-12-24 sobre su `narration.json` y su `storyboard.json`.

## ALTA

Ninguno. El hilo de la guardia se sigue de oído, y cada término llega después de su idea.

## MEDIA

### M1 · latido-arcedo · s08-05 · falta decir qué hace el que se queda sin voto
- **Qué falla:** el problema era que atendían los dos. La voz dice que el testigo «da su voto a uno, nunca a los dos», y ahí se
  para. Falta el paso que lo resuelve, que el otro deja de atender aunque esté sano. El segmento ya tiene 37 palabras.
- **Fuente:** `op4m1:197`, «solo uno sigue funcionando».
- **Arreglo:** partirlo en dos segmentos. Las marcas quedan en el mismo orden.
- **s08-05:** `<confident> {count}Si se cae el A, el B junta su voto y el del testigo. Dos de tres, y sigue.`
- **s08-06 (nuevo):** `<firm> {cut}Y si solo se corta el latido, el testigo da su voto a uno de los dos. El otro, aunque esté sano, deja de atender.`

### M2 · latido-arcedo · s02-06 y s08-06 · el Consorcio corta la guardia dos veces
- **Qué falla:** en plena noche se salta a los balanceadores de Arcedo, sin explicar qué son, y la frase siguiente es «¿Qué miras
  primero?». De oído parece que hay que mirar los de Arcedo. En s08-06 pasa igual, justo antes de la pregunta del armario.
- **Arreglo:** quitar s02-06 y contar los dos datos juntos, una sola vez, al final de s08. `consorcio` pasa de s02 a s08, delante de
  `vendor`, en `requiredCues` y en el `goal`, con su rótulo. El cambio de rótulo a «Consorcio» también pasa a s08.
- **s08-07 (antes s08-06):** `<calm> {consorcio}En Arcedo, los dos balanceadores que reparten las visitas también se relevan así. {vendor}Cómo evitan atender los dos depende de su fabricante. {paths}Y en cualquier pareja conviene que el latido tenga dos caminos distintos.`
- **s09-01** vuelve al hospital: `<intrigued> {q3}En el hospital ponen el testigo en el armario del A, porque había sitio. Una noche, ese armario se queda sin luz. El B está en otra sala, esperando, y no le pasa nada. ¿Qué hace?`

### M3 · latido-arcedo · s11-01, s11-03 y la pregunta 4 · «el panel en verde» es de `salud-arcedo`, y aquí nadie lo había visto
- **Qué falla:** «El panel también estaba en verde la noche de la impresora» da por contado algo que no ha salido. Y el panel en
  verde que engaña es la apertura y la frase final de `salud-arcedo`, del mismo bloque.
- **s11-01:** `<curious> {q4}El B lleva un año esperando, sin dar un solo aviso, y el latido llega bien. Tienes una hora acordada con el laboratorio. ¿Qué prueba te dice que está preparado?`
- **s11-03:** `<firm> {trap-4}La noche de la impresora, el B tampoco había avisado de nada. {rule-d}Y al terminar, devuelves el servicio al A y lo compruebas otra vez. La vuelta también se prueba.`
- **Pantalla:**
  - **scenario:** «Ejemplo: B lleva un año en espera, sin un solo aviso, y el latido llega bien. Hay una hora de prueba acordada con el laboratorio.»
  - **opción 2 (la trampa):** «Comprobar que B sigue sin dar avisos durante esa hora»
  - **trapWhy:** «Sin avisos, sabes que B está encendido, no que tenga todo lo que hace falta»
  - **Título de s11:** «Un año sin avisos». En el `goal`, `trap-4` pasa a «que no haya avisos solo dice que B está encendido».

### M4 · latido-arcedo · s04-01 y la `q` · «mientras lo reparan» no puede ser
- **Qué falla:** si lo están reparando, el A está apagado o en el taller, y no puede ir y venir. El problema se da antes de que
  alguien lo repare. El `goal` de s03 ya lo lleva al taller.
- **s04-01:** `<intrigued> {q1}La vuelta está puesta en automático. El A se enciende, recupera el servicio y, a los veinte minutos, se apaga otra vez. ¿Qué cambias hasta que lo reparen?`
- **q:** «¿Qué ajuste evita ese ir y venir hasta que reparen A?» En el `goal` de s03, `cause` pasa a «A, marcado como averiado, “se apaga solo”».

### M5 · latido-arcedo · s07-06 · la escena más cargada (79 s, 8 marcas), con un consejo sin porqué
- **Qué falla:** «No reinicies los dos a la vez» no explica qué pasaría, y retrasa lo que hay que hacer. La urgencia es que los dos
  escriben en los mismos datos, y llega al final.
- **s07-06:** `<firm> {dont}No esperes a que se pase solo, porque los dos están escribiendo en los mismos datos.`
- En el `goal`, `dont` se queda con una sola acción tachada, «esperar».

## BAJA

- **B1 · s07-03.** «¿Se ha ido tu compañera, o se ha quedado sin pilas?» parece decir que la compañera se queda sin pilas.
  `<warm> {radio}Es como dos personas que se turnan en un mostrador y se hablan por radio. Si la radio se calla, ¿se ha ido tu compañera, o solo faltan pilas?`
- **B2 · s02-05.** «Dar al otro por caído» no dice quién a quién, y es la espera que nota el laboratorio.
  `<thoughtful> {gap}No es instantáneo. Primero el B tiene que dar al A por caído, y luego arrancar el programa. Ese es el minuto que ha notado el laboratorio.`
- **B3 · s08-04.** «Se añade un tercero» suena a un tercer servidor.
  `<engaging> {witness}Por eso se añade un tercer voto, el testigo. Puede ser una carpeta compartida en otro equipo, un disco o algo en la nube. Vota, pero no atiende a nadie.`
- **B4 · s06-02.** De treinta y cinco se pasa a ciento cinco sin la suma.
  `<confident> {ok-2}No aguantan. A cada uno le llega la mitad de setenta, treinta y cinco. Con los setenta que ya tenía, son ciento cinco.`
- **B5 · s10-01.** «La lección de la primera noche» es una moraleja, y en el cierre «la lección» es la del curso.
  `<clear> {untested}Volvamos a la primera noche. El relevo funcionó, y aun así urgencias se quedó sin etiquetas. Nadie lo había probado antes.`
- **B6 · s12-02 y s12-03.** El latido no avisa de que el otro falta; lo que avisa es que deje de llegar. Y s12-03 junta dos frases de
  remate, cuando la ficha en pantalla dice otra cosa, «probado de ida y de vuelta».
  `<clear> {rule-1}Si el latido se calla, algo falla, pero no sabes qué. {rule-2}Nunca deben atender los dos a la vez. {rule-3}Por eso manda quien junta más de la mitad de los votos.`
  `<warm> {rule-4}Y el relevo se prueba antes de necesitarlo, la ida y la vuelta. {phrase}Con tener dos equipos no basta. {next}Las cuentas de la disponibilidad van en el otro vídeo, {endcard}y las preguntas de los dos, en la lección.`

## Lo que no hace falta tocar

- Latido, cerebro dividido, quórum y testigo no se amontonan. El latido sale en s02, y el quórum y el testigo esperan a que se
  haya visto el problema.
- La apertura (una guardia de noche) y el cierre (otra noche, y esta vez sale bien) no se repiten en otros vídeos de Arcedo. La
  radio del mostrador estaba en la versión anterior de `nueves-arcedo`; la nueva ya no la usa, así que no se repite.
- Las preguntas 2 y 3 se entienden de oído y se razonan.
