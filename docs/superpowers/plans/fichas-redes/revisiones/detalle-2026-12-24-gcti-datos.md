# Revisión de datos: GCTI s1m6 (24-12-2026)

Vídeos: `fuentes-analista` (G11) y `evidencia-analista` (G12). No he tocado el repo.

**Recuento:** ALTA 0 · MEDIA 4 · BAJA 7. Aparte, 4 erratas de la lección, con su arreglo.

## Lo que se pidió comprobar

- **Fechas (script): bien.** 02-07-2026 menos 90 días = 03-04; menos 30 = 02-06. El 02-07 es jueves. Del 27-02 al 02-07 hay 125 días.
  La marca `1731398440.512` es 2024-11-12 08:00:40 UTC, así que «12 de noviembre de 2024» es correcto.
- **Horas y zonas: bien.** Correo 02-03 09:41 UTC y cadena del EDR «mismo día», sin zona (canon §2; cabeceras y cadena de s2m1 en `s2.ts`).
  Ningún guion da minutos entre los dos.
- **Retenciones: bien las cifras** (`s3.ts:68-69`: EDR 90, proxy/netflow 30). Falta el DNS: hallazgo M3.
- **Tarjetas: ninguna contesta un ítem de s1.** Comparadas las 11 con los quizzes y checks de s1m6, `s1m4q12`, `s1m5q11`, el banco
  `gb-s1-*`, `fc101`–`fc140` y la prueba de nivel (12 preguntas, ninguna de este tema). Del resto de quizzes de s1m1 a s1m5 me apoyo en la comprobación de las fichas. Las más justas:
  - «Observation Point: donde se observan los paquetes» solo descarta una opción del check de IPFIX (la clave es Exporter).
  - «Sysmon 11, FileCreate» solo descarta un distractor (check de Sysmon 3 y `gb-s1-009`).
  - «Indicator life cycle: cada hallazgo lo vuelve a empezar» se parece a `gb-s1-037`, pero ese ítem es de F3EAD.
  - «Retención en Meridian…» repite datos del enunciado de `s1m6q4`, no la conclusión.
- **Las 4 preguntas para pensar** tienen una sola respuesta defendible. La de los minutos es el ejemplo resuelto de `s1-m6.ts:254`, no un ítem.
- **Términos ingleses: bien usados.** atomic / computed / behavioral, revealed → matured → utilized, regex como computed, volatile data,
  filtering / aggregation / normalization, observation point, which host / which process. NetFlow v9 e IPFIX, con su estatus correcto.
- **Marcas:** los `requiredCues`, las marcas de la voz y las citadas en los `goal` coinciden en las 20 escenas. 2 `think` y 3 `intercept` en cada vídeo.
- **Fuentes de fuera, abiertas hoy: sostienen lo que dicen los guiones.**
  - Sysmon (Microsoft Learn): el 3, «disabled by default»; el 11, ficheros «created or overwritten»; el 22, consultas DNS «cached or not».
  - 4688 (Microsoft Learn): el campo Process Command Line está vacío por defecto.
  - Squid: hora en segundos UTC con milisegundos. RFC 7011: Observation Point, «where packets can be observed».
  - NIST SP 800-92: el ejemplo de los 45 segundos y los dos minutos, y filtering / aggregation / normalization. NIST SP 800-86: lo volátil se
    pierde al apagar.
  - Hutchins et al.: definición de indicator, regex como computed y el ciclo.

---

## MEDIA

**M1 · `evidencia-analista` · `s08-01`** — «La consola va a decir cero resultados haya pasado algo o no» es falso tal como está.
- Solo vale para las fechas que ya no se guardan. Dentro de la retención, un contacto registrado saldría.
- **Texto propuesto:** «<serious> {reply-ii}Para las fechas que ya no guardas, la consola dirá cero, pasara algo o no. {gap}Del final de febrero al
  dos de abril, esas fuentes ya no tienen telemetría. Son los registros que mandan los equipos y la red.»

**M2 · `evidencia-analista` · `s09-02`** — El párrafo modelo calla un contacto que Meridian ya conoce.
- El aviso del 2 de julio es sobre `cdn-sync-status.example` (`goal` de s07). Ese dominio **envió el correo trampa del 2 de marzo**:
  `Received: from mx1.cdn-sync-status.example` (cabeceras de s2m1 en `s2.ts`; canon §2). V8, ya publicado, une las dos fuentes:
  «incidente propio · correo del 02-03».
- El vídeo usa ese correo en s04 y ese dominio en s07 sin decir que van juntos. El párrafo no miente, porque busca equipos que contactaran con el
  dominio, pero se deja la prueba que sí se guardó de esas fechas, justo lo que `s08-03` acaba de salvar.
- **Texto propuesto** (se conserva el borrador de `s09-01` y su «no lo puedes defender»):
  «<confident> {rewrite}Escríbelo así. No vemos contactos en el EDR desde el tres de abril, ni en el proxy desde el dos de junio. De antes
  solo conservamos lo guardado con el caso, como el correo de marzo, que salió de ese dominio.»
- `goal` de s09, al final de la versión nueva: «De antes solo se conserva lo guardado con el caso: correo del 02-03-2026, enviado desde ese dominio».
- Aviso: esa relación se enseña en s2m1, después de s1m6. V13 y V8 ya la han publicado y no está en la lista de lo que no se destripa (canon §4).

**M3 · `evidencia-analista` · `s07-04`** — El DNS desaparece justo al buscar un dominio.
- `s03-02` lo presenta como una de las cuatro fuentes, y G11 enseña que para un nombre afina más que la IP. Aquí se afirma que «solo te puede
  hablar el EDR» y que «no te queda nada» de los equipos sin él.
- El CMF (`s3.ts:63-75`) no tiene fila para el DNS interno: no se sabe si se guarda ni cuánto. El «Passive DNS» no dice qué equipo de
  Meridian preguntó. La explicación de `s1m6q4` limita el resultado «to the listed sources only».
- De paso, el EDR no cubre el 1 y el 2 de abril: «de abril y mayo» se pasa un poco.
- **Texto propuesto:** «<thoughtful> {onlyedr}De esas tres, en casi todo abril y mayo solo te puede hablar el EDR. ¿Y el DNS? No sabes cuánto se guarda,
  así que pregúntalo antes de buscar.»
- `goal` de s07: añadir «DNS · plazo sin confirmar» y dejar en pantalla el equipo sin agente.

**M4 · `fuentes-analista` · `s09-02`, `s05-04`** — «Aquí solo llegues hasta el nombre» da por hecho que el beacon pasó por el proxy y que este no descifra.
- La ficha promete no decir ninguna de las dos cosas, y el curso no lo aclara: `s1-m6.ts:128` describe flujos hacia la IP de fuera, y una
  opción de `s2m1q8` habla del beacon «recorded in the proxy logs».
- `s05-04` empieza igual («Con el beacon no tendrías tanta suerte»), aunque ahí el `goal` sí lo rotula como supuesto.
- **Texto propuesto:**
  - `s09-02`: «<clear> {what}Qué pidió el programa lo miras en el proxy, si pasó por ahí. Y si no lo descifra, solo llegas hasta el nombre. {which}Qué
    programa fue te lo dice el EDR de la estación.»
  - `s05-04`: «<serious> {tls}Si el beacon pasa por aquí, no tendrás tanta suerte, porque va cifrado. Un proxy que no lo descifra solo apunta el nombre
    del servidor y el puerto.»
  - `goal` de s09: «proxy · si pasó por él · sin descifrar, solo nombre y puerto».

## BAJA

**B1 · `fuentes-analista` · `s05-06`** — «Solo dice que no pasó por él» también es demasiado: el registro puede haber caducado (30 días) o no haberse guardado.
- **Propuesto:** «<firm> {reply-ii}De cerrado, nada. Como mucho, te dice que no pasó por él. {direct}Un programa puede intentar salir por su cuenta, así
  que compáralo con los flujos.»

**B2 · `fuentes-analista` · `s02-03`** — «Al CISO le faltan tres… ¿Y qué programa fue?», pero `s02-02` acaba de decir que el EDR ya apuntó lo de dentro
(`s1-m6.ts:25`, `:287`).
- **Propuesto:** «<engaging> {questions}El CISO quiere tres respuestas, y saber de dónde sale cada una. ¿Ha llamado algún equipo más? ¿Qué pidió ese programa? ¿Y qué
  programa fue?»

**B3 · `fuentes-analista` · `s09-04`, `s10-02`** — «Tienes que entrar en el equipo» suena a iniciar sesión en él. La fuente es lo que el equipo registró
(EDR, Sysmon), y G12 enseña a no tocarlo a la ligera.
- **Propuesto** `s09-04`: «…Si es which host, tira de la red. Si es which process, mira lo que registró el propio equipo.»
- **Propuesto** `s10-02`: «<steady> {order}Si no sabes qué equipos mirar, empieza por la red. Si ya tienes uno señalado, mira lo que registró él.»

**B4 · `fuentes-analista` · `s08-03`** — La voz dice «cada fichero nuevo» y la tarjeta «creado o sobrescrito». La tarjeta es la correcta (Microsoft).
- **Propuesto:** «…{file}Y el once, cada fichero que se crea o se sobrescribe, como aquel ejecutable.»

**B5 · `evidencia-analista` · `s09-03`** — Falta decir en qué equipos se buscó. La explicación de `s1m6q4` pide «sources, devices and dates», y los equipos
sin agente no están en el EDR.
- **Propuesto:** «<clear> {three}La frase dice qué has buscado, en qué fuente y desde cuándo. Si hay equipos sin EDR, dilo también. Así, quien la lea sabe
  hasta dónde llega.»

**B6 · `fuentes-analista` · `s09-01`** — Para «¿ha llamado alguien más?» falta el proxy, que también une equipo y nombre (`s1-m6.ts`, tabla de fuentes).
- **Propuesto:** «<engaging> {answer}Ya puedes contestar al CISO. {who}¿Ha llamado alguien más? Busca el nombre en el DNS y en el proxy, y la IP en los flujos.»
- `goal` de s09: «DNS y proxy, por el nombre · flujos, por la IP».

**B7 · canon §5 (puntos 73–78) y §7, G11** — Citan líneas y escenas del guion anterior (`s07-01`, `s09-01`, `storyboard.json:157`) que ahora están en
G12 o ya no existen. Hay que rehacer esas citas al congelar. No afecta a los guiones.

---

## Erratas de la lección (sin tocar)

**L1 · `s1-m4.ts:90` frente a `s1-m6.ts:254`: la errata es `s1-m4.ts:90`.**
- `:254` coincide con el artefacto original (s2m1, «EDR PROCESS CHAIN (host ENG-WS-041, mismo dia)», sin zona), con el canon §2 y con V13, ya
  publicado. Buscando en todo `src/data` de GCTI, solo s1m4 (`:90` y `:543`) pone el EDR en UTC. Con `:90` tal cual, quien venga de s1m4 puede contestar
  «tres minutos» a la pregunta para pensar de s04.
- **Propuesto `:90`:** «Parsear los logs del proxy y llevarlos a un formato común, con todas las marcas de tiempo convertidas a UTC.»
- **`s1m4q12` no cambia de clave.** Empieza por «Suppose», pero también pone el EDR de Meridian en UTC. Para quitar el roce:
  «…match them against EDR data already converted to UTC».

**L2 · `s1-m6.ts:96`: sí es errata, por dos motivos.**
- «No queda ninguna fuente interna» choca con `:25` y con el correo del 02-03, que viene de ese mismo dominio y sigue en el caso. Lo que
  falta es telemetría que buscar, y solo en las fuentes citadas. Por lo mismo sobra «no hay datos de ese periodo».
- Busca un dominio en el netflow, y `:83` dice que un flujo normalmente no lleva el nombre. Ahí se busca por sus IP.
- **Propuesto:** «…con 30, el proxy y el netflow solo hasta el 2 de junio (en el netflow se busca por las IP del dominio, no por el nombre). Del 27 de
  febrero al 2 de abril, esas fuentes ya no conservan telemetría; solo queda lo que se guardó con el caso. La conclusión no es «no hubo actividad», sino «no
  hay telemetría de ese periodo en estas fuentes», y el informe lo dice como limitación.»
- `s1m6q4`: la clave sigue siendo la mejor y su explicación ya acota. Ganaría con «no telemetry kept before it» en vez de «no internal data before it».

**L3 · `s1-m6.ts:348`:** «nunca contenido» contradice `:83` y `:122`. Propuesto: «normalmente, sin contenido».

**L4 · `s1-m6.ts:287`:** «el ejecutable que escribió el PowerShell» da por resuelto lo que el canon deja abierto (§5, puntos 19 y 75). Propuesto: «el
ejecutable escrito en `C:\ProgramData`».

## Lo que no he podido cerrar

- Por dónde salió el beacon de Meridian y si su proxy descifra: el curso no lo aclara. Por eso M4 va en condicional.
- Si Meridian guarda el registro de su DNS: no está en el CMF.
- **DNS con proxy: hueco de la lección, sin cambio en la voz.** Con un proxy configurado, el nombre puede resolverlo el proxy, y en el DNS saldría él y no
  el equipo. Chromium lo documenta para Chrome (`net/docs/proxy.md`: «name resolution is always deferred to the proxy»). No lo he
  comprobado para otros programas. Como mucho, una nota en pantalla en s06: «con proxy, puede preguntar el proxy».
- Los textos propuestos tienen frases de 20 palabras o menos, sin «:» ni «;». Falta la estimación de duración.

---

## Consulta: ¿puede `evidencia-analista` s04-02 decir «09:44, sin zona»? (`gcti-voz.md`, M2)

**Sí, es compatible. Aplicar, con una condición: corregir `s1-m4.ts:90` (L1) antes de publicar el vídeo.**

- **Canon `:54`: compatible.** La hora ya existe: 02-03, 09:44:12, «sin zona», el acceso directo. V13 la enseñó en pantalla. «El primer paso» es correcto.
- **Prohibición de los minutos: se respeta.** El canon (§7, V13) veta afirmar el orden («nunca «tres minutos después»»). Aquí se dan las dos
  horas y la respuesta explica por qué no se pueden restar. Ni la voz ni la pantalla deben decir «tres», ni siquiera tachado.
- **`s1-m6.ts:254`: compatible.** «Mismo día, sin zona» resume la cadena de s2m1, que sí lleva horas (`s2.ts:76-83`). No hay que cambiarla.
- **`s1-m4.ts:90`: choca, y más que antes.** Si el EDR marcara en UTC, la resta valdría y la respuesta del vídeo sería falsa. El choque ya
  existía; con la hora dicha se nota. Conviene ajustar también `s1m4q12`, como propone L1.

**Texto:** vale el `s04-02` de `gcti-voz.md`, y su `goal` («EDR · ENG-WS-041 · 02-03 · 09:44 · sin zona»). Con la hora dicha, retocaría `s04-04`:
«<firm> {answer}Todavía no lo puedes decir. Restar es fácil, pero no sabes si las dos horas hablan de lo mismo. Si el EDR escribe en hora local,
la cuenta puede variar una hora o más.»
- Se quita «Hasta podría parecer que el equipo cayó antes de recibir el correo». Con las horas delante, invita a hacer la conversión y a
  discutir cuál es la zona. En el `goal`, la tira se desliza, pero sin quedar por delante del correo.
- Al congelar, anotar en el canon §7 que G12 dice las 09:44 en voz, sin zona y sin minutos.

**Si se prefiere no dar la hora:** «{edr}El EDR también apunta la hora del primer paso en el equipo, pero no dice de qué zona es.» Así se
entiende que falta la zona y no la hora.

**Cotejo con los otros puntos de `gcti-voz.md`**
- **M3 (`s04-05`): compatible** con `:254` y con el canon. Aplicar.
- **A1 (`s08-01`): coincide con mi M1.** Vale su texto, con un matiz por el DNS: «…al dos de abril, esas fuentes ya no tienen telemetría…».
- **M7 (`s09-02`) y mi M2 se juntan:** «<confident> {rewrite}Escríbelo así. No hemos encontrado contactos con ese dominio. El EDR llega hasta el tres de abril,
  y el proxy, hasta el dos de junio. De antes solo queda lo guardado con el caso, como el correo de marzo, que salió de ahí.»
