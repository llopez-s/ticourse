# Alertópolis · Cómo volver al estudio y comprobar lo aprendido

13–14 de diciembre de 2026 · [Abrir la aplicación](https://llopez-s.github.io/ticourse/) · [Auditoría y datos experimentales](auditoria-aprendizaje-2026-12-13.md)

## Qué cambia para el alumno

En el panel puedes elegir el siguiente paso del itinerario o retomar un bloque de lectura. El cuaderno recupera respuestas confirmadas desde esta versión y permite pausar y retomar repasos cortos. La cobertura de explicaciones específicas aumenta en 606 preguntas. En los recorridos con datos ficticios se ha observado recuperación de estado y navegación. Falta medir retención, comprensión y tiempos de estudio con personas.

| Fricción reproducida | Prioridad | Respuesta y límite |
|---|---|---|
| Al recargar op1m1 se volvía de 1.800 px al inicio | P0 | Botón para retomar por bloque y opción de volver al principio |
| Tras confirmar un fallo y recargar quedaba la estadística sin la alternativa elegida | P0 | Cuaderno local e historial a partir de la nueva versión |
| Para recuperar un error había que volver a encontrar la pregunta | P0 | Un reintento o series de hasta 3, 5 y 10 con balance y acceso a la lección |
| Una explicación remitía a «la última opción» después de barajar | P1 | 25 revisiones y comprobación automática del lenguaje de posición |
| El panel desbordaba a 598 px en 320 con texto doble y el caso del simulacro exigía desplazamiento lateral | P1 | Ajuste de cabecera, grupos, tablas y texto preformateado |

### Lectura y panel

Se almacena una referencia por lección e itinerario, con huella de contenido y contexto de encabezado para tolerar cambios. Si un bloque deja de existir la recuperación puede ser aproximada. El guardado agrupa eventos (450 ms) y vacía lo pendiente al salir. El cierre abrupto del proceso puede impedir el último guardado. El panel conserva la recomendación de lección pendiente cuando se consulta material anterior. Una apertura ordinaria ofrece retomar, el enlace específico del panel lo hace directamente. Los destinos explícitos de búsqueda y vídeo tienen prioridad. Los controles intermedios deben responderse de nuevo.

### Qué recuerda el cuaderno

El quiz común registra al confirmar. Los exámenes comunes de GCTI y Redes registran al entregar, incluidos blancos. No se recuperan respuestas sin confirmar, exámenes abandonados ni errores anteriores sin registro. Los formularios independientes de Security+, los jefes y las pruebas de nivel quedan fuera. El cuaderno conserva el último fallo o blanco y contadores por pregunta, con índice de opción original y control de cambios. Se puede filtrar por sección y lección, consultar las alternativas, practicar y volver al contenido. Un acierto inmediato permite practicar. Para salir de pendientes hacen falta dos aciertos espaciados con vencimiento y al menos 24 horas desde el último intento o consulta de la solución en el cuaderno. Se reutiliza el cálculo de intervalos de las tarjetas sin escribir en su historial. Es una señal de práctica, no una prueba de dominio.

Si sales del repaso para leer una lección, elige «Continuar repaso» en el panel o en el cuaderno. Verás la siguiente pregunta sin responder. También puedes pausar la serie o recuperar el resumen si ya la terminaste. Al cerrar la serie conservas tu historial de errores y puedes elegir otra. La selección de preguntas se guarda en el navegador aunque cambies de itinerario. Las opciones de una pregunta sin contestar pueden cambiar de orden.

### Compatibilidad y riesgos

Datos locales separados del progreso, versionados por itinerario, sin cuenta adicional ni seguimiento. Límites de 150 marcas y 64.000 caracteres para lectura, 400 preguntas y 200.000 caracteres para errores y una serie de hasta 10 preguntas y 4.096 caracteres por itinerario. Las funciones pueden perder persistencia si el navegador bloquea las escrituras o agota la cuota. No se migran registros desconocidos. No hay fusión entre pestañas ni traslado automático al cambiar de dispositivo, perfil o navegador. Borrar los datos del sitio elimina estos registros. Para retirar la función basta volver al código anterior, sin restaurar la base de progreso.

## Cómo interpretar las cifras

- La media de secciones con jefe y lecciones usa lectura (40 %), mejores resultados de quiz (30 %), laboratorios (15 %) y jefe (15 %, máximo del componente al alcanzar 80). Se redistribuye el peso de componentes ausentes. Las convalidaciones cuentan como lecciones hechas y se toma la mayor puntuación entre convalidación y mejor quiz. Una nota alta antigua puede ocultar un fallo reciente.
- La preparación independiente de Security+ exige fundamentos con al menos 80 %, dos formularios diferentes aptos separados por al menos siete días desde sus inicios, terminados en los últimos 30 días, sin ayuda, exposición previa ni importación. Exige 90 ítems evaluados a tiempo, al menos 85 % global, 80 % práctico y en cada dominio, sin errores críticos. No equivale al baremo oficial.
- Una tarjeta madura tiene intervalo de al menos 21 días. El cupo de tarjetas nuevas es de 10 diarias. La racha compartida cuenta actividad registrada incluso con cero XP y puede consumir una protección ante un día perdido. XP, misiones y logros describen actividad. Las repeticiones del cuaderno no elevan el XP ni las mejores notas.
- Se mantienen fórmulas, criterios, almacenamiento histórico y sincronización. Una métrica de práctica reciente que sustituya a la mejor nota requeriría decidir ventana, ponderación y compatibilidad.

## Evidencias

[Lectura móvil](lectura-local/reading-390.png) · [Escritorio](lectura-local/reading-1366.png) · [Corrección móvil](lectura-local/opo-review-390.png) · [Corrección de escritorio](lectura-local/opo-review-1366.png)

[Cuaderno móvil](lectura-local/notes-390.png) · [Cuaderno de escritorio](lectura-local/notes-1366.png) · [Zoom nativo](lectura-local/zoom-quiz.png) · [Simulacro](lectura-local/form320.png)

### Explicaciones por sección

Cada celda sigue el orden de las secciones del curso. En Security+ se cuentan por separado los textos que todavía contienen la fórmula genérica identificada. La ausencia de esa frase no certifica calidad.

| Banco | Total por sección | Antes | Después |
|---|---|---|---|
| GCTI, 1–5 | 71, 50, 46, 42, 42 | 11, 0, 3, 9, 8 | 55, 12, 22, 41, 40 |
| Redes y ENS, 1–6 | 40, 40, 48, 40, 40, 56 | 9, 2, 10, 2, 0, 8 | 39, 40, 46, 40, 38, 55 |
| Security+, 1–5 y 7 | 51, 60, 53, 85, 59, 56 | 364/364 con campos | 364/364 con campos |
| Security+, genéricas | 1–5 y 7 | 50, 60, 52, 85, 59, 0 | 9, 30, 3, 18, 6, 0 |

El validador `node scripts/audit-feedback.mjs` separa errores de estructura de alertas de revisión editorial. Quedan 81 preguntas de GCTI y 6 de Redes sin explicación por alternativa. Prioridad editorial para Redes S3 y para GCTI S3 y S2. Las 66 genéricas de Security+ pendientes requieren una revisión individual, incluida la posible ambigüedad de las alternativas.

### Rendimiento reproducible

Los [datos por ejecución](lectura-local/mediciones.jsonl) corresponden al lote de búsqueda previo a las ampliaciones editoriales. Con Playwright externo en NODE_PATH, Chromium en CH y ROUNDS=12, ejecutar `node scripts/measure-study.cjs ruta-base/dist ruta-candidata/dist` sin otras pruebas o compilaciones. La [auditoría](auditoria-aprendizaje-2026-12-13.md) detalla tamaño decodificado, transferencias, peticiones, dependencias, tiempos, dispersión y tareas largas.

| Indicador | Base 5820e774 | Lote de búsqueda |
|---|---:|---:|
| JS transferido examen, bytes | 273.520 | 275.544 |
| JS transferido búsqueda, bytes | 459.587 | 461.158 |
| Buscador utilizable, mediana ms | 2.566,5 | 2.623 |
| Primera interacción, mediana ms | 805 | 765,5 |
| Rango intercuartílico de la primera interacción, ms | 167 | 294 |
| Segunda interacción, mediana ms | 136,5 | 154 |

La preparación inicial del índice tiene un coste medible. La prueba aislada con DNS y CPU ralentizada al doble dio 101 ms en frío y 2 ms en repetición. La diferencia de medianas de la primera interacción queda dentro de la dispersión. Los datos no permiten atribuir los 370 ms históricos a una causa única ni afirmar una aceleración reproducible.

### Entregas y trazabilidad

Partida comprobada en [5820e774](https://github.com/llopez-s/ticourse/commit/5820e774) tras revisar #185–188. Cada fila enlaza el cambio, su integración en main y la ejecución de Pages.

| Lote | PR | Integración | Actions |
|---|---|---|---|
| Lectura | [#189](https://github.com/llopez-s/ticourse/pull/189) | [0f797b79](https://github.com/llopez-s/ticourse/commit/0f797b79) | [49122289551](https://github.com/llopez-s/ticourse/actions/runs/49122289551) |
| Cuaderno | [#190](https://github.com/llopez-s/ticourse/pull/190) | [dfd7e27e](https://github.com/llopez-s/ticourse/commit/dfd7e27e) | [49124127122](https://github.com/llopez-s/ticourse/actions/runs/49124127122) |
| Búsqueda | [#191](https://github.com/llopez-s/ticourse/pull/191) | [cc59f669](https://github.com/llopez-s/ticourse/commit/cc59f669) | [49125892793](https://github.com/llopez-s/ticourse/actions/runs/49125892793) |
| Security+ | [#192](https://github.com/llopez-s/ticourse/pull/192) | [e47a6454](https://github.com/llopez-s/ticourse/commit/e47a6454) | [49126972150](https://github.com/llopez-s/ticourse/actions/runs/49126972150) |
| GCTI | [#193](https://github.com/llopez-s/ticourse/pull/193) | [1ae35610](https://github.com/llopez-s/ticourse/commit/1ae35610) | [49127809054](https://github.com/llopez-s/ticourse/actions/runs/49127809054) |
| Redes y ENS | [#194](https://github.com/llopez-s/ticourse/pull/194) | [786018aa](https://github.com/llopez-s/ticourse/commit/786018aa) | [49129177552](https://github.com/llopez-s/ticourse/actions/runs/49129177552) |
| Accesibilidad | [#195](https://github.com/llopez-s/ticourse/pull/195) | [cd9de6a8](https://github.com/llopez-s/ticourse/commit/cd9de6a8) | [49130758705](https://github.com/llopez-s/ticourse/actions/runs/49130758705) |

| Complemento e informe | [#196](https://github.com/llopez-s/ticourse/pull/196) | [e2a20b0d](https://github.com/llopez-s/ticourse/commit/e2a20b0d) | [49132180081](https://github.com/llopez-s/ticourse/actions/runs/49132180081) |
| Glosario | [#197](https://github.com/llopez-s/ticourse/pull/197) | [c5ab3f1f](https://github.com/llopez-s/ticourse/commit/c5ab3f1f) | [49134647498](https://github.com/llopez-s/ticourse/actions/runs/49134647498) |
| Gobierno y criptografía | [#198](https://github.com/llopez-s/ticourse/pull/198) | [53603f06](https://github.com/llopez-s/ticourse/commit/53603f06) | [49135035034](https://github.com/llopez-s/ticourse/actions/runs/49135035034) |
| Repaso de hoy | [#199](https://github.com/llopez-s/ticourse/pull/199) | [d19c81fd](https://github.com/llopez-s/ticourse/commit/d19c81fd) | [49135576559](https://github.com/llopez-s/ticourse/actions/runs/49135576559) |
| Panel | [#200](https://github.com/llopez-s/ticourse/pull/200) | [ff149cf5](https://github.com/llopez-s/ticourse/commit/ff149cf5) | [49136946100](https://github.com/llopez-s/ticourse/actions/runs/49136946100) |
| Avisos de práctica | [#201](https://github.com/llopez-s/ticourse/pull/201) | [d406dcb6](https://github.com/llopez-s/ticourse/commit/d406dcb6) | [49138286864](https://github.com/llopez-s/ticourse/actions/runs/49138286864) |
| Datos y continuidad | [#202](https://github.com/llopez-s/ticourse/pull/202) | [3ff56a19](https://github.com/llopez-s/ticourse/commit/3ff56a19) | [49139733837](https://github.com/llopez-s/ticourse/actions/runs/49139733837) |
| Interrupción de exámenes | [#203](https://github.com/llopez-s/ticourse/pull/203) | [996bf051](https://github.com/llopez-s/ticourse/commit/996bf051) | [49140428068](https://github.com/llopez-s/ticourse/actions/runs/49140428068) |
| Salida de simulacros | [#204](https://github.com/llopez-s/ticourse/pull/204) | [b0ff3d1a](https://github.com/llopez-s/ticourse/commit/b0ff3d1a) | [49142086369](https://github.com/llopez-s/ticourse/actions/runs/49142086369) |
| Confianza | [#205](https://github.com/llopez-s/ticourse/pull/205) | [1b1199f7](https://github.com/llopez-s/ticourse/commit/1b1199f7) | [49143374570](https://github.com/llopez-s/ticourse/actions/runs/49143374570) |
| Evidencia en GCTI | [#206](https://github.com/llopez-s/ticourse/pull/206) | [b87320d2](https://github.com/llopez-s/ticourse/commit/b87320d2) | [49144355715](https://github.com/llopez-s/ticourse/actions/runs/49144355715) |
| Identidad y permisos | [#207](https://github.com/llopez-s/ticourse/pull/207) | [3e8f5140](https://github.com/llopez-s/ticourse/commit/3e8f5140) | [49146276083](https://github.com/llopez-s/ticourse/actions/runs/49146276083) |
| Títulos de vídeo | [#208](https://github.com/llopez-s/ticourse/pull/208) | [3101435e](https://github.com/llopez-s/ticourse/commit/3101435e) | [49147906790](https://github.com/llopez-s/ticourse/actions/runs/49147906790) |
| Redes de operador | [#209](https://github.com/llopez-s/ticourse/pull/209) | [e28dfde4](https://github.com/llopez-s/ticourse/commit/e28dfde4) | [49149765373](https://github.com/llopez-s/ticourse/actions/runs/49149765373) |
| Referencias del banco | [#210](https://github.com/llopez-s/ticourse/pull/210) | [6224107b](https://github.com/llopez-s/ticourse/commit/6224107b) | [49150662481](https://github.com/llopez-s/ticourse/actions/runs/49150662481) |
| Atribución y confianza | [#211](https://github.com/llopez-s/ticourse/pull/211) | [e57d7617](https://github.com/llopez-s/ticourse/commit/e57d7617) | [49152091150](https://github.com/llopez-s/ticourse/actions/runs/49152091150) |
| Orden de reintento | [#212](https://github.com/llopez-s/ticourse/pull/212) | [18462993](https://github.com/llopez-s/ticourse/commit/18462993) | [49154578116](https://github.com/llopez-s/ticourse/actions/runs/49154578116) |
| Nube y automatización | [#213](https://github.com/llopez-s/ticourse/pull/213) | [dfa6ddaa](https://github.com/llopez-s/ticourse/commit/dfa6ddaa) | [49156991078](https://github.com/llopez-s/ticourse/actions/runs/49156991078) |
| Protección tras reinicios | [#214](https://github.com/llopez-s/ticourse/pull/214) | [29495092](https://github.com/llopez-s/ticourse/commit/29495092) | [49158164573](https://github.com/llopez-s/ticourse/actions/runs/49158164573) |
| Respuesta y evidencia | [#215](https://github.com/llopez-s/ticourse/pull/215) | [1b1ea436](https://github.com/llopez-s/ticourse/commit/1b1ea436) | [49159818968](https://github.com/llopez-s/ticourse/actions/runs/49159818968) |
| Regreso a la búsqueda | [#216](https://github.com/llopez-s/ticourse/pull/216) | [579066c1](https://github.com/llopez-s/ticourse/commit/579066c1) | [49163032843](https://github.com/llopez-s/ticourse/actions/runs/49163032843) |
| Reparto y recuperación del servicio | [#217](https://github.com/llopez-s/ticourse/pull/217) | [a80b0364](https://github.com/llopez-s/ticourse/commit/a80b0364) | [49165558146](https://github.com/llopez-s/ticourse/actions/runs/49165558146) |
| Retomar una serie del cuaderno | [#218](https://github.com/llopez-s/ticourse/pull/218) | [ff679da3](https://github.com/llopez-s/ticourse/commit/ff679da3) | [49167005188](https://github.com/llopez-s/ticourse/actions/runs/49167005188) |
| Retomar desde el panel | [#219](https://github.com/llopez-s/ticourse/pull/219) | [fdb7a56f](https://github.com/llopez-s/ticourse/commit/fdb7a56f) | [49168154467](https://github.com/llopez-s/ticourse/actions/runs/49168154467) |
| Aislamiento y funciones de red | [#220](https://github.com/llopez-s/ticourse/pull/220) | [4b16d234](https://github.com/llopez-s/ticourse/commit/4b16d234) | [49169460624](https://github.com/llopez-s/ticourse/actions/runs/49169460624) |
| Difusión y evaluación de fuentes | [#221](https://github.com/llopez-s/ticourse/pull/221) | [bd7cf59d](https://github.com/llopez-s/ticourse/commit/bd7cf59d) | [49171142857](https://github.com/llopez-s/ticourse/actions/runs/49171142857) |
| Foco y visibilidad del bloque | [#222](https://github.com/llopez-s/ticourse/pull/222) | [249f075e](https://github.com/llopez-s/ticourse/commit/249f075e) | [49172413333](https://github.com/llopez-s/ticourse/actions/runs/49172413333) |
| Directorio e identidad federada | [#223](https://github.com/llopez-s/ticourse/pull/223) | [b9df2fc7](https://github.com/llopez-s/ticourse/commit/b9df2fc7) | [49173993604](https://github.com/llopez-s/ticourse/actions/runs/49173993604) |
| Descarga y nota del examen | [#224](https://github.com/llopez-s/ticourse/pull/224) | [d8aa7c91](https://github.com/llopez-s/ticourse/commit/d8aa7c91) | [49176870953](https://github.com/llopez-s/ticourse/actions/runs/49176870953) |
| Borrar y volver a buscar | [#225](https://github.com/llopez-s/ticourse/pull/225) | [f4d18dde](https://github.com/llopez-s/ticourse/commit/f4d18dde) | [49178246259](https://github.com/llopez-s/ticourse/actions/runs/49178246259) |
| Criterios de operación y dispositivos | [#226](https://github.com/llopez-s/ticourse/pull/226) | [fec314a7](https://github.com/llopez-s/ticourse/commit/fec314a7) | [49178845068](https://github.com/llopez-s/ticourse/actions/runs/49178845068) |
| Nota, XP y logros | [#227](https://github.com/llopez-s/ticourse/pull/227) | [c9bba23a](https://github.com/llopez-s/ticourse/commit/c9bba23a) | [49180463656](https://github.com/llopez-s/ticourse/actions/runs/49180463656) |
| Responsabilidades y plazos del ENS | [#228](https://github.com/llopez-s/ticourse/pull/228) | [3fca5c84](https://github.com/llopez-s/ticourse/commit/3fca5c84) | [49181225568](https://github.com/llopez-s/ticourse/actions/runs/49181225568) |
| Evidencias e intención en Security+ | [#229](https://github.com/llopez-s/ticourse/pull/229) | [7192c0f3](https://github.com/llopez-s/ticourse/commit/7192c0f3) | [49183078031](https://github.com/llopez-s/ticourse/actions/runs/49183078031) |
| Longitud de opciones y recuperación | [#230](https://github.com/llopez-s/ticourse/pull/230) | [52042053](https://github.com/llopez-s/ticourse/commit/52042053) | [49184244462](https://github.com/llopez-s/ticourse/actions/runs/49184244462) |
| Guardado sin espacio y perfiles incompatibles | [#231](https://github.com/llopez-s/ticourse/pull/231) | [a2fa7a54](https://github.com/llopez-s/ticourse/commit/a2fa7a54) | [49186620219](https://github.com/llopez-s/ticourse/actions/runs/49186620219) |
| Firma electrónica y sellos de tiempo | [#232](https://github.com/llopez-s/ticourse/pull/232) | [d4ed4840](https://github.com/llopez-s/ticourse/commit/d4ed4840) | [49187288838](https://github.com/llopez-s/ticourse/actions/runs/49187288838) |
| Conectividad e identidad | [#233](https://github.com/llopez-s/ticourse/pull/233) | [dab95877](https://github.com/llopez-s/ticourse/commit/dab95877) | [49188179126](https://github.com/llopez-s/ticourse/actions/runs/49188179126) |
| Repaso por concepto | [#234](https://github.com/llopez-s/ticourse/pull/234) | [132b5174](https://github.com/llopez-s/ticourse/commit/132b5174) | [49189415467](https://github.com/llopez-s/ticourse/actions/runs/49189415467) |
| Descarga del repaso y búsqueda histórica | [#235](https://github.com/llopez-s/ticourse/pull/235) | [2af7f24c](https://github.com/llopez-s/ticourse/commit/2af7f24c) | [49192727833](https://github.com/llopez-s/ticourse/actions/runs/49192727833) |
| Cuaderno sin espacio y aciertos espaciados | [#236](https://github.com/llopez-s/ticourse/pull/236) | [ed5f13a7](https://github.com/llopez-s/ticourse/commit/ed5f13a7) | [49194925922](https://github.com/llopez-s/ticourse/actions/runs/49194925922) |
| Accesibilidad del cuaderno | [#237](https://github.com/llopez-s/ticourse/pull/237) | [189abbdd](https://github.com/llopez-s/ticourse/commit/189abbdd) | [49196161670](https://github.com/llopez-s/ticourse/actions/runs/49196161670) |
| Prioridades de GCTI | [#238](https://github.com/llopez-s/ticourse/pull/238) | [0b663b53](https://github.com/llopez-s/ticourse/commit/0b663b53) | [49197538778](https://github.com/llopez-s/ticourse/actions/runs/49197538778) |
| Decisiones operativas de Security+ | [#239](https://github.com/llopez-s/ticourse/pull/239) | [e0cc1830](https://github.com/llopez-s/ticourse/commit/e0cc1830) | [49198695762](https://github.com/llopez-s/ticourse/actions/runs/49198695762) |
| Protección de respuestas de Security+ | [#240](https://github.com/llopez-s/ticourse/pull/240) | [4bf62139](https://github.com/llopez-s/ticourse/commit/4bf62139) | [49199904132](https://github.com/llopez-s/ticourse/actions/runs/49199904132) |
| Posición en las evaluaciones de Security+ | [#241](https://github.com/llopez-s/ticourse/pull/241) | [50e724a1](https://github.com/llopez-s/ticourse/commit/50e724a1) | [49200918052](https://github.com/llopez-s/ticourse/actions/runs/49200918052) |
| Fundamentos de redes | [#242](https://github.com/llopez-s/ticourse/pull/242) | [8869e832](https://github.com/llopez-s/ticourse/commit/8869e832) | [49202130487](https://github.com/llopez-s/ticourse/actions/runs/49202130487) |
| Medidas y responsabilidades del ENS | [#243](https://github.com/llopez-s/ticourse/pull/243) | [be91955f](https://github.com/llopez-s/ticourse/commit/be91955f) | [49203262489](https://github.com/llopez-s/ticourse/actions/runs/49203262489) |
| Servicios de red | [#244](https://github.com/llopez-s/ticourse/pull/244) | [1553ce85](https://github.com/llopez-s/ticourse/commit/1553ce85) | [49204395384](https://github.com/llopez-s/ticourse/actions/runs/49204395384) |
| Infraestructuras de comunicaciones | [#245](https://github.com/llopez-s/ticourse/pull/245) | [c0ca0518](https://github.com/llopez-s/ticourse/commit/c0ca0518) | [49205528514](https://github.com/llopez-s/ticourse/actions/runs/49205528514) |
| Balanceo y alta disponibilidad | [#246](https://github.com/llopez-s/ticourse/pull/246) | [86344f7f](https://github.com/llopez-s/ticourse/commit/86344f7f) | [49206696742](https://github.com/llopez-s/ticourse/actions/runs/49206696742) |
| Redes y ENS · Identidad corporativa | [#247](https://github.com/llopez-s/ticourse/pull/247) | [45325845](https://github.com/llopez-s/ticourse/commit/45325845) | [49207983812](https://github.com/llopez-s/ticourse/actions/runs/49207983812) |
| Recuperación del quiz de lección | [#248](https://github.com/llopez-s/ticourse/pull/248) | [259797b4](https://github.com/llopez-s/ticourse/commit/259797b4) | [49210643532](https://github.com/llopez-s/ticourse/actions/runs/49210643532) |
| Límites de la evidencia en Security+ | [#249](https://github.com/llopez-s/ticourse/pull/249) | [7765c6c9](https://github.com/llopez-s/ticourse/commit/7765c6c9) | [49211702088](https://github.com/llopez-s/ticourse/actions/runs/49211702088) |
| Alcance de las fuentes en GCTI | [#250](https://github.com/llopez-s/ticourse/pull/250) | [1f2e2e57](https://github.com/llopez-s/ticourse/commit/1f2e2e57) | [49212530123](https://github.com/llopez-s/ticourse/actions/runs/49212530123) |
| Aciertos tras la reanudación | [#251](https://github.com/llopez-s/ticourse/pull/251) | [3b6a8aa2](https://github.com/llopez-s/ticourse/commit/3b6a8aa2) | [49215252460](https://github.com/llopez-s/ticourse/actions/runs/49215252460) |
| Servicios de red y continuidad del quiz | [#252](https://github.com/llopez-s/ticourse/pull/252) | [713757c0](https://github.com/llopez-s/ticourse/commit/713757c0) | [49217981846](https://github.com/llopez-s/ticourse/actions/runs/49217981846) |
| Cabecera y tareas largas | [#253](https://github.com/llopez-s/ticourse/pull/253) | [425c590a](https://github.com/llopez-s/ticourse/commit/425c590a) | [49222762779](https://github.com/llopez-s/ticourse/actions/runs/49222762779) |
| Recuperación de supuestos | [#254](https://github.com/llopez-s/ticourse/pull/254) | [cc826aeb](https://github.com/llopez-s/ticourse/commit/cc826aeb) | [49225030463](https://github.com/llopez-s/ticourse/actions/runs/49225030463) |
| Protección de cuadernos | [#255](https://github.com/llopez-s/ticourse/pull/255) | [c797fce7](https://github.com/llopez-s/ticourse/commit/c797fce7) | [49229041782](https://github.com/llopez-s/ticourse/actions/runs/49229041782) |
| Proveedores y soporte | [#256](https://github.com/llopez-s/ticourse/pull/256) | [7c928ff4](https://github.com/llopez-s/ticourse/commit/7c928ff4) | [49231046822](https://github.com/llopez-s/ticourse/actions/runs/49231046822) |
| Comparar hipótesis y evaluar indicios | [#257](https://github.com/llopez-s/ticourse/pull/257) | [46133be7](https://github.com/llopez-s/ticourse/commit/46133be7) | [49233023411](https://github.com/llopez-s/ticourse/actions/runs/49233023411) |
| Historial del examen común | [#258](https://github.com/llopez-s/ticourse/pull/258) | [3a634c5a](https://github.com/llopez-s/ticourse/commit/3a634c5a) | [49237800143](https://github.com/llopez-s/ticourse/actions/runs/49237800143) |
| Repaso tras el examen | [#259](https://github.com/llopez-s/ticourse/pull/259) | [336e9f90](https://github.com/llopez-s/ticourse/commit/336e9f90) | [49244703623](https://github.com/llopez-s/ticourse/actions/runs/49244703623) |
| Regreso a correcciones abiertas | [#260](https://github.com/llopez-s/ticourse/pull/260) | [36e794c6](https://github.com/llopez-s/ticourse/commit/36e794c6) | [49250943831](https://github.com/llopez-s/ticourse/actions/runs/49250943831) |
| Interpretación de indicios en Security+ | [#261](https://github.com/llopez-s/ticourse/pull/261) | [8cd2f31f](https://github.com/llopez-s/ticourse/commit/8cd2f31f) | [49253155649](https://github.com/llopez-s/ticourse/actions/runs/49253155649) |

## Qué aporta el complemento SY0-801

El 13 de diciembre se consultaron la [ficha V8](https://www.comptia.org/en-us/certifications/security/v8/), la [transición de V7](https://www.comptia.org/en-us/certifications/security/) y los [objetivos V8 v2.0](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/efe4d00ab0b7980a594b83edf67db802/CompTIA_Security__SY0-801_Exam_Objectives__2.0_.pdf). V8 figura en inglés desde el 17 de noviembre de 2026, con retirada estimada tres años después del lanzamiento. Para V7 se indican el 11 de junio de 2027 en inglés y el 13 de agosto de 2027 para traducciones. Confirmar con CompTIA antes de reservar. Se mantienen por separado evaluación y material histórico del 701.

Esta clasificación se limita al complemento. **Cubierto** indica desarrollo del conjunto enumerado y oportunidad de práctica. **Parcial** indica desarrollo de una parte. **Mencionado** indica orientación o términos aislados. **Ausente** indica que falta desarrollo propio. M identifica la lección, Q una pregunta del quiz numerada en el orden de autor antes de barajar y T/G los temas de tarjetas y glosario. Son ejemplos de correspondencia temática. No se asignan equivalencias oficiales.

| Objetivo | Estado | Evidencia y límite |
|---|---|---|
| 1.1 | Parcial | M1–2, principios y efectos sobre datos. Faltan categorías de control |
| 1.2 | Parcial | M7 Q1 y T/G, reversión frente a corrección de un cambio |
| 1.3 | Mencionado | M6 Q3 y T/G, cifrado de extremo a extremo |
| 2.1 | Mencionado | M1 Q4, traslado de conceptos |
| 2.2 | Ausente | Falta una comparación de actores |
| 2.3 | Parcial | M4 Q1 y T/G, comunicaciones y navegador |
| 2.4 | Parcial | M5 Q1–5 y T/G, errores de software |
| 2.5 | Parcial | M4 Q5 y T/G, interpretación de anomalías |
| 2.6 | Cubierto | M2, los 13 términos del mapa previo, Q1–8 y T/G sobre IA, sesgo y privacidad |
| 3.1 | Mencionado | M6, contexto de arquitectura sin comparación completa |
| 3.2 | Parcial | M6 Q1–2, T/G sobre dispositivos y aplicaciones |
| 3.3 | Parcial | M6 Q4–6, T/G sobre roles, conservación y tratamiento de datos |
| 3.4 | Parcial | M6 Q7–8, T/G sobre escalado, copias y recuperación |
| 4.1 | Parcial | M1 Q1 y M5, cambio de ubicación y ejemplos de controles |
| 4.2 | Mencionado | M6, glosario de inventario de dispositivos. Falta ciclo completo |
| 4.3 | Parcial | M7 Q2–4 y T/G, identificación y prioridad |
| 4.4 | Parcial | M3–4, señales y anomalías. Faltan comparaciones de herramientas |
| 4.5 | Parcial | M5 Q6–8 y T/G, cuentas y acceso |
| 4.6 | Parcial | M3 Q1–8 y T/G, automatización y evaluación de resultados |
| 4.7 | Parcial | M7 Q5–6 y T/G, decisiones y responsables de notificar |
| 4.8 | Parcial | M4 Q5, análisis de evidencias. Falta variedad de fuentes |
| 5.1 | Parcial | Antes ausente. Caso M7, distinguir procedimiento de plan y estándar |
| 5.2 | Parcial | Antes ausente. Caso M7, pérdida anual, responsable y revisión |
| 5.3 | Parcial | Antes ausente. Caso M7, contraste del informe con el acuerdo |
| 5.4 | Mencionado | M6 Q4 y T/G, roles de datos sin programa de cumplimiento |
| 5.5 | Parcial | M7 Q7 y T/G, marcos de referencia para evaluar |
| 5.6 | Parcial | M4 y M7 Q8 y T/G, práctica correctiva y medición |

Los objetivos 5.1–5.3 incorporan un ejercicio resuelto con enlaces a sp5m1, sp5m3, sp5m4 y sp5m5 del 701. Siguen sin tarjetas, preguntas calificadas ni glosario propios en el complemento. Las cifras del caso son ficticias. Para distinguir objetivo de servicio de acuerdo contractual se contrastó también [Google SRE](https://sre.google/sre-book/service-level-objectives/).

## Validación y límites

La base dio 718 pruebas aprobadas y una omitida en la repetición limpia. En la PR #262 hay 889 aprobadas y una omitida. Se usaron dos trabajadores y 60 s de límite local por prueba en las últimas comprobaciones por la variabilidad de la máquina. Se mantuvo la configuración de CI. Las compilaciones ejecutan TypeScript, Vite y limpieza del audio exclusivo de render. No se modificaron public ni video desde la base. Se cotejaron 275 archivos distribuidos de public/videos con dist/videos mediante SHA-256, 121.222.599 bytes. Esto comprueba la copia local publicada por la compilación, no la descarga individual desde la CDN.

Chromium con datos ficticios en 320, 360, 390, 768, 1024, 1366 y 1920 px. Los recorridos se repiten con `node scripts/check-NOMBRE.cjs` en la compilación local y añadiendo la URL de Pages con barra final en producción. Para zoom indicar `local` o la URL y definir FULL_CH con Chromium completo. Para el caso 801 activar CASE801=1. Se requiere Playwright externo y axe-core para los scripts de accesibilidad.

| Recorrido | Evidencia y alcance |
|---|---|
| reading, notebook, quiz | 21 combinaciones por recorrido. Recarga, teclado, recuperación, pruebas con datos anteriores y elección tras barajar |
| switch | 7 anchos, tres itinerarios, visita a una lección terminada, convalidación y mejor nota conservadas tras recarga |
| study | 42 combinaciones, incluye descarga interrumpida en 320 y vuelta al resultado |
| lessons | 28 lecciones de GCTI, 49 de Security+ y 33 de Redes. Carga, título, extensión de página a 320 px y errores de ejecución. No equivale a realizar todos los ejercicios |
| reading-access | 24 vistas, árbol accesible y axe sin infracciones detectadas en la muestra ordinaria. Al duplicar la letra no desborda el documento. Se permite desplazamiento local de tablas |
| zoom | 8 rutas al 200 % mediante chrome.tabs.setZoom con extensión y perfil temporales. Área efectiva horizontal de 683 × 384 |
| assessment y practice | Formularios A, B y C, tres tipos de pregunta en siete anchos, foco y comprobación con elementFromPoint. Tres laboratorios y un supuesto en siete anchos con ensayo de interacción. Axe en 320 y 1366 |

La cobertura se reparte entre pruebas de lógica, vistas y recorridos de integración. El almacenamiento lleno, corrupto, desactivado o incompatible y los intervalos se simulan en pruebas de lógica. No se cruzó cada condición con cada dispositivo. El lector de pantalla real y el teclado virtual siguen pendientes. No se han medido beneficios educativos ni validado todos los avisos de XP y logros mientras se navega.

## Estado y próxima intervención

| Objetivo | Estado al redactar | Próximo paso |
|---|---|---|
| 0. Base y auditoría | Completado y verificado en producción | Conservar 5820e774 para comparar |
| 1.1 Lectura | Completado y verificado en producción | Observar si se encuentra la opción de retomar |
| 1.2–1.3 Cuaderno y sesiones del quiz común | Completado y verificado en producción | Probar recuerdo diferido con alumnos |
| 1.4 Protección local | Completado y verificado en producción en los recorridos indicados | Sincronización de estos registros pendiente de decisión |
| 2.1 Security+ | Parcialmente completado | 66 correcciones pendientes |
| 2.2–2.4 Otros bancos y auditor automático | Parcialmente completado | Mínimos de 50 y 50 publicados. Ampliar objetivos explícitos y verificar alertas humanas |
| 3. Panel | Parcialmente completado | Probados cuatro perfiles. Pendiente comprobar la elección de actividad con alumnos |
| 4. Métricas | Parcialmente completado | Cambios de fórmula pendientes de decisión |
| 5. Accesibilidad | Parcialmente completado | Pendiente de validación con usuarios reales, voz, avisos en otras rutas y dispositivos táctiles |
| 6. Búsqueda | Parcialmente completado | Medir en equipo estable. Causa exacta de la diferencia histórica sin aislar |
| 7. SY0-801 | Caso publicado y verificado en Pages | Caso 5.1–5.3 y mapa de 27 objetivos. Complemento parcial |
| 8. Recorrido de los cursos | Parcialmente completado | Profundizar en abandono de formularios, exámenes interrumpidos y final de sección |
| 9. Audiovisual | Completado en repositorio y compilación | Mantener control de hashes |
| 1.4 y 4. Cambios de sincronización o fórmulas | Pendiente de decisión | Se mantiene la compatibilidad. Decidir si se desea cambiar el incentivo por un examen sin respuestas |
| 5.1 Prueba auditiva | Bloqueado | Hace falta un lector real con salida audible en un entorno de prueba aislado |
| 1–8. Aprendizaje | Pendiente de validación con usuarios reales | Medir si los alumnos retoman el punto correcto y pueden explicar su error varios días después |
| 10–13. Entrega | Publicación verificada hasta #261 | El mensaje de entrega recoge la última ejecución de Pages |

**Orden recomendado**. Primero comprobar lectura en voz alta y recuperación de respuestas tras interrupciones. Después revisar las correcciones genéricas de Security+ y los huecos por sección. A continuación repetir búsqueda con dispositivo controlado y contrastar el recuerdo a varios días. La ampliación de sincronización, cambios de fórmulas o un curso completo de V8 quedan fuera de esta intervención.


## Medición de cierre y capturas del caso

[Datos finales](lectura-local/mediciones-finales.jsonl) de 12 pares por ruta, primero ocho y luego cuatro por la variación observada. La última tabla de la auditoría desglosa las 120 ejecuciones. Medición en Redes y ENS, 390 × 844, CPU ralentizada al doble, latencia de 50 ms y descarga de 1.000.000 bytes/s.

- Búsqueda pasa de 459.587 a 461.341 bytes transferidos. La primera interacción pasa de 804 a 693,5 ms de mediana, con p75 de 831 a 779 ms. La segunda pasa de 132,5 a 128 ms. La mediana de la suma por ejecución de disponibilidad y primera interacción pasa de 3.240,5 a 2.875,5 ms, pero su p75 pasa de 3.356 a 3.374 ms. El índice de Redes sigue siendo la dependencia específica principal. No se puede garantizar una mejora en todos los dispositivos.
- Examen pasa de 273.520 a 284.781 bytes y de siete a ocho peticiones JS. La primera interacción pasa de 381 a 415,5 ms. Quiz, Flashcards y Glosario quedan en 441.495, 1.088.835 y 1.087.076 bytes decodificados, dentro de los límites de 500.000, 1.100.000 y 1.100.000.
- **Posible regresión del glosario**. Primera interacción de 611 a 1.188,5 ms, con rango intercuartílico final de 1.439 ms. La suma por ejecución hasta la primera interacción pasa de 3.851,5 a 4.251 ms de mediana. Se cargan index, main, GlossaryPage y studyAids en ambas versiones. El filtro ordena entradas y presenta la lista completa inicialmente. El script espera que aparezca DNS y dos cuadros de animación, pero DNS ya puede estar en la lista inicial. Se necesita comprobar el cambio de recuento y separar el renderizado inicial de la consulta antes de atribuir la diferencia al filtro.

[Caso móvil](lectura-local/case801-390.png) · [Caso de escritorio](lectura-local/case801-1366.png) · [Abrir lección opcional](https://llopez-s.github.io/ticourse/#/learn/sp7m7)

## Seguimiento de glosario y correcciones

Los [12 pares con verificación de resultados](lectura-local/mediciones-glosario.jsonl) sustituyen la comprobación de DNS por la de resultados filtrados y recuento en pantalla. Comparan e2a20b0d con #197. [Captura de tableta al 200 %](lectura-local/glossary-768.png).

**Interpretación del glosario**. Primera consulta mediana 388,5 → 321 ms y p75 548 → 457 ms. La mediana de disponibilidad inicial sube de 2.305 a 2.681 ms. Al sumar disponibilidad y primera interacción por ejecución, la mediana pasa de 2.798 a 2.975,5 ms y el p75 de 3.796 a 3.222 ms. La dispersión es alta. En búsqueda el conjunto pasa de 2.166,5 a 2.262 ms de mediana y de 2.694 a 2.717 ms en p75. No se acredita una reducción uniforme del tiempo total. El aumento del glosario es de 73 bytes transferidos y 241 decodificados (1.087.317 de un presupuesto de 1.100.000). El beneficio comprobado es que el alumno puede ampliar el glosario sin que se salga de pantalla. No se elimina contenido ni se cambian los criterios de coincidencia.

Se añadieron 33 correcciones por alternativa, 13 de criptografía y 20 de privacidad y gobierno. Las alertas de longitud de sp1m7q4 y sp1m7q6 quedan registradas en la auditoría. [Ejemplo en móvil](lectura-local/security-governance-390.png) y [escritorio](lectura-local/security-governance-1366.png).

### Undécima entrega · conservar abierta una solución de «Para hoy»

La [PR #198](https://github.com/llopez-s/ticourse/pull/198) superó [Actions](https://github.com/llopez-s/ticourse/actions/runs/49135035034) y los 17 recorridos en Pages.

En el cuaderno se reprodujo el retorno tras tres días. Desplegar la solución actualizaba la fecha del siguiente repaso y el filtro retiraba en ese momento la pregunta que el alumno estaba leyendo. La prueba fallaba con cero soluciones visibles. Ahora la pregunta permanece abierta hasta que el alumno la cierra. Mientras tanto queda fuera de las series de hoy. Al cerrar con teclado se recupera el foco del filtro. Continúa disponible en Por consolidar. Se conserva el aplazamiento mínimo de 24 horas.

La lista mantiene la cronología. Las series sitúan primero los repasos vencidos, dentro de cada grupo los fallos recurrentes y luego los intentos más antiguos. La recomendación del resumen enlaza el primer error o blanco. Si se acierta toda la serie, orienta a esperar al próximo repaso. Sin cambios en la fórmula de notas, XP, progreso ni sincronización.

736 pruebas y una omitida, TypeScript y compilación correctos, 275 recursos verificados. scripts/check-notebook.cjs reproduce el fallo y prueba apertura, cierre, foco y acierto inmediato en los tres cursos y siete anchos. Sprint con 40 blancos seguido de series de 3, 5 y 10. scripts/check-reading-access.cjs cubre 24 vistas, con las limitaciones anotadas en el lote de accesibilidad. [Captura móvil](lectura-local/due-390.png) y [escritorio](lectura-local/due-1366.png).

### Duodécima entrega · qué estudiar al volver

La [PR #199](https://github.com/llopez-s/ticourse/pull/199) superó [Actions](https://github.com/llopez-s/ticourse/actions/runs/49135576559) y los recorridos del cuaderno en producción, incluidos tres días simulados y sesiones de 3, 5 y 10 preguntas.

Se comprobó en Pages que un alumno nuevo de Redes veía «Flashcards pendientes hoy: 10» y la pantalla de tarjetas indicaba 0 por repasar y 10 nuevas. Con las 33 lecturas registradas, el panel mostraba «Todo el temario completado» junto a 40 % y sugería examen aun con una tarjeta vencida. El 40 % era correcto para ese perfil. El problema era la interpretación.

La insignia cuenta tarjetas para repasar. El panel y la etiqueta accesible separan las nuevas disponibles, calculadas con la cola existente y el límite compartido. Se muestra la última marca de la lección recomendada, incluso si se consultó después otro tema. La ayuda desplegable explica el cálculo, distingue la lectura de la convalidación y recuerda que la mejor nota puede ocultar un error reciente. Al cubrir las lecturas principales se propone primero repasar los errores que tocan hoy, después tarjetas vencidas y, si no hay ninguna de estas tareas, el examen de práctica. XP y logros siguen disponibles. En móvil se acorta la bienvenida de quien vuelve y se conserva la ciudad. No se estiman minutos de repaso sin evidencia.

scripts/check-plan.cjs prueba 84 combinaciones de cuatro perfiles, tres itinerarios y siete anchos. Los perfiles incluyen inicio sin datos, lecturas cubiertas sin repasos, una tarjeta vencida y más de 20 errores con tres vencidos. Se comprueba que el enlace abra el filtro de hoy con tres preguntas y que las tarjetas sean visibles y pulsables en la primera pantalla de 390 × 844 del último perfil. Al 200 % se comprobó también que la baliza no invada la línea de XP, un solapamiento detectado en la primera captura de 320 px. Pruebas complementarias de lectura, cuaderno, cambio de itinerario, accesibilidad y zoom. 736 pruebas y una omitida, TypeScript, build y 275 recursos verificados.

[Antes, lecturas cubiertas](lectura-local/plan-before.png) · [Perfil con errores en móvil](lectura-local/plan-390.png) · [Escritorio](lectura-local/plan-1366.png) · [Texto al 200 %](lectura-local/planText-320.png). Los perfiles de antes y después difieren en los errores guardados. Las capturas documentan la interfaz y no prueban cambios en el aprendizaje.

## Avisos de práctica y salida de tarjetas

La [PR #200](https://github.com/llopez-s/ticourse/pull/200) pasó [Actions](https://github.com/llopez-s/ticourse/actions/runs/49136946100). En Pages se repitieron los 84 casos del panel, el cambio de itinerario, la lectura, el cuaderno, las vistas con axe y el zoom nativo.

En una sesión iniciada con 199 XP, subir de nivel tapaba «Mostrar respuesta» a 640 × 360 y también «Salir de la sesión» a 360 × 420. El botón de salida medía 16 px de alto. Al terminar la lección, los avisos tapaban enlaces y atribuían al último control todos los XP acumulados en varias actividades. En estas pantallas las recompensas pasan al final del contenido. Una suma de tipos diferentes lleva la etiqueta «Actividad de estudio». Se conservan cantidades y fórmulas. En pantallas bajas el aviso puede quedar fuera de la vista. Se declara como región de actualización cortés, pendiente de escucha real.

[Tarjetas antes](lectura-local/toast-before-640.png) · [Tarjetas después](lectura-local/cards-notice-640.png) · [Salida en móvil](lectura-local/cards-notice-360.png) · [Lección antes](lectura-local/lesson-before-640.png) · [Lección después](lectura-local/lesson-notice-640.png). Las capturas posteriores desplazan la página hasta mostrar la recompensa.

## Datos, continuidad y ciclo de vida de activos

La PR #201 superó la verificación en Pages de las recompensas en 24 perfiles, los tres tipos de preguntas de los formularios A, B y C en siete anchos y la revisión del Sprint con ocho omisiones. También se repitieron los recorridos de prácticas, quiz y 24 vistas con axe.

En Security+ se revisaron las 24 correcciones generales y las 96 explicaciones por alternativa de sp1m6q7, sp3m6, sp3m7 y sp4m3. El total revisado de Security+ pasa de 93 a 117. En el caso de la diferencia de inventario se distingue la resta de los recuentos de la cantidad de dispositivos sin correspondencia. El ejemplo de reutilización aclara que la destrucción es también un método de sanitización. El de recuperación separa el informe de copia de la prueba de restauración. Se mantienen los enunciados, las opciones, los identificadores, las claves y los objetivos. Las fuentes y comprobaciones se detallan en la auditoría.

[Inventario en móvil](lectura-local/inventory-320.png) · [Recuperación en móvil](lectura-local/continuity-390.png) · [Protección de datos en escritorio](lectura-local/data-1366.png).

## Interrumpir un examen común

En la PR #202 se verificaron los 18 recorridos de los cuatro quizzes actualizados también en Pages. El cambio siguiente afecta a los simulacros comunes de GCTI y Redes y ENS. Antes de empezar, ambos botones describen el efecto de interrumpir el intento. Cuando existe una respuesta seleccionada, confirmada o en blanco, el navegador puede pedir confirmación antes de recargar o cerrar. Cancelar permite seguir con el mismo intento. El reloj sigue en marcha.

[Redes en móvil](lectura-local/exit-opo-320.png) · [GCTI en escritorio](lectura-local/exit-gcti-1366.png)

No hay borrador recuperable. Los cambios de itinerario y los enlaces del panel de navegación que salen de un examen común con respuestas piden confirmación. Cancelar mantiene la pregunta y el plazo originales. Desde la PR #258 también se pide confirmación al retroceder o avanzar dentro de la aplicación cuando se conoce la posición en el historial. En Chromium se ha ensayado además la edición del fragmento de la dirección. Una entrada sin índice en navegadores antiguos puede dejar el intento sin aviso. El registro de actividad de respuestas confirmadas se conserva. La nota y los errores se registran al finalizar, también por tiempo agotado. Las evaluaciones independientes de Security+ mantienen su propio guardado. [Limitaciones de beforeunload en móviles](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeunload_event).

[Tras cancelar en móvil](lectura-local/stay-opo-390.png) · [Tras cancelar en escritorio](lectura-local/stay-gcti-1366.png)

## Comparativa de cierre de la PR #203

Medición controlada local de 5820e774 frente a 996bf051. 24 pares en búsqueda y glosario por la dispersión de la primera serie y 12 en cada una de las otras tres rutas. Orden alterno por pareja en directorios separados, con un perfil ficticio de Redes por ejecución. Se usó scripts/measure-study.cjs con ROUNDS=12 y el criterio de filtrado corregido, primero con las cinco rutas y después con ROUTES=glossary,search. Pantalla de 390 × 844, CPU ralentizada al doble, latencia simulada de 50 ms y 1 MB/s. Las otras pruebas y compilaciones de TICourse habían terminado. El equipo compartido puede introducir variación. Los tiempos se indican en ms como **mediana / p75 / mínimo–máximo / rango intercuartílico**. La suma hasta la primera respuesta se calcula por ejecución. Las tareas largas suman las duraciones observadas durante todo el recorrido.

[Datos de las 168 ejecuciones](lectura-local/mediciones-996bf051.jsonl) · [Script de medición](https://github.com/llopez-s/ticourse/blob/996bf051/scripts/measure-study.cjs)

| Ruta y versión | JS transferido B | JS decodificado B | Peticiones JS | Disponible | Primera acción | Segunda acción | Hasta primera respuesta | Tareas largas ms |
|---|---:|---:|---:|---|---|---|---|---|
| exam base | 273520 | 874774 | 7 | 1344.5 / 1374 / 933–1474 / 288 | 123.5 / 142 / 101–198 / 23 | 66 / 67 / 64–83 / 1 | 1455 / 1519 / 1092–1604 / 235 | 119 / 126 / 57–252 / 50 |
| exam actual | 286207 | 912751 | 8 | 1325.5 / 1410 / 1106–1876 / 179 | 120 / 125 / 104–185 / 21 | 66 / 81 / 64–82 / 16 | 1429.5 / 1550 / 1291–2001 / 198 | 103.5 / 163 / 0–289 / 106 |
| quiz/op1m1 base | 139662 | 433245 | 7 | 1022.5 / 1165 / 868–1384 / 268 | 79 / 103 / 65–133 / 34 | 65 / 67 / 64–97 / 2 | 1115 / 1234 / 944–1449 / 260 | 65 / 118 / 0–147 / 60 |
| quiz/op1m1 actual | 144033 | 444899 | 8 | 1202.5 / 1222 / 994–1394 / 159 | 77 / 85 / 52–104 / 24 | 66.5 / 99 / 65–99 / 34 | 1276.5 / 1289 / 1098–1479 / 143 | 116.5 / 129 / 0–196 / 68 |
| search base | 459587 | 1558868 | 5 | 1291.5 / 1386 / 1175–1504 / 156 | 170 / 184 / 138–286 / 34 | 98 / 113 / 62–132 / 31 | 1451.5 / 1565 / 1327–1672 / 142 | 124 / 175 / 0–297 / 119 |
| search actual | 462493 | 1566827 | 5 | 1314.5 / 1351 / 1138–1507 / 70 | 142 / 161 / 118–253 / 25 | 99 / 115 / 66–145 / 33 | 1465.5 / 1528 / 1280–1641 / 99 | 165 / 221 / 55–289 / 105 |
| cards base | 369782 | 1084420 | 4 | 1227 / 1307 / 1048–1341 / 236 | 90 / 118 / 71–161 / 34 | 83 / 83 / 81–100 / 1 | 1311.5 / 1393 / 1159–1435 / 161 | 115.5 / 132 / 0–248 / 73 |
| cards actual | 372525 | 1092007 | 4 | 1292.5 / 1304 / 1007–1408 / 150 | 97.5 / 111 / 71–139 / 25 | 83 / 98 / 81–116 / 16 | 1377 / 1406 / 1119–1547 / 141 | 147 / 208 / 0–280 / 156 |
| glossary base | 369205 | 1082661 | 4 | 1490.5 / 1521 / 1073–2107 / 163 | 116.5 / 134 / 83–377 / 42 | 65 / 66 / 32–86 / 17 | 1579 / 1656 / 1186–2235 / 129 | 63.5 / 137 / 0–289 / 84 |
| glossary actual | 371976 | 1090314 | 4 | 1493.5 / 1526 / 1213–1734 / 97 | 96.5 / 119 / 70–544 / 34 | 65 / 65 / 32–97 / 16 | 1593 / 1655 / 1460–2183 / 95 | 109 / 137 / 0–462 / 80 |

Dependencias observadas en la compilación actual

- exam usa ‘index’, ‘main’, ‘ExamPage’, ‘QuizEngine’, ‘md’, ‘video-inventory’, ‘_virtual_course-exam-loaders’, ‘_virtual_course-exam-opo’.
- quiz/op1m1 usa ‘index’, ‘main’, ‘QuizPage’, ‘_virtual_course-quiz-loaders’, ‘QuizEngine’, ‘md’, ‘video-inventory’, ‘quiz-op1m1’.
- search usa ‘index’, ‘main’, ‘SearchPage’, ‘lessonText’, ‘_virtual_course-search-opo’.
- cards usa ‘index’, ‘main’, ‘CardsPage’, ‘studyAids’.
- glossary usa ‘index’, ‘main’, ‘GlossaryPage’, ‘studyAids’.

La primera consulta de búsqueda tuvo una mediana de 170 ms en la base y 142 ms en la versión publicada. Fue más rápida en 16 de 24 pares. La mediana de las diferencias dentro de cada pareja fue de −13 ms. Desde apertura hasta primera respuesta, la mediana por versión subió de 1.451,5 a 1.465,5 ms y el p75 bajó de 1.565 a 1.528 ms. Se acumularon más milisegundos de tareas largas. No hay evidencia de una mejora uniforme. Tampoco se reproduce de forma aislada la diferencia histórica de 370 ms.

El glosario pasó de 116,5 a 96,5 ms en la primera consulta, con un máximo de 544 ms y solo 13 de 24 pares más rápidos. El quiz conserva el presupuesto de bytes, aunque la disponibilidad fue más lenta en nueve de doce pares. Revisar la dependencia adicional del quiz y medir su coste antes de modificar el reparto de módulos. No se deben comparar directamente las latencias con las de otras sesiones de la máquina.

## Interpretar la confianza

La PR #204 se verificó en Pages, incluidos 21 recorridos de interrupción o aislamiento de itinerario, cambio de itinerario con progreso antiguo, cuaderno, quiz, Sprint, zoom y vistas con axe.

Antes, el perfil ficticio de Redes presentaba un acierto como «100% de 1». El texto equiparaba el 85–95 % con la banda de «almost certain» de la [ICD 203, página 5 del PDF](https://archive.dni.gov/files/documents/ICD/ICD-203.pdf#page=5). El laboratorio, la tarjeta fc505 y el glosario de GCTI ya indicaban 95–99 %. La escala expresa la probabilidad de un suceso. La confianza en el fundamento del análisis se evalúa aparte.

El perfil identifica ahora los aciertos y el número de respuestas por nivel. Las metas internas siguen siendo el 70 % y el 85 %. Se explica que las cifras agrupan todos los itinerarios y que el nivel intermedio incluye la selección inicial cuando no se cambia. Se mantienen los XP base y las reglas del simulacro. Los consejos orientan a revisar por qué se descartaron alternativas y qué pista pudo inducir a error.

[Perfil anterior](lectura-local/calibration-before.png) · [Perfil en móvil](lectura-local/calibration-390.png) · [Perfil en escritorio](lectura-local/calibration-1366.png) · [Controles en 320 px](lectura-local/confidence-320.png). Los perfiles de comparación parten de los mismos recuentos ficticios.

## GCTI · Evidencia e interpretación

La PR #205 pasó en Pages los 21 perfiles con historial, el quiz, el cuaderno, los casos de interrupción, la revisión del Sprint, axe y la ampliación nativa.

La sección 2 de GCTI pasa de 0 a 12 preguntas con explicación por alternativa sobre 50. El total del itinerario pasa de 81 a 93 de 251. Se explica por qué la fecha de publicación de un informe puede diferir de la del hecho y por qué observar una coincidencia entre casos no basta para atribuirlos a la misma persona. La agrupación se presenta como una conclusión revisable. Fuente primaria de las distinciones conceptuales, [Caltagirone, Pendergast y Betz, apartados 4, 5, 8 y 9](https://www.activeresponse.org/wp-content/uploads/2013/07/diamond.pdf).

[Comparación en móvil](lectura-local/s2m3-review-390.png) · [Comparación en escritorio](lectura-local/s2m4-review-1366.png).

## Identidad y gestión de permisos

La PR #206 superó en Pages los 14 recorridos de la sección 2 de GCTI, las 21 combinaciones compartidas y la revisión del Sprint. El siguiente lote añade explicaciones a las ocho preguntas de op5m5 y sustituye las correcciones genéricas de sp4m8q1–8. Redes y ENS pasa a 89/264, con 11/40 en identidad. En Security+ se han revisado 125 de las 306 preguntas que tenían el texto genérico. Quedan 181.

En Redes se explica el cálculo de intervalos con el cociente, el resto y el instante que inicia el siguiente intervalo. En Security+ se distingue la revisión de permisos existentes de su asignación. Se reconoce que sustituir las notificaciones por SMS también eliminaría las solicitudes de aprobación en sp4m8q5 y se razona por qué la alternativa marcada ofrece una protección adicional. Es un caso para revisar si se reformulan enunciados en el futuro.

[Redes en móvil](lectura-local/op5m5-review-390.png) · [Security+ en escritorio](lectura-local/sp4m8-review-1366.png).

## Elegir un vídeo desde la corrección

La PR #207 superó en producción los 14 recorridos de identidad y permisos en siete anchos. Se han revisado 125 de las 306 preguntas de Security+ con texto genérico. Quedan 181. Redes y ENS tiene explicaciones por alternativa en 89/264 preguntas y GCTI en 93/251.

En la [captura anterior](lectura-local/sp4m8-review-1366.png) los dos enlaces de vídeo de la lección de identidad tienen la misma etiqueta. Ahora cada enlace muestra el título del caso. Se puede distinguir el caso de acceso del de sesión abierta sin perder el contexto de la pregunta. La navegación a la lección y los enlaces a los vídeos conservan sus destinos.

[Vista móvil](lectura-local/video-links-390.png) · [Escritorio](lectura-local/video-links-1366.png).

## Redes y ENS · SD-WAN y redes de operador

La PR #208 completó en Pages los 14 recorridos específicos y los 21 compartidos con siete anchos. En el siguiente lote la sección 2 de Redes pasa de 6 a 20 preguntas con correcciones por alternativa, sobre un total de 40. Las dos lecciones revisadas alcanzan 16/16 y el itinerario 103/264. Se han añadido 56 explicaciones, conservando las claves. Una compara el cálculo de la pérdida con la decisión de cambiar el tráfico de camino. Otra separa el aprendizaje de direcciones dentro de la sede de su distribución entre sedes.

[SD-WAN en móvil](lectura-local/op2m4-review-390.png) · [Redes de operador en escritorio](lectura-local/op2m5-review-1366.png).

## Control de referencias y preguntas ausentes

La PR #209 superó los 14 recorridos en Pages para SD-WAN y redes de operador. Las dos lecciones tienen explicaciones por alternativa en 16 de 16 preguntas. La suite local pasó con 738 pruebas y una omitida. Se conservaron los 275 recursos audiovisuales y el contenido de preguntas, claves y opciones. La cobertura de Redes y ENS es de 103/264, la de GCTI de 93/251 y quedan 181 correcciones genéricas de Security+.

En la siguiente revisión el auditor pasa a comparar la compilación con el catálogo de la misma versión. Ahora detecta incluso la ausencia de un quiz completo y los códigos ajenos al programa. Una copia de prueba con un quiz eliminado y seis objetivos alterados pasaba la validación anterior. El nuevo auditor la rechaza y acepta la compilación original.

Las 180 preguntas sin código individual de GCTI se distribuyen entre las secciones 2, 3, 4 y 5 con 50, 46, 42 y 42 preguntas, respectivamente. Las 264 de Redes y las 56 del complemento SY0-801 tienen objetivos de lección que requieren comprobar la relación con cada pregunta. La ausencia de un código individual no demuestra que falte un propósito pedagógico. No se asignaron por aproximación códigos de otro programa.

## GCTI · Agrupación y atribución

La PR #210 superó 21 recorridos en Pages y la validación del auditor con el catálogo real y con una copia que contenía errores conocidos. El lote siguiente añade 60 explicaciones por alternativa a 15 preguntas y revisa sus 15 correcciones generales. La sección 4 de GCTI pasa de 21/42 a 36/42 y el itinerario de 93/251 a 108/251.

El alumno puede comparar dos agrupaciones de casos y comprobar si una contiene a la otra o si solo comparten parte de sus casos. En atribución se separa la confianza en el vínculo de la confianza en cada hecho. La corrección de STIX aclara que, aunque el ejemplo incluye la confianza de la relación, el campo es opcional.

[Agrupaciones en móvil](lectura-local/s4m4-review-390.png) · [STIX en escritorio](lectura-local/s4m5-review-1366.png).

## Reintentos del quiz y orden de las opciones

La PR #211 completó los 14 recorridos de atribución en Pages. Al probar dos intentos seguidos en esa versión, 25 de 25 preguntas conservaron las mismas posiciones de respuesta. En cambio, al abrir «Comparar todas las opciones», las 46 comparaciones con explicación individual volvían al orden del banco y ninguna coincidía en orden con la pregunta presentada. Cada texto seguía asociado a la alternativa correcta.

El quiz común ahora vuelve a barajar las alternativas al reintentar. Una combinación particular puede repetirse por azar. En la corrección se mantiene el orden que el alumno acaba de ver. Se siguen usando los índices originales para guardar el error y puntuar. Las fórmulas, los enunciados, los identificadores, las respuestas aceptadas y los datos históricos se mantienen. El cambio reduce la posibilidad de usar la posición como atajo sistemático. Falta medir con personas si mejora el recuerdo.

En la muestra local cambiaron de orden 25 de 25 preguntas y se mantuvo el orden en las 46 comparaciones. [Pregunta de Redes](lectura-local/order-op2m4.png) · [Comparación del mismo intento](lectura-local/order-review-op2m4.png).

## Security+ · Nube y automatización

La PR #212 superó la prueba de reintentos en Pages con cambios de orden en 25/25 preguntas y correspondencia en las 46 comparaciones. Se verificaron 21 recorridos del quiz y 21 del cuaderno, un Sprint con 40 omisiones y sesiones de 3, 5 y 10. En la primera ejecución del quiz se agotaron 15 segundos esperando el control de respuesta de Redes a 320 px. Pasó la matriz al repetirla con ese mismo límite. Otras tres repeticiones por itinerario a 320 px tampoco reprodujeron el fallo ni registraron errores de página o peticiones fallidas. La causa inicial queda sin determinar.

La siguiente revisión sustituye 13 correcciones genéricas de Security+ y añade 52 explicaciones por alternativa. Los dos quizzes cubiertos suman 14 preguntas y una de ellas ya tenía correcciones específicas. Quedan 168 de las 306 preguntas señaladas inicialmente, con 30 pendientes en arquitectura y 63 en operaciones.

En el caso de las plantillas, el alumno puede distinguir un servidor que concuerda con una definición errónea de otro que se ha desviado de una definición correcta. En el caso de la automatización se distingue entre observar una desviación y cambiar el resultado.

[Nube en móvil](lectura-local/sp3m1-review-390.png) · [Automatización en escritorio](lectura-local/sp4m9-review-1366.png).

## Protección tras reiniciar un perfil

La PR #213 superó 14 recorridos en Pages y 744 pruebas locales con una omitida. Se conservaron las preguntas, opciones, claves y objetivos de los 879 ítems y los 275 recursos audiovisuales. Se han revisado 138 de las 306 preguntas que tenían correcciones genéricas de Security+. Quedan 168.

En la revisión siguiente se comprobó una situación que puede producirse si una pestaña sigue abierta durante un reinicio de perfil. El navegador puede haber guardado datos nuevos antes de que la pestaña antigua reciba el aviso. Una escritura tardía de esa pestaña sustituía los marcadores y el cuaderno posteriores al reinicio.

Ahora se rechaza la escritura si el aviso guardado o los datos locales indican un reinicio más reciente. Al volver a estudiar desde el perfil actual se pueden crear marcadores y errores nuevos. La protección se limita a estas dos funciones locales. Las operaciones de almacenamiento del navegador no son transacciones entre pestañas. No se resuelven ediciones simultáneas del mismo perfil ni se sincronizan estas funciones entre dispositivos.

## Security+ · Respuesta a incidentes y evidencia

La PR #214 superó en producción los tres casos de escritura tardía tras el reinicio del perfil. Permanecieron intactos seis registros locales de seis, frente a cero de seis en la simulación anterior. Se completaron 21 recorridos de lectura, 21 de cuaderno y el Sprint de 40 omisiones con sesiones de 3, 5 y 10. En local pasaron 746 pruebas, con una omitida. No se modificaron las fórmulas ni la sincronización remota.

El siguiente lote elimina las correcciones genéricas de las 16 preguntas de sp4m10 y sp4m11. La revisión de Security+ alcanza 154/306 preguntas y quedan 152. La sección de operaciones pasa de 63 a 47 pendientes. La corrección de custodia explica qué acredita una comparación de huellas digitales y qué preguntas deja abiertas. La de recuperación diferencia la integridad de una copia de su adecuación al momento del incidente.

[Mejoras tras un incidente en móvil](lectura-local/sp4m10-review-390.png) · [Custodia en escritorio](lectura-local/sp4m11-review-1366.png).

## Búsqueda · Volver al resultado consultado

La PR #215 superó 14 recorridos en Pages y 747 pruebas locales con una omitida. Se conservaron los 275 recursos audiovisuales. La primera [ejecución de Pages](https://github.com/llopez-s/ticourse/actions/runs/49159450499) y su reintento fallaron en la publicación. Se regeneró el paquete sobre el mismo commit. Tras un primer fallo el reintento posterior de ese flujo terminó correctamente. Se verificaron 154 de las 306 preguntas de Security+ que tenían texto genérico. Quedan 152.

Al volver de una lección en los tres itinerarios, la búsqueda conservaba la consulta y perdía el filtro. El foco pasaba al cuerpo de la página. Ahora el filtro forma parte de la dirección de búsqueda y el navegador vuelve al último enlace abierto desde esa entrada del historial. El enlace se centra al regresar sin desplazar a quien ya está escribiendo. La referencia al resultado solo se mantiene en memoria. Al recargar se recuperan consulta y filtro. Al borrar la consulta vuelve «Todo». Los filtros y el botón de borrado tienen una altura mínima de 44 px.

[Regreso en móvil](lectura-local/back-search-390.png) · [Regreso en escritorio](lectura-local/back-search-1366.png) · [144 mediciones locales](lectura-local/mediciones-orden-busqueda.jsonl).

### Rendimiento al conservar el filtro

Compilaciones separadas de 1b1ea436 y la revisión de búsqueda. Chromium a 390 × 844, Redes y ENS, CPU ×2, latencia de 50 ms, descarga de 1 MB/s, caché desactivada. Cada fila de tiempos indica mediana / percentil 75 / mínimo–máximo / rango intercuartílico en ms. La última columna suma la duración de tareas largas por carga antes de calcular los estadísticos. La columna JS cuenta peticiones de JavaScript. Los módulos por carga y la duración de cada tarea se incluyen en el archivo de mediciones.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| search | Base | 24 | 462844 | 1567650 | 5 | 2889/4296/1651–5806/2303 | 1031.5/1668/263–1913/1280 | 436/842/127–1148/642 | 1506/2471/376–3448/1996 |
| search | Nueva | 24 | 463129 | 1568282 | 5 | 2951.5/4106/1550–5286/2265 | 923.5/1719/324–2673/1293 | 470.5/843/131–1189/640 | 1413/2448/383–3401/1907 |
| exam | Base | 12 | 291762 | 929251 | 8 | 4056.5/4438/2749–5520/1290 | 669/784/369–1134/243 | 185.5/211/98–365/66 | 1420.5/1715/732–2131/540 |
| exam | Nueva | 12 | 291766 | 929260 | 8 | 3617.5/4103/2476–5660/1183 | 674/780/345–1145/419 | 179/211/110–497/82 | 1287.5/1552/830–2013/599 |
| quiz/op1m1 | Base | 12 | 144655 | 446385 | 8 | 3586/4348/2150–5824/1838 | 204/221/114–424/35 | 200/226/112–492/79 | 842.5/1105/379–1962/636 |
| quiz/op1m1 | Nueva | 12 | 144655 | 446394 | 8 | 3546/4193/2310–5808/1367 | 197.5/225/130–507/60 | 207.5/211/144–544/49 | 806.5/1063/470–1617/512 |
| cards | Base | 12 | 372877 | 1092830 | 4 | 3675.5/4302/2158–5573/1350 | 393/440/292–684/104 | 327/377/214–662/116 | 1115.5/1389/579–1909/461 |
| cards | Nueva | 12 | 372874 | 1092839 | 4 | 3786.5/4090/2110–5425/1049 | 387.5/422/259–1037/136 | 320/362/196–728/132 | 1288.5/1394/697–1768/565 |
| glossary | Base | 12 | 372325 | 1091137 | 4 | 7185.5/8654/4025–10211/3022 | 746/818/295–1973/203 | 377/403/146–443/107 | 1424/1782/682–1833/579 |
| glossary | Nueva | 12 | 372323 | 1091146 | 4 | 8567/8806/4689–9979/2533 | 781.5/804/447–1130/146 | 368/441/203–549/207 | 1418/1637/978–2650/551 |

La primera consulta de la base pasó de 410 ms de mediana en las primeras 12 parejas a 1.697,5 ms en las últimas 12. La nueva pasó de 430 a 1.719,5 ms. Por esa dispersión se informa también de la mediana de las diferencias dentro de cada pareja. La primera consulta tardó 16 ms más y la segunda 9 ms menos. El tiempo acumulado hasta el primer resultado bajó 91 ms por pareja. No se puede afirmar una mejora uniforme. Se transfieren 285 bytes más y se decodifican 632 bytes más en búsqueda sin nuevas peticiones. El índice y los destinos de los resultados se conservan.

En Glosario el tiempo hasta el primer resultado aumentó en 9 de 12 parejas, con una diferencia mediana de 574 ms. El código de la página y sus datos coinciden al normalizar las referencias a archivos con hash. Los módulos comunes compilados sí tienen diferencias. Hay que repetir la comprobación en un equipo de carga estable antes de atribuir ese aumento al cambio. Quiz, Flashcards y Glosario permanecen por debajo de sus presupuestos.

## Redes y ENS · Reparto de conexiones y disponibilidad

La PR #216 completó los 42 recorridos de búsqueda y examen en Pages. Al volver desde un resultado se conservaron el filtro y el foco en el enlace de origen. El lote de Redes que sigue cubre las 14 preguntas que faltaban en op4m2 y op4m4. La sección 4 pasa de 9 a 23 preguntas con explicaciones por alternativa sobre 40. El total del itinerario pasa de 103 a 117 sobre 264.

Las correcciones muestran cómo dos servidores con diez conexiones iniciales pueden terminar con cargas muy distintas y cómo se estima el tiempo de recuperación según el tipo de destino. Las cifras de estos ejemplos ilustran el cálculo y no representan mediciones de un servicio real.

[Sesiones largas en móvil](lectura-local/op4m2-review-390.png) · [Recuperación en escritorio](lectura-local/op4m4-review-1366.png).

En la primera captura de móvil, el comparador mostraba signos de formato alrededor de los términos técnicos. Se corrigió en el componente común y se añadió una comprobación del código en línea. Las capturas enlazadas corresponden a la segunda ejecución.

## Retomar una serie del cuaderno

La PR #217 superó 14 recorridos específicos y 21 compartidos en producción. La siguiente revisión encontró que, al recargar desde una corrección del cuaderno, los tres itinerarios conservaban la respuesta en el historial pero perdían la serie.

La nueva función guarda los identificadores, las firmas de contenido, la generación del perfil y los índices originales de las respuestas confirmadas. Nunca vuelve a puntuar lo ya contestado. Si falta una pregunta o se modifica una opción, se informa al alumno y se evita reconstruir una corrección dudosa. No se guardan borradores de exámenes. Una interrupción entre la escritura del historial y la de la serie podría dejar la serie un paso atrás. Las escrituras entre pestañas no son atómicas.

[Retomar desde móvil](lectura-local/resume-review-390.png) · [Retomar desde escritorio](lectura-local/resume-review-1366.png).

## Recuperación de una serie desde el panel

La PR #218 superó en producción 21 recorridos de reanudación, 21 del cuaderno, tres regresos inmediatos y un Sprint de 40 omisiones con sesiones de 3, 5 y 10. En la revisión posterior se observó que, con una serie guardada de cinco preguntas y dos respuestas, el panel aún proponía hasta tres preguntas nuevas.

El panel indica la siguiente pregunta de la serie y permite abrirla con una sola acción. Si quedan lecturas, la sugerencia de lección conserva su lugar. Si ya están cubiertas, la serie interrumpida ocupa el primer lugar. Un repaso terminado ofrece consultar el resumen sin desplazar la próxima actividad. La disponibilidad definitiva se comprueba al abrir el cuaderno con el banco actualizado.

[Panel móvil](lectura-local/plan-resume-390.png) · [Panel de escritorio](lectura-local/plan-resume-1366.png).

## Security+ · Aislamiento y funciones de red

La PR #219 completó 63 recorridos de panel y reanudación en Pages. El siguiente lote revisa 15 preguntas y 60 alternativas de sp3m2 y sp3m4. En Arquitectura quedan 15 correcciones genéricas de 53. En total se han revisado 169 de las 306 pendientes al inicio y quedan 137.

La corrección de virtualización contrasta la firma de la imagen con la separación de entornos al ejecutarla. La de supervisión distingue los efectos sobre el servicio de los efectos sobre la visibilidad de los datos. El ejemplo de un entorno aislado presenta una hipótesis de investigación e indica qué información falta para establecer la causa.

[Aislamiento en móvil](lectura-local/sp3m2-review-390.png) · [Supervisión en escritorio](lectura-local/sp3m4-review-1366.png).

## GCTI · Compartir información y evaluar fuentes

La PR #220 completó en producción los 14 recorridos de Arquitectura de Security+. El siguiente lote añade 72 explicaciones por alternativa y revisa 18 correcciones generales de GCTI. La sección de difusión pasa de 22 a 40 preguntas cubiertas sobre 42. El itinerario pasa de 108 a 126 sobre 251.

Al explicar una difusión restringida, el cuaderno recuerda que eliminar detalles del documento requiere comprobar si la fuente autoriza el nuevo público. Las correcciones históricas distinguen entre observación, hipótesis, acusación y hecho probado. En s5m4q9 se ha corregido la expresión «judicially-vetted evidence» en la propia respuesta. La posición correcta sigue siendo la misma. Los errores y las series guardadas con la redacción anterior siguen siendo válidos.

[Permisos en móvil](lectura-local/s5m3-review-390.png) · [Valor de las acusaciones en escritorio](lectura-local/s5m4-review-1366.png).

## Llegar a un apartado desde la búsqueda

La PR #221 completó en producción 14 recorridos específicos de GCTI, 21 de cuaderno, 21 de reanudación, un Sprint con sesiones de 3, 5 y 10 y una serie guardada con la redacción previa de s5m4q9. Al consultar un bloque largo en los tres itinerarios, la siguiente revisión observó que se conservaba la marca de lectura pero el teclado no llegaba al contenido destacado.

Ahora el foco se sitúa en el bloque y el desplazamiento deja espacio para la cabecera cuando está fija. Una consulta directa sin desplazamiento manual conserva la marca anterior. Si el alumno sigue leyendo y se desplaza, se vuelve a guardar su avance. Se verificaron la vuelta a la búsqueda y la prioridad de los enlaces a bloques y vídeos sobre la reanudación.

[Inicio del bloque en móvil](lectura-local/block-link-390.png) · [Inicio del bloque en escritorio](lectura-local/block-link-1366.png).

## Redes y ENS · Directorio e identidad federada

La PR #222 superó en producción 21 recorridos de lectura, 42 de búsqueda y examen, 24 vistas con axe y 11 rutas con zoom nativo al 200 %. La siguiente revisión incorpora 60 explicaciones por alternativa y revisa 15 correcciones generales. Identidad pasa de 11 a 26 preguntas cubiertas sobre 40 y el itinerario de 117 a 132 sobre 264.

Las comparaciones explican qué cambia al pasar de un dominio a un bosque, cómo se resuelven dos directivas en conflicto y qué diferencia hay entre el intervalo de sincronización y el tiempo que tarda un cambio concreto. Para interpretar las normas se distinguen recomendaciones, límites y valores predeterminados.

[Ejemplo de bosque en móvil](lectura-local/op5m2-review-390.png) · [Disponibilidad de agentes en escritorio](lectura-local/op5m4-review-1366.png).

Se precisó el texto de dos respuestas correctas, la recomendación de Microsoft para PTA y la restricción del perfil web SAML. Se conservan las claves. El cuaderno reconoce las dos versiones anteriores y mantiene las respuestas guardadas. Se añadió una prueba de recuperación que incluye también el caso de GCTI revisado en la PR #221.

## Descarga del simulacro común

La PR #223 superó en producción 14 recorridos específicos, 21 de cuaderno, 21 de reanudación, un Sprint con sesiones de 3, 5 y 10 y tres series guardadas con redacciones anteriores. La siguiente revisión detectó que un alumno que solo iba a hacer un examen descargaba también preguntas que nunca podían aparecer. Se excluyeron del paquete del examen 264 preguntas de lecciones en Redes y 71 en GCTI. Siguen disponibles en sus respectivos cuestionarios y en el cuaderno. Los 400 sorteos comparados con b9df2fc7 coinciden en contenido y orden.

### Medición local

Se compararon b9df2fc7 en tic-before224 y la nueva compilación en dist. Se realizaron dos tandas de 12 pares por ruta, alternando el orden en cada ronda. La segunda tanda amplió la muestra por la dispersión de la primera. Se usaron perfiles temporales de Chromium a 390 × 844, CPU ×2, 50 ms de latencia, descarga a 1 MB/s, caché desactivada y sin otras compilaciones ni pruebas intensivas del proyecto. El equipo es compartido. Se midió hasta poder usar el control, la primera acción y la siguiente. En el examen son abrir el Sprint y seleccionar una respuesta. En búsqueda y glosario son las consultas DNS y TCP.

Cada celda de tiempo muestra mediana, p75, mínimo–máximo y rango intercuartílico en ms. La última columna suma la duración de tareas largas en cada carga. JS cuenta peticiones. El [registro por carga](lectura-local/mediciones-examen.jsonl) incluye cada módulo y cada tarea. Los exámenes cargan ExamPage, QuizEngine y el banco de su itinerario. El quiz usa QuizPage, QuizEngine y el banco op1m1. SearchPage incluye lessonText y el índice de Redes. CardsPage y GlossaryPage dependen de studyAids.

```powershell
$env:ROUNDS='24'
$env:ROUTES='exam,exam-gcti,quiz/op1m1,search,cards,glossary'
node scripts/measure-study.cjs tic-before224 dist
node scripts/summarize-study.mjs docs/lectura-local/mediciones-examen.jsonl
```

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam | Base | 24 | 297436 | 946695 | 8 | 2030/2250/1281–2474/651 | 291/351/104–419/123 | 98/116/65–149/35 | 485/656/70–697/331 |
| exam | Nueva | 24 | 203817 | 639747 | 8 | 1895/2115/1105–2470/813 | 296/327/165–396/140 | 99/130/64–144/48 | 504.5/590/103–939/249 |
| exam-gcti | Base | 24 | 257542 | 790309 | 8 | 1869/2195/1265–2571/727 | 281/319/131–392/139 | 95.5/112/64–138/31 | 488/580/188–725/314 |
| exam-gcti | Nueva | 24 | 236444 | 720540 | 8 | 1836/2157/966–2447/701 | 318.5/345/102–405/169 | 95/110/66–165/28 | 525/621/70–733/344 |
| quiz/op1m1 | Base | 24 | 145518 | 448713 | 8 | 1710/2123/911–2477/694 | 116.5/131/55–179/35 | 113.5/132/63–199/35 | 297/400/56–471/204 |
| quiz/op1m1 | Nueva | 24 | 145510 | 448713 | 8 | 1860.5/2098/921–2528/715 | 116/145/81–172/51 | 109/130/65–190/32 | 325.5/385/68–591/223 |
| search | Base | 24 | 463994 | 1570598 | 5 | 1986.5/2207/1263–2535/656 | 494/605/137–670/354 | 259.5/325/97–451/144 | 654/836/140–1040/520 |
| search | Nueva | 24 | 463987 | 1570598 | 5 | 1999/2187/1231–2579/592 | 465/560/153–755/355 | 241.5/317/97–447/185 | 703/828/82–1074/510 |
| cards | Base | 24 | 373741 | 1095154 | 4 | 1737.5/1935/1073–2285/684 | 215.5/235/77–287/111 | 164.5/181/80–229/82 | 492.5/574/59–746/307 |
| cards | Nueva | 24 | 373735 | 1095154 | 4 | 1667/2019/1043–2288/671 | 214.5/237/94–294/86 | 164/198/83–247/83 | 472.5/637/64–794/345 |
| glossary | Base | 24 | 373186 | 1093461 | 4 | 2626.5/3211/1474–4334/1524 | 322/654/103–1640/403 | 155.5/174/64–217/78 | 462.5/624/129–1486/344 |
| glossary | Nueva | 24 | 373182 | 1093461 | 4 | 2726.5/3026/1355–4223/1022 | 328/706/99–1657/496 | 132/177/65–246/96 | 448.5/582/128–1487/257 |

El ahorro de transferencia local es del 31,5 % en Redes y del 8,2 % en GCTI, con ocho peticiones en ambos casos. En las diferencias dentro de cada par, el control estuvo listo antes en 19 de 24 casos de Redes (mediana −187,5 ms, rango intercuartílico 207 ms) y en 15 de 24 de GCTI (−31 ms, 252 ms). En Redes las dos acciones cambiaron −4,5 y +0,5 ms. En GCTI cambiaron +4,5 y +0,5 ms. El tiempo acumulado de las tres fases cambió −184,5 y −64 ms respectivamente. La mediana de tiempo en tareas largas subió en ambos cursos. La variabilidad impide atribuir una mejora general de latencia al cambio. En búsqueda la primera acción cambió −6,5 ms por par y la segunda +3,5 ms, con idéntico volumen decodificado.

### Ver la nota al terminar

En la primera captura del examen completo se veían las preguntas 5 y 6 en lugar del resultado. El escalado desde el centro de una página muy larga desplazaba el encabezado durante el enfoque. La prueba a 320 px confirmó que, incluso después de la animación, el centro de la nota quedaba oculto. Se suprimió el escalado solo al mostrar el resultado común. Ahora las pruebas esperan el foco y el final de cualquier animación y exigen que elementFromPoint encuentre la nota. La medición de tiempos es anterior a este ajuste de CSS y termina antes de mostrar resultados. Los 276 archivos JavaScript de ambas compilaciones nuevas coinciden al normalizar los sufijos de hash de los recursos.

[Resultado móvil de Redes](lectura-local/complete-opo-390.png) · [Resultado de GCTI en escritorio](lectura-local/complete-gcti-1366.png).

Las capturas documentan otra posible confusión. Un intento con todo en blanco obtiene 40 XP y 0 %. Los puntos premian actividad. La fórmula histórica sigue intacta. GCTI muestra aciertos y total, mientras que Redes también separa los fallos de las omisiones en el resumen.

## Borrar una búsqueda y escribir sin esperar

La PR #224 superó en producción 14 simulacros completos, 21 recorridos de interrupción, 21 de cuaderno, 21 de quiz y un Sprint con sesiones de 3, 5 y 10. En Redes se midieron 205.287 bytes de JavaScript transferidos en Pages frente a 301.130 tras la PR #223. Se verificaron 759 pruebas locales con una omitida, TypeScript, la compilación y los 275 recursos audiovisuales. La matriz de búsqueda se interrumpió dos veces tras borrar y volver a escribir. El caso se trata en el lote siguiente.

Con el filtro Lecciones activo, borrar y escribir DNS inmediatamente podía dejar fuera 26 coincidencias en Redes. El filtro se restablece ahora al borrar aunque el navegador todavía esté actualizando la lista. Los enlaces a bloques, el orden y el índice se mantienen.

Se midió la ruta modificada en 24 pares alternos, con el mismo protocolo y las mismas columnas que en el apartado anterior. Para reproducir la serie se usa ROUTES=search con los directorios tic-before225 (d8aa7c91) y dist. Las dos consultas medidas son DNS y TCP. La regresión al borrar se verifica por separado. [Datos por carga](lectura-local/mediciones-borrado.jsonl).

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| search | Base | 24 | 463987 | 1570598 | 5 | 1587.5/1729/1297–2462/331 | 277.5/324/184–486/118 | 156.5/183/114–258/52 | 370.5/454/241–765/173 |
| search | Nueva | 24 | 464016 | 1570656 | 5 | 1564/1738/1288–2092/342 | 271.5/301/210–527/55 | 154.5/180/100–264/49 | 340.5/479/156–693/210 |

En las diferencias por par se observaron −18 ms hasta poder usar el campo, −0,5 ms en la primera consulta y −4,5 ms en la siguiente. La suma de las tres fases mejoró en 12 de 24 pares, con mediana −1 ms y rango intercuartílico de 179 ms. El cambio añade 29 bytes transferidos y 58 decodificados en local. No se aprecia una mejora consistente de velocidad.

## Security+ · Decisiones operativas y gestión de dispositivos

Tras integrar la PR #225 se completaron en Pages 42 recorridos de búsqueda y examen con perfiles temporales. En Redes se recuperaron los 39 resultados de DNS al borrar la búsqueda filtrada y escribir en el mismo turno. Se comprobaron los tres itinerarios a siete anchos y la recuperación tras interrumpir una descarga. Pasaron 759 pruebas locales, una omitida, TypeScript, la compilación y los 275 recursos audiovisuales.

Se revisaron 11 preguntas adicionales y 44 alternativas. El alumno puede comparar el peor tiempo de respuesta con el promedio, calcular el efecto de multiplicar por diez el número de sensores y distinguir la propiedad de un teléfono de la autorización para usarlo con fines personales. Se explica por qué la prioridad habitual de la disponibilidad en entornos industriales depende de las consecuencias de cada fallo. La auditoría recoge los matices y las fuentes de cada caso.

De las 306 preguntas de Security+ con correcciones genéricas al inicio se han revisado 180. Quedan 126, incluidas 8 en Arquitectura y 43 en Operaciones. Los identificadores y las respuestas válidas permanecen iguales.

[Prioridades de operación en móvil](lectura-local/sp3m3-review-390.png) · [Elección del dispositivo en escritorio](lectura-local/sp4m2-review-1366.png).

## Separar nota, XP y logros

La PR #226 superó 21 recorridos de teclado en producción, incluidos foco, idioma y correspondencia de las opciones barajadas. Se revisaron 11 preguntas y 44 alternativas adicionales de Security+. Quedan 126 correcciones genéricas de las 306 iniciales. Pasaron 760 pruebas locales, una omitida, TypeScript, la compilación y la verificación de 275 recursos audiovisuales.

Al vencer el tiempo sin responder, la nota es 0 % y el intento aporta 40 XP. La captura anterior de GCTI mostraba 0/82 correctas sin separar fallos y omisiones. Ahora ambos itinerarios muestran los tres recuentos, aclaran el efecto del tiempo y explican que los XP sirven para subir de nivel. El aviso distingue la recompensa del intento de la de superar el simulacro. El desglose de Redes expresa la proporción de aciertos de cada dominio antes de aplicar la penalización global.

Con un perfil nuevo, un 70 % en Redes supera el umbral del curso y da 100 XP. Un 75 % en GCTI también da 100 XP, más otros 100 del primer logro al alcanzar el 75 %. Llegar al 85 % concede otros 150 XP una sola vez. Los logros de ambos porcentajes se aplican al historial del examen común, aunque el segundo se llamaba «GCTI slayer». Ahora se identifican por sus porcentajes. No certifican preparación. Se conservan las fechas, los importes y los identificadores.

[Resultado de GCTI en móvil](lectura-local/nota-gcti-390.png) · [Resultado de Redes en escritorio](lectura-local/nota-opo-1366.png) · [Logros de un perfil anterior](lectura-local/hitos-390.png).

**Decisión pendiente.** El intento sin respuestas sigue dando 40 XP. Antes de plantear un mínimo de respuestas, conviene valorar si se penalizaría al alumno que tuvo una interrupción. Las pruebas no miden cómo influye esta recompensa en la motivación o el aprendizaje.

## Redes y ENS · Quién decide y cuándo hay que revisar

En la PR #227 pasaron 77 recorridos en Pages, incluidos 21 perfiles antiguos con axe y comprobación de logros y fechas, 14 simulacros completos, 21 casos de interrupción y 21 de quiz. Las pruebas locales sumaron 765 aprobadas y una omitida. Se verificaron TypeScript, la compilación y los 275 recursos audiovisuales. Los umbrales, los XP y los identificadores se mantienen.

La sección 6 pasa de 22 a 30 preguntas con explicación por alternativa de un total de 56. El itinerario suma 140 de 264. En el caso del Consorcio, las correcciones separan quién valora el impacto de quién determina la categoría del sistema. Se explica la excepción por carencia justificada de recursos y la diferencia entre revisar el análisis de riesgos cada año y realizar la auditoría ordinaria.

[Independencia de funciones en móvil](lectura-local/op6m1-review-390.png) · [Plazos de revisión en escritorio](lectura-local/op6m6-review-1366.png).

## Comparación acumulada entre 5820e774 y la PR #228

La PR #228 superó 14 recorridos específicos de Redes y ENS en Pages. También se repitieron 21 de lectura, 21 de cuaderno, un Sprint en blanco con series de 3, 5 y 10 y 42 recorridos de búsqueda y examen. Pasaron 766 pruebas locales con una omitida, TypeScript y la compilación. Coinciden los 275 recursos audiovisuales de la compilación. La ampliación de ENS se contrastó con el [Real Decreto 311/2022](https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191).

[Registro de 288 cargas](lectura-local/mediciones-5820e774-3fca5c84.jsonl). Mismo protocolo de 24 pares y seis rutas del apartado «Descarga del simulacro común», esta vez frente a la base histórica. Cada celda temporal muestra mediana, p75, mínimo–máximo y rango intercuartílico en ms. La nueva versión de esta tabla es 3fca5c84. Las dos compilaciones se midieron antes del siguiente lote editorial.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam | Base | 24 | 273520 | 874774 | 7 | 1382.5/1446/991–1535/219 | 135/156/104–226/37 | 74.5/81/65–99/15 | 144/215/0–398/98 |
| exam | Nueva | 24 | 203971 | 640180 | 8 | 1222/1260/892–1594/193 | 158/177/105–235/38 | 66/66/60–83/1 | 205.5/253/0–344/131 |
| exam-gcti | Base | 24 | 233316 | 719538 | 7 | 1284/1398/1012–1585/192 | 123.5/138/88–189/35 | 66/67/64–83/2 | 137.5/179/0–234/110 |
| exam-gcti | Nueva | 24 | 236598 | 720973 | 8 | 1340/1412/976–1545/155 | 131/140/103–206/20 | 66/81/62–83/16 | 162.5/213/57–263/94 |
| quiz/op1m1 | Base | 24 | 139662 | 433245 | 7 | 1057.5/1174/890–1319/192 | 90.5/105/56–122/36 | 66/98/64–99/33 | 115.5/138/0–211/83 |
| quiz/op1m1 | Nueva | 24 | 145649 | 449108 | 8 | 1191.5/1246/903–1420/230 | 85.5/94/54–114/26 | 81.5/98/64–100/33 | 135/158/0–225/87 |
| search | Base | 24 | 459587 | 1558868 | 5 | 1362/1432/1201–1652/156 | 207.5/227/150–270/55 | 99.5/117/64–183/35 | 240/276/61–357/145 |
| search | Nueva | 24 | 464045 | 1570694 | 5 | 1381/1460/1208–1547/173 | 181/200/134–278/53 | 118/132/68–150/33 | 191/261/58–336/132 |
| cards | Base | 24 | 369782 | 1084420 | 4 | 1192.5/1330/979–1421/231 | 119/130/71–170/34 | 83/98/81–116/16 | 149/192/0–370/89 |
| cards | Nueva | 24 | 373764 | 1095192 | 4 | 1241.5/1306/1006–1365/165 | 114/127/69–166/25 | 84.5/99/80–118/17 | 208.5/243/0–376/122 |
| glossary | Base | 24 | 369205 | 1082661 | 4 | 1545.5/1714/1125–2124/391 | 151/316/100–732/201 | 65/80/48–117/16 | 138.5/245/56–442/170 |
| glossary | Nueva | 24 | 373210 | 1093499 | 4 | 1561/1746/1280–2281/243 | 120/163/84–533/74 | 64.5/67/47–97/3 | 140/215/54–407/148 |

En las diferencias por par se redujo en 36 ms la primera consulta de búsqueda, más rápida en 19 de 24 pares. La segunda aumentó 15 ms. El examen de Redes transfirió 69.549 bytes menos y el de GCTI, 3.282 más. Los tres presupuestos se mantuvieron, aunque el control del quiz tardó 71 ms más en estar disponible y el de las tarjetas, 37,5 ms más.

## Security+ · Evidencias, intención y gestión de equipos

Las 12 preguntas de esta revisión elevan el total revisado a 192 de 306. En el segundo dominio quedan 48 correcciones genéricas de 60. Se explican las limitaciones de las hipótesis de atribución, la diferencia entre intención e impacto y el alcance de las medidas de gestión. El alumno puede distinguir entre la persona que inventa un rumor y quien lo comparte de buena fe.

[Evaluar la hipótesis en móvil](lectura-local/sp2m1-review-390.png) · [Donación en escritorio](lectura-local/sp2m8-review-1366.png).

## Security+ · Pistas por longitud e historial de errores

En la PR #229 pasaron 21 recorridos de teclado en Pages sobre tres lecciones de Security+. Se verificaron 767 pruebas locales con una omitida, TypeScript, la compilación, los 275 recursos audiovisuales y la huella de las 879 preguntas. Se revisaron 12 preguntas y 48 explicaciones de alternativas. Quedan 114 correcciones genéricas.

En cinco preguntas, la alternativa más larga superaba el triple de la más corta. Por ejemplo, en el caso de correo corporativo en el móvil, la opción válida detallaba la gestión de dispositivos y el borrado selectivo, mientras que una alternativa solo mencionaba el correo en escritorio. Ahora cada distractor describe una acción y su alcance. El corrector conserva la distinción entre limitar el acceso y borrar los datos que ya están en el teléfono.

Las alertas por longitud en Security+ bajaron de ocho a tres. Esta comprobación detecta diferencias llamativas. Haría falta observar elecciones de alumnos para determinar si utilizaban la longitud como pista. El cuaderno conserva el índice escogido y puede mostrar la nueva redacción equivalente al consultar un error anterior. No se modifica la puntuación.

[Configuración en móvil](lectura-local/balance-sp2m8-390.png) · [Gestión de teléfonos en escritorio](lectura-local/balance-sp4m2-1366.png).

## Seguir practicando si falla el almacenamiento local

La PR #230 superó en producción 28 recorridos de quiz, ocho reanudaciones con redacciones anteriores y 21 perfiles del cuaderno con un Sprint y series de 3, 5 y 10. Se revisó la longitud de los distractores de cinco preguntas. Las alertas de longitud de Security+ bajaron de ocho a tres. Se conservan el enunciado, el texto de la respuesta válida, el índice, el identificador y el objetivo en las 879 preguntas. Pasaron 772 pruebas, una omitida, TypeScript, la compilación y los 275 recursos audiovisuales.

En Pages con 52042053 se reprodujeron tres problemas con un perfil ficticio de GCTI. Al agotarse el espacio, «Responder» podía dejar la pregunta sin corregir. En otros dos ensayos, una respuesta sustituyó el perfil dañado o de una versión posterior por datos de la versión actual. La protección previa del cuaderno no cubría esas escrituras del progreso general.

Ahora un aviso indica si la aplicación no puede leer o guardar el progreso. Cuando falla una escritura, la corrección sigue disponible. Si vuelve a haber espacio, el siguiente cambio intenta guardar todo el progreso general en memoria. Si no se pudo leer al iniciar o la estructura es incompatible, se evita escribir sobre el perfil. El inicio rápido y la aplicación usan la misma comprobación. Se mantienen los datos de las versiones anteriores compatibles.

El cuaderno y la marca de lectura tienen sus propios avisos y límites. En la PR #231 no se reconstruían los errores que no pudieron escribirse. La PR #236 conserva en la pestaña los cambios que siguen a una lectura válida y una escritura fallida. No se garantiza recuperar el trabajo en memoria si se cierra la pestaña antes de que el guardado se haya restablecido. Se ha ensayado el guardado local sin configurar sincronización. No se ha modificado la sincronización remota.

[Aviso en móvil](lectura-local/quota-390.png) · [Aviso y corrección de escritorio](lectura-local/quota-1366.png).

### Comparación acumulada entre 5820e774 y la PR #231

Se ejecutó `scripts/measure-study.cjs` con dos directorios independientes, en Chromium a 390 × 844, CPU ×2, latencia simulada de 50 ms y límite de descarga de 1 MB/s, sin caché ni otras pruebas o compilaciones del proyecto durante la ejecución. Se alternó el orden en 24 pares por ruta, 288 cargas en total. Se utilizó Redes y ENS salvo en exam-gcti. Los [datos originales](lectura-local/mediciones-5820e774-pr231.jsonl) incluyen los módulos descargados. Para reproducir la tabla se puede ejecutar `node scripts/summarize-study.mjs docs/lectura-local/mediciones-5820e774-pr231.jsonl`. La versión 0 corresponde a la referencia y la 1 a la candidata. Cada celda temporal muestra mediana, p75, mínimo–máximo y rango intercuartílico en ms.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam | Base | 24 | 273520 | 874774 | 7 | 1310.5/1417/1105–1659/200 | 142/151/114–175/30 | 66/79/64–97/14 | 144.5/221/0–318/154 |
| exam | Nueva | 24 | 204768 | 642350 | 8 | 1246/1269/923–1970/129 | 144.5/165/98–314/47 | 66/82/64–98/17 | 189.5/237/55–584/119 |
| exam-gcti | Base | 24 | 233316 | 719538 | 7 | 1317/1378/969–1912/173 | 132.5/153/88–257/39 | 66/81/64–99/16 | 117.5/191/0–781/114 |
| exam-gcti | Nueva | 24 | 237395 | 723143 | 8 | 1332/1386/1170–1563/144 | 135/153/89–225/38 | 66/81/64–115/16 | 143.5/218/0–400/154 |
| quiz/op1m1 | Base | 24 | 139662 | 433245 | 7 | 1105.5/1195/882–1275/208 | 85/94/55–127/25 | 66/97/63–133/32 | 72.5/131/0–200/80 |
| quiz/op1m1 | Nueva | 24 | 146447 | 451278 | 8 | 1212/1259/835–1484/174 | 74.5/84/55–106/19 | 66/97/64–99/32 | 133/140/0–286/73 |
| search | Base | 24 | 459587 | 1558868 | 5 | 1313.5/1408/1195–1606/152 | 201.5/231/151–647/75 | 113.5/133/65–304/51 | 211/300/52–699/183 |
| search | Nueva | 24 | 464842 | 1572864 | 5 | 1284.5/1393/1180–1499/172 | 203.5/230/138–413/61 | 107/131/67–207/48 | 222/236/62–357/95 |
| cards | Base | 24 | 369782 | 1084420 | 4 | 1238.5/1308/943–1481/205 | 101/124/70–154/38 | 83/84/81–130/2 | 127.5/191/50–313/133 |
| cards | Nueva | 24 | 374561 | 1097362 | 4 | 1205.5/1261/1023–1485/129 | 103.5/137/70–169/48 | 83/99/79–133/17 | 152.5/211/0–479/107 |
| glossary | Base | 24 | 369205 | 1082661 | 4 | 1480/1570/1207–2278/220 | 137/272/87–578/167 | 65/66/47–98/3 | 75.5/200/0–450/147 |
| glossary | Nueva | 24 | 374008 | 1095669 | 4 | 1445.5/1560/1180–2141/232 | 135.5/305/83–592/206 | 65/81/32–147/18 | 132/219/50–337/147 |

Cada diferencia se calcula dentro del par, restando a la candidata el valor de referencia. Los tiempos indican mediana de la diferencia en ms, intervalo intercuartílico y número de pares en que el valor bajó sobre 24. La suma agrega disponibilidad y dos interacciones. La última columna compara la duración acumulada de las tareas largas.

| Ruta | Δ bytes transferidos | Δ bytes decodificados | Disponible | Primera interacción | Segunda | Suma | Tareas largas |
|---|---:|---:|---:|---:|---:|---:|---:|
| exam | -68752 | -232424 | -49 / 359 / 17 | 5.5 / 56 / 9 | 0 / 19 / 9 | -92 / 338 / 15 | 36.5 / 112 / 10 |
| exam-gcti | 4079 | 3605 | 2.5 / 153 / 12 | -10 / 42 / 14 | 0 / 17 / 9 | 15 / 186 / 10 | 2 / 153 / 11 |
| quiz/op1m1 | 6785 | 18033 | 53 / 288 / 7 | -9.5 / 23 / 15 | 0 / 3 / 10 | 40.5 / 230 / 6 | 17 / 130 / 9 |
| search | 5255 | 13996 | -9 / 119 / 15 | -2.5 / 33 / 13 | 0 / 36 / 12 | -22 / 154 / 14 | -35.5 / 158 / 15 |
| cards | 4779 | 12942 | -23 / 173 / 16 | 4.5 / 41 / 9 | 0 / 18 / 10 | -4 / 158 / 14 | 1 / 111 / 11 |
| glossary | 4803 | 13008 | -10 / 223 / 13 | -19 / 210 / 15 | 7 / 30 / 10 | -35.5 / 179 / 15 | -1 / 208 / 12 |

El examen de Redes transfirió 68.752 bytes menos (25,1 %) y el de GCTI 4.079 más. En búsqueda se descargaron 5.255 bytes adicionales. Las medianas de la primera interacción fueron 201,5 y 203,5 ms. Si se comparan los pares, la mediana de la diferencia fue −2,5 ms y en 13 de 24 pares el tiempo bajó. El resultado depende del ruido de la medición. No se puede atribuir a la intervención una mejora estable ni explicar de forma concluyente la diferencia histórica de 370 ms.

El quiz estuvo disponible antes en solo 7 de 24 pares. La diferencia mediana fue de +53 ms. Es una señal que conviene volver a medir con carga estable. Se conservan los presupuestos decodificados de 500.000 bytes para quiz y 1.100.000 para tarjetas y glosario. A tarjetas le quedan 2.638 bytes de margen.

## Redes y ENS · Firmar, identificar y fechar

En la PR #231 se verificó en Pages que una escritura fallida por falta de espacio permite ver la corrección. La siguiente respuesta, tras recuperar espacio en la prueba, guardó las dos respuestas contabilizadas y conservó la nota anterior. Pasaron 105 casos de almacenamiento, siete cambios de itinerario, tres casos de pestañas antiguas y 21 recorridos por función de lectura, cuaderno y quiz, con Sprint adicional. La suite local sumó 792 pruebas aprobadas y una omitida.

En las ocho preguntas de la lección de firma electrónica ahora se puede comparar la respuesta con cada alternativa. Por ejemplo, la espera de dos meses para la eficacia del sistema de identificación y los diez días para emitir el informe vinculante empiezan con actos distintos. La sección 6 pasa de 30 a 38 preguntas con correcciones por alternativa de un total de 56. El itinerario alcanza 148 de 264.

[Comparación de firmas en móvil](lectura-local/op6m7-review-390.png) · [Escritorio](lectura-local/op6m7-review-1366.png).

## Security+ · Conectividad e identidad

En Pages se verificaron las ocho preguntas y las 32 comparaciones de firma electrónica de la PR #232 en siete anchos. Se conservaron las 879 preguntas con sus opciones, soluciones y objetivos. Pasaron 793 pruebas locales con una omitida, TypeScript, la compilación y los 275 recursos audiovisuales.

En Security+ se revisaron cinco preguntas de arquitectura y tres de operaciones. Quedan tres correcciones genéricas de 53 en la sección 3 y 40 de 85 en la sección 4. Se han revisado 200 de las 306 inicialmente detectadas. Los casos explican cómo distinguir el papel del conmutador del servidor de autenticación y cómo separar las decisiones de encaminamiento de los controles de seguridad.

[Dos destinos desde el mismo portátil en móvil](lectura-local/sp3m5-review-390.png) · [Autenticación y claves de sesión en escritorio](lectura-local/sp4m2-sae-1366.png).

## Del error al apartado donde se estudia

La PR #233 superó en producción los 14 recorridos de conectividad e identidad en siete anchos. En local pasaron 794 pruebas con una omitida, TypeScript, la compilación y el control de los 275 recursos audiovisuales.

En los resultados de la lección de Wi-Fi, movilidad y aplicaciones aparecía el vídeo de WPA3 incluso en la pregunta sobre cookies. Ahora cada una de las siete preguntas de esta lección abre un apartado temático desde los resultados o desde el cuaderno. Si el alumno se equivoca con la gestión de dispositivos, puede ir directamente a movilidad. Las dos preguntas de autenticación mantienen el acceso al vídeo. Para las demás lecciones sin una correspondencia explícita, los vídeos se presentan como recursos de la lección.

Se completaron las comparaciones de validación de entradas y atributos de cookies. El banco sp4m2 tiene las siete preguntas con explicación específica por alternativa. Quedan 38 correcciones genéricas de 85 en la sección 4 y 104 en Security+.

[Corrección sobre cookies en móvil](lectura-local/cookies-topic-390.png) · [Escritorio](lectura-local/cookies-topic-1366.png).

## Reconstrucción de la diferencia histórica de 370 ms

La auditoría inicial comparó cinco pares. Registró medianas de 1.411 y 1.781 ms para la primera búsqueda en Redes y ENS. Se reconstruyeron dos versiones en directorios separados con las mismas dependencias. Se eligieron cfef0ff0, antes de la PR #186, y 5613e1a2, con la separación de examen y búsqueda por itinerario. La primera coincide con las cifras originales de descarga. La segunda tiene 17 bytes decodificados más y 11 transferidos menos que la medición histórica. No se dispone de las trazas individuales de aquellas cinco parejas.

Se alternaron las dos compilaciones y los criterios de espera durante 48 rondas. Cada cuatro rondas se utilizó texto, lista, lista y texto, para que ambos criterios tuvieran igual número de ejecuciones con cada orden de compilación. El criterio antiguo buscaba DNS en el texto visible de la página. El nuevo requiere el parámetro de consulta, el recuento esperado y un enlace a bloque. Se comprobaron los tres requisitos tras cronometrar cada primera interacción. En las 96 cargas se cumplían. La segunda interacción buscó TCP con el criterio actual.

La mediana de las diferencias dentro de cada par fue de +11,5 ms con la espera de texto y +7 ms con la de lista. Los rangos intercuartílicos de las diferencias fueron de 52 y 67 ms respectivamente. En la primera serie bajó el tiempo de consulta en 10 de 24 pares y en la segunda, en 11 de 24. La disponibilidad del campo se adelantó en los 48 pares. La diferencia de +370 ms no se reprodujo. Los datos no permiten atribuirla al criterio de espera ni aislar una causa exacta de las cinco rondas anteriores. Las condiciones de carga de la máquina y la dispersión de aquellas rondas siguen siendo posibles explicaciones sin confirmar.

Para repetir la prueba con las dos compilaciones se usaron las variables de entorno `REPLAY_SEARCH=1`, `ROUTES=search` y `ROUNDS=48` con `node scripts/measure-study.cjs ruta-cfef0ff0 ruta-5613e1a2`. Se mantienen la CPU ×2, 50 ms de latencia, 1 MB/s de descarga y la pantalla de 390 × 844. La tabla distingue las dos esperas a partir de los [datos de las 96 cargas](lectura-local/busqueda-cfef0ff0-5613e1a2.jsonl). Los tiempos muestran mediana, p75, mínimo–máximo y rango intercuartílico en ms.

Consulta completa tras la primera interacción en 96 de 96 cargas.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| search (text) | Base | 24 | 1481358 | 4441274 | 8 | 2324/2462/2142–2646/185 | 188.5/222/137–334/52 | 106/130/64–179/34 | 217/274/56–441/103 |
| search (text) | Nueva | 24 | 459581 | 1558868 | 5 | 1298/1342/1177–1701/103 | 196/251/149–311/72 | 114.5/131/63–164/33 | 250.5/311/0–439/160 |
| search (results) | Base | 24 | 1481358 | 4441274 | 8 | 2385.5/2458/2203–2646/200 | 198.5/235/151–299/68 | 114/129/62–178/48 | 197/259/73–368/95 |
| search (results) | Nueva | 24 | 459581 | 1558868 | 5 | 1304/1355/1168–1610/117 | 202.5/250/152–379/69 | 113.5/143/65–379/60 | 211.5/304/63–581/183 |

## Coste del enlace temático y comparativa final

La PR #234 superó en producción 14 recorridos específicos de Security+, ocho sesiones antiguas, 21 de quiz y 21 de cuaderno, además de un Sprint. Se verificaron 798 pruebas locales con una omitida, TypeScript, la compilación y los 275 recursos audiovisuales. Apareció una petición de JavaScript adicional de 75 bytes decodificados en el quiz y los dos exámenes. Se trasladó la función que construye el enlace al módulo de repaso que ya usan estas páginas. Se conservan el código de navegación, los datos de aprendizaje y la separación de bancos.

La siguiente comparación parte de la PR #234. Se eliminó una petición en el quiz y los dos exámenes y se redujo la transferencia en 408 bytes por ruta. Los tres controles restantes sumaron 24 bytes decodificados cada uno. Las diferencias de tiempo de disponibilidad variaron de signo entre los exámenes. En el glosario la dispersión de la primera interacción fue especialmente elevada. El ahorro en peticiones es reproducible. Una mejora general de latencia no queda demostrada.

### Comparación directa entre 132b5174 y la PR #235

Se ejecutó `scripts/measure-study.cjs` con dos directorios independientes, en Chromium a 390 × 844, CPU ×2, latencia simulada de 50 ms y límite de descarga de 1 MB/s, sin caché ni otras pruebas o compilaciones del proyecto durante la ejecución. Se alternó el orden en 24 pares por ruta, 288 cargas en total. Se utilizó Redes y ENS salvo en exam-gcti. Los [datos originales](lectura-local/mediciones-132b5174-pr235.jsonl) incluyen los módulos descargados. Para reproducir la tabla se puede ejecutar `node scripts/summarize-study.mjs docs/lectura-local/mediciones-132b5174-pr235.jsonl`. La versión 0 corresponde a la referencia y la 1 a la candidata. Cada celda temporal muestra mediana, p75, mínimo–máximo y rango intercuartílico en ms.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam | Base | 24 | 205269 | 642753 | 9 | 1253/1320/939–1440/204 | 139/158/105–212/30 | 66/80/64–82/15 | 198.5/220/0–294/91 |
| exam | Nueva | 24 | 204861 | 642623 | 8 | 1190/1301/951–1701/247 | 151.5/172/105–323/50 | 66.5/81/64–83/16 | 178/222/60–377/92 |
| exam-gcti | Base | 24 | 237896 | 723546 | 9 | 1310/1392/1090–1572/158 | 136.5/153/105–186/32 | 66/81/62–98/16 | 182/248/56–302/125 |
| exam-gcti | Nueva | 24 | 237488 | 723416 | 8 | 1344.5/1439/971–1544/200 | 131.5/153/103–190/32 | 66/82/64–83/17 | 197/225/0–307/102 |
| quiz/op1m1 | Base | 24 | 146946 | 451681 | 9 | 1092.5/1194/927–1363/181 | 87/101/55–120/23 | 96.5/98/64–113/32 | 124.5/141/55–189/74 |
| quiz/op1m1 | Nueva | 24 | 146538 | 451551 | 8 | 1089.5/1207/840–1436/209 | 85/92/54–111/16 | 66/97/64–99/32 | 132/161/0–306/96 |
| search | Base | 24 | 464862 | 1572915 | 5 | 1313/1378/1185–1696/116 | 186.5/223/126–306/57 | 123.5/146/65–181/62 | 185.5/269/58–377/120 |
| search | Nueva | 24 | 464861 | 1572939 | 5 | 1319.5/1443/1194–1747/181 | 182/218/135–296/57 | 132/149/65–181/50 | 197/259/108–369/103 |
| cards | Base | 24 | 374581 | 1097413 | 4 | 1233/1280/1098–1354/142 | 101/117/71–202/31 | 91/99/81–214/17 | 141.5/214/52–366/149 |
| cards | Nueva | 24 | 374580 | 1097437 | 4 | 1241/1289/1049–1341/111 | 105.5/118/70–142/36 | 98/99/81–116/17 | 183.5/220/50–288/115 |
| glossary | Base | 24 | 374029 | 1095720 | 4 | 1384/1698/1192–2303/431 | 299.5/436/99–619/317 | 65.5/82/48–129/18 | 163.5/224/55–680/102 |
| glossary | Nueva | 24 | 374029 | 1095744 | 4 | 1588/1666/1267–1994/197 | 132/187/86–371/84 | 65/66/47–161/2 | 152/288/57–426/174 |

Cada diferencia se calcula dentro del par, restando a la candidata el valor de referencia. Los tiempos indican mediana de la diferencia en ms, intervalo intercuartílico y número de pares en que el valor bajó sobre 24. La suma agrega disponibilidad y dos interacciones. La última columna compara la duración acumulada de las tareas largas.

| Ruta | Δ bytes transferidos | Δ bytes decodificados | Disponible | Primera interacción | Segunda | Suma | Tareas largas |
|---|---:|---:|---:|---:|---:|---:|---:|
| exam | -408 | -130 | -38.5 / 204 / 16 | 2 / 62 / 11 | 0.5 / 31 / 11 | -61 / 195 / 15 | 4 / 165 / 11 |
| exam-gcti | -408 | -130 | 16 / 125 / 12 | -11.5 / 35 / 15 | 0 / 3 / 11 | 7 / 146 / 12 | 8 / 117 / 11 |
| quiz/op1m1 | -408 | -130 | -7.5 / 108 / 14 | -2.5 / 14 / 14 | 0 / 32 / 11 | -23 / 156 / 16 | -2 / 56 / 12 |
| search | -1 | 24 | 16 / 139 / 10 | -22 / 73 / 13 | 15.5 / 50 / 8 | 18 / 192 / 11 | 29.5 / 126 / 9 |
| cards | -1 | 24 | 39.5 / 170 / 9 | -2.5 / 37 / 12 | 0 / 31 / 11 | 12 / 140 / 9 | 13 / 146 / 11 |
| glossary | 0 | 24 | 83.5 / 323 / 10 | -87.5 / 337 / 15 | -1 / 19 / 13 | -34 / 226 / 17 | 13.5 / 264 / 9 |

### Comparación acumulada entre 5820e774 y la PR #235

Se ejecutó `scripts/measure-study.cjs` con dos directorios independientes, en Chromium a 390 × 844, CPU ×2, latencia simulada de 50 ms y límite de descarga de 1 MB/s, sin caché ni otras pruebas o compilaciones del proyecto durante la ejecución. Se alternó el orden en 24 pares por ruta, 288 cargas en total. Se utilizó Redes y ENS salvo en exam-gcti. Los [datos originales](lectura-local/mediciones-5820e774-pr235.jsonl) incluyen los módulos descargados. Para reproducir la tabla se puede ejecutar `node scripts/summarize-study.mjs docs/lectura-local/mediciones-5820e774-pr235.jsonl`. La versión 0 corresponde a la referencia y la 1 a la candidata. Cada celda temporal muestra mediana, p75, mínimo–máximo y rango intercuartílico en ms.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam | Base | 24 | 273520 | 874774 | 7 | 1423/1461/1165–1683/65 | 120/144/88–189/30 | 74/82/64–131/17 | 164/199/0–369/74 |
| exam | Nueva | 24 | 204861 | 642623 | 8 | 1235.5/1348/916–1755/300 | 147/162/111–300/39 | 65/81/64–113/17 | 169.5/218/54–376/83 |
| exam-gcti | Base | 24 | 233316 | 719538 | 7 | 1348/1450/1104–1614/149 | 120/154/90–236/41 | 66/81/64–83/16 | 119/227/52–477/167 |
| exam-gcti | Nueva | 24 | 237488 | 723416 | 8 | 1299.5/1406/1089–1963/170 | 120.5/162/87–301/55 | 66/81/64–98/16 | 160/206/50–461/137 |
| quiz/op1m1 | Base | 24 | 139662 | 433245 | 7 | 1115/1239/904–1655/278 | 95/100/53–124/23 | 96.5/98/64–100/33 | 78.5/139/0–304/80 |
| quiz/op1m1 | Nueva | 24 | 146538 | 451551 | 8 | 1133.5/1250/913–2170/200 | 85/93/55–150/22 | 81/98/64–132/33 | 149/171/0–358/53 |
| search | Base | 24 | 459587 | 1558868 | 5 | 1390.5/1465/1189–1569/143 | 199/219/136–453/54 | 115/132/65–296/37 | 193.5/292/109–559/151 |
| search | Nueva | 24 | 464861 | 1572939 | 5 | 1390.5/1464/1168–1725/172 | 170/187/135–307/37 | 115/132/81–166/48 | 179.5/250/59–381/126 |
| cards | Base | 24 | 369782 | 1084420 | 4 | 1132/1278/977–1427/208 | 121.5/139/70–220/40 | 83/98/66–149/16 | 159.5/206/0–326/142 |
| cards | Nueva | 24 | 374580 | 1097437 | 4 | 1180/1285/947–1403/146 | 118/124/70–155/22 | 98.5/99/81–117/17 | 196.5/233/0–305/108 |
| glossary | Base | 24 | 369205 | 1082661 | 4 | 1602.5/1749/1362–1928/224 | 151.5/167/103–578/45 | 64.5/65/47–96/2 | 122/172/0–489/107 |
| glossary | Nueva | 24 | 374029 | 1095744 | 4 | 1638/1764/1216–1934/231 | 123/138/78–559/35 | 65.5/80/47–84/17 | 136/177/0–404/71 |

Cada diferencia se calcula dentro del par, restando a la candidata el valor de referencia. Los tiempos indican mediana de la diferencia en ms, intervalo intercuartílico y número de pares en que el valor bajó sobre 24. La suma agrega disponibilidad y dos interacciones. La última columna compara la duración acumulada de las tareas largas.

| Ruta | Δ bytes transferidos | Δ bytes decodificados | Disponible | Primera interacción | Segunda | Suma | Tareas largas |
|---|---:|---:|---:|---:|---:|---:|---:|
| exam | -68659 | -232151 | -159 / 258 / 22 | 18 / 48 / 6 | -1.5 / 16 / 18 | -172.5 / 257 / 21 | 21 / 94 / 10 |
| exam-gcti | 4172 | 3878 | -13 / 156 / 15 | 2 / 48 / 11 | 0.5 / 16 / 8 | -37.5 / 142 / 16 | 7 / 99 / 11 |
| quiz/op1m1 | 6876 | 18306 | 28.5 / 499 / 10 | 2 / 45 / 11 | 0 / 3 / 8 | 27.5 / 428 / 9 | 53.5 / 77 / 6 |
| search | 5274 | 14071 | -1.5 / 135 / 12 | -33 / 75 / 16 | 0.5 / 33 / 10 | -32.5 / 123 / 14 | -30 / 79 / 14 |
| cards | 4798 | 13017 | 18.5 / 204 / 9 | -0.5 / 37 / 12 | 1 / 17 / 9 | 33.5 / 185 / 11 | 16.5 / 113 / 8 |
| glossary | 4824 | 13083 | -13 / 114 / 13 | -29.5 / 35 / 19 | 0.5 / 30 / 11 | -10 / 190 / 12 | 5 / 161 / 11 |

Respecto a 5820e774, el examen de Redes transfirió 68.659 bytes menos y el de GCTI, 4.172 más. En Redes se adelantó la disponibilidad del control en 22 de 24 pares y la primera interacción tardó 18 ms más de mediana por par. El quiz añadió 6.876 bytes y la duración acumulada de tareas largas subió 53,5 ms de mediana por par. Conviene estudiar por separado la carga inicial y el trabajo que se realiza al responder.

La búsqueda transfirió 5.274 bytes más. La primera interacción pasó de 199 a 170 ms de mediana en esta serie. Dentro de cada par, la diferencia mediana fue −33 ms, con rango intercuartílico de 75 ms y 16 mejoras de 24. La segunda interacción apenas cambió (+0,5 ms de mediana por par). La serie de la PR #231 había dado −2,5 ms en la primera, por lo que la magnitud de la diferencia no se mantiene estable.

Los tamaños decodificados de quiz, tarjetas y glosario fueron 451.551, 1.097.437 y 1.095.744 bytes. Permanecen dentro de sus presupuestos. El margen más estrecho, en tarjetas, es de 2.563 bytes.

## Cuaderno · Recuperar espacio sin confundir práctica con recuerdo

En la PR #235 se comprobaron en producción 106 recorridos y el Sprint adicional. El quiz y ambos exámenes volvieron a ocho peticiones de JavaScript. Pasaron 801 pruebas con una omitida, TypeScript, la compilación y los 275 recursos audiovisuales.

En los tres itinerarios se reprodujo el mismo problema con una pregunta pendiente y un acierto espaciado previo. Si el navegador no podía guardar que el alumno había visto la solución y recuperaba espacio antes de responder, el acierto inmediato se contabilizaba como segundo acierto espaciado. La pregunta desaparecía de «Por consolidar».

Ahora, si el navegador pudo leer el cuaderno pero falló la escritura, la pestaña conserva una copia temporal por itinerario. El panel avisa de los cambios pendientes. En el cuaderno se puede pulsar «Guardar cambios del cuaderno» o seguir practicando. La próxima escritura intentará guardar el conjunto actualizado. Volver al panel y entrar de nuevo en el cuaderno mantiene el aviso. **Recargar o cerrar la pestaña antes de guardar puede perder esos cambios.** La copia temporal no viaja a otra pestaña ni dispositivo. Si otra pestaña ya modificó el cuaderno, se detiene el reintento para no sustituir su contenido.

Después de acertar, se indica si fue práctica inmediata o recuerdo espaciado. El resumen muestra la próxima fecha de las preguntas pendientes. Tras dos aciertos espaciados propone explicar el concepto con otro ejemplo. Las fórmulas, el historial de notas y los XP se mantienen. La clasificación refleja los intentos registrados y no demuestra por sí sola el aprendizaje.

[Aviso y reintento en móvil](lectura-local/review-full-390.png) · [Acierto de práctica en escritorio](lectura-local/practice-credit-1366.png) · [Resumen tras dos aciertos espaciados](lectura-local/spaced-summary-390.png).

## Cuaderno · Navegación con teclado y ampliación

La PR #236 superó en producción 178 recorridos más el Sprint. En los tres itinerarios a siete anchos, la consulta de una solución seguida de un acierto inmediato mantuvo el contador espaciado en uno cuando faltaba espacio para guardar la consulta. También se ensayó la recuperación de una omisión y dos visitas posteriores. La copia temporal puede perderse si se recarga o se cierra la pestaña antes de guardarla. En local pasaron TypeScript, la compilación, 804 pruebas con una omitida y 275 comprobaciones audiovisuales.

Antes, al recorrer una lista de tres errores con tecnología de asistencia se encontraban tres botones llamados «Reintentar» y tres desplegables «Ver corrección». No había encabezados por pregunta ni un grupo que reuniera las respuestas. Axe no detectó estas dificultades. Ahora los controles indican a qué pregunta corresponden en el árbol de accesibilidad y cada error tiene un encabezado. La numeración se refiere a la lista visible. Filtrar el cuaderno no modifica los identificadores originales.

Las correcciones desplegables tienen un área táctil de al menos 44 píxeles de alto. Se comprobó el idioma del área temática, del enunciado y de las opciones, la navegación con teclado y el acceso al resumen. Las comprobaciones del árbol y del idioma declarado no validan la pronunciación. Se mantiene pendiente un recorrido auditivo en español e inglés.

[Corrección en móvil](lectura-local/notebook-access-normal-390.png) · [Texto al 200 %](lectura-local/notebook-access-text-390.png) · [Zoom nativo al 200 %](lectura-local/notebook-access-zoom-1366.png).

## GCTI · Qué se puede concluir con la información disponible

En producción la PR #237 superó 107 recorridos y el Sprint adicional. En el cuaderno se ensayaron 33 configuraciones de accesibilidad y 165 análisis con axe, con texto al 200 %, zoom nativo al 200 %, teclado y árbol de accesibilidad. La validación auditiva real está pendiente. En local pasaron TypeScript, la compilación, 804 pruebas con una omitida y la verificación de los 275 recursos audiovisuales.

Se han revisado 18 preguntas de cuatro lecciones. Por ejemplo, si en marzo solo se dispone de registros de 30 días, una búsqueda sin resultados no permite responder por todo el periodo desde noviembre. La corrección pide dibujar los dos intervalos y declarar expresamente cuál queda sin observar. En otro caso, dos proveedores podrían repetir el mismo informe. El alumno debe distinguir la cantidad de suscripciones de la cantidad de testimonios independientes.

La primera sección pasa de 28 a 42 de 71 y la tercera, de 10 a 14 de 46. GCTI suma 144 de 251. Quedan completas las comparaciones de las doce preguntas de requisitos y prioridades y las diez de evaluación de fuentes de la primera lección de la sección 3.

[Límites temporales en móvil](lectura-local/s1m5-review-390.png) · [Independencia de fuentes en escritorio](lectura-local/s3m1-review-1366.png).


## Security+ · Decisiones operativas y revisión de excepciones

La PR #238 superó los 28 recorridos previstos en producción. La siguiente revisión abarca once preguntas de sp4m1, sp4m5 y sp4m6. Quedan 27 de 85 correcciones genéricas en la sección 4. En el conjunto de Security+ se han sustituido 213 de las 306 iniciales. La puntuación base de CVSS sirve para comparar gravedad. Al priorizar, el alumno debe comprobar qué métricas se han incluido y valorar las consecuencias para el servicio. Otra pregunta le pide revisar una excepción seis meses después y averiguar qué ocurriría si el proveedor nunca publicase la actualización esperada.

[Plazos en tiempo real en móvil](lectura-local/sp4m1-review-390.png) · [Revisión de la excepción en escritorio](lectura-local/sp4m5-review-1366.png).


## Security+ · Conservar respuestas cuando se llena el almacenamiento

La PR #239 pasó los 21 recorridos previstos en producción. En la forma A del simulacro independiente se reprodujo además un problema de pérdida de trabajo. Tras fallar el guardado de una respuesta, marcar esa misma pregunta para revisarla hacía desaparecer la selección. Al disponer de espacio de nuevo, el simulacro guardaba la marca y cero respuestas.

La pestaña conserva ahora la respuesta y la marca juntas mientras falla la escritura. El alumno puede liberar espacio y pulsar «Reintentar guardado». Si la copia de partida ya cambió en otra pestaña, se protege la copia guardada y se ofrece acceso a «Mi cuaderno de Security+» para exportar. Importar una copia cuenta como práctica según las reglas existentes. El reloj sigue corriendo. El aviso del navegador al salir depende del navegador y no garantiza recuperar cambios si se cierra el proceso.

[Guardado pendiente en móvil](lectura-local/quota-security-390.png) · [Guardado pendiente en escritorio](lectura-local/quota-security-1366.png).


## Security+ · Volver a la misma pregunta

En la PR #240 pasaron los 70 recorridos en producción. Con el cambio siguiente, al recargar o volver a una evaluación independiente en curso se recupera la última pregunta visitada. El mensaje indica su número y recuerda que el reloj sigue corriendo. El alumno puede elegir otra desde «Navegar y revisar preguntas marcadas». Una nueva evaluación empieza por la primera pregunta. El marcador es local al navegador y se guarda por separado para cada forma y para la salida de fundamentos.

[Reanudación en móvil](lectura-local/position-security-390.png) · [Reanudación en escritorio](lectura-local/position-security-1366.png).


## Redes y ENS · Cómo comprobar una decisión de red

La PR #241 superó 77 recorridos en Pages. El siguiente lote añade 21 preguntas con comparaciones específicas. La primera sección pasa de 18 a 39 de 40. Encaminamiento y WAN y wifi alcanzan ocho de ocho cada una. En conmutación queda pendiente op1m3q7. El itinerario alcanza 169 de 264, frente a las 31 iniciales.

En el ejercicio de selección de ruta se propone eliminar primero las redes que no contienen el destino. Un /26 que empieza en 192 queda descartado para una dirección terminada en 150. Se puede practicar cambiando solo ese destino a 80 y comprobando por qué ahora gana el /24. En el caso de alimentación del punto de acceso se comparan los 22 W exigidos con la potencia disponible al final del cable. La corrección calcula el margen por equipo y recuerda comprobar el presupuesto del conjunto.

[Prefijos en móvil](lectura-local/op1m4-review-390.png) · [Potencia en escritorio](lectura-local/op1m5-review-1366.png).


## Redes y ENS · Aplicar la norma al caso concreto

En la PR #242 pasaron los 21 recorridos previstos en producción. La revisión de ENS amplía las explicaciones por alternativa de 38 a 55 preguntas de 56. El itinerario suma 186 de 264. En las lecciones de medidas y de organización se pueden comparar todas las respuestas.

En un sistema de categoría MEDIA con trazabilidad de nivel BAJO, el alumno debe localizar la T de la fila de registro de actividad y leer la columna correspondiente al nivel de esa dimensión. En el caso del informe de estado, la persona que aporta datos operativos y quien tiene atribuida la comunicación pueden ser distintas. También se aclara que el responsable de seguridad puede delegar el envío.

[Delegación del envío en móvil](lectura-local/op6m6-review-390.png) · [Refuerzos en escritorio](lectura-local/op6m3-review-1366.png).


## Servicios de red · Interpretar los datos antes de elegir

Tras los 21 recorridos satisfactorios de la PR #243 en producción, se revisaron 15 preguntas con 60 comparaciones. La sección de servicios pasa de 23 a 38 preguntas de 48 con explicación por alternativa. Redes y ENS suma 201 de 264 frente a las 31 iniciales.

En el ejercicio de syslog se reconstruye la prioridad a partir de los componentes propuestos. Por ejemplo, la facilidad 16 y la severidad 5 producirían 16 × 8 + 5 = 133. Para obtener 134 se necesita la severidad 6. El dígito que sigue al cierre del campo indica la versión. En DNS se explica cuándo omitir datos opcionales resulta suficiente y cuándo el resolutor necesita repetir la consulta por TCP.

[Prioridad de syslog en móvil](lectura-local/op3m6-review-390.png) · [Respuesta DNS en escritorio](lectura-local/op3m1-review-1366.png).


## Infraestructuras · Distinguir las cifras que pide el ejercicio

En producción la PR #244 superó los 28 recorridos previstos. La revisión de infraestructuras añade 20 preguntas con 80 comparaciones individuales. La segunda sección pasa de 20 a 40 de 40 y Redes y ENS alcanza 221 de 264 frente a las 31 iniciales.

En el ejercicio de tamaño de paquete se puede comprobar de dónde sale cada respuesta. El caso pide conservar el paquete IP interior. Los 20 octetos de la cabecera externa, los 8 de UDP y los 37 de ESP consumen 65 de los 1500 disponibles. Quedan 1435. Restar además otros 40 octetos daría una estimación de la carga útil de TCP, que respondería a una pregunta distinta. En el caso de campus, dos equipos redundantes pueden prestar servicio al mismo bloque y contar como una sola distribución.

[Cálculo en móvil](lectura-local/op2m2-review-390.png) · [Diseño de campus en escritorio](lectura-local/op2m1-review-1366.png).


## Balanceo y alta disponibilidad · Qué puede recuperar otra instancia

La PR #245 superó los 21 recorridos previstos en producción. La sección de balanceo pasa de 23 a 40 preguntas de 40 con explicación por alternativa. El itinerario alcanza 238 de 264 frente a las 31 iniciales.

Una cesta de compra sirve para separar dos problemas. La afinidad permite volver al servidor que atendió una visita. Si los artículos solo estaban en su memoria y ese servidor falla, alargar la duración de la cookie no recupera los datos. El ejercicio invita a comprobar qué información queda disponible para otra instancia. En el caso de quórum se comparan las dos posibles caídas de nodo y se explicita cuándo cuenta el voto del testigo.

[Estado de la aplicación en móvil](lectura-local/op4m3-review-390.png) · [Quórum en escritorio](lectura-local/op4m1-review-1366.png).


## Identidad · Distinguir la vigencia de la renovación

La PR #246 superó 35 recorridos en producción. La sección de identidad pasa de 26 a 38 preguntas de 40 con explicación por alternativa. Redes y ENS suma 250 de 264, frente a las 31 iniciales.

En el caso de Kerberos se propone dibujar dos plazos. Un ticket que dura diez horas no sigue siendo válido durante siete días por el hecho de que se pueda renovar en ese intervalo. En LDAP se distingue entre declarar un nombre y acreditar una identidad. El ejercicio de compatibilidad explica por qué el servidor devuelve un error de protocolo cuando no admite la versión solicitada.

[Representación de datos en móvil](lectura-local/op5m1-review-390.png) · [Plazos de Kerberos en escritorio](lectura-local/op5m3-review-1366.png).


## Recuperar un quiz de lección

En la PR #247 se verificaron los 35 recorridos de Redes en Pages. Antes del cambio siguiente, recargar un quiz en cualquiera de los tres itinerarios descartaba incluso la explicación que el alumno estaba leyendo. Ahora, al volver a ese quiz en la misma pestaña, se recuperan la pregunta, el orden de las alternativas, la confianza y la selección. Si ya se respondió, vuelve a aparecer la corrección con el foco y la respuesta bloqueada. Para descartar el intento se puede elegir «Empezar de nuevo» y confirmar. Los XP, las respuestas contabilizadas y el cuaderno se conservan.

El borrador termina al ver el resultado. No hay que contar con recuperarlo tras cerrar la pestaña, reiniciar el perfil o cambiar de dispositivo. Si las preguntas han cambiado, se inicia un intento compatible con el nuevo contenido. La función se limita al quiz de lección. Los exámenes cronometrados tienen sus propias reglas.

[Vista móvil](lectura-local/quiz-resume-390.png) · [Escritorio](lectura-local/quiz-resume-1366.png)


## Security+ · Qué permite concluir cada evidencia

Se completaron los 68 recorridos en Pages de la PR #248. En el siguiente lote se revisaron nueve preguntas de Operaciones. Al comparar opciones, el alumno puede distinguir entre conocer el volumen y conocer el contenido de una transferencia, interpretar una política de correo y decidir la entrega, o detectar un cambio y determinar cuándo ocurrió. Quedan 18 correcciones genéricas entre las 85 preguntas de la sección y 84 entre las 306 del itinerario.

[Correo en móvil](lectura-local/sp4m7-review-390.png) · [Volumen y contenido en escritorio](lectura-local/sp4m6-review-1366.png)


## GCTI · Alcance y retención de las fuentes

La PR #249 pasó los 21 recorridos previstos en Pages. El siguiente lote completa las doce preguntas de s1m6. Por ejemplo, si el periodo que se quiere estudiar abarca 125 días y la fuente más antigua solo conserva 90, faltan unos 35 días. La corrección señala a qué fuentes y fechas se puede aplicar la conclusión. Se explican también los límites de los contadores de tráfico, la correlación de registros y la diferencia entre la hora de un evento y la de su recepción.

GCTI alcanza 156 de 251 preguntas con razonamiento por alternativa. La primera sección pasa de 42 a 54 de 71. [Comparación en móvil](lectura-local/s1m6-review-390.png) · [Comparación en escritorio](lectura-local/s1m6-review-1366.png)


## Consultar una corrección después de varios días

Tras los siete recorridos publicados de s1m6, se reprodujo en los tres itinerarios un problema con la recuperación del quiz. Si el alumno volvía a ver una solución después de tres días y la repetía inmediatamente en el cuaderno, obtenía un acierto espaciado. Ahora ese acierto cuenta como práctica. Para que cuente como espaciado hay que dejar pasar al menos 24 horas desde la consulta y esperar la fecha de repaso. Se conserva cualquier acierto espaciado anterior.

La corrección recuperada incluye este recordatorio. Al revisar los resultados del quiz de lección, el cuaderno también tiene en cuenta las soluciones que entran en pantalla. Abrir la lista no aplaza todas las preguntas. Se mantienen los fallos, las notas, la calibración y los XP. La aplicación no puede saber si el alumno leyó la respuesta ni medir su recuerdo real.

[Corrección recuperada a 390 px](lectura-local/recall-390.png) · [Corrección a 1366 px](lectura-local/recall-1366.png)


## Redes y ENS · Políticas y protocolos de red

La PR #251 pasó 110 recorridos en Pages y el Sprint de 40 preguntas en blanco. La siguiente revisión completa ocho preguntas de servicios de red. Las nuevas comparaciones ayudan a distinguir el servicio que responde, el tramo de la conexión y la regla que se aplica. Por ejemplo, si cambia la VLAN de destino, cambia el identificador de grupo. El tipo de túnel permanece igual. Se precisa la política de SNMPv3 para que el alumno pueda descartar los algoritmos antiguos por un requisito explícito.

La sección pasa de 38 a 46 de 48 preguntas con desglose por alternativa. Redes y ENS alcanza 258 de 264. Se mantienen los identificadores, las 264 respuestas válidas y el orden original de las opciones.

[VLAN en móvil](lectura-local/op3m5-review-390.png) · [SNMPv3 en escritorio](lectura-local/op3m6-review-1366.png)


## Cabecera al abrir los exámenes

La PR #252 pasó 77 recorridos y el Sprint de 40 preguntas en Pages. El cambio siguiente evita medir dos veces la cabecera al abrir una pantalla. Si ocupa más de un cuarto de la altura disponible, se desplaza con la página para dejar sitio al contenido. Se comprobó el comportamiento al reducir la altura y ampliar el texto.

En 48 cargas instrumentadas de cada versión, las lecturas de altura pasaron de 96 a 48 y las que duraban al menos 50 ms de seis a cero. La comparación sin instrumentación abarca otros 48 pares por ruta. La variabilidad impide asegurar que los exámenes se abran antes. La auditoría recoge los controles con dos copias idénticas, las trazas resumidas y el detalle de las 912 cargas de las seis series. Los instrumentos de diagnóstico se limitan a las pruebas locales con perfiles ficticios.

[Examen en móvil](lectura-local/header-exam-390.png) · [Examen en escritorio](lectura-local/header-exam-1366.png)

## Recuperación de supuestos prácticos de Redes y ENS

En la PR #253 pasaron 119 recorridos en producción. Ahora puedes volver a una corrección pendiente de la práctica, incluso en la última fase. Si eliges «Empezar de nuevo» durante el intento, se pide confirmación. El simulacro indica cuánto tiempo queda antes de continuar. El reloj sigue corriendo fuera de la página.

[Corrección en móvil](lectura-local/case-practice-390.png) · [Simulacro en escritorio](lectura-local/case-exam-1366.png).

## Cuadernos de laboratorio y supuestos en varias pestañas

En la PR #254 pasaron 83 recorridos en producción. Si dos pestañas trabajan en un mismo cuaderno, la que detecte una copia más reciente avisa y mantiene sus cambios solo en memoria. Si el navegador se queda sin espacio, puedes liberarlo y pulsar «Reintentar guardado». Si el cuaderno es ilegible o su versión es desconocida, se conserva intacto. Mantén abierta la pestaña con cambios sin guardar. En los laboratorios puedes exportar el trabajo. En los supuestos puedes descargar el informe al terminar.

[Conflicto en móvil](lectura-local/case-conflict-390.png) · [Conflicto en escritorio](lectura-local/case-conflict-1366.png).

## Security+ · Proveedores, responsabilidad y soporte

La PR #255 superó 153 recorridos en Pages. El siguiente lote añade nueve correcciones con 36 explicaciones por alternativa. Distingue la confianza en un proveedor de la integridad del producto y la gestión de cuentas del alojamiento de una aplicación. Tanto el cuaderno como el quiz enlazan con el apartado correspondiente. Las correcciones genéricas de la sección 2 pasan de 48 a 39 sobre 60 y las del curso de 84 a 75 sobre 306.

[Procedencia del equipo en móvil](lectura-local/sp2m5-review-390.png) · [Fin del soporte en escritorio](lectura-local/sp2m4-review-1366.png).

## GCTI · Comparar hipótesis y revisar conclusiones

La PR #256 superó 28 recorridos en Pages. El siguiente lote añade seis correcciones de GCTI. Una pregunta pide elegir la observación que más justificaría revisar una decisión. Otra pregunta sobre la misma situación pide encontrar la excepción. Las explicaciones separan esos dos pasos y muestran cuándo varias observaciones podrían depender de la misma fuente. La cobertura llega a 162 de 251, con 55 de 71 en Fundamentos y 41 de 42 en Análisis.

[Revisar una agrupación en móvil](lectura-local/indicios-390.png) · [Comparar hipótesis en escritorio](lectura-local/hipotesis-1366.png).

## Exámenes de GCTI y Redes · Evitar salidas accidentales

La PR #257 pasó 42 recorridos en Pages. El cambio siguiente protege también Atrás y Adelante en el historial de la aplicación. Si cancelas, conservas la pregunta, la opción elegida y el tiempo que quede. Si aceptas, sales sin nota y la actividad de las respuestas confirmadas se registra una sola vez. No se guarda una copia del examen. Sigue siendo necesario terminarlo en la pestaña actual.

[Redes en móvil](lectura-local/history-opo-390.png) · [GCTI en escritorio](lectura-local/history-gcti-1366.png).

## Cuándo cuenta un acierto del simulacro como repaso espaciado

La PR #258 superó 91 recorridos en Pages. El siguiente cambio aplica las 24 horas y la fecha prevista al momento en que confirmaste la respuesta. Si respondes diez minutos antes de cumplir el plazo, entregar más tarde no convierte ese acierto en uno espaciado. Si vuelves días después a consultar las soluciones, el cuaderno aplaza el repaso de las preguntas que has vuelto a ver. Puedes practicar de inmediato. Ni consultar la solución ni reintentar en el cuaderno modifica tu nota.

[Resultado en móvil](lectura-local/exam-recall-opo-390.png) · [Resultado en escritorio](lectura-local/exam-recall-gcti-1366.png).


## Volver a una corrección abierta

La PR #259 superó los 105 recorridos previstos y el Sprint adicional en producción. También se comprobó el regreso al propio cuaderno. Si dejas una corrección abierta y vuelves días después a leer la solución, el plazo de 24 horas vuelve a empezar. Esto se aplica tanto al desplegable como a la explicación que sigue a una respuesta de la serie. Puedes reintentar en ese momento. El resultado se identifica como acierto de práctica.

[Repaso en móvil](lectura-local/return-feedback-390.png) · [Repaso en escritorio](lectura-local/return-feedback-1366.png).


## Security+ · Cómo interpretar una pista

La PR #260 superó 108 recorridos y un Sprint adicional en producción. La revisión de nueve preguntas de cinco lecciones de Security+ incorpora 36 explicaciones y enlaces a los apartados de estudio desde el quiz y el cuaderno. Por ejemplo, un mensaje que alude a tres compañeros pendientes aporta información sobre el grupo. Para hablar de escasez tendría que haber un recurso limitado. Las correcciones genéricas de la sección 2 pasan de 39 a 30 sobre 60. Quedan 66 en el conjunto de 306 preguntas.

[Presión del grupo en móvil](lectura-local/indicios-grupo-390.png) · [Contención en escritorio](lectura-local/indicios-zonas-1366.png).


## GCTI · Interpretar un indicador compartido

La PR #261 superó 35 recorridos en Pages. El siguiente lote añade ocho comparaciones en s3m5. El alumno puede distinguir la fecha de validez que comunica una fuente de una observación reciente, y dos informes independientes de dos copias de un mismo informe. La lección, la tarjeta fc315 y el glosario explican qué permite hacer una colección en TAXII 2.1. El ejemplo de STIX identifica la fecha ficticia del caso y usa la referencia publicada para TLP:AMBER+STRICT. La cobertura de la sección 3 sube de 14 a 22 sobre 46 y el total de GCTI de 162 a 170 sobre 251.

[Fuentes y duplicados en móvil](lectura-local/s3m5-review-390.png) · [Comparación en escritorio](lectura-local/s3m5-review-1366.png).
