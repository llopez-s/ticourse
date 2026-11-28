# Revisión de exactitud · op2 (A): campus-arcedo, remoto-arcedo, sdwan-arcedo

Revisor de exactitud, 2026-11-28. Solo lectura: no he tocado guiones, fichas ni registro.
Rutas: `op/` = `src/data/opo/`, `reg` = `docs/superpowers/canon/arcedo.md`, `dos` =
`docs/superpowers/sources/2026-11-27-op2-fuentes.md`.

Resumen: **ningún hallazgo BLOQUEA**. Las tres respuestas marcadas son correctas y únicas, y los cálculos cuadran.
Lo que más importa:

- En campus, la escena del dominio de fallo mezcla «planta» y «bloque».
- En remoto y sdwan, dos preguntas casi repiten un `check` de la lección (R1, S4) y otras dos se contestan casando
  palabras del enunciado (R3, S3).
- La pregunta 1 de sdwan es la misma que la 2 de ipsec-arcedo (S8).

Cada propuesta lleva su cuenta de palabras al final de su vídeo; en neto, campus queda igual (+1 palabra) y remoto y sdwan se acortan.

---

## campus-arcedo (op2m1, R06)

**Cálculos rehechos** (Python):

```
lección 48×1 / 2×10 = 2,4 ; con una caída 4,8
2 enlaces: normal 4,8 ; uno caído 9,6
3 enlaces: normal 3,2 ; uno caído 4,8
4 enlaces: normal 2,4 ; uno caído 3,2
10 enlaces: normal 0,96 ; uno caído 1,07
mínimo con uno caído y ≤ 4:1 → 4
```

Coinciden con la ficha y con `s06-04`, `s06-05`, `s07-02` y `s07-03`. La pregunta 3 solo tiene una respuesta correcta.

### C1 · MEDIA · s04-fallo (`s04-03`, `s04-04` y el `goal` `border`/`contain`): «planta» y «bloque» se mezclan

- **Qué dice.** La voz dice «Piensa en una VLAN que recorre todas las plantas», luego «Cuanto más abajo, más pequeños
  los trozos. Lo que pasa en un bloque se queda en el bloque». El `goal` dibuja «un esquema genérico de varias plantas
  con una sola VLAN que las recorre todas», y después «la frontera capa 2 / capa 3 baja hasta la distribución y el
  color se parte en un trozo por bloque».
- **Qué está mal.** Si todas las plantas cuelgan de una misma distribución (que es lo que dibuja el `goal` y lo que
  tiene la sede), la frontera *ya está* en la distribución: «bajarla hasta la distribución» no cambia nada, y no hay
  varios bloques en los que partir el color. Lo que la lección dice que encoge el dominio es poner la frontera más
  abajo, «en la distribución, o incluso en el acceso» (`op/op2-m1.ts:68`), o una VLAN por planta terminada en la
  distribución (`op/op2-m1.ts:76`, `:82`). Tal como está, la escena enseña algo que no ocurre.
- **Arreglo propuesto** (no cambia la duración). Dejar el esquema en un solo bloque y bajar la frontera hasta el acceso:
  - `goal` (`border`/`contain`): «La frontera "capa 2 / capa 3" baja de la distribución al conmutador de cada planta y
    el color se parte en un trozo por planta (`border`); un tabique encierra cada planta: "lo que pasa en una planta se
    queda en la planta" (`contain`)».
  - `s04-04`: «<engaging> {border}Por eso importa dónde pones la frontera de capa tres. Cuanto más abajo, más pequeños
    los trozos. {contain}Lo que pasa en una planta se queda en esa planta.»
  - Si se prefiere conservar la frase de la lección («lo que pasa en un bloque…»), la alternativa es dibujar dos bloques
    de distribución unidos por un núcleo, con la VLAN cruzándolo, y bajar la frontera del núcleo a la distribución.
    Pero entonces s04 enseña justo el escenario de la pregunta 2, que quedaría resuelta de antemano. Por eso recomiendo
    la versión «por planta».
  - Cambiar en consonancia el icono del cierre (`s08-cierre` `goal`: «el tabique de la planta») y la línea `rule-b`
    del `goal` de s05 («la frontera, abajo; cada avería, en su bloque» → «la frontera, abajo; cada avería, en su
    trozo»), para que el vídeo no llame «bloque» a dos cosas distintas.

### C2 · MEDIA · s05-p2, `s05-02`: «el dominio de fallo es todo el campus»

- **Qué dice.** «El núcleo ya lleva capa dos, y el dominio de fallo es todo el campus.»
- **Qué está mal.** La lección dice que un problema de capa 2 afecta «a todos los conmutadores por los que se extiende
  esa VLAN» (`op/op2-m1.ts:68`), no a todo el campus. Las demás VLAN de cada edificio no entran en ese dominio. Es justo
  la precisión que la pregunta quiere enseñar.
- **Arreglo.** `s05-02`: «<confident> {ok-2}Una tormenta en esa VLAN cruzaría de un edificio al otro. El núcleo ya lleva
  capa dos, y el dominio de fallo abarca los dos edificios.» (+1 palabra.)

### C3 · BAJA · s07-p3, `s07-01`: el 4:1 de la pregunta suena a la cifra de Cisco

- **Qué dice.** En la voz, «No quieren pasar de cuatro a uno ni con una subida caída». El `scenario` sí pone «Criterio
  propio».
- **Qué está mal.** Diez segundos antes, `s06-06` ha dicho «hasta cuatro a uno» como orientación de Cisco entre
  distribución y núcleo (`op/op2-m1.ts:206`). Quien solo escuche puede creer que 4:1 es la cifra de Cisco para el
  acceso, que es 20:1 (`op/op2-m1.ts:212-214`).
- **Arreglo.** `s07-01`: «… y subidas de diez. Por criterio propio, no quieren pasar de cuatro a uno ni con una subida
  caída. ¿Cuántas necesitan, como mínimo?» (+3 palabras; si falta tiempo, quitar «como mínimo» de la voz, que ya
  está en el panel).

### C4 · BAJA · s02-capas, `s02-03`: «el núcleo, que solo une distribuciones»

- **Qué dice.** «Y la circunvalación es el núcleo, que solo une distribuciones, y solo en capa tres.»
- **Qué está mal.** La lección dice que el núcleo «une las distribuciones» y es «solo capa 3» (`op/op2-m1.ts:29`).
  El primer «solo» no está en la fuente: de lo que no suele hacer el núcleo, la lección cita llevar VLAN de usuario y
  aplicar políticas complejas (`op/op2-m1.ts:37`).
- **Arreglo.** `s02-03`: «… {core}Y la circunvalación es el núcleo, que une las distribuciones, y solo en capa tres.»

### C5 · BAJA · s02-capas, `s02-05` y `goal` `three`: «la sede tiene uno»

- **Qué dice.** «… recomienda núcleo dedicado a partir de tres bloques de distribución, y la sede tiene uno.» El rótulo
  dice «la sede: 1 bloque».
- **Qué está mal.** No es falso (`op/op2-m1.ts:48`, «Con un único bloque de distribución»), pero la misma línea
  añade que el CPD, que el gancho acaba de enseñar «bajo el mismo techo», podría contarse como un segundo bloque, y aun
  así serían dos. Un espectador atento puede preguntarse por el CPD.
- **Arreglo.** Solo en pantalla, sin tocar la voz: rótulo `three` «guía de Cisco: núcleo dedicado con 3 o más bloques
  de distribución · la sede: 1 bloque (2 si se contara el CPD: sigue por debajo de 3)».

### C6 · BAJA · s04-fallo, `goal` `cabinet`: el armario compartido puede parecer la sede

- **Qué dice.** «Dos distribuciones en un mismo armario con un único enchufe», sin rótulo de origen.
- **Qué está mal.** No se sabe dónde están DIST1 y DIST2 (§9 de la propia ficha), y la escena viene justo después de
  enseñar la sede.
- **Arreglo.** Añadir al rótulo `cabinet`: «· ejemplo genérico, no la sede».

---

## remoto-arcedo (op2m3, R08)

Sin cálculos.

### R1 · MEDIA · s05-p2, pregunta 2: casi repite el check de la lección

- **Qué dice.** «¿Qué componente genera las credenciales de la sesión y da la orden al PEP?». Opciones: el motor de
  políticas (trampa), el PEP, el agente del portátil y el administrador de políticas (la correcta).
- **Qué está mal.** El check `op/op2-m3.ts:218-230` tiene tres de estas cuatro opciones (el motor, el PEP y el agente;
  la cuarta allí es la pasarela VPN). Su respuesta correcta ya nombra al administrador de políticas («junto con el
  administrador de políticas», `:222`), y su explicación da la respuesta de esta pregunta palabra por palabra: «el
  administrador de políticas la ejecuta dando órdenes al PEP» (`:229`). Es la misma pregunta vista desde el otro lado,
  con las mismas opciones. Además, `s04-04` acaba de decir «el administrador de políticas lo ejecuta y da las
  credenciales de la sesión», así que la respuesta se saca repitiendo la frase anterior.
- **Arreglo propuesto.** La decisión de revocar va dada en el enunciado, para no volver a preguntar quién decide, que
  es lo que pregunta el check. Se pregunta solo quién corta y por orden de quién (`:199`):
  - `scenario`: «Confianza cero según la NIST SP 800-207. El motor de políticas acaba de decidir revocar un acceso,
    porque el equipo ya no cumple la política.»
  - `q`: «¿Cómo se corta esa conexión?»
  - `options`: «La corta el propio motor de políticas, que es quien ha decidido» (trampa, `trap: 0`) · «La termina el
    PEP, por orden del administrador de políticas» (correcta, `answer: 1`) · «La corta el agente del portátil por su
    cuenta, sin orden de nadie» · «Sigue abierta hasta que el usuario cierre la sesión».
  - `why`: «El motor decide; el administrador da la orden al PEP, y el PEP termina la conexión.»
  - `trapWhy`: «El motor decide y deja constancia, pero no ejecuta: eso pasa por el administrador y el PEP.»
  - Voz `s05-01`: «<curious> {q2}Vamos con la central. El motor acaba de decidir retirar un acceso, porque el equipo ya
    no cumple. ¿Cómo se corta esa conexión?» · `s05-02`: «<confident> {ok-2}La corta el lector de la puerta, por
    orden del administrador de políticas.» · `s05-03` se queda como está.
  - Comprobación: el motor «concede, deniega o revoca» (`:199`); el administrador «da órdenes al PEP» (`:199`); el PEP
    «habilita, vigila y termina» las conexiones (`:199`). El agente es una parte del PEP, pero no actúa «sin orden de
    nadie», y la cuarta opción contradice la revocación que da el enunciado. Solo la b es correcta. No hace falta decir
    qué comprueba la política (la lección dice que «depende del producto», `:177`), porque la revocación ya va dada. Las
    opciones ya no repiten las del check, y la tarjeta «PDP: decide y ordena. PEP: abre, vigila y corta» sigue valiendo.
    En la voz quita 7 palabras.

### R2 · MEDIA · s04-cero, `goal` `pdp`: el rótulo iguala PDP con el motor de políticas

- **Qué dice.** «PDP (Policy Decision Point) = motor de políticas (Policy Engine): concede, deniega o revoca, y lo
  registra» · luego, aparte, «administrador de políticas…».
- **Qué está mal.** El PDP lo forman el motor *y* el administrador de políticas (`op/op2-m3.ts:199`). Tal como está
  escrito, el rótulo dice que PDP = motor, y eso es justo la confusión del examen. La voz sí lo dice bien («La central
  es el punto de decisión. El motor… y el administrador…»).
- **Arreglo.** `goal` `pdp`: «La central se abre en dos, bajo el rótulo "PDP (Policy Decision Point) = motor +
  administrador de políticas": "motor de políticas (Policy Engine): concede, deniega o revoca, y lo registra" (`pdp`) ·
  "administrador de políticas (Policy Administrator): abre o cierra el camino y genera las credenciales de la sesión"
  (`pa`)».

### R3 · MEDIA · s07-p3, pregunta 3: se contesta casando palabras

- **Qué dice.** `q`: «¿Qué cambio deja una sola entrada que vigilar?». Correcta: «Entrar en un equipo de salto muy
  vigilado y saltar desde él».
- **Qué está mal.** «Una sola entrada que vigilar» se casa con «un equipo… muy vigilado»: es la única opción que habla
  de una entrada y de vigilancia, así que se acierta sin saber qué es un bastión. El brief pide evitarlo.
- **Arreglo.** Sacar la pista de la pregunta y quitarla de la opción:
  - `scenario`: «En otra organización, los administradores entran desde fuera, por escritorio remoto, en cada uno de sus
    treinta servidores. Les preocupa tener treinta accesos de administración expuestos.»
  - `q`: «¿Qué cambio de diseño responde a esa preocupación?»
  - Opción correcta: «Entrar en un único equipo intermedio y saltar desde él a los servidores». Las demás, sin cambios.
  - Voz `s07-01`: «<intrigued> {q3}La última es de otra organización. Sus administradores entran desde fuera, por
    escritorio remoto, en treinta servidores, uno a uno. ¿Qué cambiarías en el diseño?» (misma duración).

### R4 · BAJA · s02-tunel, `s02-06`: «la de confianza cero va al revés»

- **Qué dice.** «Y la de confianza cero va al revés. Quiere que llegues a lo que usas sin pasar por la sede.»
- **Qué está mal.** La SP 800-207 «no habla de túnel dividido, pero empuja en sentido contrario» (`op/op2-m3.ts:113`).
  La ficha de pantalla `g3` lo matiza bien; la voz sola puede dejar la idea «la 800-207 recomienda el túnel dividido»,
  que es una trampa de examen.
- **Arreglo.** `s02-06`: «<firm> {g3}Y la de confianza cero ni lo nombra, pero empuja al revés. Quiere que llegues a lo
  que usas sin pasar por la sede. …» (+3 palabras).

### R5 · BAJA · s04-cero, tarjeta de `s04-06`: «Postura: el estado del equipo, no solo quién entra»

- **Qué está mal.** La postura es el estado de seguridad del dispositivo en el momento del acceso (`op/op2-m3.ts:177`);
  «quién entra» no forma parte de ella. La tarjeta mezcla la definición con la frase de la voz.
- **Arreglo.** `exam.text`: «Postura: el estado de seguridad del equipo al acceder».

### R6 · BAJA · s03-p1, pregunta 1: la medida no se ha explicado antes

- La respuesta (dejar activa solo la interfaz del túnel, o un cortafuegos personal) es correcta y única
  (`op/op2-m3.ts:111`, `:177`), pero la voz de s02 no la menciona: la pregunta evalúa algo que el vídeo no ha contado.
  Además, la explicación del laboratorio `opl2c` dice esa misma medida (`op/labs-op2.ts:198`, «conviene dejar activa
  solo la interfaz del túnel»), aunque allí la tarea es clasificar y no se pregunta por la medida.
- **Arreglo opcional.** Si cabe, en `s02-04` añadir tras «el portátil hace de puente»: «Y ojo, que la wifi o los datos
  móviles abren otra puerta.» (+10 palabras; se compensa quitando la segunda frase de `s04-05`, como prevé la ficha).

---

### R7 · BAJA · s03-p1, `trapWhy` de la pregunta 1: MOBIKE también lo recomienda la SP 800-77r1

- La SP 800-77r1 recomienda activar MOBIKE en los servidores de acceso remoto (`op/op2-m3.ts:61`). Por la finalidad
  que pone la pregunta («para que esa otra conexión no se salte el túnel»), la trampa no es defendible. Aun así,
  quien recuerde que «la 800-77r1 recomienda MOBIKE» puede dudar. Conviene que el `trapWhy` lo diga.
- **Arreglo.** `trapWhy`: «La SP 800-77r1 recomienda MOBIKE, pero para no perder el túnel al cambiar de red; no
  cierra la otra interfaz.»

**Duración (remoto).** Con R1, R3 y R4 la voz pierde unas 6 palabras en total; con R6 (+10) y su recorte en `s04-05`
queda igual. No hace falta quitar nada más.

---

## sdwan-arcedo (op2m4, R09)

Sin cálculos.

### S8 · MEDIA · s03-p1, pregunta 1: es la misma pregunta que la 2 de ipsec-arcedo (mismo bloque)

- **Qué pasa.** `video/ipsec-arcedo/narration.json` `s05-01` (op2m2) pregunta «¿Qué direcciones IP verá en claro esa
  captura?» de un túnel ESP. La correcta son los dos extremos del túnel, y la trampa, las direcciones internas. La
  pregunta 1 de sdwan pregunta qué ve el proveedor de Internet de un túnel cifrado entre dos Edges, con la misma
  correcta (los dos extremos) y la misma trampa («cada aplicación de los puestos, con su dirección interna»). Son dos
  vídeos seguidos del mismo bloque: quien vea los dos responde lo mismo dos veces.
- **Arreglo propuesto** (la idea que s02 cuenta con los mensajeros, quién manda en la red de encima, apoyada en
  `op/op2-m4.ts:51`: «forman una superposición propia, que gestiona el proveedor del servicio SD-WAN o la propia
  organización»):
  - `scenario`: «Supuesto: el Consorcio tiene una SD-WAN, con túneles entre el Edge de cada oficina y el de la sede,
    por el MPLS y por Internet.»
  - `q`: «¿Quién gestiona esa red de túneles?»
  - `options`: «El operador del MPLS, porque los túneles cruzan su red» (trampa, `trap: 0`) · «La propia organización, o
    el proveedor que le presta el servicio SD-WAN» (correcta, `answer: 1`) · «Cada operador, el tramo de túnel que pasa
    por su red» · «Nadie: los Edges montan los túneles solos y no hay nada que gestionar».
  - `why`: «Los Edges forman una superposición propia, que gestiona la organización o su proveedor de SD-WAN.» ·
    `trapWhy`: «El operador solo lleva paquetes entre dos Edges; la red de encima no es suya.»
  - Voz `s03-01`: «<intrigued> {q1}Una para arrancar. Supón que el Consorcio ya la tiene, con túneles entre el edge de
    cada oficina y el de la sede. ¿Quién gestiona esa red de túneles?» · `s03-02`: «<confident> {ok-1}El Consorcio, o
    quien le preste el servicio. Como los mensajeros, que deciden el reparto aunque el tren sea de otros.» · `s03-03`:
    «<firm> {trap-1}Lo que despista es que los túneles cruzan la red del operador. Pero él solo lleva los paquetes.
    {rule-a}O sea, el operador pone la red de debajo, y la de encima es tuya.»
  - Comprobación: el operador «solo ve tráfico entre dos Edges» (`:51`). Hay un controlador que gestiona la
    superposición (`:71`), así que «nadie» no vale. Solo la b es correcta. Se distingue del check `:53-67` (cuál es un
    overlay) y de `op2m4q3` (por qué la VPN MPLS no lo es), aunque la explicación de q3 (`:248`) nombra a quien gestiona:
    aquí no se pide definir el overlay, sino reconocer de quién es. La tarjeta `rule-a` sigue valiendo. En la voz quita
    unas 8 palabras.
  - Si se aplica S8, S1 sobra. Si se mantiene la pregunta actual, aplicar S1.

### S1 · MEDIA · s03-p1, pregunta 1 y `s03-02`: «y nada más» no está garantizado

- **Qué dice.** El `scenario` pone túneles cifrados por el MPLS y por Internet. `s03-02` dice: «Paquetes entre los dos
  edges, y nada más».
- **Qué está mal.** El escenario no excluye que la oficina tenga salida directa a Internet, que es un criterio de
  política obligatorio (`op/op2-m4.ts:100`) y que el propio vídeo explica justo después (`s04-02`, pregunta 2). Con esa
  salida, el proveedor de Internet de la oficina vería también ese tráfico, y también el canal hacia el controlador si
  pasara por esa línea. La opción correcta sigue siendo la única defendible, pero el «y nada más» de la voz es falso en
  ese caso, y la pregunta 2 hace pensar al espectador en ello.
- **Arreglo.**
  - `scenario`: «Supuesto: el Consorcio tiene una SD-WAN, con túneles cifrados entre el Edge de una oficina y el de la
    sede, por el MPLS y por Internet, y sin salida directa a Internet en la oficina.»
  - Voz `s03-01`: «… con túneles cifrados entre el edge de una oficina y el de la sede, y todo va por ellos. ¿Qué ve
    pasar el proveedor de Internet de esa oficina?»
  - `s03-02`: «<confident> {ok-1}Paquetes entre los dos edges. Como el revisor, que ve al mensajero y la saca, pero no
    lo que lleva dentro.»

### S2 · MEDIA · s02-capas, `s02-04` y `goal` `bag`: la saca cerrada presenta el cifrado como algo de la superposición

- **Qué dice.** «Y el revisor del tren solo ve a un mensajero con una saca cerrada»; en pantalla, «saca cerrada y
  precintada». Llega antes de hablar de cifrado.
- **Qué está mal.** La superposición no va cifrada por definición. `ENCRYPTION` es un criterio de política que decide
  qué flujos se cifran (`op/op2-m4.ts:135`), y la «cifrada homogénea» es una variante aparte (`:135`). La imagen enseña
  «el operador nunca ve lo de dentro», y eso solo es cierto si el túnel va cifrado. La pregunta 1 lo arregla diciendo
  «cifrados», pero la imagen ya ha fijado la idea.
- **Arreglo.** `s02-04`: «… {bag}Y si la saca va cerrada, el revisor del tren solo ve a un mensajero con su saca.»
  `goal` `bag`: «… una saca cerrada y precintada, rotulada "si el túnel va cifrado"».

### S3 · MEDIA · s05-p2, pregunta 2: se contesta casando «directa» con «propia oficina»

- **Qué dice.** «Su política activa la salida directa a Internet para el correo en la nube. ¿Por dónde sale ese correo
  hacia Internet?». Correcta: «Por el acceso a Internet de la propia oficina».
- **Qué está mal.** La ficha lo reconoce: `s04-02` ya ha dado la definición, y «directa» lleva a «la propia oficina» sin
  pensar. La pregunta mide si se recuerda el nombre, no si se entiende la idea, y el brief pide cambiar las preguntas
  que se contestan copiando el enunciado.
- **Arreglo propuesto** (misma trampa, en sentido contrario, apoyada en `op/op2-m4.ts:107`):
  - `scenario`: «En otra red, una oficina con SD-WAN tiene MPLS e Internet. Su política manda el correo en la nube por el
    túnel de Internet hasta la sede central, y allí sale a Internet.»
  - `q`: «¿Está usando la salida directa a Internet?»
  - `options`: «Sí, porque usa la línea de Internet de la oficina» (trampa, `trap: 0`) · «No: sale a Internet en la
    central, aunque viaje por la línea de Internet» (correcta, `answer: 1`) · «Sí, porque el destino está en la nube» ·
    «No, porque la salida directa solo puede ir por el MPLS».
  - `why`: «Salida directa es salir a Internet en la propia oficina, sin pasar por la central.»
  - `trapWhy`: «Usar la línea de Internet como camino hasta la central no es salir por ella.»
  - Voz `s05-01`: «<curious> {q2}Ahora, fuera del Consorcio. Una oficina con SD-WAN manda el correo en la nube por el
    túnel de Internet hasta la central, y sale allí. ¿Es salida directa?» · `s05-02`: «<confident> {ok-2}No. Sale a
    Internet en la central, aunque el camino sea la línea de Internet.» · `s05-03`: «<firm> {trap-2}Lo que despista es
    la línea de Internet, pero aquí solo hace de camino. {rule-b}Salida directa es salir por tu propia puerta.»
  - El `goal` de s05 cambia en consonancia (en `ok-2`, la flecha va de la oficina a la central por el túnel y sale
    allí; en `trap-2`, la glosa «la línea es el camino, no la salida»). La tarjeta «Salida directa: a Internet en la
    oficina, sin la central» sigue valiendo.

### S4 · MEDIA · s07-p3, pregunta 3: es el check de la cifrada homogénea al revés

- **Qué dice.** «Según la RFC 10090, ¿qué tiene que ser seguro en cualquier caso?». Correcta: el canal entre el Edge y
  su controlador. Trampa: todo el tráfico de datos en IPsec.
- **Qué está mal.** El check `op/op2-m4.ts:138-151` tiene la misma pareja de opciones con los papeles cambiados («Solo
  el canal de control…», `:144`, frente a «Todo el tráfico…», `:145`), y su explicación da esta respuesta palabra por
  palabra: «El canal controlador-Edge tiene que ser seguro siempre, se cifre o no el tráfico de datos» (`:149`). Además,
  `s06-02` acaba de decirlo. La ficha la defiende, pero queda demasiado cerca.
- **Arreglo propuesto** (sobre ZTP, que el vídeo ya escenifica, apoyado en `op/op2-m4.ts:130` y `:71`). La RFC no
  aparece como quien «delega» nada: la lección solo dice que el cómo «depende de cada fabricante, y las fuentes de esta
  lección no lo detallan» (`:130`), así que se pregunta por lo que la RFC *no detalla*:
  - `scenario`: igual que ahora.
  - `q`: «¿Qué parte de ese estreno no detalla la RFC 10090?»
  - `options`: «Que el canal entre el Edge y el controlador sea seguro» (trampa, `trap: 0`) · «Cómo se identifica el
    Edge y cómo llega a confiar en el controlador» (correcta, `answer: 1`) · «Qué es aprovisionar sin intervención» ·
    «Que el plano de control esté lógicamente centralizado».
  - Comprobación: la RFC exige el canal seguro (`:71`, `:130`), define el ZTP (`:130`) y dice que el plano de control
    está lógicamente centralizado (`:71`). Cómo se identifica el equipo y cómo confía en el controlador «depende de cada
    fabricante» y las fuentes no lo detallan (`:130`). Solo la b es correcta.
  - `why`: «La RFC define el ZTP y exige el canal seguro; el cómo depende de cada fabricante.» · `trapWhy`: «El canal
    seguro no es un detalle que falte: la RFC 10090 lo exige.»
  - Voz `s07-01`: «… Supón que a una oficina del Consorcio le llega un edge nuevo, y alguien lo enchufa sin que vaya
    ningún técnico. ¿Qué parte no detalla esa RFC?» · `s07-02`: «<confident> {ok-3}Cómo se presenta el edge y cómo
    llega a fiarse del controlador. Eso lo pone cada fabricante.» · `s07-03`: «<firm> {trap-3}El canal seguro no se
    negocia, ese sí lo exige la RFC. {rule-c}Lo obligatorio es proteger la línea del jefe de reparto.» (la tarjeta
    `rule-c` sigue valiendo).
  - El rótulo `ztp2` de s06 ya dice «cómo se identifica y cómo confía en el controlador: lo pone cada fabricante». Para
    que la voz lo haya contado antes, `s06-04` puede acabar en «… Eso es el aprovisionamiento sin intervención. Cómo se
    presenta y en quién confía, lo decide cada fabricante.» (+11 palabras; se compensa quitando «Siempre en un sentido,
    no de ida y vuelta» de `s04-03`, como ya prevé la ficha).

### S5 · MEDIA · s06-control, `s06-01` y `goal` `who`: «quién reparte esas reglas» atribuye al controlador algo que la lección no dice

- **Qué dice.** «Falta saber quién reparte esas reglas. Es un sistema central, el controlador…»; en pantalla, «¿quién
  reparte la política?».
- **Qué está mal.** Según la RFC 10090, el controlador es un «sistema lógico que gestiona la superposición» y puede
  incluir un reflector de rutas (`op/op2-m4.ts:71`; `dos` §11.1, RFC 10090 §2). Ninguna fuente dice que reparta la
  política de aplicaciones: eso es lo que hacen los productos (y hay quien lo atribuye al orquestador, que no tiene
  definición). Lo que sí dice la lección es que la configuración del ZTP llega por el canal Edge–controlador
  (`:130`). Además, «un sistema central» se queda corto: es lógicamente centralizado, aunque puede estar repartido
  (`:71`).
- **Arreglo.** `s06-01`: «<clear> {who}Falta saber quién gestiona todo esto. {controller}Es el controlador, un sistema
  lógico que lleva toda la red de encima.» `goal` `who`: «¿quién gestiona la red de encima?».

### S6 · BAJA · s08-cierre, `s08-02`: «el controlador lo gobierna todo»

- **Arreglo** (mismo motivo que S5): «<clear> {rule-2}Cada aplicación va por el camino que marca su política, según lo
  que se mide. {rule-3}Y el controlador gestiona la red de encima, por un canal seguro.»

### S7 · BAJA · s04-camino, `s04-02`: «sin pasar por la sede»

- **Qué está mal.** La lección llama «sede» a cada sitio («salir directamente a Internet desde la sede»,
  `op/op2-m4.ts:100`) y «central» a la sede central (`:107`). En el vídeo, «la sede» es la central. Dentro del vídeo se
  entiende, pero choca con el texto de la lección y con la glosa de pantalla («en la propia sede, sin pasar por la
  central»).
- **Arreglo.** `s04-02`: «… si va cifrada o si sale a Internet allí mismo, sin pasar por la sede central.» En el
  `goal` `policy`, glosa «salida directa a Internet en la propia oficina, sin pasar por la central».

**Duración (sdwan).** Con S8, S2, S3, S4 (más la frase de `s06-04`, +11), S5, S6 y S7, la voz pierde en total unas 14
palabras. No hace falta quitar «Siempre en un sentido, no de ida y vuelta» de `s04-03`; queda como recorte de reserva.

**Duración (campus).** C1 (+1), C2 (+1), C3 (+3) y C4 (0) suman unas 5 palabras, unos 2 s sobre 332,4. Se compensa
quitando «como mínimo» de la voz de `s07-01` (−2), que ya está en el panel, y «Por ejemplo,» de `s06-04` (−2).

---

## Qué más se ha cotejado (sin hallazgos)

- `op2s1` fase 3 (f3t1 a f3t5, `op/supuestos/op2s1.ts:424-505`): ninguna pregunta de remoto la repite. La lectura de
  la SP 800-207 en el vídeo («va al revés») coincide con f3t4 («va en sentido contrario»). `op2s2` no tiene tareas
  de acceso remoto ni de SD-WAN.
- `reg` §9, puntos 49–63: ninguno choca con estos tres vídeos. sdwan respeta el §9.61, porque no presenta el filtro
  del proveedor como salida a Internet.
- Otros vídeos de la pista (`video/*-arcedo/`): `mpls-sara-arcedo` dice «la SD-WAN sí lo es [un overlay] (lección
  op2m4)», coherente con sdwan. `wan-wifi-arcedo` sigue la misma versión MPLS + respaldo IPsec. Ningún otro vídeo
  dibuja DIST1/DIST2, el bastión ni la confianza cero. La única repetición encontrada es S8.

## Lo que está bien y no hay que tocar

- **campus.** Las capas y el núcleo colapsado de la sede (`op/op2-m1.ts:29`, `:42`, `:48`; `reg` §7e). El ejemplo
  2,4:1 → 4,8:1 y «el doble» (`:186-203`). Las cifras de Cisco 20:1 y 4:1 rotuladas como valor del fabricante, no norma
  (`:206`, `:254`). La pregunta 1: una sola correcta, el enunciado aclara cómo suben las demás plantas y no da por hecho
  nada de VRRP (`reg` §6, §9.26). La pregunta 2: la trampa del núcleo de capa 3 tienta y no es defendible. La
  pregunta 3: cálculo correcto, una sola respuesta, y es la operación inversa de los ítems de la lección. «Doscientos
  puestos y un CPD bajo el mismo techo» cuadra con `reg` §2 y `op/op2-m1.ts:48`. El CPD no se une a nada en el dibujo.
- **remoto.** Las tres guías del túnel dividido, bien atribuidas y con las secciones correctas en pantalla
  (`op/op2-m3.ts:111-113`). El 01:58, `adm-reg`, `198.51.100.77` y el «análisis preliminar» solo en pantalla y como en
  `reg` §7b. No se dice qué pedía la VPN además de la contraseña. El motor y el administrador, bien en la voz de
  `s04-04`. El PEP partido en agente y pasarela (`:199`). Escritorio remoto directo e indirecto, y la pasarela con 443 y
  3391 frente al 3389, todo rotulado como valor de Microsoft (`:235-248`). El bastión como idea de diseño y «el
  Consorcio no tiene ninguno fijado» (`:252`; `reg` §7e). La pregunta 1 (correcta y única). La trampa de la pregunta 3
  (puertos de la pasarela).
- **sdwan.** El gancho con lo de hoy (MPLS principal, Internet de otro proveedor solo de respaldo, las tres públicas
  `198.51.100.31` a `.33` y `203.0.113.10`), que cuadra con `op/op2-m4.ts:29`, `:161` y `reg` §7e. El rótulo
  permanente «supuesto · el Consorcio no tiene SD-WAN». La pregunta 2 en otra red, porque las oficinas no tienen salida
  a Internet. Subyacente y superpuesta, UCS Public y Private, TVC (`:37-51`). Las tres métricas en un sentido
  (`:100`). Los umbrales, de la política y del fabricante (`:100`, `:204`). Controlador y ZTP en la RFC 10090,
  orquestador y SSE sin definición, SASE como concepto de Gartner que amplía Mplify 117.1, todo en la tabla de s06
  (`:71`, `:130`, `:155`, `:204`). En la pregunta 3, la trampa de la cifrada homogénea está bien descrita como opción y
  no como obligación (`:135`).
