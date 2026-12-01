# Revisión de exactitud · op3m6: gestion-arcedo (R33)

Revisor de exactitud, 2026-12-01. Fuentes contrastadas: `video/gestion-arcedo/` (`narration.json`, `storyboard.json`,
`video.json`, `lexicon.json`), la ficha `docs/superpowers/plans/fichas-redes/R33-op3m6.md`, la lección entera
`src/data/opo/op3-m6.ts` (`op`), `op3-cards.ts`, el banco reservado `src/data/opo/bank/op3.ts` (`banco`), el registro
`docs/superpowers/canon/arcedo.md` (`reg`, §7c y búsqueda de MON1, DIST1, DIST2, `10.20.10.143`), los supuestos
`op3s1`/`op3s2` y `labs-op3.ts` (ninguno toca SNMP, syslog ni flujos), `gcti-fuentes` [F11], [F12], [F23] y los
`narration.json` de los demás vídeos (solo `capas-halden`, `siem`, `logs-halden` y `fuentes-analista` hablan de SNMP,
syslog o NetFlow, y ninguno contradice este). El dosier de op3 no cubre el tema: donde la lección es la única fuente lo
he contrastado con lo que sé de las RFC 2578, 2863, 3416–3418, 5424–5426, 7011, 5103 y 5475; lo marco «comprobar» donde
no cito texto verificado. No he ejecutado `build-timeline` ni tocado ningún otro fichero.

**Cálculos rehechos** con un script de Node (`scratchpad/op3m6-calc.mjs`):

- 920 148 903 212 − 918 273 645 512 = **1 875 257 700** octetos; × 8 ÷ 300 = **50 006 872 bit/s** ≈ 50 Mbit/s. Correcto
  (voz s02-05, rótulo `rate`).
- sysUpTime: (431 284 300 − 431 254 300) ÷ 100 = **300 s**. Correcto.
- Counter32: máximo 4 294 967 295; vuelta 2³² × 8 ÷ tasa = **3 435,97 s (57,3 min)** a 10 Mbit/s, **343,6 s (5,73 min)**
  a 100 Mbit/s, **34,36 s** a 1 Gbit/s. Coincide con la RFC 2863 (§3.1.6: 57 min, 5,7 min, 34 s, mínimos a plena
  línea). En 300 s a 1 Gbit/s, **8,73 vueltas** («varias vueltas»). Counter64: máximo 18 446 744 073 709 551 615.
  Correctos.
- PRI del mensaje de DIST1: 23 × 8 + 3 = **187** (local7, Error). Correcto.
- Registro IPFIX: 09:02:11.480 → 09:07:56.902 = **345,422 s** (5 min 45,4 s, «menos de seis minutos»); 48 211 337 octetos
  = **48,21 MB** (45,98 MiB; «cuarenta y ocho megas» vale); tasa media 1,117 Mbit/s; **1 373,5 octetos por paquete**
  (48 211 337 ÷ 35 102), dato que uso en la errata E1.
- Muestreo 1/1000 aleatorio (solo ficha): flujo de 3 paquetes visto con probabilidad 0,30 %; de 100 paquetes, 9,5 %.
  Correcto.
- Duración: 324,1 × 0,86 = 278,7 s; × 0,92 = 298,2 s. Correcto.

**Ningún hallazgo BLOQUEA.** Las tres preguntas tienen una sola respuesta defendible (claves 2, 0 y 1, en posiciones
distintas) y ninguna repite ni parafrasea un `check`, el `quiz`, el banco reservado ni los supuestos.

---

## gestion-arcedo (op3m6, R33)

1. **MEDIA · s04-04, voz, y rótulos `down`/`login` de s04.** «Una interfaz que pierde el enlace **es** un tres, un error.
   Un inicio de sesión correcto, un seis». Suena a que la escala de la RFC 5424 asigna cada suceso a una severidad. No lo
   hace: la RFC define los ocho niveles (`op:146-158`, «Nombre (RFC 5424, tabla 2)») y es el **originador**, es decir, el
   fabricante o la configuración del equipo, quien decide con qué severidad sale cada aviso. La lección lo pone en la
   columna «Ejemplo en la red del Consorcio» (`op:147`, `:152`, `:155`). Es justo la simplificación de «atribuir a un
   estándar lo que es del fabricante» que pide vigilar el brief. Arreglo (cuatro palabras más, unos 1,5 s; si hace falta
   tiempo, se compensa con el recorte ya previsto de s02-04):
   «{down}El aviso de una interfaz que pierde el enlace llega aquí como un tres, un error. {login}Un inicio de sesión
   correcto, como un seis, solo informativo.»
   En pantalla, en `down`, añadir pequeño «la severidad la pone el equipo» junto a «PRI 187 = …».

2. **BAJA · rótulo `hc` de s02 (y la misma frase en `op:42` y `fco332`).** «Counter64 · ifHCInOctets (ifXTable) ·
   obligatorio por encima de 20 Mbit/s». En la RFC 2863 el umbral es la **velocidad de la interfaz** (ifSpeed), no el
   tráfico que pasa, y lo que es obligatorio es que el agente **implemente** el contador. Leído así, un opositor puede
   creer que el contador «se activa» al pasar de 20 Mbit/s de tráfico. Arreglo del rótulo: «Counter64 · ifHCInOctets
   (ifXTable) · obligatorio en interfaces de más de 20 Mbit/s». La voz («En los enlaces rápidos se lee el de sesenta y
   cuatro») está bien. Para la lección (`op:42`) y `fco332`: «en interfaces de más de 20 Mbit/s, los de octetos; desde
   650 Mbit/s, también los de paquetes».

3. **BAJA · s03-01, `trapWhy` de la pregunta 1.** «Ese número es todo lo contado desde que se reinició, no lo de cinco
   minutos». Es la frase de la lección (`op:42`), pero la RFC 2578 §7.1.6 es más estricta: los contadores no tienen
   valor inicial definido, así que un solo valor no tiene, en general, información (de memoria, comprobar el texto).
   La pregunta y su clave salen reforzadas; solo la explicación de la trampa afirma algo de más. Arreglo (70 caracteres,
   cabe en el máximo actual): «Ese número viene de mucho antes del último sondeo, no de cinco minutos». La voz s03-03
   («ese número viene de mucho antes») ya está bien. Para la lección, opcional: en `op:42`, «cuánto se ha contado desde un
   origen cualquiera, normalmente el reinicio».

4. **BAJA · s06-04, voz, y rótulo `export`.** «Cuando la conversación acaba, manda el resumen al servidor». La lección
   dice que el exportador envía el registro «cuando un flujo **termina o caduca**» (`op:221`; tabla `op:30`): una
   conversación larga se exporta por tiempo antes de acabar. Arreglo (dos palabras más): «{export}Cuando la conversación
   acaba o caduca, manda el resumen al servidor, normalmente sin el contenido.» En el `goal`, «al cerrarse **o caducar** un
   flujo sale un sobre hacia MON1».

5. **BAJA · s06-02/s06-03, «cada llamada … Un flujo es eso».** Iguala flujo y conversación. En NetFlow v9 un flujo es
   «unidirectional» (`gcti-fuentes` [F11]) y en IPFIX el registro bidireccional es una extensión aparte (RFC 5103, con
   elementos `reverse…`; de memoria, comprobar), así que una conversación TCP suele dar **dos** registros, uno por
   sentido. La lección habla igual de «conversación» (`op:28`, `op:221`, q8 `op:401`), así que **no pido tocar la voz**.
   Solo: mantener el `record` sin flecha de descarga, como ya pide el `goal`; si la lección se corrige según la errata E1
   («envió»), se puede añadir la flecha «puesto → proxy · un sentido».

---

## Las dos posibles erratas de la lección que señaló el escritor

**E1 · MEDIA (lección, no el vídeo) · `op/op3-m6.ts:243`, sentido de los 48 MB.** El escritor tiene razón. El registro
lleva `sourceIPv4Address 10.20.10.143`, `sourceTransportPort 51544`, `destinationIPv4Address 10.20.72.50`,
`destinationTransportPort 8080` (`op:233-236`) y no trae ningún elemento `reverse…`, así que `octetDeltaCount 48211337`
cuenta solo el sentido puesto → proxy (flujo unidireccional, [F11]; RFC 5103, comprobar). Además, 48 211 337 ÷ 35 102 =
**1 373 octetos por paquete**, paquetes casi llenos: en ese sentido viajan los datos. Si fuera una descarga, el sentido
puesto → proxy llevaría sobre todo ACK de 40–60 octetos y sumaría uno o dos MB, no 48. Tal como está, el registro
describe una **subida** de ~48 MB al proxy, y la lectura «descargó» es falsa.
Arreglo recomendado (no obliga a tocar el vídeo, cuyo `record` copia los campos tal cual): en `op:243`, «Lectura: el
puesto 10.20.10.143 envió unos 48 MB al proxy 10.20.72.50:8080 en algo menos de 6 minutos (el sentido contrario, la
respuesta, va en otro registro).» Alternativa, si se quiere una descarga: invertir origen y destino (`sourceIPv4Address
10.20.72.50`, `sourceTransportPort 8080`, `destinationIPv4Address 10.20.10.143`, `destinationTransportPort 51544`);
entonces hay que cambiar también el rótulo `record` del `goal` de s06 («destinationTransportPort 8080» pasaría a
«sourceTransportPort 8080»). No choca con el check de `op3-m5.ts:188` («10.20.10.143 descargó un archivo sospechoso hace
tres días», según el registro del proxy): es otro suceso, sin fecha.

**E2 · MEDIA (lección, no el vídeo) · `op/op3-m6.ts:225`, «Lo que ningún flujo trae es el contenido».** También tiene
razón. La RFC 7011 deja los elementos al registro de la IANA y el dosier de GCTI dice expresamente que «IPFIX nunca lleva
contenido» no se puede afirmar ([F12]); el registro tiene elementos opcionales con contenido, `ipPayloadPacketSection`
(IE 314) y `dataLinkFrameSection` (IE 315) ([F23]), y GCTI `s1m6` ya dice «normalmente». La misma afirmación absoluta está
en `fco336` («No llevan contenido», `op3-cards.ts:51`) y en la explicación de q8 («un flujo no trae contenido»,
`op:407`). Arreglo: `op:225` «Lo que un flujo normalmente no trae es el **contenido**: solo cabeceras y contadores (IPFIX
tiene elementos opcionales para copiar parte del paquete, poco usados).»; `fco336` «Normalmente no llevan contenido.»;
`op:407` «un flujo normalmente no trae contenido». La clave de q8 no cambia: la opción 2 sigue siendo falsa como «lo que
aportan los flujos». El vídeo ya dice «normalmente sin el contenido» (s06-04) y la nota de pantalla «normalmente solo
cabeceras y contadores»; la imagen «pero no lo que dijiste» (s06-02) es la analogía y puede quedarse.

---

## Lo que está bien y no hay que tocar

- **Todos los cálculos** (arriba) y los números en pantalla: lecturas, resta, 50 006 872 bit/s, 4 294 967 295, ~34 s,
  PRI 187, 48 211 337 octetos, horas del flujo.
- **Árbol de OID** `iso(1).org(3).dod(6).internet(1).mgmt(2).mib-2(1)` (`op:38`); `sysUpTime.0` y `ifHCInOctets.10`;
  UDP 161; syslog UDP 514 (RFC 5426) y TLS en TCP 6514 (RFC 5425); IPFIX 4739, versión 10, RFC 7011/STD 77; NetFlow v9
  RFC 3954 informativa; v5 de Cisco con campos fijos (`op:225`). El mensaje `<187>1 …` copiado tal cual de `op:164`.
- **Escala de severidades** 0 Emergency … 7 Debug y «más bajo, más grave» (`op:146-158`); «el canal clásico, sin acuse,
  se puede perder sin que nadie se entere» (`op:195`); «el Consorcio, donde puede, los manda … por TLS» (`op:201`,
  `reg:323`).
- **Hechos del Consorcio**: MON1 `10.20.72.65` en el CPD, sondeo cada 5 min, DIST1 `10.20.99.2`, DIST2 `10.20.99.3`,
  VLAN 99, SNMPv3 authPriv HMAC-SHA-256/AES-128, solo lectura, v1/v2c desactivados, IPFIX de DIST1 y DIST2 a MON1
  (`reg:321-323`); DIST1 como «conmutador de la sede» (`reg:494`, capa 3); proxy `10.20.72.50:8080` (`reg:311`);
  `10.20.10.143` (`reg:339`). Ningún otro vídeo contradice nada de esto.
- **Pregunta 1**: clave única («otra lectura … y dividir la diferencia por el tiempo», `op:42`); las otras tres son
  falsas sin discusión. No parafrasea `ob-op3-036` (`banco:558-567`, pide hacer la cuenta con dos lecturas; aquí se
  pregunta qué falta para poder hacerla) ni el check `op:67-81` (vuelta del Counter32).
- **Pregunta 2**: clave única (0 a 3); «solo la 3» deja fuera lo más grave que pide el enunciado; 16–23 son facilidades
  (`op:143`). Distinta de `ob-op3-035` (`banco:543-556`, descomponer `<98>`), del check `op:178-191` y de q5: ninguna pide
  un rango ni el sentido de la escala. Que el `why` nombre «2 Critical» es contenido de la lección, no una pista del banco.
- **Pregunta 3**: clave única. La opción 1 cae por «ya no se pueden estimar» (se extrapola, `op:221`); la 4 cae por «de
  cada conversación» (los flujos que sí entran en la muestra conservan su clave). **Confirmo la inferencia** que pedía la
  ficha («el tráfico pasa entero», `trapWhy` y s07-03): el muestreo es parte de la medición, selecciona qué paquetes se
  miden y no afecta al reenvío (marco PSAMP, RFC 5474/5475; de memoria, comprobar la cita si se quiere poner en
  pantalla). Ningún ítem del banco ni del quiz pregunta por el muestreo (q8 solo lo usa en una opción falsa).
- **Tarjetas**: las tres son exactas («se escapan los flujos pequeños» es la propia formulación de `op:221`) y ninguna
  repite un ítem del banco.
- «Otra red, con enlaces mucho más rápidos» (s07-01) y el rótulo «otra red, no el Consorcio»: no atribuye muestreo al
  Consorcio, que la lección no fija.
