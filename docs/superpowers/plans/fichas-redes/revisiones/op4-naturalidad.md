# op4 · revisión de naturalidad (R16–R20)

Revisora de naturalidad, 2026-11-28. Leído: el brief de revisores y el de escritores, las reglas de «Narración hablada»
(`docs/superpowers/plans/2026-09-25-lesson-videos.md:49-110`), `video/vlan-arcedo/` y R03 como modelo, y de
`nueves-arcedo`, `capa4-arcedo`, `capa7-arcedo`, `salud-arcedo` y `tls-arcedo` el `narration.json`, el `storyboard.json`
(`goal`), el `lexicon.json` y la ficha. Para comparar entre vídeos: los cinco de op1 (`trama`, `subredes`, `vlan`, `rutas`,
`wan-wifi`) y un recuento de muletillas en todos los `video/*-arcedo/narration.json`.

No reviso la exactitud: si una propuesta toca un dato, el dato es el mismo que ya tenía el guion.

**Duración.** Recuento de palabras de voz (sin etiquetas): nueves 1295 (≈480 s a 2,7 palabras/s, principal, sobrado),
capa4 742, capa7 733, salud 739 y tls 731 (≈271–275 s más pausas y cuentas atrás, ya al límite). En las cuatro cápsulas,
cada propuesta que alarga lleva al lado de dónde sale el recorte, y el saldo de cada vídeo es cero o negativo (al final de
cada apartado).

En general el bloque suena hablado. Las frases son cortas y las imágenes, buenas y sostenidas (la hucha, las lámparas
con la regleta, el teléfono del ayuntamiento, el restaurante, la tienda, el intérprete). Las trampas se explican sin
ironía en el dato. Lo que más pide arreglo es **la repetición entre los cinco vídeos**: entradas de pregunta casi
calcadas, la misma fórmula de trampa y el arranque de capa7 y tls, que es prácticamente el mismo.

---

## A. Transversal (afecta a varios vídeos)

**T1 · MEDIA · «otra red / otra organización» en 14 de las 16 entradas de pregunta.** La voz marca casi todas las
preguntas como ajenas: nueves s09-01 y s11-01, capa4 s03-01, s05-01 y s07-01, capa7 s03-01, s05-01 y s07-01, salud
s03-01, s05-01 y s07-01, tls s03-01, s06-05 y s07-01. Con fórmulas casi iguales («Otra red, y toca contar», «Otra red,
para acabar», «Cerramos con otra red»…), es la hermana de la «Esta es de otra red» que el brief prohíbe copiar
(`BRIEF-escritores-bloques-2-6.md`, «Variedad»). Además, el rótulo de la pregunta ya lo dice en pantalla («pregunta tipo
test · ejemplo · otra red, no el Consorcio»), y el registro admite que lo diga solo el rótulo (`docs/superpowers/canon/arcedo.md:548`,
rutas-arcedo s12). Propuesta: la voz solo lo dice cuando la pregunta **se parece** a un dato del Consorcio (y se
confundiría), y con palabras distintas cada vez. Primera frase de cada entrada (el resto del segmento no cambia, salvo
donde se indica):

| Segmento | Ahora | Propuesta | Por qué |
|---|---|---|---|
| nueves s09-01 | «Ahora, un caso de enchufes, en otra organización. Una empresa va a montar…» | «Ahora, un caso de enchufes. Una empresa va a montar…» | «Una empresa» ya la saca del Consorcio (−3) |
| nueves s11-01 | «Para acabar, un recuento de votos en otra organización. Su clúster tiene cinco nodos…» | «Y un recuento de votos para terminar. Un grupo de cinco nodos, con un voto cada uno y sin testigo…» | El Consorcio no tiene cinco nodos. «Para acabar» ya sale en trama s07-01. Ver N2 para «clúster» |
| capa4 s03-01 | «Un grupo de otra red, que reparte por turno.» | «Un grupo que reparte por turno.» | El Consorcio usa otro algoritmo, así que no hay confusión (−2) |
| capa4 s05-01 | «Otra red, y toca contar.» | «Ahora, a contar conexiones.» | (+0) |
| capa4 s07-01 | «La última, de otra organización. Sirve descargas…» | «Queda una, de descargas. Un servicio recibe peticiones pequeñas…» | «La última» ya sale en subredes s11-01 y rutas s12-01 (+1) |
| capa7 s03-01 | «Una para pensar, fuera del Consorcio.» | «Vamos con una de nombres.» | Todas son para pensar. El rótulo dice que es ajena (−1) |
| capa7 s05-01 | «Cambiamos de red.» | Se queda | Es la única marca del vídeo que suena natural |
| capa7 s07-01 | «Otra red, para acabar. Su balanceador elige servidor…» | «Y la de cierre va de sesiones, en otro servicio. Su balanceador elige servidor…» | Aquí sí conviene marcarlo, porque la sede también guarda la sesión en memoria (+3) |
| salud s03-01 | «Fíjate en este servidor, de otra red.» | Ver S2 | — |
| salud s05-01 | «Ahora, con cronómetro, y en otra red.» | «Ahora, con cronómetro, en un balanceador que no es el nuestro.» | Hay que marcarlo, porque la sede también comprueba cada dos segundos (+3) |
| salud s07-01 | «Para despedirnos, un dial, en otra red.» | Ver S3 | — |
| tls s03-01 | «Arrancamos fuera del Consorcio.» | Se queda | Una marca por vídeo está bien |
| tls s06-05 | «…así que la siguiente la sacamos de otra red.» | Ver L4 | — |
| tls s07-01 | «Cerramos con otra red. Su balanceador termina el TLS…» | «Cerramos con una nota falsa. Un balanceador termina el TLS…» | s06-05 ya ha dicho que es de fuera, y «Su» se queda sin referente (+0) |

**T2 · MEDIA · La trampa se presenta casi siempre con «suena…, pero».** En la voz del bloque: nueves s05-03 («suena a
más»), nueves s11-03 («suena prudente»), capa4 s05-03 («suena a balanceo de manual»), capa7 s05-03 («Suena lógico»),
salud s05-03 («suena a vigilar mejor») y tls s05-03 («suena bien»): seis veces. Ya estaba en vlan s05-03 y rutas s12-03.
Además, capa7 s03-03 abre con «Lo fácil es creer», la fórmula de cuatro vídeos de op1 (vlan s03-03, subredes s06-03,
trama s05-03, wan-wifi s03-03). Y salud s07-03 usa «tienta», como vlan, rutas, trama, subredes y wan-wifi. Se queda
**una** «suena»: la de capa4 s05-03, que es la mejor («suena a balanceo de manual»). Las demás:
- nueves s05-03: ver N8.
- nueves s11-03: «Pararlo todo suena prudente, pero la mayoría está para que un trozo siga.» → «Pararlo todo parece lo
  prudente, pero la mayoría existe justo para que un trozo siga.» (+2)
- capa7 s03-03 y s05-03: ver P5 y P6.
- salud s05-03: «Preguntar más a menudo suena a vigilar mejor. Pero…» → «Preguntar más a menudo parece vigilar mejor.
  Pero…» (+0)
- salud s07-03: «Lo de perder la sesión tienta, pero…» → «Cualquiera diría que pierden la sesión, pero…» (+1)
- tls s05-03: ver L7.

**T3 · MEDIA · «Piensa en…» para presentar la imagen.** Sale siete veces en el bloque: nueves s02-03, s04-02, s06-04
(«Ahora piensa en») y s10-03, capa4 s02-02, capa7 s02-02 y salud s02-02. Hay al menos una en 22 de los 27 guiones
`*-arcedo`. En nueves, cuatro en un mismo vídeo. Propuesta:
- nueves s04-02: «Piensa en el ascensor de tu edificio.» → «Pasa como con el ascensor de tu edificio.» (+1)
- nueves s06-04: «Ahora piensa en un salón con dos lámparas.» → «Ahora, un salón con dos lámparas.» (−2)
- nueves s10-03: «Piensa en dos personas que se turnan…» → «Es como dos personas que se turnan…» (+0)
- capa7 s02-02: «Piensa en un restaurante con una puerta y dos cocinas.» → «Imagínate un restaurante con una puerta y dos
  cocinas.» (−1)
- salud s02-02: «Piensa en una tienda.» → «Fíjate en una tienda de barrio.» (+2). Si se adopta S2, la entrada de la
  pregunta 1 de salud ya no empieza por «Fíjate» y no choca.
- Se quedan nueves s02-03 y capa4 s02-02.

**T4 · MEDIA · capa7 y tls arrancan igual y repiten la misma regla SNI/Host.**
- Gancho. capa7 s01-01: «Por la única dirección pública del Consorcio entran dos webs, la informativa y la sede
  electrónica.» tls s01-01: «El Consorcio de Arcedo publica sus webs por una sola dirección y un solo puerto. Detrás hay
  dos, la informativa y la sede electrónica.» Son dos lecciones seguidas con el mismo arranque. Cambia el de tls (ver
  L1).
- La pregunta 2 de tls (qué elige el certificado) se responde con una frase de capa7. capa7 s02-06 dice: «Con el nombre
  del saludo elige el certificado, y con la cabecera Host de cada petición, el grupo.» Y tls s05-03 y su tarjeta repiten
  lo mismo: «El SNI elige el certificado. El Host, el grupo». En capa7, el certificado no es el tema (lo es en tls).
  Arreglo en capa7 (ver P4): quitar el certificado de s02-06 y dejar solo el Host para el grupo. Así la regla de tls es
  nueva cuando llega.

**T5 · BAJA · Cierres y promesas con la misma plantilla.**
- La frase final sigue en los diez vídeos (op1 + op4) el molde «Ante / Si / Cuando X, pregúntate / mira primero Y». La
  de tls («Ante cualquier diseño, pregunta primero dónde se descifra») es casi la de subredes («Y ante cualquier prefijo,
  empieza por…») y la de trama («…pregúntate primero en qué envoltorio va»). Ver L6. Las de nueves, capa7 y salud se
  quedan: el molde es parecido, pero las frases tienen gracia propia.
- «Hoy vemos» sale en capa4 s01-02 y tls s01-02, y «Vamos a ver qué…» en capa7 s01-02 y salud s01-02. Ver C3 y L1. capa7
  y salud se pueden quedar, con una sola de las dos cambiada si sobra tiempo: salud s01-02 «Vamos a ver qué preguntan…»
  → «Te enseño qué preguntan…» (−1).
- El resumen de salud s08-01/02 («tres ideas. Una, … Dos, … Y tres») copia la forma de trama s08-01/02 («Te llevas
  tres ideas. Una, … Dos, … Y tres»). Ver S6.

**T6 · BAJA · La idea del hash sale dos lecciones seguidas con casi la misma tarjeta.** capa4 s04-05: «Hash módulo N:
cambiar los miembros recoloca casi todo». capa7 s07-03: «Hash de la IP: cambiar el número de servidores remezcla». Es
un repaso legítimo, pero conviene que la voz lo presente como recuerdo y que la tarjeta de capa7 diga lo nuevo, que son
las sesiones. Ver P8.

**T7 · BAJA · Imágenes que se pisan entre vídeos.** capa4 usa el teléfono de atención del ayuntamiento para la IP
virtual. salud usa otro teléfono («Como cuando llamas a la tienda», s04-02, y el icono «el teléfono» del resumen) con
otro significado. Y hay tres puertas seguidas: el portero de capa7, el intérprete de tls y «que te abran la puerta» en
salud. Lo de las puertas se puede dejar, porque en cada vídeo la puerta cumple otro papel. Lo del teléfono de salud se
arregla con S1.

---

## B. nueves-arcedo (R16, op4m1, principal)

**N1 · MEDIA · s08-06: «para» se oye como preposición.** «A la pieza que, ella sola, para el servicio se la llama
punto único de fallo.» Al oído es «para el servicio» (con destino al servicio), no «detiene el servicio». Propuesta:
«Si una pieza, ella sola, puede tumbar el servicio, es un punto único de fallo. Encontrarla es lo primero.» (−1)

**N2 · MEDIA · «clúster» y «nodo» aparecen por primera vez dentro de la pregunta 5.** s10 habla de «la pareja», «el
grupo» y «votos», y de pronto s11-01 dice «Su clúster tiene cinco nodos». Va contra la regla 3: ningún término se usa
antes de explicarlo. Propuesta, que de paso pone la idea antes del nombre del quórum:
- s10-06: «La defensa clásica es el quórum. El grupo solo sigue si reúne más de la mitad de los votos. Así que, tras un
  corte, solo puede seguir un trozo.» → «La defensa clásica es contar votos. Cada equipo del grupo, cada nodo, tiene uno,
  y el grupo solo sigue si reúne más de la mitad. Eso es el quórum, y tras un corte solo puede seguir un trozo.» (+8)
- s11-01: «Su clúster tiene cinco nodos…» → «Un grupo de cinco nodos…» (ya va en T1).

**N3 · BAJA · s10-07: el nombre va delante de la idea.** «Con dos no hay desempate, y para eso está el testigo, un
tercer voto que no da servicio.» → «Con dos no hay desempate, así que se añade un tercer voto que no da servicio, el
testigo.» (+0)

**N4 · MEDIA · s10-01: «dirección virtual» sin explicar.** La IP virtual se explica en la lección siguiente (capa4
s02-01). Aquí sale a pelo: «Uno atiende la dirección virtual del servicio». Propuesta: «Volvemos a la pareja de
balanceadores. Uno atiende la dirección por la que entra el servicio, y el otro espera para relevarlo. Eso es
activo-pasivo.» (+3). Y en s10-05: «Si decide que ha muerto, toma la dirección virtual.» → «Si decide que ha muerto, se
queda con esa dirección.» (+0). La pantalla puede seguir rotulando la VIP.

**N5 · BAJA · s10-04: la imagen de la radio se pierde justo cuando más ayuda.** s10-03 presenta la radio y s10-04 vuelve
al cable. Regla 6: la imagen vuelve con el concepto. Propuesta: «Ahora imagina que se suelta ese cable con los dos
encendidos. La radio se queda muda, y el pasivo no sabe si su compañero se ha ido o si solo falla la radio.» (+0). En
pantalla, la radio del mostrador se apaga en `cut`.

**N6 · BAJA · s02-04: frase de escritura.** «Así que una cuenta dice siempre con qué año y qué mes trabaja.» →
«Así que, cuando des una cifra, di siempre si cuentas por año o por mes.» (+1)

**N7 · BAJA · «parada» como nombre incontable.** «¿Cuánta parada al año le queda…?» (s03-01), «divide la parada entre
diez» (s03-03 y s12-01), «casi toda la parada» (s08-03). Suena a jerga, y «tiempo parado» se entiende mejor. Opcional:
s03-01 «¿Cuánto tiempo parado le queda al año, comparado con antes?», s03-03 y s12-01 «divide entre diez el tiempo
parado». La tarjeta puede seguir con «Parada = …».

**N8 · BAJA · s05-03: «suena a más, pero no lo es» no es exacto.** Doblar el MTBF sí da más que hoy; lo que no da es más
que la otra propuesta. Propuesta: «Doblar el tiempo entre fallos parece la gran mejora, pero rinde lo mismo que volver
en la mitad.» (+5). Esto también resuelve un caso de T2.

**N9 · BAJA · s09-03: «que hoy es solo un supuesto» se entiende de dos maneras.** Puede ser «un caso de examen» o «una
hipótesis». Propuesta: «En el Consorcio, quitar ese punto sería un CPD de respaldo en otro edificio, y hoy no lo tiene.»
(−1). El registro dice que el Consorcio no tiene CPD de respaldo (`canon/arcedo.md:488`).

**N10 · BAJA · s08-03: comentario sobre la lección dentro de la historia.** «La lección hace la cuenta con cifras
supuestas.» Opcional: «Con cifras de ejemplo, la cuenta sale clara.» (−3)

Saldo de nueves: unas +13 palabras (≈ 5 s), dentro de la ventana del principal (480 s estimados frente a 600).

---

## C. capa4-arcedo (R17, op4m2, cápsula)

**C1 · MEDIA · s06-03: la comparación no se entiende.** «Pero el cliente solo acepta respuestas de la IP virtual, como
tú con un número desconocido.» ¿Qué hace uno con un número desconocido? Hay que deducirlo. Propuesta, con el teléfono que
ya lleva el vídeo: «Pero el cliente solo acepta la respuesta de la IP virtual. Si te devuelve la llamada un número que
no conoces, no lo coges.» (+5)

**C2 · BAJA · s06-01: frase de escritura.** «Elegido el servidor, hay tres maneras de hacerle llegar los paquetes. Las
separa qué origen ve el servidor y por dónde vuelve la respuesta.» → «Ya hay servidor. Ahora, para hacerle llegar los
paquetes hay tres maneras, y cambian en dos cosas: qué origen ve y por dónde vuelve la respuesta.» (+3; es el único
«:» del segmento).

**C3 · BAJA · s01-02: «hoy vemos» (igual que tls) y una lista sin verbo.** «…y hoy vemos su base, la capa cuatro. Qué
dirección conoce el vecino, a quién le toca atenderle y por dónde vuelve la respuesta.» → «…y empezamos por su base, la
capa cuatro. Te enseño qué dirección conoce el vecino, a quién le toca atenderle y por dónde vuelve la respuesta.» (+1)

**C4 · BAJA · s08-03: «eso» dos veces.** «Eso, en la siguiente lección. Antes de eso, a practicar…» → «La capa cuatro
no ve lo de dentro, como la ruta que se pide. Eso queda para la siguiente. {next}Antes, a practicar {endcard}con las
preguntas de esta.» (−4)

**C5 · BAJA · s03-01: «reparte por turno» antes de que se explique el turno.** El turno no se explica hasta s04-02. Se
entiende igual, así que basta con la versión de T1. Opcional: «Un grupo que reparte según el peso.»

Recortes para compensar: C4 (−4), T1 (capa4 −2, +0, +1). Saldo con C1, C2 y C3: unas +4 palabras. Si no hay margen,
quitar «Visto desde el servidor,» de s06-06 («Un proxy completo es igual.», −4), con lo que el saldo queda en 0.

---

## D. capa7-arcedo (R18, op4m3, cápsula)

**P1 · MEDIA · El gancho es el mismo que el de tls.** Lo arregla tls (L1). capa7 se queda como está.

**P2 · MEDIA · s06-04: no se entiende a la primera.** «Por la dirección falla con el NAT, porque un ayuntamiento
entero sale por una sola y cae en un solo servidor.» → «Por la dirección no sirve, porque detrás de un NAT un
ayuntamiento entero sale por la misma, y todos caerían en un solo servidor.» (+4)

**P3 · BAJA · s02-04: el nombre va delante de la idea, en una lista.** «Con HTTPS, eso es terminar TLS, tener el
certificado y descifrar.» → «Con HTTPS, eso pide tener el certificado y descifrar, lo que se llama terminar el TLS.» (+1)

**P4 · MEDIA · s02-06: le quita a tls su pregunta 2 (ver T4).** «El del Consorcio descifra. Con el nombre del saludo
elige el certificado, y con la cabecera Host de cada petición, el grupo.» → «{adc}El del Consorcio descifra, {cert}{host}y
elige el grupo con la cabecera Host de cada petición.» (−7). En el storyboard, `cert` y `host` pasan a ir juntos (o se
quita la animación del certificado de s02). La pregunta 1 sigue funcionando: el «nombre del saludo» ya está en s02-05.

**P5 · BAJA · s03-03: «Lo fácil es creer…» (fórmula de op1).** → «Parecería que cada petición repite ese nombre, pero
solo viaja una vez, al abrir la conexión. {rule-a}Por eso se reparte por Host.» (+1)

**P6 · BAJA · s05-03: «Suena lógico que la salte…»** → «Lo natural sería que la saltara, pero le llega pegada delante
de los datos.» (+0)

**P7 · BAJA · s04-01 y s06-01: «Segundo asunto», «Tercer asunto».** «Asunto» suena a orden del día. → «Segunda cosa.» y
«Y la tercera.» (+0)

**P8 · BAJA · s07-03 y su tarjeta repiten la de capa4 (ver T6).** Voz: «Parece que el nuevo solo recibiría clientes
nuevos, pero la cuenta depende de cuántos servidores haya. Cambias el número, y se remezclan.» → «Parece que el nuevo
solo recibiría clientes nuevos, pero es la cuenta de la lección anterior. {rule-c}Cambias el número de servidores, y se
remezclan.» (+0). Tarjeta: «Hash de la IP: cambiar el número de servidores remezcla» → «Persistir por hash de la IP: un
servidor más rompe sesiones en memoria». Que el revisor de exactitud confirme la redacción.

**P9 · BAJA · Léxico.** En la voz salen «Forwarded» (s04-02), «Host» (s02-06 y s03-03) y «PROXY» (s04-05) sin entrada
de léxico. Lo de PROXY ya es una pregunta abierta de R18. Hay que añadir Forwarded a esa pregunta para Lidia, sin
inventar la pronunciación.

Saldo con todo: −7 +4 +1 +1 −1 +3 (T1) −1 (T3) ≈ 0.

---

## E. salud-arcedo (R19, op4m4, cápsula)

**S1 · MEDIA · s04-02: sujeto ambiguo y un teléfono que ya es de capa4.** «Como cuando llamas a la tienda. Una vez sin
respuesta no la cierra. Tres seguidas, ya sí.» ¿Quién «no la cierra»? Además, el teléfono es la imagen de capa4 (T7).
Con el timbre se sigue en la tienda, que es la imagen del vídeo: «Como con el timbre de la tienda. Si no abren una vez,
no das por hecho que ha cerrado. Tres seguidas, ya sí.» (+5). En el storyboard, s04 pasa a mostrar un timbre en vez del
teléfono, y el icono del resumen de s08 pasa de «el teléfono» a «el timbre».

**S2 · MEDIA · s03-01: «este servidor» y «un servidor» en la misma entrada.** «Fíjate en este servidor, de otra red. Su
balanceador acepta cualquier respuesta de éxito o de redirección. Un servidor redirige…» No se sabe si son el mismo. →
«Fíjate en esta comprobación. Da por buena cualquier respuesta de éxito o de redirección. Un servidor redirige todas las
peticiones, también la suya, a una página de error. ¿Qué hace el balanceador?» (−3)

**S3 · BAJA · s07-01: «Para despedirnos, un dial… Para retirar…»** Hay dos «para» seguidos, y «un dial» no se entiende
solo con la voz. → «Para despedirnos, una de pesos, en un servicio que no es la sede. Al retirar un servidor le ponen el
peso a cero, o sea, nada del reparto…» (+3). Se marca la red porque el caso se parece a la sede (cookie y sesión en
memoria).

**S4 · BAJA · s03-03: la cuarta vez que se dice «cada comprobación ve solo lo que pregunta».** Sale en s02-05, s03-03,
s08-01 y s08-03. La regla 4 pide dos. Cambia la regla de s03-03 por lo concreto de la pregunta: «O sea, que una
comprobación vale lo que vale su pregunta.» → «O sea, que mira el código, no la página.» (−3)

**S5 · BAJA · s04-08: «flapping».** Es el término de la lección (`src/data/opo/op4-m4.ts:130`), así que se queda. Para
que el resumen («el vaivén», s08-02) recoja la imagen: «…y cada vez que entra le cae toda su carga. A ese vaivén se le
llama flapping.» (+2). La pronunciación ya es una pregunta abierta de R19.

**S6 · BAJA · s08-01/02: la forma del resumen es la de trama (ver T5).** «Antes de irte, tres ideas. Una, cada
comprobación… Dos, salir cuesta… Y tres, para retirar…» → «Antes de irte, repasamos. {rule-1}Cada comprobación ve solo
lo que pregunta.» y «{rule-2}Salir cuesta fallos por intervalo, y los umbrales frenan el vaivén. {rule-3}Y para retirar
un servidor, primero drenaje.» (−3)

**S7 · BAJA · s02-06.** «exige un doscientos exacto» → «exige exactamente el código doscientos» (+1).

Saldo: +5 −3 +3 −3 +2 −3 +1, más T1 (+3), T2 (+1) y T3 (+2) ≈ +8. Para compensar, quitar «Son los valores por defecto
de un fabricante.» de s04-04 y dejar «Ninguna norma los fija, son de un fabricante.» (−3), y dejar la versión de S5 sin
la frase añadida (−2). O bien no adoptar el cambio de T3 en salud (−2), con lo que el saldo queda en ≈ +1.

---

## F. tls-arcedo (R20, op4m5, cápsula)

**L1 · MEDIA · Gancho calcado de capa7 (ver T4), y «Hoy vemos» igual que capa4.** Propuesta, con las mismas pistas:
- s01-01: «{building}Todo lo que llega a las webs del Consorcio de Arcedo viene cifrado. {two}Pero la informativa y la
  sede electrónica no lo tratan igual.» (−3)
- s01-02: «{title}La diferencia está en el cifrado. {promise}Veremos quién lo abre, a qué web va cada visita y quién pide
  identificarse.» (−2)

La pantalla del gancho puede seguir enseñando la dirección y el puerto únicos. La voz lo cuenta en s04-04 («una
dirección, un puerto y dos webs»), y ahí funciona como revelación.

**L2 · MEDIA · s02-06: «la web informativa… se descarga».** Al oído es «la web se baja de Internet». «Descarga» es el
término de la lección para terminar el TLS, pero dicho de una web suena a otra cosa. → «En el Consorcio, la web
informativa, que es pública, se descifra en el balanceador, y sus servidores reciben la petición en claro. {sede}La
sede, con información más confidencial, se recifra. Eso lo decide el Consorcio, la norma no lo dice.» (+2). El término
«descargarlo» ya se presentó en s02-03, y el resumen («Descargar deja la petición en claro») se entiende porque ya está
definido.

**L3 · MEDIA · La pregunta 2 se contesta con la frase de justo antes.** s04-01/02 acaba de decir que el certificado se
enseña antes de descifrar y que el nombre del saludo es el SNI. Y capa7 s02-06 ya lo había dicho (T4). Con P4 se quita
lo de capa7. Aquí, para que no se resuelva por eco, s04-02 no debe ligar el SNI con el certificado en la misma frase que
lo nombra: «¿Cómo sabe cuál? Porque el navegador, al saludar, dice en abierto el nombre de la web que busca. Ese nombre
es el SNI.» → «Al saludar, el navegador dice en abierto el nombre de la web que busca. {sni}Ese nombre es el SNI.»
(−5). Y la frase anterior se queda en: «El balanceador tiene un certificado para cada web, y tiene que enseñar uno antes
de descifrar nada.» (−1). Que el revisor de exactitud decida si la pregunta sigue siendo fácil.

**L4 · BAJA · s06-05: «no consta» suena a acta.** También es una de las «otra red» de T1. «En el Consorcio no consta que
la sede pida certificado al visitante, así que la siguiente la sacamos de otra red.» → «Del Consorcio no sabemos que la
sede pida certificado al visitante, así que la siguiente la buscamos fuera.» (−1). Se mantiene la cautela del original.

**L5 · BAJA · s06-04: aprovechar que capa7 ya dijo lo mismo.** «Y el servidor solo debería creerse esa nota si viene
del balanceador.» → «Y, como con la dirección del cliente, el servidor solo se cree esa nota si viene del balanceador.»
(+1)

**L6 · BAJA · s08-03: la frase final copia el molde de op1 (ver T5).** «Ante cualquier diseño, pregunta primero dónde se
descifra.» → «Delante de cualquier balanceador, lo primero es saber dónde se descifra.» (+2). En la pantalla de s08, la
frase pasa a «¿Dónde se descifra?».

**L7 · BAJA · s05-03: «suena bien» (T2).** «La cabecera Host suena bien, pero va dentro de lo cifrado.» → «Lo de la
cabecera Host tiene lógica, pero va dentro de lo cifrado.» (+2)

**L8 · BAJA · La palabra «clave» con dos sentidos.** En la imagen, «clave» es el idioma cifrado (s02-01, s02-04). En
s02-05, «cada servidor guarda su clave privada» usa la palabra técnica. Se entiende, pero puede liar. Opcional: «…y cada
servidor guarda la llave de su certificado, la clave privada.» (+5). Si no hay margen, se deja.

Saldo sin L8: −3 −2 +2 −6 −1 +1 +2 +2, más T1 (+0) ≈ −5.

---

## G. Lo que está bien y no hay que tocar

- Las imágenes principales y su regreso: la hucha (nueves s02 → s03), las dos lámparas que vuelven con la regleta
  (nueves s06-04 → s08-04), el teléfono del ayuntamiento que vuelve en «coge el teléfono» y «a quien esté más libre»
  (capa4), el restaurante entero con el portero, el camarero, la comanda cerrada, el fogón y la pizarra (capa7), la tienda
  con la luz, la puerta, el despachar y la persiana (salud), y el intérprete con sus tres pasillos y la nota (tls).
- Frases con chispa que hay que conservar: «Pero con un "siempre" no se diseña nada», «O sea, los nueves se suman», «es
  peor que una caída limpia», «Antes de presumir de nueves, busca qué comparten tus parejas», «suena a balanceo de
  manual», «Unos reparten, y otros concentran», «Ver al cliente no es contestarle directo», «Si un trámite se corta,
  pregúntate dónde vivía la sesión», «Si un panel dice que todo va bien, piensa qué le han preguntado», «el cifrado
  protege el camino, no dice quién escribió la nota».
- La idea va antes del nombre en casi todo: el MTBF y el MTTR, el cerebro dividido, la IP virtual, el NAT de destino, el
  retorno directo, el drenaje, el SNI y el ALPN (las excepciones son N2, N3 y P3).
- Ni direcciones, ni hosts, ni FQDN en la voz, en ninguno de los cinco. Los fabricantes solo en pantalla.
- Las respuestas (segmentos `ok-`) empiezan por la opción correcta dicha llana, sin «¡Correcto!».
- Los cierres a la lección son distintos en los cinco vídeos y distintos de op1.
- Duración: con estas propuestas ninguna cápsula crece de forma neta; nueves crece unos 5 s y le sobra margen.
