# Revisión de exactitud · op3 (b): `dhcp-arcedo` (R13, op3m3) y `proxy-arcedo` (R15, op3m5)

Revisor de exactitud, 2026-11-28. Solo lectura. Fuentes contrastadas: `src/data/opo/op3-m3.ts`, `src/data/opo/op3-m5.ts`,
`docs/superpowers/sources/2026-11-26-op3-fuentes.md` (en adelante «dosier»), `docs/superpowers/canon/arcedo.md`
(«reg»), `src/data/opo/supuestos/op3s1.ts` y `op3s2.ts`, `src/data/opo/labs-op3.ts`, y las fichas R13 y R15. No he
ejecutado `build-timeline`, así que no hay nada generado que borrar.

Resumen: **ningún BLOQUEA** en los dos vídeos. Los cálculos de T1 y T2 están bien, el DHCPv6 coincide con la RFC 9915
del dosier y las ocho preguntas tienen una sola respuesta correcta. Hay unos cuantos hallazgos de gravedad MEDIA
(sobre todo nombres en español que chocan con la lección y un detalle de la pregunta 2 de proxy) y varios de gravedad
BAJA.

---

## 1. `dhcp-arcedo` (op3m3, R13, principal)

### Cálculos rehechos con un script (`node -e`)

| Dato | Guion | Recalculado | ¿Bien? |
|---|---|---|---|
| T1 por defecto, concesión de 8 h desde las 08:00 | 4 h · 12:00 | 0,5 × 8 = 4 h · 12:00 | Sí |
| T2 por defecto | 7 h · 15:00 · «siete octavos» | 0,875 × 8 = 7 h · 15:00 · 7/8 = 0,875 | Sí |
| Expiración | 16:00 | 08:00 + 8 h = 16:00 | Sí |
| Pregunta 2: opción 58 = 3 h y 59 = 6 h, concesión a las 08:00 | T1 11:00 · T2 14:00 (correcta) · trampa 15:00 | 11:00 · 14:00 · 0,875 × 8 → 15:00 | Sí |
| Ámbito de la VLAN 10 (no se dice en voz) | 10.20.10.100–250 | 151 direcciones (reg §7c, «DHCP») | Sí |
| Reparto por hash | 0 a 255 | 256 valores, 128 por servidor en 50:50 | Sí |

La línea de tiempo coincide con el código de la lección (`src/data/opo/op3-m3.ts:75-84`) y con el dosier (§6.1, fila
§4.4.5). La pregunta 2 no choca con `op3m3q1` (T1 por defecto, 13:00, `op3-m3.ts:290`), ni con `op3s1` (`:330`) ni
con `op3s2` (`:609`), que usan siempre los valores por defecto.

### DHCPv6 frente a la RFC 9915 del dosier

Todo lo que sale en pantalla en s09 coincide con el dosier §8 y §8.2 y con la lección (`op3-m3.ts:222`, `:226`, tabla
`:228-242`): RFC 9915, Internet Standard de enero de 2026, que deja obsoleta la 8415; cliente UDP 546, servidor y relay
547; Solicit a ff02::1:2 (§7.1); Information-request para el «sin estado» (§6.1); RA de la RFC 4861 §4.2 con M y O;
flag A en la opción de prefijo (4861 §4.6.2); SLAAC en la RFC 4862; RDNSS tipo 25 de la RFC 8106; puerta de enlace por
el Router Lifetime del RA. El guion no dice en ningún sitio «8415» como vigente ni el 0,875 para DHCPv6. Bien.

### Hallazgos

**D1 · MEDIA · s03-03 (y la ficha, «Lo que se lee») · «el aviso de rechazo» para DHCPDECLINE.**
Dice: «El aviso de rechazo engaña, porque suena a decir que no. Pero lo manda el puesto…». Problema: el vídeo usa la
familia de «rechazar» para tres mensajes distintos. En s02-04 la petición «rechaza las demás» (REQUEST), aquí el DECLINE
es «el aviso de rechazo», y la lección llama al NAK precisamente «Rechazar» (`src/data/opo/op3-m3.ts:38`, fila 6 de la
tabla de la opción 53). Quien estudie con la lección al lado puede asociar «rechazo» con el NAK, que es un error de
examen típico (DECLINE lo manda el cliente; NAK, el servidor). Fuente: `op3-m3.ts:36` («Avisar de que la dirección ya
está en uso») y `:38`; dosier `2026-11-26-op3-fuentes.md:284` (§3.1, Tabla 2: REQUEST «rechaza implícitamente a los
demás», DECLINE «la dirección ya está en uso», NAK «la idea del cliente es incorrecta»).
Arreglo (mismas palabras, conserva el porqué de la trampa): «El aviso de declinar engaña, porque suena a decir que no a
la oferta. Pero lo manda el puesto cuando ve que su dirección ya la usa otro equipo.» Actualizar en la ficha la lista de
«Lo que se lee» («el aviso de declinar» en lugar de «el aviso de rechazo»).
Nota: esto toca la pregunta abierta 2 de la ficha R13 para Lidia (los nombres de los mensajes, en español o en inglés).
Si ella prefiere decirlos en inglés, el choque desaparece con eso. Lo dejo en MEDIA y no en BAJA porque, tal como está,
la voz da a un mensaje la etiqueta que la tabla de la lección da a otro, y es una confusión que cae en examen (quién
envía DECLINE y quién NAK). No es BLOQUEA porque la frase, por sí sola, no es falsa.

**D2 · BAJA · s05-01 · la pregunta dicha en voz es más floja que la de pantalla.**
Dice: «¿Cuándo pregunta a todos?». La de pantalla es «¿a qué hora pide la renovación por difusión?». A las 16:00, al
expirar, el puesto también «pregunta a todos» (un DHCPDISCOVER por difusión), y las 16:00 es una de las opciones. Se
entiende «la primera vez», pero conviene cerrar la puerta. Fuente: `op3-m3.ts:84` («vuelve a INIT»).
Arreglo (misma longitud): «¿Cuándo pide la renovación a todos?»

**D3 · BAJA · s09-06 · atribuye a la O lo que dicen la M a cero y el flag A.**
Dice: «Solo la O, que la dirección la monta el equipo, y al servidor le pide otros datos». La O solo dice que hay otra
configuración por DHCPv6; que la dirección salga de SLAAC depende de que M esté a cero y de que el prefijo lleve el
flag A (`op3-m3.ts:222`; dosier §8.1, filas 4861 §4.2 y §4.6.2). Una trampa de examen típica es «O = 1 indica SLAAC».
Arreglo (misma longitud): «Con solo la O, el servidor no da la dirección, pero sí otros datos.» (s09-02 ya ha dicho que
la dirección la monta el equipo con el prefijo.) Fuente: dosier `2026-11-26-op3-fuentes.md:423-424`.

**D4 · BAJA · s07-02 y s08-02 (voz) y `goal` de s07 y s08 · «tramo» y «barra partida en dos mitades».**
Dice: «cada servidor atiende su tramo» y «Su número cae en el tramo de uno de los dos»; en pantalla, «Una barra de 0 a
255 partida en dos mitades». **Ni la lección ni el dosier dicen que sean dos tramos seguidos**: la lección dice solo
«reparte esos valores entre los dos servidores» (`op3-m3.ts:192`) y «cada servidor atiende la mitad de los clientes»
(`:202`); el dosier, «hash buckets» de 0 a 255 (`2026-11-26-op3-fuentes.md:395`). (Fuera del dosier, sin verificar
aquí: la RFC 3074 asigna los cubos uno a uno, sin exigir que sean contiguos.) Como el guion no debe afirmar lo que la
lección no trae, mejor no decir ni dibujar «tramo».
Arreglo: voz, «y cada servidor atiende su mitad de los números» (s07-02) y «Su número es de uno de los dos, y solo ese
contesta» (s08-02). Pantalla: los 256 valores como casillas coloreadas de dos colores, la mitad de cada uno, en lugar de
una barra cortada por el medio; o mantener la barra con el rótulo «la mitad de los valores para cada uno (no tienen por
qué ser seguidos)».

**D5 · BAJA · s06-02 · «se la manda directamente al servidor».**
En pantalla la SVI reenvía a los dos servidores (y s07-06 lo explica después). Fuente: `op3-m3.ts:160-161`, `:212`;
reg §7c, «DHCP».
Arreglo: «Recoge la difusión y se la manda directamente a los servidores.»

**D6 · BAJA · s09-01 · «El Consorcio no tiene IPv6».**
El registro fija que no tiene **prefijo** IPv6 asignado (reg, «Direcciones públicas e IPv6», y §9.13); los equipos sí
tienen dirección de enlace local. El rótulo de pantalla ya lo dice bien («el Consorcio no tiene prefijo IPv6»).
Arreglo: «Cambiamos de familia. El Consorcio no tiene prefijo IPv6, así que esto pasa en otra red.»

**D7 · BAJA · `goal` de s12 · «pasa: DISCOVER, REQUEST, DECLINE, RELEASE, INFORM».**
La lección solo respalda que por un puerto que no es de confianza se descartan los mensajes de servidor a cliente
(`op3-m3.ts:261`; dosier `2026-11-26-op3-fuentes.md:376`). **Que REQUEST, DECLINE, RELEASE e INFORM «pasan» sin más no
lo dicen ni la lección ni el dosier**; el dosier añade que el conmutador filtra lo que no coincide con su tabla de
vínculos (`:377`). (Fuera del dosier, sin verificar aquí: hay implementaciones que comprueban RELEASE y DECLINE contra
esa tabla.) La respuesta de la pregunta 5 no cambia: el DISCOVER no es un mensaje de servidor.
Arreglo del rótulo: «de cliente a servidor · el DHCP-Trust no los frena: DISCOVER, REQUEST, DECLINE, RELEASE, INFORM» y
«de servidor a cliente · se tiran: OFFER, ACK, NAK».

### Preguntas: comprobación una a una

1. **Q1 (cómo se entera A).** Única correcta: el DHCPREQUEST que nombra a B (`op3-m3.ts:27`; dosier
   `2026-11-26-op3-fuentes.md:284`). El escenario pone a A en la misma subred, así que A recibe la petición por difusión:
   bien planteado. DECLINE, RELEASE y NAK de B a A no son defendibles. Leídos enteros: el check `op3-m3.ts:52-65` (NAK al
   cambiar de subred), `op3m3q2` (valor 4 de la opción 53), `op3s1` f3t2 (`op3s1.ts:462-480`, ordenar DORA con relay; su
   explicación dice de paso que el REQUEST «rechaza de paso las demás ofertas») y el laboratorio `opl3a`
   (`labs-op3.ts:76-81`, que lo explica en un tramo). Ninguno **pregunta** cómo se entera el servidor no elegido: el hecho
   sale en explicaciones, no como ítem. Vale.
2. **Q2 (opciones 58 y 59).** Única correcta, 14:00 (cálculo arriba). Leídos enteros `op3s1` f1t5 (`op3s1.ts:322-332`,
   REBINDING con valores por defecto, 7 h) y `op3s2` f4t3 (`op3s2.ts:601-611`, que dice que el ámbito **no** envía la 58
   ni la 59) y f4t4 (`:613-630`, afirmaciones sobre renovar): ninguno usa las opciones 58 y 59 con valores propios. Vale.
   Ver D2.
3. **Q3 (quién contesta en load balance).** Única correcta, el que asigna el hash (`op3-m3.ts:163`, `:202`). «Portátil
   nuevo» y «estado NORMAL» descartan el socio caído. Leídos enteros `op3s1` f3t3 (`op3s1.ts:481-492`, relay que solo
   apunta a DHCP1) y f3t4 (`:493-510`, afirmaciones; la b enuncia el reparto como hecho general): esta pregunta lo aplica
   a un cliente concreto con los dos servidores recibiendo la petición. Vale.
4. **Q4 (M = 0, O = 0).** Única correcta según la RFC 4861 §4.2 («no information is available via DHCPv6») y la lección
   (`op3-m3.ts:222`). La trampa es la respuesta del check vecino (`:243-257`, M = 0 y O = 1): es el caso contiguo, no una
   repetición, y funciona bien como trampa. Vale.
5. **Q5 (snooping).** Única correcta, el DISCOVER; OFFER, ACK y NAK son de servidor a cliente (`op3-m3.ts:261`). Es
   fácil, pero no tiene dos respuestas. Ver D7 para el rótulo posterior.

### Lo que está bien y no hay que tocar (dhcp-arcedo)

- Toda la línea de tiempo de s04 (4 h, 7 h, 16:00, RENEWING en unidifusión con la opción 54, REBINDING por difusión,
  vuelta a INIT, «con un pequeño margen aleatorio»).
- s02: 0.0.0.0:68 → 255.255.255.255:67, `yiaddr`, opción 54 en el REQUEST, «4 DECLINE · 5 ACK», «DORA, la norma no la
  usa».
- s06: `giaddr` = 10.20.10.1, la elección de ámbito por `giaddr` (2131 §4.3.1), respuesta al puerto 67 del relay,
  opción 82 que pone y quita el relay, `ip helper-address` como sintaxis de Cisco, «ámbito y reserva: términos de
  producto».
- s07: borrador draft-ietf-dhc-failover-12 caducado en 2003 y nunca RFC; RFC 3074 solo el reparto; 50:50, 5 %, TCP 647
  como valores de Microsoft; RFC 8156 solo DHCPv6; cada relay con dos destinos. Coincide con el reg §7c y con
  `op3-m3.ts:192-212`.
- s09 y s10: todo el DHCPv6 (ver arriba). s11: snooping como función de conmutador y SAVI-DHCP, RFC 7513, como
  equivalente; solo el troncal de confianza (como el check `op3-m3.ts:263-277`).
- Datos del Consorcio: 10.20.10.130 (dentro del ámbito), puerta 10.20.10.1, DNS .11 y .12, DHCP1 .21 y DHCP2 .22, ámbito
  .100–.250 con reserva .200, concesión de 8 h y load balance 50:50 por defecto de Microsoft: coinciden con
  `docs/superpowers/canon/arcedo.md:292-294`. Buscados `10.20.10.130`, `10.20.72.21`/`.22`, DHCP1 y «concesión» en todos
  los `video/*/narration.json` y `storyboard.json`: fuera de este vídeo solo salen en `hora-arcedo` (DHCP1 y DHCP2 como
  miembros del dominio que toman la hora por la jerarquía de Windows), que no choca porque este vídeo no dice de dónde
  toman la hora. (El laboratorio `opl3a` usa 10.20.10.137 para su portátil: dos ejemplos distintos en el mismo ámbito.)
- Las siete tarjetas son correctas tal como están.

---

## 2. `proxy-arcedo` (op3m5, R15, cápsula)

### Decisión sobre la pregunta 2 (cercanía a `op3m5q1`)

**Se queda, con dos retoques (P1 y P2). No usar la alternativa de la ficha.**

Por qué vale: `op3m5q1` (`src/data/opo/op3-m5.ts:264-277`) pide la **definición** («qué diferencia a un proxy directo de
uno inverso»), con opciones que son frases de definición. La pregunta 2 pide **clasificar un caso concreto del
Consorcio** con cuatro tipos de intermediario como opciones, y la trampa no es «el directo no lo configura el cliente»,
sino confundir «no he configurado nada» con «interceptación». Se contesta razonando quién ha puesto el equipo, no
recordando una frase. No es una paráfrasis.

Por qué no la alternativa («qué ve el proxy de una sesión HTTPS tras el CONNECT», `op3-m5.ts:57`): quedaría pegada al
check de la lección `op3-m5.ts:71-84` (qué envía primero el puesto con HTTPS: CONNECT y túnel), a la tarjeta de s04
(«HTTPS por el proxy: CONNECT y, después, túnel») y, sobre todo, a la pregunta 3 del propio vídeo, cuya trampa se
descarta justo con ese razonamiento («acuérdate del túnel, que el proxy no abre»). Dos de las tres preguntas
dependerían del mismo hecho.

La ficha da tres motivos de cercanía. Los contesto uno a uno:

- **Mismos tres intermediarios.** Sí, pero las opciones de `op3m5q1` no son los tipos sino frases (HTTP frente a HTTPS,
  la DMZ, «el directo no lo configura el cliente…»), y la pregunta 2 añade el túnel. No es el caso del precedente de op2
  (`revisiones/op2-exactitud-a.md:110-137`, R1, y `:290-298`, S4), donde la pregunta del vídeo tenía tres de las cuatro
  opciones del check, o la misma pareja de opciones con los papeles cambiados, y la explicación del check daba la
  respuesta palabra por palabra. Aquí ni las opciones ni la explicación de q1 (`op3-m5.ts:276`) contestan qué es este
  equipo concreto.
- **Misma trampa.** Comparten la idea (el de interceptación como distractor), pero en q1 la trampa es una definición
  equivocada del directo (`op3-m5.ts:271`); en la pregunta 2 es clasificar mal un caso porque el usuario «no ha
  configurado nada». Es la confusión que la lección señala como importante (`op3-m5.ts:36`, `:259`), y practicarla
  sobre un caso es lo que añade el vídeo. Con P1, la trampa queda además mejor separada.
- **La tarjeta de s05 resume la respuesta de q1.** Es verdad, pero el vídeo ya ha dicho esa idea en s04 (rótulos
  `forward`, `gateway` y `who`), y la lección la repite en su recuadro de examen (`op3-m5.ts:259`). Las tarjetas de toda
  la pista resumen lo que enseña la lección; quitarla no haría q1 más difícil. **La tarjeta se queda como está.**

Lo que sí sobra es el parecido de forma: las dos empiezan igual («Según la RFC 9110, …»). Ver P2.

Comprobado además: ningún supuesto de op3 trata proxy, PAC, WPAD, 802.1X, RADIUS, gateway ni interceptación (grep en
`src/data/opo/supuestos/op3s*.ts`, sin resultados); los que los mencionan (`op2s1`, `op4s1`, `op4s2`) los usan como datos
de contexto (`op2s1.ts:178-180`), no como decisiones sobre qué tipo de intermediario es un equipo. El laboratorio `opl3c`
trae averías del proxy (407, PAC trasladado, 504; `labs-op3.ts:232-244`), ninguna parecida a las tres preguntas. En los
demás vídeos, `capa7-arcedo` y `tls-arcedo` tratan los ADC como proxy inverso (etiquetas de su `video.json`) y ninguna de
sus preguntas pregunta qué intermediario son: la pregunta 2 es coherente con ellos.

### Hallazgos

**P1 · MEDIA · Q2, `trapWhy` y s05-03 · «a ese le desvía el tráfico la red» no separa bien en este escenario.**
En el Consorcio, el tráfico de quien abre la sede **sí** lo redirige la red: el encaminador reenvía el 443 de
`203.0.113.10` a la VIP del ADC (`docs/superpowers/canon/arcedo.md:357`; `src/data/opo/op4-m2.ts:32`). Un alumno que
conozca op4 puede argumentar que «la red desvía el tráfico» también aquí. La diferencia que dan la lección y el dosier
es **quién lo pone**: el de interceptación no lo elige nadie en el cliente y es típico de accesos públicos y
cortafuegos que capturan la navegación sin configurar el navegador (`op3-m5.ts:31`; dosier
`2026-11-26-op3-fuentes.md:573`); el gateway lo pone el dueño del servicio y se presenta como el servidor de origen
(`op3-m5.ts:29`, `:36`; dosier `:571`).
Arreglo: `trapWhy`: «El de interceptación lo pone la red de quien navega, no el dueño del servicio». Voz de s05-03
(misma longitud): «La interceptación tentaba, porque no ha configurado nada. Pero a ese lo pone la red de quien navega,
y este se presenta como la sede.»

**P2 · BAJA · Q2, `q` · mismo arranque que `op3m5q1`.**
Dice: «Según la RFC 9110, ¿qué intermediario es ese equipo?». `op3m5q1` empieza con «Según la RFC 9110, ¿qué diferencia…»
(`op3-m5.ts:267`).
Arreglo: `q`: «¿Qué tipo de intermediario es ese equipo?»; opción correcta: «Un gateway (RFC 9110), también llamado
proxy inverso». El resto de opciones, igual.

**P3 · BAJA · s06-04 · el orden de WPAD se salta el SLP.**
Dice: «Pregunta al servidor de direcciones y, si no, prueba nombres de su dominio…». El borrador ordena DHCP, luego SLP y
luego DNS (dosier §13, fila §4.1; `op3-m5.ts:144`). La pantalla lo pone bien («1 · DHCP · 2 · SLP · 3 · DNS»), así que
la voz solo simplifica; no es falso si se entiende «entre otras cosas», pero dicho así parece que tras el DHCP va el DNS.
Arreglo opcional (sin alargar): «Pregunta al servidor de direcciones y, más tarde, prueba nombres de su dominio, cada vez
más cortos.»

**P4 · BAJA · Q3, opción trampa · «Leer lo que esos equipos envían por HTTPS».**
Es falsa tal como se enseña (el TLS va de extremo a extremo, `op3-m5.ts:57`), pero quien controla el proxy al que manda
el PAC sí ve **a qué servidor** va cada conexión (la línea CONNECT lleva `host:puerto`) y todo lo que vaya sin cifrar.
Para que nadie pueda defender que «algo lee», mejor nombrar el contenido.
Arreglo: «Leer el contenido cifrado (HTTPS) de esos equipos». `trapWhy`, igual.

**P5 · BAJA · s06-07 · razón incompleta del Consorcio.**
Dice: «El Consorcio no lo usa, porque acabaría preguntando por un nombre de su zona pública, alojada fuera». La lección da
dos razones: no depender de esa búsqueda **ni de una opción DHCP sin asignar** (`op3-m5.ts:150`). No es falso (es una de
las dos), así que solo lo apunto; si sobra tiempo: «El Consorcio no lo usa: por DNS acabaría preguntando por un nombre de
su zona pública, alojada fuera.» (con los dos puntos, deja de presentarse como la única razón; mismas palabras).

### Preguntas: comprobación una a una

1. **Q1 (qué deja pasar el puerto antes de autenticarse).** Única correcta, solo EAPOL (`op3-m5.ts:203`; dosier §14,
   RFC 3580). «Comportamiento básico» deja fuera las excepciones de producto (VLAN de invitados, MAB) que cita la misma
   línea. RADIUS va entre autenticador y servidor (`op3-m5.ts:210-211`), así que la opción D cae. No repite el check
   `:241-254` (papel del conmutador) ni `op3m5q7`/`q8`. El gancho y s02 adelantan la respuesta, como reconoce la ficha:
   es aceptable porque la pregunta cambia de caso (un puesto que sí tiene cliente 802.1X).
2. **Q2 (sede electrónica desde casa).** Única correcta, gateway o proxy inverso: el ADC del Consorcio termina el TLS
   (certificados de `www` y `sede` instalados en la pareja), elige grupo por `Host` y es lo único que se ve desde
   Internet (reg, «Publicación y balanceadores»; `op4-m2.ts:21` cita la RFC 9110 §3.7). Directo y túnel no son
   defendibles. Ver P1 y P2.
3. **Q3 (WPAD desviado en otra red).** Única correcta, decidir por dónde sale la navegación (borrador §9;
   `op3-m5.ts:144`). «Que todos sus nombres resuelvan a ese servidor» y «cambiar la dirección del DHCP» caen porque solo se
   ha tocado el nombre `wpad`. Se contesta recordando s06-06, que lo dice treinta segundos antes, pero es la idea que el
   vídeo quiere fijar y no copia el enunciado. Ver P4.

### Lo que está bien y no hay que tocar (proxy-arcedo)

- 802.1X: edición 2020, «basado en puerto», EAPOL entre suplicante y autenticador y RADIUS entre autenticador y
  servidor, «peer en EAP», RADIUS del CPD en 10.20.72.60, Access-Accept con la VLAN 10 y Access-Reject que deja el
  puerto cerrado, «el autenticador no decide» (`op3-m5.ts:203-229`; dosier §14; reg §7c).
- Proxy: directo «lo elige el cliente, normalmente por configuración local», RFC 9110 §3.7; CONNECT
  `proveedor.example:443` y «200 · túnel abierto» (2xx, §6.4.1); túnel como retransmisor ciego; gateway «a.k.a. reverse
  proxy»; interceptación de la RFC 3040, «el transparente», entre comillas; «¿quién sabe que hay alguien en medio?».
- PAC: JavaScript, `FindProxyForURL(url, host)`, sin norma IETF, de Netscape; el contenido simplificado del PAC del
  Consorcio (DIRECT para nombres sin dominio, `.ad.arcedo.example` y `10.20.*`; lo demás, `PROXY 10.20.72.50:8080`);
  URL concreta en un servidor interno del Servicio de Informática y Comunicaciones.
- WPAD: draft-ietf-wrec-wpad-01, julio de 1999, caducado en enero de 2000 sin llegar a RFC; 252 en el rango de uso
  privado; ejemplo `wpad.development.foo.com` → `wpad.foo.com`; `wpad.ad.arcedo.example` y luego `wpad.arcedo.example`
  en la zona pública externa (`op3-m5.ts:150`).
- Las tres tarjetas son correctas. Proxy `10.20.72.50:8080`, RADIUS `10.20.72.60`, 802.1X en los puestos de la VLAN 10 y
  sin WPAD coinciden con `docs/superpowers/canon/arcedo.md:307-315` y con `op2s1.ts:178-180`; los ADC y la sede, con
  `arcedo.md:353-359`. El gancho va rotulado como supuesto y no inventa VLAN de invitados.
