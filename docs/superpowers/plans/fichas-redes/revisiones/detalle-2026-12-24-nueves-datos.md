# Revisión de datos · op4m1 (nueves-arcedo y latido-arcedo)

## `latido-arcedo` (R44)

Resultado: 0 ALTA, 5 MEDIA, 5 BAJA. Las cuatro claves son correctas y únicas. No hay datos falsos; lo que falla son premisas que faltan y dos saltos del hilo.

### MEDIA

**M1 · `s02-02` · nadie dice dónde están los datos** — El B releva al A en un minuto y sigue con los análisis, y en `s05-04` y `s07-06` los dos escriben «en los mismos datos». Nunca se ha contado que los compartan, y sin eso el relevo no es creíble y el daño del cerebro dividido no se entiende. Microsoft lo explica justo así: dos partes del clúster que intentan escribir en el mismo disco.
Propuesto: «<steady> {address}El laboratorio no se conecta a uno ni al otro. Se conecta a una dirección común, y la lleva el que esté atendiendo. {data}Los análisis se guardan aparte, en un almacenamiento común.»
En el `goal` de s02, tras `address`: «Debajo de los dos servidores, un almacenamiento común, «los análisis» (`data`)». Añadir `data` a `requiredCues`.

**M2 · `s08-01` y `goal` de s08 · el recuento de votos suena a la única manera** — «Hay que contar votos» se dice como obligación general. Es lo que documenta Microsoft para sus clústeres; otros productos lo resuelven de otra forma, y `s08-06` lo reconoce, pero solo para Arcedo. En pantalla, «según Microsoft» está en el quórum y no en el testigo.
Propuesto, voz: «<clear> {vote}Para que no se repita, el B no puede decidir solo cuando deja de oír al A. Una forma de evitarlo es contar votos.»
Propuesto, rótulo de `witness`: «testigo (witness) · carpeta compartida, disco o nube · vota, no atiende · según Microsoft».

**M3 · `s10-03` · el ENS no pide probar relevos** — Dicho después de «Un relevo se prueba a propósito», parece que las pruebas periódicas son de relevos. El RD 311/2022, op.cont.3.1, las pide para localizar y corregir errores «en el plan de continuidad». El nivel ALTO es correcto. El `goal` ya lo dice bien.
Propuesto: «<calm> {ens}Si la disponibilidad es de nivel alto, el Esquema Nacional de Seguridad pide probar periódicamente el plan de continuidad.»

**M4 · `s11-01` a `s11-03` (Q4) · repite y ya viene contestada** — `salud-arcedo` `s09-02` manda probar «una cita de principio a fin, como haría un vecino» antes de fiarse, y su cierre es que un panel en verde vale lo que valga la pregunta: es la misma regla con la misma trampa. Dentro de este vídeo, `s03-01` pide «un análisis de prueba» y `s10-01` recuerda que faltaron las etiquetas; la correcta nombra la etiqueta. Además, «el B lleva un año esperando» no cuadra: es el mismo hospital, y el B relevó al A en `s02`.
Propuesto, otra pregunta: un relevo no es una copia de seguridad. No la he visto en op4 (lección, banco, tarjetas, supuestos, labs) ni en los vídeos de op4. En Security+ hay ideas cercanas (réplicas e instantáneas que se cifran), pero es otra pista. Necesita M1.
- `s10-02`, que recoge lo útil de la pregunta vieja: «<steady> {window}Un relevo se prueba a propósito. Eliges una hora tranquila, avisas al laboratorio y dejas escrito cómo volver atrás. {time}Haces un análisis entero, apuntas cuánto tarda y lo repites al volver al A.»
- `s11-01`: «<curious> {q4}Una tarde, alguien borra por error los análisis de ayer. El A y el B funcionan, y el relevo se probó hace una semana. ¿De dónde los recuperas?»
- `scenario`: «Ejemplo: A y B usan un almacenamiento común. Alguien borra por error los análisis de ayer. Los dos servidores funcionan, y el relevo está probado.»
- `q`: «¿Cómo se recuperan esos análisis?»
- opciones: «Pasando el servicio a B, que estaba en espera» (trampa) · «Con una copia de seguridad anterior al borrado» (correcta) · «Pasando el servicio a B y devolviéndolo después a A» · «Con el testigo, que guarda el estado anterior»
- `why`: «El borrado ya está en los datos comunes; solo la copia los tiene como estaban»
- `trapWhy`: «B sustituye a A si se cae, pero trabaja con los mismos datos, ya borrados»
- `s11-02`: «<confident> {ok-4}De una copia de seguridad hecha antes del borrado. Es la única que los tiene como estaban.»
- `s11-03`: «<firm> {trap-4}El B te cubre si falla el A, pero usa los mismos datos, y ahí ya no están. {rule-d}Tener dos servidores no te libra de hacer copias, ni de probarlas.»
- tarjeta: «Un relevo no sustituye a la copia de seguridad»
- `goal` de s11: título «Los análisis de ayer»; fondo, un archivador a media luz; en `ok-4`, una copia con fecha anterior devuelve los análisis; en `trap-4`, A y B miran el mismo hueco vacío; en `rule-d`, «dos servidores y, además, copias».

Si se conserva la actual, al menos `s11-01` debe empezar así: «<curious> {q4}Desde la última prueba ha pasado un año, y el B no ha hecho falta.» Y el `scenario`: «Ejemplo: B lleva un año sin relevar a A.»

**M5 · `goal` de s03 frente a s04 · el A está en el taller y a la vez recupera el servicio** — En `cause`, «A pasa al taller». En la escena siguiente, el A se enciende y vuelve a atender. Además, la voz dice que «se apaga solo», y un equipo que se apaga no vuelve a encenderse sin que alguien lo haga: el ir y venir de la Q1 pide que se reinicie.
- `goal` de s03: «Con el servicio en marcha, una lupa sobre A, «se reinicia solo»» (`cause`). El taller, si se quiere, al acabar s04.
- `s03-04`: «<steady> {cause}Instalas la impresora en el B, y el laboratorio ya trabaja. Ahora sí, miras el A sin prisas. Tiene una avería, y se reinicia solo cada poco.»
- `s04-01`: «<intrigued> {q1}La vuelta está puesta en automático. El A arranca, recupera el servicio y, a los veinte minutos, se reinicia otra vez. ¿Qué cambias hasta que lo reparen?»
- `scenario`: «Ejemplo: A recupera el servicio en cuanto arranca. Está averiado y se reinicia cada 20 min: el servicio pasa a B, vuelve a A y vuelta a empezar.»
- opción 4: «Que A arranque más deprisa después de cada reinicio»
- `s04-02`: «<confident> {ok-1}Que la vuelta la ordene una persona. El servicio se queda en el B, y da igual cuántas veces arranque el A.»

### BAJA

**B1 · `s07-07` · «el otro» no se sabe cuál es** — El orden (que quede uno, reparar, revisar) es deducción y está bien rotulado. Pero antes de parar hay que elegir. Hay un apoyo oficial de producto: la guía de DRBD 9, al resolver un cerebro dividido a mano, obliga a elegir el nodo cuyos cambios se descartan.
Propuesto: «<confident> {one}Primero, que quede solo uno. Eliges cuál, paras el programa en el otro y te aseguras de que no vuelve a arrancar. Luego reparas el latido y revisas qué se ha escrito.»

**B2 · `goal` de s08, `tie`** — «1 de 2 · no es mayoría» es la mayoría simple. En Windows no pasa exactamente eso: sin testigo, el clúster le quita el voto a uno de los dos, y sigue el que lo conserva. La voz puede quedarse.
Propuesto, nota pequeña: «mayoría simple; Windows, sin testigo, anula el voto de uno de los dos».

**B3 · `s02-06`** — «Solo para el latido» no está en el canon, que dice «un enlace de latido directo».
Propuesto: «<calm> {consorcio}En el Consorcio de Arcedo, los dos balanceadores también son activo-pasivo. Entre ellos hay un cable directo para el latido.»

**B4 · `goal` de s09 y ficha R44** — Dónde poner el testigo no es solo una deducción: Microsoft («Deploy a quorum witness») dice que la carpeta compartida debe estar separada de los nodos, y pone como ejemplos red, corriente, armario y sala. Conviene citarlo en `rule-c`: «Microsoft: separar red, corriente, armario y sala».

**B5 · `s05-04`** — «Si los dos escriben en los mismos datos sin ponerse de acuerdo, los estropean» es demasiado seguro.
Propuesto: «<thoughtful> {write}Además, el programa tiene que estar preparado. Si los dos escriben en los mismos datos sin ponerse de acuerdo, pueden estropearlos.»

### Si se aplica junto con `nueves-voz.md`

- **Su M2** quita `s02-06`: entonces mi B3 sobra.
- **Su M3** arregla la Q4 actual. Si entra la pregunta nueva de mi M4, no hace falta; si no, vale su texto, pero cambiando «El B lleva un año esperando» por «Desde la última prueba, el B lleva un año sin hacer falta».
- **Su M4** y mi M5 arreglan el mismo sitio y se suman: `s04-01` ya lleva «hasta que lo reparen», y la `q` es la suya.
- **Duración**: mis textos suman unas 19 palabras, unos 8 s sobre 550. Quedaría cerca del tope de 560; hay que volver a medir.

### Lo que se pidió mirar

- **Quórum y testigo**: coinciden con Microsoft. Mayoría, 2 de 3 con testigo, y ese clúster no aguanta dos caídas a la vez, que es la Q3. El quórum dinámico no la cambia, porque recalcula tras caídas sucesivas; «de golpe» y «sobre esos tres votos» la dejan cerrada.
- **Relevo**: que falte una impresora instalada solo en el A es creíble. De los datos no se decía nada (M1).
- **Tres al 70 %**: 70 ÷ 2 = 35 y 70 + 35 = 105 %. Bien. `op4s1` (260 de 300, un solo nodo que aguanta) no es la misma pregunta.
- **Orden ante el cerebro dividido**: deducción rotulada (B1).
- **Repeticiones**: Q1 se parece a la recuperación automática del papel en VRRP (`Preempt_Mode`, en la lección), pero aquí hay que decidir y no la he visto preguntada así. Q3 es el caso contrario al check de 2 de 3 y a `op4m1q5`. El corte del latido (`s07`) cuenta lo mismo que el recuadro de la lección, `op4m1q6` y `op4s2` f5, pero no se pregunta. La Q4 sí repite (M4).

### Fuentes abiertas y límites

- **Leídas en la página oficial**: Microsoft Learn «Understand cluster and pool quorum», «Failover clustering overview» y «Deploy a quorum witness»; RD 311/2022 en el BOE (tabla del anexo II y op.cont.3); guía de usuario de DRBD 9, apartado 7.5.
- **Sin fuente abierta**: que un relevo no sustituye a la copia de seguridad (M4) se deduce de que los datos son comunes; M5 es razonamiento de trabajo.
- Nada tocado en el repositorio.

## `nueves-arcedo` (R16)

Resultado: 1 ALTA, 3 MEDIA, 4 BAJA. Todas las cuentas salen. `nueves-voz.md` ya trae arreglos para parte de esto; aquí se dice cuáles valen y qué les falta.

### ALTA

**A1 · `s08-01` y `scenario` (Q3) · dos respuestas defendibles** — Coincide con A2 de `nueves-voz.md`. `s04-01` y `s04-02` enseñan que los cortes avisados no salen en el informe del operador. Si luego «el operador demuestra que su línea solo falló cuatro», las otras diez horas pueden ser mantenimiento de la propia línea, y no «las piezas que van detrás». Valen sus textos, y con ellos la clave es única:
- `s08-01`: «<intrigued> {q3}Imagina que se firma el contrato y pasa un año. La sede ha estado parada catorce horas. Lo compruebas, y la línea solo estuvo cortada cuatro horas, trabajos incluidos. ¿Qué haces?»
- `scenario`: «Supuesto: el contrato promete un 99,9 % anual de la línea. En un año, la línea estuvo parada 4 h, trabajos incluidos, y la sede electrónica, 14 h.»

### MEDIA

**M1 · `s11-02` a `s11-04` · los totales del cierre olvidan el mantenimiento** — `s04-03` manda sumar los cortes avisados «si no lo aceptan», y el cierre no lo hace: las 18, 11 y 2 horas solo cuentan averías. Con las 24 h al año del propio ejemplo, la sede pasaría de 18 h 24 min a unas 42 h, y con el repuesto, de 10 h 39 min a casi 35.
- `s11-02` (sobre el texto de su A1): «<steady> {sede}La sede depende de más piezas. Con estas cifras supuestas, serían unas dieciocho horas al año, más los cortes avisados. Se puede firmar, pero hay que hacer algo más.»
- `goal`, rótulo fijo desde `sede`: «solo averías · sin cortes avisados · cifras supuestas».

**M2 · `s11-04` · dos líneas no bastan para llegar a «menos de dos»** — La cuenta (1 h 54 min) pone las dos líneas en paralelo, es decir, supone que la sede sigue entrando por la segunda en cuanto cae la primera. Pero el Consorcio tiene una sola dirección pública, la de su único operador (`op4-m1.ts:221` y `:231`). Con otra línea, la sede tiene que responder también por ella. Falta esa condición, además de la de no compartir averías. `op1-m4.ts:164` y `:310` plantean la salida por dos operadores con sistema autónomo, bloque propio y BGP; el Consorcio no los tiene.
- `s11-04` (sobre el texto de su A1): «<engaging> {second}Después, una segunda línea por otro camino. Si no comparten averías y la sede responde por las dos, te quedas en menos de dos horas.»
- `goal`, rótulo de `second`: «≈ 1 h 54 min · si fallan por causas distintas y la sede responde por las dos · hoy, una sola dirección pública».
- La cifra también da por independientes las dos parejas, que comparten sala y edificio. Basta añadir al pie de `never`: «sin contar un corte de todo el edificio».

**M3 · `s02-06` y `s07-03` · cifras supuestas que de oído parecen de Arcedo** — Coincide con su M3; valen sus dos textos. El contrato real del operador no está fijado en el canon, y hasta `s05-01` la voz solo dice «supón» en la pregunta 1. El resto sí se nota de oído: `s05-01`, `s08-01`, `s09-03`, `s11-02`.

### BAJA

**B1 · `goal` de s09 · los 53 minutos no se pueden rehacer** — `both` solo da la cuenta de los balanceadores (31,5 s) y `bars` pone «las dos parejas · ≈ 53 min». Falta que cada servidor va al 99 %. Su M2 lo arregla en la voz; en pantalla conviene la cuenta entera: «servidores al 99 % · 1 − 0,01 × 0,01 = 0,9999 · ≈ 52,6 min · supuesto».

**B2 · `s05-03` · nueve horas no llegan a tres nueves** — 8760 / 8769 = 99,897 %, y nueve horas pasan de las 8 h 45 min 36 s que el vídeo acaba de dar como límite. Redondeado sí es 99,90 %. Además, en s07 la barra del encaminador es de 8,76 h y no de 9; con «redondeando» las dos conviven.
Propuesto: «<steady> {formula}La disponibilidad es el tiempo bueno dividido entre el ciclo entero, el bueno más el malo. Aquí salen, redondeando, otra vez tres nueves.»

**B3 · `s04-02` · frase de 21 palabras** — Propuesto: «<thoughtful> {works}Si el operador corta dos horas cada mes para sus trabajos, son veinticuatro al año. Y en su informe no aparecen.» La de `s01-02` ya la arregla su M1.

**B4 · ficha R16 y dosier §14 · la página de AWS está marcada como histórica** — El texto sigue diciendo lo mismo, pero AWS avisa arriba de que es «for historical reference only» y remite al Well-Architected Framework. No cambia ningún dato; conviene anotarlo junto a la fuente.

### Cuentas rehechas con un script (`nueves-cuentas.mjs`)

| Dato | Resultado |
|---|---|
| 99,9 % al año / al mes | 525,6 min = 8 h 45 min 36 s / 43,2 min |
| 99,99 % al año | 52,56 min |
| Línea y encaminador en serie | 0,998001 · 1050,7 min = 17 h 31 min |
| Cadena entera de la sede | 0,997900 · 1103,7 min = 18 h 24 min |
| Con repuesto (1 h de recuperación) | 638,6 min = 10 h 39 min, «menos de once» |
| Con repuesto y segunda línea al 99,9 % | 113,6 min = 1 h 54 min, «menos de dos» |
| Un tercer balanceador | ahorra 0,5 min |
| Q2 | A, 10 h; B, 5 h |

### Lo que se pidió mirar

- **Repuesto en el armario**: bien tratado. Acorta el tiempo de recuperación y la avería sigue ocurriendo; en ningún sitio se cuenta como dos en paralelo.
- **Segunda línea**: encaja con la lección, que pide una salida independiente (`:238-250`), y va como propuesta. Falta la condición de M2. El orden (repuesto y después línea) no contradice ese check, donde el repuesto no es una opción.
- **Contrato y mantenimiento**: bien explicado en s04; se pierde en Q3 (A1) y en el cierre (M1).
- **ENS**: correcto. En el texto del BOE que tengo guardado no sale ningún porcentaje de disponibilidad; op.cont.4.2 pide «un tiempo máximo», sin cifra.
- **Q4**: no repite. `op4m1q8` y `ob-op4-004` dan lo compartido y piden juzgar la cuenta; aquí se da la caída y se busca la causa. La regla es la misma y `s09-06` la cuenta justo antes, así que es fácil, pero la clave es única.
- **Q1 y Q2**: claves únicas. No las he visto en la lección, el banco de op4 ni `op4s1`.

### Fuentes abiertas y límites

- **Leídas en la página oficial**: AWS, pilar de fiabilidad, «Availability» (definición, mantenimiento, fórmula, serie y paralelo, tabla); RD 311/2022 en el BOE, op.cont.
- **Duración**: 518,6 s de estimación en la ficha. Mis textos suman unas 15 palabras; los de `nueves-voz.md`, bastantes más. Hay que volver a medir contra los 560.
- Nada tocado en el repositorio.
