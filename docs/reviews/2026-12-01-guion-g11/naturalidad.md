# G11 `fuentes-analista` · revisión de naturalidad (2026-12-01)

Revisión de solo lectura de `video/fuentes-analista/narration.json` contra las doce reglas de «Narración hablada»
(`docs/superpowers/plans/2026-09-25-lesson-videos.md` §1), las convenciones de `fichas-gcti/estado.md` y los guiones
GCTI vecinos (`dato-a-juicio`, `niveles-audiencia`, `ciclo-pir`, `falacias-cti`, `feedback-madurez`, `stix-isac`, y un
`grep` sobre los 27 `narration.json` con `"track": "gcti"`). `tlp-comunidades` no existe en este checkout.

Comprobaciones mecánicas: ninguna oración pasa de 21 palabras; ninguna etiqueta de emoción se repite en dos segmentos
seguidos; no hay `;`; ningún host, hash, IP ni dominio en voz (solo el puerto y la hora, justificados en la ficha). No
he lanzado `build-timeline --estimate` porque escribe ficheros.

**Recuento: 0 BLOQUEA · 11 MEDIA · 10 BAJA.**

Tiempo: las propuestas MEDIA suman unas 45–50 palabras (≈ 17–18 s), de 561 s a ≈ 579 s, dentro del tope de 600. Si se
quiere quedar donde estaba, al final van los recortes que lo compensan.

---

## BLOQUEA

Nada. El guion suena hablado casi entero; lo que sigue son frases que se oyen escritas o que dejan al espectador sin
antecedente.

## MEDIA

**M1 · `s08-03` — «el correo» sin antecedente.** Es el primer «correo» de la historia: el gancho no dice que todo
empezó con un correo trampa, y quien vea G11 suelto no sabe de cuál se habla. Además, la pregunta para pensar depende
de él. «La cadena del EDR» tampoco se ha definido (ver M7).
> `<curious> {mail}Vuelve a Meridian. El correo trampa que abrió la puerta llegó a las [09:41|nueve y cuarenta y uno], hora UTC. La cadena de procesos que vio el EDR es del mismo día, pero sus horas no dicen en qué zona están.`

(+7 palabras.) La oración del EDR queda en 20 palabras.

**M2 · `s04-03` — «equipo» se oye como «equipo de personas».** En todo el vídeo, «equipo» significa ordenador, pero
«otro equipo de la casa habla con…» suena a otro departamento. Además «habla… está hablando» se repite. (Vale también
para `s01-03`, «el software de seguridad del propio equipo», que puede oírse como «del propio equipo de seguridad».)
> `s04-03`: `<engaging> Ahora resulta que otro ordenador de la casa también conecta con esa misma IP. ¿Está hablando con el atacante?`
>
> `s01-03`: `<calm> {pieces}Pues lo sabes a trozos. El software de seguridad de la propia estación apuntó lo que pasó dentro, y el SOC vio después las llamadas hacia fuera.`

La tarjeta para pensar puede seguir como está o pasar a «Otro ordenador conecta con esa IP. ¿Con el atacante?» (51 caracteres).

**M3 · `s02-01` — falta el puente entre el gancho y los indicadores.** El gancho promete fuentes y el capítulo arranca
con «Empieza por lo que sacas de una intrusión», sin decir por qué se habla ahora de indicadores. La regla 4 pide que
cada capítulo anuncie lo que viene.
> `<focused> {paper}Antes de mirar las fuentes, mira qué sacas de ellas. Un dato que describe la intrusión de forma objetiva, algo que se puede comprobar y no una opinión, es un indicador.`

(Mismo número de palabras.)

**M4 · `s02-03` — «un correo» es ambiguo.** De oído, «un correo» es un mensaje, y un mensaje no es atomic. Lo atomic es
la dirección.
> `<steady> {atomic}Los primeros no se pueden partir sin que pierdan el sentido, como la IP del servidor o una dirección de correo. Son los atomic.`

(+2 palabras.)

**M5 · `s02-05` — el nombre va antes que la idea.** «Las peticiones del beacon, esas llamadas a casa…» nombra primero y
explica después, y «expresión regular» no se explica. Esta es la escena de la trampa, así que conviene que se entienda
a la primera.
> `<mischievously> {regex}Y aquí está la trampa. A esas llamadas a casa cada minuto se les llama beacon. Una expresión regular, un patrón de texto que reconoce sus peticiones, parece describir un comportamiento. Pues no, también es computed.`

(+6 palabras.)

**M6 · `s02-07` + `s02-08` — el ciclo en una sola frase y un «o sea» que vuelve atrás.** «Se revela… madura como búsqueda
guardada y se utiliza al buscarlo» encadena tres verbos abstractos (y «búsqueda… buscarlo»). Luego el «o sea, que» de
`s02-08` resume el *tipo*, no el ciclo que se acaba de contar, y «el tipo lo marca cómo está hecho» lleva el orden
cambiado.
> `s02-07`: `<warm> {cycle}Y cada indicador tiene su vida. Primero se revela, al reconstruir la intrusión. Luego madura, cuando lo guardas como búsqueda. Y se utiliza cuando lo lanzas contra los demás equipos.`
>
> `s02-08`: `<satisfied> {wrap-i}En inglés, revealed, matured y utilized. O sea, que lo que marca el tipo es cómo está hecho el indicador, no lo que parece describir. Y el ciclo, en qué punto de su vida está.`

(+12 palabras entre las dos.)

**M7 · `s06-03` — «qué cadena lo dejó ahí».** «Cadena» no se ha explicado (es la cadena de procesos), y la pregunta
indirecta adelantada entre comas suena escrita. Al definirla aquí, `s08-03` (M1) ya puede decir «la cadena».
> `<thoughtful> {only-host}En la estación de Meridian, los flujos solo habrían visto la conexión al [443|cuatro cuatro tres]. Pero qué programa la abrió, y qué cadena de procesos lo llevó hasta ahí, eso solo te lo cuenta el equipo.`

(+5 palabras.)

**M8 · `s06-02` — EDR, nombre antes que idea, y una vuelta al gancho que se pierde.** El gancho ya habló del «software de
seguridad de la propia estación»: aquí está la ocasión de cerrarlo y nombrarlo.
> `<steady> {edr}¿Te acuerdas del software de seguridad del principio? Recoge sin parar lo que pasa en cada equipo, de los procesos a las conexiones, y busca ahí señales de ataque. Se llama EDR.`

(+6 palabras.)

**M9 · `s06-05` — segundo «Y ojo con» del vídeo, y «su registro… no se apunta».** `s05-03` ya abre con «Y ojo con el
tráfico cifrado» (también `<warning>`); dos en tres escenas se nota. «Su registro de conexiones por proceso no se
apunta» se lee más que se dice.
> `<warning> {defaults}Eso sí, hay cosas que vienen apagadas. Las conexiones de red de cada proceso, por ejemplo, no las apunta si no se lo pides.`

**M10 · `s07-05` — «lo volátil» nunca se nombra como tal, e «ir primero» es vago.** La idea está en `s07-01`/`s07-02`
(solo existe con el equipo encendido), pero falta el «eso se llama…». Además «ir primero» no dice qué se hace.
> `<firm> {volatile}Eso que se pierde al apagar es lo volátil. Por eso, en un equipo encendido, se recoge primero, memoria, conexiones y procesos. Y después, el disco.`

(+5 palabras.)

**M11 · `s08-01` — el SIEM como «una fuente más», y «retención» no se dice nunca.**
- «Recibe los registros de las demás» hace del SIEM una de las fuentes. Mejor idea primero y nombre después:
  > `<engaging> {siem}Ninguna fuente lo ve todo, así que se juntan en un mismo sitio. Ese sitio es el SIEM, que recibe los registros de todas y los pasa a un formato común.`
  (+5 palabras.)
- **`s09-03`**: la tarjeta dice «Fuera de la retención», pero la voz nunca dice «retención». Es el término de examen
  (log retention), y la web del banco es el sitio natural para nombrarlo:
  > `<calm> Como la web del banco, que no te enseña los movimientos de hace años. Ese plazo es la retención.`
  (+5 palabras.)

## BAJA

**B1 · `s03-01` (intercept y respuesta) — «flujo» y «dirección completa» antes de tiempo.** El mensaje usa «flujos» y «la
dirección completa» antes de que la voz los explique, y «dirección» puede oírse como dirección IP. La respuesta puede
dar la idea en una frase:
> intercept: `Mira los flujos, que ahí sale hasta la web que visitó. Sin líos.` (64 caracteres)
>
> `s03-01`: `<sarcastic> {reply-i}Ojalá, EMBER FOX. Un flujo es el apunte que deja cada conversación por la red, y no la guarda. Solo la resume.`

(+8 palabras; si aprieta el tiempo, solo el cambio del mensaje.)

**B2 · `s03-05` — «cuyo» es de texto escrito.**
> `<engaging> {everyone}A cambio, sale barato de guardar. Y ve a todos los equipos que pasan por ese punto de la red, tengan algo instalado o no.`

**B3 · `s04-01` — se oye como telegrama.** La segunda oración no tiene verbo y «por el 443» sin «puerto» es la primera
vez que sale el número.
> `<curious> {beacon}Mira cómo se ve el beacon en los flujos. Salen registros de la estación hacia la IP del servidor, por el puerto [443|cuatro cuatro tres] y de tamaño parecido.`
>
> `s04-02`: `<firm> {rhythm}Y llegan cada minuto, más o menos. Esa regularidad ya justifica investigar, aunque no sepas el dominio ni qué datos salieron.`

**B4 · `s06-01` — el inciso «ahí dentro» entre comas suena escrito.**
> `<serious> {inside}Las fuentes de red ven conversaciones. Las del equipo ven quién las empezó ahí dentro.`

**B5 · `s06-06` — sintagma nominal largo.** «El evento propio de Windows para cada proceso nuevo» pesa.
> `<firm> {cmdline}Y a Windows le pasa algo parecido. Cuando apunta un proceso nuevo, deja vacía la línea de comandos, salvo que actives la política que la incluye.`

**B6 · `s07-01` — «esa prisa» repite la respuesta a EMBER FOX de G03** (`ciclo-pir` s05-01, «Ojo con esa prisa…»), al
mismo adversario y en la misma sección. Y «Hazme caso» suena más insistente que el «vendedor suave» de la tanda.
> `s07-01`: `<concerned> {reply-ii}Apagar a la primera es perder justo lo mejor. Lo que hay en memoria y las conexiones abiertas solo existen mientras el equipo está encendido.`
>
> intercept: `¿Equipo raro? Apágalo ya y copia el disco con calma. Así de fácil.` (66 caracteres)

**B7 · `s07-05` + `s08-07` — dos cierres seguidos que empiezan por «Por eso».** Si se aplica M10, ya no coinciden. Si no,
`s08-07` puede cerrar con la fórmula de la regla 4:
> `<confident> {utc}O sea, que antes de montar una línea de tiempo, sincronizas los relojes y lo pasas todo a UTC.`

**B8 · `s11-01` — «Te llevas tres reglas. Una, …» es el cierre literal de `ciclo-pir` y `feedback-madurez`** (cuatro
veces en GCTI, dos en s1). «Pide la que toca» tampoco deja claro a quién se pide.
> `<calm> {recap}Quédate con tres reglas. {rule-1}La primera, cada fuente contesta a su pregunta, así que pregúntale a la que toca.`
>
> `s11-02` y `s11-03`: «La segunda,…», «Y la tercera,…».

**B9 · `s01-04` — «Hoy ves qué…» repite el gancho de `falacias-cti`** («Hoy ves qué es una falacia»). Puede quedarse;
como alternativa:
> `<engaging> {promise}Hoy vas a ver qué pregunta contesta cada fuente de datos y qué se le escapa. Y cómo se dice en un informe lo que no se pudo ver.`

**B10 · Varios — muletillas menores.**
- **Segmentos que empiezan por «Y»:** son 8 de 62, dos parejas seguidas (`s06-05`/`s06-06` y `s10-02`/`s10-03`). M9 y B5
  ya quitan uno; en `s10-03` vale «El distractor de siempre es el flujo».
- **«Piensa en» (`s03-02`)** abre la analogía igual que `falacias-cti` y `feedback-madurez` (9 en GCTI). Alternativa:
  «Es como el extracto de tu banco.»
- **`s09-02`**: «Cada fuente guarda un tiempo» → «Cada fuente guarda sus datos un tiempo».
- **`s06-04`**: «y con hora UTC» va pegado al final; mejor «Y siempre en hora UTC».

---

## Recortes, si se quiere volver a ~561 s

En total, unos 18 s:
- `s02-02`: quitar «y cada uno tiene su nombre en inglés» (−2,5 s; `s02-08` ya lo dice).
- `s03-06`: quitar «No son lo mismo.» (−1,5 s; la pantalla lo enfrenta).
- `s09-02`: quitar «En Meridian,» (−1 s).
- `s09-06`: «Y del final de febrero al dos de abril, nada.» (−1,5 s; `s09-07` lo explica).
- B1 solo con el cambio del mensaje, sin tocar la voz (−3 s frente a la propuesta).
- `s04-04`: quitar «Y el flujo no te dice a cuál iba.» (−2,5 s; `s04-05` lo repite enseguida).
- `s06-06`: con B5 queda en el mismo tiempo; quitar «Y a Windows le pasa algo parecido» si aprieta (−1,5 s).
- `s02-08`: quitar la frase nueva «Y el ciclo, en qué punto de su vida está» si no convence (−2 s).

## Lo que está bien

- **El gancho funciona.** La pregunta del CISO («¿Eso cómo lo sabemos?») es corta y de verdad, y «Pues lo sabes a trozos»
  contesta como una persona. La promesa llega dentro de los primeros 12 s.
- **Una sola imagen, bien llevada.** El extracto del banco (s03) vuelve como la web del banco (s09), como pide la regla
  6. No está en ningún otro GCTI y no choca con la lista de `estado.md`. La «foto» de lo volátil, que también vuelve en
  `s07-04`, es la de la lección y no compite con el extracto. La agenda del DNS es una frase suelta, sin peso.
- **EMBER FOX respeta la tanda.** Ningún «analista» y ningún «no te compliques» (el de G03), y cada mensaje trae un
  error de método concreto que la respuesta corrige. «Ojalá, EMBER FOX» y «Que no salga nada no siempre quiere decir
  eso» son respuestas vivas.
- **Las preguntas para pensar son decisiones breves con respuesta y motivo.** «No tiene por qué» y «Todavía no lo sabes»
  suenan naturales y no repiten fórmula.
- **El cierre es correcto:** tres reglas y una sola acción. «Pregúntate quién pudo verlo» remata bien la idea del vídeo.
- **Bien resuelto:**
  - los identificadores fuera de la voz;
  - los «o sea, que» de `s02-08` y `s04-05`;
  - el cierre de la retención (`s09-07`), limpio y sin adornos;
  - el humor solo en el marco («Y a dormir», «Ojalá»);
  - las tarjetas sin adornar.
- **Las frases se pueden decir:** ninguna pasa de 21 palabras, hay conectores hablados («pues», «así que», «o sea») y
  los dos puntos no se usan como conector.
- **El capítulo 2 no necesita un «o sea» extra en s05.** `s06-01` hace de puente («Las fuentes de red ven
  conversaciones…»), y añadir una frase a s05 la repetiría.
