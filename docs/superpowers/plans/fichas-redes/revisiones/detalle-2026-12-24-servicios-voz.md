# Cómo suena · servicios (gestion, registros, proxy, acceso-red, salud)

Revisado el 2026-12-24 sobre los `narration.json` y `storyboard.json` de las 14:21. Los textos propuestos van completos, con
su emoción y sus marcas, listos para pegar. Si cambian las marcas o la pantalla, se dice. Rutas: `op3m5`, `op3m6` y `op4m4`
son `src/data/opo/op3-m5.ts`, `op3-m6.ts` y `op4-m4.ts`. No he abierto fuentes de fuera del repo.

## ALTA

### A1 · salud-arcedo · s02-07 (y s07-01) · nadie saca del reparto el servidor roto
- **Qué falla:** se descubre que el B contesta con un error a todo, y el consejo es cambiar la pregunta. Mientras se prepara la
  página de salud, parte de los vecinos sigue recibiendo el error. En la vida real, lo primero es sacar el B a mano, porque
  el A funciona. Además, s07-01 dice «El B ya ha vuelto», y nadie había contado que saliera.
- **De paso:** la explicación se da con la metáfora («solo empujaba la puerta»), y el encargo pide darla con el dato.
- **Fuente:** razonamiento de trabajo. Que un administrador puede sacar un servidor a mano está en `op4m4:150`.
- **s02-07:** `<firm> {found}En este ayuntamiento, el balanceador solo probaba el puerto, y el B lo tenía abierto. {change}De momento, saca el B a mano, para que nadie más se lleve el error. Y luego cambia la pregunta.`
- **goal de s02:** en `change`, en vez del botón de reiniciar tachado, «el servidor B sale del reparto, a mano, y la pregunta L4 se
  cambia por una L7». **s07-01** se queda igual, y ahora encaja.

## MEDIA

### M1 · gestion-arcedo · s05-01 y s11-04 · la oficina no puede saber lo de la actualización
- **Qué falla:** quien llama desde la oficina solo nota que va lento. Las actualizaciones las suele programar Informática. Y el
  cierre no se sostiene: «bastó con preguntar en la oficina, porque un contador no dice de quién es el tráfico».
- **Fuente:** es un ejemplo del guion (ficha R33). Que el contador no dice de quién es el tráfico está en `op3m6:221`.
- **s05-01:** `<clear> {dense}Pides una lectura cada medio minuto, y ahí está. La línea se llena, afloja y se vuelve a llenar. {cause}Miras qué hay programado a esa hora. A las nueve, todos los puestos se descargan la misma actualización.`
- **s11-04:** `<engaging> {phrase}El contador te dijo cuánto tráfico había, pero no de quién era. Esta vez lo aclaró la hora. {next}En el segundo vídeo toca reconstruir una madrugada entera. {endcard}Y si quieres medirte tú, está el cuestionario de la lección.`

### M2 · gestion-arcedo · s05-04 y s05-05 · «bits» cambia de sentido, y «la segunda da varias vueltas»
- **Qué falla:** hasta aquí los bits eran tráfico. De pronto son el tamaño del contador, sin avisar. Y «la segunda» es la línea de
  un gigabit, pero quien da la vuelta es el contador.
- **s05-04:** `<steady> {fast}Los hay de dos tamaños. El pequeño es de treinta y dos bits. Con una línea de cien megabits llena, da la vuelta en menos de seis minutos. Con una de un gigabit, en treinta y cuatro segundos.`
- **s05-05:** `<firm> {hc}Si preguntas cada cinco minutos, en esa última habrá dado varias vueltas sin que te enteres. Por eso, en las líneas rápidas se lee el grande, el de sesenta y cuatro bits.`

### M3 · gestion-arcedo · s08-01 y s08-03 · la voz dice «marca de tiempo» y la pantalla, sysUpTime
- **Qué falla:** la «marca» no se ha presentado, y parece una hora del reloj. El dato es el de s05-06, cuánto tiempo lleva el
  equipo en marcha. Sin eso no se puede razonar la respuesta.
- **Fuente:** `op3m6:99`, los avisos llevan `sysUpTime.0`.
- **s08-01:** `<intrigued> {q3}En la pantalla del servidor aparecen dos inform iguales. Son del mismo conmutador y del mismo enlace caído. Los dos apuntan el mismo tiempo en marcha. ¿Qué es lo más probable?`
- **s08-03:** `<firm> {trap-3}Si se hubiera caído dos veces, el tiempo en marcha sería distinto en cada aviso. {rule-c}Antes de contar averías, comprueba que no sea el mismo aviso repetido.`

### M4 · gestion-arcedo · s09 entera (80 s, 11 marcas) · la más cargada, y la pregunta se queda a medias
- **Qué falla:** se pregunta «¿Se la das?». Después de oír que las versiones antiguas están apagadas, la respuesta es que no hay
  comunidad que dar, y la voz no lo dice. Además, s09-07 añade dos algoritmos sin explicar, que no se usan en nada más.
- **Arreglo:** quitar s09-07 y pasar su marca a s09-06. Los nombres siguen en pantalla. Las marcas quedan en el mismo orden, y el
  `goal` no cambia.
- **s09-06:** `<thoughtful> {levels}La tres se puede usar sin comprobar nada, comprobando quién pregunta, o comprobándolo y además cifrando. {priv}El Consorcio usa esta última, {algos}y con algoritmos actuales.`
- **s09-08:** `<confident> {view}Y falta decidir qué ve cada uno. El usuario del servidor solo puede leer, y solo una parte del catálogo. {answer}¿Y a la empresa? No hay comunidad que darle, así que le mandas la gráfica.`

### M5 · registros-arcedo · s05-01 · la respuesta sale de unos segundos que la voz no dice
- **Qué falla:** de oído, los dos fallos son a y cuarenta y tres. La respuesta es «cuarenta y cinco segundos después», y no hay
  forma de sacarla sin mirar. Además, «ordénalas» no tiene a qué referirse.
- **s05-01:** `<curious> {q2}Ahora ordena tú las dos averías. El conmutador apunta las dos y cuarenta y tres, y doce segundos, hora local. El servidor, la una y cuarenta y tres, y cincuenta y siete segundos, hora universal. ¿Cuándo falló la copia?`

### M6 · registros-arcedo · s07-01 · lo normal es mirar el programa de copias
- **Qué falla:** para saber cuánto se copió, cualquiera miraría primero el propio programa. Si no se dice por qué no vale, los
  flujos parecen un rodeo.
- **Fuente:** razonamiento de trabajo. Encaja con s04, donde el servidor solo apunta «destino inalcanzable». Es parte del ejemplo.
- **s07-01:** `<clear> {who}Queda una duda. ¿Cuánto llegó a copiarse? El programa de copias solo dice que falló. Y el contador del enlace no te sirve, porque suma el tráfico de todos.`

### M7 · registros-arcedo · s07-06 · corta el hilo y no da la respuesta
- **Qué falla:** la copia ya está encontrada, y llega «Para el examen, un detalle». Es un dato de memoria, y la voz ni siquiera lo
  dice («lo tienes en pantalla»). El dato ya está en `op3m6:225`.
- **Arreglo:** quitar s07-06. `norm` sale de `requiredCues` y del `goal`. Si se quiere conservar el rótulo, que entre en pequeño
  con `ipfix`. La escena acaba en s07-05, con la tarjeta.

### M8 · registros-arcedo · s08-01 y s08-02 · «registro» son dos cosas
- **Qué falla:** en todo el vídeo, los registros son las líneas de syslog, y el cierre los separa de los flujos. Aquí «registro» es
  el de un flujo. El encargo pide que la palabra no cambie de sentido.
- **s08-01:** `<intrigued> {q3}Junto al flujo de los cuarenta gigas hay otro, con el origen y el destino cambiados. Marca seiscientos megas. ¿Qué son?`
- **s08-02:** `<confident> {ok-3}Las respuestas del otro servidor. Cada sentido de la conversación es un flujo aparte.`
- **Pantalla:** en `scenario`, «hay un registro de flujo de A hacia B»; en `q`, «¿Qué recoge el registro de flujo de 600 MB?»

### M9 · registros-arcedo · s02-06 · una cuenta sin números
- **Qué falla:** «Divides ese número entre ocho, y lo que sobra es la gravedad», y no se dice qué número. En pantalla está el 187.
- **s02-06:** `<calm> {pri}En el mensaje, ese tres va dentro de otro número, el ciento ochenta y siete. {eight}Divídelo entre ocho. Salen veintitrés, la facilidad, que es la clase de programa que escribe. Y sobran tres, la gravedad.`

### M10 · registros-arcedo · s11-02 · no se sabe quién hizo qué
- **Qué falla:** «El orden señala una causa, y una llamada la confirma» es una sentencia. Después, «tocó» y «lo corrigió» no tienen
  sujeto, porque nadie ha dicho a quién se llama. Y «enseguida» no casa con un enlace que a las tres menos cuarto seguía caído.
- **s11-02:** `<warm> {person}Llamas a quien hizo el cambio, y lo confirma. Estaba previsto, pero tocó el enlace de al lado. Se dio cuenta y lo corrigió en unos minutos. La línea de ese arreglo también se perdió por el camino.`

### M11 · proxy-arcedo · s02-01, s08-01, s08-03, s08-05, s09-02, s09-03 y s11-03 · «directo» quiere decir dos cosas opuestas
- **Qué falla:** «el puesto va directo» es sin proxy, y poco después «proxy directo» es justo el que se usa para salir. En s08
  vuelve «directo» como sin proxy. Quien solo escucha se pierde. Además, en s08-03 «los nombres sin dominio» se da por sabido, y
  la pregunta 3 depende de ello.
- **Arreglo:** en la voz, «directo» solo para el tipo de proxy. `DIRECT` se queda en pantalla.
- **s02-01:** `<clear> {inside}La aplicación de expedientes está en la red de la casa, y el puesto llega a ella sin intermediarios. {proxy}Las webs de fuera tienen una parada más, el proxy.`
- **s08-01:** `<clear> {how}La sede electrónica ya la están revisando. Queda nuestro puesto. ¿Cómo sabe un navegador qué pasa por el proxy y qué no?`
- **s08-03:** `<engaging> {rules}El del Consorcio deja tres cosas sin proxy. Los nombres de una sola palabra, los del dominio interno y las direcciones internas escritas con números. {rest}Lo demás va por el proxy.`
- **s08-05:** `<confident> {fixed}Corriges la dirección y las webs vuelven a cargar. {always}Expedientes nunca falló, porque para llegar ahí no hace falta el proxy.`
- **s09-02:** `<confident> {ok-3}Por el proxy. Ese nombre tiene más de una palabra, no es del dominio interno y tampoco es una dirección con números. No encaja en ninguna de las tres reglas.`
- **s09-03:** `<firm> {trap-3}Que la web sea de la casa no cambia nada. {rule-c}El archivo compara lo que has escrito, y no sabe de quién es. Para que saliera sin proxy, habría que añadir otra regla.`
- **s11-03:** `<firm> {trap-4}Mucha gente añade al final una salida sin proxy, para no quedarse sin web. {rule-d}Pero si caen los dos, todos intentarían salir por ahí. Justo lo que no querían.`
- **Fuente:** las tres reglas, `op3m5:126-137`. «De una sola palabra» es la forma hablada de `isPlainHostName()`, un nombre sin puntos.

### M12 · proxy-arcedo · s07-02, s07-03 y s12-01 · «la casa» y «la sede»
- **Qué falla:** la vecina llama «desde su casa», y luego «quien sale desde la casa» es el Consorcio. «No le pidas que reinicie
  nada» se entiende también como dicho del proxy. Y «la vecina ha entrado en la sede» suena a que ha ido en persona.
- **s07-02:** `<confident> {ok-2}El equipo que está delante de la sede electrónica. Le pasó la petición a un servidor de dentro, y no tuvo respuesta a tiempo.`
- **s07-03:** `<firm> {trap-2}El proxy de los puestos solo atiende a los equipos del Consorcio, y ella viene de fuera. {rule-b}Así que no le pidas a la vecina que reinicie nada, y empieza por los servidores.`
- **s12-01:** `<cheerful> {recap}El puesto ya navega, y la vecina ha podido abrir la sede electrónica. {rule-1}Al proxy directo lo elige quien navega. El inverso lo pone el dueño de la web.`

### M13 · proxy-arcedo · s10-02 y s10-03 · no se ve dónde está el peligro
- **Qué falla:** «el segundo de esos nombres ya cae en la zona pública, alojada fuera». No se ha dicho qué nombres son ni qué es una
  zona, y falta el paso de ahí a «quien entregue el archivo».
- **Fuente:** `op3m5:144` y `:150`.
- **s10-02:** `<steady> {search}Primero preguntaría al servidor que reparte las direcciones. Más tarde buscaría en el DNS un nombre fijo. Si no está en el dominio interno, probaría en uno más general.`
- **s10-03:** `<thoughtful> {public}En el Consorcio, ese segundo intento ya pregunta por un nombre público, que se gestiona fuera. {risk}Y quien responda con un archivo suyo decide por dónde sale toda la navegación.`

### M14 · proxy-arcedo · s10-05 · otro tema sin enlace
- **Qué falla:** de la casilla se salta a «Lo que sí puede hacer un PAC», sin decir para qué hace falta. La pregunta 4 depende de esto.
- **s10-05:** `<engaging> {order}¿Y si un día falla el proxy? El archivo puede ofrecer varias salidas, en orden. Se usa la primera y, solo si falla, la siguiente.`

### M15 · acceso-red-arcedo · s10-01 · el historial aparece de golpe, y de oído faltan los datos
- **Qué falla:** s09-06 acaba en que, antes de comprar una herramienta, hay que preguntar si guarda el historial. En la frase
  siguiente ya existe. Y la voz pregunta «¿Qué equipo buscas?» sin decir cuáles hay ni cuándo tuvo la dirección cada uno.
- **s10-01:** `<curious> {q4}Supón que tienes ese historial, y en hora. El equipo A tuvo la dirección hasta las cuatro menos veinte. El B, desde las cuatro menos ocho. El cortafuegos apuntó las cuatro y diez, pero su reloj va cuarenta minutos adelantado. ¿Qué equipo buscas?`
- La pregunta en pantalla no cambia (A, 07:40-15:40; B, 15:52-23:52).

### M16 · salud-arcedo · s05 entera (75 s, 13 marcas) · la más cargada, y «flapping» en la voz
- **Qué falla:** dos umbrales, una cuenta, las esperas, dos fabricantes y otro problema más. Y «flapping» es un anglicismo sin
  entrada en ningún léxico.
- **Arreglo:** juntar s05-07 y s05-08, y acortar s05-06. Las marcas no cambian. «Flapping» y la copia de los valores siguen en pantalla.
- **s05-05:** `<serious> {meanwhile}Mientras tanto le sigue llegando gente, y se lleva el error. {hang}Y si el servidor se queda callado, puede tardar más.`
- **s05-06:** `<calm> {vendor}Esos números no salen de ninguna norma. Cada fabricante trae los suyos. {other}Con otros, treinta segundos y dos fallos, tardarías un minuto.`
- **s05-07:** `<thoughtful> {flap}Y vigila al servidor saturado. Sale, descansa, vuelve, le cae encima su parte y se satura otra vez. {inout}Ese ir y venir se frena pidiéndole más aciertos seguidos antes de volver.`
- **s05-08:** se quita.
- **Duración:** el guion está en 555,8 s y el tope del encargo es 560. Con todos los cambios de esta hoja queda casi igual en palabras
  (1255, antes 1248) y con un segmento menos. Hay que volver a estimarla; si se pasa, sobran B1 y B2.

### M17 · salud-arcedo · s07-02 · la cookie no se explica, y la pregunta 3 depende de ella
- **Qué falla:** «una cookie del balanceador lleva a cada vecino» no dice qué es ni dónde está. En s08-02 se resuelve con que «el
  navegador aún guarda la cookie».
- **s07-02:** `<steady> {memory}En esta web, cada trámite a medias vive en la memoria de su servidor. Eso es la sesión. {cookie}Y el balanceador deja en cada navegador una nota, la cookie. Con ella lleva a cada vecino siempre al mismo servidor.`

## BAJA

- **B1 · salud · s03-06.** Viene de hablar del Consorcio, y «Tiene una pega» parece decirlo de su página.
  `<thoughtful> {shared}Estas páginas tienen una pega. Si los dos servidores comparten la base de datos y se cae, suspenden los dos a la vez.`
- **B2 · salud · s04-01.** De oído no se separa el texto de la página.
  `<intrigued> {q1}El ayuntamiento ya tiene su página, pero la hicieron deprisa. El B pierde la base de datos y contesta con un doscientos y un texto que dice vuelva más tarde. ¿Qué cambias en el balanceador para que lo saque?`
- **B3 · salud · s08-01.** «El drenaje respeta la cookie» no lo diría nadie.
  `<intrigued> {q3}En este balanceador, la cookie sigue valiendo durante el drenaje. El A lleva diez minutos así y, de pronto, en su lista aparece una sesión recién abierta. ¿De quién puede ser?`
- **B4 · salud · s11-02.** «Tarda en sacar un servidor lo que tarden en juntarse los fallos» hay que oírlo dos veces.
  `<clear> {rule-2}Un servidor no sale hasta que se juntan los fallos seguidos. {rule-3}Para retirarlo tú, primero drenaje y después mantenimiento. {rule-4}Y antes de devolverlo, lo pruebas.`
- **B5 · acceso-red · s05-01 y s07-01.** Vienen de preguntas sobre «otra red», y nada dice que volvemos a Arcedo. «Una toma como
  esa» señala a la de la pregunta.
  `<clear> {yes}Volvemos a la sala de reuniones. El servidor ha dicho que sí, y la toma se abre. {floor}Es como si desde arriba, además de abrirte, te dijeran a qué piso subir.`
  `<clear> {printer}Esa tarde llega otro aviso de Arcedo. Han puesto una impresora antigua en una toma como la de la sala, y tampoco tiene red.`
- **B6 · acceso-red · s04-01 y s04-03.** «No se identifica nadie» parece que nadie quiera, y «la regla no coincidiría nunca» es jerga.
  `<intrigued> {q1}En otra red, un cortafuegos separa las plantas del servidor RADIUS, y nadie consigue identificarse. Falta una regla que deje pasar esas consultas. ¿Qué origen le pones?`
  `<firm> {trap-1}Con la dirección de los puestos, la regla no serviría de nada. {rule-a}Mientras se identifica, un puesto solo habla con su conmutador. Y quizá ni tenga dirección todavía.`
- **B7 · acceso-red · s05-03.** Tres datos seguidos, y el importante va el último.
  `<engaging> {attrs}En su respuesta, el servidor puede poner el número de la VLAN. Lo acompañan otros dos datos, que es una VLAN y en qué clase de red. El conmutador lo aplica.`
- **B8 · proxy · s02-05.** «Enseguida veremos dónde», y se ve seis escenas después.
  `<steady> {choose}Este se llama proxy directo, y lo elige el navegador, porque lo dice su configuración. Más adelante veremos dónde.`
- **B9 · proxy · s04-03 y s09-01.** La regla se da con la metáfora. Y el archivo no estaba roto, lo que estaba mal era su dirección.
  `<firm> {trap-1}La dirección completa de cada página la tendrías con una web sin cifrar. {rule-a}Con HTTPS, esa parte va cifrada. Dilo antes de prometer el informe.`
  `<curious> {q3}Con el puesto ya arreglado, alguien abre desde él la web pública del propio Consorcio. ¿Por dónde sale la petición?`
- **B10 · registros · s02-01 y s04-03.** «Cada línea» sale sin decir de qué, y «los dos llevar razón» no está bien construido.
  `<clear> {collector}Los equipos de red apuntan lo que les pasa, línea a línea, y lo mandan a un servidor del CPD. {syslog}Ese sistema se llama syslog.`
  `<engaging> {plus}En invierno, la hora peninsular va una hora por delante. Un equipo puede apuntar la local y otro, la universal, y los dos tienen razón.`
- **B11 · gestion · s09-03.** Sobra la coma entre el sujeto y el verbo, que al leer obliga a parar.
  `<warm> {garage}Como el código de la puerta de un garaje. Quien te vea teclearlo una vez ya puede entrar. {plain}Y aquí se ve, porque viaja sin cifrar en cada mensaje.`
- **B12 · gestion, proxy, acceso-red y salud · s01-02.** Los cuatro abren la promesa con «Vamos a ver». Las muestras aprobadas también
  lo usan, así que solo importa si se quiere variar. Por ejemplo, en `acceso-red`:
  `<confident> {title}La toma funciona. {promise}Hoy toca saber quién decide si entras y en qué red te pone. Y después, cómo se averigua qué equipo tuvo una dirección.`

## Lo que no hace falta tocar

- Las imágenes ayudan y no se pisan: coche, colegio y garaje; vigilante, factura y encuesta; recadero; telefonillo; tienda. La
  tienda sale también con el recadero, pero en otra lección.
- Los hilos vuelven al caso en el cierre. Fuera de lo dicho arriba, las preguntas se razonan.
- Pronunciación pendiente, ya apuntada en las fichas: SNMP, trap, inform y PAC.
- Si se aplica M4, quedan sin uso en la voz «SHA-256» y la entrada AES del léxico de `gestion-arcedo`.
