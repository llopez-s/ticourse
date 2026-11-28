# Revisión de exactitud · op4, segunda pasada (solo lo cambiado)

Revisor de exactitud, 2026-11-28. Alcance: `git diff f3e2866c f6b039bf -- video/ docs/superpowers/plans/fichas-redes/R1*
docs/superpowers/plans/fichas-redes/R20*`, contrastado con `src/data/opo/op4-m1..m5.ts`, `op4-cards.ts`,
`supuestos/op4s1.ts` y `op4s2.ts`, el dosier `docs/superpowers/sources/2026-11-27-op4-fuentes.md` y el registro
`docs/superpowers/canon/arcedo.md`. Solo lectura.

**Resumen:** ningún BLOQUEA. Todas las preguntas cambiadas siguen teniendo una sola respuesta defendible. Hay dos MEDIA
nuevos introducidos por los arreglos: una frase falsa en nueves s09-03 y una correcta de capa7 P2 que se puede elegir
repitiendo el enunciado. El resto son BAJA.

## Cifras rehechas con un script (node, en el scratchpad del revisor)

| Cuenta | Resultado | ¿Cuadra? |
|---|---|---|
| nueves P3: 0,999 × (1 − 0,001²) | 99,899900 %; sin doblar 99,8001 %; pareja sola 99,9999 %; media pareja/encaminador 99,94995 % (el distractor «99,95 %», ahora sin ceros, no es defendible: la correcta redondea a 99,90 %) | Sí |
| nueves P2: 4000/4002, 2000/2001, 2000/2002 | 0,99950025 = 0,99950025; hoy 0,99900 | Sí |
| nueves P5: 3 > 5/2, 2 > 5/2 | verdadero, falso | Sí |
| capa4 P2 (`first`, 4 × 100, 150 desde cero) | [100, 50, 0, 0]; reparto igual 37,5 | Sí, única la B |
| capa4 goal `hashcatch`, módulo de 3 a 4 | se mueve 0,75 = (N−1)/N con N = 4; HRW 1/N = 0,25 (`op4-m2.ts:336`) | Sí |
| capa7 P3, módulo de 2 a 3 | 0,667 («muchos») | Sí |
| salud (2 s, fall 3, rise 2) | salida entre 4 y 6 s; vuelta entre 2 y 4 s → «como mucho cuatro» correcto | Sí |

---

## nueves-arcedo (R16, op4m1)

### 1. MEDIA · s09-03 · «Con fuente propia, cada uno aguanta que se rompa la suya»

- **Dice** que cada servidor aguanta que se rompa su propia fuente. Es falso: un servidor con una sola fuente se apaga si
  esa fuente se rompe. Lo que se gana con fuentes separadas es que la avería de una no apaga **a los dos**; el `trapWhy`
  de la pregunta 4 lo dice bien («Fuente propia, pero la misma sala: un corte de luz los apaga a la vez»). Error nuevo,
  introducido al aplicar la naturalidad.
- **Fuente:** `op4-m1.ts:114` (fallos independientes frente a causa común).
- **Arreglo** (misma longitud):
  > «{trap-4}Con fuente propia, si se rompe una, el otro sigue, pero los dos están en la misma sala. {backup}En el
  > Consorcio, compartir edificio se quitaría con un CPD de respaldo en otro, y hoy no lo tiene.»

### 2. BAJA · s08-03 · concordancia

- «Casi todo **el tiempo parado la** ponen la línea y el encaminador» → «Casi todo el tiempo parado **lo** ponen la línea y
  el encaminador, que no están doblados.» El dato es correcto (≈ 1051 de ≈ 1104 min, script de la primera pasada).

### 3. BAJA · s05-01 · «¿Cuál gana?» con una respuesta de empate

- La voz pregunta «¿Cuál gana?», que da por hecho que gana una; la correcta es «Las dos dejan la misma». El panel pregunta
  otra cosa («¿Cuál deja más disponibilidad?»). No hay dos respuestas, pero la voz empuja a descartar el empate.
- **Arreglo:** «…lo hace volver en una hora. ¿Cuál deja más disponibilidad?» (+2 palabras), como el panel.

### 4. BAJA · s02-04 · se perdió «qué año»

- Antes: «di siempre con qué año y qué mes trabaja»; ahora: «di siempre si cuentas por año o por mes». La lección pide
  también decir la longitud del año (365 o 365,25 días; el `goal` de s02 lo rotula con el 0,07 %), y la pregunta 1 la
  fija en el panel («año de 365 días»). No es falso; queda corto.
- **Arreglo opcional** (+3): «Así que, cuando des una cifra, di siempre la base: por año o por mes, y de cuántos días.»

### 5. BAJA · s10-04 / s10-05 · «se ha ido» y luego «ha muerto»; «esa dirección» sin referente cercano

- s10-04 pregunta si el compañero «se ha ido» y s10-05 sigue con «Si decide que **ha muerto**, se queda con **esa**
  dirección». La dirección se nombró cuatro frases antes (s10-01).
- **Arreglo:** «{take}Si decide que se ha ido, se queda con la dirección del servicio.» (+1).

**Bien en nueves (lo cambiado):** P3 con «99,95 %»; s03-03 y s05-03 (la trampa ya no dice que doblar el MTBF «no es
más»: `op4-cards.ts:7`); `trapWhy` de P2 y P5; s11-03; s06-05 con «en paralelo»; s08-02 «sede central»
(`arcedo.md:50`); s08-05 con «o una avería de la línea» (`op4-m1.ts:114`); s08-06 sin la coletilla; s10-06/07 (quórum
y testigo, sin el «normalmente» de Microsoft, cubierto por el panel de P5); s10-08 «cómo se evita depende de su
fabricante» (`op4-m1.ts:227`); `goal` de s10 (testigo como tercer voto, sin testigo en la pareja del Consorcio).

---

## capa4-arcedo (R17, op4m2)

**Nada que objetar.** Comprobado:

- P2: el escenario con el `first` de HAProxy, «máximo 100» (= `maxconn`) y «partiendo de cero» coincide con
  `op4-m2.ts:58` y deja una sola correcta (script). La voz no dice «partiendo de cero», pero el panel sí; no se
  contradicen.
- P1: la voz dice «según el peso» y el panel «por turno con pesos»; la correcta («Todas a A») no depende del algoritmo.
- La tarjeta pasa de s04-05 (hash) a s04-02 («Por turno se reparten conexiones, no trabajo»): cierta (`op4-m2.ts:53`),
  sigue habiendo una por escena, y así el *hash* deja de tener tarjeta en capa4 y en capa7 (P3) es nuevo.
- `goal` s04 `hashcatch`: «módulo N: (N−1)/N · HRW: solo 1/N (RFC 2991) · NGINX con consistent: solo unas pocas» separa
  bien estándar y fabricante (`op4-m2.ts:56`, `:336`).
- `goal` s06: «el ADC hace de proxy completo en capa 7» coincide con `arcedo.md:367`, `:373-374`. s06-04 «tiene que
  pasar» y s06-07 «ninguna dirección IP» (`op4-m2.ts:98`, `:104-106`).
- s01-02/03, s02-04, s06-01, s06-03, s06-06, s07-01, s08-03: nada falso ni incoherente con lo de alrededor.

---

## capa7-arcedo (R18, op4m3)

### 1. MEDIA · P2 · la correcta nueva se elige repitiendo el enunciado

- **Dice:** correcta «El servidor recibe delante de los datos algo que no espera ni entiende». El enunciado dice que en
  los servidores «nadie lo ha activado», y s04-05 que la etiqueta va «al principio de cada conexión»: la opción es casi
  una paráfrasis de los dos y no dice qué **pasa con las conexiones**, que es lo que se pregunta. Frente a la A y la D
  (claramente falsas) y la B (que también empieza por «no la entiende»), es la opción «segura» que elige quien no sabe.
  Sigue siendo la única correcta (`op4-m3.ts:148`), así que no bloquea.
- **Arreglo** (que diga la consecuencia sin calcar la lección):
  - opción 2: «El servidor la lee como parte de los datos, y lo que recibe no tiene sentido»
  - `why`, sin cambios; s05-02 sigue valiendo («…algo que no espera, y lo toma por basura»).
  - Opción B, para que no compartan arranque: «El servidor la reconoce, la salta y sigue con la IP del balanceador»
    (sigue falsa: el receptor no autodetecta, especificación §5, `op4-m3.ts:148`).

### 2. BAJA · tarjeta de s07-03 · «Hash de la IP: un servidor más rompe sesiones en memoria»

- Vale solo para el *hash* simple (módulo N); con *hash* consistente se mueven pocos (`op4-m2.ts:56`). El enunciado dice
  «hash simple», la tarjeta no, y la tarjeta se ve sola.
- **Arreglo:** «Hash simple de la IP: un servidor más rompe sesiones en memoria».

### 3. BAJA · `goal` de s04 · Forwarded como principal y la demostración con X-Forwarded-For

- Ahora el ADC aparece con `Forwarded` y X-Forwarded-For «en su lugar» (bien, `arcedo.md` §7d), pero la escena de la
  línea falsa usa X-Forwarded-For y resalta «la última, la que añadió el ADC», lo que solo vale en la variante XFF.
- **Arreglo:** «…se resalta la última, la que añadió el ADC **en la variante con X-Forwarded-For**…».
- Informativo: la línea falsa «X-Forwarded-For: 198.51.100.200, 192.0.2.43» y la dirección que se resalta son el
  enunciado y la respuesta del check `op4-m3.ts:112`. No es una pregunta del vídeo y ya estaba antes, pero si se quiere
  no regalar el check, cambiar la dirección falsa (p. ej. 198.51.100.77) no cuesta nada.

### 4. BAJA (informativo) · P3 frente al quiz de op4m2

- s07-03 dice ahora que la cuenta «es la de la lección anterior». La pregunta se parece al quiz `op4-m2.ts:327` (hash de
  la IP sin `consistent`, se añade un servidor, se reasigna la mayoría). No es el quiz de **esta** lección y añade lo
  nuevo (sesiones en memoria, volver a identificarse), así que cumple el brief. Sin cambios.

**Bien en capa7 (lo cambiado):** quitar `cert` de s02-06 y de `requiredCues` (la narración no lo usa); s02-04 «lo que se
llama terminar el TLS» (`op4-m3.ts:40`); s03-03 y el `trapWhy` de P1; `rule-a` con `:authority`; s04-02 «otra, muy
usada» (`op4-cards.ts:23`); s04-03 «estas cabeceras» (RFC 7239 §8.1, `op4-m3.ts:107`); s05-03; s06-04 (NAT, un solo
servidor); P1 sigue con una sola correcta y no repite el check `op4-m3.ts:77` ni el quiz.

---

## salud-arcedo (R19, op4m4)

### 1. BAJA · s03-03 · la misma idea dos veces seguidas

- «…Solo mira el código. {rule-a}O sea, que mira el código, no la página.» Es cierto (`op4-m4.ts:195`, check `:234`:
  ningún balanceador sigue la redirección), pero repite.
- **Arreglo** (−5): «{trap-1}Sacarlo exigiría ver la página de error, y el balanceador no la ve. {rule-a}Mira el código,
  no la página.»

### 2. BAJA · P3 · la opción nueva «deja de comprobarlo» depende de un dato que el vídeo no da

- Opciones nuevas: «Siguen en ese servidor, pero el balanceador deja de comprobarlo» y «Pasan al otro servidor, como
  cuando se pone en mantenimiento». Las dos son falsas según la tabla `op4-m4.ts:158-159` (peso 0: «Sí (si tiene
  `check`)»; maint: no atiende a los persistentes), y la marcada sigue siendo la única correcta. No repiten f6t1
  (`op4s1.ts:628-640`) ni el quiz. Pero que con peso 0 se siga comprobando no se dice en el vídeo antes ni después; solo
  se deduce si se equipara peso 0 con drenaje. La nota del `goal` de s07 tampoco lo pone.
- **Arreglo** (solo pantalla): nota del `goal` de s07 «HAProxy 3.4 · peso 0: sin reparto, sí conexiones persistentes, se
  sigue comprobando (si tiene check) · valor del fabricante».

### 3. BAJA · título de la escena s04 «Tres llamadas perdidas»

- La imagen pasó del teléfono al timbre (voz s04-02, `goal`, iconos de s08), pero el título de la escena sigue con las
  llamadas. **Arreglo:** «Tres timbrazos sin respuesta».

### 4. BAJA · s05-01 · «un balanceador que no es el nuestro»

- El narrador no tiene balanceador; se entiende «el de la sede», pero suena a que el vídeo es del Consorcio.
  **Arreglo:** «Ahora, con cronómetro, en un balanceador que no es el de la sede.» (+1).

**Bien en salud (lo cambiado):** s02-06 «exactamente el código doscientos» (`arcedo.md:367`); s04-04 «Los copiaron»
(`op4-m4.ts:220`, el ADC no es HAProxy); s04-06 y `goal` «como máximo» (script); s05-03 «empeora el vaivén»
(`op4-m4.ts:130`: más comprobaciones, más fácil que un fallo pasajero lo saque); s06-05 «cuando sus usuarios terminan»
(`op4-m4.ts:166`); tarjeta «En drenaje, nadie nuevo. En mantenimiento, nada» (tabla `:156-158`); s07-03 «Con peso cero
sí recibe tráfico, el de los suyos» (`:159`); s07-01 y el `goal` de s06 (`order`).

---

## tls-arcedo (R20, op4m5)

### 1. BAJA · P2 · sigue siendo fácil, y la voz nueva debilita la trampa (decisión que pedía naturalidad L3)

- Ya no hay frase que diga «el SNI elige el certificado» antes de la pregunta (capa7 s02-06 ya no lo dice, y s04-02 no
  liga SNI y certificado). Se deduce de s04-01 + s04-02, que es lo que debe pasar en una pregunta de la lección. **La
  pregunta vale y tiene una sola correcta** (`op4-m5.ts:72`, `:103`). No repite el check `op4-m3.ts:77` ni el
  `op4-m5.ts:118` (IP literal), ni el quiz.
- Pero la voz de s05-01 dice «según el nombre que trae **dentro**, la cabecera Host»: «dentro» ya avisa de que Host va
  cifrado y deja la trampa sin fuerza.
- **Arreglo** (−3): «{q2}Volvemos al Consorcio. El balanceador manda cada petición a su grupo según la cabecera Host. Y
  tiene un certificado para cada web. ¿Con qué elige cuál enseñar?»

### 2. BAJA · s07-01 · «Cerramos con una nota falsa»

- Llamarla «falsa» adelanta la respuesta (quitarla) y dice más de lo que se sabe: la del cliente **puede** ser falsa
  (`why` de P3). El enunciado ya dice que la puso el cliente.
- **Arreglo:** «{q3}Cerramos con la nota del certificado. Un balanceador termina el TLS…» (+1).

### 3. BAJA · s06-04 · «como con la dirección del cliente» sin antecedente en este vídeo, y «se cree»

- En tls no se ha hablado de la cabecera con la dirección del cliente (es de capa7). Y «el servidor solo **se cree**»
  describe un comportamiento que no está garantizado; la idea es normativa (antes, «debería creerse»; `op4-m5.ts:146`).
- **Arreglo** (+3): «Y, como pasaba con la dirección del cliente en la lección anterior, el servidor solo debe creerse
  esa nota si viene del balanceador.» Si no hay tiempo: «Y el servidor solo debe creerse esa nota si viene del
  balanceador.»

**Bien en tls (lo cambiado):** s01-01 «Todo lo que llega… viene cifrado» (el 203.0.113.10 solo reenvía el TCP 443 a la
VIP y descarta el resto, `arcedo.md:357`, `:473`); s02-03 «terminar el TLS, o descargarlo» y s02-04 «recifrar, que
termina el TLS y abre otro» no chocan: la lección llama al primer modo «Terminación o descarga» y pone el TLS del
cliente terminado en el balanceador también en el recifrado (`op4-m5.ts:29-31`, `:36`); s02-06; s03-03; s05-03 y el
`trapWhy` de P2; s06-03 «la segunda conexión cifrada la abre el balanceador» (`op4-m5.ts:160`); s06-05; s07-03; s08-03;
`goal` s04 con ECH y ALPN (`op4-m5.ts:113`); `goal` s05 con el rótulo de Host.

---

## Para el escritor

| Vídeo | MEDIA | BAJA |
|---|---|---|
| nueves | 1 (s09-03) | 2–5 |
| capa4 | — | — |
| capa7 | 1 (P2, opción correcta) | 2–4 |
| salud | — | 1–4 |
| tls | — | 1–3 |

Ningún arreglo propuesto alarga más de 3 palabras; s03-03 de salud y s05-01 de tls acortan.
