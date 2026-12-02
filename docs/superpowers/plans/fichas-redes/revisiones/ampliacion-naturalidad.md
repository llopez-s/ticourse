# Ampliación (2026-12-02) · revisión de naturalidad

Siete guiones: `campus`, `remoto`, `gestion`, `dns-ad`, `proxy`, `medidas` y `ldap` (`*-arcedo`), comparados con `origin/main` y
con el resto de los `*-arcedo`. Solo se ha mirado lo nuevo y sus costuras: voz, imágenes, entradas, trampas y cierres. No se ha
revisado la exactitud ni el quiz. Las palabras se han contado con un script; los segundos salen de 2,7 palabras/s, no de
`build-timeline`, que hay que volver a pasar al aplicar.

**Recuento: BLOQUEA 0 · MEDIA 19 · BAJA 14.**

| Vídeo | MEDIA | BAJA |
|---|---|---|
| `campus` | 4 | 1 |
| `remoto` | 2 | 2 |
| `gestion` | 4 | 2 |
| `dns-ad` | 3 | 2 |
| `proxy` | 1 | 3 |
| `medidas` | 3 | 2 |
| `ldap` | 2 | 2 |

Lo nuevo suena a la misma persona que lo de antes. Las imágenes nuevas son cotidianas, casi todas vuelven en la respuesta o en la
trampa, y los cierres aguantan los temas añadidos. Lo que falla se repite: ordinales y «y luego» que se han quedado lejos de su
pareja al meter escenas en medio, y alguna frase que lee una norma o una tabla (puertos, refuerzos, transportes). Las propuestas
conservan los cues y las emociones de cada segmento.

## Si ya has aplicado una versión anterior de este informe

Mientras se cerraba el informe, parte de la primera versión ya estaba aplicada en `campus`, `remoto`, `gestion` y `dns-ad`. «Dice»
es siempre el texto revisado, no el de ahora. Las variantes ya puestas valen («Toca separar dos redes», «qué clase de programa lo
manda», el otro nombre de la confianza cero), y las propuestas de abajo las recogen. Solo cambian dos, porque la primera versión
repetía una fórmula que ya existe:

- `campus` s11-01. «Nos vamos a otra red, con cámaras» repite s08-01 («así que nos vamos a otra red»). Pon el texto de campus 3.
- `remoto` s13-01. «Repasemos de fuera hacia dentro» se junta con «Repasamos…» de `sdwan`, `dhcp` y `salud` y con «De fuera hacia
  dentro» de `dominio`. Pon el texto de remoto 4.

En `medidas` 2 también ha cambiado la propuesta: «Volvamos a la tabla» caía justo después de «Volvemos a las nóminas» (s09-01).

## Entre los siete, y con los demás `*-arcedo`

- **Imágenes.** Un solo choque que haya que arreglar, el restaurante de `campus` con el de `capa7` (campus 1). Se parecen sin
  molestar la tarjeta que no lo abre todo (`remoto`, ya estaba) y la recepción de `firma` o el portero de `mfa`; la receta de
  `medidas` y los fogones de `capa7`; y las notas de `gestion` y el correo certificado de `trama`. No hay que tocarlas.
- **Entradas de pregunta.** «La última…» abre la quinta en cuatro de los siete, y «Te toca…» sale en tres. «La última»
  la usan también `subredes`, `dns` e `ipsec`. Con campus 3 y dns-ad 5 se quitan las dos nuevas. «En otra red» y «en otra
  organización» salen mucho, pero avisan de que no es el Consorcio.
- **Mecánica de pregunta.** `remoto` p1 (dónde se lee la página) y `dns-ad` p5 (en qué tramo se leen las consultas) piden lo
  mismo, ver dónde acaba el cifrado, y las dos llevan un «En ninguna» o «En ninguno» de trampa. Son de bloques distintos y cada
  una sirve a su lección, así que se quedan.
- **Cierres.** Ninguno de los siete repite las fórmulas de op1 («Te llevas tres ideas», «Quédate con tres cosas», «Ahora te toca a ti»).
  Las frases finales no se han tocado y siguen resumiendo el vídeo entero.
- **Trampas.** Las nuevas son todas distintas, y ninguna usa «tienta», «engaña» ni «suena a», que abundan en los otros vídeos.
- **«El de la pantalla».** La voz esquiva un nombre en `remoto` s09-07 (ZTNA), `gestion` s10-06 (SCTP) y `proxy` s06-04
  (absolute-form). En `proxy` queda bien. En los otros dos, pregunta a Lidia cómo los pronuncia y, si lo tiene claro, que los diga.

## `campus-arcedo`

**1 · MEDIA · s10-03, s10-04, s11-02.** La carta del restaurante ya es de `capa7-arcedo`.

El vídeo de capa 7, ya publicado, gira entero en torno a un restaurante (s02-02, s02-03, s06-02, s06-06: puerta, comandas, cocinas, cocineros). Aquí vuelven la carta, las comandas (`storyboard`) y «la cocina es la misma», para otra idea. Además, saca al vídeo de su ciudad. `rutas-arcedo` s02-03 ya cuenta la tabla de rutas con los carteles de una carretera. Es una excepción a propósito a la regla de no repetir imágenes del brief de ampliación: allí y aquí es el mismo concepto, la tabla de rutas, así que la imagen se reconoce en vez de confundir, y encaja con las calles y las rotondas.

- s10-03 dice: «Esa tabla es como la carta de un restaurante. Si es la misma para todos, cualquiera puede pedir cualquier plato.»
  - Propuesta (-1 palabras): `<warm> {menu}Esa tabla son los carteles de la ciudad. Si todos leen los mismos, cualquiera puede llegar a cualquier sitio.`
- s10-04 dice: «¿Y si una red no debe llegar nunca a las demás? Le das otra carta, donde esos platos no salen. Eso es una VRF, una tabla de rutas aparte dentro del mismo aparato.»
  - Propuesta (+1 palabras): `<engaging> {own}¿Y si una red no debe llegar nunca a las demás? Le pones sus propios carteles, donde esos destinos no salen. {vrf}Eso es una VRF, una tabla de rutas aparte dentro del mismo aparato.`
- s11-02 dice: «Porque en su tabla nueva no está la ruta al grabador. La cocina es la misma, pero ese plato no sale en su carta.»
  - Propuesta (-2 palabras): `<confident> {ok-5}Porque en su tabla nueva no está la ruta al grabador. {noroute}La calle sigue ahí, pero en sus carteles ya no sale.`

En `storyboard.json`: el `goal` de s10-vrf (`menu`: un poste de carteles que leen dos coches de redes distintas; `own`: el segundo coche lee otro poste, más corto, en la misma ciudad), el de s11 si cita la carta, y el icono de s13-cierre («los dos postes de carteles» en vez de «las dos cartas»). En la ficha, la línea de imágenes.

**2 · MEDIA · s12-02.** El ENS suena a celda leída, y «refuerzo» cae sin explicar.

s12-02 son tres frases cortadas con «a elegir entre tres», «uno entre dos» y «otro fijo». Quien no ha visto `medidas-arcedo` no sabe qué se elige.

- s12-02 dice: «En básica no se pide. En media ya sí, y con un refuerzo, a elegir entre tres. En alta eliges uno entre dos, y se suma otro fijo.»
  - Propuesta (+3 palabras): `<steady> {basic}En básica no se pide. {medium}En media ya sí, y le sumas un refuerzo, un extra que eliges de tres. {high}En alta eliges de dos, y hay otro que va siempre.`

**3 · MEDIA · s11-01.** «La última» no es lo último, y es la cuarta de los siete.

Después de la pregunta 5 aún viene la escena del ENS. Además, `remoto` (s12-01), `medidas` (s11-01) y `dns-ad` (s12-01) entran en su quinta pregunta con la misma fórmula, que ya llevaban de antes. Esta es la nueva, así que se cambia esta.

- s11-01 dice: «La última, en otra red. Unas cámaras y su grabador están en dos VLAN del mismo conmutador de capa tres, y se hablan bien. Pasas solo la de las cámaras a una VRF nueva, y al grabador ya no le llega nada. ¿Por qué?»
  - Propuesta (+4 palabras): `<curious> {q5}Parece que se han roto unas cámaras. En otra red, ellas y su grabador están en dos VLAN del mismo conmutador de capa tres, y se hablan bien. Pasas solo la de las cámaras a una VRF nueva, y al grabador ya no le llega nada. ¿Por qué?`

**4 · MEDIA · s08-07.** Las rutas del CPD, tres datos apretados.

s08-07 junta el protocolo interior del Consorcio, el «documento que describe estos CPD» y los números privados. No se oye el giro, que es lo que importa: aquí se hace al revés. La última frase empieza con «Y con» y queda colgada.

- s08-07 dice: «¿Y las rutas? En el Consorcio, por dentro, las reparte un protocolo interior. El documento que describe estos CPD elige uno solo, BGP externo, el que sueles ver hacia el operador. Y con números de sistema autónomo privados.»
  - Propuesta (+2 palabras): `<curious> {igp}¿Y quién reparte las rutas? En el Consorcio, por dentro, un protocolo interior. Aquí, no. {bgp}El documento que describe estos CPD usa solo BGP externo, el que sueles ver hacia el operador. {asn}Eso sí, con números de sistema autónomo privados.`

**5 · BAJA · s10-01.** «Queda separar» es un rótulo.

Arranque telegráfico justo donde empieza un capítulo nuevo.

- s10-01 dice: «Queda separar. En la sede, los puestos y los servidores van en VLAN distintas, y sus difusiones no se mezclan.»
  - Propuesta (+2 palabras): `<clear> {vlan}Toca separar dos redes. En la sede, los puestos y los servidores van en VLAN distintas, y sus difusiones no se mezclan.`

**Bien, no tocar:** El polígono y las rotondas (s08, s09-03), «repartir no ensancha nada», la pregunta 4 y las trampas nuevas. La promesa en dos frases respira, y el cierre aguanta los cinco temas.

Si se aplica todo: +9 palabras, unos +3 s. La ficha estima 572,7 s, así que quedaría en torno a 576 s, por debajo de 600: no hace falta quitar nada.

## `remoto-arcedo`

**1 · MEDIA · s05-01.** «La segunda» ha perdido a su primera.

Entre «La primera es IPsec» (s04-01) y «La segunda no usa IPsec» (s05-01) pasan EAP, el certificado, los ocho mensajes y el doble factor del ENS. De oído ya no se sabe segunda qué.

- s05-01 dice: «La segunda no usa IPsec. Usa TLS, el de las webs seguras, que necesita un transporte fiable, como TCP.»
  - Propuesta (+2 palabras): `<clear> {tls}La segunda manera de hacer el túnel es con TLS, el de las webs seguras. Necesita un transporte fiable, como TCP.`

**2 · MEDIA · s09-07.** «Las siglas de la pantalla».

La frase obliga a mirar y no dice de qué siglas habla. Y «nacieron en el mercado» suena raro dicho de unas siglas. Así se oye que es un nombre, de dónde viene y qué guía no lo trae. Si Lidia da la pronunciación de ZTNA, mejor decirlas.

- s09-07 dice: «Este acceso lo verás también con las siglas de la pantalla. La guía no las trae. Nacieron en el mercado, y no todos las definen igual.»
  - Propuesta (+5 palabras): `<calm> {ztna}A este acceso le han puesto además otro nombre, el que ves en pantalla. La guía de confianza cero no lo usa. {market}Viene del mercado, y no todos lo definen igual.`

**3 · BAJA · s05-04.** «Un viaje a medias» se entiende como un viaje sin terminar.

La imagen es buena, pero «a medias» tiene dos lecturas, y la que sobra es la primera que viene a la cabeza.

- s05-04 dice: «En las otras dos, los extremos acuerdan los algoritmos al empezar, como quien prepara un viaje a medias. WireGuard es un viaje organizado. Viene todo decidido.»
  - Propuesta (+1 palabras): `<warm> {trip}En las otras dos, los extremos acuerdan los algoritmos al empezar, como dos amigos que preparan juntos un viaje. {fixed}WireGuard es un viaje organizado. Viene todo decidido.`

**4 · BAJA · s13-01.** «En cinco ideas».

Es la fórmula de `ens-arcedo` («Cinco ideas antes de irte»), `dominio` («Cinco cosas para el cajón») y `medidas` («cinco cosas»). El vídeo va del portátil a los servidores, y eso ya ordena el repaso sin contar. (Evita «Repasamos…», que es de `sdwan`, `dhcp` y `salud`.)

- s13-01 dice: «En cinco ideas. El túnel de la VPN acaba en la pasarela. IPsec, TLS y DTLS negocian los algoritmos, y WireGuard no.»
  - Propuesta (+2 palabras): `<cheerful> {recap}Vamos del portátil al servidor. {rule-1}El túnel de la VPN acaba en la pasarela. {rule-2}IPsec, TLS y DTLS negocian los algoritmos, y WireGuard no.`

**Bien, no tocar:** El taxi entero, con su vuelta en s03-03 («el taxi ya se ha ido»), que no pisa el furgón de `wan-wifi`. La pasarela que se identifica antes, «Te paso otra captura», las trampas nuevas y la promesa.

Si se aplica todo: +10 palabras, unos +4 s. La ficha estima 540,0 s, así que quedaría en torno a 544 s, por debajo de 600: no hace falta quitar nada.

## `gestion-arcedo`

**1 · MEDIA · s08-01.** «Segundo» llega seis escenas después de «Primero».

Antes iban casi seguidos. Ahora, entre s02-01 («Primero, el tráfico») y s08-01 («Segundo, lo que pasa») hay avisos, versiones y dos preguntas más. Hay que devolver al espectador a las tres cosas que le llegan al servidor.

- s08-01 dice: «Segundo, lo que pasa. Aquí el servidor no pregunta nunca. Cada equipo cuenta lo suyo en cuanto ocurre, y no solo las averías.»
  - Propuesta (+9 palabras): `<clear> {events}Volvamos a lo que le llega al servidor. Lo segundo es qué ha ocurrido. Aquí él no pregunta nunca. {all}Cada equipo cuenta lo suyo en cuanto pasa, y no solo las averías.`

**2 · MEDIA · s08-05, s08-06, s08-08.** «Aviso» ya significa otra cosa.

Desde s04, «aviso» es el trap o el inform. En syslog vuelve con otro sentido («El aviso de una interfaz», «la familia del aviso», «un aviso se puede perder»), y s08-08 suena igual que lo contado del trap. En syslog, que sea siempre línea o mensaje, como en el diario de a bordo.

- s08-05 dice: «El aviso de una interfaz que pierde el enlace llega aquí como un tres, un error. Un inicio de sesión correcto, como un seis, solo informativo.»
  - Propuesta (+0 palabras): `<engaging> {down}La línea de una interfaz que pierde el enlace llega aquí como un tres, un error. {login}Un inicio de sesión correcto, como un seis, solo informativo.`
- s08-06 dice: «La severidad viaja en un número, junto con la facilidad, que es la familia del aviso.»
  - Propuesta (+2 palabras): `<steady> {pri}La severidad viaja en un número, junto con la facilidad, que dice qué clase de programa lo manda.`
- s08-08 dice: «Y el camino importa. Por la vía clásica, que no confirma nada, un aviso se puede perder sin que nadie se entere.»
  - Propuesta (+0 palabras): `<thoughtful> {udp}Y el camino importa. Por la vía clásica, que no confirma nada, un mensaje se puede perder sin que nadie se entere.`

**3 · MEDIA · s10-06.** El transporte de los flujos corta el ejemplo.

s10-06 se mete entre el puesto que habla con el proxy y el muestreo, con una frase de norma («deja UDP y TCP como opcionales»). Cabe justo detrás de s10-04, que es donde se manda el resumen. Así s10-05 («Así aparece…») enseña lo que ha llegado y s10-07 sigue al ejemplo. Pon este texto entre s10-04 y s10-05, renumera y mueve su cue en el `goal`. Si hay pronunciación de SCTP, dilo en vez de «el de la pantalla».

- s10-06 dice: «Para enviar esos resúmenes, la norma deja UDP y TCP como opcionales. Obliga a admitir otro, el de la pantalla.»
  - Propuesta (+1 palabras): `<steady> {sctp}¿Y en qué viaja ese resumen? La norma obliga a admitir el transporte de la pantalla. UDP y TCP son opcionales.`

**4 · MEDIA · s12-02.** El cierre pierde el hilo de las tres preguntas.

«Un servidor, tres preguntas», dice s12-01, y la frase siguiente ya no es ninguna de las tres. Basta con colgarla de SNMP.

- s12-02 dice: «Si un aviso importa, que vuelva firmado. Para preguntar, la versión tres cifrada, y las viejas apagadas.»
  - Propuesta (+4 palabras): `<steady> {rule-2}SNMP también avisa, y si el aviso importa, que vuelva firmado. {rule-3}Para preguntar, la versión tres cifrada, y las viejas apagadas.`

**5 · BAJA · s04-06.** Tres frases sueltas sobre los inform.

«La propia norma lo advierte. Confirmar no es garantizar. El Consorcio usa…» va a saltos.

- s04-06 dice: «Aun así, la propia norma lo advierte. Confirmar no es garantizar. El Consorcio usa inform, la nota que vuelve firmada.»
  - Propuesta (+1 palabras): `<thoughtful> {noguar}Ni con eso está garantizado, y lo dice la propia norma. {cons}El Consorcio usa los inform, las notas que vuelven firmadas.`

**6 · BAJA · s06-07.** Los algoritmos, leídos.

«Después llegaron X, para comprobar, y Z, para cifrar» es prosa de apuntes.

- s06-07 dice: «Los algoritmos del primer diseño ya son antiguos. Después llegaron [SHA-256|sha doscientos cincuenta y seis], para comprobar, y AES de ciento veintiocho bits, para cifrar.»
  - Propuesta (+4 palabras): `<calm> {algos}Y fíjate en los algoritmos, que los del primer diseño ya son antiguos. {newer}Para comprobar llegó [SHA-256|sha doscientos cincuenta y seis]. Y para cifrar, AES de ciento veintiocho bits.`

**Bien, no tocar:** Las notas del colegio y el garaje, las mejores imágenes nuevas, y cómo vuelven en s05-03, s07-02 y s12-02. La promesa con su coletilla («Y de paso, quién más puede preguntar») encaja: conserva las tres cosas y avisa de lo nuevo sin alargar. Los puertos de s04-02, dichos dentro de una frase con sentido. «Una mejora a medias» y «Vamos a estropear algo».

Si se aplica todo: +21 palabras, unos +8 s. La ficha estima 552,0 s, así que quedaría en torno a 560 s, por debajo de 600: no hace falta quitar nada.

## `dns-ad-arcedo`

**1 · MEDIA · s09-03, s09-04.** «Publica su pareja, la pública».

Trabalenguas para grabar («publica… pública»), y el segmento siguiente lo repite («publica firmado un resumen de esa clave pública»).

- s09-03 dice: «En DNSSEC no hay un secreto compartido. Cada zona firma con una clave privada, que no enseña, y publica su pareja, la pública.»
  - Propuesta (+3 palabras): `<clear> {keys}En DNSSEC no hay un secreto compartido. Cada zona firma con una clave privada, que no enseña, y deja a la vista su pareja, la pública.`
- s09-04 dice: «Y la zona de arriba, la zona padre, publica firmado un resumen de esa clave pública. Ese resumen es el registro DS.»
  - Propuesta (+0 palabras): `<steady> {ds}Y la zona de arriba, la zona padre, guarda y firma un resumen de esa clave. {dsname}Ese resumen es el registro DS.`

**2 · MEDIA · s06-03.** «El aviso entre servidores» aparece sin presentar.

En este vídeo nadie ha hablado de avisos entre servidores (es de `dns-arcedo`), y la frase lo da por sabido.

- s06-03 dice: «No es el aviso entre servidores, que solo dice que algo ha cambiado. Este mensaje hace el cambio.»
  - Propuesta (+5 palabras): `<engaging> {notify}No lo confundas con el aviso que se mandan los servidores, que solo dice que algo ha cambiado. {change}Este mensaje hace el cambio.`

**3 · MEDIA · s02-07.** «Alguien pregunta poco».

Se entiende como que pregunta pocas veces, y lo que importa es pregunta corta y respuesta enorme.

- s02-07 dice: «Y solo contestan a los de casa. Un resolutor abierto a cualquiera sirve para atacar. Alguien pregunta poco con la dirección de otro, y al otro le cae una respuesta enorme.»
  - Propuesta (+3 palabras): `<firm> {open}Y solo contestan a los de casa. Un resolutor abierto a cualquiera sirve para atacar. {amp}Alguien hace una pregunta corta con la dirección de otro, y a ese otro le cae una respuesta enorme.`

**4 · BAJA · s06-05.** Dos «Pasa como…» en el mismo vídeo.

El súper (s04-04) y el DNI entran igual. La imagen es muy buena, y admite una entrada más viva.

- s06-05 dice: «Pasa como con la letra del DNI, que sale de los números. Si cambias uno, la letra ya no cuadra. Solo que aquí, para echar esa cuenta, hace falta la clave.»
  - Propuesta (-3 palabras): `<warm> {dni}¿Te suena la letra del DNI? Sale de los números, y si cambias uno, ya no cuadra. {secret}Solo que aquí, para echar esa cuenta, hace falta la clave.`

**5 · BAJA · s10-01.** «Te toca…» está en tres de los siete.

También en `campus` s07-01 y `gestion` s09-01, que ya estaban, y en `categoria`. Aquí es nuevo. De paso, «con su cadena hasta la raíz» parece referirse a la respuesta, y no a la zona.

- s10-01 dice: «Te toca hacer de impostor. Falsificas una respuesta de una zona firmada, con su cadena hasta la raíz. La firmas con una clave tuya, y mandas también esa clave. ¿Qué te delata?»
  - Propuesta (-2 palabras): `<engaging> {q4}Ahora el impostor eres tú. Falsificas una respuesta de una zona firmada, encadenada hasta la raíz. La firmas con una clave tuya, y mandas también esa clave. ¿Qué te delata?`

**Bien, no tocar:** El tablón de la provincia, que alarga el bando sin empezar otra imagen. «Claro que un bando firmado lo puede colgar cualquiera», la pregunta 3 con su robo, la promesa y el cierre.

Si se aplica todo: +6 palabras, unos +2 s. La ficha estima 554,2 s, así que quedaría en torno a 556 s, por debajo de 600: no hace falta quitar nada.

## `proxy-arcedo`

**1 · MEDIA · s02-06.** Los puertos de RADIUS, leídos de una tabla.

Una frase de 23 palabras (el validador avisa por encima de 22) en medio del telefonillo, con dos números seguidos. Partida en dos se dice bien.

- s02-06 dice: «El conmutador le habla por UDP, en el puerto [1812|mil ochocientos doce] para autenticar y en el [1813|mil ochocientos trece] para la contabilidad.»
  - Propuesta (+0 palabras): `<steady> {ports}El conmutador le habla por UDP, y para autenticar va al puerto [1812|mil ochocientos doce]. La contabilidad va aparte, al [1813|mil ochocientos trece].`

**2 · BAJA · s02-08.** «Lo dice en el propio sí».

Cuesta de entender de oído, y «Que es una VLAN, en qué medio y cuál» queda suelto.

- s02-08 dice: «Lo dice en el propio sí, con tres datos. Que es una VLAN, en qué medio y cuál. El conmutador pregunta, pero decide el servidor.»
  - Propuesta (+1 palabras): `<calm> {attrs}Va dentro de ese mismo sí, en tres datos. Dicen que es una VLAN, en qué medio y cuál. {sum}El conmutador pregunta, pero decide el servidor.`

**3 · BAJA · s10-01.** «Y se deja que la busque solo».

Impersonal y con cambio de sujeto a mitad de frase.

- s10-01 dice: «Hay redes donde nadie le dice al navegador dónde está la lista, y se deja que la busque solo.»
  - Propuesta (-2 palabras): `<clear> {wpad}Hay redes donde nadie le dice al navegador dónde está la lista, y la busca él solo.`

**4 · BAJA · s12-03.** «Mejor conocida que preguntando por ahí».

La comparación cojea, porque la lista no es quien pregunta.

- s12-03 dice: «La lista se lee en orden, y mejor conocida que preguntando por ahí.»
  - Propuesta (+3 palabras): `<confident> {rule-3}La lista se lee en orden, y mejor dársela al navegador que dejar que la busque.`

**Bien, no tocar:** Todo s06 (la papelería, «quién lo manda», «fíjate siempre en quién pregunta»), la lista con «vas tú», el 407 seguido del 401 y «Vamos con un cambiazo». La promesa no se ha tocado y sigue valiendo, porque hablar con el proxy entra en «quién se pone en medio».

Si se aplica todo: +2 palabras, unos +1 s. La ficha estima 531,7 s, así que quedaría en torno a 532 s, por debajo de 600: no hace falta quitar nada.

## `medidas-arcedo`

**1 · MEDIA · s06-03, s06-04.** La continuidad es una lista recitada.

s06-04 enumera cuatro medidas con su nivel, y las cuatro filas ya están en pantalla. Además, «disponibilidad media» mezcla nivel y categoría, justo lo que el vídeo (y `categoria-arcedo`) pide separar. En s04-01 se dice «en bajo».

- s06-03 dice: «El refuerzo de la celda de al lado es para disponibilidad media, no para categoría media. Con el registro de la actividad pasa igual, pero por trazabilidad.»
  - Propuesta (+7 palabras): `<firm> {nextcell}En la celda de al lado sí hay refuerzo, pero para quien tenga la disponibilidad en medio. Aquí la categoría media no cuenta. {log}Con el registro de la actividad pasa igual, pero por trazabilidad.`
- s06-04 dice: «Otras celdas dicen que no aplica. El análisis de impacto se pide desde disponibilidad media. El plan de continuidad, sus pruebas y los medios alternativos, solo con la disponibilidad en alto.»
  - Propuesta (+3 palabras): `<thoughtful> {na}Otras celdas dicen que no aplica. {impact}Fíjate en la continuidad. El análisis de impacto se pide ya con la disponibilidad en medio. {plan}El plan, sus pruebas y los medios alternativos esperan hasta el alto.`

**2 · MEDIA · s10-01.** «Y luego está lo que se sale de la tabla».

Antes venía detrás de la tabla. Ahora viene detrás de la madurez, que tampoco es de la tabla, y el «y luego» no engancha con nada.

- s10-01 dice: «Y luego está lo que se sale de la tabla, con tres apellidos que se parecen mucho.»
  - Propuesta (+5 palabras): `<clear> {apart}A veces, lo que pones no es lo que dice la tabla. Y para eso hay tres apellidos que se parecen mucho.`

**3 · MEDIA · s12-01, s12-03.** El repaso: «de la tabla» ya no es verdad, y «Dos, tres y cuatro» no dice de quién.

La madurez no está en la tabla, sino en otro apartado del anexo. Y los tres números sueltos solo se entienden mirando la pantalla.

- s12-01 dice: «Así que, de la tabla, cinco cosas. Tres bloques, organizativo, operacional y de protección, y el código te dice cuál.»
  - Propuesta (-1 palabras): `<cheerful> {recap}Así que, del anexo, cinco cosas. {rule-1}Tres bloques, organizativo, operacional y de protección, y el código te dice cuál.`
- s12-03 dice: «La madurez mínima va por categoría. Dos, tres y cuatro. Y compensar es cambiar, y añadir, sumar.»
  - Propuesta (+7 palabras): `<steady> {rule-4}De madurez, como mínimo, un dos en básica, un tres en media y un cuatro en alta. {rule-5}Y compensar es cambiar, y añadir, sumar.`

**4 · BAJA · s07-01.** «Ahora descifra tú» y «Ahora escribes tú».

`proxy` s09-01 entra casi igual. Aquí además conviene mandar a la pantalla, porque la voz no lee la celda.

- s07-01 dice: «Ahora descifra tú una celda entera. Pongamos un sistema de categoría alta, que no es el de nóminas. Para separar su red ya tiene el refuerzo tres. ¿Qué le falta?»
  - Propuesta (-1 palabras): `<curious> {q3}Ahí tienes una celda entera. Pongamos un sistema de categoría alta, que no es el de nóminas. Para separar su red ya tiene el refuerzo tres. ¿Qué le falta?`

**5 · BAJA · s08-02.** Tres «Es como…» en el vídeo.

La mochila, la matrícula y la tortilla. Cambia la última, que es la que más cuento admite.

- s08-02 dice: «Es como aprender a hacer una tortilla. La primera sale como sale. Luego repites y te queda bien, pero a ojo.»
  - Propuesta (-4 palabras): `<warm> {omelette}Piensa en tu primera tortilla. Salió como salió. {byeye}Luego repites y te queda bien, pero a ojo.`

**Bien, no tocar:** La matrícula con sus optativas, que vuelve en la trampa, y la tortilla, que vuelve como «Aquí hace falta la receta». La promesa es corta y va en el orden del vídeo.

Si se aplica todo: +16 palabras, unos +6 s. La ficha estima 538,1 s, así que quedaría en torno a 544 s, por debajo de 600: no hace falta quitar nada.

## `ldap-arcedo`

**1 · MEDIA · s04-06, s04-07.** Los signos, en dos listas cruzadas.

s04-06 dice qué signos hay en el nombre distinguido y en el filtro, y s04-07 vuelve a empezar por los dos para decir cómo se marcan. Son cuatro «En el…» seguidos. Mejor cada sitio de una vez. Ahora `lists` acompaña al nombre distinguido y `forms` al filtro, así que ajusta el `goal` de s04.

- s04-06 dice: «Cada sitio tiene su lista de signos. En el nombre distinguido está la coma. En el filtro, el asterisco y los paréntesis.»
  - Propuesta (-1 palabras): `<steady> {lists}Eso sí, cada sitio tiene sus signos. En el nombre distinguido está la coma, y se marca con una barra delante.`
- s04-07 dice: «Y cada uno se marca a su manera. En el nombre distinguido, una barra delante del signo. En el filtro, la barra y el código del signo.»
  - Propuesta (-4 palabras): `<thoughtful> {forms}En el filtro están el asterisco y los paréntesis, y ahí la barra no basta. Detrás, en vez del signo, va su código.`

**2 · MEDIA · s01-02.** La promesa, en una frase larga.

Al añadir «y se busca» ha quedado una enumeración con tres «cómo» y dos «y» que no deja respirar.

- s01-02 dice: «Porque se lo pregunta al directorio, en su idioma, LDAP. Aquí verás cómo se nombra y se busca a alguien, cómo se protege la conversación y cómo se comprueba una contraseña.»
  - Propuesta (+2 palabras): `<confident> {title}Porque se lo pregunta al directorio, en su idioma, LDAP. {promise}Aquí verás cómo se nombra y se busca a alguien. Y después, cómo se protege la conversación y cómo se comprueba una contraseña.`

**3 · BAJA · s10-03, s10-04.** «Y es que» no explica lo anterior.

La frase abre una idea nueva, no da la razón de s10-02. Y s10-04 empieza sin verbo.

- s10-03 dice: «Y es que una sesión tiene una sola identidad en cada momento.»
  - Propuesta (+0 palabras): `<curious> {one}Y otra cosa. En cada momento, una sesión tiene una sola identidad.`
- s10-04 dice: «Como la tele de casa, con un perfil para cada uno. Alguien pone el suyo, y el tuyo ya no cuenta. Si lo quieres, lo eliges otra vez.»
  - Propuesta (+1 palabras): `<warm> {profile}Es como la tele de casa, con un perfil para cada uno. Alguien pone el suyo, y el tuyo ya no cuenta. {back}Si lo quieres, lo eliges otra vez.`

**4 · BAJA · s12-04.** «Como en la tele un solo perfil».

Orden forzado para cerrar.

- s12-04 dice: «Y en cada sesión hay una sola identidad, como en la tele un solo perfil.»
  - Propuesta (+2 palabras): `<warm> {rule-5}Y cada sesión tiene una sola identidad, igual que la tele, un solo perfil a la vez.`

**Bien, no tocar:** Dictar «punto» al móvil, «Cultura, Deportes», el asterisco, «sí daba un nombre, pero no lo probaba», la tele con perfiles y «una aplicación se despide raro». El cierre en cinco segmentos cortos respira.

Si se aplica todo: +0 palabras, unos +0 s. La ficha estima 540,5 s, así que quedaría en torno a 540 s, por debajo de 600: no hace falta quitar nada.
