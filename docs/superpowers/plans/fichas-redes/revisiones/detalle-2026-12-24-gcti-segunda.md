# Segunda lectura: GCTI s1m6 (24-12-2026)

Leídos enteros los dos `narration.json` y `storyboard.json`. **MEDIA 2 · BAJA 3.** Las dos MEDIA nacen de textos que propuse yo.
Marcas, tarjetas, preguntas, mensajes y emociones cuadran en las 20 escenas.

## MEDIA

**M1 · `evidencia-analista` · `s09-02`** — En el párrafo modelo, «El EDR llega hasta el tres de abril» se entiende al revés.
- En s07 se cuenta hacia atrás y se sigue bien. Pero esto es la frase de un informe: quien la lea suelta entiende que los datos del EDR **acaban** el 3 de
  abril. Además, `s09-03` dice que la frase aclara «desde cuándo», y la frase dice «hasta».
- **Voz:** «<confident> {rewrite}Escríbelo así. No hemos encontrado contactos con ese dominio. En el EDR hemos mirado desde el tres de abril, y en el
  proxy, desde el dos de junio. De antes solo queda lo guardado con el caso, como el correo de marzo, que salió de ese dominio.»
- **`goal`:** «Sin contactos con el dominio. EDR, desde el 03-04-2026; proxy, desde el 02-06-2026. De antes solo se conserva lo guardado con el caso: correo
  del 02-03-2026, enviado desde ese dominio».

**M2 · `evidencia-analista` · s04, `goal` (`answer`)** — La animación pedida es imposible.
- La tira del EDR (09:44) «se desliza adelante y atrás una hora entera… sin llegar a quedar por delante del correo» (09:41). Una hora atrás son las
  08:44, así que queda por delante. La voz está bien y no cambia.
- **`goal`:** «La segunda tira se suelta del eje y queda flotando, sin sitio fijo, con el rótulo «si fuera hora local · puede variar una hora o más»
  (`answer`)».

## BAJA

**B1 · `fuentes-analista` · `s05-05`** — `s05-04` pasó a condicional («Si el beacon pasa por aquí, no tendrás…») y esta sigue en pasado («has ganado… no te
daba»), como si hubiera pasado por el proxy.
- **Voz:** «<confident> {name}Aun así ganas algo que el flujo no te da, el nombre. Con él separas el dominio del atacante de sus miles de vecinos.»

**B2 · `fuentes-analista` · `s09-04` y `s10-02`** — Dos segmentos casi seguidos acaban igual, «mira lo que apuntó el propio equipo».
- **`s10-02`:** «<steady> {order}Si no sabes qué equipos mirar, empieza por la red. Si ya tienes uno señalado, busca en sus propios registros.»

**B3 · `evidencia-analista` · `s05-07`** — «Te saldrán también equipos que entraron en otra web» pasó de posible a seguro. La lección solo dice que otro equipo que
hable con esa IP «no tiene por qué» hablar con el C2 (`s1-m6.ts:128`).
- **Voz:** «<firm> {which}Si buscas solo por la IP, te pueden salir también equipos que entraron en otra web, porque la comparten miles. Mejor busca la secuencia
  entera.»

## Mirado y sin cambios

- `evidencia` s04, en voz: da las 09:41 UTC y las 09:44 sin zona, y nunca los minutos. Sigue en pie la condición de corregir `s1-m4.ts:90` antes de publicar.
- `evidencia` s05-03 a s05-06: los tres tipos y la expresión regular, correctos. s07-04 a s08-03: fechas, retenciones, DNS y chat cuadran.
- `fuentes` s02-03 y s09-01 a s09-04: las tres preguntas tienen su respuesta, con el proxy en condicional. s08-03 y su tarjeta dicen lo mismo.
- Los dos cierres encajan entre sí: las doce preguntas quedan para después del segundo vídeo, y el segundo las recoge.
