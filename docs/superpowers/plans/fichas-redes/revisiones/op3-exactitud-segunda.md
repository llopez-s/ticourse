# Segunda pasada de exactitud · op3 (servicios de red)

Revisor de exactitud, 2026-11-28. Solo lectura. Alcance: lo que cambió entre `3832e508` y `18264508` en `video/` y
`docs/superpowers/plans/fichas-redes/R1*` (aplicación de `op3-exactitud-a.md`, `op3-exactitud-b.md` y
`op3-naturalidad.md`). Fuentes: `src/data/opo/op3-m1.ts` a `op3-m5.ts`, el dosier
`docs/superpowers/sources/2026-11-26-op3-fuentes.md`, el registro `docs/superpowers/canon/arcedo.md`, los supuestos
`src/data/opo/supuestos/op3s*.ts` y las preguntas de los demás `video/*`. No he ejecutado build-timeline, así que no hay
nada generado que borrar.

**Cifras tocadas, rehechas con `node -e`:**

- hora P3: 10 min = 600 s. Es más que los 300 s (5 min) de Kerberos y menos que los 1000 s (16,67 min) de PANICT. Está
  entre STEPT y PANICT, así que se corrige de un salto si persiste (s04-06). Bien.
- dhcp P2: con la 58 a 3 h y la 59 a 6 h desde las 08:00 salen T1 11:00 y T2 14:00 (la marcada). Por defecto, T1 12:00,
  T2 15:00 (la trampa, «siete octavos de ocho horas» = 7 h, bien dicho en s05-03) y expiración 16:00. Bien.
- dns: la negativa dura min(900, 3600) = 900 s = 15 min. Bien. Pero ver DNS-1: el SOA no trae solo dos plazos.
- hora P2 (solo cambió la voz): δ = (50 − 0) − (45 − 5) = 10 ms. Bien.

**Resumen:** ningún BLOQUEA. Las ocho preguntas cambiadas siguen teniendo una sola respuesta correcta. Ninguna repite un
check, el quiz, un supuesto ni otro vídeo: busqué IXFR, receptor GPS, diez minutos, WPAD y DHCPDECLINE en todos los
`video/*/narration.json` y solo aparecen en estos vídeos, salvo «diez minutos» en vídeos de Halden sin relación con
NTP. Hay dos MEDIA: una frase nueva que no es verdad (dns s04-05) y un enunciado que se puede leer al revés (hora P1).

---

## dns-arcedo (R11)

**DNS-1 · MEDIA · s04-05, voz.** Dice: «Con la negativa llega el registro que abre la zona, que trae dos plazos. Y la
negativa dura el más corto de los dos.» Problema: el SOA no trae dos plazos. Trae su TTL y cuatro campos de tiempo,
REFRESH 3600, RETRY 900, EXPIRE 1 209 600 y MINIMUM 900 (`src/data/opo/op3-m1.ts:156-172`). El propio vídeo pone en
pantalla, en s06 (`goal` de s06-copias), «REFRESH 3600 s · RETRY 900 s · EXPIRE…» sobre ese mismo SOA. El número sale
bien por casualidad (RETRY también vale 900), pero la regla es falsa tal como se oye, y un opositor que se quede con «el
más corto de los plazos del SOA» fallará en otra zona. Lo que dice la lección son dos números concretos, el campo MINIMUM
y el TTL del propio SOA (RFC 2308 §5, `op3-m1.ts:117`; la tarjeta lo dice bien).
Arreglo, que mantiene la idea de naturalidad (no nombrar MINIMUM en voz, la tarjeta ya lo hace):
`{soa}Con la negativa llega el registro que abre la zona. {min}Y la negativa dura el menor de dos números, uno de sus campos y el tiempo de vida del propio registro. {fifteen}En el Consorcio, quince minutos.`
Son unas cinco palabras más (s04-cache tiene `wordBudget` 135). Si hay que compensar, en s04-01 se puede quitar «Volvamos
a la gestora.» (la libreta ya la sitúa). En la ficha R11, en «Lo que se lee», cambiar «dos plazos».

**DNS-2 · BAJA · s03-01, voz de la pregunta 1.** «¿Le llega con la marca o sin ella?» No es falso, pero en voz la
pregunta queda en sí o no (la mitad de probabilidad) y s02-05 acaba de decir «Solo puede ponerla quien tiene la zona»,
así que casi se contesta sola. El panel sí obliga a elegir el porqué (dos «A 0» con motivos distintos; «no pidió
recursión» cae por el RD = 1 del enunciado). Si se quiere que la voz mida el porqué, como el panel:
`¿Le llega con la marca o sin ella, y por qué?` (tres palabras más). Opcional.

**Bien, no tocar:** s02-01 («No sabe ir de servidor en servidor», como el rótulo «no recorre el árbol»); s02-03 («La
primera, la raíz»); s02-04 («el del proveedor, que guarda la zona»); s04-03 («una hora como mucho», coherente con «es un
máximo»); s05-03 («y aquí lo hay»: www tiene A, `op3-m1.ts:178`); el «por TCP» de la pregunta 3, que cierra bien la
salida del SOA único por UDP (RFC 1995 §2, dosier:190), y la voz de s07-03 («y el secundario lo tiene», coherente con el
enunciado); s06-04 («hace que mire antes»). `targetSec` 305 y `wordBudget` 132 en s02, sin efecto en la exactitud.

---

## dns-ad-arcedo (R12)

**DA-1 · BAJA · `goal` de s07-p3, nota nueva «y del operador a los autoritativos, tampoco».** Es lo habitual y lo que
supone la lección (DoT y DoH cubren el tramo hasta el primer resolutor, `op3-m2.ts:176`, `:191`), pero dicho en absoluto
no es exacto: hay cifrado oportunista del resolutor a los autoritativos (RFC 9539, experimental), y la lección no dice
nada del tramo del operador. Arreglo de una palabra: «y del operador a los autoritativos, normalmente tampoco».

**DA-2 · BAJA · s04-04, la imagen nueva casi da la pregunta 2.** «Las cajas de reserva solo abren si las principales
están cerradas. Eso es la prioridad…» es correcto (RFC 2782, dosier:162-163), y la pregunta 2 sigue pidiendo aplicarlo
(ver que «prioridad 10» es la reserva, contra la trampa del peso igual). No hay dos respuestas. Lo anoto porque la
imagen dice ya casi la opción correcta («a DC2 solo si DC1 no contesta»). Si se quiere separar más, en s04-04: «Las de
reserva esperan apagadas mientras haya principales abiertas.» Opcional.

**Bien, no tocar:** la opción 0 de la pregunta 1 («ya se puede conectar») se distingue sin ambigüedad de la correcta
(«se ven un nombre y una dirección»), y s03-03 («Conectarse desde fuera no se puede…») coincide con el `trapWhy` y con
`op1-m2.ts:114`; «en el listín, la zona pública» en s03-01 enlaza bien con s02-03 («Ese es el listín»); s06-01 y su
`goal` ponen el ataque en el resolutor, que es donde valida DNSSEC (`op3-m2.ts:211`), y s06-02 sigue coherente; los
puertos «389 LDAP · 88 Kerberos (RFC 4120)» y `_msdcs` como cosa de Microsoft (`op3-m2.ts:88-89`); s05-03 («y aquí no
empatan»); s07-03 («se abre en el primer resolutor»); «En la lección, los dos controladores empatan en todo» (el ejemplo
es de la lección, no del registro; sigue diciéndose).

---

## dhcp-arcedo (R13)

**DH-1 · BAJA · s03-03, «El aviso de declinar no es un no a la oferta».** Literalmente es discutible: el DHCPDECLINE sí
es un no, a la dirección que le han dado, porque ya la usa otro (`op3-m3.ts:36`; dosier:284). Lo que no hace es
descartar las otras ofertas, que es justo lo que mide la trampa. Arreglo, misma longitud:
`{trap-1}El aviso de declinar no sirve para descartar ofertas. Lo manda el puesto cuando ve que su dirección ya la usa otro equipo.`

**DH-2 · BAJA · s06-01 a s06-05, singular y plural.** s06-01 dice «El servidor está en el CPD», s06-02 ahora dice «se la
manda directamente a los servidores» y s06-04 y s06-05 vuelven al singular. Los dos servidores no se presentan hasta
s07-01 («En el Consorcio hay dos servidores»). No es falso, pero el plural llega sin aviso. Arreglo en s06-01:
`{hops}Ahora, un problema de distancia. Los servidores están en el CPD, y una difusión no cruza un encaminador.` (s06-04
y s06-05 pueden seguir en singular: hablan del que contesta).

**Bien, no tocar:**
- s05-01: «una concesión de ocho horas en la que el servidor manda sus propios tiempos» y «¿Cuándo pide la renovación a
  todos?» cierran la lectura de las 16:00. La pregunta 2 sigue sin parecerse a `op3m3q1` (T1 por defecto) ni a `op3s1`
  f1t5 ni a `op3s2` f4t3/f4t4, que usan siempre los valores por defecto. Es la única con la 58 y la 59.
- s07-02 («Cada servidor atiende la mitad de los números»), s08-02 y la rejilla de 256 casillas «no tienen por qué ser
  seguidos»: es lo que respaldan `op3-m3.ts:192`, `:202` y el 50:50 del registro (`arcedo.md:292-294`).
- s09-01 («no tiene prefijo IPv6», `arcedo.md:90`), s09-06 («Con solo la O, el servidor no da la dirección, pero sí
  otros datos»), s09-07 y s10-03 (RDNSS en el anuncio, RFC 8106, `op3-m3.ts:222`); la imagen del comedor con M y O.
- El rótulo de s12, «el DHCP-Trust no los frena», usa el término de la lección (`op3-m3.ts:261`, atributo DHCP-Trust) y
  no dice que esos mensajes pasen sin más. Bien.
- s11-06 sin la frase «El estándar equivalente lo tienes en pantalla»: la pantalla sigue mostrando SAVI-DHCP (RFC 7513)
  en `norfc`, sin que la voz lo anuncie. Sin problema.
- s12-03 y s13-01, sin cambio de contenido.

---

## hora-arcedo (R14)

**HO-1 · MEDIA · s03-01, `scenario` de la pregunta 1, se puede leer al revés.** Dice: «Supuesto: el Consorcio conecta un
receptor GPS directamente a NTP1, que pasa a tomar la hora de él. Hoy anuncia estrato 2 porque la toma de servidores
públicos.» El «Hoy» va después del cambio, así que se lee como el estado posterior: «ya conectado, hoy anuncia el 2»,
que choca con la pregunta («¿Qué estrato anuncia… con el receptor conectado?») y da pie a defender la opción «Estrato 2»,
que es justo la trampa. Arreglo: poner primero lo de hoy.
`"scenario": "Hoy NTP1 anuncia estrato 2, porque toma la hora de servidores públicos. Supuesto: el Consorcio le conecta directamente un receptor GPS, y NTP1 pasa a tomar la hora de él."`
Solo pantalla; la voz no cambia.

**HO-2 · BAJA · pregunta 1, casi contestada por s02-03.** s02-03 dice «Arriba está la referencia, por ejemplo un receptor
GPS, y el servidor que la tiene enchufada es el estrato uno», con el mismo ejemplo que la pregunta, unos veinte segundos
antes. Lo que la pregunta sigue midiendo es la trampa (contar el receptor como un escalón) y la respuesta es única. No
viene de esta pasada (la frase ya estaba), pero entra en el criterio. Si se quiere que la pregunta aplique la regla a un
caso nuevo, basta con cambiar el ejemplo de s02-03:
`{s1}Arriba está la referencia, por ejemplo un reloj atómico, y el servidor que la tiene enchufada es el estrato uno.`
y en el `goal` de s02-estratos, «reloj atómico · reloj de referencia (por costumbre, estrato 0)». La lección pone los dos
ejemplos de referencia (`op3-m4.ts:58`). Opcional.

**HO-3 · BAJA · `goal` de s07-p3, paréntesis nuevo.** «(más que los 5 de tolerancia del dominio y menos que los 1000 s
de pánico)». Las cifras están bien (600 s, entre 300 y 1000). Dos detalles por si acaba en pantalla: le falta la unidad
al 5, y «más que la tolerancia del dominio» puede hacer pensar que el dominio deja de funcionar. Con toda la red adelantada
a la vez, la pregunta no va de eso, y la lección no dice qué pasa con los inicios de sesión en ese caso. Si es nota para
quien monta la escena, que no salga en pantalla. Si sale, mejor así: «10 min: por debajo de los 1000 s (≈ 17 min) en que
NTP se para, así que la aceptan». Así se ve por qué los servidores la dan por buena, que es lo que necesita la pregunta.

**Bien, no tocar:** «adelanta diez minutos» en la voz y el enunciado de la pregunta 3 cierra la defensa de «Solo NTP1 y
NTP2» (por debajo del pánico); s07-03 («garantiza quién da la hora, no que sea buena», `op3-m4.ts:134`, `:150`) y
«conviene proteger»; s01-02 («con los ajustes de serie», los 5 min de Microsoft con la RFC 4120 configurable); s02-03
(«cada uno de esos pasos se llama estrato», coherente con la calle de s02-02); s05-01 y s05-03 (10 ms, trampa 50 ms);
la frase final de s08-04 y su `goal`, iguales.

---

## proxy-arcedo (R15)

**PX-1 · BAJA · pregunta 2, opción C con la RFC dentro.** «Un gateway (RFC 9110), también llamado proxy inverso» es
correcta (RFC 9110 §3.7, `op3-m5.ts:29`), pero es la única opción que cita una norma. Eso da una pista de forma, y la RFC
9110 define también el proxy y el túnel. Arreglo: dejar la opción como «Un gateway, también llamado proxy inverso» y que
la RFC salga en el rótulo de `ok-2` o en la tarjeta. El cambio de `q` («¿Qué tipo de intermediario es ese equipo?»), que
era lo que pedía P2, se mantiene.

**Bien, no tocar:**
- El `trapWhy` y s05-03, «lo pone la red de quien navega», separan bien la interceptación del gateway, también con el
  reenvío del 443 al ADC del Consorcio (`arcedo.md:357`, `op3-m5.ts:31`, dosier:571-573). s04-07 («sin que el navegador
  se entere») es coherente con eso.
- La opción A de la pregunta 3, «Leer el contenido cifrado (HTTPS)…», ya no se puede defender con el host del CONNECT.
  Única correcta, la D.
- La pregunta 1: «Sin extras del fabricante» en voz encaja con «comportamiento básico» en pantalla (excepciones de
  producto, `op3-m5.ts:203`). Única correcta, EAPOL.
- s06-04 («y, más tarde, prueba nombres de su dominio») no contradice el orden DHCP → SLP → DNS de la pantalla
  (`op3-m5.ts:144`). s06-07 («por DNS acabaría…») ya no se presenta como la única razón (`op3-m5.ts:150`).
- «tres paradas» (s01-02, s08-01, s08-03) y el léxico «DNS» → «de ene ese».
