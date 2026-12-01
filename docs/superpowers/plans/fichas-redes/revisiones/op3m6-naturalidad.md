# Revisión de naturalidad · op3m6 · `gestion-arcedo` (R33)

Revisor de naturalidad, solo lectura, 2026-12-01. Guion sin congelar: `video/gestion-arcedo/narration.json` +
`storyboard.json`, ficha `R33-op3m6.md`. Comparado con los otros cinco de op3 (`dns`, `dns-ad`, `dhcp`, `hora`,
`proxy`, tal como están hoy en disco), con los cinco de op1 (`trama`, `subredes`, `vlan`, `rutas`, `wan-wifi`), con el
modelo `vlan-arcedo` + R03 y con el criterio de `revisiones/op3-naturalidad.md` (A1–A8). Reglas: «Narración hablada»
del plan de vídeos §1.

Cómo leer las citas: `n:NN` = `video/gestion-arcedo/narration.json`, línea donde empieza el segmento. **Δ** = palabras
que cambian (sin `<…>` ni `{…}`). Todas las propuestas conservan los cues `{…}` del original. Ninguna frase propuesta
pasa de 22 palabras ni lleva «:» o «;». Lo que toca un dato va marcado **(a exactitud)**.

**Balance de duración, si se aplica todo:** +10 palabras (+11 con la opcional G-19; ≈ +3,7 s): de 324,1 s a ≈ 328 s, por debajo de 335. Si
hay que volver a 324 s, se quitan, por este orden, G-4 (+2), la parte «y estimar el total» de G-13 (+2, se vuelve a
«y extrapolar») y G-19 si se aplicó (+1), sin perder nada importante, y después el recorte que ya prevé la ficha
(s02-04, −16).

No hay ningún hallazgo **BLOQUEA**. El guion suena a persona hablando y las tres imágenes funcionan. Los problemas
son de comprensión al oído (un término que no se ha presentado, una palabra que en España significa otra cosa, un
porqué que solo está en pantalla) y una pregunta cuya respuesta se dice diez segundos antes.

---

## Hallazgos

**G-1 · MEDIA · s02-03 (`n:46`) · «Piensa en el cuentakilómetros de un coche. No te dice a qué velocidad vas, sino
cuánto llevas.»**
Dos problemas. (1) En España «cuentakilómetros» se usa a diario para el **velocímetro** («el cuentakilómetros marcaba
ciento veinte»); el DLE recoge también ese uso coloquial. Justo lo que la frase dice que no hace es lo que mucha gente
entiende por cuentakilómetros, así que la imagen tropieza al oído. (2) «Piensa en…» es la entrada fija de imagen que
A1 de `op3-naturalidad.md` dejó solo en dns y proxy; hoy la llevan `dns-arcedo` y `proxy-arcedo`, y este sería el
tercero del bloque.
Arreglo (Δ 0):
> `<warm> {odo}El total de kilómetros de un coche no te dice a qué velocidad vas, sino cuánto llevas.`

El dibujo no cambia (el total, sin aguja). Si se quiere, el título de escena «El cuentakilómetros» pasa a «Los
kilómetros del coche» (solo pantalla).

**G-2 · MEDIA · s02-07 (`n:70`) · el porqué de los 64 bits solo está en pantalla.**
La voz dice que el contador de 32 bits da la vuelta en 34 s y salta a «se lee el de sesenta y cuatro», pero no dice
por qué 34 s es un problema: que el servidor solo mira cada cinco minutos. Eso está en el rótulo `fast` («varias
vueltas que la resta no ve»), no en la voz, y quien escucha sin mirar no une las dos cosas. El dato de los cinco
minutos ya salió en s02-01, así que basta con recordarlo.
Arreglo (Δ +7):
> `<confident> {fast}El de treinta y dos bits, a un gigabit, da la vuelta en treinta y cuatro segundos. Y el servidor
> mira cada cinco minutos. {hc}Por eso, en los enlaces rápidos se lee el de sesenta y cuatro.`

(«a un gigabit» sin «por segundo» es como se dice hablando; el rótulo da la unidad.) Lo compensa G-3.

**G-3 · BAJA · s02-05 (`n:58`) · «En una interfaz de un conmutador de la sede, dos lecturas con cinco minutos de
diferencia dan unos cincuenta megabits por segundo.»**
22 palabras justas y una cadena de «de» («de un conmutador de la sede… de diferencia») que suena a texto escrito. El
conmutador ya está en pantalla (DIST1).
Arreglo (Δ −5):
> `<clear> {rate}Con el tráfico, igual. En una interfaz de la sede, dos lecturas separadas cinco minutos dan unos
> cincuenta megabits por segundo.`

**G-4 · BAJA · s02-06 (`n:64`) · «un contador corto, al llegar al final, vuelve a empezar».**
«Corto» no le dice nada al oyente, que aún no ha oído hablar de 32 ni de 64 bits. La imagen de la escena es el
cuentakilómetros de pocas cifras que pasa de 99999 a 00000: la voz puede engancharse a ella.
Arreglo (Δ +2):
> `<thoughtful> {wrap}Y ojo, que un contador de pocas cifras, al llegar al tope, vuelve a cero.`

**G-5 · MEDIA · s03-03 (`n:107`) · trampa 1 · «Dividirlo entre cinco minutos parece una cuenta, pero ese número viene
de mucho antes.»**
«Parece una cuenta» no se entiende (dividir **es** una cuenta) y sigue el molde «parece… pero» que A2 quería reducir.
«De mucho antes» es vago, cuando el `trapWhy` lo dice exacto: viene del último reinicio. Mejor decir qué es de verdad
la opción falsa.
Arreglo (Δ +1):
> `<firm> {trap-1}Dividirlo entre cinco minutos no sirve, porque ese número lleva sumando desde el último reinicio.
> {rule-a}Dos lecturas, la resta y el tiempo.`

**G-6 · MEDIA · s04-03 (`n:131`) y s05-01 (`n:155`) · la voz dice «gravedad» y el examen dice «severidad».**
La voz usa solo «gravedad» (s04-02, s04-03, s05-01). La pantalla de la pregunta 2, la tarjeta, la lección
(`src/data/opo/op3-m6.ts:15`, `:143`, `:166`, `:290`) y el examen dicen **severidad**. Quien estudia tiene que oír la
palabra al menos una vez, después de la idea, y la pregunta de la voz tiene que usar la misma palabra que su
tarjeta.
Arreglo s04-03 (Δ +4; junto con G-7, Δ total del segmento +5):
> `<steady> {syslog}Ese diario se llama syslog. {scale}La gravedad, que aquí llaman severidad, va del cero al siete, y
> el orden engaña. El cero es lo peor, una emergencia, y el siete, la depuración.`

Arreglo s05-01, última frase (Δ 0):
> `¿Qué severidades deja pasar?`

**G-7 · BAJA · tres nombres presentados con el mismo molde.** «Esa conversación es SNMP» (`n:40`), «Eso es syslog»
(`n:131`) y «Un flujo es eso» (`n:210`): la idea antes del nombre está bien hecha, pero tres veces con «es eso» en un
vídeo de cinco minutos se nota. Se queda SNMP; syslog cambia en G-6 («Ese diario se llama syslog», Δ +1) y el flujo
se ata a su imagen (Δ +1):
> `<steady> {flow}Cada llamada sería un flujo. El propio conmutador agrupa los paquetes por direcciones, puertos y
> protocolo.`

**G-8 · MEDIA · s04-05 (`n:143`) · «Por el canal clásico, sin acuse, un aviso se puede perder…».**
«Sin acuse», a secas, no se dice hablando (se dice «acuse de recibo») y al oído se puede perder. «Canal clásico» es
vago.
Arreglo (Δ +2):
> `<thoughtful> {udp}Y el camino importa. Por la vía clásica, que no confirma nada, un aviso se puede perder sin que
> nadie se entere.`

**G-9 · BAJA · s04-06 (`n:149`) · «los manda con conexión y cifrados, por TLS».**
«Con conexión» suena a texto técnico traducido. Mejor decir qué gana: que la entrega se confirma.
Arreglo (Δ 0) **(a exactitud: la confirmación la da el TCP sobre el que va TLS; la lección dice «fiable y cifrado»)**:
> `<confident> {tls}Por eso el Consorcio, donde puede, los manda por TLS, con entrega confirmada y cifrados.`

**G-10 · BAJA · «cuenta» después de un capítulo de contadores.** «Cada equipo cuenta lo suyo» (`n:119`) y «Syslog
cuenta qué pasó» (`n:283`) llegan justo después de hablar de contadores que cuentan, y al oído «cuenta» puede ser
«contar números». En el cierre además rompe el paralelo «el contador dice… el flujo dice…».
Arreglos: s04-01 «Cada equipo avisa de lo suyo en cuanto ocurre.» (Δ +1); s08-02 «{rule-2}Syslog dice qué pasó, y el
cero es lo peor.» (Δ 0).

**G-11 · BAJA · s04-02 (`n:125`) · «cada línea sale enseguida hacia el CPD».**
El protagonista es el servidor, que ya está en el CPD; «hacia el servidor» se entiende mejor y ahorra decir CPD por
segunda vez. Arreglo (Δ 0): `{send}Solo que aquí cada línea sale enseguida hacia el servidor.`

**G-12 · BAJA · s05-02 (`n:180`) · «De la cero a la tres.»**
Cambia de género dentro del vídeo: s04-03 dice «del cero al siete» y s05-03, «Del tres al siete». Arreglo (Δ −2):
`<confident> {ok-2}Del cero al tres. Lo más grave lleva el número más bajo.`

**G-13 · MEDIA · s06-06 (`n:228`) · la respuesta de la pregunta 3 se dice justo antes.**
«Ahorra trabajo, pero se le escapan las conversaciones pequeñas», y el `goal` de s06 la dibuja en `small` (la
conversación de tres paquetes que no llega a la tabla). Diez segundos después, la pregunta 3 pregunta «¿Qué se
pierde?»: queda en un ejercicio de memoria inmediata. Las preguntas 1 y 2 sí aplican lo explicado a un caso nuevo; esta
no. La regla se queda entera en `ok-3`, `rule-c`, la tarjeta y el cierre.
Arreglo de voz (Δ −3), y de paso sin «extrapolar», que es palabra de libro y además anticipa «el total se estima» de
`rule-c` (Δ +2):
> `<thoughtful> {sample}En enlaces muy rápidos, el equipo puede mirar solo uno de cada muchos paquetes y estimar el
> total. {small}Ahorra trabajo, pero tiene su precio.`

Arreglo de pantalla (storyboard, `small`): en lugar de la conversación que se escapa, un «¿y qué se pierde?» sobre el
enlace. La conversación de tres paquetes que no llega a la tabla se queda solo en `rule-c`, donde ya está.

**G-14 · MEDIA · s07-01 (`n:234`) · «Esta viene de otra red, con enlaces mucho más rápidos.»**
Es casi la entrada del modelo: `vlan-arcedo` s05-01, «Esta es de otra red, no del Consorcio». En op3 ya hay «Una carta
de otra red» (hora) y «La tercera pasa en otra red» (proxy). El rótulo ya dice «otra red, no el Consorcio».
Arreglo (Δ 0):
> `<intrigued> {q3}Cambio de escenario. En otra red, con enlaces mucho más rápidos, el encaminador mira solo uno de cada
> mil paquetes para sus flujos. ¿Qué se pierde?`

(«Cambio de escenario» no sale en ningún `narration.json` del repo.)

**G-15 · MEDIA · s07-02 (`n:259`) · «para el colector no existen».**
«Colector» no se ha dicho nunca en la voz (siempre «el servidor»; la palabra solo está en el rótulo de s06), y
justo en la respuesta, que es donde más importa entenderla.
Arreglo (Δ 0):
> `<confident> {ok-3}Las conversaciones cortas. Si ningún paquete suyo cae en la muestra, en los flujos no existen.`

**G-16 · BAJA · s07-03 (`n:265`) · «Perder paquetes sería serio, pero…».**
Valora la opción falsa antes de decir qué es (el molde de A2). Lo bueno, «mirar no es tocar», se queda.
Arreglo (Δ −1):
> `<firm> {trap-3}Perder paquetes, no. Mirar no es tocar, y el tráfico pasa entero. {rule-c}El total se estima, y las
> pequeñas se escapan.`

**G-17 · BAJA · Gancho, s01-01 (`n:22`) · «En el CPD del Consorcio de Arcedo hay un servidor que…».**
Mismo arranque que `dns-ad-arcedo` («En el Consorcio de Arcedo hay nombres que…») y que trama y vlan (A7). Arreglo
(Δ 0): `<curious> {cpd}Hay un servidor en el CPD del Consorcio de Arcedo que no atiende a nadie. {listen}Se pasa el día
escuchando a la red.`

**G-18 · BAJA · «Cuánto ha pasado», en el gancho (`n:28`) y en el capítulo 1.**
Al oído, y más en el título del capítulo («Cuánto ha pasado»), se entiende «cuánto tiempo ha pasado». Además, s02-01
abre con «Primero, el estado», que no repite la promesa (s04-01 y s06-01 sí la repiten: «lo que pasa», «las
conversaciones»).
Arreglos (Δ 0): s01-02 «…Cuánto tráfico pasa por cada equipo, qué le ha ocurrido y quién habla con quién.»; s02-01
«{poll}Primero, el tráfico. Cada cinco minutos…». En pantalla, el capítulo 1 y su chip pasan a «Cuánto tráfico pasa».

**G-19 · BAJA · s08-01 (`n:277`) · «Un servidor, tres preguntas.»**
Mismo molde que el cierre de `proxy-arcedo` en el mismo bloque («De la toma a la web, tres paradas»). Opcional (Δ
+1): `<cheerful> {recap}Vuelta al servidor que escucha. {rule-1}El contador dice cuánto, y se lee dos veces.` Si se
prefiere no tocarlo, no pasa nada: va ligado a la imagen del vídeo, como pedía A5.

**G-20 · BAJA · SNMP sin léxico (`lexicon.json`).** La ficha lo deja como pregunta para Lidia. En España se dice letra
a letra, «ese ene eme pe», y es lo que propongo: añadir `"SNMP": "ese ene eme pe"` a `video/gestion-arcedo/lexicon.json`
para que el validador deje de avisar y la comprobación de su grabación lo reconozca. Si ella lo dice de otra forma,
se cambia esa entrada. syslog «sis log», CPD y TLS están bien.

---

## Siglas e identificadores en voz

Bien. Se dicen solo CPD (dos veces; una baja con G-11), SNMP (una), syslog (tres) y TLS (una), todas necesarias.
Ningún equipo, dirección, puerto, OID ni RFC en voz. MIB, OID, IPFIX y NetFlow solo en pantalla, y no hacen falta en
voz. «Megas» para 48 MB es natural en España y se puede quedar (pregunta 6 de la ficha), aunque convive con «megabits»
en s02-05: si Lidia duda, «megabytes» cuesta una palabra.

## Lo que está bien y no hay que tocar

- La imagen del diario de a bordo y la de la factura detallada del móvil («pero no lo que dijiste»): claras y nuevas
  en el repo.
- «A ver qué lees tú» y «Te toca poner el filtro»: entradas con juego propio, ligadas a la pregunta.
- La idea antes del nombre en SNMP («Él hace de gestor, y en cada equipo le contesta un agente… Esa conversación es
  SNMP»).
- s04-04 (el enlace caído es un tres; el inicio de sesión, un seis): ejemplos concretos que se entienden al oído.
- La trampa 2 dice qué es de verdad la opción falsa («ahí entra hasta la depuración»), y «mirar no es tocar» en la 3.
- El consejo final, «Cuando la red va rara, pregunta a los tres antes de fiarte de uno»: coloquial, distinto de los
  demás del bloque y ligado al vídeo. La despedida «Lo que te queda por vigilar…» es tan propia como el «enchúfate»
  de proxy.
- Las etiquetas de emoción no se repiten en segmentos seguidos, y no hay anglicismos.

**Recuento:** BLOQUEA 0 · MEDIA 8 (G-1, G-2, G-5, G-6, G-8, G-13, G-14, G-15) · BAJA 12 (G-3, G-4, G-7, G-9, G-10,
G-11, G-12, G-16, G-17, G-18, G-19, G-20).
