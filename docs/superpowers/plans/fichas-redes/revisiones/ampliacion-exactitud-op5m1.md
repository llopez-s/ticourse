# Revisión de exactitud de la ampliación · `ldap-arcedo` (op5m1) · 2026-12-02

Solo lectura. Revisado lo nuevo respecto a `origin/main` (s02-07, s04, s05, s10, s11, cierre, rótulos, ficha R28) y sus
costuras con lo anterior, contra `src/data/opo/op5-m1.ts` (= `op`), `docs/superpowers/sources/2026-11-29-op5-fuentes.md`
(= `dos`), `canon/arcedo.md`, las tarjetas fco501–506, `bank/op5.ts`, los supuestos `op5s1`/`op5s2` y `labs-op5.ts`.
Además, el texto de las RFC 4514 §2.4 y 4511 §4.2.1 en rfc-editor.org. No he relanzado `build-timeline --estimate`
(escribe ficheros); tomo los 540,5 s de la ficha.

**Recuento: 0 BLOQUEA · 2 MEDIA · 7 BAJA.** Ningún arreglo alarga la voz más de una palabra.

## Hallazgos

### 1 · MEDIA · `storyboard.json` `s04-escape`, cue `lists` (pantalla) · a la lista «entera» del DN le falta el nulo

- **Dice:** «Dos columnas con las listas enteras… DN (RFC 4514 §2.4) · , + " ; < > \ · espacio o # al principio · espacio
  al final» y «valor de un filtro (RFC 4515 §3) · * ( ) \ y el carácter nulo».
- **Mal:** la RFC 4514 §2.4 también obliga a escapar el **carácter nulo** (`dos:179`; RFC 4514 §2.4: «the null (U+0000)
  character»). Con las dos columnas juntas, el nulo parece cosa solo del filtro, y la escena va justo de en qué se
  distinguen las listas. La lección también lo omite (`op:90`).
- **Arreglo (goal):** «DN (RFC 4514 §2.4) · , + " ; < > \ · espacio o # al principio · espacio al final · carácter nulo».
  La voz (s04-06) no cambia.
- **Para el registro §9 (fuera del vídeo):** `op:90` y fco505 omiten el nulo en la lista del DN; `dos:179` lo trae.

### 2 · MEDIA · `s04-01` (voz) frente al rótulo de la escena · «la aplicación» es la de nóminas

- **Dice:** «Esa condición es el filtro, y **la aplicación** lo monta con lo que alguien teclea», y sigue «imagina que
  teclea solo un asterisco… encajan todas».
- **Mal:** hasta aquí «la aplicación» ha sido siempre la de nóminas (s01-01, s02-05), y vuelve a serlo en s06-01. De
  oído, el filtro sin escapar es el de NOM-APP. El `goal` rotula «otra organización, no el Consorcio» y prohíbe que
  salga NOM-APP, y el registro deja abierto si NOM-APP escapa (`canon/arcedo.md:1162`, punto 101). Voz y pantalla se
  contradicen.
- **Arreglo:** «A la búsqueda le falta decir a quién. Esa condición es el filtro, y **una** aplicación lo monta con lo
  que alguien teclea.» (mismas palabras).

### 3 · BAJA · `s11-02` (voz) · la razón que da no es la que decide

- **Dice:** «De nadie en concreto. Queda anónima, porque ese bind no traía ningún nombre.»
- **Mal:** (a) lo que decide es que el bind nuevo **sustituye** al anterior (opción marcada, `why`, `op:139`), y la voz
  no lo dice al corregir. (b) «Anónima porque no traía nombre» choca con lo recién explicado: el bind no autenticado sí
  trae nombre y también queda anónimo (s08-05, s10-02, `op:179`). (c) «De nadie en concreto» suena a la opción falsa
  «Ninguna, porque un bind vacío cierra la sesión».
- **Arreglo:** «{ok-5}Anónima. Ese bind no traía nombre ni contraseña, y ha sustituido al anterior.» (13 palabras, las
  mismas que ahora).

### 4 · BAJA · tarjeta de `s11-03` · «Cada bind nuevo cambia de quién es la sesión»

- **Mal:** no siempre cambia de quién es: la aplicación puede volver a presentarse con la misma cuenta. Lo que hace es
  sustituir la autenticación (`op:139`, `dos:69`).
- **Arreglo:** «Una sesión, una identidad: la del último bind aceptado» (54 caracteres; «aceptado» evita
  hablar del bind fallido, que no está en la lección). No copia la frase de `op:139`, de `q6` ni
  de `ob-op5-001`.

### 5 · BAJA · `s04-escape`, cue `forms` (pantalla) · la barra y el signo no es la única forma en un DN

- **Dice la voz (s04-07):** «cada uno se marca a su manera. En el nombre distinguido, una barra delante del signo».
- **Matiz:** la RFC 4514 admite también en el DN la barra y dos dígitos hexadecimales (`dos:179`); `CN=Ruiz\2C Ana` es
  válido. En el filtro solo vale la segunda forma. La voz y la tarjeta sirven como regla (es lo que enseña la lección,
  `op:90`, y lo que separa las opciones de `q4`), así que no las toques.
- **Arreglo (solo pantalla):** en la columna del DN de `forms`, en pequeño: «también vale \ y el código (RFC 4514
  §2.4)».

### 6 · BAJA · `s02-07` (voz) · «qué formas de entrar admite»

- **Matiz:** el atributo que se enseña, `supportedSASLMechanisms`, lista solo los mecanismos **SASL** (`op:113`,
  `dos:151`), no todas las formas de entrar; el bind simple, del que trata el resto del vídeo, no es SASL (`op:172`).
- **Arreglo:** «Cuenta qué ramas sirve y **algunas** formas de entrar que admite.» (una palabra más como mucho). Es el
  segmento que la ficha quitaría primero; si se quita, `q8` queda sin cubrir.

### 7 · BAJA · `R28-op5m1.md`, «Se distingue de» de la pregunta 5 · falta el distractor del check

- **Dice:** se distingue del check `:157` porque allí se pregunta «qué operación cierra la sesión».
- **Falta:** el caso de la pregunta 5 (despedirse con un bind vacío) es el **distractor B** de ese check («Un segundo
  Bind vacío, porque Unbind no existe en LDAPv3», `op:160`), y su explicación ya dice que «Un Bind nuevo cambia la
  identidad de la sesión, no la cierra» (`op:166`). No es copia: se pregunta otra cosa (qué identidad queda) y hay que
  unir dos hechos. No hace falta cambiar la pregunta.
- **Arreglo:** añadir esa frase a la ficha.

### 8 · BAJA · `s02-arbol`, cue `dse` (pantalla) · los rótulos repiten el enunciado de `q8` junto a su clave

- **Dice:** «base vacía, ámbito baseObject» con «namingContexts · qué subárboles sirve» y «supportedSASLMechanisms · qué
  mecanismos SASL admite».
- **Mal:** `q8` pregunta «qué subárboles sirve un servidor LDAP y qué mecanismos SASL admite» (`op:504`). Es su
  redacción casi literal al lado de la respuesta, y el brief de ampliación (regla 4) pide no reproducirla.
- **Arreglo (goal):** «namingContexts · sus ramas» y «supportedSASLMechanisms · cómo se puede entrar por SASL». «Base
  vacía, ámbito baseObject» se queda: es la idea que hay que enseñar.

### 9 · BAJA · `R28-op5m1.md:93` y `:288` · referencia cruzada equivocada

- **Dice:** ninguna fuente dice qué hacen DC1 y DC2 con un bind anónimo o no autenticado (`reg` §9.109; en `:93`, también
  `op:300`).
- **Mal:** el hecho es cierto (buscado en el dosier de Microsoft, el registro, op5m2 y op5m3: nada), pero el punto 109 del
  registro y `op:300` tratan del código que da una **cuenta bloqueada** (`op:300`, también de un bind simple sin cifrar).
- **Arreglo:** quitar las dos referencias y poner «no está en `dosMS` ni en `reg` §7f».

## Prueba del quiz

Alguien sin conocimientos previos que solo ve el vídeo.

| Pregunta | ¿Razona la clave? | Con qué, o qué falta |
|---|---|---|
| `op5m1q1` clases auxiliares | **no** | El vídeo no habla de clases de objeto ni de regla de contenido. No estaba en el encargo |
| `op5m1q2` DN de «Ruiz, Ana» | **sí** | s02-03 y el rótulo `dn` (de la hoja a la raíz, con comas) descartan la inversa y la de los puntos y coma; s04-05 y s04-07 (la coma parte; barra delante) dejan una |
| `op5m1q3` Bind con versión 2 | **no** | Falta que en LDAPv3 la versión no se negocia y que la respuesta es un error de protocolo. No estaba en el encargo |
| `op5m1q4` `ana*` en un filtro | **sí** | s04-02 (el asterisco manda), s04-07 y la tarjeta de s05 («En un filtro, barra y código») separan `\2a` de `\*`. No hace falta saber el código |
| `op5m1q5` anónimo y no autenticado | **sí** | s08-04, s08-05, s10-01 y s10-02. La opción de SASL cae porque la voz define los dos por lo que llevan; el rótulo de `same` lo remata |
| `op5m1q6` dos binds y otra búsqueda | **sí** | s10-03, s10-05 y s11-03 (hay que presentarse otra vez); s10-06 descarta el Unbind que «deshace», con el nombre en el rótulo `unbind` |
| `op5m1q7` orden de StartTLS y Bind | **sí** | s06-04, s07-03 y la tarjeta «Primero StartTLS, después el bind»; s06-05 separa el 389 del 636 |
| `op5m1q8` DSE raíz | **sí** | s02-07: «con la base vacía, sin bajar nada», más el rótulo «base vacía, ámbito baseObject». El filtro no hace falta para elegir. Es una sola frase, dicha una vez |

Resultado: 6 sí, 0 parcial, 2 no (`q1` y `q3`, fuera del encargo). Coincide con la tabla de la ficha.

## ¿Copia algún ítem?

| Pregunta nueva | Lo más cercano | Veredicto |
|---|---|---|
| 2 · «Guardias (verano), sede» | `q4` (forma del asterisco), `q2` (DN con coma), fco505 (las dos listas) | Nueva: pregunta qué signos son obligatorios, no cómo se escriben. Otro caso y otros signos |
| 5 · despedida con un bind vacío | check `op:157` (distractor B, hallazgo 7), `q6`, `ob-op5-001` (opción «Un Bind nuevo… sustituye la autenticación anterior») | Nueva: comparte el hecho, no lo que pregunta |

En `bank/op5.ts` no hay ninguna pregunta sobre escapes; el bind anónimo solo sale en los mínimos del servidor
(`:126-135`), que el vídeo no cuenta. `op5s1`, `op5s2` y `labs-op5.ts` no tratan escapes, bind anónimo ni sustitución de
identidad.

## Está bien; no tocar

- **Pregunta 2:** una sola correcta. La coma no está en la lista obligatoria del filtro (`op:216`, `dos:189`), y
  «obligatorio» evita la discusión de escapar de más. Los dos ejemplos de `rule-b`,
  `(cn=Guardias \28verano\29, sede)` y `CN=Guardias (verano)\, sede`, son correctos: en un DN los paréntesis no hay que
  escaparlos.
- **Pregunta 5:** una sola correcta, y «se lo aceptan» cierra el caso del bind fallido. RFC 4511 §4.2.1: la autenticación
  de los binds anteriores deja de contar.
- `(cn=*)` como presencia y no como subcadenas (`op:216`, `dos:188`), distinto del caso de `q4`.
- s10-01 y s10-02: definiciones de anónimo y no autenticado, y mismo estado final (`op:178-179`, `dos:164-165`).
- s10-06: Unbind cierra la sesión y no deshace el bind (`op:140`, `dos:70`).
- s10 y s11 fuera de DC1 y DC2: ninguna fuente dice qué hacen con un bind anónimo o no autenticado
  (comprobado en el dosier de Microsoft y en el registro).
- El cierre de cinco ideas y la frase «se presenta dos veces» encajan con s08 y s10.
- Preguntas 1, 3 y 4, renumeradas: voz, opciones, `answer`, `trap` y cues coinciden con sus escenas. Seis tarjetas y
  cinco preguntas, dentro del perfil.
- «Dictar al móvil» y «perfiles de la tele» no salen en ningún otro `*-arcedo`.
