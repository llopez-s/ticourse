# Segunda pasada de exactitud · op3m6 · `gestion-arcedo` (R33)

Revisor de exactitud, 2026-12-01, solo lectura. Alcance: lo que cambió tras `op3m6-exactitud.md` y
`op3m6-naturalidad.md`, según «Revisiones aplicadas (2026-12-01)» de `R33-op3m6.md`. Leídos enteros
`video/gestion-arcedo/narration.json` y `storyboard.json`; contrastados con `src/data/opo/op3-m6.ts` (`op`) y las RFC.
RFC 2578 §7.1.6 y §7.1.10 consultadas hoy en rfc-editor.org (texto literal abajo); RFC 2863 §3.1.6, 5424, 5425/5426 y 7011,
de memoria y contra la lección.

**Ningún hallazgo BLOQUEA.** Las tres preguntas siguen teniendo una sola respuesta defendible (claves 2, 0 y 1; trampas
1, 1 y 2), con opciones, claves y trampas sin cambios.

## Hallazgos

1. **BAJA · s03-03, voz de la trampa 1 (G-5).** «… no sirve, porque ese número lleva sumando **desde el último
   reinicio**.» Vuelve a afirmar en la voz lo que el hallazgo 3 de la primera pasada quitó del `trapWhy`. La RFC 2578 lo
   dice así (§7.1.6, y la misma frase en §7.1.10 para Counter64): «Counters have no defined "initial" value, and thus, a
   single value of a Counter has (in general) no information content». Además, voz y `trapWhy` ya no dicen lo mismo, y
   §9 punto 6 de la ficha («El `trapWhy` … ya no lo afirma») se queda a medias. Texto propuesto (Δ −1, conserva los cues):
   `<firm> {trap-1}Dividirlo entre cinco minutos no sirve, porque ese número lleva sumando desde mucho antes. {rule-a}Dos lecturas, la resta y el tiempo.`
   (La explicación ahora queda confirmada por la cita literal: el punto 6 de §9 puede quitar «de memoria, por comprobar».)

2. **BAJA · s04-07 (G-9).** «los manda por TLS, **con entrega confirmada** y cifrados». Lo que confirma la llegada es el
   TCP que hay debajo, no syslog: la RFC 5425 no trae acuse de cada mensaje, y si se corta la conexión se pueden perder
   mensajes en vuelo. Además, frente a «que no confirma nada» de s04-06, sugiere un acuse de recibo por mensaje. La lección
   y el rótulo `tls` dicen «fiable y cifrado» (`op:195`, explicación del check `op:209`). Texto propuesto (Δ 0):
   `<confident> {tls}Por eso el Consorcio, donde puede, los manda por TLS, con entrega fiable y cifrados.`

3. **BAJA · solo en la ficha, textos que se han quedado viejos** (el `narration.json` manda, pero quien grabe o revise
   lee la ficha):
   - l. 28 y §9 punto 4: «una interfaz de un conmutador de la sede» → hoy la voz dice «una interfaz de la sede» (G-3).
   - l. 48: «Una interfaz que pierde el enlace es Error (3)» → «llega como Error (3); la severidad la pone el equipo».
   - l. 59 y l. 82: citan «desde el último reinicio» / «acumula desde el reinicio»; se ajustan si se acepta el hallazgo 1.

4. **BAJA (cosmético) · storyboard, `goal` de s04:** «… 7 Debug», (`scale`)»: sobra la coma antes de `(`scale`)`.

## Comprobado y correcto

- **Trampa y explicación de P1:** `trapWhy` «Ese número viene de mucho antes del último sondeo, no de cinco minutos»
  (70 car.) es cierto y coincide con la RFC 2578. s03-02 bien. Clave única: «otra lectura … dividir la diferencia».
- **«Severidad»:** s04-03 «La gravedad, que aquí llaman severidad, va del cero al siete» y s04-04 «el cero es lo peor, una
  emergencia, y el siete, la depuración» = RFC 5424, tabla 2 (`op:146-158`). Cue `order` con la flecha «más grave» hacia el 0,
  coherente con la escala de arriba abajo y con `rule-b` de s05. P2: «¿Qué severidades deja pasar?», clave 0–3 única.
- **«Llega aquí como un tres» y su rótulo:** correcto. La RFC 5424 dice que los valores de facilidad y severidad «are not
  normative» y es el originador quien elige; ejemplos de la columna del Consorcio (`op:152`, `:155`). Rótulo `down` «PRI 187
  = facilidad 23 (local7) × 8 + severidad 3 · la severidad la pone el equipo»: 23 × 8 + 3 = 187.
- **64 bits y el sondeo de cinco minutos (s02-07/s02-08):** 2³² × 8 ÷ 10⁹ = 34,36 s a 1 Gbit/s; con 300 s, unas 8,7 vueltas.
  MON1 sondea cada 5 min (`op:32`, canon). El razonamiento «por eso … el de sesenta y cuatro» es el de la RFC 2863 (`op:42`).
- **Rótulo `hc`** «obligatorio en interfaces de más de 20 Mbit/s»: coincide con RFC 2863 §3.1.6 (más de 20 Mbit/s,
  contadores de octetos de 64 bits; desde 650 Mbit/s, también los de paquetes).
- **«La vía clásica, que no confirma nada»** (s04-06): UDP 514, RFC 5426, sin confirmación; la pérdida sin aviso está
  en la propia RFC (`op:195`). Rótulo `udp` coherente.
- **«Acaba o caduca»** (s06-04) y `goal` «al cerrarse o caducar un flujo»: = `op:221` («termina o caduca») y tabla `op:30`.
  El sujeto implícito de «manda» es «el propio conmutador» de s06-03: bien.
- **Escena previa a P3** (s06-06, «estimar el total … tiene su precio»; `small` = «¿y qué se pierde?»): ya no adelanta la
  respuesta y hace todavía más claro que la opción 1 («ya no se pueden estimar») es falsa. **Respuesta** s07-02 («en los
  flujos no existen») y trampa s07-03 («Perder paquetes, no. Mirar no es tocar, y el tráfico pasa entero»): correctas; la
  inferencia del muestreo como parte de la medición, no del reenvío, ya estaba confirmada en la primera pasada.
- **Entrada de P3** («Cambio de escenario. En otra red …») y rótulo «otra red, no el Consorcio»: no atribuye muestreo al
  Consorcio.
- **Segmentos divididos y renumerados:** s02-01…s02-08 y s04-01…s04-07 contiguos; los 49 cues de la voz coinciden uno a uno
  con los `requiredCues` de las ocho escenas, sin cue sobrante ni faltante (incluidos `fast` en s02-07, `hc` en s02-08 y
  `order` en s04-04). Las claves del mapa `sfx` (`poll`, `wrap`, `down`, `tls`, `export`, `ok-*`, `trap-*`) siguen existiendo.
  Las referencias a segmentos del resto de la ficha (s02-04 y s06-05 para recortar, TLS en s04-07, syslog en s04-03/s08-02,
  s05-01, s06-04, s07-01, s07-03) apuntan al segmento correcto.
- **Otros textos reescritos** (G-1 kilómetros, G-3 «interfaz de la sede», ≈ 50 Mbit/s; G-12 «Del cero al tres»; G-17;
  G-18 «cuánto tráfico pasa», capítulo y chip; cierre «Syslog dice qué pasó»): sin errores. DIST1 está en la sede
  (`reg:494`).

**Recuento:** BLOQUEA 0 · MEDIA 0 · BAJA 4 (dos en la voz: s03-03 y s04-07; dos en la ficha o el storyboard).
