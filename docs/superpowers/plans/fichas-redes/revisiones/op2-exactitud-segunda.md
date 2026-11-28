# Bloque op2 · segunda revisión de exactitud (solo lo cambiado en f3e2866c)

Alcance: `git diff 00fed442 f3e2866c -- video/ docs/superpowers/plans/fichas-redes/R0* R10*`, contrastado con
`src/data/opo/op2-m1..m5.ts`, el dosier `docs/superpowers/sources/2026-11-27-op2-fuentes.md`, el registro
`docs/superpowers/canon/arcedo.md`, los supuestos `src/data/opo/supuestos/op2s1.ts` y `op2s2.ts` y las preguntas
de todos los `video/*-arcedo`. Los cinco vídeos op2 del árbol de trabajo coinciden con `f3e2866c`.

Comprobado con script: longitudes de las preguntas nuevas dentro de los máximos del motor
(`video/engine/scripts/lib/narration.mjs:23-26`; el `trapWhy` de remoto P2 está justo en 90, el máximo) y la cuenta
de campus P3 (96 / (n−1)·10 ≤ 4 → n−1 ≥ 2,4 → n = 4; con 3: 3,2 sin fallo y 4,8 con uno caído).

No hay ningún **BLOQUEA**. Las cinco preguntas nuevas o cambiadas tienen una sola respuesta defendible y no repiten
checks, quiz, supuestos ni preguntas de otros vídeos.

---

## campus-arcedo (op2m1, R06)

### CA1 · BAJA · s04-fallo, `goal` `border`/`contain`: el esquema contradice la sede si no se rotula
El arreglo baja la frontera de capa 3 «de la distribución al conmutador de cada planta». La lección lo respalda
(«en la distribución, o incluso en el acceso», `src/data/opo/op2-m1.ts:68`), pero en la sede los conmutadores de
planta son de capa 2 (`op2-m1.ts:48`). La escena dice «esquema genérico», y solo el armario del final lleva «ejemplo
genérico, no la sede».
**Arreglo:** que el esquema de `stretch`…`contain` lleve desde el principio el rótulo «esquema genérico · no es la
sede». La voz no cambia.

Lo demás del arreglo está bien: «tres barrios, o sea, tres bloques de distribución», atribuido a «un fabricante»
(`op2-m1.ts:42`); «2 si se contara el CPD: sigue por debajo de 3» (`op2-m1.ts:48`, al pie de la letra); «el dominio
de fallo abarca los dos edificios»; «por criterio propio» en P3; «la capacidad hacia los puestos entre la de
subida» (`op2-m1.ts:183`); el 20:1 / 4:1 como ejemplos (`op2-m1.ts:206`). «Una planta se queda en esa planta»
encaja con el check de la lección (`op2-m1.ts:82`) y con la tarjeta de `s05-03`.

---

## ipsec-arcedo (op2m2, R07)

### IP1 · MEDIA · s08-claves, `goal` `ke`: «la reclave de la SA de IKE siempre lo lleva» no lo respaldan las fuentes
Es cierto según la RFC 7296 §1.3.2 (al reclavar la SA de IKE, el KE es obligatorio), pero ni la lección
(`op2-m2.ts:162`) ni el dosier (§4.1 y §4.2, `2026-11-27-op2-fuentes.md:139-155`) lo dicen. Lo único que dicen del
KE es que en CREATE_CHILD_SA es opcional (MAY) y da PFS adicional a la SA hija.
**Arreglo:** quitar ese añadido y dejar el rótulo así: «SA hijas siguientes: PFS adicional solo si CREATE_CHILD_SA
lleva KE (un DH nuevo)». Si se quiere conservar, hay que añadir antes la fila de la RFC 7296 §1.3.2 al dosier y a la
lección.

### IP2 · BAJA · s10-galibo, `goal` (rótulo sin cue): el reparto fabricante/administrador
El rótulo dice «orden · del fabricante · valor · del administrador, con una cuenta como esta». La lección dice que
«el valor concreto que se configure, y el comando, son del fabricante y del administrador» (`op2-m2.ts:248`), y el
supuesto op2s2 dice «cuya orden y valor exacto dependen del fabricante» (`op2s2.ts:774`). Si se separan, el valor
parece cosa solo del administrador.
**Arreglo:** «valor y orden · del fabricante y del administrador · tope de esta cuenta: 1395 con NAT-T».

### IP3 · BAJA · s09-p4, `s09-03`: «las claves que se roben mañana» sin decir cuáles
La tarjeta ya se corrigió («Robar las claves de larga duración no abre lo grabado»), pero la voz deja «las claves»
sin más. Según la propia lección (`op2-m2.ts:162`), quien robe las claves de la SA de IKE sí podría derivar las de
las SA hijas que no tienen KE. Así que la frase solo es cierta para las claves de larga duración.
**Arreglo (+2 palabras):** «{rule-d}Lo grabado hoy no se abre robando mañana las claves de larga duración.»

### IP4 · BAJA · s11-p5, `s11-01`: «La última va de ese margen»
Justo antes, `s10-08` habla del MSS. Los 34–37 octetos a los que se refiere «ese margen» salieron tres segmentos
antes (`s10-05`), así que «ese margen» puede entenderse como el del MSS.
**Arreglo (misma duración):** «{q5}La última vuelve a lo que añade ESP. Con el mismo algoritmo, …».

Lo demás del arreglo está bien: el hash de NAT_DETECTION con «los SPI de IKE, la IP y el puerto» (dosier `:178`);
el Diffie-Hellman explicado en llano y partido en `s06-02`/`s06-03`; «equipos finales» en el modo transporte
(`op2-m2.ts:64`, «entre dos hosts»); «valores por defecto» de vida y «política local o del fabricante»
(`op2-m2.ts:35`); el `why` de P4 («Todas las SA salen de un Diffie-Hellman efímero»), que es coherente con «todas
aprovechan el DH de IKE_SA_INIT»; la tarjeta «PFS adicional en cada SA hija»; la trampa de P3 («empezar de cero
toca cuando falla la autenticación», `op2-m2.ts:112`), y la promesa nueva, que casa con s10. Quitar la frase del
fabricante en `s10-08` no deja nada falso, porque la pantalla lo conserva.

---

## mpls-sara-arcedo (op2m5, R10)

Nada que objetar. Comprobado: el atajo PHP de `s06-06` y la trampa nueva de P3 («las dos que dejó el primer P»,
que es la opción 0, «480 encima de la 35»); el split horizon de `s08-04` («no vuelve a salir por otro enlace de la
malla»), que es correcto en VPLS; el nuevo `trapWhy` de P4; el artículo 13 del RD 4/2010 (`op2-m5.ts:17`); «PE de
entrada / PE de salida» en lugar de PE1/PE2, que es coherente con P2 y P3. Quitar «que el Consorcio no tiene» en
`s08-03` no introduce ningún error, porque el registro (`arcedo.md:488`) y la escena siguen tratando VPLS como otra
red.

---

## remoto-arcedo (op2m3, R08)

Nada que objetar.

- **P2 (nueva)**, «¿Cómo se corta esa conexión?», con respuesta «La termina el PEP, por orden del administrador de
  políticas»: es exacta según la SP 800-207 §3 (dosier `:355`; `op2-m3.ts:199`). El PE decide y lo registra, el PA
  ejecuta dando órdenes al PEP, y el PEP termina la conexión. La opción del agente («por su cuenta, sin orden de
  nadie») no es defendible aunque el agente pueda formar parte del PEP, porque la condición la hace falsa. No repite
  el check de `op2-m3.ts:218-230` (ese pregunta quién decide; aquí la trampa es justo su respuesta) ni el quiz.
- **P3 (cambiada)**: una sola respuesta. La pasarela de Escritorio remoto también sería «un único equipo
  intermedio», pero eso no crea una segunda opción correcta, porque es la misma idea. No repite el check de puertos
  (`op2-m3.ts:254-266`) ni ninguna decisión de op2s1/op2s2.
- **El resto**: `{radio}` («la wifi o los datos móviles pueden abrir otra puerta») está respaldado
  (`op2-m3.ts:111`, `:177`). «Ni lo nombra» se refiere al túnel dividido de `s02-05` y concuerda con
  `op2-m3.ts:113`. La tarjeta de postura concuerda con `op2-m3.ts:177`. «En el Consorcio no consta ninguno»
  concuerda con `op2-m3.ts:252`. El `trapWhy` de P1 sobre MOBIKE es fiel a la SP 800-77r1 §7.2.4.2 (dosier `:306`).
  Se pierde el matiz «lo más seguro es desactivarlo si no hace falta», pero en una línea es aceptable.

---

## sdwan-arcedo (op2m4, R09)

### SD1 · BAJA · s06-control, `s06-04`: «en quién confía» cambia lo que deja la lección al fabricante
La lección deja al fabricante «cómo se identifica el equipo … cómo confía en el controlador» (`op2-m4.ts:133`), es
decir, el cómo. En cambio, «en quién confía» sugiere que el fabricante elige de quién fiarse, y ese es el
controlador. Además, la respuesta de P3 (`s07-02` y la opción 1) dice «cómo llega a fiarse del controlador».
**Arreglo (misma duración):** «… Cómo se presenta y cómo llega a fiarse del controlador, lo decide cada fabricante.»

Lo demás del arreglo está bien:

- **P1 (nueva)**, «¿Quién gestiona esa red de túneles?», con respuesta «La organización, o el proveedor que le presta
  la SD-WAN»: está al pie de la letra en `op2-m4.ts:54`. La opción del operador del MPLS falla por la razón que da
  («porque los túneles cruzan su red»), aunque un operador pudiera ser también el proveedor de la SD-WAN. Ya no
  coincide con ipsec P2 y no repite el check ni el quiz q3, que preguntan otra cosa.
- **P2 (nueva)**, «¿Está usando la salida directa?», con respuesta «No, sale a Internet en la central…»: coincide
  con la definición de la RFC 10090 (`op2-m4.ts:110`). Hay dos opciones que dicen «No», pero la D da una razón
  falsa, así que solo hay una defendible. El enunciado dice dónde sale el tráfico, lo cual es inevitable: lo que se
  evalúa es la definición.
- **P3 (nueva)**, «¿Qué parte de ese arranque depende de cada fabricante?»: la respalda `op2-m4.ts:133`. Las otras
  tres opciones son de la RFC 10090: canal seguro, ZTP y plano lógicamente centralizado (dosier `:389-390`). La
  tarjeta de `s07-03` y `rule-c` siguen siendo coherentes con la trampa. La respuesta se oye unos 20 s antes
  (`s06-04`), lo cual es aceptable porque es repaso dentro del vídeo.
- **El resto**: la saca «si va cerrada»; «sistema lógico» y «lógicamente centralizado, puede estar repartido»
  (`op2-m4.ts:74`); «la sede central» y «propia oficina» en el rótulo de INTERNET-BREAKOUT; la tabla «quién define
  qué», que queda solo en pantalla; el umbral «lo pone la política de cada organización», que concuerda con la
  tarjeta de `s04-05` y con el rótulo, que conserva al fabricante.

---

## Resumen para el escritor

| Vídeo | Hallazgo | Gravedad |
|---|---|---|
| ipsec | IP1 · quitar «la reclave de la SA de IKE siempre lo lleva» del rótulo `ke` (o añadirlo antes al dosier) | MEDIA |
| campus | CA1 · rótulo «esquema genérico · no es la sede» en s04 | BAJA |
| ipsec | IP2 · rótulo del MSS: «del fabricante y del administrador» | BAJA |
| ipsec | IP3 · `s09-03`: «claves de larga duración» | BAJA |
| ipsec | IP4 · `s11-01`: «vuelve a lo que añade ESP» | BAJA |
| sdwan | SD1 · `s06-04`: «cómo llega a fiarse del controlador» | BAJA |
| mpls-sara, remoto | nada que objetar | — |
