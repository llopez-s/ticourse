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

## Lote 3 · Explicaciones por opción, objetivos y enlace al apartado

**Estado de partida comprobado** (`scripts/review-worklist.mjs`, que lee los quizzes tal como se muestran): 81 preguntas de GCTI y 6 de Redes sin explicación por opción, 66 de Security+ con la frase genérica «does not meet the specific requirement», 175 de GCTI sin objetivo y 39 preguntas con enlace a un apartado concreto (14 GCTI, 25 Security+, 0 Redes).

**Estado tras el lote:** 0, 0, 0, 0 y 454 (168 GCTI, 25 Security+, 261 Redes).

| | Antes | Después |
|---|---|---|
| Preguntas de quiz sin explicación propia por opción | 153 | 0 |
| Preguntas de GCTI sin objetivo oficial | 175 | 0 |
| Preguntas con enlace a su apartado | 39 | 454 |

**Cómo está hecho.**

- `src/data/review/` es una capa de datos aparte. Añade a una pregunta lo que le falta (explicaciones, objetivos, apartado) y nunca cambia enunciado, opciones, clave ni identificador, de modo que el cuaderno de errores conserva sus entradas. `practical.test.ts` lo exige campo a campo.
- El apartado se guarda por el **texto del encabezado**, no por su posición: `withQuestionReview` lo resuelve al construir el itinerario. Si un bloque se mueve, el enlace lo sigue; si el encabezado desaparece, no hay enlace y `review.test.ts` falla.
- Security+: 66 entradas nuevas en `src/data/security/feedback-2026-12-14-{a,b,c}.ts`, escritas sobre las opciones tal como se muestran.
- Objetivos GCTI: solo los nueve códigos oficiales `GCTI-1`…`GCTI-9`. El mapa de objetivos solo tiene guion por lección para s1; en s2–s5 se asignaron por su tabla objetivo → lecciones y por el título oficial. Redes y ENS no tiene catálogo de objetivos y no se le ha inventado uno; `sp7` (SY0-801) sigue sin códigos del 701. Las pruebas lo fijan.
- En la corrección inmediata de un quiz ahora aparece, al fallar, **por qué no vale la opción elegida** (antes solo estaba en el resumen final, plegado).
- Desde el resumen, «Repasar · apartado» abre la lección en otra pestaña, con el apartado enfocado y resaltado; la corrección queda exactamente donde estaba.

**Revisión.** Siete agentes redactaron por archivos disjuntos leyendo la lección de cada pregunta. Un revisor independiente, de solo lectura, leyó las 153 preguntas con explicaciones nuevas (612 textos): ningún texto desalineado con su opción ni contrario a la lección; siete observaciones menores, aplicadas. Es una revisión de coherencia, no una validación con estudiantes.

**Dudas que dejaron los redactores** (no se ha cambiado ninguna clave):

- Pistas de forma en Security+: la opción correcta es la más larga o la de redacción distinta en sp2m2q3, sp2m5q4, sp4m5q1, sp4m5q2, sp4m5q4, sp4m5q7, sp4m7q2, sp4m7q5, sp4m4q6 y sp4m8q11.
- `explain` que nombra un distractor que no existe (sp4m7q8, sp4m5q4) o que depende de las demás opciones («The other options…»: sp2m5q4, s2m5q9, op1m3q7; sp2m6q3 usa «respectively»).
- sp2m7q3 y sp2m2q4 definen «rogue AP» de forma distinta; sp2m6q4 pregunta por «malware type» y la clave es un keylogger físico.
- Objetivos discutibles: s5m5q1–q6 (GCTI-4 o GCTI-5), s2m2 entero (GCTI-6 o GCTI-4), s5m1q3, s5m3q4, s5m2q6, s3m3q3, s3m4q5.
- op3m4q8 pregunta algo que se enseña en op3m3 y casi duplica op3m3q5.
- 83 preguntas de GCTI y 3 de Redes quedan sin apartado porque su contenido está antes del primer encabezado o repartido entre dos.

## Lote 4 · Sesión de estudio, diagnóstico por lección y tarjetas

**Sesión de estudio (panel).** La tarjeta «Continuar» se sustituye por «Tu sesión de hoy»: 5, 10, 20 o 30 minutos, una acción principal con su motivo, los pasos siguientes, «Ahora no» para saltar un paso y «Estoy preparando el examen». `src/lib/studyPlan.ts` es una función pura sobre contadores que ya estaban en el navegador (lecturas, cuaderno, tarjetas, examen en pausa); no envía nada. Solo guarda la duración elegida y la casilla, en `alertopolis:plan:v1`, fuera de la exportación y de la sincronización. Orden: examen en pausa, repaso que vence hoy, tarjetas que vencen, quiz pendiente, práctica del quiz más flojo y simulacro corto (si prepara examen o ya leyó todo), lectura nueva. Tras 14 días fuera recorta los repasos acumulados y lo dice. Los minutos son estimaciones y se presentan como tales.

Diez perfiles en `studyPlan.test.ts` (15 pruebas): nuevo, lectura a medias, cinco minutos, muchas preguntas pendientes, tarjetas acumuladas, convalidaciones, recorrido completo, preparación de examen, examen en pausa y ausencia larga.

**Diagnóstico (perfil).** «Qué sabemos de cada lección» lee las notas de quiz y el cuaderno y clasifica cada lección en sin datos, sin comprobar, por consolidar, una comprobación o recordado, con recuentos y sin porcentajes nuevos. No guarda nada ni toca progreso, preparación o XP: es una vista. Un quiz perfecto se describe como «una sola comprobación».

**Tarjetas.** «Modo comprensión» pide explicar con palabras propias, poner un ejemplo y pensar con qué se confunde antes de ver la respuesta; usa la misma cola y el mismo SM-2. Al terminar, la sesión lista las cartas que necesitaron más de un intento.

**Rendimiento.** La sesión de estudio se carga como fragmento aparte. `scripts/measure-study.cjs` sobre la compilación local: Flashcards 1.098.919 bytes de JavaScript descodificado (límite 1.100.000, margen 1.081) y Glosario 1.096.013 (margen 3.987); quiz op1m1 457.794 y quiz s3m5 459.459 (límite 500.000). El margen de Flashcards baja de 2.834 a 1.081: cualquier añadido al arranque común debe ir en carga diferida.

**Comprobaciones.** TypeScript, compilación y suite completa: 70 archivos, 941 pruebas aprobadas y 1 omitida. En Chromium sobre la compilación local, con perfil vacío: sesión en GCTI y Redes (cambio de minutos, salto de paso, preferencia guardada, 320 px sin desbordamiento y controles de 44 px), quiz s2m1 y op3m2 (porqué de la opción, enlaces con objetivo y apartado), lección abierta en `?block=` con el apartado enfocado, panel de evidencia y sesión de tarjetas con resumen.

## Lote 5 · Índice de apartados y recorrido de móvil y accesibilidad

- Las lecciones con cuatro o más encabezados (81 de 110) muestran «En esta lección», un índice plegado que lleva al apartado, lo enfoca y lo resalta. No toca vídeos, narraciones ni subtítulos.
- `scripts/check-study-surfaces.cjs` recorre sesión de estudio, índice de lección, corrección de quiz, panel de evidencia y tarjetas en los tres itinerarios a 320, 360, 390, 768, 1024, 1366 y 1920 px y a 640 px con escala 2 (equivale a zum del 200 % sobre 1280): sin desbordamiento horizontal, controles con nombre, 44 px de alto y sin elementos tapados (`elementFromPoint`). Las 24 combinaciones pasan sobre la compilación local.
- Integridad audiovisual: los árboles de git de `public/videos`, `video` y `public/labs` tienen el mismo hash en 0916e82f y en main (2069febe…, 5d9e8183…, 9b47f920…).
- Suite completa: 70 archivos, 941 pruebas aprobadas y 1 omitida.
- Repetido en producción el 15 de diciembre: 24 de 24 combinaciones, y la recuperación de exámenes 6 de 6.
- El revisor de contenido señaló un caso más de dependencia del orden, sp2m6q3 («…ransomware, rootkits and bloatware respectively»). Reescrito, y el detector reconoce ahora «respectively», «in that order», «respectivamente» y «en ese orden» cuando la frase habla de las opciones.
- **Sin hacer:** prueba con lector de pantalla real, revisión lección a lección del contenido y trabajo de rendimiento más allá de la medición. Informe completo en `docs/informe-mejoras-2026-12-14.md`.

## Lote 6 · Lectura, teclado y peso de las páginas de repaso (15 de diciembre)

**Auditoría de las 110 lecciones** (`scripts/audit-lessons.mjs`, solo forma, no contenido): 24 sin observaciones.

| Observación | Lecciones |
|---|---|
| Párrafos de más de 150 palabras | 76 |
| Tramo de más de 900 palabras sin encabezado | 14 (sp2m7, sp3m5, sp3m7, sp4m1, sp4m3, sp4m4, sp4m5, sp4m7, sp4m8, sp4m11, sp5m8, op2m5, op5m4, op5m5) |
| Más de 1.500 palabras con menos de cuatro encabezados | 5 (sp1m7, sp2m7, sp4m3, sp4m5, op1m5) |
| Tramo de más de 1.200 palabras sin checkpoint | 3 (s5m5, sp4m7, op2m2) |
| Sin checkpoints obligatorios | 7 (sp7, a propósito: son opcionales) |
| Duración declarada lejos de la estimada | 12, casi todas de GCTI s2–s5 |

Qué se ha hecho con ello:

- La prosa de las lecciones (párrafos, listas y citas) se limita a 60ch. Medido en sp4m5: de 101 a 82 caracteres por línea a 1366 y 1920 px; en móvil no cambia (49). Tablas, código y avisos conservan el ancho completo.
- El índice «En esta lección» aparece desde tres apartados: 94 lecciones en lugar de 81.
- **No se hizo en este lote** (los encabezados llegan en el lote 7): partir párrafos ni insertar encabezados. Insertar un bloque desplaza los índices que usan los enlaces `?block=`, el punto de lectura guardado y 25 enlaces de Security+; hay que hacerlo lección a lección y con criterio de la autora. Las duraciones declaradas no se han tocado: en las dos que se miraron (s4m1 y s4m2) la lección lleva un vídeo que el estimador no cuenta; las otras diez no se han investigado.

**Teclado y árbol accesible** (`scripts/check-keyboard.cjs`): recorre panel, lección, quiz, perfil y tarjetas sin ratón, en los tres itinerarios a 1366 y 390 px. Comprueba enlace de salto, nombre y foco visible de cada parada, que nada enfocado quede fuera de pantalla o bajo la cabecera, estado expuesto de la opción elegida, anuncio del veredicto, una sola región principal, un solo `h1`, niveles de encabezado sin saltos y campos con etiqueta.

- Un hallazgo: el título de la pestaña era el mismo en todas las rutas. Ahora nombra la página («Cuaderno de errores · Alertópolis»), sin el emoji decorativo del encabezado, y el quiz se distingue de su lección («Quiz · …»).
- Tras el arreglo, 0 hallazgos en las seis combinaciones.
- No es una prueba con lector de pantalla: no se ha escuchado la salida de voz de NVDA, VoiceOver ni TalkBack.

**Peso de Flashcards y Glosario.** Descargaban las tarjetas y glosarios de los tres itinerarios; ahora solo el del itinerario activo (`src/data/study-aids/`, `lib/useStudyAids.ts`). Cinco rondas por versión con `measure-study.cjs`, itinerario Redes:

| | Antes | Después |
|---|---|---|
| Flashcards, JavaScript descodificado | 1.098.958 | 606.532 |
| Flashcards, transferido | 375.381 | 204.665 |
| Flashcards, mediana hasta lista | 1.906 ms | 1.821 ms |
| Glosario, JavaScript descodificado | 1.096.052 | 603.623 |
| Glosario, transferido | 374.342 | 203.621 |
| Glosario, mediana hasta lista | 3.608 ms | 3.613 ms |

En Redes el peso baja un 45 %; el tiempo hasta estar lista no cambia de forma apreciable con la red simulada del script (50 ms de latencia). Medido aparte en Flashcards sobre la misma compilación: GCTI 462.516 bytes descodificados (−58 %) y Security+ 802.406 (−27 %), que es el peor caso. Si la descarga del fragmento falla, la página muestra «No se pudo abrir esta página» con «Recargar la página», y al recargar se recupera (probado cortando la petición en Flashcards y en Glosario). El límite de la medición pasa de 1.100.000 a 700.000 para Redes, de modo que el margen deja de ser de 1.081 bytes y pasa a unos 93.000.

## Lote 7 · Encabezados en las lecciones con tramos largos (15 de diciembre)

**Qué se ha hecho.** 20 encabezados nuevos en 15 lecciones: 13 de las 14 con un tramo de más de 900 palabras sin encabezado (en `sp4m4` no había un cambio de tema donde ponerlo) y, además, `sp1m7` y `op1m5`, que estaban en la lista de «más de 1.500 palabras con menos de cuatro encabezados» y no en la de las 14. Solo se añaden bloques `h`; ningún párrafo, tabla, checkpoint, pregunta ni clave cambia.

| Lección | Encabezado nuevo |
|---|---|
| sp1m7 | Quién es quién: CA, RA y cadena de confianza · Tipos de certificado y campos que debes reconocer · Revocación: CRL, OCSP y OCSP stapling · Key escrow y gestión de claves |
| sp2m7 | Ataques de aplicación |
| sp3m5 | Protocolos de túnel, SD-WAN y SASE |
| sp3m7 | Backups, energía y activación del plan |
| sp4m1 | Nube, móviles y sistemas que no se pueden parchear |
| sp4m3 | Retención de datos: el cierre del ciclo de vida |
| sp4m5 | Validar y reportar: cuándo se cierra un hallazgo |
| sp4m7 | Ampliación · Suricata: firmas de red en la práctica |
| sp4m8 | Ampliación · Microsoft 365 y Microsoft Graph |
| sp4m11 | Escaneos, informes, paneles y capturas de paquetes |
| sp5m8 | Métricas: report rate frente a click rate |
| op1m5 | MPLS: reenviar por etiquetas · Unir centros de datos, SD-WAN y qué elige el Consorcio |
| op2m5 | La NTI de requisitos de conexión · Qué norma citar y en qué estado está |
| op5m4 | Dónde se comprueba la contraseña (PHS, PTA, federación) y el inicio de sesión único |
| op5m5 | Desplegar con cuidado y directivas recomendadas |

Los dos de `sp4m7` y `sp4m8` van delante del aviso «Ampliación práctica complementaria» y llevan «Ampliación ·» para que no parezcan temario oficial.

**Criterio.** Un encabezado solo donde el texto ya cambiaba de tema, y con un título que cubra todo lo que queda debajo hasta el siguiente. No se ha puesto ninguno delante de un párrafo que continúa el anterior («Y ahí empieza…», «Segundo,»), de la frase que presenta un vídeo ni del cierre de la lección.

**Resultado medido** (`scripts/audit-lessons.mjs`): los tramos de más de 900 palabras sin encabezado pasan de 14 lecciones a 2, y las lecciones de más de 1.500 palabras con menos de cuatro encabezados, de 5 a 0. Quedan `sp3m7` (912 palabras) y `sp4m4` (902): bajar de 900 exigiría partir un párrafo o poner un título de relleno delante de la nota de examen, y no se ha hecho. Los párrafos de más de 150 palabras siguen igual (76 lecciones).

**Lo que dependía de la posición de los bloques.**
- *Punto de lectura guardado:* se localiza por la huella del bloque, no por su número. Comprobado con los 3.081 bloques de las 110 lecciones de antes del cambio: todos se encuentran en la lección nueva en el mismo bloque (231 han cambiado de número).
- *Checkpoints:* el contador vive en memoria mientras se lee; no se guarda nada por posición.
- *Cuaderno de errores:* guarda el identificador de la pregunta; el enlace se calcula al mostrarlo.
- *Enlaces de repaso:* los de GCTI y Redes van por texto de encabezado y se recalculan. El único posicional de estas lecciones (`sp2m7q6`) pasa del bloque 9 al 10 y sigue en «Ataques criptográficos y de contraseña». Cuatro preguntas de Redes apuntan ahora al apartado nuevo, más preciso: `op1m5q1`, `op2m5q5`, `op5m4q2` y `op5m4q3`.
- *Lo que sí cambia:* un enlace `?block=N` que alguien hubiera guardado a mano en estas 15 lecciones puede caer uno a cuatro bloques antes. La garantía de «índices estables» de las ampliaciones prácticas deja de valer para ellas a partir de este lote.

**Comprobaciones.** Comparación bloque a bloque de las 110 lecciones antes y después (quitando los encabezados nuevos, la secuencia es idéntica; ningún encabezado repetido en una lección); dos pruebas nuevas en `questionReview.test.ts`; 70 ficheros, 943 pruebas; compilación; en Chromium a 1366 y 390 px, índice «En esta lección» y salto al apartado en cinco lecciones, sin desbordamiento ni errores de página; `check-study-surfaces.cjs` y `check-keyboard.cjs` sin hallazgos. Captura: `docs/auditoria-2026-12-14/09-encabezados-sp1m7.png`.

**Para la autora.** Tres encabezados que ya existían prometen ahora más de lo que cubren, porque parte de su contenido ha pasado al apartado nuevo: `sp3m5` «Comunicación segura: VPN, TLS/IPSec, SD-WAN y SASE», `sp3m7` «Pruebas, backups y energía» y `op5m4` «Identidad híbrida: copiar las cuentas y decidir dónde se comprueba la contraseña». En el lote 7 no se renombraron porque eso es editar bloques existentes; la autora lo aprobó después («Sí, renómbralos») y ahora son «Comunicación segura: tipos de VPN y full o split tunnel», «Pruebas del plan: de tabletop a fail over» e «Identidad híbrida: sincronizar las cuentas con Connect Sync o Cloud Sync». Ninguna pregunta ni prueba citaba el texto antiguo. Un punto de lectura guardado justo sobre uno de esos tres títulos (no sobre sus párrafos) muestra «El apartado guardado ha cambiado».

**No demostrado.** Que los encabezados mejoren la comprensión o la retención: solo se ha medido la forma de las lecciones.
