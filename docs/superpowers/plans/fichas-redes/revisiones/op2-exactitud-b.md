# Revisión de exactitud · op2 (b): `ipsec-arcedo` (R07, op2m2) y `mpls-sara-arcedo` (R10, op2m5)

Revisor de exactitud, 2026-11-28. Solo lectura. Contrastado con `src/data/opo/op2-m2.ts`, `src/data/opo/op2-m5.ts`,
el dosier `docs/superpowers/sources/2026-11-27-op2-fuentes.md` (abajo, «dosier»), el registro
`docs/superpowers/canon/arcedo.md` (§7e, §9.52–53, §9.62), `src/data/opo/labs-op2.ts` y los supuestos
`src/data/opo/supuestos/op2s1.ts` / `op2s2.ts`. Las líneas de la lección son las del árbol de trabajo de
`opo-guiones` a esta fecha.

**Resultado:** ningún hallazgo BLOQUEA en ninguno de los dos vídeos. Las diez preguntas tienen una sola respuesta
defendible y los cálculos cuadran. Hay un MEDIA en cada vídeo y varios BAJA de precisión.

**Cálculos rehechos con script** (`node -e`, 2026-11-28; ESP con AES-GCM-16 = IV 8 + ICV 16 + SPI 4 + secuencia 4 +
longitud del relleno 1 + Next Header 1 + relleno para que datos + 2 sean múltiplo de 4):

- Con margen (37): 1500 − 20 − 37 = **1443**, MSS **1403**; con NAT-T **1435**, MSS **1395**. Coincide con
  `op2-m2.ts:229-237` y con s10.
- Cuenta exacta: paquete interior máximo **1446** / **1438**, MSS **1406** / **1398**. Coincide con `op2-m2.ts:239-241`.
- La sobrecarga solo toma los valores {34, 35, 36, 37}, y solo cambia el relleno (pregunta 5 bien). Un interior de
  1500 lleva 2 de relleno: 1500 + 36 + 28 = **1564** (`op2-m2.ts:244`).
- RD = 2 + 6 = 8 bytes; VPN-IPv4 = 8 + 4 = 12 (`op2-m5.ts:56`). Pregunta 3 de mpls: sin atajo llega [480][35]; con
  *penultimate hop popping*, [35].

---

## 1. `ipsec-arcedo` (op2m2, R07)

### Hallazgos

**1. MEDIA · s08-06, tarjeta `ke`: «PFS en cada reclave: un Diffie-Hellman nuevo (KE)».**
Choca con lo que el propio vídeo enseña. s08-05 define el PFS como protección frente al robo de las claves de larga
duración, y la pregunta 4 (s09) concluye que las SA hijas *sin* Diffie-Hellman propio también están protegidas por
el DH del arranque. Así que decir que sin KE no hay «PFS» en la reclave contradice la pregunta 4. La lección dice
«PFS **adicional**» (`op2-m2.ts:162`, «Las siguientes solo tienen PFS adicional si la petición de CREATE_CHILD_SA
lleva un KE»; quiz `op2m2q4`, «no tiene PFS adicional»; dosier :140 y :156). Además, la reclave de la propia SA de IKE
siempre lleva KE: la tarjeta solo vale para las SA hijas.
Arreglo: tarjeta → «SA hija nueva con PFS propio: la petición lleva un DH nuevo (KE)» (48 car.) o «PFS adicional en
cada SA hija: un Diffie-Hellman nuevo (KE)». La voz de s08-06 está bien («si quieres que cada reclave tenga el suyo»),
pero mejor «si quieres que cada SA hija nueva tenga el suyo», por lo mismo de la SA de IKE.

**2. BAJA · s09-01, `why` de la pregunta 4: «Todas las SA se apoyan en el Diffie-Hellman del arranque, que esas
claves no rehacen».**
Pasa a ser inexacto en cuanto se reclava la SA de IKE, porque entonces entra un DH nuevo (dosier :153, la SA de IKE
reclavada hereda las SA hijas). La respuesta marcada (A) es la única correcta. Lo que hay que retocar es la
justificación.
Arreglo: «Todas las SA salen de un Diffie-Hellman efímero, que esas claves no rehacen» (55 car.).

**3. BAJA · s08-04, voz `vendor`: «Los valores, eso sí, los pone cada fabricante»; `goal` s08: «valores de vida · los
pone cada fabricante, no una RFC».**
La lección dice «es política local y, en los productos, cosa de cada fabricante» (`op2-m2.ts:35`, final). Los
fabricantes ponen los valores *por defecto*. El valor que se usa lo configura quien administra el equipo, y el quiz
`op2m2q5` dice «política local o del fabricante».
Arreglo voz: «Los valores, eso sí, no los fija ninguna norma: los pone cada fabricante o quien administra el
equipo.» Si alarga demasiado: «Los valores por defecto, eso sí, los pone cada fabricante.» Rótulo: «valores de vida
· política local o del fabricante, no una RFC».

**4. BAJA · s10-08, voz `vendor2`: «El valor concreto y la orden, los pone cada fabricante».**
Pasa lo mismo. La lección dice «el valor concreto que se configure, y el comando, son **del fabricante y del
administrador**» (`op2-m2.ts:248`). El tope sale de la cuenta (1395 con NAT-T), no del fabricante.
Arreglo: «La orden es cosa de cada fabricante, y el valor lo decide quien administra, con una cuenta como esta.» O,
más corto: «La orden y el valor que se ponga dependen del fabricante y de quien administra.» Rótulo `vendor2`:
«orden · del fabricante · valor · del administrador».

**5. BAJA · s04-06, voz `transport`: «es el típico entre dos equipos».**
Los encaminadores también son «equipos», y el vídeo acaba de decir que entre dos encaminadores va el modo túnel.
La lección y la RFC dicen «entre dos **hosts**» (`op2-m2.ts:64`; dosier :60). El rótulo ya dice «hosts».
Arreglo: «… y es el típico entre dos ordenadores que hablan directamente.» O «entre dos equipos finales».

**6. BAJA · s07-03, voz `trap-3`: «eso pasa cuando falla la identidad».**
Lo que falla es la autenticación (`AUTHENTICATION_FAILED`, `op2-m2.ts:112`; dosier :137). La identidad se envía
bien: lo que no se demuestra es que sea quien dice.
Arreglo: «… pero eso pasa cuando falla la autenticación.»

**7. BAJA · `goal` s06, rótulo de detección: «un hash de IP y puerto».**
El resumen incluye también los SPI de IKE (`op2-m2.ts:142`; `op2s2` f1t3 lo pone en una opción correcta).
Arreglo: «un hash de los SPI de IKE, la IP y el puerto». La voz de s06-05 («un resumen de las direcciones y puertos
que ve») es una simplificación aceptable y no hace falta tocarla.

**8. BAJA · s09-03, tarjeta `rule-d`: «PFS: lo grabado hoy no se abre con las claves de mañana».**
«Las claves de mañana» se puede entender como las claves de sesión futuras, que es otra cosa. Lo que se roba son
las claves de larga duración.
Arreglo: «PFS: robar mañana las claves de larga duración no abre lo de hoy» (≈58 car.). Si no cabe, se deja como
está: el contexto inmediato lo aclara.

**9. BAJA (nota, sin arreglo obligatorio) · pregunta 3 frente a `op2s2` f2t1.**
La pregunta no repite la decisión f2t1, cuya clave es la opción c, el fallo en IKE_SA_INIT. Pero su explicación
dice literalmente «si falla solo la SA hija en IKE_AUTH, la SA IKE se crea igual»
(`supuestos/op2s2.ts:635`, `explain`), que es justo la regla de la pregunta 3. La ficha ya lo justifica como el
caso contrario. Lo dejo anotado para que el escritor lo sepa, y no pido que se cambie.

### Comprobado y correcto (no tocar)

- Pregunta 1 (SPI lo elige el receptor): `op2-m2.ts:35`, RFC 4303 §2.1. La única correcta es B. C y D no tienen
  apoyo. Tampoco repite el check `:47-60`.
- Pregunta 2 (modo túnel, sin NAT, solo se ven los extremos): `op2-m2.ts:64`. La única correcta es B. El supuesto
  «sin NAT» casa con la lección, que dibuja ese mismo par 198.51.100.31 → 203.0.113.10. Con el NAT supuesto de
  `opl2a` (`labs-op2.ts:54`), la pública que se ve también es 198.51.100.31, así que no hay contradicción con el
  registro (§9.53).
- Pregunta 3 (falla la SA hija → queda la SA de IKE): `op2-m2.ts:112`, dosier :137. La opción D no existe, porque
  IKE crea las SA por pares.
- Pregunta 4 (DH efímero): `op2-m2.ts:162`. La trampa C es exactamente el matiz de la lección. Con clave
  precompartida o con firmas da lo mismo, porque las claves de larga duración solo autentican.
- Pregunta 5 (solo varía el relleno, 34–37): RFC 4106 §7, `op2-m2.ts:223`, dosier :111. El IV (8) y el ICV (16)
  son fijos con GCM-16.
- SA simplex y en pares, SAD buscada por SPI, ESP 50 / AH 51, AH no cruza NAT, modo túnel obligatorio con pasarela
  «salvo dos excepciones», IKEv2 por UDP 500, cuatro mensajes (seis con COOKIE), primera SA hija en IKE_AUTH, paso
  al 4500 desde el mensaje 3 «nunca encapsular en el 500», Non-ESP Marker, vida en tiempo/bytes que no se negocia,
  reclava el de vida más corta, reclave nueva-antes-de-borrar, ICMP 3/4 con Next-Hop MTU, agujero negro, MSS
  clamping solo TCP y el «hack» de la RFC 4459.
- No contradice ningún dato del Consorcio (§7e): 198.51.100.31 = 10.20.8.0/24 y la sede en 203.0.113.10.
- Ninguna pregunta repite un check, el quiz ni una decisión de `op2s1` / `op2s2` (revisados todos los `prompt`).

---

## 2. `mpls-sara-arcedo` (op2m5, R10)

### Lo que se pidió comprobar en especial: split horizon y la difusión que entra desde una sede

**La deducción es correcta, y además la respalda el texto de la propia RFC, no solo un razonamiento.** RFC 4762
§4.1, «Flooding and Forwarding» (leída en rfc-editor.org, 2026-11-28): las tramas de difusión, multidifusión y
unicast desconocido «are flooded over the corresponding PWs to all PE nodes participating in the VPLS, as well as to
all ACs». §4.4: un PE «MUST NOT forward traffic from one PW to another in the same VPLS mesh». Juntando las dos:
lo que entra por el circuito de una sede se inunda a todos los PE, y cada PE lo entrega a sus sedes. El split
horizon solo impide que un PE lo reenvíe de un pseudocable a otro. Por tanto la trampa B («split horizon impide que
la difusión cruce entre PE») es falsa, y la clave A es la única correcta.

Hueco de fuente: la §4.1 **no está en el dosier** (que solo recoge §4.4, dosier :443) ni en la lección (`:164` solo
da la regla de split horizon y `:187` el dominio único). Propuesta, que no bloquea: en la ficha R10, sustituir la nota
«Deducción mía» por «RFC 4762 §4.1: lo que llega por un circuito de acceso se inunda por todos los pseudocables y a
todos los circuitos de acceso; §4.4: nunca de un pseudocable a otro», y pedir al dueño del dosier que añada una fila
§4.1 en la §12.2.

### Hallazgos

**1. MEDIA · s09-01, `trapWhy` de la pregunta 4: «Split horizon evita bucles dentro de la malla del operador, no
frena la difusión».**
«No frena la difusión» va demasiado lejos. El split horizon sí frena una parte de la inundación, la que iría de un
pseudocable a otro (RFC 4762 §4.4; `op2-m5.ts:164`). Lo que no hace es impedir que la difusión llegue a las demás
sedes. Un alumno que sepa la regla puede ver el `trapWhy` como incorrecto.
Arreglo: «Split horizon evita bucles en la malla, pero no impide que la difusión llegue a las otras sedes» (≈78 car.,
dentro del margen de los `trapWhy` de la tanda). La voz de s09-03 («No frena lo que entra desde una sede») sí es
exacta y se queda.

**2. BAJA · s08-04, voz `split`: «Lo que llega por un enlace de la malla no sale por otro.»**
«Por otro» se puede oír como «por ningún otro enlace», incluidos los de las sedes, y entonces parecería que el
split horizon corta la difusión hacia las sedes, que es justo la confusión que castiga la pregunta 4.
Arreglo: «Lo que llega por un enlace de la malla no vuelve a salir por otro enlace de la malla.» (+4 palabras; si
hay que compensar, quitar «que el Consorcio no tiene» de s08-03, porque ya lo dice el rótulo fijo de la escena).

**3. BAJA · s02-04, voz `peer`: «el CE habla de rutas solo con su PE, no con las otras sedes».**
«Solo con su PE» es falso tal cual: el CE de la sede puede hablar de rutas con los encaminadores de su propia red,
y un CE puede unirse a más de un PE (`op2-m5.ts:34`, «unidos a uno o más PE»; `:206`). La RFC dice que el CE es par
del PE y no de los CE de otras sedes (`:38`; dosier :425).
Arreglo: «Así que el CE habla de rutas con su PE, no con los encaminadores de las otras sedes.»

**4. BAJA · s11-03, voz `rule-e`: «Pero ir por una red propia no es ir cifrado.»**
Para un proveedor de acceso, la red del operador por la que va la Red SARA no es «propia». La trampa A habla de una
red «que solo usan administraciones».
Arreglo: «Pero que la red sea solo de administraciones no la hace cifrada.» Y el rótulo de s11, «una red propia no
es una red cifrada» → «una red reservada no es una red cifrada».

**5. BAJA · s04-02, voz `vrf`: «una tabla aparte por cliente».**
Es aceptable (la tabla de la lección `:41-47` dice «Una VRF por cliente conectado»). Lo anoto solo porque la RFC
habla de una VRF por sede/VPN (`:52`). No hace falta cambiarlo.

### Comprobado y correcto (no tocar)

- Pregunta 1: «un conmutador de capa 2 entre CE y PE no es un CE» (`op2-m5.ts:34`; dosier :424, RFC 4364 §1.2). C es
  la única correcta. Va rotulado como supuesto porque el canon no fija el circuito de acceso.
- Pregunta 2: el circuito decide la VRF (`:52`; RFC 4364 §3). El paquete del CE no lleva RD (`:56`). B es la única
  correcta.
- Pregunta 3: con *penultimate hop popping* llega solo la interior (`:90`, `:106`; dosier :432). Etiquetas nuevas
  (210/480/35) que no chocan con 304/72/511. D es la única correcta. La atribución del rótulo a «RFC 4364 §5» vale
  como sitio donde la 4364 lo menciona.
- Pregunta 4: ver arriba. A es la única correcta.
- Pregunta 5: NTI 2011 §III.1, «todo el tráfico que pasa por el operador va cifrado en túneles» (`:285`; dosier :490).
  B es la única correcta. En s10 el «tráfico cifrado» del PAe no sale, así que no se destripa.
- CE/PE/P y circuito de acceso, «is NOT an overlay» (§1.2), P sin información de VPN (§1.5), direcciones solapadas
  (§1.3), RD de 8 bytes / VPN-IPv4 de 12, RD frente a Route Target, Export/Import Targets, etiqueta interior
  asignada por el PE de salida, VPLS 4761/4762 con aprendizaje en el plano de datos, EVPN por BGP en el plano de
  control y All-Active, el dominio único de difusión marcado como razonamiento de diseño.
- Red SARA: art. 13 del Real Decreto 4/2010 (uso preferente, «La Red SARA prestará…»), NTI de 19-7-2011, PAS
  (ministerios, comunidades y ciudades autónomas, órganos constitucionales), área de conexión como punto único en
  DMZ, entidades locales por el PAS de su comunidad (§II.3 y §II.4). El condicional «si el Consorcio se tratara como
  entidad local» respeta `:292` y el registro. «Real Decreto» nunca se abrevia como «RD».
- Ninguna pregunta repite un check, el quiz (`op2m5q1`–`q8`), `opl2b` ni una decisión de `op2s1` / `op2s2`.
- No contradice el registro: WAN principal de capa 3 sobre MPLS y respaldo IPsec («en esta VPN no hay túneles entre
  sedes»), PE1 de la oficina y PE2 de la sede.
