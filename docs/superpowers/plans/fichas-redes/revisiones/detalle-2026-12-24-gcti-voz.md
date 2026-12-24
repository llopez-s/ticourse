# Cómo suena · GCTI (fuentes-analista, evidencia-analista)

Revisado el 2026-12-24. Leídos enteros los dos `narration.json` y `storyboard.json`, la lección `s1m6`, las fichas G11 y G12, y
las aperturas, mensajes, preguntas y cierres del resto de vídeos de la pista GCTI (`stix-isac`, entero). Los textos propuestos
van completos, con emoción y marcas. Si cambian las marcas, la pantalla o el `goal`, se dice. Es una revisión de voz: los datos
solo se han mirado contra la lección.

## ALTA

### A1 · evidencia-analista · s08-01 · la frase, tal como está, es falsa, y «telemetría» llega sin explicar
- **Qué falla:** «La consola va a decir cero resultados haya pasado algo o no». Eso solo vale para el tramo sin datos. Si alguien
  contactó en mayo y tenía EDR, sí podría salir. El tramo se nombra después, y el «O sea, los registros…» cuelga de «ya no queda
  telemetría» y no se entiende de oído.
- **Fuente:** `src/data/s1-m6.ts:96` (el EDR llega al 3 de abril; lo que falta es del 27-02 al 02-04).
- **s08-01:** `<serious> {reply-ii}Depende de si quedaban datos. {gap}De finales de febrero al dos de abril ya no hay telemetría, lo que registran los equipos y la red. Ahí la búsqueda da cero, haya pasado algo o no.`

### A2 · evidencia-analista · s05-03 a s05-06 · el término inglés va antes que la idea, y nadie avisa de que hay tres tipos
- **Qué falla:** «La IP del servidor es atomic, porque si la partes…». Se oye el nombre sin saber que empieza una clasificación.
  La primera pista es «El tercero une varios hechos», cuando ya han pasado dos.
- **Fuente:** `:31`, `:35-40`, `:50`.
- **s05-03:** `<clear> {atomic}Los hay de tres tipos. El primero es un dato suelto, que si lo partes ya no dice nada. Por ejemplo, la IP del servidor o una dirección de correo. En inglés, atomic.`
- **s05-04:** `<calm> {computed}El segundo se calcula a partir de los datos. Por ejemplo, el hash, que es la huella de un fichero. Se llama computed.`
- **s05-05:** `<confident> {behavioral}El tercero une varios hechos. Un ejecutable recién escrito crea una tarea programada, y luego llama fuera cada minuto. A eso se le llama behavioral.`
- **s05-06**, muy apretado: `<thoughtful> {regex}El examen tiene aquí una trampa, la expresión regular. Es un patrón de texto, por ejemplo para reconocer esas llamadas. Parece un comportamiento, pero se saca de los datos, como el hash. Es computed.`

### A3 · fuentes-analista · s09-04 y s10-02 · «entra en el equipo» es mal consejo tal como suena
- **Qué falla:** quien no sabe entiende que hay que iniciar sesión en un ordenador comprometido. Lo que el vídeo enseña es a
  leer lo que apuntó. Además, «which host» y «which process» salen sin su idea en español.
- **Fuente:** `:102` (qué equipo, la red; qué proceso, el host) y criterio de trabajo.
- **s09-04:** `<calm> {exam}El examen es en inglés, así que mira qué te piden. Si es un equipo, which host, tira de la red. Si es un programa, which process, mira lo que apuntó el propio equipo.`
- **s10-02:** `<steady> {order}Si no sabes qué equipos mirar, empieza por la red. Si ya tienes uno señalado, mira lo que apuntó el propio equipo.`
- **`goal` de s10:** «ya sé cuál: entro en el equipo» → «ya sé cuál: miro lo que apuntó».

### A4 · los dos · repeticiones entre ellos y con la pista
Se verán seguidos y se nota en tres sitios. El cuarto es con otro vídeo. El punto 1 se aplica en los dos a la vez.

1. **Citar la fuente.** fuentes s09-03 y evidencia s09-04 dan el mismo ejemplo («según el EDR…, según el SOC…»). En
   fuentes es la respuesta al CISO, así que se queda allí, con contenido de verdad en vez de «pasó esto».
   - **fuentes s09-03:** `<confident> {write}Al escribirlo, pon la fuente delante. Según el EDR, en la estación se creó una tarea programada. Según el SOC, después llamó a un servidor de fuera. Así contestas a cómo lo sabemos.`
   - **evidencia s09-04:** `<steady> {cite}Con lo que sí has visto haces lo mismo. Al lado de cada afirmación va la fuente que la sostiene, y quien dude puede ir a comprobarla.` La tarjeta y la pantalla no cambian.
2. **El banco.** Explica el flujo en fuentes (s03-02) y la retención en evidencia (s08-02). La ficha G12 lo hace adrede, pero son
   dos conceptos distintos con una sola imagen, y el encargo pide una por concepto.
   - **evidencia s08-02:** `<warm> {chat}Es como un chat que borra los mensajes al mes. Si hoy no ves ninguno de enero, no quiere decir que nadie te escribiera.`
   - Cambia la marca `bank` por `chat` en `goal` y `requiredCues`. `goal`: «Un chat genérico, sin nombres, con "los mensajes se
     borran al mes" y enero vacío (`chat`)». No vale una cámara que graba encima: `coa-precios` s02-02 ya rebobina una cinta.
3. **El final.** Los dos acaban con «las doce preguntas» y una tarea para el trabajo. «Te quedan las N preguntas de la lección»
   sale además en `atribucion-cuadro`, `falacias-cti`, `feedback-madurez` y `niveles-audiencia`. Y parte de las doce se explica
   en el segundo.
   - **fuentes s10-04** (s10-03 acaba de nombrar el segundo vídeo): `<cheerful> {next}Deja las doce preguntas de la lección para cuando lo hayas visto. {endcard}Y no tardes, que el técnico ya tiene el dedo en el botón.`
     En el `goal`, «Tu turno: las preguntas de la lección…» → «Después del segundo vídeo: las preguntas de la lección…».
   - **evidencia s10-04:** `<cheerful> {next}Ahora sí, haz las doce preguntas de la lección. {endcard}Y averigua cuántos días guarda sus registros tu empresa, antes de que te haga falta.`

4. **La apertura de fuentes.** «El CISO… te hace una pregunta muy buena. ¿Eso cómo lo sabemos?» calca `casos-espejo` s01-01 («el
   CISO te hace una pregunta muy sencilla. ¿Esto ya ha pasado antes?»). La pregunta se queda; cambia la entrada.
   - **fuentes s01-02:** `<thoughtful> {title}Lo pones en tu informe, y el CISO, el responsable de seguridad, te para ahí. {ask}¿Eso cómo lo sabemos?`

## MEDIA

### M1 · fuentes-analista · s04-04 y s04-05 · parece que el otro ordenador tiene esa IP
- **Qué falla:** «aparece otro ordenador de la casa, con esa misma IP» se oye como que la IP es suya. Y «de la casa» suena a
  hogar. Es la pregunta para pensar, así que hay que entenderla a la primera.
- **s04-04:** `<intrigued> {other}Imagina que otro ordenador de la empresa también ha hablado con esa IP. ¿Lo ha hecho con el atacante?`
- **s04-05:** `<clear> {shared}No tiene por qué. Es la IP de un alojamiento compartido, un servidor con miles de webs de otra gente. Igual solo entró en una tienda.`

### M2 · evidencia-analista · s04-02 · a la pregunta le falta un dato
- **Qué falla:** se pide «¿Cuántos minutos pones?», pero la voz solo da una hora, la del correo. Quien escucha piensa que falta
  la otra, no que falte la zona, y la trampa de restar no llega a existir. Además, «Piensa en el ataque…» no deja claro si es
  el ordenador del técnico u otro caso.
- **Fuente:** `src/data/s2.ts` (09:44, el acceso directo y el ejecutable) y `canon/velvet-cicada.md:54` (02-03, 09:44, sin zona).
- **s04-02:** `<calm> {mail}Vamos con un caso que ya pasó, el ataque de marzo a Meridian. El correo trampa llegó a las [09:41|nueve y cuarenta y uno], en UTC, la hora de referencia. {edr}El EDR apunta el primer paso a las [09:44|nueve y cuarenta y cuatro], sin decir de qué zona.`
- **`goal`:** la tira del EDR pasa a «EDR · ENG-WS-041 · 02-03 · 09:44 · sin zona». s04-03 y su pregunta se quedan igual.
- **Ojo:** el canon prohíbe decir cuántos minutos hay entre las dos. Aquí no se dice, pero quien escucha hará la resta, y la
  respuesta le explica por qué no vale. `s1m6.ts:254` solo dice «mismo día», así que conviene que lo apruebe quien lleva los datos.

### M3 · evidencia-analista · s04-05 · demasiado abstracta
- **Qué falla:** «solo defiendes el orden dentro de cada fuente». No se sabe qué se defiende ni qué se puede escribir.
- **s04-05:** `<thoughtful> {within}Mientras no lo aclares, puedes contar en qué orden pasó todo según el EDR. Lo que no puedes es colocar ahí el correo.`

### M4 · evidencia-analista · s02-02 y s02-03 · lo mismo dicho tres veces, en la escena más larga (80 s)
- **Qué falla:** «solo existen mientras está encendido», «se pierde al apagar» y «si el técnico lo apaga, desaparecen» son la
  misma idea.
- **s02-02:** `<calm> {live}Ahí está lo que pasa ahora mismo, qué programas están en marcha y con quién hablan. {off}El apagado lo borra, {volatile}y por eso se llama información volátil. En inglés, volatile data.`
- **s02-03:** se quita. La marca `off` pasa a s02-02, así que en `goal` y `requiredCues` va antes de `volatile`. Su efecto de
  sonido se conserva. Se pierden unos segundos, y el vídeo sigue por encima del mínimo.

### M5 · evidencia-analista · s02-06 · «el ejecutable y la tarea programada», ¿cuáles?
- **Qué falla:** es un ordenador supuesto y no se ha hablado de ningún ejecutable ni de ninguna tarea. En fuentes salen, pero
  este vídeo se puede ver suelto.
- **s02-06:** `<warm> {disk}Entera, no. En el disco siguen el programa y la tarea programada que lo pone en marcha. {left}Y la red guarda sus propios registros. Te falta la foto de lo que estaba haciendo.`
- **`think.q`:** `Ya lo han apagado. ¿Has perdido la investigación?` La voz pregunta por «la investigación» y contesta «Entera,
  no»; la pantalla dice «el caso».

### M6 · evidencia-analista · s05-07 · «vecinos» solo se entiende si has visto el otro vídeo
- **s05-07:** `<firm> {which}Si buscas solo por la IP, te saldrán también equipos que entraron en otra web, porque la comparten miles. Mejor busca la secuencia entera.`

### M7 · evidencia-analista · s09-02 · el párrafo modelo no dice qué se buscó
- **Qué falla:** s09-03 asegura que la frase «dice qué has buscado», y no lo dice. Falta el dominio, en la voz y en la pantalla.
- **s09-02:** `<confident> {rewrite}Escríbelo así. No hemos encontrado contactos con ese dominio. El EDR llega hasta el tres de abril, y el proxy, hasta el dos de junio. De antes no conservamos telemetría.`
- **`goal`:** «Sin contactos con el dominio. El EDR llega hasta el 03-04-2026 y el proxy, hasta el 02-06-2026. De antes no se conserva telemetría».

### M8 · fuentes-analista · s02-03 y s09-01 · el hilo da un salto y luego promete una respuesta que no llega
- **Qué falla:** la pregunta es «¿cómo lo sabemos?» y s02-02 ya la contesta (EDR y SOC). De golpe «faltan tres». Al final,
  «Ya puedes contestar al CISO» abre una lista de sitios donde buscar, no respuestas.
- **s02-03:** `<engaging> {questions}Con eso contestas a medias, porque detrás vienen otras tres preguntas. ¿Ha llamado algún equipo más? ¿Qué pidió ese programa? ¿Y qué programa fue?`
- **s09-01:** `<engaging> {answer}Ya sabes dónde buscar las tres respuestas. {who}Si ha llamado alguien más, lo miras por el nombre en el DNS y por la IP en los flujos.`

### M9 · fuentes-analista · s03-01 y s03-03 a s03-05 · «flujo» sin explicar, «por allí» sin decir dónde y «dirección» con dos sentidos
- **Qué falla:** el mensaje y la respuesta hablan de flujos antes de decir qué son, y «la web que visitó» no tiene sujeto. «ve a todo el que pasa por allí» llega antes que el punto de paso. «Dirección» es la IP y, en la frase
  siguiente, la de la web. «La boca de un router» no lo dice nadie.
- **s03-01**, mensaje: `En los flujos sale hasta la página que abrió cada equipo. Con eso te sobra.`
  Voz: `<cheerful> {reply-i}Ojalá, EMBER FOX. Pero un flujo solo resume quién habló con quién. La conversación no la guarda.`
- **s03-03:** `<clear> {fields}Un registro de flujo apunta qué IP habló con cuál, cuándo, por qué puerto y cuántos datos pasaron. {not}Normalmente no lleva el contenido, ni la página que se pidió, ni el nombre del dominio.`
- **s03-04:** `<engaging> {everyone}A cambio, sale barato de guardar y ve a cualquier equipo que cruce el punto donde se mira. También a la impresora, que no lleva ningún programa de seguridad.`
- **s03-05:** `<steady> {point}Ese punto, por ejemplo una conexión del router, se llama observation point. {names}Y los registros te llegarán como NetFlow, el formato de un fabricante, o como IPFIX, el estándar de internet.`

### M10 · fuentes-analista · s08-01, s08-03 y s08-05 · escena cargada, con palabras sin explicar
- **Qué falla:** «Ves lo que pasa donde está instalado» suena a darle la razón a EMBER FOX. «Evento veintidós» llega sin decir
  qué es un evento. Y «deja en blanco la orden completa» no aclara qué orden.
- **s08-01:** `<firm> {reply-iii}Solo ves los equipos que lo llevan instalado. De los demás te quedan la red y lo que apunte Windows.`
- **s08-03:** `<confident> {dnsevent}Cada tipo de evento lleva un número. El veintidós guarda qué programa buscó cada nombre, justo lo que el DNS no te decía. {file}Y el once, cada fichero nuevo, como aquel ejecutable.`
- **s08-05:** `<thoughtful> {cmdline}Sin Sysmon, Windows también apunta cada programa que arranca, si se lo pides. Pero deja en blanco la orden con la que se lanzó. Para verla hay que activar una directiva.`

## BAJA

- **B1 · los dos · s01-01.** Nadie dice qué es Meridian, y casi toda la pista lo hace («una aeroespacial»).
  - fuentes: `<curious> {meridian}En Meridian, una empresa aeroespacial, una estación de ingeniería llamaba a un servidor de fuera cada minuto, más o menos.`
  - evidencia: `<curious> {call}Imagina que un técnico de Meridian, una empresa aeroespacial, va a apagar un ordenador. El equipo no para de llamar a un servidor raro.`
  - Tras el cambio hay que comprobar que el título entra antes del segundo 12.
- **B2 · fuentes · s05-03.** La hora del proxy corta el hilo sin decir para qué sirve.
  `<steady> {unix}Ese número tan largo del principio es la hora. Va en segundos y en UTC, la hora de referencia. Tradúcela antes de compararla con otra fuente.`
- **B3 · fuentes · s02-04.** «Consola» es aquí una herramienta y en s07-02 una ventana de órdenes.
  `<firm> {rule}Ninguna fuente contesta a las tres. Un error de principiante es abrir la herramienta que mejor conoces y querer sacarlo todo de ahí.`
- **B4 · fuentes · s04-01.** Decir qué es el puerto prepara el «va cifrado» de s05-04.
  `<curious> {filter}Empiezas por aquí. Buscas la IP del servidor y salen las llamadas de la estación. Van todas por el puerto [443|cuatro cuatro tres], el de la web cifrada, y tienen un tamaño parecido.`

- **B5 · evidencia · s09-05.** «Quita esa parte, que queda fea» se parece a `producto-bluf` s04-05 («Lo que no sabes, cállalo. Así
  pareces más seguro»). Otra presión, más propia de una oficina:
  - Mensaje: `¿Para qué cuentas que faltan datos? Solo vas a asustar al CISO.`
  - Voz: `<firm> {reply-iii}El CISO necesita saberlo, porque decide con eso. Puede pedir que se guarden más días, o asumir que ese tramo no se verá.`

## Mirado y sin cambios

- Los demás mensajes de EMBER FOX (proxy, EDR, apagado y búsqueda vacía) son creíbles: son atajos que alguien tomaría.
- «Buscó el nombre y no hay conexión. ¿Infectado?» se razona bien y no repite la pregunta de otro vídeo de la pista.
- El aviso del 2 de julio (evidencia s07) es el de `stix-isac`, pero aquí se hace la cuenta de los días, que allí solo se menciona.
- La IP compartida ya sale en `diamond-e7` y `pivot-infra`. Es un dato del caso y aquí se usa para otra cosa.
- EMBER FOX no se presenta de voz, pero la ficha en pantalla dice quién es, como en `niveles-audiencia`.
- La llamada cada minuto abre también `diamond-e7` y `kill-chain-eslabon`. Es el caso de la pista, y aquí va en pasado y con otra pregunta.
- «Pídele que espere» recuerda a «¿Lo pulsas? Espera» de `stix-isac`. Son decisiones distintas, y el cierre vuelve al técnico.
