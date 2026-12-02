# Exactitud de la ampliación · proxy-arcedo (op3m5) y medidas-arcedo (op6m3)

Revisor de exactitud, 2026-12-02. Solo lectura, salvo este informe. Rutas: `op/` = `src/data/opo/`, `dos3` y `dos6` = los
dosieres de op3 y op6 en `docs/superpowers/sources/`, `reg` = `docs/superpowers/canon/arcedo.md`.

Además de la lección, el dosier y el registro, he contrastado dos fuentes descargadas hoy: el **texto consolidado del
RD 311/2022** (boe.es, BOE-A-2022-7191) y la página de **Mozilla (MDN) sobre el archivo PAC**, la referencia habitual
según la lección (`op/op3-m5.ts:120`).

| Vídeo | BLOQUEA | MEDIA | BAJA |
|---|---|---|---|
| proxy-arcedo | 0 | 3 | 4 |
| medidas-arcedo | 0 | 2 | 4 |

Las diez claves son correctas y ninguna pregunta tiene dos respuestas. Las cuatro preguntas nuevas (3 y 4 de cada vídeo)
no copian ningún ítem del quiz, los checks, los supuestos, los laboratorios ni el banco. La que sí repite es una anterior:
la 1 de proxy (PX1).

Los textos propuestos para el panel y las tarjetas caben en los límites del validador (contados con un script:
`scenario` 160, `q` 110, opción 70, `why` y `trapWhy` 90, tarjeta 58). No he vuelto a lanzar `build-timeline`: hay que pasarlo
al aplicar los cambios.

---

## 1. proxy-arcedo

### PX1 · MEDIA · s03-p1 · la pregunta 1 repite de verdad `ob-op3-033` (`op/bank/op3.ts:510-525`)

**Decisión: sí la repite, y conviene cambiar la del vídeo.**

| | Vídeo, pregunta 1 | Banco, `ob-op3-033` |
|---|---|---|
| Situación | Puesto en una toma con 802.1X, sin autenticar aún | La misma |
| Clave | «Solo las tramas de autenticación, EAPOL» | «El conmutador no lo deja pasar: hasta autenticarse, el puerto solo admite EAPOL» |
| La petición DHCP | Es la trampa, y `trapWhy` la resuelve: «El DHCPDISCOVER no pasa hasta que el puerto queda autorizado» | Es el enunciado |
| RADIUS | Distractor | Distractor |

El `trapWhy` es la respuesta del ítem del banco, que está reservado para el simulacro. Cambiar el banco sería peor: está bien
hecho y pasó la revisión a ciegas. La lección y s02 pueden seguir **enseñando** el hecho; lo que sobra es preguntarlo igual.

**Pregunta nueva: con qué viaja la autenticación en cada tramo.** Fuente: `op/op3-m5.ts:203`, `:209-211` y el callout `:259`
(«EAPOL entre los dos primeros y RADIUS entre los dos últimos»). No coincide con el check `:241-254` (qué papel tiene el
conmutador), ni con q7 (puertos), q8 (atributos de la VLAN) u `ob-op3-034` (afirmación falsa sobre RADIUS y la VLAN). El laboratorio `op/labs-op5.ts:239` pide ponerle nombre (RADIUS) a un
caso de 802.1X; aquí los dos protocolos vienen dados y hay que colocarlos. Se razona
con s02-04, s02-06 y los dos rótulos del esquema.

- **s03-01, voz:** «<intrigued> {q1}Vamos a comprobarlo. Mientras un puesto del Consorcio se identifica, miras dos cables. El
  que va del puesto al conmutador, y el que va del conmutador al CPD. ¿Qué pasa por cada uno?»
- `scenario`: «Un puesto del Consorcio se está autenticando por 802.1X. Miras el tramo del puesto al conmutador y el del conmutador al servidor del CPD.»
- `q`: «¿Con qué viaja la autenticación en cada tramo?»
- `options`, en este orden:
  1. «RADIUS en los dos tramos, del puesto al servidor» (trampa)
  2. «EAPOL en los dos tramos, del puesto al servidor»
  3. «EAPOL hasta el conmutador y RADIUS desde él al servidor» (correcta)
  4. «RADIUS hasta el conmutador y EAPOL desde él al servidor»
- `answer`: 2 (igual que ahora) · `trap`: **0** (ahora es 1)
- `why`: «El conmutador habla EAPOL con el puesto y RADIUS con el servidor»
- `trapWhy`: «El puesto no habla RADIUS: quien pregunta al servidor es el conmutador»
- **s03-02, voz:** «<confident> {ok-1}Hasta el conmutador, las tramas de autenticación. Y de ahí al servidor, RADIUS.»
- **s03-03, voz:** «<firm> {trap-1}RADIUS está en esta historia, sí, pero el puesto no lo habla. Él habla con el portal, y es el
  portal quien llama arriba. {rule-a}Cada tramo tiene su idioma.»
- **Tarjeta (`rule-a`):** «Puesto y conmutador, EAPOL. Conmutador y servidor, RADIUS»
- **`goal` de s03-p1** (título «Dos tramos»): «En `ok-1` se marca la correcta (EAPOL y después RADIUS) y en `trap-1` la trampa
  (RADIUS en los dos). Vuelve el esquema de s02 con el puesto, el conmutador y el servidor, y cada tramo con su rótulo,
  «EAPOL» y «RADIUS» (`rule-a`), y entra la tarjeta». El principio del `goal` (panel, fondo quieto, cuenta atrás) sigue valiendo.
- **Ficha R15:** rehacer el punto 1 de «Las cinco preguntas», la tarjeta del concepto 1 y la última viñeta del §9.

Alarga unos 5 s (de 531,7 a unos 537 s), lejos de los 600.

### PX2 · MEDIA · s06-04 y s12-02 · la tarjeta olvida que es solo para HTTP sin cifrar

La voz lo acota bien en s06-03 («con una web sin cifrar»), pero la tarjeta dice «Al proxy, URL entera (absolute-form). Al
servidor, la ruta». Sola, es falsa para HTTPS: ahí va CONNECT con servidor y puerto, sin la URL (`op/op3-m5.ts:68`;
callout, «HTTP va en absolute-form y HTTPS con CONNECT»). Choca con la tarjeta de s04 y lleva a la primera opción falsa del
check `:71-84`.

- Tarjeta de s06-04: «HTTP por el proxy: URL entera (absolute-form), no la ruta». Hace pareja con la de s04, «HTTPS por el proxy:
  CONNECT y, después, túnel».
- s12-02, segunda frase: «{rule-2b}Y al proxy, si no va cifrado, la dirección entera, y la credencial que pida él.»
- Rótulo `rule-2b` del `goal` de s12: «al proxy: con HTTP, la URL entera · y su credencial, si la pide».

### PX3 · MEDIA · s09-p4 · la clave no garantiza lo que pide el enunciado

El enunciado pide «que ningún navegador intente salir sin proxy». MDN, que documenta Firefox, dice que, si caen todos los proxies y la lista no
trae DIRECT, el navegador **pregunta** si se prescinde de ellos por un tiempo y se intentan conexiones directas. O sea, la cadena
correcta no evita por sí sola ese intento. La clave sigue siendo la única buena, pero hay que pedir solo lo que una lista puede dar.
La ficha ya avisaba de que las fuentes propias no dicen qué pasa cuando falla toda la lista.

- `scenario`: «Otra red tiene dos proxies, p1 y p2. Quiere usar p2 solo si falla p1, y que la lista no mande nunca a nadie sin proxy.»
- s09-01, voz: «Ahora escribes tú la lista, la de una red con dos proxies. Si cae el primero, se usa el segundo. Y la lista no
  manda a nadie sin proxy. ¿Qué pones?»
- s09-03, voz, segunda frase: «Pero si caen los dos, la lista te manda sin proxy, justo lo que no querían.» (ahora «sales sin
  proxy», que da por hecho que la red deja; s08-05 lo decía bien).
- Opciones, `why` y `trapWhy` se quedan.

### PX4 · BAJA · s07-p3 · «una web» debería ser una web sin cifrar

Con HTTPS, el 407 contesta al CONNECT, luego llega un 200 y el 401 viaja ya dentro del túnel: los dos códigos no salen seguidos, y
la opción del túnel queda medio cierta. Con HTTP la secuencia es la que cuenta la pregunta. `scenario`: «En otra red, un navegador
abre una web sin cifrar por el proxy. Recibe un 407, repite la petición con su credencial y le llega un 401.» La voz no cambia.

### PX5 · BAJA · `goal` de s06 · falta `Host` en las dos peticiones

En HTTP/1.1 la petición lleva también `Host`, como enseña la lección en la que va al proxy (`op/op3-m5.ts:44-45`). «Al servidor le
basta con la ruta» vale para la línea de petición. Añadir «Host: biblioteca.example» en gris bajo las dos líneas `GET`, sin tocar la voz.

### PX6 · BAJA · aviso para la lección, no para el guion · `op/op3-m5.ts:327` (q5)

q5 afirma que el PAC del Consorcio devuelve `PROXY 10.20.72.50:8080; DIRECT`; la lección (`:136`) y s08-06 («en la lista solo está el
proxy») dicen lo contrario. Quien vea el vídeo y pase al quiz se encuentra la contradicción. El guion está bien. Propuesta para q5:
«Supuesto: el archivo PAC del Consorcio pasa a devolver «PROXY 10.20.72.50:8080; DIRECT» para los destinos de Internet. ¿Qué
ocurre si el proxy deja de responder?».

### PX7 · BAJA · q4 (puerto «oficial») sigue sin cubrirse

No estaba en el encargo. Si se quiere cubrir con una frase (unos 4 s), al final de s04-02: «{port}Y su puerto lo elige cada red,
porque uno oficial no hay.» Con `port` en `requiredCues` y el rótulo «8080 · el que ha elegido el Consorcio · en la IANA,
http-alt» (`op/op3-m5.ts:68`).

### Quiz de op3m5: ¿se razona solo con el vídeo?

| Ítem | ¿Se razona? | Con qué, o qué falta |
|---|---|---|
| q1 directo e inverso | Sí | s04-02, s04-05, s04-07 y tarjeta de s05 |
| q2 absolute-form | Sí | s06-03, s06-04 y su tarjeta, a la que la voz remite |
| q3 407 | Sí | s06-05 a s06-07: cabecera solo para el proxy; la del servidor es otra |
| q4 puerto «oficial» | No | Se descarta el 1812 (RADIUS, s02-06), pero nada dice que no haya puerto oficial (PX7) |
| q5 PAC con DIRECT al final | Sí | s08-04 y s08-05. Ojo con PX6 |
| q6 WPAD | Parcial | Se acierta por descarte: s10-03 (borrador de 1999, nunca norma) y s10-02 (también prueba nombres). y las otras tres opciones caen. Falta la mitad de la clave: `/wpad.dat` y el puerto 80, que ni se oyen ni se ven. Bastaría añadir al rótulo `ping` «por defecto, puerto 80 y /wpad.dat» |
| q7 puertos de RADIUS | Sí | s02-06 |
| q8 atributos de la VLAN | Sí | s02-08 y los tres renglones de `attrs`: el tipo es «VLAN» y el medio va aparte, así que cae la opción con los valores cruzados. Los tres nombres tienen que leerse en pantalla |

### Preguntas del vídeo frente a los ítems existentes

| Pregunta | Ítem más cercano | Veredicto |
|---|---|---|
| 1 (anterior) | `ob-op3-033` | **Repite** (PX1) |
| 2 (anterior) | q1, `ob-op3-028` | Distinta: clasifica un caso |
| 3 (nueva) | q3, `ob-op3-029`, `op/labs-op3.ts:232` | Distinta: los dos códigos vienen dados y hay que leer la secuencia |
| 4 (nueva) | q5, `ob-op3-030`, `op/labs-op3.ts:237` | Distinta: de los requisitos a la línea |
| 5 (anterior) | `ob-op3-031`, q6 | Distinta: aquí, qué gana el atacante; en el banco, qué nombres se consultan. No tocar |

### Está bien y no hay que tocar

UDP 1812 y 1813 (`op/op3-m5.ts:211`, `:216`); los tres datos del Access-Accept y su orden; 407 con Proxy-Authenticate y
Proxy-Authorization, y 401 con Authorization; que el 407 vaya con «puede que», porque la lección no fija si el proxy del Consorcio
pide credenciales; el orden de las salidas del PAC (coincide con MDN); «siempre que la red te deje»; el PAC del Consorcio con una
sola salida; los ejemplos de pantalla, que no son los del quiz; la entrada de s10 y el «Volvamos al recadero» de s06.

---

## 2. medidas-arcedo

### Celdas del anexo II

Cada celda se ha comparado con **tres** sitios: la tabla general del anexo II en el BOE, la lista de exigencias por nivel o
categoría que cierra la ficha de cada medida, también en el BOE, y `dos6` §1.5. Coinciden los tres en todas las filas.

| Fila (dónde sale) | Vía | BÁSICA o BAJO | MEDIA o MEDIO | ALTA o ALTO | Resultado |
|---|---|---|---|---|---|
| `op.pl.1` Análisis de riesgos (s04, s06) | Categoría | aplica | + R1 | + R2 | Bien |
| `mp.info.4` Sellos de tiempo (s04) | T | n.a. | n.a. | aplica | Bien |
| `op.ext.1` Contratación y acuerdos de nivel de servicio (s05) | Categoría | n.a. | aplica | aplica | Bien |
| `mp.if.6` Protección frente a inundaciones (s05) | D | n.a. | aplica | aplica | Bien |
| `mp.info.6` Copias de seguridad (s06) | D | aplica | + R1 | + R1 + R2 | Bien |
| `op.exp.8` Registro de la actividad (s06, sin celdas) | T | aplica | + R1 + R2 + R3 + R4 | + R1 + R2 + R3 + R4 + R5 | Bien |
| `op.cont.1` Análisis de impacto (s06) | D | n.a. | aplica | aplica | Bien |
| `op.cont.2` Plan de continuidad (s06) | D | n.a. | n.a. | aplica | Bien |
| `op.cont.3` Pruebas periódicas (s06) | D | n.a. | n.a. | aplica | Bien |
| `op.cont.4` Medios alternativos (s06) | D | n.a. | n.a. | aplica | Bien |
| `mp.s.2` Protección de servicios y aplicaciones web (s06) | Categoría | + [R1 o R2] | + [R1 o R2] | + R2 + R3 | Bien |
| `mp.com.4` Separación de flujos de información en la red (s07, solo ALTA) | Categoría | n.a. | + [R1 o R2 o R3] | + [R2 o R3] + R4 | Bien |
| `mp.if.1` Áreas separadas y con control de acceso (s03, sin celdas) | Categoría | aplica | aplica | aplica | Bien |
| `op.exp.5` Gestión de cambios (s09, sin celdas) | Categoría | **n.a.** | aplica | + R1 | Exigible en MEDIA, bien; ver MD1 |
| `op.exp.7` Gestión de incidentes (s09, sin celdas) | Categoría | aplica | + R1 + R2 | + R1 + R2 + R3 | Bien |
| `op.exp.1` Inventario de activos (s09, sin celdas) | Categoría | aplica | aplica | aplica | Bien |

Recuento: org 4, op 33, mp 36, total 73. También están bien las convenciones de la celda (apartado 2.5) y la madurez
(apartado 6: BÁSICA L2, MEDIA L3, ALTA L4). Nóminas, MEDIA con T y D en BAJO (`reg:225`); sede electrónica, MEDIA (`reg:228`).

### MD1 · MEDIA · s09-p4 · la medida que falla no se exige en BÁSICA, y la trampa va de BÁSICA

La única que no llega es la gestión de cambios, en L2, y la voz remata: «sería medir las nóminas como si fueran de categoría
básica. Ahí sí vale un dos». Pero `op.exp.5` es **n.a. en BÁSICA** (`dos6:214`, BOE), así que ahí no se le pide ni un dos. Quien vea
esto se queda con que cambios se exige en BÁSICA con L2, que es la afirmación falsa del banco (`op/bank/op6.ts:222`). La clave es
correcta; se arregla con una medida que aplique en las tres categorías, la concienciación (`mp.per.3`, `dos6:248`, BOE):

- s09-01, voz: «Volvemos a las nóminas, con un supuesto. La concienciación está en un dos, la gestión de incidentes, en un tres, y el
  inventario, en un cuatro. ¿Alguna se queda corta?»
- `scenario`: «Supuesto: en nóminas, de categoría MEDIA, la concienciación está en L2; la gestión de incidentes, en L3, y el inventario de activos, en L4.»
- Las dos primeras `options`: «Solo la concienciación» · «La concienciación y la gestión de incidentes». Las demás, `answer`,
  `trap`, `why` y `trapWhy`, igual.
- s09-02, voz: «Solo la concienciación. La categoría es media, así que el mínimo es un tres. La gestión de incidentes llega justa, y
  el inventario va sobrado.»
- `goal` de s09: «(solo la concienciación)» en `ok-4` y «mp.per.3 Concienciación, en L2» en la ficha de `rule-d`.
- Ficha R23: punto 4 de las preguntas y fila de madurez del §8.

s09-03 no se toca: en BÁSICA la concienciación sí se exige, y ahí «vale un dos». No cambia la duración. `mp.per.3` será un código
nuevo en pantalla para `canon-check`.

### MD2 · MEDIA · `goal` de s06 (`notinc`) · el ejemplo de pantalla no ilustra la frase

La voz dice «Un refuerzo más alto no siempre incluye a los de antes» (bien, apartado 2.5 d), y la pantalla lo ilustra con
`op.pl.1` en ALTA, «aquí pone R2, sin R1». Esa fila sugiere lo contrario: en el BOE, el R2 de `op.pl.1` retoma los pasos del R1 con más
exigencia (cuantificar las amenazas posibles, valorar y priorizar las salvaguardas, asumir formalmente el riesgo residual), y la
celda lo pide en lugar del R1. Sirve mejor una fila que ya está en la escena: `mp.info.6`, donde R2 no trae dentro R1 y la celda de
ALTO tiene que pedir los dos.

- Cambiar el final del `goal`: «Cierre: rótulo «no siempre son incrementales entre sí» y vuelve la fila de antes, «mp.info.6 Copias
  de seguridad · D · aplica / + R1 / + R1 + R2», con la celda de ALTO rodeada y la nota «R2 no trae dentro R1: la celda pide los dos»
  (`notinc`)».
- Sigue valiendo «Ningún rótulo dice qué pide por dentro cada refuerzo», así que no se pisa el ítem del banco sobre el R2 de las copias
  (`op/bank/op6.ts:249`). La voz no cambia.
- Ficha R23: en la tabla de la ampliación, quitar de la fila de s06-08 «`op.pl.1` en ALTA pone R2, sin R1».

### MD3 · BAJA · s08 (`bycategory`) · el mínimo se pide a cada medida

BOE, apartado 6: «Para cada medida de seguridad que sea de aplicación al sistema de información se exigirá un determinado nivel de
madurez». La voz dice «A un sistema de categoría básica se le pide…», como la lección, y la pregunta 4 lo aplica bien, medida a medida.
Basta con el rótulo: «el mínimo va por la categoría del sistema, para cada medida que le aplique».

### MD4 · BAJA · s12-01 · «de la tabla, cinco cosas»

La madurez (apartado 6) y las compensatorias (art. 28.3) no están en la tabla, y s10-01 acaba de decir «lo que se sale de la
tabla». Voz: «Así que, del anexo dos, cinco cosas.» (mismo tamaño).

### MD5 · BAJA · pregunta 2 (anterior) y el ítem del banco de `op/bank/op6.ts:233`

Comparten sistema, nivel y la mitad de la respuesta (`mp.if.6`, n.a. con D BAJO), pero no son la misma pregunta: la del vídeo
enfrenta categoría y dimensión con celdas iguales; la del banco, dos filas por D. Dejaría la del vídeo: con los niveles de nóminas, la
única otra fila n.a. / aplica / aplica que va por T o D es `op.cont.1`, que ya sale en q4 y en s06. Si se quiere separar del
todo, basta con cambiar en el banco `mp.if.6` por `mp.if.4` (energía eléctrica, D: aplica / + R1 / + R1):

- Enunciado: «…¿qué dice el anexo II de mp.if.4 (energía eléctrica) y mp.if.5 (incendios)?»
- Opciones: «Las dos aplican con R1, porque el sistema es de categoría MEDIA» · **«Las dos aplican sin refuerzos, porque D está en
  BAJO»** · «Solo aplica mp.if.5, porque mp.if.4 empieza en D MEDIO» · «Ninguna aplica, porque las dos se exigen desde D en MEDIO».
- Habría que rehacer también su `explain` y darle un pase a ciegas.

### MD6 · BAJA · ficha R23

- «Ojo con la tortilla» dice que las fuentes solo dan el nombre de cada nivel. El dosier sí, pero el BOE (apartado 6) da criterios, y
  la imagen encaja: en L1 el resultado es impredecible; en L2 hay procedimientos, pero sin documentar lo suficiente; en L3 están
  detallados y documentados; en L4 hay métricas que se usan de modo sistemático. Puede citarse. El L2 ya tiene «métricas
  básicas», así que no conviene añadir que antes del cuatro no se mide nada (hoy el guion no lo dice).
- La fila del §8 sobre el refuerzo no exigido dice «Pregunta 3» y es la 5. «La revisión médica» de «Datos de Arcedo en pantalla» es
  ya la mochila, y faltan la matrícula y la tortilla.

### Quiz de op6m3: ¿se razona solo con el vídeo?

| Ítem | ¿Se razona? | Con qué |
|---|---|---|
| q1 73 medidas y tres bloques | Sí | s02 y su tarjeta |
| q2 artículo que permite sustituir | Sí | Por el contenido: s10-02 y s10-03 (igual o mejor, aprueba el responsable de la seguridad) dejan una sola opción. El número 28.3 solo sale en el rótulo `swap` |
| q3 madurez de MEDIA | Sí | s08-05 y tarjeta; el nombre del nivel, en la escala de `scale` |
| q4 continuidad con D MEDIO | Sí | s06-04 y tarjeta |
| q5 `mp.info.4` | Sí | s04-04 dice que los sellos van por trazabilidad; el código y «solo ALTO» están en la fila `info4`, que tiene que leerse entera |
| q6 quién aprueba la compensatoria | Sí | s10-03 |
| q7 corchete y más | Sí | s06-05 a s06-07 y pregunta 3 |
| q8 `op.exp.8` con T BAJO | Sí | s06-02 y s06-03 |

### Preguntas del vídeo frente a los ítems existentes

| Pregunta | Ítem más cercano | Veredicto |
|---|---|---|
| 1 (anterior) | check de `mp.per`, `opl6c` | Distinta |
| 2 (anterior) | `op/bank/op6.ts:233` | Comparte la mitad del dato; aceptable (MD5) |
| 3 (nueva) | q7, `op/bank/op6.ts:265`, `op/op2-m1.ts:371` | Distinta: otra medida, y pregunta qué falta con un refuerzo ya puesto. Solo R4, porque R3 ya cumple el corchete. Comprobado también con `campus-arcedo` s12, que cuenta la misma medida por categorías sin decir qué refuerzos son ni preguntar qué falta |
| 4 (nueva) | q3, check `op/op6-m3.ts:155-169` | Distinta: aplica el mínimo a tres medidas. Ver MD1 |
| 5 (anterior) | `op/bank/op6.ts:280` | Distinta: pone nombre a un caso |

### Está bien y no hay que tocar

Todas las celdas de arriba; «la celda de al lado es para disponibilidad media, no para categoría media» (la distinción que pide
q8, contada con otra medida); la sede electrónica con uno de dos en sus servicios web; «el cinco existe, pero no se lo exigen a
nadie»; la imagen de la matrícula; el enunciado de la pregunta 3 con los corchetes dichos con palabras, y las costuras s05 a s06 y s09
a s10.
