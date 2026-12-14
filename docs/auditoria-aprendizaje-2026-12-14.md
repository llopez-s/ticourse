# Alertópolis · Auditoría de la intervención del 14 de diciembre de 2026

Continúa [la auditoría del 13 de diciembre](auditoria-aprendizaje-2026-12-13.md) desde el commit 0916e82f. Cada apartado corresponde a un lote publicado. Todos los recorridos se hicieron con perfiles temporales y datos ficticios.

## Estado inicial comprobado

Se volvieron a calcular las cifras del informe anterior sobre 0916e82f antes de editar. Coinciden.

| Dato | Informe anterior | Recuento del 14-12 |
|---|---:|---:|
| Preguntas de quiz | 879 | 879 (GCTI 251, Security+ 364, Redes y ENS 264) |
| Lecciones | 110 | 110 (28, 49 y 33) |
| GCTI con explicación por alternativa | 170 de 251 | 170 de 251 |
| Redes y ENS con explicación por alternativa | 258 de 264 | 258 de 264 |
| Security+ con corrección genérica | 66 | 66 |
| Preguntas con enlace a un bloque | 39 | 39 (GCTI 14, Security+ 25, Redes 0) |
| GCTI sin objetivo explícito | 175 | 175 |
| Redes y ENS sin objetivo propio | — | 264 (solo objetivos de lección) |

Diferencia encontrada: el auditor `scripts/audit-feedback.mjs` solo lee los quizzes compilados. No veía los checkpoints de las lecciones, los bancos reservados de los simulacros, las pruebas de nivel ni los formularios de Security+.

## Lote 1 · Explicaciones que no dependen del orden de las opciones

**Problema reproducido.** Los nueve casos del informe anterior seguían en producción. Al pasar un detector por todos los bancos aparecieron 33 explicaciones con el mismo defecto, no nueve: 10 preguntas de quiz y 23 checkpoints de lección. Los checkpoints también barajan sus opciones (`BlockRenderer`), así que «la primera opción tienta…» señalaba un texto distinto del que el alumno veía.

| Itinerario | Quiz | Checkpoints | Casos |
|---|---:|---:|---|
| GCTI | 1 | 0 | s1m4q11 |
| Security+ | 7 | 2 | sp1m2q5, sp1m3q5, sp2m2q3, sp5m3q4, sp5m3q8, sp5m4q4, sp5m4q7, y un checkpoint en sp4m8 y otro en sp5m2 |
| Redes y ENS | 2 | 21 | op3m2q8, op3m6q2, y checkpoints en op2m3, op3m2, op3m3 (2), op3m5, op3m6, op4m1, op4m3, op4m4 (4), op4m5 (2), op5m2, op6m2, op6m3 (3) y op6m5 (2) |

sp1m2q5 no estaba en la lista anterior («the first two options», «the third»). En sp2m2q3 el texto aparecía cinco veces porque la corrección genérica de Security+ repite la explicación general en cada alternativa.

**Cambio.** Cada referencia ordinal se sustituyó por el concepto de la opción a la que apuntaba. Ejemplo: «The second option simply swaps the two» pasa a «Calling nine months the MTTR and six hours the MTBF simply swaps the two». Solo cambió la frase afectada. No se tocaron enunciados, opciones, índices de respuesta, identificadores ni el número de bloques, de modo que las firmas que usa el cuaderno de errores (enunciado, opciones y clave) son las mismas y las entradas guardadas siguen enlazando con su pregunta. El cuaderno guarda identificadores y firmas, no copias del texto, por lo que no queda redacción antigua almacenada.

**Validador.** `src/data/positionRefs.ts` detecta, en español e inglés:

- ordinales con «opción», «alternativa», «distractor», *option*, *choice* («la tercera opción», «las dos primeras opciones», *the last option*, *the first two choices*);
- «es falsa la segunda», «las dos primeras tientan», *the last answer is…*;
- letras de opción («opción B», *options A and C*, «la respuesta C es…», «B) y D)»);
- «todas las anteriores», *none of the above*, «la opción anterior», *the option below*.

No marca «respuesta a incidentes», «la primera respuesta del servidor», los números de opción de DHCP («la opción 121»), «Tier 1», «RAID 5», «las dos primeras fases», «(A, B, C, D)» como nombres de puntos de acceso ni «plan B». Hay una excepción declarada: en op3m5q5 «la primera opción de la lista que devuelve el PAC» nombra una lista del escenario.

`src/data/positionRefs.test.ts` lo aplica a enunciados, opciones, explicación general y explicaciones por alternativa de los 107 quizzes, a todos los checkpoints, a los bancos reservados de GCTI y de Redes, a las pruebas de nivel y, recorriendo todas sus cadenas, a los formularios A, B y C, la práctica por objetivo, la evaluación de fundamentos y los casos prácticos de Security+. Los supuestos prácticos de Redes y ENS quedan fuera a propósito: no barajan sus opciones y usan «Opción 3» y «Opción 4» como nombres de alternativas de diseño.

Otra prueba recorre cuatro semillas por pregunta con la misma función que usa el quiz (`choiceOrder`, extraída de `QuizEngine` sin cambiar las semillas) y comprueba que la explicación mostrada junto a cada opción es la de su índice original y que solo una queda marcada como correcta. Exige además que más de mil de esas permutaciones difieran del orden de autor.

`scripts/audit-feedback.mjs` usa ahora el mismo detector. Antes marcaba «opción 4» de DHCP en op3m3q5 y op3m4q8 como posición.

**Límites.** El detector reconoce formas de redacción, no intención: una explicación que diga «la que habla de X» sin ordinal pasa aunque X esté mal descrito. La correspondencia entre cada frase nueva y su opción se revisó leyendo las 33 preguntas, no con una prueba.

**Comprobaciones.** TypeScript y compilación de producción correctos. Suite completa con dos trabajadores: 67 archivos, 894 pruebas aprobadas y una omitida (889 anteriores más las cinco nuevas). Una primera ejecución falló con `ERR_MODULE_NOT_FOUND` sobre archivos de `node_modules` que existen en disco; al repetirla sin otros procesos pasó. En Chromium, con un perfil vacío sobre la compilación local, se completaron los quizzes sp5m3 y sp5m4: las opciones aparecen barajadas, la corrección de sp5m4q4 y sp5m4q7 muestra la frase nueva y la pantalla de resultado no contiene «first/second/last option».

## Lote 2 · Recuperación de exámenes interrumpidos

**Problema reproducido.** En el examen común (GCTI y Redes y ENS) una recarga, un cierre de pestaña o un cambio de itinerario perdían el intento: la semilla y el reloj vivían solo en memoria. Security+ no estaba afectado, porque sus formularios ya guardan el intento por su cuenta.

**Qué cambia.**

- `src/lib/examDraft.ts` guarda el intento en `localStorage` con la clave `alertopolis:exam:v1:<itinerario>`, aparte del progreso (`intelforge-v1`), fuera de la exportación y de la sincronización. Versión 1, máximo 24.000 caracteres, un intento por itinerario. Contiene semilla, hora límite absoluta, firma de cada pregunta y la opción elegida; no contiene qué respuestas son correctas ni explicaciones.
- El reloj es la hora límite original: al continuar no se reinicia. Si el tiempo se agotó fuera, al abrirlo se corrige con las respuestas confirmadas y el resto cuenta en blanco.
- La página del examen muestra el intento guardado con dos acciones: continuar en la pregunta exacta o descartar sin nota (con confirmación). No se puede empezar otro examen del mismo itinerario mientras exista uno guardado.
- Una sola nota: antes de corregir, la pestaña comprueba que el intento guardado sigue siendo suyo y lo borra. Si otra pestaña lo continuó, entregó o descartó, esta se detiene y avisa sin registrar nada.
- Si una actualización cambió alguna pregunta del intento (firma distinta), no se corrige ni se borra: se explica y se ofrece descartarlo. Un registro que esta versión no sabe leer tampoco se toca.
- Si el navegador no deja guardar, el examen sigue y lo dice; en ese caso se mantiene el aviso de salida anterior.
- «Resetear progreso» borra también los intentos guardados.

**Límites.** El XP de las respuestas ya confirmadas se abona al salir de la página, como antes; si el navegador se cierra de golpe sin ese evento, ese XP no se abona (nunca se duplica). El intento no viaja entre dispositivos. `check-interruption.cjs` y `check-exam-history.cjs` describen el comportamiento anterior para estos dos itinerarios y llevan una nota.

**Comprobaciones.** 14 pruebas unitarias del borrador. `scripts/check-exam-recovery.cjs` en Chromium (Playwright 1.65, perfiles nuevos, respuestas ficticias) sobre la compilación local: GCTI y Redes a 320, 390 y 1366 px — recarga sin diálogo, misma pregunta y misma hora límite, segunda pestaña real que toma el intento, tiempo agotado, una sola entrada en el historial, XP igual tras recargar, registro ilegible conservado, sin desbordamiento horizontal.
