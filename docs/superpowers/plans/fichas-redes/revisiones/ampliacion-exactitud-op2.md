# Ampliación de op2 · revisión de exactitud: campus-arcedo (op2m1) y remoto-arcedo (op2m3)

2026-12-02. Alcance: lo que cambia respecto a `origin/main` y sus costuras. Contrastado con las dos lecciones, el dosier op2
(`dos` = `docs/superpowers/sources/2026-11-27-op2-fuentes.md`), la fila de `mp.com.4` del dosier op6, el registro, el banco
`bank/op2.ts`, `op2s1`, `labs-op2.ts` y las preguntas de otros `video/*-arcedo`. Rutas: `op/` = `src/data/opo/`.

| Vídeo | BLOQUEA | MEDIA | BAJA |
|---|---|---|---|
| campus-arcedo | 0 | 1 | 1 |
| remoto-arcedo | 0 | 1 | 5 |

Las cuatro preguntas nuevas tienen una sola respuesta defendible. No se ha vuelto a ejecutar `build-timeline`: los segundos de
abajo salen de contar palabras a 2,7 por segundo.

---

## campus-arcedo

### CA1 · MEDIA · s08-07, tarjeta de examen: convierte en regla general la propuesta de una RFC informativa

- **Qué dice.** «Hoja y espina: solo BGP externo, también por dentro».
- **Qué está mal.** Suelta, la tarjeta afirma que toda red en hoja y espina usa solo BGP externo. La lección lo atribuye
  siempre a la RFC 7938, que es informativa: «describe una práctica, no obliga a nada» (`op/op2-m1.ts:24`, `:92`, `:103`;
  `dos:465`). La voz lo hace bien («el documento que describe estos CPD elige uno solo»), pero la tarjeta es lo que se
  memoriza, y el quiz pregunta qué propone la RFC 7938 (`:340`).
- **Además**, `op2m1q6` dice «EBGP», y la voz y la tarjeta solo dicen «BGP externo». Quien no sepa nada previo no tiene
  quién le una los dos nombres: «EBGP» solo sale en un rótulo al que la voz no remite.
- **Arreglo** (48 caracteres, máximo 58; la voz no cambia y se resuelven las dos cosas):
  `"text": "RFC 7938, hoja y espina: solo EBGP (BGP externo)"`.
  Actualizar el texto de la tarjeta en R06 (tabla «Conceptos nuevos», fila 4).

### CA2 · BAJA · s08-espina, `goal` (`nm`): 16 subidas no se reparten por igual entre las tres espinas dibujadas

- **Qué dice.** El esquema tiene cuatro hojas y tres espinas, con una línea de cada hoja a cada espina. Después se ve «una
  hoja de frente» con M = 16 puertos de subida.
- **Qué está mal.** 16 entre 3 no da un número entero de enlaces por espina. Si la hoja de frente se lee como una de las
  cuatro, el dibujo no cuadra.
- **Arreglo** (solo pantalla): en el `goal`, «Otra hoja, de frente, ya sin el esquema de las tres espinas, rotulada «otro
  ejemplo · cifras del ejercicio, no del Consorcio»: …». La cuenta 32/16 = 2:1 es correcta.

### Aviso sin arreglo

- `s12-02` («En alta eliges uno entre dos, y se suma otro fijo») cuenta la misma celda que descifra la pregunta 3 de
  `medidas-arcedo` (`s07-01`). Los dos coinciden entre sí y con las fuentes (`op/op2-m1.ts:143`;
  `docs/superpowers/sources/2026-11-26-op6-fuentes.md:259`). No hace falta cambiar nada: son dos lecciones distintas.

### Prueba de quiz (op2m1)

| Id | ¿Se razona? | Con qué |
|---|---|---|
| op2m1q1 | sí | s02-03 y su tarjeta: la distribución es la frontera. «Resumir rutas» solo está en pantalla, pero no hace falta |
| op2m1q2 | sí | s02-04 y s02-05: núcleo colapsado, dedicado a partir de tres bloques, la sede tiene uno |
| op2m1q3 | sí | s06-03 a s06-05 y s07: bajada entre subida, contando solo los enlaces que quedan (48/30 = 1,6) |
| op2m1q4 | sí | s06-06: hasta veinte a uno entre acceso y distribución, hasta cuatro a uno más arriba |
| op2m1q5 | sí | s08-05 y s08-06: repartir no ensancha, bajada entre subida, sin bloqueo solo si sube al menos tanto como baja |
| op2m1q6 | **parcial** | s08-07: un solo protocolo, BGP externo, con números de sistema autónomo privados. Falta saber que «EBGP» es ese BGP externo (CA1); con la tarjeta nueva, sí |
| op2m1q7 | sí | s10-02 a s10-04: las VLAN comparten tabla; la VRF da otra en el mismo aparato |
| op2m1q8 | sí | s12-01 y s12-02: por categoría; en básica no, en media uno de tres, en alta uno de dos más otro |

### Preguntas nuevas

- **P4 (otra espina).** Única correcta. Una hoja nueva no da subidas a las demás; el cable directo solo sirve a dos hojas;
  cambiar de protocolo no da capacidad. No copia `op2m1q5`, `op2m1q6`, el check de los Tier ni `ob-op2-003`, `-004` y `-005`
  (este cuenta caminos; aquí se elige qué equipo añadir).
- **P5 (cámaras y grabador).** Única correcta. No copia `op2m1q7` ni `ob-op2-007` (eligen la VRF como solución; aquí la VRF
  ya está y se explica la avería) ni el check de las VLAN 10 y 20. Las cámaras de `op1s1` no van de VRF.

### Está bien, no tocar

La diferencia entre el CPD de Arcedo y la hoja y espina (s08-01); «repartir no ensancha nada»; «si nadie pone un filtro»,
en condicional; el rótulo «el Consorcio no tiene ninguna VRF fijada» y el pie «es práctica, no norma»; las tres celdas de
`mp.com.4`, sin explicar qué pide cada refuerzo; OSPF como protocolo interior del Consorcio (`op/op2-m1.ts:103`).

---

## remoto-arcedo

### RA1 · MEDIA · s05-02 y su tarjeta: que DTLS 1.1 no existe solo está en una glosa a la que la voz no remite

- **Qué dice.** La voz cuenta que DTLS va por UDP, que no garantiza el orden y que la norma no da puerto. «No existe DTLS 1.1»
  está solo en la glosa pequeña del `goal` (`dtls`).
- **Qué está mal.** En `op2m3q3` (`op/op2-m3.ts:322-334`) lo que dice la voz descarta las opciones de TCP y del puerto. Quedan
  «DTLS 1.3 es la versión siguiente a DTLS 1.1» y la correcta, que termina en «y no existe DTLS 1.1». Las separa
  justo ese dato, así que quien solo tiene la voz no puede descartar la falsa con seguridad.
- **Arreglo recomendado** (no alarga ni renumera nada): que lo diga la tarjeta de `s05-02`, que ya sale en ese momento.
  53 caracteres, máximo 58: `"text": "DTLS: TLS para datagramas, sobre UDP. No hay DTLS 1.1"`.
  La glosa del `goal` se queda como está. En R08, actualizar el texto de la tarjeta (tabla de conceptos, fila 2) y la fila de q3.
- **Alternativa, si se prefiere en la voz** (+9 palabras, unos 4 s): después de «porque la norma no da ninguno», añadir «Y no
  busques DTLS uno punto uno, que no existe», en un segmento aparte para no alargar `s05-02`.
- Fuente: `op/op2-m3.ts:70`; `dos:317`.

### RA2 · BAJA · s01-hook, `goal` (`title`): la nota del título ya no encaja con la escena nueva

- **Qué dice.** «más allá del segundo factor · los refuerzos de op.acc.6 (ENS), en la lección».
- **Qué está mal.** Ahora `s04-04` explica uno de esos refuerzos, R8, con su nombre en pantalla, y la nota los manda todos a
  la lección. R08 (apartado «Se queda fuera») ya dice «salvo R8».
- **Arreglo** (solo pantalla): «más allá del segundo factor · los demás refuerzos de op.acc.6 (ENS), en la lección».

### RA3 · BAJA · s04-03: los mensajes de más los trae EAP, no el certificado

- **Qué dice.** «La pasarela se identifica también, con su certificado… Con todo eso, de cuatro mensajes se pasa, como poco, a ocho.»
- **Qué está mal.** «Con todo eso» incluye el certificado, que se acaba de nombrar. La lección atribuye el paso de 4 a 8 a los
  intercambios IKE_AUTH que se añaden hasta completar EAP (`op/op2-m3.ts:57`; `dos:143`). En el intercambio normal de 4
  mensajes también caben certificados (`dos`, §4.1, IKE_AUTH).
- **Arreglo** (misma duración; el segmento completo está en RA4): «{rounds}Con EAP dentro, de cuatro mensajes se pasa, como poco, a ocho.»

### RA4 · BAJA · s04-02 y s04-03: «identificar» donde la lección dice «autenticar»

- **Qué dice.** «Entre sedes se identifican dos equipos. Aquí se identifica una persona…» y «La pasarela se identifica también».
- **Qué está mal.** Identificarse es decir quién eres; autenticarse, demostrarlo. EAP y la firma de la pasarela sirven para lo
  segundo («quién se autentica y cómo», «demuestra quién es», `op/op2-m3.ts:57`).
- **Arreglo** (+1 palabra):
  - `s04-02`: «{person}Entre sedes se autentican dos equipos. Aquí se autentica una persona, y para eso IKE deja meter dentro
    otro diálogo. {eap}Se llama EAP.»
  - `s04-03`: «<steady> {cert}La pasarela también demuestra quién es, con su certificado, y antes de que tú le des nada. {rounds}Con
    EAP dentro, de cuatro mensajes se pasa, como poco, a ocho.» (segmento completo, con RA3 incluido)
  - El título de la escena y el «te identifica» de la centralita (s11-03, imagen ya revisada) pueden quedarse.

### RA5 · BAJA · s04-01: «se puede hacer de tres maneras» cierra la lista

- **Qué dice.** «Ese túnel se puede hacer de tres maneras.»
- **Qué está mal.** La lección presenta tres familias; no dice que sean las únicas (`op/op2-m3.ts:70`, `:74`).
- **Arreglo** (misma duración): «{ways}Vamos a ver tres maneras de hacer ese túnel. {ike}La primera es IPsec con IKE…».

### RA6 · BAJA · s09-07: «La guía no las trae», sin decir cuál

- **Qué dice.** «Este acceso lo verás también con las siglas de la pantalla. La guía no las trae.»
- **Qué está mal.** El vídeo ha hablado de tres guías (s07-05 y s07-06), y en s09 la voz no había nombrado ninguna. `op2m3q7`
  pregunta por una concreta. La pantalla lo aclara («no aparece en la SP 800-207»), por eso es BAJA.
- **Arreglo** (+3 palabras, 1 s): «La guía de confianza cero no las trae.»

### Prueba de quiz (op2m3)

| Id | ¿Se razona? | Con qué, o qué falta |
|---|---|---|
| op2m3q1 | sí | s02-03, s03 y su tarjeta: el cifrado se acaba en la pasarela |
| op2m3q2 | sí | s04-02 y s04-03: EAP va dentro de IKE y se pasa de cuatro mensajes a ocho |
| op2m3q3 | **parcial** | s05-02 descarta TCP y el puerto propio. Falta en la voz que DTLS 1.1 no existe (RA1); con la tarjeta nueva, sí |
| op2m3q4 | sí | s05-03 a s05-05: no es estándar, va por UDP, algoritmos fijos, claves cada pocos minutos. Se llega por descarte; los 120 y 180 s solo están en pantalla y no hacen falta |
| op2m3q5 | sí | s07-04 y s07-05: el portátil hace de puente, y la guía de teletrabajo pide plantearse quitarlo en una wifi pública. Que no se examine parte del tráfico se deduce de s07-03 (el túnel completo pasa por el cortafuegos) |
| op2m3q6 | sí | s04-04: doble factor ya en el nivel bajo |
| op2m3q7 | sí | s09-07 con el rótulo al que remite; más claro con RA6 |
| op2m3q8 | sí | s11-03 y s11-04: centralita que te identifica, te pasa y lo oye todo, de seguridad crítica |

### Preguntas nuevas

- **P1 (dos capturas).** Única correcta: en la wifi la página va dentro del túnel; junto al servidor, ya fuera, y la web no
  cifra. No copia `op2m3q1` (qué tramo no protege la guía), la P2 de `ipsec-arcedo` (qué direcciones se ven), el banco ni
  los supuestos.
- **P2 (qué VPN es).** Única correcta entre las cuatro: UDP descarta TLS sobre TCP, la falta de IKE y ESP descarta IPsec, y la
  negociación descarta WireGuard. No copia `op2m3q3`, `op2m3q4`, `ob-op2-024` ni la elección de tecnología de `op2s1`.

### Está bien, no tocar

El alcance de la VPN (`op/op2-m3.ts:42`); «casi igual, pero no garantiza el orden», con la antirrepetición en pantalla; el
puerto de fabricante; WireGuard sin el 51820; R8 ya en BAJO, con el aviso de que es nivel de las dimensiones y no
categoría; nada nuevo sobre qué pedía la VPN de administración ni dónde termina; el «escritorio remoto» añadido en s12-03,
que evita confundir las dos pasarelas; las cinco ideas del cierre.
