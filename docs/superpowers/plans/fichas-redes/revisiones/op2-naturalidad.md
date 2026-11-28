# Revisión de naturalidad · bloque op2 (R06–R10)

Revisor de naturalidad, solo lectura, 2026-11-28. Vídeos: `campus-arcedo` (R06), `ipsec-arcedo` (R07),
`remoto-arcedo` (R08), `sdwan-arcedo` (R09) y `mpls-sara-arcedo` (R10), leídos juntos y comparados con los cinco de op1
(`trama`, `subredes`, `vlan`, `rutas`, `wan-wifi`). Reglas: «Narración hablada»
(`docs/superpowers/plans/2026-09-25-lesson-videos.md:49-121`) y lo que R03 ya corrigió en vlan-arcedo
(`fichas-redes/R03-op1m3.md`, «Revisiones aplicadas»).

Cómo leer las citas: `campus:75` = `video/campus-arcedo/narration.json`, línea 75, que es donde empieza el segmento.
Las palabras las he contado con un script (etiquetas `<…>` y cues `{…}` fuera). Cada propuesta lleva su **Δ** de
palabras. Ninguna frase propuesta pasa de 22 palabras ni lleva «:» o «;». Las propuestas no cambian ningún dato: donde
toco una frase con contenido técnico lo marco «(a exactitud)», para que el otro revisor lo confirme.

No hay ningún hallazgo **BLOQUEA**: todo lo que encontré es de estilo, y los cinco guiones suenan, en general, a
persona hablando.

---

## A. Repeticiones dentro del bloque (y con op1)

Esto es lo que más pesa, porque Lidia grabará los cinco seguidos y alguien que vea el bloque entero oirá las mismas
fórmulas muchas veces.

**A1 · MEDIA · Entradas de pregunta.** «A ver qué harías» abre la pregunta 1 de campus (`campus:75`) y la de remoto
(`remoto:70`), palabra por palabra. Además, la fórmula «una de…» sale cuatro veces en el bloque: «Una de averías»
(`ipsec:238`), «Una de cuentas, sin calculadora» (`ipsec:414`), «una de papeles» (`mpls-sara:80`) y «una de
etiquetas» (`mpls-sara:250`), y trama-arcedo ya tenía «una de TCP». Arreglo: se queda «A ver qué harías» en remoto,
donde encaja («¿qué propone…?»), y como mucho una «una de…» por vídeo. Textos en R06-1, R07-6 y R10-1.

**A2 · MEDIA · Frases de trampa.** El bloque tiene 19 preguntas (3 + 5 + 3 + 3 + 5) y, por tanto, 19 segmentos de
trampa. En 17 se nombra la opción tentadora y se valora con un verbo: «suena…» cinco veces (`campus:179`, `ipsec:184`, `remoto:101`, `sdwan:247`,
`mpls-sara:111`), «parece…» cuatro (`campus:106`, `campus:264`, `ipsec:269`, `mpls-sara:457`), «tienta» tres
(`ipsec:99`, `remoto:186`, `mpls-sara:372`), «despista» tres (`ipsec:354`, `remoto:265`, `sdwan:89`), y además
«confunde» y «engaña». R03 limitó «tienta» a una vez justo por esto. El mejor modelo del bloque es sdwan s05-03
(`sdwan:168`): dice lo que es de verdad la opción falsa («Ir por el túnel hasta la central… es lo de la red clásica»),
sin decir que tienta. Arreglo: como mucho un «suena», un «parece» y un «tienta» por vídeo, y seis trampas reescritas
con esa otra forma (R06-6, R07-4, R07-5, R08-7, R09-4, R10-2). Resultado: «suena» pasa de 5 a 2, «parece» de 4 a 2,
«despista» de 3 a 2.

**A3 · MEDIA · Resúmenes y despedidas.**
- *Entrada del resumen.* mpls-sara dice «Cinco ideas para llevarte. Una, … Dos, … Tres, … Cuatro, … Y cinco»
  (`mpls-sara:463-481`), que es la fórmula de op1 tal cual («Te llevas tres ideas. Una,…» en trama y subredes;
  «Quédate con tres cosas. Una,…» en vlan). ipsec abre con «En corto, lo que te llevas» (`ipsec:457`), otra vez «te
  llevas». Además, cinco puntos numerados de viva voz son una lista de más de tres (regla 8): los números ya están en
  pantalla. Textos en R07-7 y R10-7.
- *Consejo final.* «Ante una SD-WAN, separa primero…» (`sdwan:271`) y «Cuando dudes en una de estas, piensa primero
  si…» (`mpls-sara:487`) repiten el molde de op1: «Cuando veas una dirección, pregúntate primero…» (trama), «Ante
  una pregunta de rutas, mira…» (rutas), «Cuando te den a elegir, mira primero…» (wan-wifi). R03 ya quitó un
  «pregúntate primero» por eso. campus («la que falla en pequeño») e ipsec («mira el tamaño antes que las claves»)
  tienen remates propios y se quedan. Textos en R09-6 y R10-8.
- *Despedida.* «esperándote» (`campus:288`), «te esperan» (`remoto:289`) y «que te esperan» (`mpls-sara:487`), y
  «a por…» en remoto y en mpls-sara. La de mpls-sara junta las otras dos. Tres empiezan con «Y ahora» (campus, ipsec,
  mpls-sara). Arreglo en R10-8 (y, opcional, R06-9).

**A4 · BAJA · Ganchos y promesas.** «Vamos a ver…» en campus y en ipsec (`campus:27`, `ipsec:32`). «Quién hace qué»
en campus y en mpls-sara (`campus:27`, `mpls-sara:32`). «Cuánto cabe hacia arriba» (campus) y «cuánto cabe por él»
(ipsec). «Hoy toca…» en remoto (`remoto:28`), igual que wan-wifi («Hoy toca elegir red…»). Arreglos: se quedan las
de campus; cambian ipsec (R07-1), remoto (R08-1) y mpls-sara (R10-1). Los chips del gancho cambian con la voz.

**A5 · BAJA · Otras muletillas que se repiten.**
- «Empecemos por…» abre el primer capítulo de ipsec, remoto y sdwan (`ipsec:38`, `remoto:34`, `sdwan:34`).
  Cambian ipsec (R07-2) y remoto (R08-2).
- «Piensa en…» presenta tres imágenes (`ipsec:56`, `remoto:40`, `sdwan:52`) e «Imagina…» sale cinco veces
  (`campus:33`, `remoto:125`, `sdwan:28`, `mpls-sara:123`, `mpls-sara:329`). Cambian remoto s02-02 (R08-2) y sdwan
  s02-04 (R09-1).
- Capítulos que abren con «Ya…»: «Ya hay acuerdo» (`ipsec:111`), «Ya dentro» (`remoto:113`), «Ya hay dos caminos»
  (`sdwan:101`). El telegráfico es el de remoto (R08-3).
- El aviso «lo pone cada fabricante» sale cinco veces en voz en el bloque (`campus:227`, `ipsec:299`, `ipsec:408`,
  `sdwan:125`, y la marca en `remoto:216`). Los rótulos ya lo dicen; en voz basta una vez por vídeo (R06-3, R07-3,
  R08-5).
- «Ojo» dos veces en remoto (`remoto:58`, `remoto:228`); la segunda desaparece con R08-6.

**A6 · BAJA · Imágenes entre vídeos.** Lo que funciona, en «No tocar». Dos cruces:
- *Trenes seguidos.* sdwan (mensajeros con tren y autobús) y mpls-sara (terminal de mercancías por tren) van
  seguidos en el curso. No chocan, porque en los dos el tren es «la red del operador, que es de otro», pero son dos
  mundos ferroviarios distintos (saca con mensajero, contenedor con andén). R09 ya pregunta por su imagen (pregunta
  abierta 2); mi opinión es que se pueden quedar las dos. Lo que sí hay que arreglar es un desajuste dentro de sdwan
  (R09-2).
- *Etiquetas y pegatinas.* «Pegatina» era la etiqueta 802.1Q en vlan-arcedo, y en mpls-sara «etiqueta» es la de
  MPLS. Por eso, en R10-3 propongo los Route Targets como **colores** (como ya los dibuja el storyboard), no como
  pegatinas ni etiquetas.

---

## B. Por vídeo

### R06 · campus-arcedo (cápsula, 724 palabras, 332 s estimados)

**R06-1 · MEDIA · s03-01 (`campus:75`).** «A ver qué harías» repite remoto (A1), y aquí no pega: no se pregunta qué
harías, sino qué pasa. También mezcla tiempos («subiera… se avería»).
Propuesta: «{q1}Primera prueba. Supón que una planta de la sede sube solo a la primera distribución, y las demás, a
las dos. La primera se avería, y la otra sigue bien. ¿Qué les pasa a los equipos de esa planta?» **Δ −2.**

**R06-2 · MEDIA · s02-05 y s04-04 (`campus:63`, `campus:136`).** La voz dice «bloques de distribución» y «lo que
pasa en un bloque se queda en el bloque» sin haber explicado nunca qué es un bloque. La ciudad ya tiene la palabra:
«barrio». Además, «la guía de Cisco» en voz es la pregunta abierta 1 de R06. Mi recomendación: fuera la marca, que se
quede en el rótulo.
- s02-05: «{name}Es un núcleo colapsado. {three}Un fabricante recomienda núcleo propio a partir de tres barrios, o
  sea, tres bloques de distribución. Y la sede tiene uno.» **Δ +2** (a exactitud: «núcleo propio» por «núcleo
  dedicado»).
- s04-04, última frase: «{contain}Lo que pasa en un barrio se queda en el barrio.» **Δ 0.**

**R06-3 · BAJA · s06-06 (`campus:227`).** Dice «guía de Cisco» y «ejemplos de un fabricante» en la misma frase.
Propuesta: «{vendor}Según la guía de un fabricante, se han puesto hasta veinte a uno entre acceso y distribución. Más
arriba, hasta cuatro a uno. Son ejemplos, no una norma.» **Δ −2.** Si hay que recortar, el corte que R06 tiene
previsto sigue valiendo.

**R06-4 · BAJA · s06-01 (`campus:191`).** «Última cuenta» suena a que ya hubo otras, y es la primera.
Propuesta: «{lanes}Ahora, cuentas. Un conmutador de acceso…» (el resto igual). **Δ 0.**

**R06-5 · BAJA · s06-04 (`campus:215`).** «cuarenta y ocho puertos de un gigabit, cuarenta y ocho. Dos subidas de
diez, veinte.» suena a telegrama.
Propuesta: «{calc}Por ejemplo, cuarenta y ocho puertos de un gigabit suman cuarenta y ocho. Dos subidas de diez,
veinte. Sale dos coma cuatro a uno.» **Δ +1.**

**R06-6 · BAJA · s07-03 (`campus:264`).** Es el segundo «parece» del vídeo (A2).
Propuesta: «{trap-3}Con tres, sale tres coma dos mientras no falle nada. Pero se cae una y te vas a cuatro coma ocho.
{rule-c}La cuenta, también con el enlace que falla.» **Δ 0.**

**R06-7 · BAJA · s05-01 (`campus:148`).** «de ambos» es de escrito. → «Para tener los puestos de los dos en la misma
VLAN…». **Δ +1.**

**R06-8 · BAJA · s06-03 (`campus:203`).** «La capacidad de bajada» se puede oír como «velocidad de descarga».
Propuesta: «{ratio}Esa apuesta consciente es la sobresuscripción, la capacidad hacia los puestos entre la de subida.»
**Δ +1.** La tarjeta («bajada entre subida») se queda como está, porque es el término de la lección.

**R06-9 · BAJA (opcional) · s08-03 (`campus:288`).** Para que no haya tres «Y ahora» en el bloque: «{next}A
practicar. {endcard}La lección tiene sus propias preguntas esperándote.» **Δ −2.**

**Balance R06:** +1 palabra con R06-1 a R06-8; −1 si se aplica también R06-9 (recomendado, para no alargar).

### R07 · ipsec-arcedo (principal, 1273 palabras, 573 s estimados; margen hasta 600)

**R07-1 · BAJA · s01-02 (`ipsec:32`).** «cuánto cabe por él» repite campus (A4). El remate final ya habla de «lo
grande no pasa»: si la promesa lo anuncia, gancho y cierre se contestan.
Propuesta: «{promise}Vamos a ver cómo se protege, cómo cruza un NAT y por qué lo grande a veces no pasa.» **Δ +4.**
El tercer chip cambia igual.

**R07-2 · BAJA · s02-01 (`ipsec:38`).** «Empecemos por el principio» es relleno, y además repite la entrada de
remoto y sdwan (A5). Propuesta: «{deal}Antes de proteger nada, los dos encaminadores se ponen de acuerdo…» (sin la
primera frase). **Δ −4.**

**R07-3 · MEDIA · s06-02 (`ipsec:202`).** El vídeo dice «Diffie-Hellman» siete veces y nunca explica con palabras
llanas qué es. Va contra la regla 3: primero la idea y luego el nombre. Es el concepto en el que se apoya la pregunta 4.
Propuesta: «{init}Empiezan con dos mensajes en claro. Se proponen algoritmos. Y cada uno pone su mitad de un cálculo
que deja a los dos con el mismo secreto, sin enviarlo nunca. Ese cálculo es un Diffie-Hellman. {ikesa}De ahí sale su
propio canal seguro, la SA de IKE.» **Δ +17** (a exactitud). Se paga con R07-2, R07-4, R07-5, R07-7 y con quitar
la segunda frase de s10-08 (`ipsec:408`), «El valor concreto y la orden, los pone cada fabricante» (**Δ −10**), que es
la segunda vez que el vídeo lo dice (s08-04) y que ya está en el rótulo «valor y orden · de cada fabricante». Al
quitarla, el cue `vendor2` sale del texto y de los `requiredCues` de la escena.

**R07-4 · BAJA · s05-03 (`ipsec:184`).** «Decir que ninguna suena redondo» es una frase enrevesada y un «suena» más
(A2). Propuesta: «{trap-2}¿Ninguna? Imposible, el sobre de fuera tiene que llevar dirección, o no llegaría. {rule-b}En
modo túnel, por fuera solo se ven los dos extremos.» **Δ −4.**

**R07-5 · BAJA · s07-03 (`ipsec:269`).** Hay otro «parece». Propuesta: «{trap-3}Empezar de cero toca cuando falla la
identidad, y esa salió bien. {rule-c}Si solo falla la SA hija, el canal de IKE sigue en pie.» **Δ −1.**

**R07-6 · BAJA · s11-01 (`ipsec:414`).** «Una de cuentas, sin calculadora» promete una cuenta, y la pregunta no pide
ninguna: pregunta qué parte cambia. Además es la segunda «una de…» del vídeo (A1).
Propuesta: «{q5}La última va de ese margen. Con el mismo algoritmo…» (el resto igual). **Δ +1.**

**R07-7 · BAJA · s12-01 (`ipsec:457`).** «En corto, lo que te llevas» repite op1 (A3). → «{recap}Repaso rápido.»
**Δ −4.**

**R07-8 · BAJA · s08-04 (`ipsec:299`).** «Cada extremo aplica su propia vida» suena raro. → «Cada extremo pone su
propia caducidad, sin negociarla, y reclava el que la tenga más corta.» **Δ 0.** Esta corrección vale también si se
quita la segunda frase, como R07 tiene previsto.

**R07-9 · BAJA · siglas que suenan casi igual.** SA («ese a»), SPI («ese pe i») y ESP («e ese pe») se dicen seguidas
en s02–s04, con el mismo arranque de eses. Para el oído, conviene que la voz diga SPI solo donde se presenta (s02-05).
En s03-01 (`ipsec:68`): «…cada paquete que va hacia la sede lleva el número de su SA en la cabecera.» **Δ +3**
(a exactitud). Lo dejo como opcional, para cuando Lidia conteste a la pregunta abierta 1 de R07 (pronunciación).

**R07-10 · BAJA (sin cambio obligado) · s10-03, el gálibo (`ipsec:378`).** El capítulo ya trae la imagen de los
sobres («cada sobre que añadimos ocupa sitio», s10-01), y además entra el camión. Encaja, porque la carga envuelta
son los sobres, y R07 lo eligió a propósito («un tique, dos sobres y un gálibo»). Solo lo apunto por si hace falta
recortar: es la frase de imagen que menos se echaría de menos (21 palabras).

**Balance R07:** −1 palabra con todo aplicado (R07-9 aparte), y Diffie-Hellman queda explicado.

### R08 · remoto-arcedo (cápsula, 733 palabras, 335 s estimados: lo más justo del bloque)

**R08-1 · MEDIA · s01-02 (`remoto:28`).** «Hoy toca el acceso remoto, más allá del segundo factor, que está en la
lección» suena a nota del guionista («que está en la lección»), y «Hoy toca» repite wan-wifi (A4).
Propuesta: «{title}Hablemos de acceso remoto, más allá del segundo factor. {promise}Qué tráfico va por el túnel,
quién decide cada acceso y por dónde se entra a administrar.» **Δ −6.**

**R08-2 · BAJA · s02-01 y s02-02 (`remoto:34`, `remoto:40`).** Aquí se repiten «Empecemos por» y «Piensa en» (A5).
- s02-01: «{laptop}Primero, un portátil en teletrabajo, con la VPN levantada. ¿Qué tráfico mete en el túnel?» **Δ −1.**
- s02-02: «{doors}Es como un despacho con dos puertas. Una da al pasillo…» (el resto igual). **Δ 0.**

**R08-3 · MEDIA · s04-01 (`remoto:113`).** «Ya dentro.» es una acotación, no una frase (regla 1). Además, «puerta»
tiene tres sentidos en este vídeo: la salida a la calle del despacho (s02–s03), el lector de cada puerta, que es el
punto de aplicación (s04–s05, s08), y la entrada única del bastión (s07). Conviene reservar «puerta» para las dos
primeras y usar «entrada» para la VPN y el bastión, que es la palabra de su tarjeta.
- s04-01: «{inside}Y una vez dentro, ¿qué? La VPN te comprueba en la entrada y luego deja el equipo en la red.»
  **Δ +4** (a exactitud). R08 dice que la escena rotula esta frase como lectura propia de la lección, con
  «puerta»: si cambia la voz, cambian también ese rótulo y el `goal` de `s04-cero`.
- s07-02 (`remoto:259`): «…Una sola entrada, y esa sí, bien vigilada.» **Δ 0.**
- s07-03 (`remoto:265`): «…pero abiertos en cada servidor siguen siendo treinta entradas.» **Δ 0.**

**R08-4 · MEDIA · s04-02 y s04-04 (`remoto:119`, `remoto:131`).** Aquí se juntan cuatro nombres de componentes en
dos segmentos, y uno de ellos es una frase administrativa («la zona donde se da todo por fiable tiene que ser lo más
pequeña posible»).
- s04-02: «{zone}La confianza cero le da la vuelta. Estar dentro no te hace de fiar, y la zona donde todo se da por
  bueno tiene que ser mínima.» **Δ −1.**
- s04-04: «{pdp}La central es el punto de decisión, y tiene dos mitades. El motor de políticas decide y lo apunta.
  {pa}El administrador de políticas lo ejecuta y prepara las credenciales de la sesión.» **Δ +3.** Las «dos
  mitades» preparan la respuesta de s05-02 («la otra mitad de la central»).
- Nota para exactitud (no es de estilo): la pregunta 2 pregunta por «la pieza que prepara las credenciales», y la voz
  lo acaba de decir 40 s antes con esas mismas palabras. Se acierta por eco, no porque se entienda. Si el revisor de
  exactitud lo ve igual, que decida él si cambia la pregunta.

**R08-5 · BAJA · s06-04 (`remoto:216`).** «Microsoft» en voz es la pregunta abierta 4 de R08, y «Se publica ella»
es jerga. Recomiendo que la marca vaya solo en pantalla:
«{gateway}La pasarela de escritorio remoto va así. Lo que se abre hacia fuera es ella, no el puerto de cada equipo.»
**Δ +3** (a exactitud).

**R08-6 · MEDIA · s06-06 (`remoto:228`).** «Ojo, la lección lo trata solo como idea de diseño. Y el Consorcio no
tiene ninguno fijado» es una nota de canon leída en voz alta («la lección lo trata», «fijado»), y es el segundo «Ojo».
Propuesta: «{design}Es una idea de diseño, {vlan99}y en el Consorcio no sabemos de ninguno.» **Δ −4.** Dice lo
mismo que el registro (que no consta ninguno) sin afirmar que no exista (a exactitud).

**R08-7 · BAJA · s03-03 (`remoto:101`).** Hay otro «suena» (A2). → «{trap-1}Mantener el túnel al cambiar de red es
otra cosa, y no cierra nada. {rule-a}…» **Δ +1.**

**R08-8 · BAJA · s08-01 (`remoto:277`).** «di qué guía habla» se entiende mal. → «{rule-1}Primera, con el túnel,
mira qué guía habla y no dejes otra salida abierta.» **Δ 0.**

**R08-9 · BAJA (opcional) · s02-05 (`remoto:58`).** «La de VPN lo desaconseja»: el «lo» queda lejos de «túnel
dividido», porque lo último que se oyó fue la puerta de la calle. Y «pide plantearse quitarlo» es prosa de informe.
Solo si hay hueco: «La de VPN desaconseja con fuerza el túnel dividido. La de teletrabajo pide pensarse si quitarlo
en redes de las que no te fías, como una wifi pública.» **Δ +7** (a exactitud: «pensarse si quitarlo» por
«plantearse quitarlo», la postura de la guía).

**Balance R08:** −1 palabra con R08-1 a R08-8 (R08-9 aparte). No sube de los 335 s.

### R09 · sdwan-arcedo (cápsula, 729 palabras, 332 s estimados)

**R09-1 · BAJA · pregunta para Lidia: «edge» en voz (`sdwan:40` y diez veces más: s02-02, s03-01, s03-02, s03-03,
s04-01, s06-02, s06-04, s07-01, s07-02, s08-01).** «Edge» es el término de la lección y de las tarjetas, así que el
brief lo permite. Pero dicho once veces en frases en español («los edges», «al edge») suena a jerga, y no tiene
pronunciación en el léxico. Va junto a la pregunta abierta 1 de R09: **no lo apliques sin su respuesta.** Si prefiere
«borde» (la voz ya lo traduce en s02-02, «o sea, el del borde»), se nombra una vez y después se dice «el borde»;
en pantalla sigue «Edge».
- s02-02: «{edge}Ahora pon en cada sede un equipo nuevo, el equipo de borde, que la norma llama edge. {tunnels}Los
  bordes montan túneles entre ellos, y por las dos líneas a la vez.» **Δ +2** (a exactitud: «la norma llama»).
- En el resto, «el edge» pasa a «el borde» y «los edges» a «los bordes» (Δ 0). En s07-01, «le llega un edge
  nuevo» pasa a «le llega un equipo de borde nuevo» (**Δ +2**).
Si Lidia prefiere «edge», que lo diga una vez por escena como mucho.

**R09-1b · BAJA · s02-04 (`sdwan:52`).** «Piensa en una empresa de mensajeros» → «Funciona como una empresa de
mensajeros» (A5). **Δ 0.**

**R09-2 · MEDIA · el revisor del tren (`sdwan:52`, `sdwan:83`).** La pregunta 1 va del proveedor de **Internet**, y
la revelación dice «Como el revisor…». Pero en s02-04 el revisor es «del tren», y en s04-04 el tren es el transporte
puntual, lo que se lee como el MPLS, y el autobús como Internet. El storyboard no lo dice así, pero es como lo va a
entender quien lo vea: el revisor que se nombra no es el del proveedor de la pregunta. Arreglo:
- s02-04, segunda frase: «{bag}Y el revisor, sea del tren o del autobús, solo ve a un mensajero con una saca
  cerrada.» **Δ +4.** El `goal` de `s02-capas` y la revelación de `s03-p1` dibujan al revisor en los dos.

**R09-3 · MEDIA · s06-05 (`sdwan:204`).** «Y cuidado con los nombres. El orquestador no lo define ninguna fuente de la
lección. Y SSE, tampoco.» es una nota al pie leída en voz alta («ninguna fuente de la lección»), y SSE es una sigla
que no se ha explicado ni se vuelve a oír. Además, la tarjeta «Controlador y ZTP: los define la RFC 10090» cae justo
en el segmento que habla de lo que *no* se define. Arreglo: quitar el segmento entero (**Δ −18**). La tabla «quién
define qué» se queda en pantalla, como R09 ya prevé para su segundo recorte. La tarjeta pasa a s06-04 con `"at":
"ztp2"`, y los cues `names` y `sase` salen de los `requiredCues`.

**R09-4 · BAJA · s03-03 (`sdwan:89`).** «Lo que despista es que…» → «{trap-1}Y sí, el edge reconoce cada
aplicación, pero antes de meterla en el túnel. {rule-a}…» **Δ −4.** (Si se aplica R09-1, «el borde».)

**R09-5 · BAJA · s06-02 (`sdwan:186`).** «una RFC muy reciente» envejece mal (en un año ya no lo será). → «Lo exige
la RFC que define el controlador.» **Δ −5.**

**R09-6 · BAJA · s08-03 (`sdwan:271`).** «Ante una SD-WAN, separa primero…» es el molde de op1 (A3). El vídeo ya
tiene su propio remate en s03-03 («la de encima es tuya»), y repetirlo es la regla 4.
Propuesta: «{phrase}O sea, las líneas son de otros, pero la red de encima es tuya. {next}Y para seguir, {endcard}las
preguntas de la lección.» **Δ +2.**

**R09-7 · BAJA · s05-01 (`sdwan:137`).** «Ahora, fuera del Consorcio» casi repite wan-wifi («Otra, y esta vez fuera
del Consorcio»). → «{q2}Vamos a otra organización. Una oficina con SD-WAN…» **Δ 0.**

**Balance R09:** −21 palabras sin R09-1, −17 con R09-1. Deja unos 6–8 s de holgura.

### R10 · mpls-sara-arcedo (principal, 1311 palabras, 590 s estimados; tope 600)

**R10-1 · BAJA · s01-02 y s03-01 (`mpls-sara:32`, `mpls-sara:80`).** «Quién hace qué» repite campus, y «una de
papeles» es una de las cuatro «una de…» del bloque (A1, A4).
- s01-02: «{promise}Qué papel tiene cada equipo, cómo no se mezclan los clientes y qué es la Red SARA.» **Δ 0**
  (el chip cambia igual).
- s03-01: «{q1}Empezamos por los papeles. En una oficina…» **Δ −1.** La «una de etiquetas» de s07-01 se queda,
  porque así solo hay una por vídeo.

**R10-2 · BAJA · s03-03 (`mpls-sara:111`).** «Que esté en la oficina suena razonable, pero no basta.» → «{trap-1}Estar
en la oficina no basta. {rule-a}La norma lo dice claro…» **Δ −4.**

**R10-3 · MEDIA · s04-07 (`mpls-sara:165`).** Es el segmento más denso del vídeo: «Route Targets de exportación» y
«Route Targets de importación» en dos frases seguidas, y es el único concepto sin imagen. La voz ya ha llamado al
Route Target «otra marca» (s04-06), y el `goal` de `s04-vrf` lo dibuja como «una marca de color en cada ruta». La voz
puede seguir con «marca». No uso «color», porque en esa misma escena los colores distinguen también a los clientes
(VRF y RD de cada uno). Tampoco «pegatina», que era la etiqueta 802.1Q de vlan, ni «etiqueta», que aquí es la de MPLS.
Propuesta: «{export}Cada VRF pone sus marcas en lo que anuncia, los Route Targets de exportación. {import}Y solo
recoge las rutas que traigan alguna de sus marcas de importación.» **Δ 0** (a exactitud).

**R10-4 · MEDIA · PE1 y PE2 en voz (`mpls-sara:214`, `:220`, `:226`).** Son nombres de equipo (regla 5), y R10 tiene
que preguntar cómo se dicen («pe e uno»). La voz ya tiene las palabras: «el PE de entrada» y «el PE de salida».
- s06-01: «{trip}Sigamos al paquete por dentro. El PE de entrada ya lo ha buscado en la VRF del Consorcio, {two}y
  ahora le pone dos etiquetas, una encima de otra.» **Δ +3.**
- s06-02: «{inner}La de dentro la eligió el PE de salida cuando anunció la ruta. …» **Δ −1.**
- s06-03: «{outer}La de fuera lleva el paquete por la red del operador hasta el PE de salida. …» **Δ +3.**
PE1 y PE2 siguen en pantalla.

**R10-5 · BAJA · s06-06 (`mpls-sara:244`).** «El último P antes del PE de salida quita la etiqueta de fuera antes de
entregar el paquete»: dos «antes» en una frase. → «{php}Hay además un atajo. El último P del camino quita la etiqueta
de fuera y le entrega el paquete al PE de salida.» **Δ +1.**

**R10-6 · MEDIA · s07-03 (`mpls-sara:281`).** «La que lleva dos etiquetas es la que más engaña»: en la pregunta hay
**dos** opciones con dos etiquetas (480 sobre 35 y 210 sobre 35), así que no se sabe de cuál habla.
Propuesta: «{trap-3}Quedarte con las dos que dejó el primer P engaña, porque así llegarían sin el atajo. {rule-c}La
de fuera es del camino, y la de dentro, del destino.» **Δ 0.**

**R10-7 · MEDIA · resumen s12-01 a s12-04 (`mpls-sara:463-481`).** Aquí está la fórmula de op1 y una lista de cinco
contada en voz (A3). Se quitan los ordinales, que ya salen en pantalla con los cues `rule-1…5`:
- s12-01: «{recap}Vamos atando cabos. {rule-1}El CE es del cliente, el PE y el P, del operador, y el P no sabe de
  VPN.» **Δ −2.**
- s12-02: «{rule-2}La VRF separa a los clientes, el RD hace únicas sus rutas y el Route Target decide adónde van.»
  **Δ −1.**
- s12-03: «{rule-3}La etiqueta de dentro dice la VRF, y la de fuera, el camino.» **Δ −1.**
- s12-04: «{rule-4}Extender la capa dos junta también las difusiones. {rule-5}Y a la Red SARA, una entidad local
  entra por su comunidad autónoma.» **Δ −2.**
- Para el oído: «el PE y el P» se oye «pe e y pe». Si Lidia lo nota al leerlo, en s12-01 se puede decir «y el P, el
  del interior, no sabe de VPN» (Δ +3).

**R10-8 · MEDIA · s12-05 (`mpls-sara:487`).** «Cuando dudes…, piensa primero si…» repite el molde de op1, y la
despedida junta «a por» y «te esperan» (A3). La idea es buena (la trampa de la pregunta 2 es justo un RD en un
paquete), así que se queda con otra forma:
«{phrase}Muchas trampas de este tema se deshacen separando rutas de paquetes. {next}Te quedan {endcard}las preguntas
de la lección.» **Δ −9.**

**R10-9 · BAJA · s10-02 (`mpls-sara:390`).** «Lo dice el artículo trece… Dice que usarán…» repite «dice».
Propuesta: «{art13}Está en el artículo trece del Real Decreto cuatro de dos mil diez. Usarán preferentemente la red
de comunicaciones de las administraciones. {sara}Y esa red la presta la Red SARA.» **Δ −3.** El texto legal no cambia.

**R10-10 · BAJA · s08-07 (`mpls-sara:335`).** «pregúntate si de verdad hace falta»: R03 quitó «pregúntate» del
bloque anterior. → «{need}Así que antes, mira si de verdad hace falta.» **Δ 0.**

**Balance R10:** −17 palabras con todo aplicado (unos 6 s). Hay hueco para recuperar la frase de la malla completa
que R10 quitó para caber (pregunta abierta 3), si Lidia la quiere.

---

## C. Balance de duración

| Vídeo | Estimación | Δ palabras (todo aplicado) | Efecto aprox. (2,7 pal/s) |
|---|---|---|---|
| campus | 332,4 s | −1 (con R06-9; +1 sin él) | igual |
| ipsec | 573,5 s | −1 (con R07-3 dentro, sin R07-9) | igual |
| remoto | 335,0 s | −1 (sin R08-9, que suma +7) | igual |
| sdwan | 332,4 s | −21 (−17 con R09-1) | −6 a −8 s |
| mpls-sara | 590,1 s | −17 | −6 s |

Con las opcionales señaladas (R06-9 sí; R07-9 y R08-9 solo si hay hueco), ningún vídeo se alarga. Las propuestas que
alargan (R06-2, R07-3, R08-3, R08-4, R08-5, R09-1, R09-2, R10-4) se pagan dentro del mismo vídeo con los recortes del
mismo apartado.

---

## D. Lo que está bien y no hay que tocar

- **Los ganchos.** Los cinco plantean un problema concreto en 25 palabras o menos («Con una contraseña buena, pero
  robada», «La de Internet está pagada y casi siempre parada»). Los chips de los cinco `s01-hook` coinciden con la
  voz (comprobado en los storyboards): si la voz cambia por A4, cambia el chip.
- **Los remates propios.** «Una buena red no es la que nunca falla, sino la que falla en pequeño» (campus), «Si un
  túnel levanta pero lo grande no pasa, mira el tamaño antes que las claves» (ipsec) y «Con una contraseña robada,
  la pregunta es hasta dónde llega» (remoto, que vuelve al gancho).
- **Las imágenes que vuelven.** La ciudad en los tres capítulos de campus. El guardarropa, que da la respuesta de la
  pregunta 1 («el tique lo da el guardarropa»). Los sobres de ipsec que acaban en la caja de mensajería del NAT.
  El jefe de reparto con su línea protegida, que contesta la pregunta 3 de sdwan. La terminal de tren con un andén
  por cliente, que vuelve en la hoja de ruta de las etiquetas. Y la **planta diáfana** de mpls-sara s08-06, que es la
  misma imagen que vlan-arcedo usó para el dominio de difusión: es el mismo concepto y la misma imagen (regla 6).
- **Idea antes del nombre**, bien hecho: «el trozo que sufre cuando algo se rompe se llama dominio de fallo»
  (campus s04-02), «Eso es el secreto perfecto hacia delante» (ipsec s08-05), «Eso es la postura del equipo» (remoto
  s04-06) y «Se llama subyacente» (sdwan s02-01).
- **Ningún identificador leído**, salvo PE1/PE2 (R10-4): direcciones, puertos de la pasarela, números de RFC y nombres
  de mensajes de IKE van en pantalla. Los números que se dicen son cuentas que se entienden de oído.
- **sdwan s05-03** como modelo de trampa (A2). **ipsec s10-07** («El saludo pasa, porque es pequeño, y la descarga se
  queda parada»), que hace visible un fallo abstracto.
- **Las preguntas habladas** de los cinco guiones cuentan el caso entero en frases de menos de 22 palabras. Los avisos
  de «segmento de más de 26 palabras» que dan las fichas están bien explicados y no hay que tocarlos.
