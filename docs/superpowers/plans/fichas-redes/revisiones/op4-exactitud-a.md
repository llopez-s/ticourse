# Revisión de exactitud · op4 (a): `nueves-arcedo` (R16, op4m1) y `capa4-arcedo` (R17, op4m2)

Revisor de exactitud, 2026-11-28. Rama `video-opo-guiones`. Contrastado con `src/data/opo/op4-m1.ts`,
`src/data/opo/op4-m2.ts`, `src/data/opo/op4-m3.ts`, `src/data/opo/op4-cards.ts`, `src/data/opo/supuestos/op4s1.ts` y
`op4s2.ts`, el dosier `docs/superpowers/sources/2026-11-27-op4-fuentes.md` y el registro
`docs/superpowers/canon/arcedo.md` (§7d, líneas 353-369). No se ha ejecutado `build-timeline`.

**Resumen:** ningún BLOQUEA. Las ocho preguntas tienen una sola respuesta correcta y todas las cuentas cuadran (script
abajo). En `nueves` hay tres MEDIA de redacción que dejan una frase falsa o ambigua (s08-02, s05-03, s10-08); en
`capa4`, dos MEDIA (una atribución a la RFC 2991 en pantalla y «ninguna dirección» en el retorno directo).

## Cálculos rehechos con un script

Script `node` (en el scratchpad del revisor, fuera del repo). Resultados:

| Cuenta | Resultado | Dónde | ¿Cuadra? |
|---|---|---|---|
| 99,9 % al año / al mes | 525,6 min = 8 h 45 min 36 s / 43,2 min = 43 min 12 s | nueves s02, `op4-m1.ts:34` | Sí |
| 99,99 % al año | 52,56 min = 52 min 33,6 s; proporción 525,6 / 52,56 = **10,0000**; diferencia 473,04 min (7 h 53 min) | Pregunta 1, s03 | Sí («una hora menos» es falsa, «la mitad» también) |
| 365,25 / 365 − 1 | 0,00068 → «un 0,07 % más» | goal s02 | Sí |
| MTBF 150 d (3600 h), MTTR 1 h | 3600 / 3601 = 0,999722 → 99,97 % | s04-05, `op4-m1.ts:72` | Sí |
| Pregunta 2 | hoy 2000/2002 = 0,9990010; A 4000/4002 = 0,999500250; B 2000/2001 = 0,999500250; iguales: `true`. En general 2M/(2M+R) = M/(M+R/2) siempre (comprobado con otros valores) | s05 | Sí, única correcta la C |
| Serie de tres al 99,99 % | 0,9997000300 → 99,97 % | goal s06 | Sí |
| Paralelo de dos al 99,9 % | 0,999999 | s06-05 | Sí |
| Pregunta 3 | 0,999 × (1 − 0,001²) = **0,998999001** → 99,8999 %; sin doblar 0,998001; media 0,99949950 (99,94995 %); parada 526,1 frente a 1050,7 min/año | s07 | Sí, única correcta la B |
| Ejemplo resuelto (s08) | 0,997900202 → 99,79 %; 1103,7 min (18 h 23 min 39 s ≈ «18 h 24 min»); línea + encaminador 1050,7 min (95,2 %); «el resto» 53,0 min | goal s08, `op4-m1.ts:128-140` | Sí |
| Pregunta 5 | 3 > 5/2 cierto; 2 > 5/2 falso; testigo 2 > 3/2 cierto | s10, s11 | Sí |
| capa4: pesos 3 y 1 | 3/4 = 0,75 | s02-04, pregunta 1 | Sí |
| capa4 pregunta 2 (`first`, 4 × 100, 150 abiertas) | simulación [100, 50, 0, 0]; reparto igual 37,5 («unas 38») | s05 | Sí, única correcta la B |
| capa4: módulo N al pasar de 3 a 4 | se mueve 0,75 = (N−1)/N con N = 4; de 2 a 3, 0,667 | goal s04 `hashcatch` | Sí («casi todas las flechas») |

---

## `nueves-arcedo` (op4m1, R16)

### 1. MEDIA · s08-02 · «el CPD está en el propio edificio de la sede»

- **Dice:** «Y el CPD está en el propio edificio de la sede.» Justo antes (s08-01) se ha dicho «delante de su **sede
  electrónica**», así que «la sede» se oye como la sede electrónica, que es un servicio web, no un edificio.
- **Fuente:** `src/data/opo/op4-m1.ts:231` («el CPD está **en el propio edificio de la sede central**»);
  `docs/superpowers/canon/arcedo.md:50` y `:228` («Sede electrónica (en el CPD de la sede central)»). El propio goal de
  s08 ya rotula «CPD · en el edificio de la sede central».
- **Arreglo:** «Pero todo entra por un solo operador, con una sola dirección pública. Y el CPD está en el propio
  edificio de la sede central.» (+1 palabra.)

### 2. MEDIA · s05-03 · «Doblar el tiempo entre fallos suena a más, pero no lo es»

- **Dice** que doblar el MTBF «no es más». Sí es más que hoy (de 99,90 % a 99,95 %, ver cálculo); lo que no es, es más
  que la propuesta B. Dicho así, alguien puede quedarse con que doblar el MTBF no mejora nada, lo contrario de la
  palanca «que falle menos» que s04-06 acaba de presentar y de `op4-m1.ts:75`.
- **Fuente:** `op4-m1.ts:63`, `:75`; `op4-cards.ts:7` («reducir el MTTR a la mitad mejora la disponibilidad lo mismo
  que duplicar el MTBF»).
- **Arreglo:** «Doblar el tiempo entre fallos suena a más que la otra, pero da justo lo mismo.» (misma longitud). El
  `trapWhy` de la pregunta ya está bien.

### 3. MEDIA · s10-08 · «En la pareja del Consorcio, eso lo resuelve su fabricante»

- **Dice** que en la pareja ADC1/ADC2 el problema **está resuelto** por el fabricante. La lección no lo afirma: dice que
  «cómo lo evita cada producto es cosa de su fabricante» y presenta el corte como un riesgo real de la pareja «sin
  desempate». Además el registro recoge que el cerebro dividido **llegó a pasar** en esa pareja (`op4s2`, 248 s), así que
  «lo resuelve» choca con el canon aunque el vídeo no cuente ese supuesto.
- **Fuente:** `op4-m1.ts:227` («Es el cerebro dividido con una pareja de dos y sin desempate. Cómo lo evita cada producto
  es cosa de su fabricante»); `arcedo.md:356`, `:407`.
- **Arreglo:** «En la pareja del Consorcio, cómo se evita depende de su fabricante. La idea es un tercer voto, y no
  fiar el latido a un solo cable.» (+1 palabra). El rótulo del goal («cómo lo evita cada producto: cosa de su
  fabricante») ya está bien.

### 4. BAJA · s08-05 · «Si comparten sala, línea o edificio, un corte de luz las tumba juntas»

- Compartir **línea** no se rompe con un corte de luz, sino con una avería de la línea. La lección nombra las dos causas.
- **Fuente:** `op4-m1.ts:114` («un corte de luz en la sala o una avería de la línea los tumba a la vez»).
- **Arreglo:** «Si comparten sala, línea o edificio, un corte de luz o una avería de la línea las tumba juntas.»
  (+5 palabras; si hace falta tiempo, quitar «Encontrarla es lo primero.» de s08-06, que el rótulo SPOF ya sostiene).

### 5. BAJA · s06-05 · «O sea, los nueves se suman»

- Dicho sin condición, se puede aplicar también a la serie (donde no vale) o a piezas que no son «de nueves» (99,5 %).
  El atajo de AWS es solo en paralelo y con piezas de nueves. El rótulo del goal lo dice bien; la voz no.
- **Fuente:** `op4-m1.ts:99` («si todas las piezas son "de nueves", el atajo que da AWS es sumarlos»).
- **Arreglo:** «Dos piezas de tres nueves en paralelo dan seis nueves. O sea, en paralelo, los nueves se suman.»
  (+2 palabras).

### 6. BAJA · s09-03 · «En el Consorcio, quitar ese punto sería un CPD de respaldo en otro edificio»

- «Ese punto» queda colgando de «la misma sala» y puede entenderse como el punto único de fallo principal del Consorcio.
  Según la lección, el que más pesa es la **línea** (check `op4-m1.ts:238-250`); el CPD de respaldo quita lo que se
  comparte por estar en el mismo edificio (`:231`). No es falso, pero conviene no sugerir que el CPD de respaldo es «el»
  arreglo.
- **Arreglo:** «En el Consorcio, lo que comparten por estar en el mismo edificio se quitaría con un CPD de respaldo en
  otro, que hoy es solo un supuesto.» (misma longitud aproximada).

### 7. BAJA · Pregunta 3 · distractores calcados del check

- Las tres opciones incorrectas (99,9999 %, 99,8001 %, 99,95 %) son las mismas cifras que el check `op4-m1.ts:145-150`.
  La pregunta es distinta (cadena mixta) y la correcta es nueva, así que no se contesta copiando; lo dejo anotado. La D,
  «99,9500 %», es el redondeo a cuatro decimales de 99,94995 %: vale, pero si se quiere evitar la discusión del
  redondeo, puede ponerse «99,95 %» sin ceros, como en el check. **No** sustituir ninguna por «99,9 %»: 99,8999 % se
  redondea a 99,90 % y sería defendible.

### 8. BAJA (informativo) · Pregunta 2 y la ficha `fco402`

- La conclusión de la pregunta 2 (doblar el MTBF = partir el MTTR por la mitad) es literalmente el reverso de la
  flashcard `op4-cards.ts:7`. No es un check, ni el quiz, ni un supuesto, así que cumple el brief; solo para que el
  escritor lo sepa. No hay que cambiar nada.

### Lo que está bien en `nueves-arcedo` (no tocar)

- Las cinco preguntas tienen una sola correcta; ninguna repite un check, el quiz `op4m1q1-q8` ni las decisiones de
  `op4s1`/`op4s2` (comprobado por búsqueda: nada de cinco nodos, contratos de 99,9→99,99 ni cadenas mixtas en los
  supuestos).
- Todas las cifras de voz y rótulos (525,6 / 43,2 min, 52,56 min, 99,97 %, 99,95 %, 99,8999 %, 99,79 %, 1104 / 1051 /
  53 min, «2 de 3») coinciden con la lección y con el script.
- Atribuciones: fórmula a AWS Well-Architected «no una norma», quórum y testigo «según Microsoft», SPOF «práctica, no
  norma», ENS que no fija nueves (`op4-m1.ts:235`). La pregunta 5 nombra a Microsoft en pantalla: correcto, porque la
  mayoría «normalmente más de la mitad» es suya (dosier §13.2, línea 458).
- Datos del Consorcio en pantalla (VIP, ADC1/ADC2, 203.0.113.10, reenvío del 443, SEDE/WEB, un operador, sin CPD de
  respaldo, latido por un cable directo) coinciden con `arcedo.md:353-361`. El corte del latido como «imagina · ejemplo
  de la lección» respeta `op4-m1.ts:227`; la pareja sin VRRP ni testigo respeta el punto 46 del §9.
- MTTR definido en el enunciado de la pregunta 2, como pide `op4-m1.ts:63`.
- s10-06 dice «más de la mitad» sin el «normalmente» de Microsoft: aceptable en voz, porque la pregunta 5 fija «quórum de
  mayoría».

---

## `capa4-arcedo` (op4m2, R17)

### 1. MEDIA · goal s04 `hashcatch` · «con hash consistente, solo unos pocos (RFC 2991)»

- El rótulo atribuye el *hash* consistente a la RFC 2991. La RFC 2991 §4 no habla de *hash* consistente: compara
  módulo N ((N−1)/N), Hash-Threshold y **HRW** (1/N). Lo de «consistent, solo unas pocas» es de **NGINX** (`hash …
  consistent`, ketama). Es justo la mezcla estándar/fabricante que el brief pide evitar.
- **Fuente:** `op4-m2.ts:56` (NGINX `consistent`, ketama), `:63` (RFC 2991: módulo N (N−1)/N; HRW 1/N); dosier
  líneas 224 y 391.
- **Arreglo (rótulo):** «cambia el número de miembros · módulo N: se mueve (N−1)/N · HRW: solo 1/N (RFC 2991) · NGINX
  con `consistent`: solo unas pocas claves».

### 2. MEDIA · s06-07 · «En la tercera no se toca ninguna dirección»

- En el retorno directo no se toca ninguna dirección **IP**, pero el balanceador tiene que cambiar algo para entregar el
  paquete al servidor (en la práctica, la dirección de destino de capa 2 o un encapsulado). «Ninguna dirección» a secas
  es una simplificación que se vuelve falsa, y en un vídeo que acaba de hablar de direcciones de tres capas se nota. La
  lección y el goal dicen «nada **en IP**».
- **Fuente:** `op4-m2.ts:98` («sin cambiar la dirección de destino»), tabla `:106` («Nada en IP: el destino sigue
  siendo la VIP»); goal s06 «a la ida no cambia nada en IP».
- **Arreglo:** «En la tercera no se toca ninguna dirección IP. El paquete llega al servidor con la IP virtual de
  destino.» (+1 palabra).

### 3. BAJA · Pregunta 2 · algoritmo de un fabricante presentado como genérico, y la historia de las conexiones

- «El algoritmo que llena primero» es `first` de **HAProxy**; la lección insiste en citar algoritmos con su producto
  (`op4-m2.ts:21`, tabla `:58`). El panel no lo nombra. Además, «hay 150 abiertas a la vez» deja abierto qué pasó antes
  (si alguna vez hubo más de 200, el tercero podría conservar alguna); el reparto [100, 50, 0, 0] es el de un arranque
  limpio.
- **Arreglo (escenario en pantalla):** «En otra red, un grupo de 4 servidores reparte como el `first` de HAProxy: llena
  un servidor antes de pasar al siguiente. Cada uno admite como máximo 100 conexiones. Partiendo de cero, se abren 150 y
  siguen abiertas.» La voz puede quedarse como está o añadir «partiendo de cero» (+3 palabras).

### 4. BAJA · s06-04 · «Así que la vuelta pasa por el balanceador»

- Con NAT de destino la vuelta **tiene que** pasar por el balanceador (requisito), no pasa sola; si el servidor tiene
  otra puerta de enlace, no pasa y la conexión falla (el error típico que el goal pone en la esquina). La tarjeta
  («siempre por el balanceador») está bien; la voz suena a descripción automática.
- **Fuente:** `op4-m2.ts:98` («todas las peticiones y respuestas de la sesión deben pasar por el mismo equipo»), tabla
  `:104` («Por el balanceador, obligatoriamente»).
- **Arreglo:** «Así que la vuelta tiene que pasar por el balanceador, que deshace el cambio. Es el NAT de destino.»
  (+2 palabras).

### 5. BAJA · goal s06 · nota del Consorcio bajo «NAT de origen / proxy completo (LS-NAPT)»

- «en el Consorcio, SEDE1 y SEDE2 reciben las conexiones desde 10.20.72.71 o 10.20.72.72» es correcto
  (`op4-m3.ts:107`, `arcedo.md:373-374`), pero, puesto bajo un rótulo de LS-NAPT en un vídeo de capa 4, sugiere que el
  ADC hace NAT de origen en capa 4. El ADC termina TLS y trabaja en capa 7 (`op4-m2.ts:32`, `:198`).
- **Arreglo (rótulo):** «en el Consorcio, el ADC hace de proxy completo en capa 7: SEDE1 y SEDE2 reciben las conexiones
  desde 10.20.72.71 o 10.20.72.72».

### Lo que está bien en `capa4-arcedo` (no tocar)

- Las tres preguntas tienen una sola correcta y no repiten checks (`op4-m2.ts:37`, `:68`, `:83`, `:125`, `:184`), el
  quiz `op4m2q1-q8` ni los supuestos. Pregunta 1: la reserva solo entra sin miembros normales (`op4-m2.ts:26`, dosier
  líneas 313 y 396). Pregunta 3: el retorno directo alivia cuando las respuestas pesan más (`op4-m2.ts:98`); la trampa
  NAT de destino está bien razonada.
- «Por turno reparte conexiones, no trabajo», «menos conexiones» para `www` sin persistencia, «la misma dirección, el
  mismo servidor hasta que cambia el número de miembros» y «casi todo se recoloca» (el script da 75 % al pasar de 3 a 4)
  coinciden con `op4-m2.ts:32`, `:53-58`, `:63`.
- Los valores por defecto rotulados «valores del fabricante» (HAProxy 3.4 `random` con 2 sorteos, 3.2/3.0
  `roundrobin`, NGINX *round robin* ponderado) coinciden con `op4-m2.ts:63`. DSR rotulado «nombre de producto, sin
  norma» y la VIP en la *loopback* como «por ejemplo»: correcto (`op4-m2.ts:98`).
- NAT de destino / NAT de origen / proxy completo: lo que reescriben, qué origen ve el servidor y por dónde vuelve
  coinciden con la tabla `op4-m2.ts:104-106` y el esquema `:113-120`.
- Datos del Consorcio en pantalla (ADC1/ADC2, VIP 10.20.72.70, reenvío de 203.0.113.10:443, WEB1/WEB2 en el 80,
  «para www el ADC trabaja en capa 7») coinciden con `arcedo.md:353-367`. Ninguna pregunta inventa configuración del
  Consorcio.
- El cierre (capa 4 no ve la ruta; como mucho, el SNI sin descifrar) coincide con `op4-m2.ts:140`.
