# Revisión de naturalidad · bloque op3 (R11–R15)

Revisor de naturalidad, solo lectura, 2026-11-28. Vídeos: `dns-arcedo` (R11), `dns-ad-arcedo` (R12), `dhcp-arcedo`
(R13), `hora-arcedo` (R14) y `proxy-arcedo` (R15), leídos juntos y comparados con los cinco de op1 (`trama`,
`subredes`, `vlan`, `rutas`, `wan-wifi`) y con los cinco de op2 tal como están hoy (`campus`, `ipsec`, `remoto`,
`sdwan`, `mpls-sara`). Reglas: «Narración hablada» (`docs/superpowers/plans/2026-09-25-lesson-videos.md:49-121`),
lo que R03 corrigió en vlan-arcedo (`R03-op1m3.md`, «Revisiones aplicadas») y el criterio de
`revisiones/op2-naturalidad.md` (A1–A5).

Cómo leer las citas: `dns:136` = `video/dns-arcedo/narration.json`, línea donde empieza el segmento. Palabras
contadas con un script (sin `<…>` ni `{…}`). Cada propuesta lleva su **Δ** de palabras y conserva los mismos cues
`{…}` que el original (comprobado con script). Ninguna frase propuesta pasa de 22 palabras ni lleva «:» o «;».
Donde una propuesta toca un dato técnico va marcada **(a exactitud)** para que el otro revisor la confirme.

**Balance de duración, si se aplica todo lo propuesto:** dns 0 · dns-ad 0 · dhcp −2 · hora −4 · proxy −1 palabras.
Ninguna estimación sube.

Validador: en los cinco, ninguna emoción repetida en segmentos seguidos, ningún «:» ni «;» en la voz y ninguna frase
de más de 22 palabras (seis llegan justo a 22: `dns-ad:204`, `dns-ad:240`, `dhcp:135`, `dhcp:190`, `dhcp:292`,
`dhcp:353`). No hay ningún hallazgo **BLOQUEA**: los cinco suenan a persona hablando, y las imágenes son buenas y se
mantienen (la gestora y su libreta en dns, el listín y la agenda en dns-ad, el recadero y su lista en proxy).

---

## A. Repeticiones dentro del bloque (y con op1/op2)

**A1 · MEDIA · «Piensa en…» como entrada fija de la imagen.** Los cinco vídeos usan «Piensa en» exactamente una vez,
siempre para presentar una analogía (`dns:203` manual, `dns-ad:137` súper, `dhcp:50` terrazas, `hora:118` carta,
`proxy:46` telefonillo), y vlan-arcedo ya lo tenía. El resto de imágenes entra con «Es como…» o «Como el/la…»: 17
imágenes en el bloque y todas con uno de esos tres arranques. Arreglo: quitar el «Piensa en» de tres vídeos y meter
la imagen sin anunciarla (textos en DA-4, DH-1, HO-3). Se queda en dns (manual) y en proxy (telefonillo). Además, en
dns-ad el listín entra directamente, sin «Es como» (DA-2).

**A2 · MEDIA · Frases de trampa.** 17 trampas en el bloque y las 17 siguen el mismo molde: opción tentadora + verbo
de tentación + «pero». Recuento: «despista» 3 (`dns:179`, `dns-ad:186`, `dhcp:493`), «suena…» 4 (`dns:264` «suena
lógico», igual que vlan; `dns-ad:271`; `dhcp:105`; `dhcp:408`), «tienta/tientan/tentaba» 3 (`dns-ad:107`, `dhcp:196`,
`proxy:198`), «parece» 2 (`dhcp:323`, `hora:270`), «engaña» 2 (`dhcp:105`, `hora:197`) y «lógico/lógica» 3
(`dns:264`, `dhcp:323`, `proxy:101`). Como en op2, el modelo bueno es decir qué es de verdad la opción falsa, sin
valorarla. Ya lo hacen bien `dhcp:105` (segunda frase) y `hora:106`. Arreglo: reescribir cuatro con esa forma (DN-6,
PX-3, PX-5 y la de `dns:100` en DN-4). Resultado: «suena» 4→3, «lógico» 3→1, «tienta» 3→2, y ninguna trampa del
bloque dice «suena lógico».

**A3 · MEDIA · Consejo final con el mismo molde.** Cuatro de cinco cierres dicen «Si X no Y, [imperativo]»:
`dns:282` («Si un nombre no da lo que esperas, piensa…»), `dhcp:529` («Si un puesto no recibe dirección, sigue…»),
`hora:300` («Si dos registros no casan, mira primero…») y `proxy:307` («Si una web no abre, repasa…»), y op2 ya tiene
el de ipsec («Si un túnel levanta… mira…»). El quinto, `dns-ad:295` («Ante una protección del DNS, pregúntate…»),
repite «Ante una…» de rutas y sdwan y el «pregúntate» que R03 quitó de vlan. «Mira primero» (hora) es el de
wan-wifi. Arreglo: se quedan los de dns y dhcp, que son los mejores, y cambian dns-ad (DA-10), hora (HO-5) y proxy
(PX-6).

**A4 · BAJA · Despedidas.** «Lo siguiente, …» aparece en dns (`dns:282`) y dhcp (`dhcp:529`), palabra por palabra.
proxy dice «Y ahora, enchúfate tú…» (`proxy:307`); el juego de palabras es bueno, pero «Y ahora» ya abre tres
despedidas de op2. Arreglo: dhcp pasa a «Y para practicar» (DH-10) y proxy a «Ahora enchúfate tú» (PX-6).

**A5 · BAJA · Entradas del resumen.** «Lo esencial, en tres líneas» (`dns-ad:283`) y «Cinco frases para el examen»
(`dhcp:511`) siguen el molde «número + ideas/frases» de op1/op2 (wan-wifi «Resumen en tres», sdwan «Repasamos en tres
frases», remoto «En tres ideas», mpls-sara «Cinco ideas para llevarte»). dns («Para cerrar el expediente»), hora
(«Paramos el reloj un momento») y proxy («De la toma a la web, tres paradas») tienen entradas propias, ligadas a su
imagen, y se quedan. Arreglo con la misma idea: DA-9 y DH-9.

**A6 · BAJA · Promesas del gancho.** dns, dhcp, hora y proxy prometen con la terna «quién… cuánto… cómo»; es el
molde de la pista (va con los tres chips) y no pido cambiarlo. Lo que sí se repite literalmente: «Vamos a ver…»
(`dns:27`) es el de campus e ipsec; «Hoy, qué nombres…» (`dns-ad:28`) se suma a «Hoy aprendes/toca/abrimos» de
rutas, wan-wifi, remoto y mpls-sara. Arreglos en DN-1 y DA-1. Los chips no cambian.

**A7 · BAJA · Primera frase del gancho.** «En el Consorcio de Arcedo…» abre dns-ad (`dns-ad:22`) y hora
(`hora:21`), como trama y casi como vlan. Arreglo solo en hora (HO-1), para no tocar dos ganchos.

**A8 · BAJA · Entradas de pregunta.** Varían bien. Dos roces: «La última va de copias» (`dns:233`) y «Queda una, y
va de sobres» (`dns-ad:240`) comparten «va de» (arreglo DA-8), y «una de libreta» (`dns:148`) es la fórmula «una
de…» que op2 dejó en una por vídeo (arreglo DN-5). En dhcp, «Último capítulo» (`dhcp:426`) y «Último reto»
(`dhcp:462`) van seguidos (DH-8). «En otra red» sale cuatro veces (`dhcp:74`, `dhcp:329`, `hora:166`, `proxy:252`);
es un aviso necesario y la forma de hora («Una carta de otra red») es la mejor, así que no lo toco.

**A9 · BAJA · Megafonía.** En subredes-arcedo el megáfono es la difusión; en dhcp la megafonía de la estación es
quién puede hablar como servidor (`dhcp:438`, `dhcp:493`). No se contradicen y la imagen funciona muy bien en la
trampa 5 («decir que no también es hablar por megafonía»), así que no pido cambiarla; solo lo dejo apuntado.

---

## R11 · dns-arcedo

**DN-1 · BAJA · s01-02 (`dns:27`), promesa.** «Vamos a ver…» repite campus e ipsec (A6).
Texto: `{title}Lo hace el DNS, sin que el Consorcio mueva un dedo. {promise}Veamos quién pregunta a quién, cuánto se recuerda una respuesta y cómo se copia la zona.` **Δ −2.**

**DN-2 · MEDIA · s02-03 (`dns:45`), «la raíz» sin presentar.** «La raíz no sabe la dirección» nombra la raíz antes
de decir qué es (regla 3). Basta con colgarla de la imagen: es la primera ventanilla.
Texto: `{root}Mientras, la gestora va de ventanilla en ventanilla. La primera, la raíz, no sabe la dirección, pero le dice a quién preguntar, y la siguiente, igual. {referral}Cada «pregunta allí» es una remisión.` **Δ +2.**

**DN-3 · MEDIA · s02-04 (`dns:51`), «zona» antes de explicarla.** «…que sí conoce la zona» usa el término sin
decir qué es, y s02-05 y la pregunta 1 se apoyan en él.
Texto: `{iterative}Ir así, de servidor en servidor siguiendo remisiones, es la forma iterativa. {auth}Al final contesta el del proveedor, que guarda la zona, los nombres del Consorcio.` **Δ +2.**

**DN-4 · MEDIA · pregunta 1, s03-01/02/03 (`dns:69`, `dns:94`, `dns:100`), «A cero» y «el uno».** La voz habla de
una «marca» (bien), pero la respuesta dice «A cero» y la trampa «Copiar el uno», y la voz nunca ha dicho que la marca
sea un bit que vale 0 o 1. Quien escucha sin mirar las opciones se pierde. «¿Cómo va esa marca?» también es vago.
Que la voz siga en «con la marca / sin ella», y que el 0/1 se quede en pantalla (AA = 0 ya está en el `goal`).
- s03-01: `{q1}¿Te atreves con esta? Al resolutor le llega la dirección del proveedor, con la marca de autoritativa puesta. Y se la pasa al equipo de la vecina. ¿Le llega con la marca o sin ella?` **Δ 0.**
- s03-02: `{ok-1}Sin ella. Esa marca solo la pone un servidor de la zona, y el resolutor del operador no lo es.` **Δ 0.**
- s03-03: `{trap-1}Dejar la marca del proveedor es lo que pide el cuerpo, pero quien contesta al equipo es otro. {rule-a}O sea, el dato es bueno, pero la respuesta no es autoritativa.` **Δ 0.**

**DN-5 · MEDIA · s04-05 (`dns:136`), sujeto ambiguo y frase de texto.** «Y dura el menor de dos números, uno de sus
campos y su propio TTL»: no se sabe qué dura (¿el registro o la negativa?), y «uno de sus campos y su propio TTL»
suena leído. La voz puede decir «dos plazos» y dejar MINIMUM/TTL en la tarjeta, que ya los nombra **(a exactitud:
llamar «plazos» a MINIMUM y al TTL del SOA)**.
Texto: `{soa}Con la negativa llega el registro que abre la zona, y ese registro trae dos plazos. {min}La libreta apunta la negativa durante el más corto. {fifteen}En el Consorcio, quince minutos.` **Δ 0.**

**DN-6 · BAJA · s05-01 (`dns:148`), «una de libreta».** Fórmula «una de…» (A8).
Cambia solo la entrada: `{q2}Ahora, a la libreta. Desde fuera, …` (resto igual). **Δ 0.**

**DN-7 · BAJA · s05-03 (`dns:179`), compensa palabras.** «Y la libreta apunta las dos negativas el mismo cuarto
de hora» repite casi entero lo de s04-05; se puede acortar sin perder la idea.
Texto: `{trap-2}El código de nombre inexistente despista, pero ese es para cuando no hay nombre. {rule-b}Y las dos se apuntan el mismo cuarto de hora.` **Δ −2.**

**DN-8 · MEDIA · trampa 3, s07-03 (`dns:264`).** «El rechazo suena lógico» es la frase de vlan-arcedo tal cual (A2).
Que diga para qué es de verdad el rechazo.
Texto: `{trap-3}Un rechazo sería para quien no tiene permiso para copiar, y el secundario lo tiene. {full}O sea, si no puede dar solo los cambios, va el manual entero.` **Δ 0.**

**DN-9 · BAJA, opcional · s06-04 (`dns:209`).** «el aviso solo adelanta la mirada» suena algo literario; «el aviso
solo hace que mire antes» es más hablado (Δ +1). Si se aplica, quitar una palabra en otro sitio.

---

## R12 · dns-ad-arcedo

**DA-1 · BAJA · s01-02 (`dns-ad:28`), «Hoy, …»** (A6).
Texto: `{title}Es la otra cara del DNS. {promise}Toca ver qué nombres se ven desde fuera, cómo encuentra un puesto a su servidor y por qué firmar no es cifrar.` **Δ +1** (la frase llega a 22 palabras justas).

**DA-2 · BAJA · s02-03 (`dns-ad:46`), la imagen sin «Es como».** s02-02 acaba de hablar del espacio público, así que
la imagen puede entrar como metáfora directa (A1).
Texto: `{book}Ese es el listín de teléfonos. {internal}El otro es la agenda interna de la casa, y solo la tienen dos servidores del CPD.` **Δ 0.**

**DA-3 · BAJA · s03-01 (`dns-ad:76`), «zona pública».** Este vídeo no explica «zona» (lo hace dns-arcedo, que puede
no haberse visto). Usar la imagen que ya tiene el espectador.
Texto: `{q1}Mira este atajo. Con prisas, un técnico apunta el servidor de expedientes en el listín, la zona pública, con su dirección interna. Desde la sede funciona. ¿Qué problema ha creado?` **Δ +2.**

**DA-4 · MEDIA · s04-04 (`dns-ad:137`), la imagen del súper no se sostiene.** «La prioridad dice qué cajas atienden
primero, y gana el número más bajo» mezcla imagen y dato: las cajas no tienen número, y «atienden primero» no
explica que las de prioridad mayor son de reserva. Que la imagen cuente la idea (cajas de reserva) y luego se nombre;
encaja además con la pregunta 2. Quita el «Piensa en» (A1). **(a exactitud: «solo abren si las principales están
cerradas» = solo se usan si no responden las de prioridad más baja; evito «si hacen falta», que sonaría a desbordar
por carga.)**
Texto: `{desk}En un súper, {prio}las cajas de reserva solo abren si las principales están cerradas. Eso es la prioridad, y gana el número más bajo. {weight}El peso reparte la cola entre las abiertas.` **Δ +2.**

**DA-5 · BAJA · s04-05 (`dns-ad:143`), «En el ejemplo de la lección».** Suena a texto leído y compensa palabras.
Texto: `{arcedo}En la lección, los dos controladores empatan en todo. {found}Así que los puestos se reparten entre ellos.` **Δ −3.**

**DA-6 · MEDIA · s05-01 (`dns-ad:155`), la entrada da la respuesta.** «Ahora, una caja de reserva» anuncia que el
segundo controlador es de reserva, que es justo la opción correcta (C). Cambiar solo la entrada.
Texto: `{q2}Ahora, toca mover un número. Supón que suben a diez …` (resto igual). **Δ 0.**

**DA-7 · BAJA · s06-02 (`dns-ad:204`), nombre antes que la idea.** «Para eso existe DNSSEC. La zona firma…» nombra
y luego explica (regla 3), y la segunda frase llega a 22 palabras.
Texto: `{dnssec}Para eso, la zona firma sus registros. El resolutor que valida comprueba que vienen de su dueño y que nadie los ha tocado. Eso es DNSSEC.` **Δ 0.**

**DA-8 · BAJA · s07-01 (`dns-ad:240`), «Queda una, y va de sobres»** (A8).
Cambia solo la entrada: `{q3}Y la última, con sobre. Imagina que …` (resto igual). **Δ −1.**

**DA-9 · BAJA · s08-01 (`dns-ad:283`), entrada del resumen** (A5), ligada a la imagen del vídeo.
Texto: `{recap}Cerramos la agenda. {rule-1}Lo de dentro, en el DNS de dentro. Lo demás, se reenvía.` **Δ −2.**

**DA-10 · MEDIA · s08-03 (`dns-ad:295`), consejo final** (A3). Coincide con la pregunta que ya sale en pantalla en
el `goal` («¿Protege de que lo cambien o de que lo lean?»).
Texto: `{phrase}Toda protección del DNS responde a una duda. ¿Evita que lo cambien, o que lo lean? {next}La práctica sigue {endcard}en las preguntas de la lección.` **Δ +1.**

Nota sobre imágenes: el sobre cerrado (s06-06) es una segunda imagen para el mismo concepto que el bando (regla 6).
La acepto porque trabajan en pareja (firmado pero legible / cerrado pero solo hasta el resolutor) y la pregunta 3 vive
del sobre. No la toquéis.

---

## R13 · dhcp-arcedo

**DH-1 · BAJA · s02-03 (`dhcp:50`), «Piensa en»** (A1).
Texto: `{terrace}En una plaza con terrazas, preguntas en voz alta si hay mesa, y te la ofrece un camarero, o dos.` **Δ −1.**

**DH-2 · MEDIA · s05-01 (`dhcp:165`), «ámbito» antes de explicarlo.** La pregunta 2 dice «Supón un ámbito de ocho
horas», pero «ámbito» no aparece hasta s06-04 y la voz nunca dice qué es. En la voz basta con «concesión», que ya está
explicada; en pantalla el escenario puede seguir diciendo «ámbito».
Texto: `{q2}Saca el reloj. Supón una concesión de ocho horas en la que el servidor manda sus propios tiempos, tres y seis horas. Un puesto la recibe a las ocho de la mañana, y su servidor no contesta. ¿Cuándo pregunta a todos?` **Δ +3.**

**DH-3 · MEDIA · s06-04 (`dhcp:232`), la imagen resbala y «ámbito» sin explicar.** «Ese portal va en un campo del
mensaje» suena a que el portal viaja dentro del mensaje; lo que viaja es «desde qué portal». Y aquí entra «ámbito» sin
decir qué es. **(a exactitud: glosar ámbito como «reserva de direcciones».)**
Texto: `{gi}Ese «desde qué portal» va en un campo del mensaje, donde el relay escribe su dirección. {scope}Con ella, el servidor sabe de qué subred viene y de qué reserva de direcciones, el ámbito, sacarla.` **Δ +4.**

**DH-4 · BAJA · s07-01 (`dhcp:250`), nombre antes que la idea.**
Texto: `{pair}En el Consorcio hay dos servidores, y si uno cae, el otro sigue. Eso es la conmutación por error.` **Δ +3.**

**DH-5 · MEDIA · s09-04/05 (`dhcp:347`, `dhcp:353`), el comedor se complica.** «el cartel de un comedor… con la
primera casilla marcada…» obliga a imaginar un cartel con casillas además del comedor, y la imagen ocupa 38 palabras
antes de dar el dato. Como M y O ya están nombradas en s09-03, la imagen puede usarlas; s09-06 repite la regla sin
imagen, que es lo que pide la regla 4. Además ahorra palabras para DH-2 y DH-3.
- s09-04: `{sign}Como en un comedor. Con la M, te sirven el plato.` **Δ −5.**
- s09-05: `{sign2}Con solo la O, el plato lo coges tú del bufé, y te dan el pan y los cubiertos.` **Δ −3.**
(El `goal` de esa escena debería dejar de hablar de «cartel con casillas» y poner las letras M y O sobre el comedor.)

**DH-6 · BAJA · s11-05 (`dhcp:450`), coma entre sujeto y verbo.** «Una oferta que entra por la boca de un puesto,
se tira» sale así en los subtítulos.
Texto: `{drop}Si una oferta entra por la boca de un puesto, se tira.` **Δ 0.**

**DH-7 · BAJA · s11-06 (`dhcp:456`), compensa palabras.** «El estándar equivalente lo tienes en pantalla» es una
frase de apoyo a la pantalla que, justo después de «no es un estándar», suena contradictoria. El rótulo puede
quedarse sin que la voz lo anuncie. **(a exactitud: confirmar que quitarla no deja nada falso.)**
Texto: `{norfc}Y no es un estándar, es una función de los conmutadores.` **Δ −7.**

**DH-8 · BAJA · s12-01 (`dhcp:462`), «Último reto» justo después de «Último capítulo»** (A8).
Texto: `{q5}Y para acabar, con el snooping activo, por la boca de un puesto normal entra un mensaje de DHCP. ¿Cuál de estos deja pasar?` **Δ +1.**

**DH-9 · BAJA · s13-01 (`dhcp:511`), entrada del resumen** (A5). Además, «Cinco frases» anuncia una lista de cinco
de viva voz (regla 8). Sin número y con la imagen del préstamo, con humor en el marco:
Texto: `{recap}Repasamos antes de que caduque la concesión. {rule-1}Pedir una oferta es rechazar las demás. {rule-2}En el T1 se renueva con el mismo servidor, y en el T2, con cualquiera.` **Δ +2.**

**DH-10 · BAJA · s13-04 (`dhcp:529`), «Lo siguiente»** igual que dns (A4).
Texto: `{phrase}Si un puesto no recibe dirección, sigue el camino de su pregunta, del puesto al relay y del relay al servidor. {next}Y para practicar, {endcard}el cuestionario de la lección.` **Δ +1.**

Nota de conceptos e imágenes: seis conceptos (el máximo de un principal) y seis imágenes, una por concepto, como pide
la regla 6. Está bien, pero es el vídeo más cargado del bloque. Si al grabar pasa de 600 s, además de los recortes
de la ficha (s06-05), se puede quitar «Por ejemplo, los servidores de nombres.» de s09-07 (`dhcp:365`), que la trampa
4 vuelve a decir.

---

## R14 · hora-arcedo

**HO-1 · BAJA · s01-01 (`hora:21`), arranque del gancho** (A7).
Texto: `{clocks}Cada puesto, servidor o conmutador del Consorcio de Arcedo lleva su propio reloj. {title}Y todos tienen que decir la misma hora.` **Δ −1.**

**HO-2 · BAJA · s02-03 (`hora:51`), «escalón» aparece de golpe.** La imagen es la calle (primera mano, segunda mano)
y de repente la voz dice «cada escalón», que solo existe en la pantalla. Que la voz se quede con lo que ha contado.
Texto: `{strata}En NTP, cada uno de esos pasos se llama estrato. {s1}Arriba está la referencia, por ejemplo un receptor GPS, y el servidor que la tiene enchufada es el estrato uno.` **Δ 0.**

**HO-3 · BAJA · s04-01 (`hora:118`), «Piensa en una carta»** (A1). La carta entra sola.
Texto: `{letter}Ahora, cómo se mide lo que se ha ido. Mandas una carta y apuntas, con tu reloj, cuándo sale.` **Δ −3.**

**HO-4 · MEDIA · s05-01 (`hora:166`), frase con elipsis difícil de decir.** «La petición tarda cinco milisegundos en
llegar, el servidor, muy cargado, cuarenta en contestar, y la respuesta, otros cinco» encadena tres cifras con verbos
sobrentendidos y cinco comas. Leída en voz alta se pierde, justo en la pregunta de cálculo. Una cifra por frase.
Texto: `{q2}Una carta de otra red. La petición tarda cinco milisegundos en llegar. El servidor, muy cargado, tarda cuarenta en contestar. Y la respuesta, otros cinco. ¿Qué retardo calcula el cliente?` **Δ +1.**

**HO-5 · MEDIA · s08-04 (`hora:300`), consejo final** (A3). «Si… mira primero» repite el molde de cuatro vídeos y
el «mira primero» de wan-wifi. Un remate con la idea del vídeo:
Texto: `{phrase}Cuando dos registros no casan, antes de buscar al culpable, busca su reloj. {next}¿Lo pruebas? {endcard}La lección trae más preguntas.` **Δ −1.** (El rótulo `phrase` del `goal` se ajusta a esta frase.)

**HO-6 · BAJA, opcional · s01-02 (`hora:27`).** «el dominio, tal como viene, no le deja entrar»: «tal como viene» se
entiende a medias. «con los ajustes de serie» lo dice mejor (Δ +2; si se aplica, quitar «un momento» de `hora:282`).

---

## R15 · proxy-arcedo

**PX-1 · BAJA · s01-02 (`proxy:28`), «tres controles».** El tercero (cómo sabe el navegador por dónde salir) no es
un control, y el resumen ya los llama «tres paradas» (`proxy:295`). Mismo nombre en los dos sitios.
Texto: `{title}Entre esa toma y cualquier web hay tres paradas. {promise}Quién te deja entrar en la red, quién se pone en medio y cómo sabe el navegador por dónde salir.` **Δ 0.**

**PX-2 · MEDIA · s03-01 (`proxy:70`), frase que queda en el aire.** «acaba de enchufarse y todavía no ha terminado»
(¿terminado qué?), y «Con lo básico del estándar» suena a texto. **(a exactitud: «sin extras del fabricante»
por «con el comportamiento básico de 802.1X», que es lo que dice la pregunta en pantalla.)**
Texto: `{q1}Vamos a comprobarlo. Un puesto del Consorcio, que sí sabe identificarse, se acaba de enchufar y aún no ha terminado de hacerlo. Sin extras del fabricante, ¿qué deja pasar la toma?` **Δ +2.**

**PX-3 · BAJA · trampa 1, s03-03 (`proxy:101`)** (A2). Concede lo que es verdad de la opción falsa, sin «tiene su
lógica».
Texto: `{trap-1}Sin dirección no hay red, eso es verdad. Pero primero va la identificación. {rule-a}Toma cerrada, solo se habla con el portal.` **Δ −5.**

**PX-4 · BAJA · s04-07 (`proxy:155`), el proxy de interceptación va con prisa.** «lo pone la red sin que nadie lo
pida» no da la clave que s04-08 pregunta («quién sabe que hay alguien en medio»): con el de interceptación, el
navegador no lo sabe. **(a exactitud.)**
Texto: `{gateway}La norma lo llama gateway, y casi todos, proxy inverso. {intercept}Y el de interceptación lo pone la red, sin que el navegador se entere.` **Δ +1.**

**PX-5 · BAJA · trampa 2, s05-03 (`proxy:198`).** «a ese le desvía el tráfico la red» tiene un orden de palabras
duro de decir, y «tentaba» es otra vez el molde (A2).
Texto: `{trap-2}Que no haya configurado nada no lo convierte en interceptación. A ese la red le desvía el tráfico a escondidas, y este se presenta como la sede. {rule-b}Quién lo pone decide el nombre.` **Δ +3.**

**PX-6 · MEDIA · s08-03 (`proxy:307`), consejo final y despedida** (A3, A4). Mantiene el juego de «enchúfate».
Texto: `{phrase}Y una web que no abre se repasa igual, parada por parada. {next}Ahora enchúfate tú {endcard}a las preguntas de la lección.` **Δ −2.** (El rótulo del `goal`, «¿no abre una web? la toma, la lista, el proxy», puede quedarse.)

---

## Lo que está bien y no hay que tocar

- **Imágenes mantenidas.** La gestora de dns vuelve como libreta (caché) y en el resumen; el recadero de proxy vuelve
  como lista de encargos (PAC) y la caja precintada vuelve en la trampa 3; el listín y la agenda de dns-ad vuelven en
  la respuesta 1 («La agenda interna se ha colado en el listín»); la biblioteca de dhcp vuelve en la regla
  («Primero a tu biblioteca…»); el conserje y la mesa electoral cierran la trampa 3 de dhcp.
- **Remates con la imagen.** «No se llega, pero se ve» (dns-ad), «decir que no también es hablar por megafonía»
  (dhcp), «Lo que gana es el camino, y no es poco» (proxy), «Paramos el reloj un momento» (hora), «Para cerrar el
  expediente» (dns).
- **Ideas antes del nombre** bien hechas en casi todo: resolución recursiva y remisión (dns s02), horizonte dividido
  y reenvío (dns-ad s02), concesión y DORA con su aviso de que la norma no lo usa (dhcp s02-06, s04-01), estrato 16
  como «el que te contesta que no lo sabe» (hora s02-05), control de acceso por puerto (proxy s02-02).
- **Identificadores fuera de la voz.** Ninguna IP, FQDN, host ni número de RFC se dice en voz; las cifras habladas
  (cinco minutos, una hora, quince minutos, ocho horas, mil segundos, un octavo de segundo) son las que hay que oír.
- **Entradas de pregunta** variadas y con gracia: «Saca el reloj», «Y ahora, cambia de bando», «Una carta de otra
  red», «Mira este atajo», «Ahora mira desde fuera».
- **Ritmo.** Emociones sin repetir en segmentos seguidos, sin «:» ni «;», frases dentro del límite y los «o sea» de
  cierre de capítulo bien repartidos (1–3 por vídeo).
