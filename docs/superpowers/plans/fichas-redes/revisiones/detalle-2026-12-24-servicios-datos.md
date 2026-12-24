# Revisión de datos · servicios (gestion, registros, proxy, acceso-red, salud)

Resultado: 0 ALTA, 6 MEDIA, 7 BAJA. Ninguna clave está mal y las cuentas de `gestion` cuadran.

## ALTA

Ninguna.

## MEDIA

**M1 · `acceso-red-arcedo` · `s06-01` (Q2)** — La voz dice que el puesto «acaba en la VLAN cincuenta», pero el enunciado en pantalla solo dice que el Access-Accept indica la 50. Quien solo lee tiene que suponer que el conmutador obedece, y eso no lo dice la norma: la RFC 3580 §3.31 cuenta cómo se indica la VLAN, no qué pasa si la toma tiene otra. Con el dato escrito, la clave deja de ser una deducción.
Propuesto, `scenario`: «Otra red: la toma está configurada en la VLAN 10. El Access-Accept de un puesto autenticado indica la 50, y acaba en la 50. Debería estar en la 10.»

**M2 · `acceso-red-arcedo` · `s06-03`** — «Cuando el servidor indica una VLAN, vale esa, diga lo que diga la toma» es demasiado absoluto. Cisco (Catalyst 9500, IOS XE 17.17) confirma que el puerto usa la VLAN del RADIUS, y que entonces cambiar la VLAN de acceso del puerto no tiene efecto; pero si el servidor no envía VLAN o la que envía no es válida, el puerto queda en su VLAN de acceso. En Junos, si la VLAN no existe en el conmutador, el equipo no se autentica.
Propuesto: «<firm> {trap-2}Tocar la configuración de la toma no arregla nada, porque ya decía la diez. {rule-b}Si el conmutador acepta la VLAN del servidor, manda esa y no la de la toma.»
En el `goal` de s06, añadir «comportamiento de fabricante; la RFC 3580 §3.31 no fija qué VLAN gana».

**M3 · `salud-arcedo` · `s07-02`** — La Q3 (`s08-01`) depende de que la cookie del balanceador dure más que la sesión de la aplicación, y eso solo se cuenta en la respuesta (`s08-02`). Antes de contestar, nadie lo sabe. En HAProxy 3.4, la cookie de `cookie … insert` es de sesión del navegador, y el balanceador solo le pone plazo con `maxidle` o `maxlife`. La propia explicación de `op4s2` recuerda, con la RFC 6265 §4.1.2, que una cookie de sesión dura lo que la sesión del navegador. Que el trámite caduque antes depende de la aplicación, por eso el «puede».
Propuesto, al final de `s07-02`: «La cookie puede seguir en el navegador aunque el trámite ya haya caducado.»

**M4 · `salud-arcedo` · `s09-03`** — «Con los aciertos que le piden, vuelve la gente» no vale para todos, y el vídeo toma como ejemplo HAProxy 3.4. Ahí, al salir de `maint`, el servidor vuelve al reparto enseguida: `src/server.c` v3.4.0 pone `check.health = check.rise` («start OK but check immediately») y, sin `init-state`, lo deja en marcha. Para que espere aciertos hay que configurarlo (`init-state fully-down`). El cambio, además, refuerza `s09-02`: hay que probarlo antes.
Propuesto: «<confident> {ready}Si todo va bien, lo marcas como listo. Vuelven las comprobaciones y vuelve la gente. Según el producto, enseguida o tras varios aciertos.»

**M5 · `proxy-arcedo` · `s11-01` a `s11-03` (Q4)** — La clave es correcta, pero repite. La misma regla (las salidas se prueban en orden, y DIRECT al final deja salir sin proxy) está en el cuestionario `op3m5q5` y en el comentario del código de la lección. El orden está además en la pregunta del banco sobre archivos PAC (`ob-op3-030`), en la tarjeta `fco327` y en `s10-05`. El laboratorio `opl3c` no la repite: solo coincide con la avería del vídeo (la ruta del PAC mal escrita, `s08-04`).
Propuesto, otra pregunta sobre el orden de las reglas, que no he visto en la lección, el banco ni los laboratorios:
- voz `s10-05`, que hoy prepara la pregunta vieja: «<engaging> {order}Una cosa más del archivo. Mira sus reglas en orden, y la primera que se cumple decide. También puede dar varias salidas, por si falla la primera.»
- voz `s11-01`: «<intrigued> {q4}En otra red, el archivo tiene dos reglas. La primera manda directo todo lo de la empresa. Más abajo, otra manda la web de pagos por el proxy. ¿Por dónde sale pagos?»
- `scenario`: «Otra red: el PAC devuelve DIRECT si el nombre acaba en .empresa.example. Más abajo, otra regla manda pagos.empresa.example a PROXY p1:8080.»
- `q`: «¿Por dónde sale el navegador hacia pagos.empresa.example?»
- opciones: «Por p1, porque esa regla es la más concreta» (trampa) · «Directo, porque la primera regla ya se cumple» (correcta) · «Por p1 y, si p1 falla, directo» · «Por ningún sitio: las dos reglas se contradicen»
- `why`: «El nombre ya cumple la primera regla, y el archivo no llega a mirar la segunda»
- `trapWhy`: «Un PAC es un programa: va en orden y no busca la regla más concreta»
- voz `s11-02`: «<confident> {ok-4}Sale directo. Pagos también es de la empresa, así que la primera regla ya decide.»
- voz `s11-03`: «<firm> {trap-4}La segunda es más concreta, pero el archivo se lee en orden y nunca llega a ella. {rule-d}Pon primero las excepciones y después la regla general.»
- tarjeta: «PAC: decide la primera regla que se cumple»
- `goal` de s11: el fondo sigue igual; en `ok-4`, el nombre se para en la primera regla; en `trap-4`, la segunda regla, sin usar; en `rule-d`, las dos reglas cambian de sitio. En s10, tras `order`, las reglas numeradas de arriba abajo.

Se parece a la Q3 (`s09-01`) en que también pregunta por dónde sale un nombre. Allí no encaja ninguna regla; aquí encajan dos y decide el orden. Queda a elección: si se conserva la actual, no hay error de datos, solo repetición.

**M6 · `registros-arcedo` · `s06-04`** — «Para no perder líneas» promete demasiado. La RFC 5425 §6.3 avisa de que no hay confirmación de aplicación y de que, si se corta la conexión, el emisor no siempre sabe qué mensajes llegaron. El `goal` sí lleva la nota; la voz, no.
Propuesto: «<confident> {tls}Para perder menos líneas, los registros se pueden mandar por TLS, con una conexión fiable y cifrada. {tlsport}El Consorcio lo hace donde el equipo lo admite, por el puerto seis mil quinientos catorce.»

## BAJA

**B1 · `acceso-red-arcedo` · `s08-01` (Q3)** — La correcta, «Entra, en la VLAN que diga el servidor», mete una VLAN que el enunciado no menciona. La clave se sostiene gracias a «sin más controles».
Propuesto, opción: «Entra, como cualquier otro portátil de la casa»

**B2 · `acceso-red-arcedo` · `s08-03` y `s11-02`** — Falta «por sí solo»: el estado del equipo se puede revisar en una red con 802.1X. La RFC 5209 (NEA) incluye el acceso «using 802.1X» entre los que admiten esa evaluación.
Propuesto, tarjeta: «802.1X, por sí solo, no mira si el equipo está al día»
Propuesto, `s11-02`, tras {rule-3}: «Comprueba quién eres, pero por sí solo no mira cómo está tu equipo.»

**B3 · `acceso-red-arcedo` · `s11-01`** — «Esa red es para equipos de la casa» es una norma inventada. El canon (dudas, punto 86) no fija qué tomas llevan 802.1X y pide rotular el caso como supuesto, y s11 no lleva el rótulo de supuesto que sí tienen s02, s03 y s05.
Propuesto, al principio del `goal`, rótulo fijo: «supuesto · esta toma usa 802.1X y es para equipos del Consorcio».

**B4 · `acceso-red-arcedo` · `s09-06`** — «Sin él no resuelves lo del martes» es demasiado fuerte: los registros del propio DHCP también pueden decirlo. Es razonamiento mío, sin fuente abierta.
Propuesto: «<firm> {only-if}No siguen ninguna norma, son un tipo de producto. Antes de comprar una, pregunta si guarda ese historial. Si no, tendrás que buscarlo en los registros del DHCP.»

**B5 · `gestion-arcedo` · `s06-02` y `why` de la Q2** — La opción dice «la gestión del equipo se reinició» y la voz, «se reinició». La RFC 3418 define `sysUpTime` como el tiempo desde que se reinició la parte de gestión, no todo el equipo. La clave es buena: la RFC 2863 admite saltos en los contadores justo en ese reinicio.
Propuesto, voz: «<confident> {ok-2}Que la gestión del equipo se reinició entre las dos lecturas. Lleva tres minutos en marcha, y la primera lectura es de hace cinco.»
Propuesto, `why`: «sysUpTime marca 3 minutos, y entre las dos lecturas han pasado 5»

**B6 · `proxy-arcedo` · `s04-02`** — «Nada más» sobra: un proxy también puede anotar cuánto duró el túnel y cuántos datos pasaron. Sin fuente abierta.
Propuesto: «<confident> {ok-1}Que el puesto pidió un túnel hasta el servidor del proveedor, y a qué hora. Qué páginas abrió, no.»

**B7 · `proxy-arcedo` · `s05-04`** — «No ha contestado nadie, ni siquiera el proxy» se da por seguro. De memoria, sin fuente abierta: si un proxy rechaza un CONNECT, el navegador puede enseñar un error genérico sin el código. En este caso la conclusión es cierta; como regla, no siempre.
Propuesto: «<thoughtful> {nocode}En nuestro puesto no sale ningún número, solo que no se puede conectar. Lo más probable es que no haya contestado nadie, ni siquiera el proxy.»

## Lo que se pidió mirar

- **acceso-red Q2**: clave correcta; es comportamiento de fabricante, no de la norma (M1, M2).
- **acceso-red Q3**: clave correcta con «sin más controles» (B1, B2).
- **salud Q3**: correcta. La guía de HAProxy 3.4 dice que en `drain` el servidor acepta «new persistent connections». Comparte regla con `op4s1` f6t1, pero va del síntoma a la causa y pide separar cookie y sesión: parecida, no copia. Le falta una premisa (M3).
- **salud Q4**: correcta. Sale de dos frases de la guía (`maint`, sin tráfico; `drain`, fuera del reparto salvo persistencia) y del 503 «when no server was available». `op4s1` f5 y `ob-op4-027` llegan al grupo vacío porque falla la comprobación, no por estados puestos a mano. 
- **`op4s2`** (buscado por drenaje, mantenimiento, 503, cookie, persistencia y sesión): no trata el drenaje ni los estados de mantenimiento. Sus preguntas de sesión van de una cookie que el ADC deja de insertar, el caso contrario a salud Q3. No repite Q3 ni Q4.
- **proxy Q4**: correcta, pero repetida (M5). Sin DIRECT, según MDN, el navegador puede preguntar a la persona si quiere salir directo; la clave aguanta porque el enunciado dice «que el archivo no mande». Si se conserva, hay que mantener esas palabras.
- **Cuentas de gestion**: rehechas y correctas. 3000 millones de octetos en 300 s = 80 Mbit/s (10 si se olvida el ×8); las medias de 80; la vuelta del contador de 32 bits, 343,6 s a 100 Mbit/s y 34,4 s a 1 Gbit/s (8,7 vueltas en 5 min); 2000 millones en 3 min = 88,9 Mbit/s.
- También cuadran `registros` (187 = 23 × 8 + 3; 40 GB en 73 min 9 s ≈ 73 Mbit/s) y el reloj de acceso-red Q4 (16:10 − 40 min = 15:30).
- **Sin cambios**: gestion Q1, Q3 y Q4; registros Q1 a Q4; proxy Q1 a Q3; acceso-red Q1 y Q4; salud Q1 y Q2. Salud Q2 usa las mismas cifras que `ob-op4-025` (cada 10 s, 3 fallos), pero aquella pide cuánto tarda en salir y volver, y esta, si un corte de 15 s llega al umbral: no lo cuento como repetición. Salud Q1 no repite `ob-op4-031`, y acceso-red Q1 no repite la de `fronteras-halden`.

## Para la lección y los supuestos

- `op4s1.ts`, línea 230 y explicaciones de f6: «en `drain` el nodo no recibe sesiones nuevas» choca con salud Q3 y con la propia lección op4m4 (admite conexiones persistentes nuevas). Propuesto: «no recibe usuarios nuevos».
- `op4s1.ts`, 07:51:10 («/salud 200, 200: vuelve a recibir sesiones nuevas»): el texto dice que el ADC se comporta como HAProxy 3.4 en estos estados, y HAProxy, por defecto, no espera esos dos aciertos al salir de `maint`. Bastaría con decir que el ADC del Consorcio está configurado para esperarlos.
- `registros` `s06-05`: el plazo por escrito viene, según `red-datos.md` y el dossier de op6, del refuerzo R3 de op.exp.8, que se exige desde trazabilidad MEDIO. Conviene añadirlo al `goal`. No he abierto el BOE.

## Fuentes abiertas y límites

- **Leídas en el texto oficial**, solo los apartados que tocaban: RFC 2863, 3413, 3416, 3418, 3580, 5209, 5425 y 7011 (§10.1: SCTP obligatorio, UDP y TCP opcionales, como dice `registros`); guía de gestión y manual de configuración de HAProxy 3.4, y `src/server.c` v3.4.0 en su repositorio.
- **Vistas solo en citas extraídas de la página oficial**, no enteras: Cisco Catalyst 9500 IOS XE 17.17 «IEEE 802.1X VLAN Assignment», Junos «802.1X Authentication» y la página de MDN sobre PAC.
- **No abierta**: la página de Aruba AOS-S (403).
- **Sin fuente abierta**: B4, B6 y B7.
- No se ha tocado nada del repositorio.
