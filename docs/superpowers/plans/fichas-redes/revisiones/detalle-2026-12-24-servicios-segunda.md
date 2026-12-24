# Segunda lectura · servicios (gestion, registros, proxy, acceso-red, salud)

Resultado: 0 ALTA, 1 MEDIA, 5 BAJA. Las 20 claves son únicas. Ningún cue sin voz ni voz sin cue, ninguna emoción repetida seguida, y preguntas y tarjetas dentro de los límites (contado con un script).

## MEDIA

**M1 · `proxy-arcedo` · `s10-05` y `s08-03` · la regla se dice justo antes de preguntarla** — La correcta de la Q4 es única. Pero `s10-05` termina con «decide la primera que se cumple», que es la respuesta y casi la tarjeta, y la pregunta empieza en la frase siguiente. No se puede quitar sin más: sin ese dato, quien no programa no puede descartar que gane la segunda regla. Se arregla contándolo en `s08`, donde ya se ven las reglas, y dejando en `s10-05` solo las varias salidas. (La redacción de `s10-05` la propuse yo en la primera vuelta.)
- `s08-03`: «<engaging> {rules}El del Consorcio deja tres cosas sin proxy. Los nombres de una sola palabra, los del dominio interno y las direcciones internas escritas con números. {rest}Mira una regla tras otra y se queda con la primera que se cumple. Si no se cumple ninguna, toca el proxy.»
- `s10-05`: «<engaging> {order}¿Y si un día falla el proxy? El archivo puede dar varias salidas, en orden. Si no responde la primera, el navegador prueba la siguiente.»
- `goal` de s08: las tres reglas, numeradas de arriba abajo, y «decide la primera que se cumple» en `rest`.
- `goal` de s10, en `order`: «Vuelve el archivo con dos salidas en una misma línea, «separadas por punto y coma · la siguiente, si falla la anterior»». Se quitan de ahí las reglas numeradas.

## BAJA

**B1 · `salud-arcedo` · `s04-01`** — Desde `s02-07` el B está fuera del reparto, y aquí se pregunta cómo hacer que el balanceador lo saque. Además, la frase de «Imagina» tiene 21 palabras.
Propuesto: «<intrigued> {q1}El ayuntamiento ya tiene su página, pero la hicieron deprisa. Imagina que el B vuelve y pierde la base de datos. Contesta con un doscientos y un texto que dice vuelva más tarde. ¿Qué cambias en el balanceador para que lo saque?»

**B2 · `salud-arcedo` · `s06-01`** — El mismo hilo: el B no vuelve hasta `s07-01`, así que el A que se reinicia sería el único en marcha, y el consejo de `s06-03` («sácalo tú antes») dejaría la web sin servidores.
Propuesto: «<curious> {q2}En el ayuntamiento se pregunta cada diez segundos, y hacen falta tres fallos seguidos. Supón que los dos servidores están en marcha y reinician el A sin avisar. Durante quince segundos rechaza todas las conexiones. ¿Qué hace el balanceador?»

**B3 · `proxy-arcedo` · `s10-03`** — «Ese segundo intento» no se sabe cuál es: `s10-02` cuenta tres pasos (el servidor de direcciones, el dominio interno y el más general), y el segundo sería el interno, que no tiene peligro. Lo demás coincide con `op3-m5.ts:144` y `:150`.
Propuesto: «<thoughtful> {public}En el Consorcio, ese dominio más general ya es el público, que se gestiona fuera. {risk}Y quien responda con un archivo suyo decide por dónde sale toda la navegación.»

**B4 · `acceso-red-arcedo` · `s08-01` (Q3)** — «Un portátil propio» puede entenderse como personal, y la correcta dice ahora «como cualquier otro portátil de la casa».
Propuesto, voz: «<intrigued> {q3}En otra red sacan del armario un portátil de la casa. Lleva un año sin actualizarse, pero su credencial aún vale. Solo hay ochocientos dos punto uno equis, sin más controles. ¿Qué pasa al enchufarlo?»
Propuesto, `scenario`: «Otra red, con 802.1X y sin más controles. Enchufan un portátil de la casa que lleva un año sin actualizar. Su credencial sigue siendo válida.»

**B5 · `registros-arcedo` · `s05-02`** — Al partir la pregunta en dos segmentos, el segundo empieza sin verbo, tras una pausa y con otra emoción.
Propuesto: «<intrigued> {q2}El servidor apunta la una y cuarenta y tres, y cincuenta y siete segundos, hora universal. ¿Cuándo falló la copia?»

## Mirado y bien

- **acceso-red** `s09-06`, `s10-01` y `s10-02`: 16:10 − 40 min = 15:30, dentro de A (07:40-15:40). Las dos concesiones duran ocho horas, como dice `s09-02`. Voz, pantalla y `goal` coinciden.
- **salud** `s07-02` y `s07-03`: dan lo que hace falta para la Q3 sin contestarla. `s07-01` encaja con sacar el B a mano.
- **gestion** `s05`, `s08` y `s09`: los dos tamaños, el tiempo en marcha y la respuesta sobre la comunidad cuadran con pantalla y `goal`.
- **registros** `s02-06`: 187 = 23 × 8 + 3, igual que en pantalla. Quitar `s07-06` no deja nada colgando: el dato sigue en pequeño en `ipfix` y ninguna pregunta depende de él.
- Otras frases de 21 palabras o más, que no propongo tocar si ya se dieron por buenas: `registros` `s01-02` y `s07-05`, `acceso-red` `s02-05`, `salud` `s01-02`.
