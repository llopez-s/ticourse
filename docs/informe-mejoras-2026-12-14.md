# Informe de la intervención del 14 y 15 de diciembre de 2026

Punto de partida: commit `0916e82f`. Estado final: `main` tras integrar las PR 263 a 267, desplegado en <https://llopez-s.github.io/ticourse/>.

En todo el informe se distinguen tres cosas: **funcionamiento técnico** (lo que se ha comprobado con pruebas y navegador), **impacto observado** (lo que se ha medido) y **beneficio pedagógico esperado** (lo que la literatura y el diseño hacen razonable, sin haberlo medido con estudiantes). Ninguna prueba automática de este informe es evidencia de aprendizaje humano.

## 1. Resumen ejecutivo

Cinco PR integradas y desplegadas. Siete de los diez objetivos están completos y comprobados en producción; tres quedan parciales (el contenido de las lecciones, que necesita a la autora; la prueba con lector de pantalla real; y el rendimiento, donde bajó el peso pero no el tiempo de carga). La sección «Segunda tanda» al final recoge el trabajo del 15 de diciembre sobre los objetivos 8, 9 y 10.

- Ninguna explicación depende ya del orden de las opciones.
- Las 879 preguntas de quiz explican cada opción; las 251 de GCTI llevan objetivo oficial; 454 preguntas enlazan con su apartado (antes 39).
- Un examen interrumpido de GCTI o Redes y ENS se recupera y se corrige una sola vez.
- El panel propone una sesión según el tiempo disponible; el perfil resume la evidencia por lección; las tarjetas tienen un modo de comprensión.
- Las lecciones largas tienen índice de apartados.
- No se ha tocado ningún vídeo, audio, subtítulo, fórmula de progreso, formato de exportación ni la sincronización.

## 2. Estado inicial verificado

| Medida | Valor de partida | Cómo se midió |
|---|---|---|
| Explicaciones que dependen del orden de las opciones | 34 (11 en quizzes, 23 en checkpoints) | `scripts/audit-feedback.mjs` con el detector nuevo; la n.º 34 la encontró el revisor de contenido |
| Preguntas de quiz sin explicación propia por opción | 153 (81 GCTI, 66 Security+ con frase genérica, 6 Redes) | `scripts/review-worklist.mjs` |
| Preguntas de GCTI sin objetivo | 175 de 251 | ídem |
| Preguntas con enlace a un apartado concreto | 39 (14 GCTI, 25 Security+, 0 Redes) | ídem |
| Examen de GCTI o Redes tras recargar | se perdía | reproducido en Chromium |
| JavaScript descodificado en Flashcards / Glosario | 1.097.166 / 1.095.474 bytes (límite 1.100.000) | Deducido de los márgenes que daba el encargo (2.834 y 4.526); no lo medí yo sobre `0916e82f` |

## 3. Problemas reproducidos

1. Explicaciones del tipo «la primera opción…» mostradas con las opciones barajadas (los nueve casos descritos y 25 más).
2. Recargar la página durante un simulacro de GCTI o Redes y ENS lo descartaba sin aviso.
3. Al fallar una pregunta, el motivo de la opción elegida solo aparecía en el resumen final, plegado.
4. «Repasar» llevaba al principio de la lección y sacaba al alumno de la corrección.
5. El panel ofrecía una única acción, igual tuviera el alumno cinco minutos o treinta.

## 4. Mejoras implementadas

| N.º | Objetivo | Qué se hizo | PR |
|---|---|---|---|
| 1 | Explicaciones independientes del orden | 34 textos reescritos; detector compartido en español e inglés, ampliado a listas «respectively / en ese orden»; prueba que recorre todos los bancos | 263, 267 |
| 2 | Calidad de las preguntas pendientes | 153 preguntas con explicación propia por opción, escritas leyendo su lección; revisión independiente | 265 |
| 3 | Pregunta ↔ objetivo ↔ apartado | 175 objetivos GCTI; 415 enlaces nuevos por texto de encabezado; apertura en otra pestaña con el apartado resaltado | 265 |
| 4 | Sesión de estudio | «Tu sesión de hoy» con 5, 10, 20 o 30 minutos, motivo, saltar pasos y modo examen | 265 |
| 5 | Diagnóstico | «Qué sabemos de cada lección» en el perfil, sin porcentajes nuevos y sin guardar nada | 265 |
| 6 | Repaso espaciado | Modo comprensión y resumen de cartas difíciles, sobre el mismo SM-2 | 265 |
| 7 | Recuperación de exámenes | Borrador local versionado, reloj por hora límite, corrección única entre pestañas | 264 |
| 8 | Experiencia de lección | Índice de apartados en 81 de 110 lecciones | 266 |
| 9 | Accesibilidad y móvil | Recorrido automático de las pantallas nuevas en siete anchos y zum al 200 % | 266 |
| 10 | Rendimiento | Sesión de estudio en carga diferida; medición de presupuestos | 265 |

## 5. Beneficio educativo esperado

Todo lo de esta sección es **esperado**, no medido.

- **Explicación de la opción elegida en el momento del fallo.** La corrección inmediata y específica ayuda más que un «incorrecto» genérico; el alumno ve por qué su razonamiento no vale, no solo cuál era la respuesta.
- **Enlace al apartado.** Reduce el coste de volver a la teoría, que es el paso que más se salta.
- **Objetivos GCTI.** Permiten al alumno ver qué parte del examen cubre cada fallo.
- **Sesión por tiempo.** Quita la decisión «qué hago ahora» y pone por delante lo que vence hoy; favorece sesiones cortas y frecuentes.
- **Diagnóstico honesto.** Evita la falsa seguridad: un quiz perfecto figura como «una sola comprobación».
- **Modo comprensión.** Pide explicar, ejemplificar y contrastar antes de ver la respuesta, en lugar de reconocerla.
- **Recuperación de examen.** No tiene beneficio de aprendizaje directo; evita perder un simulacro de hasta tres horas.

## 6. Resultados observados y medidos

| Medida | Antes | Después |
|---|---|---|
| Explicaciones dependientes del orden | 34 | 0 conocidas |
| Preguntas sin explicación propia por opción | 153 | 0 |
| Preguntas de GCTI sin objetivo | 175 | 0 |
| Preguntas con enlace a apartado | 39 | 454 |
| Pruebas automáticas | — | 941 aprobadas, 1 omitida (70 archivos) |
| Recorrido de pantallas nuevas en producción | — | 24 de 24 combinaciones |
| Recuperación de examen en producción | se perdía | 6 de 6 casos |

## 7. Cobertura pedagógica por itinerario y sección

Todas las preguntas de quiz de los tres itinerarios explican cada opción. La tabla da, por sección, lecciones, preguntas, preguntas con apartado y preguntas con objetivo.

| Sección | Lecciones | Preguntas | Con apartado | Con objetivo |
|---|---|---|---|---|
| GCTI s1 | 6 | 71 | 71 | 71 |
| GCTI s2 | 5 | 50 | 25 | 50 |
| GCTI s3 | 5 | 46 | 31 | 46 |
| GCTI s4 | 5 | 42 | 19 | 42 |
| GCTI s5 | 5 | 42 | 22 | 42 |
| Security+ sp1 | 7 | 51 | 0 | 51 |
| Security+ sp2 | 8 | 60 | 18 | 60 |
| Security+ sp3 | 7 | 53 | 0 | 53 |
| Security+ sp4 | 11 | 85 | 7 | 85 |
| Security+ sp5 | 8 | 59 | 0 | 59 |
| Security+ sp7 (SY0-801, opcional) | 7 | 56 | 0 | 0 (a propósito) |
| Redes op1 | 5 | 40 | 40 | — |
| Redes op2 | 5 | 40 | 39 | — |
| Redes op3 | 6 | 48 | 47 | — |
| Redes op4 | 5 | 40 | 39 | — |
| Redes op5 | 5 | 40 | 40 | — |
| Redes op6 | 7 | 56 | 56 | — |

s6 y sp6 son preparación de examen y no tienen quiz propio.

## 8. Cobertura de enlaces entre preguntas, objetivos y lecciones

- **GCTI:** 251 de 251 con objetivo (`GCTI-1`…`GCTI-9`); 168 con apartado. Las 83 restantes enlazan con la lección entera porque su contenido está antes del primer encabezado o repartido.
- **Security+:** 308 de 308 preguntas del 701 con objetivo SY0-701; 25 con apartado. Es el hueco mayor de enlaces: sp1, sp3 y sp5 no tienen ninguno.
- **SY0-801 (sp7):** sin códigos, a propósito, para no presentar numeración del borrador 801 como objetivos del 701.
- **Redes y ENS:** 261 de 264 con apartado. No tiene catálogo de objetivos y no se ha inventado uno.
- **Validaciones:** `review.test.ts` falla si un identificador no existe en su itinerario, si un encabezado desaparece o se duplica, si aparece un código que no es de GCTI o si una pregunta de GCTI queda sin objetivo. El apartado se guarda por texto, no por posición.

## 9. Funcionamiento de la personalización

`src/lib/studyPlan.ts` es una función pura. Orden de prioridad: examen en pausa, repaso que vence hoy, tarjetas que vencen, quiz pendiente, práctica del quiz más flojo y simulacro corto (si prepara examen o ya leyó todo), lectura nueva. Tras 14 días fuera recorta los repasos acumulados y lo dice. Guarda solo la duración elegida y la casilla de examen en `alertopolis:plan:v1`; no envía nada y queda fuera de la exportación y la sincronización.

- **Técnico:** 15 pruebas sobre diez perfiles (nuevo, lectura a medias, cinco minutos, muchas pendientes, tarjetas acumuladas, convalidaciones, recorrido completo, preparación de examen, examen en pausa, ausencia larga). En producción, perfil nuevo en los tres itinerarios y siete anchos.
- **Límite:** los perfiles con historial solo se han comprobado con pruebas unitarias, no en navegador. Los minutos son estimaciones.

## 10. Funcionamiento del diagnóstico de conocimientos

`src/lib/diagnosis.ts` clasifica cada lección en cinco estados a partir de las notas de quiz y del cuaderno de errores: sin datos, sin comprobar, por consolidar, una sola comprobación, recordado. Es una vista: no guarda nada, no cambia progreso, preparación ni XP, y se puede retirar sin migración. No hay diagnóstico «por concepto» más fino que la lección, porque las preguntas no están etiquetadas por concepto; afirmarlo sería precisión falsa.

## 11. Recuperación de exámenes

Borrador en `alertopolis:exam:v1:<itinerario>` (unos 950 bytes para 25 preguntas, sin clave de respuestas). El reloj usa la hora límite, así que el tiempo sigue corriendo con la pestaña cerrada. Si el examen vence estando fuera, se corrige una vez con lo respondido. Si otra pestaña lo retoma, la primera avisa y no registra nada. Un borrador ilegible bloquea empezar otro hasta que se descarta a mano. «Resetear progreso» lo borra. Security+ conserva su propio mecanismo, que no se ha tocado.

Comprobado en producción dos veces (tras la PR 264 y tras la 265): Redes y GCTI a 320, 390 y 1366 px, con recarga, segunda pestaña real y vencimiento.

## 12. Compatibilidad con el progreso existente

- La versión de persistencia sigue en 4 y `SYNC_SCHEMA` en 1. No hay migración.
- No cambian enunciados, opciones, claves ni identificadores: el cuaderno de errores y las mejores notas siguen valiendo. `practical.test.ts` lo exige campo a campo.
- Las tres claves nuevas de almacenamiento son independientes y versionadas, y borrarlas no afecta al progreso.
- No se han tocado las fórmulas de progreso, preparación, XP ni corrección.

## 13. Comparativas de rendimiento

JavaScript descodificado en la primera carga de cada ruta (`scripts/measure-study.cjs`, compilación local, una ronda):

| Ruta | Antes | Después | Límite |
|---|---|---|---|
| Flashcards | 1.097.166 (según el encargo) | 1.098.919 | 1.100.000 |
| Glosario | 1.095.474 (según el encargo) | 1.096.013 | 1.100.000 |
| Quiz op1m1 | — | 457.794 | 500.000 |
| Quiz s3m5 | — | 459.459 | 500.000 |

El primer intento de la sesión de estudio superó el límite de Flashcards (1.111.163); se resolvió cargándola aparte. Tras las cuatro primeras PR el margen de Flashcards bajó de 2.834 a 1.081 bytes. En la segunda tanda (PR 268) se separaron tarjetas y glosario por itinerario y se midieron tiempos; las cifras están en «Segunda tanda».

## 14. Accesibilidad automática y manual

- **Automática:** `scripts/check-study-surfaces.cjs` comprueba en las pantallas nuevas que no hay desbordamiento horizontal, que cada control tiene nombre, que mide al menos 44 px de alto y que nada lo tapa (`elementFromPoint`); que el apartado de destino recibe el foco y no queda bajo la cabecera fija. 24 de 24 en local y en producción.
- **Semántica revisada a mano en el código:** botones de tiempo con `aria-pressed`, índice dentro de `nav` con nombre, texto «se abre en otra pestaña» para lectores de pantalla, idioma marcado en los textos en inglés.
- **No realizada:** prueba con un lector de pantalla real (NVDA, VoiceOver, TalkBack) y navegación completa solo con teclado por una persona. No la intenté: exige escuchar la salida de voz en el equipo de la autora y decidí no tomar el control de su escritorio. No se afirma conformidad con WCAG.

## 15. Capturas representativas

Tomadas en producción con perfil vacío, itinerario Redes y ENS, a 1366 y 390 px. Están en `docs/auditoria-2026-12-14/`:

- `sesion-escritorio.png`, `sesion-movil.png`
- `correccion-escritorio.png`, `correccion-movil.png`
- `indice-escritorio.png`, `indice-movil.png`
- `evidencia-escritorio.png`, `evidencia-movil.png`

## 16. Pruebas ejecutadas

- `npx tsc --noEmit` y `npm run build` antes de cada PR.
- Suite completa: 70 archivos, 941 aprobadas, 1 omitida.
- Pruebas nuevas: `positionRefs` (5), `examDraft` (14), `review` (cobertura y coherencia del mapa), `studyPlan` (15), `diagnosis` (5).
- Navegador: `check-exam-recovery.cjs` y `check-study-surfaces.cjs` en local y en producción; comprobaciones manuales en el panel del navegador de quizzes, corrección, enlaces, perfil y tarjetas.
- Revisión de contenido: un revisor independiente de solo lectura sobre las 153 preguntas con explicaciones nuevas; sin errores graves y siete retoques aplicados.

## 17. Enlaces

| PR | Commit en main | Actions |
|---|---|---|
| [#263](https://github.com/llopez-s/ticourse/pull/263) | `96d2ddff` | 49366576304, correcto |
| [#264](https://github.com/llopez-s/ticourse/pull/264) | `9efb1333` | 49368952415, correcto |
| [#265](https://github.com/llopez-s/ticourse/pull/265) | `ab7879e1` | 49372398885, correcto |
| [#266](https://github.com/llopez-s/ticourse/pull/266) | `defb04c8` | 49379583547, correcto |
| [#267](https://github.com/llopez-s/ticourse/pull/267) | `c8c6503b` | 49501556040, correcto |
| [#268](https://github.com/llopez-s/ticourse/pull/268) | segunda tanda | ver la PR |

Producción: <https://llopez-s.github.io/ticourse/>. Detalle por lote: `docs/auditoria-aprendizaje-2026-12-14.md`.

## 18. Verificación de integridad audiovisual

Los árboles de git tienen el mismo hash en `0916e82f` y en la rama de esta última PR (comprobado de nuevo tras integrar la 266):

| Carpeta | Hash |
|---|---|
| `public/videos` (275 archivos) | `2069febe40cf14357d36bd8893cc1e42a5db49ee` |
| `video` | `5d9e818348b9a651570474cc2cef27c75194f1cb` |
| `public/labs` | `9b47f920b9ce08ab4685d0b2b5988f5803865479` |

Un hash de árbol idéntico implica que ningún archivo versionado de esas carpetas ha cambiado. No cubre los archivos ignorados por git (por ejemplo, los MP4 de `video/*/out/`), que esta intervención tampoco ha tocado.

## 19. Riesgos y limitaciones

- **Presupuesto de Flashcards:** resuelto el 15 de diciembre (ver «Segunda tanda»); el margen pasa de 1.081 a unos 93.000 bytes.
- **Objetivos GCTI de s2 a s5** asignados por la tabla general del mapa, no por guion de lección. Hay casos discutibles (s5m5q1–q6, todo s2m2, entre otros) listados en la auditoría.
- **Dudas de contenido sin resolver**, porque cambiar una clave exige evidencia: pistas de forma en diez preguntas de Security+; «rogue AP» definido de dos maneras (sp2m7q3 y sp2m2q4); sp2m6q4 pregunta por «malware type» y la clave es un keylogger físico; tres `explain` antiguos hablan de «las otras opciones» sin enumerarlas, lo que no confunde al barajar (sp2m5q4, s2m5q9, op1m3q7); op3m4q8 casi duplica op3m3q5.
- **Abrir el repaso en otra pestaña** conserva la corrección, pero en móvil obliga a cambiar de pestaña para volver.
- **Las preferencias de sesión y de tarjetas no se borran con «Resetear progreso»**; son ajustes, no progreso.
- **Nada de esto está validado con estudiantes.**

## 20. Backlog priorizado

1. Decidir sobre las dudas de contenido de la sección 19 (requiere criterio de la autora).
2. Enlaces a apartado en Security+ sp1, sp3 y sp5 (0 de 163) y el resto de sp2 y sp4.
3. Guion por lección de los objetivos GCTI de s2 a s5, y revisar las asignaciones discutibles.
4. Prueba con lector de pantalla real y recorrido de teclado.
5. Averiguar con una traza (`STUDY_TRACE=1`) dónde se van los 3,6 s que tarda el Glosario en estar listo; el peso ya no es la causa.
6. Revisión lección a lección: quedan lecciones con menos de cuatro encabezados (eran 29 antes de la tercera tanda, que añadió encabezados a 15) y tres no tienen ninguno.
7. Comprobar en navegador la sesión de estudio con perfiles con historial.
8. Validación con estudiantes reales: si la sesión propuesta se sigue, y si los fallos se recuerdan a los pocos días.

## Estado de los diez objetivos

| N.º | Objetivo | Estado |
|---|---|---|
| 1 | Explicaciones independientes del orden | Completado y verificado en producción |
| 2 | Calidad pedagógica de las preguntas pendientes | Completado y verificado en producción; dudas de contenido pendientes de decisión |
| 3 | Mapa pregunta ↔ objetivo ↔ apartado | Completado y verificado en producción; Security+ parcial en enlaces a apartado |
| 4 | Sesión de estudio personalizada | Completado y verificado en producción; pendiente de validación con usuarios reales |
| 5 | Diagnóstico de conocimientos | Completado y verificado en producción, por lección; por concepto, pendiente de decisión |
| 6 | Repaso espaciado y comprensión | Completado y verificado en producción; pendiente de validación con usuarios reales |
| 7 | Recuperación de exámenes | Completado y verificado en producción |
| 8 | Experiencia dentro de la lección | Parcialmente completado: auditadas las 110, línea de lectura e índice hechos; encabezados insertados en 15 lecciones (tercera tanda); partir párrafos, pendiente de decisión |
| 9 | Accesibilidad y móvil | Parcialmente completado: móvil, teclado y árbol accesible comprobados con recorridos automáticos; lector de pantalla real no realizado |
| 10 | Rendimiento y fiabilidad | Parcialmente completado: Flashcards y Glosario pesan entre un 27 % y un 58 % menos según el itinerario; el tiempo de carga medido no cambia y no se ha trabajado la fiabilidad |

## Segunda tanda (15 de diciembre): objetivos 8, 9 y 10

Detalle y tablas en el «Lote 6» de `docs/auditoria-aprendizaje-2026-12-14.md`.

**Objetivo 8, lecciones.**
- *Técnico:* `scripts/audit-lessons.mjs` mide la forma de las 110 lecciones. La prosa se limita a 60ch y el índice de apartados aparece desde tres encabezados (94 lecciones).
- *Observado:* 76 lecciones tienen párrafos de más de 150 palabras y 14 tienen tramos de más de 900 palabras sin encabezado. La línea de lectura en escritorio baja de 101 a 82 caracteres.
- *Esperado:* líneas de unos 80 caracteres se leen con menos esfuerzo que las de 100; no se ha medido con lectores.
- *Pendiente de decisión:* partir párrafos cambia el contenido. Los encabezados se insertaron en la tercera tanda (abajo) en 13 de las 14 lecciones señaladas.

**Objetivo 9, accesibilidad.**
- *Técnico:* `scripts/check-keyboard.cjs` completa el recorrido sin ratón en los tres itinerarios y revisa la estructura que usa un lector de pantalla.
- *Observado:* un fallo, el título de la pestaña no cambiaba entre rutas; corregido. Cero hallazgos después.
- *No realizado:* escuchar la aplicación con un lector de pantalla real.

**Objetivo 10, rendimiento.**
- *Técnico:* tarjetas y glosario se descargan por itinerario.
- *Observado:* en Redes, Flashcards pasa de 1.098.958 a 606.532 bytes descodificados y de 375 a 205 KB transferidos; Glosario, igual. Por itinerario: GCTI 462.516 (−58 %), Security+ 802.406 (−27 %). La mediana hasta estar lista no cambia (1,91 s → 1,82 s y 3,61 s → 3,61 s). Un fallo de descarga muestra el aviso con «Recargar la página» y se recupera.
- *Esperado:* menos datos móviles y menos memoria; la ganancia de tiempo en redes lentas no se ha medido.

Estas cifras salen de la compilación local. En producción se repiten los recorridos de teclado, pantallas y exámenes y se comprueba que cada itinerario pide solo su fragmento; el resultado queda anotado en la PR 268.

## Tercera tanda (15 de diciembre): encabezados en las lecciones largas

Aprobada por la autora («Sí, empézalo»). Detalle en el lote 7 de `docs/auditoria-aprendizaje-2026-12-14.md`.

- *Técnico:* 20 encabezados en 15 lecciones (13 de las 14 señaladas, más `sp1m7` y `op1m5`), sin tocar ningún otro bloque. Un enlace posicional de Security+ ajustado y cuatro preguntas de Redes reapuntadas al apartado nuevo.
- *Observado:* lecciones con un tramo de más de 900 palabras sin encabezado, de 14 a 2 (`sp3m7`, 912; `sp4m4`, 902); con más de 1.500 palabras y menos de cuatro encabezados, de 5 a 0. Los 3.081 puntos de lectura posibles de antes del cambio se siguen encontrando.
- *Esperado:* el índice «En esta lección» y los enlaces de repaso llevan a apartados más cortos; no se ha medido con lectores.
- *Limitación:* un enlace `?block=N` guardado a mano en esas lecciones puede caer unos bloques antes.
