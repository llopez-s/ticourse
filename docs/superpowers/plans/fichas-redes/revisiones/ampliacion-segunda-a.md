# Ampliación · segunda pasada de exactitud (a): campus, remoto, gestion, dns-ad y medidas

2026-12-02. Solo los arreglos y sus costuras. Leídos enteros los cinco `narration.json` y los `goal` de `storyboard.json`, y
contrastados con las lecciones (`op/` = `src/data/opo/`), el banco y la fila `mp.per.3` del dosier op6. `build-timeline
--estimate` se ha pasado en una copia aparte.

| Vídeo | BLOQUEA | MEDIA | BAJA | Estimación |
|---|---|---|---|---|
| campus-arcedo | 0 | 1 | 1 | 575,1 s |
| remoto-arcedo | 0 | 0 | 1 | 544,8 s |
| gestion-arcedo | 0 | 1 | 2 | 558,0 s |
| dns-ad-arcedo | 0 | 0 | 1 | 555,4 s |
| medidas-arcedo | 0 | 0 | 2 | 543,7 s |

Los cinco pasan sin errores. Un script ha comprobado que todos los cues de `requiredCues`, de los `goal` y de `sfx` existen en la
voz, sin duplicados. Los únicos nombres entre comillas invertidas que no son cues de su escena son referencias a propósito
(`s02-alcance` en remoto; `rule-c` en s06 y `rule-e` en s10 de gestion, las dos correctas) y el campo `tag`.

## 1. MEDIA de la primera pasada

| Id | ¿Resuelta? |
|---|---|
| CA1 (campus, tarjeta s08-07) | Sí. «RFC 7938, hoja y espina: solo EBGP (BGP externo)». La voz («usa solo BGP externo») sigue atribuida al documento (`op/op2-m1.ts:92`) |
| RA1 (remoto, tarjeta s05-02) | Sí. «No hay DTLS 1.1» está en la tarjeta (`op/op2-m3.ts:70`) |
| E1 (gestion, `goal` s10 `sctp`) | Sí en pantalla. La voz ha vuelto a juntar el transporte obligatorio con el registro del Consorcio al mover el segmento: ver GA1 |
| E2 (gestion, `goal` s06) | Sí. Conmutador cualquiera, «explicación general» hasta `newer` |
| E1 (dns-ad, s09-02) | Sí. «enseña cómo firma cada ayuntamiento», y «resumen» solo en s09-04 y s10-02, los dos correctos (`op/op3-m2.ts:144`) |
| MD1 (medidas, pregunta 4) | Sí. `mp.per.3` aplica en las tres categorías (dosier op6, línea 248), así que «Ahí sí vale un dos» es cierto. Voz, enunciado, opciones y `goal` coinciden |
| MD2 (medidas, `goal` s06 `notinc`) | Sí. `mp.info.6`: R1 son pruebas de recuperación y R2, una copia en otro lugar (`op/op6-m3.ts:195`); la celda de ALTO pide los dos |

## 2. Hallazgos

### campus-arcedo

**CA-S1 · MEDIA · s13-03, voz (nuevo, sale del recorte para bajar de 575 s).**
- Dice: «Y la VLAN separa las difusiones. De las rutas se encarga la VRF.»
- Qué está mal: se ha perdido «separa». De oído, la VRF es quien reparte o calcula las rutas, y de eso se encarga el protocolo,
  como pregunta y contesta s08-07 («¿Y quién reparte las rutas?»). La VRF separa tablas (`op/op2-m1.ts:130`, `:137`, `:255`).
- Texto (3 palabras menos):
  `<calm> {rule-4}En hoja y espina, otra espina es otro camino. {rule-5}La VLAN separa las difusiones, y la VRF, las rutas.`

**CA-S2 · BAJA · ficha R06, duración.** Da 573,9 s y 1270 palabras; hoy salen 575,1 s y 1273, una décima por encima del tope de
575. Con CA-S1 debería quedar justo por debajo. Volver a pasar la estimación y poner la cifra al día.

### remoto-arcedo

**RA-S1 · BAJA · ficha R08, fila N4.** Dice «s13-01 «Repasemos de fuera hacia dentro»», y la voz es ya «Vamos del portátil al
servidor». Texto: `| N4 | s13-01 «Vamos del portátil al servidor» |`.

### gestion-arcedo

**GA1 · MEDIA · s10-06, voz (nuevo, sale de mover el transporte delante del ejemplo).**
- Dice, seguido: «La norma obliga a admitir el transporte de la pantalla. UDP y TCP son opcionales. **Así aparece**, por ejemplo, un
  puesto de la sede hablando con el proxy.»
- Qué está mal: «Así» se refería a s10-04 («manda el resumen al servidor»). Ahora cae detrás del transporte, y se oye que ese
  registro del Consorcio llega por el transporte obligatorio, SCTP. El de la lección va por UDP 4739 (`op/op3-m6.ts:230`). Es lo
  mismo que E1 corrigió en pantalla.
- Texto (+4 palabras, unos 1,5 s; hay sitio):
  `<clear> {record}Ya en el servidor, se ve, por ejemplo, un puesto de la sede hablando con el proxy. Unos cuarenta y ocho megas, en menos de seis minutos.`

**GA2 · BAJA · s08-06, voz.** «La severidad viaja en un número, junto con la facilidad, que dice qué clase de programa **lo**
manda»: «lo» solo puede ser el número. Lo que manda el programa es el mensaje (`op/op3-m6.ts:143`). Texto (+1 palabra):
`<steady> {pri}La severidad viaja en un número, junto con la facilidad, que dice qué clase de programa manda el mensaje.`

**GA3 · BAJA · ficha R33, línea 21.** Propone s10-05 como primer recorte porque el transporte «sigue en el rótulo». Si sale el
segmento, sale su cue `sctp`, y con él el rótulo que necesita `op3m6q7`. Quitar s10-05 de los recortes posibles.

### dns-ad-arcedo

**DA1 · BAJA · s06-03, voz.** Al alargar la primera frase, «Este mensaje hace el cambio» queda detrás del aviso entre servidores,
y «este» puede entenderse como el NOTIFY, justo al revés (`op/op3-m2.ts:111`, `:226`). La tarjeta lo aclara. Texto (mismas palabras):
`<engaging> {notify}No lo confundas con el aviso que se mandan los servidores, que solo dice que algo ha cambiado. {change}La actualización hace el cambio.`

### medidas-arcedo

**ME1 · BAJA · s12-01, voz.** «Así que, **del anexo**, cinco cosas»: la quinta es «compensar es cambiar», y las compensatorias están en
el artículo 28.3, no en el anexo (`op/op6-m3.ts:115`, `:231`). Texto (una palabra más):
`<cheerful> {recap}Así que, de las medidas, cinco cosas. {rule-1}Tres bloques, organizativo, operacional y de protección, y el código te dice cuál.`

**ME2 · BAJA · s01-02, voz.** «cómo se lee la tabla, cuánta madurez pide…»: parece que la madurez la pide la tabla, y está en el
apartado 6 del anexo (`op/op6-m3.ts:141`). Mismo caso que MD4. Texto (una palabra más):
`<confident> {title}Son las medidas del anexo dos. {promise}Vas a ver cómo se lee la tabla, cuánta madurez se pide y tres apellidos que se confunden.`
En el chip del `goal` de s01, «cuánta madurez se pide».

## 3. Preguntas tocadas

| Pregunta | ¿Una sola respuesta? | ¿Copia algo? |
|---|---|---|
| medidas 4 (concienciación, incidentes, inventario) | Sí: con mínimo L3 solo falla la que está en L2 | No. `op6m3q3` y el check piden el nivel de una categoría; `labs-op6.ts:257` clasifica la concienciación por bloque; ningún ítem del banco op6 va de madurez |
| medidas 3 (solo cambia la entrada) | Sí: R3 ya cumple el corchete y falta R4 | No. `op6m3q7` y `ob-op6-017` son de otras medidas |
| dns-ad 3 (`trapWhy`) | Sí | No |
| dns-ad 4 («adjunta esa clave»; voz «encadenada hasta la raíz») | Sí: con la cadena entera no cabe la isla de seguridad | No. `ob-op3-009` es el caso sin DS |
| campus 5 (solo cambia la entrada) | Sí: solo se mueve una VLAN, y la otra se queda en la tabla de antes | No. `op2m1q7` y `ob-op2-007` eligen la herramienta |

Las preguntas de remoto y de gestion no han cambiado.

## 4. Prueba del quiz, viendo solo el vídeo

«Sí, con rótulo»: hace falta leer un rótulo o una tarjeta que está en pantalla mientras la voz habla de ello.

| op2m1 (campus) | ¿Se razona? | op2m3 (remoto) | ¿Se razona? |
|---|---|---|---|
| q1 | sí (s02-03) | q1 | sí (s02-03, s03) |
| q2 | sí (s02-05) | q2 | sí (s04-03) |
| q3 | sí (s06, s07) | q3 | sí, con la tarjeta de s05-02 |
| q4 | sí (s06-06) | q4 | sí (s05-03 a s05-05) |
| q5 | sí (s08-05, s08-06) | q5 | sí (s07-04, s07-05) |
| q6 | sí, con la tarjeta de s08-07 | q6 | sí (s04-04) |
| q7 | sí (s10-04) | q7 | sí, con rótulo `ztna` (s09-07) |
| q8 | sí (s12-02) | q8 | sí (s11-03, s11-04) |

| op3m6 (gestion) | ¿Se razona? | op3m2 (dns-ad) | ¿Se razona? | op6m3 (medidas) | ¿Se razona? |
|---|---|---|---|---|---|
| q1 | sí, con rótulo `ports` (UDP) | q1 | sí (s08-02, s08-04) | q1 | sí (s02) |
| q2 | sí (s06-04) | q2 | sí (s11-01) | q2 | sí, por el contenido (s10-02, s10-03) |
| q3 | sí, con rótulos (s06-06, s06-07) | q3 | sí (s02-03, s02-06) | q3 | sí (s08-05, s12-03) |
| q4 | sí (s04) | q4 | sí (s04-02, s04-03) | q4 | sí (s06-04) |
| q5 | sí (s08-07) | q5 | sí, con la tarjeta de s06-03 | q5 | sí, con la fila `info4` (s04-04) |
| q6 | sí (s08-09) | q6 | sí (s06-04 a s06-06) | q6 | sí (s10-03) |
| q7 | sí, con rótulo `sctp` (s10-05) | q7 | sí (s09-04) | q7 | sí (s06-05 a s06-07) |
| q8 | sí (s10-01 a s10-03) | q8 | sí (s02-07) | q8 | sí (s06-02, s06-03) |

Ningún «parcial» ni «no». Los dos parciales de la primera pasada (`op2m1q6` y `op2m3q3`) quedan cubiertos.

## 5. Bien, no tocar

- campus: los carteles en s10-03, s10-04 y s11-02, y las tres celdas de `mp.com.4` en s12-02, que casan con medidas.
- remoto: «se autentican» y «Con EAP dentro» (`op/op2-m3.ts:57`), y la entrada de s05-01.
- gestion: «Volvamos a lo que le llega al servidor. Lo segundo…», que casa con «Primero» (s02-01) y «Tercero» (s10-01); s04-06 y s06-07.
- dns-ad: «guarda y firma un resumen de esa clave», porque la última clave nombrada es la pública; «una agenda» en s06-04.
- medidas: s06-03 y s06-04 con los niveles en «medio» y «alto», y los tres mínimos dichos con su categoría en s12-03.
