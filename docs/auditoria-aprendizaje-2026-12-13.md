# Auditoría de Alertópolis · 13 de diciembre de 2026

Punto de partida [ac17cb36](https://github.com/llopez-s/ticourse/commit/ac17cb36). Muestreo de producción en Chromium con perfiles vacíos, sin vincular cuentas. Anchos en píxeles CSS. La prueba de escritorio recorrió inicio, sección 1, primera lección, quiz, simulacro y perfil. La prueba de repaso abrió una sesión, reveló la respuesta, marcó «Otra vez», calificó la siguiente como «Fácil» y recargó. Es una evaluación de interacción y código. No permite estimar retención, tasas de aprobado ni velocidad de usuarios reales.

## Qué conservar

- **Primer acceso.** El panel prerenderizado presenta la ciudad, el curso activo y el acceso a la prueba de nivel en GCTI. El selector permite cambiar de itinerario. El rombo, los colores y la jerarquía se conservan. En móvil la barra de navegación se desplaza horizontalmente dentro de su región.
- **Regreso.** El panel calcula la siguiente lección a partir de las completadas y convalidadas. La sección opcional sigue fuera de la ruta principal. Los controles intermedios obligatorios preceden al cierre de lección. El contador diario de cartas nuevas se comparte entre cursos, aunque el mazo visible depende del itinerario.
- **Certificación.** La lección observada empieza por objetivos, tiempo y un ejemplo. El quiz incluye confianza y la revisión ofrece justificación, con análisis de distractores cuando existe. El simulacro separa práctica breve y completa. Redes y ENS contempla respuestas en blanco y penalización. Mantener la diferencia entre prácticas, evidencia y puntuación oficial.
- **Arquitectura y privacidad.** Vite, React, catálogo generado y rutas diferidas. La clave histórica de Zustand y los datos de migración se mantienen. La sincronización opcional usa un Worker y los cuadernos locales tienen otro alcance. No se conectaron dispositivos ni se operó sobre perfiles reales. El reproductor de YouTube espera un clic. El reproductor local contempla errores, subtítulos y transcripción.
- **Publicación.** Pages usa una selección de archivos, Node 22, pruebas y compilación tras integrar en main. El lint no tiene script propio. El empaquetado incluye una limpieza de audio. Mantener el código de vídeo fuera de cambios rutinarios de interfaz.

## Lote de repaso y acceso

No se confirmó ningún P0. Esfuerzo relativo pequeño (P), medio (M) o grande (G). El riesgo alude a regresiones.

| Prioridad y problema | Evidencia previa | Cambio y beneficio | Esfuerzo / riesgo | Criterio de aceptación |
|---|---|---|---|---|
| P1 · foco perdido | Tras revelar y calificar, el elemento activo era BODY en los tres tamaños | Enfocar pregunta, respuesta y cierre, y devolver el foco al salir. Evita recorrer de nuevo la navegación | P / medio | Con Tab y Enter llegar a la primera valoración y después a la siguiente pregunta. Al salir, volver al inicio de sesión |
| P1 · cabecera cortada | A 768 px, documento de 785 px. El contador verde quedaba cortado | Reservar la barra gráfica y la etiqueta de búsqueda para pantallas grandes. Conservar XP, nombre accesible y contador. Permitir salto de línea | P / bajo | Sin desbordamiento de página en 360, 768 y 1366 px |
| P1 · calificación opaca | Ninguno de los cuatro botones mostraba el intervalo. «Otra vez» en 360 px apenas cabía | Anticipar la fecha relativa con la misma función pura que guarda el repaso. Dos columnas en móvil. Explicar el cupo compartido y pedir recuperar antes de revelar | P / bajo | En carta nueva mostrar esta sesión, mañana, mañana y en 3 días. Tras recargar, recuperar la fallada y excluir la fácil |
| P2 · fechas iguales | El comparador de vencimientos devolvía 1 incluso en empate | Respetar el orden del mazo en empates, sin alterar la prioridad de las vencidas | P / bajo | Prueba de empate con cupo cero y otra carta futura |
| P2 · descubrimiento incompleto | Título y descripción de inicio solo citaban dos cursos | Incluir Redes y ENS en título, descripción y descripción social. Preservar el aviso de independencia | P / bajo | Verificar metadatos del HTML publicado. Sin promesas de posicionamiento |

## Revisión después de la evaluación

P1 · En el motor común QuizEngine, la revisión de un sprint de Redes y ENS mostraba 40 de 40 preguntas, sin forma de aislar los fallos y las omisiones. El simulacro completo puede llegar a 100. El filtro opcional reduce el recorrido para estudiar los errores y conserva la vista completa por defecto. Se muestra si hay tanto aciertos como preguntas pendientes de repasar. Mantiene el número de la pregunta y comunica el estado en texto a lectores de pantalla. Esfuerzo medio y riesgo medio por compartir componente entre modos. El cálculo de notas, la aleatorización, el historial y los datos guardados no cambian.

### Prueba de aceptación repetible

1. Abrir Redes y ENS en un perfil temporal sin sincronizar. Iniciar un sprint. Dejar en blanco una de cada cinco y responder las demás. No debe aparecer la revisión hasta terminar.
2. En un resultado mixto, comprobar que se muestran las 40 explicaciones. Activar «Solo fallos y preguntas en blanco» con Espacio. El recuento debe coincidir con fallos más omisiones. Deben permanecer los ocho blancos, sus explicaciones y los números originales.
3. Volver a pulsar Espacio y comprobar las 40 explicaciones y la misma nota. Repetir a 360, 768 y 1366 px, sin desbordamiento de documento.
4. Reintentar un quiz hasta obtener un resultado perfecto. Deben conservarse las explicaciones sin ofrecer el filtro vacío.

### Seguimiento del despliegue anterior

La [PR 173](https://github.com/llopez-s/ticourse/pull/173) pasó [Actions y Pages](https://github.com/llopez-s/ticourse/actions/runs/49091502636). El recorrido publicado de tarjetas superó los tres anchos, la recarga y la recuperación del foco. A 390 px las portadas de f02 y sp4m7 se mostraron sin cargar iframes y se abrió la transcripción de f02. Una visita a sp4m7 mostró el aviso de recarga. Dos accesos posteriores cargaron bien. No se estableció la causa.

### Resultados del segundo lote

En la compilación local, los tres sprints mostraron respectivamente 32, 32 y 28 preguntas al filtrar, exactamente los fallos más ocho blancos de cada intento. Al desmarcar la casilla volvieron las 40. Son respuestas de prueba, sin valor como estadística de aprendizaje. Un segundo intento con ocho aciertos de ocho en el quiz de op1m1 mantuvo las explicaciones sin filtro. Las notificaciones temporales de XP pueden cubrir parte de la explicación al aparecer.

TypeScript y build correctos. Nueve pruebas de carga agotaron los cinco segundos locales. Al repetir las 50 suites con dos trabajadores de tipo thread y 60 segundos de margen por caso, pasaron 703 pruebas y se omitió una condicional de GCTI. La configuración de CI permanece intacta.

## Pendientes del primer muestreo

| Prioridad y evidencia | Propuesta y beneficio | Esfuerzo / riesgo | Cierre verificable |
|---|---|---|---|
| P2 · README y CLAUDE discrepan en cifras GCTI (27 y 28 lecciones) y Redes y ENS (33 y 32) | Acordar qué incluye cada total y generarlo desde el catálogo al publicar. Evitar cifras antiguas y diferenciar ampliaciones | M / bajo | Contrastar totales con el registro activo y comprobar la generación en CI |
| P2 · App protege carga de lecciones y supuestos con RouteLoadBoundary, otras rutas diferidas solo tienen Suspense | Simular interrupciones al cargar rutas secundarias y extender la recuperación donde falle. Evitar dejar al alumno sin una acción útil | M / medio | Fallo de carga controlado y recuperación tras recargar con progreso intacto |
| P2 · La ruta de tarjetas usa useTrack y el registro completo. El arranque del panel usa un catálogo reducido | Perfilar por separado mazos, glosario y contenido compartido antes de dividir paquetes. Reducir transferencia si se confirma el coste | M / medio | Comparar varias cargas frías del mismo build y probar enlaces directos en los tres cursos |
| P2 · El procedimiento audiovisual exige inspección manual a dos tamaños | En futuras grabaciones, adjuntar al control de escena las dos vistas y la revisión de subtítulos para ahorrar repetición | M / bajo | Una escena pendiente revisada a 800 y 480 px, con pasos y texto legibles, sin tocar grabaciones existentes |
| P2 · Los avisos temporales de XP se superponen a la revisión en las capturas | Evaluar su posición o agruparlos para facilitar la lectura | P / bajo | Tras un simulacro con varias recompensas debe poder leerse la primera explicación sin esperar |
| P3 · El panel calcula la lección pendiente por finalización | Evaluar con alumnos un regreso al último bloque leído, independiente de completar o convalidar. Acordar antes el alcance de persistencia | G / medio | Validar con usuarios el regreso en dos dispositivos y la política de borrado antes de publicar |

El [backlog actualizado](#backlog-y-criterios-de-cierre) recoge el estado de estas propuestas.

## Referencias y procedimiento

El [manual de Anki](https://docs.ankiweb.net/manual/studying) muestra la próxima revisión por respuesta. Aquí se usa el cálculo propio de Alertópolis. La [guía del IES](https://ies.ed.gov/ncee/WWC/PracticeGuide/1/Published) recomienda espaciar el estudio y practicar la recuperación. [Microsoft Learn](https://learn.microsoft.com/en-us/certifications/practice-assessments-for-microsoft-certifications) · [Pluralsight](https://help.pluralsight.com/hc/en-us/articles/42596595693972-Skill-IQ-suite-and-assessment-comparison) · [Quizlet](https://help.quizlet.com/hc/en-us/articles/360030986971-Studying-with-Learn) enlaza las explicaciones con material de estudio. Es una referencia para evaluar la revisión de fallos.

Para vídeos aún sin grabar rige [Voz y lectura](../video/engine/README.md#voz-y-lectura). Usar clarity, conservar music y empezar sin mix. Verificar texto efectivo de al menos 32 px y franja de subtítulos de 872 a 1046 px. No regenerar manifiestos, mezclas ni grabaciones publicadas. El muestreo no equivale a certificar sincronía audiovisual ni a revisar exhaustivamente bancos de preguntas. No se modificaron afirmaciones técnicas.

## Comprobaciones del primer lote

- npm run check en Windows con Node 26. Vitest registró 701 casos superados y uno omitido en 50 archivos. TypeScript y compilación correctos. Vite generó el paquete tracks de 4071,86 kB (1354,25 kB gzip). Es tamaño del artefacto, no tiempo de carga. El panel tiene su propia ruta de arranque.
- Chromium en 360, 768 y 1366 px. El ancho final coincidió con cada viewport, incluidos los 768 px que antes daban 785. Al revelar se enfocó el párrafo de respuesta y al avanzar el encabezado de pregunta. La primera valoración se alcanzó por Tab. Al recargar quedaron una pendiente y ocho nuevas. Salir devolvió el foco al botón de inicio.
- En producción también se muestrearon en 390 px Redes y ENS (primera lección, cartas y examen) y Security+ (recorrido, fundamentos, lección y cartas). El ensayo previo de revisión completó tres sprints de Redes y ENS con 40 respuestas por intento, ocho en blanco. La pantalla enumeró las 40 en los tres casos.

## Continuación de la auditoría · 13 de diciembre de 2026

La revisión partió de d23745d7 y del despliegue de la PR 174. El panel público devolvió HTTP 200 y [Actions confirmó la compilación y el despliegue](https://github.com/llopez-s/ticourse/actions/runs/49092966558).

| Perspectiva | Evidencia y decisión |
|---|---|
| Primera visita | Panel, edición activa, primer bloque y primera lección de GCTI, con objetivos antes del desarrollo. El panel prerenderizado conserva la marca y la ciudad, y ofrece un punto de partida explícito. |
| Inicio desde cero | El recorrido de Security+ ofrece fundamentos, teoría, vídeos y práctica por separado. Se abrió Fundamentos f02 y la lección sp1m1. A 390 px se abrió la transcripción de f02 y se eligió un capítulo de sp1m1 con Enter. El reproductor de YouTube aún no había creado un iframe en esos pasos. |
| Regreso | Las rutas de Flashcards y Perfil abrieron con el perfil temporal. Se añadió una prueba de recarga con una tarjeta calificada en cada itinerario. En Pages, un perfil temporal v1 con 4000 XP y cinco lecciones se migró a v4 con los mismos datos y ofreció continuar en s1m6. El panel tiene en cuenta las convalidaciones. |
| Certificación | Se abrieron el quiz de GCTI y el simulacro. Security+ tiene su propia preparación guiada. La información visible de SY0-801 aún hablaba de una fecha futura después de su publicación. |
| Oposiciones | Se abrieron el primer bloque, la lección op1m1 y el índice de supuestos. El itinerario separa normativa, práctica con expedientes y simulacro con penalización. En el supuesto op1s1, la recarga en Pages a 390 px conservó la respuesta escrita y el inicio del reloj. |
| Móvil | Trece rutas mostraron su título principal sin desbordamiento de documento a 320, 360, 390, 768, 1024, 1366 y 1920 px. La prueba de textos extremos reprodujo 1340 px de ancho de documento en una búsqueda a 320 px. |
| Accesibilidad | Se verificaron teclado, nombre accesible de enlaces móviles, recuperación del foco al borrar y contraste de los textos modificados. Falta una pasada con lector de pantalla en dispositivo y una revisión completa de WCAG 2.2 AA. |

### Backlog y criterios de cierre

No se observó pérdida de datos ni un P0 en el muestreo. El esfuerzo se expresa como pequeño, medio o grande.

| Prioridad y problema | Evidencia y personas afectadas | Cambio y beneficio esperado | Esfuerzo, riesgo y dependencias | Aceptación y estado |
|---|---|---|---|---|
| P1 · Teclado y desbordamiento en búsqueda | A 320 px, escribir «SIEM» produjo «SIM». Borrar desde teclado devolvía el foco a BODY. Una palabra de 200 caracteres ensanchaba el documento a 1130 px con fuentes externas bloqueadas. | Mantener la edición estable, preservar el enlace a la consulta, devolver el foco al campo y partir cadenas largas. | Medio, riesgo bajo. Historial de HashRouter y nombre de navegación. | Escribir la palabra completa, recargar, borrar con Enter, usar atrás y abrir resultados con teclado. Verificado en los tres itinerarios y siete anchos. La consulta extrema ocupa 320 px en un viewport de 320 px. |
| P1 · Escritura en Glosario | A 390 px con CPU ×6, el tecleo rápido perdía caracteres en ocho consultas. «DN y RDN» llegó a mostrar un espacio y una URL con «DN». Afecta a quien consulta definiciones escribiendo. | Actualizar el campo al teclear, sincronizarlo con la URL y restaurarlo desde el historial. Mostrar el recuento en singular para una coincidencia. | Pequeño, riesgo bajo. Historial de HashRouter y filtrado por itinerario. | La consulta completa devuelve «1 término». Abrir otro enlace y volver restaura la consulta y el resultado. Verificado en Chromium sobre la compilación, con 16 comprobaciones en Flashcards y Glosario. |
| P1 · Fallo de carga sin salida | Con la descarga de CardsPage interrumpida en producción, Chromium registró el fallo de importación y desapareció el elemento principal. Afecta a quien abre rutas diferidas con una conexión interrumpida o una caché anterior. | Conservar la navegación y mostrar la opción de recarga en la ruta afectada. | Pequeño, riesgo medio. Depende de la importación dinámica, el navegador y la clave de ruta de React. | Interrumpir Flashcards, comprobar el aviso y la navegación, restablecer la conexión y recargar por teclado. Verificado en la compilación local y en Pages para los tres itinerarios. La tarjeta calificada es idéntica antes y después del fallo. |
| P1 · Información de certificación vencida | El bloque SY0-801 y el README aún describían como previsto el lanzamiento de noviembre. Afecta a quien elige qué versión preparar. | Actualizar la fecha y enlazar los objetivos v2.0 publicados. | Pequeño, riesgo bajo. Fuentes de CompTIA y registros del curso. | Verificar fecha, formato y pesos contra fuentes oficiales. Fecha, formato y cinco pesos contrastados. Las 14 pruebas del bloque opcional pasan. |
| P2 · Paquete de estudio compartido | Flashcards y glosario descargaban el registro de unos 4,07 MB de JavaScript, con datos ajenos a esas vistas. Afecta a alumnos con red lenta y primeras visitas. | Cargar los mazos y glosarios en un módulo compartido más pequeño y conservar el orden y las claves de cada itinerario. | Medio, riesgo medio. Depende de importaciones y de que el catálogo use las mismas colecciones. | Medir ambos artefactos, comprobar peticiones de red en frío y probar repaso y glosario en los tres itinerarios. |
| P2 · Cifras de documentación divergentes | README y CLAUDE citaban recuentos distintos de GCTI, Security+ y Redes y ENS. Afecta a la presentación pública y al mantenimiento del catálogo. | Generar una tabla con las cifras activas y comprobarla en CI. | Pequeño, riesgo bajo. Depende de la proyección desde TypeScript y de esbuild, ya presente. | Un cambio en recuento debe fallar en la prueba hasta regenerar. Verificado con 28, 42, 7 y 33 lecciones en la tabla generada, y una prueba de deriva en CI. |
| P2 · Notificaciones sobre la corrección | En un sprint publicado de 40 preguntas a 390 px, tres avisos cubrieron parte de la segunda explicación. Afecta a lectura inmediata en móvil. | Mostrar las recompensas en el flujo de página al presentar las respuestas y llevar el foco a la nota. | Pequeño, riesgo medio. Motor común de recompensas. | Verificado en Chromium con el sprint de Redes y ENS a 390 px y con quizzes de GCTI a 320 px y Security+ a 1366 px. El sprint conserva sus ocho omisiones, el filtro y el historial tras recargar. |
| P2 · Control audiovisual previo | La inspección a 800 y 480 px requiere una revisión humana. Afecta al flujo de los próximos vídeos. | Reutilizar salidas del motor para revisar lectura y subtítulos de una escena pendiente. | Medio, riesgo bajo. Depende de identificar una escena sin grabar. | Revisar legibilidad y franja de subtítulos en ambas capturas antes de grabar. Generadas 16 vistas de 8 fotogramas de la escena pendiente examen-indice / s03-anatomia en Chromium. Las dos anchuras y el selector de la guía funcionan. Dos rótulos pasaron de 26 y 28 a 32 px en la fuente de la escena. El fotograma más denso conserva las etiquetas por encima de los subtítulos. Tres pruebas del motor aprobadas. |
| P2 · Descubrimiento de lecciones | El HTML devuelve 200 y tiene título, descripciones e imagen social. Las rutas por fragmento no son páginas independientes para el rastreo de Google. | Medir demanda de páginas públicas de entrada antes de cambiar el modelo de URL. | Medio, riesgo medio. Una decisión sobre arquitectura de publicación requiere consulta. | Proponer enlaces indexables con una prueba de rastreo, sin contar fragmentos como páginas. Pendiente. |
| P3 · Retomar lectura y repaso adaptativo | Actualmente «Continuar» usa la siguiente lección pendiente. Completar una lección, acertar una vez y acreditar dominio son señales distintas. | Probar si retomar desde un bloque o practicar una selección breve de fallos aporta más valor que la recomendación actual. | Grande, riesgo medio. Depende de observar a alumnos que regresan y de acordar persistencia antes de cambios sustanciales. | Validar en los tres itinerarios que el alumno entiende el motivo de la recomendación y llega al punto esperado sin perder control. Hipótesis pendiente de validación. |

### Decisiones pedagógicas y referencias

- Conservar preguntas de recuperación y seguimiento entre sesiones. IES recomienda espaciar el estudio, alternar ejemplos resueltos con práctica y usar cuestionarios para volver a recuperar el material. Brilliant aplica una progresión de conceptos, problemas y comprobaciones acumulativas. [IES What Works Clearinghouse](https://ies.ed.gov/ncee/wwc/PracticeGuide/1) · [Brilliant](https://brilliant.org/help/features/what-are-learning-paths/)
- La próxima fecha de repaso de Anki y la práctica de errores de Duolingo son referencias para ofrecer acciones específicas. Alertópolis ya anticipa intervalos y permite aislar fallos y blancos en una evaluación. Un repaso posterior de errores es una hipótesis distinta que necesita comprobar el valor de volver sobre esos conceptos. [Anki](https://docs.ankiweb.net/studying.html) · [Duolingo](https://blog.duolingo.com/guide-to-duolingo-practice-hub/)
- Khan Academy usa varios estados por habilidad. Microsoft Learn vincula la justificación de las respuestas con material adicional. Conviene mantener la separación entre cobertura, confianza, práctica y evidencia de examen, y comprobar que las recomendaciones tienen destinos útiles. Pluralsight distingue la colocación inicial de una evaluación de preparación, y Quizlet permite escoger un objetivo de repaso. [Khan Academy](https://support.khanacademy.org/hc/en-us/articles/115002552631-What-are-Course-and-Unit-Mastery) · [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/practice-assessments-for-microsoft-certifications) · [Pluralsight](https://help.pluralsight.com/hc/en-us/articles/42596595693972-Skill-IQ-suite-and-assessment-comparison) · [Quizlet](https://help.quizlet.com/hc/en-us/articles/360030986971-Studying-with-Learn)
- Las validaciones editoriales cubren muestras y referencias vigentes. Se consultaron las páginas oficiales de CompTIA y GIAC. Para normativa se conserva el dossier de fuentes primarias del itinerario Redes y ENS. La revisión de bancos completos, distractores, enlaces y exactitud de subtítulos requiere un muestreo adicional por bloque. [CompTIA Security+ V8](https://www.comptia.org/en-us/certifications/security/v8/) · [GIAC GCTI](https://www.giac.org/certifications/cyber-threat-intelligence-gcti)
- Los datos de rendimiento del navegador de laboratorio y el tamaño de paquetes permiten comparar builds en el mismo entorno. LCP, INP y CLS en usuarios reales requieren métricas de campo. Se mantienen GitHub Pages y HashRouter. [Core Web Vitals](https://web.dev/articles/vitals) · [Rastreo de URLs de Google Search](https://developers.google.com/search/docs/crawling-indexing/url-structure)

### Comparativa de rendimiento en laboratorio

| Medición | Antes | Después |
|---|---:|---:|
| Dependencia de contenido de Flashcards y Glosario, minificada | 4071,86 kB | 725,52 kB |
| La misma dependencia, gzip | 1354,25 kB | 249,85 kB |
| JavaScript decodificado al abrir Flashcards en frío | 4 443 762 bytes | 1 084 652 bytes |
| JavaScript decodificado al abrir Glosario en frío | 4 441 625 bytes | 1 082 771 bytes |
| Mediana hasta título visible, Flashcards | 11,28 s | 4,58 s |
| Mediana hasta título visible, Glosario | 12,42 s | 5,85 s |
| Mediana LCP de laboratorio, Flashcards | 10,46 s | 4,54 s |
| Mediana LCP de laboratorio, Glosario | 12,24 s | 5,67 s |

Para los tiempos se usó Chromium a 390 px en Redes y ENS, tres cargas frías por ruta y compilación, 1,6 Mbps de bajada, 150 ms de latencia, CPU ×4, gzip local y fuentes externas bloqueadas. Tras el cambio, el intervalo de tiempo hasta título visible fue 4,51–9,45 s para Flashcards y 4,60–10,40 s para Glosario. La transferencia es la comparación más estable. En 0,6 s de observación tras el render no hubo desplazamientos en esas muestras. La consulta pública de PageSpeed Insights devolvió 429. Quedan sin medir las métricas de campo y el INP.

La revisión detectó además un nombre distinguido LDAP en «DN y RDN» que empujaba el documento a 417 px en un viewport de 390 px con fuentes externas bloqueadas. El texto se conservó íntegro y el ancho pasó a 390 px. El glosario anuncia el recuento y muestra un estado vacío comprensible. En Pages se midieron 1 084 971 bytes decodificados para Flashcards y 1 083 090 para Glosario después de la división, con el mismo presupuesto de prueba.

### Muestra editorial y alcance

Las lecciones registradas contienen objetivos. Las 879 preguntas de quiz comprobadas contienen una explicación general. La normalización de mayúsculas y espacios no detectó opciones duplicadas en una pregunta. El dato de cobertura de explicaciones por opción fue 364/364 en Security+, 0/251 en GCTI y 0/264 en Redes y ENS. Las explicaciones generales pueden tratar los distractores. Añadir explicaciones puntuales requiere revisar primero una muestra de errores frecuentes. Fundamentos contiene 12 lecciones en su registro independiente. La muestra de TLS 1.3, DHCPv6 y ENS coincide con las referencias del curso. [RFC 9846](https://www.rfc-editor.org/info/rfc9846/) · [RFC 9915](https://www.rfc-editor.org/info/rfc9915/) · [Real Decreto 311/2022](https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191)

La revisión de SY0-801 distingue el material opcional y documenta la fecha que publica CompTIA. El vídeo de introducción conserva su mención al borrador consultado al grabar. Queda por contrastar el mapeo completo de los objetivos con cada lección opcional y ampliar el muestreo de distractores y recursos de los otros itinerarios.

### Próximas verificaciones

- P2 · Tomar una muestra del banco de GCTI y Redes y ENS por objetivo y dificultad. Registrar preguntas ambiguas, cobertura de distractores y ejemplos que requieren una explicación adicional.
- P2 · Medir las rutas de examen, quiz y búsqueda por separado. Estas rutas pueden seguir necesitando el registro de unos 3,35 MB. Verificar primero si la separación de catálogos evita peticiones y duplicación.
- P2 · Probar las tareas principales con un lector de pantalla en dispositivo y revisar la semántica y el contraste de componentes fuera de la muestra.
- P3 · Comparar reanudación, repaso de errores y sesiones breves con alumnos que regresen después de varios días. Verificar cuáles ayudan a encontrar una siguiente acción y cuáles solo añaden opciones.

### Verificación e integración

- TypeScript, build y 51 suites locales, con 704 pruebas aprobadas y una omisión condicional preexistente. El repositorio carece de un comando de lint. Pasaron también las tres pruebas específicas del control audiovisual.
- Recuperación de rutas en los tres itinerarios, búsqueda en siete tamaños, tarjetas y glosario con verificaciones de cola y persistencia, y corrección de simulacro con recarga. Se usaron perfiles temporales del navegador, sin vincular un código de sincronización.
- Recuperación de rutas [PR 175](https://github.com/llopez-s/ticourse/pull/175) y [Actions/Pages](https://github.com/llopez-s/ticourse/actions/runs/49098376505). Búsqueda y navegación [PR 176](https://github.com/llopez-s/ticourse/pull/176) y [Actions/Pages](https://github.com/llopez-s/ticourse/actions/runs/49099086311).
- Reducción de carga de Flashcards y Glosario [PR 177](https://github.com/llopez-s/ticourse/pull/177) y [Actions/Pages](https://github.com/llopez-s/ticourse/actions/runs/49100580774). Corrección de evaluaciones [PR 178](https://github.com/llopez-s/ticourse/pull/178) y [Actions/Pages](https://github.com/llopez-s/ticourse/actions/runs/49101087150).
- La publicación editorial de la [PR 179](https://github.com/llopez-s/ticourse/pull/179) se detuvo porque la prueba de fuentes rechazaba el PDF de CompTIA alojado en su CDN. La [PR 180](https://github.com/llopez-s/ticourse/pull/180) verifica las dos URLs oficiales exactas del bloque opcional. Se conservó la comprobación general del resto de recursos y [Actions volvió a desplegar correctamente](https://github.com/llopez-s/ticourse/actions/runs/49101700343).
- La escritura estable, el historial y el singular de Glosario se recogen en la [PR 181](https://github.com/llopez-s/ticourse/pull/181).

## Corrección por teclado · seguimiento desde d9f0c7c9

En Pages, a 320 px, al responder en QuizEngine el botón se transformaba en Siguiente y mantenía el foco después de la explicación. La opción válida dependía del color. Las preguntas inglesas heredaban el español. En Redes y ENS la revisión no enlazaba la lección por carecer de objectiveIds. Afecta a quien usa teclado, síntesis de voz o no distingue esos colores.

Aceptación y resultado local con scripts/check-quiz.cjs (Playwright externo, tras npm run build). Desde Continuar, abrir la sección desde la lección, entrar al quiz, elegir con Enter, tabular a Responder y pulsar Enter. El grupo enfocado tiene nombre de veredicto, descripción con explicación y, si falla, respuesta correcta escrita. Tab alcanza Siguiente, que enfoca la nueva pregunta. El resultado enfoca su título. Repasar identifica la pregunta y devuelve a la lección. Los textos del banco llevan en en GCTI y Security+ y es en Redes y ENS. No se revela la solución durante una prueba ciega.

21/21 combinaciones en Chromium temporal, primeros módulos de las tres pistas a 320, 360, 390, 768, 1024, 1366 y 1920 px. Sin desbordamiento en corrección, revisión y regreso. Perfil v3 con 87 en s2m1 conservado tras recargar junto a la nueva nota. Árbol accesible, atributos lang y foco DOM comprobados. Narrador está instalado en Windows pero el Chromium sin interfaz no ofrece sesión de voz interactiva. Queda oír pronunciación, pausas y navegación real en dispositivo. 704 pruebas pasan y una se omite. TypeScript y build correctos. Sin medición de retención ni cambios en vídeo o sincronización.

## Mapa del complemento · SY0-801 V8

[Objetivos de CompTIA, versión 2.0, pp. 4–23](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/efe4d00ab0b7980a594b83edf67db802/CompTIA_Security__SY0-801_Exam_Objectives__2.0_.pdf). M1–M7 corresponden a sp7m1–sp7m7. M1 orienta sobre las cinco ponderaciones y traslados. Una mención no acredita dominio. La última columna indica práctica adicional para quien prepare V8, fuera del alcance exigible al complemento. El SY0-701 mantiene sus propias pruebas.

| Objetivo | Lección y alcance observado | Qué falta o conviene distinguir |
|---|---|---|
|1.1|M1 principios, M2 tríada CIA|Comparar categorías de control|
|1.2|M7 gestión del cambio y fail forward|Elegir con evidencia entre continuar y revertir|
|1.3|M6 menciona cifrado y hash|Falta recorrido por soluciones criptográficas|
|2.1|M1 sitúa la priorización|Practicar valoración de amenazas|
|2.2|Sin desarrollo propio|Relacionar actores y motivaciones|
|2.3|M4 mensajes, navegador y señales|Ampliar a vectores físicos|
|2.4|M2 modelos, M5 código y repositorios|Añadir casos de sistemas sin soporte|
|2.5|M4 indicadores y caso QR|Comparar hipótesis ante un indicador aislado|
|2.6|M2 cubre los 13 términos del PDF|Distinguir riesgos del modelo y de la aplicación|
|3.1|M6 contexto arquitectónico|Comparar modelos de despliegue|
|3.2|M5 cuentas, M6 Zero Trust, SSE y gestión|Aplicar a un diseño con fallos|
|3.3|M6 roles, ciclo y tratamiento|El PDF enumera data transpose y operator sin definición unívoca. Las interpretaciones docentes son ejemplos|
|3.4|M6 copias, escalado y métricas|Practicar selección de sitios y redundancia|
|4.1|M1 reubicación, M5 controles de código|Ampliar a controles de red|
|4.2|Sin desarrollo propio|Inventario y retirada de activos|
|4.3|M7 identificación, prioridad e informes|Cerrar el ciclo con verificación|
|4.4|M3 anomalías, M4 señales|Comparar herramientas de monitorización|
|4.5|M5 passkeys y cuentas de emergencia|Distinguir de los aspectos arquitectónicos de 3.2|
|4.6|M3 automatización, límites e IA|Elegir resultados medibles por escenario|
|4.7|M7 negociación y notificación|La enumeración no obliga a negociar en todo incidente|
|4.8|M4 caso de investigación|Contrastar fuentes y artefactos independientes|
|5.1|Sin desarrollo propio|Distinguir artefactos de gobierno|
|5.2|Sin desarrollo propio|Ejercitar valoración y tratamiento de riesgo|
|5.3|Sin desarrollo propio|Evaluar terceros|
|5.4|M1 y M6 roles de datos|Separar responsabilidad de cumplimiento y custodia|
|5.5|M1 gap analysis, M7 fuentes y alcance|Diseñar una evaluación completa|
|5.6|M4 fraude por correo, M7 formación y métricas|Evaluar eficacia con casos comparables|

Reproducción y aceptación. Leer objetivos y comprobaciones de las siete lecciones y repasar tarjetas. Se mezclaban referencias a un borrador con el documento publicado. Se unifica la referencia en ambos idiomas salvo la advertencia histórica del vídeo. La regresión de sp7 comprueba el texto y las pruebas de aislamiento mantienen el bloque opcional. No se modificaron grabaciones.

Muestra intencional de inicio, sin atribuir tasas de fallo. GCTI s1m1q2 (GCTI-5, aplicación) distingue registro, recuento y juicio. s1m1q3 (GCTI-1, aplicación) ya explica la incertidumbre. Redes op1m1q1 (comprensión, capas) y q3 (cálculo, fragmentación) ya explican distractores. En op1m1q2 (aplicación, siguiente salto) faltaba explicar la opción que sustituye ambas direcciones. En Redes el nivel es valoración editorial. Se añaden cuatro razones distintas por pregunta en s1m1q2 y op1m1q2, accesibles en Comparar todas las opciones. Conservar respuesta e identificador. [RFC 1122 §3.3.1](https://www.rfc-editor.org/rfc/rfc1122#section-3.3.1) y [RFC 791 §3.1](https://www.rfc-editor.org/rfc/rfc791#section-3.1).

[PR 183](https://github.com/llopez-s/ticourse/pull/183) y [despliegue](https://github.com/llopez-s/ticourse/actions/runs/49104379288) correctos. Repetidos los 21 recorridos en Pages.
Resultado local del lote editorial. Siete lecciones abiertas a 320 px sin desbordamiento. Comparación de cuatro opciones, idioma y persistencia comprobados en los 21 recorridos. 705 pruebas aprobadas y una omitida con cuatro procesos tras un timeout local del índice imprimible. Build verificado sin vistas previas concurrentes.

## Carga fría y continuidad del quiz

[PR 184](https://github.com/llopez-s/ticourse/pull/184) y [Actions/Pages](https://github.com/llopez-s/ticourse/actions/runs/49105402076) correctos. En producción se abrieron las siete lecciones a 320 px y se repitió la revisión en las tres pistas a 320 y 390 px.

Al entrar directamente a un quiz se descargaban todas las lecciones, ayudas y bancos. Penaliza especialmente a quien usa datos móviles para practicar una sola lección. Criterio de aceptación para op1m1, menos de 500 000 bytes JS decodificados y sin tracks. Se proyecta cada banco al compilar y se abre bajo demanda con el manejo existente de espera y error. El coste de crear más ficheros en el build no se traslada a peticiones de otros quizzes en esa ruta.

Protocolo con scripts/measure-study.cjs y Playwright externo, Vite preview de producción antes (6c1465b9) y después, Chromium 390 × 844, Redes y ENS, tres contextos limpios por ruta, caché desactivada, CPU ×2, 8 Mbps de bajada, 50 ms de latencia y HTTPS externo bloqueado. Orden de la tabla repetido tres veces. Bytes transferSize de entradas JS, incluidos encabezados estimados por Chromium. Tiempo desde navegación hasta que Playwright confirma clic posible sin ejecutarlo en Sprint, primera opción o campo de búsqueda. Las dos rutas de control usan primer botón visible del contenido o campo. No comparar con los tiempos hasta título de diciembre medidos bajo otra limitación.

| Ruta | Bytes antes → después | ms antes | ms después | Mediana ms antes → después |
|---|---:|---|---|---:|
| /exam | 1 497 013 → 1 497 086 | 3893, 3197, 3571 | 4032, 4577, 2835 | 3571 → 4032 |
| /quiz/op1m1 | 1 495 299 → 139 527 | 3044, 3207, 3327 | 3313, 3260, 1669 | 3207 → 3260 |
| /search | 1 481 343 → 1 481 358 | 2938, 2884, 3422 | 3194, 2667, 2685 | 2938 → 2685 |
| /cards | 369 797 → 369 808 | 2014, 1889, 2387 | 3962, 1472, 1443 | 2014 → 1472 |
| /glossary | 369 223 → 369 234 | 4068, 3524, 3297 | 8865, 2424, 1237 | 3524 → 2424 |

Todas incluyen index, main y su página. Examen mantiene course, tracks, studyAids, objectives, QuizEngine, md, video-inventory y useTrack. Búsqueda mantiene useTrack, tracks, studyAids, objectives y lessonText. Quiz conserva QuizEngine, md y video-inventory, sustituye course, tracks, studyAids y objectives por quiz-op1m1. Las dos rutas de control solo añaden studyAids y quedan en 1 084 498 y 1 082 739 bytes decodificados. En el quiz, 4 500 418 → 432 892 decodificados. La transferencia cae un 90,7 %. La mediana de tiempo no mejora. Hay mucha dispersión incluso en los controles. Conviene repetir en un dispositivo estable antes de atribuir cambios de latencia. Examen incluye preguntas de varias lecciones y búsqueda indexa texto completo. Separar esas dependencias requiere validar muestreo y relevancia.

En las capturas a 320 y 390 px la explicación podía quedar parcialmente bajo el borde inferior. Ahora se desplaza al comienzo del texto con margen para la cabecera. La regresión mide la caja enfocada y exige verla completa si mide menos de 600 px de alto. Pasaron los 21 recorridos, TypeScript, build y 710 pruebas con una omitida. En las tres pistas se abrió el control del examen (Forma A en Security+), se buscó una cadena sin resultados, se abrió un quiz inexistente, se retuvo y abortó el JS del banco y se recuperó con Recargar conservando la nota antigua.

Queda validar en voz con lector de pantalla y con alumnos que regresen. No hay observaciones longitudinales para decidir si retomar el bloque o acortar sesiones de errores mejora el aprendizaje. En un piloto reversible, pedir localizar el pasaje abandonado y explicar de nuevo el fallo días después, medir tiempo, ayudas y acierto diferido antes de cambiar el panel.
Una segunda ejecución de control del presupuesto reprodujo los bytes y mostró todavía más variación temporal (hasta 10 346 ms en el quiz). No se ha mezclado con la serie inicial.

## Regreso móvil, corrección y carga por itinerario · 13 de diciembre

Base verificada en GitHub y en local, cfef0ff0, PR 185. No había PR posteriores al iniciar. Se usaron perfiles temporales de Chromium y datos inventados. Las observaciones de interacción son mecánicas. No hay un piloto humano ni una medida de retención.

### P1 · Regreso y continuidad

En Pages, a 360 × 800, se simuló la vuelta con almacenamiento v3, 150 XP, última actividad el día 7 y un 40 % en op1m1. El panel propone la primera lección pendiente, muestra misiones diarias y el progreso de sección. Al recargar op1m1 tras desplazarse 1200 px, la lectura volvió a 0 y quedó el 40 %. Consultar una lección completada mediante el enlace con bloque conservó la nota. El destino op1m1?block=6 llevó a 3033 px en esa sesión. La alternativa de volver al pasaje solo requiere una activación si se conserva el enlace. El panel no guarda esa posición al cambiar de pista. El porcentaje de sección, la mejor nota y el dominio del concepto miden cosas distintas.

El quiz común solo entrega al almacén módulo, porcentaje y combo. Tras cerrar su revisión, una nota no permite recuperar opciones falladas ni separar un error repetido de dos errores diferentes. El simulacro independiente sí conserva respuestas locales. No se modificaron el almacén, la sincronización ni las recompensas. Un prototipo HTML local aislado ensaya volver por enlace y responder dos preguntas de subredes. Tres activaciones en 992 ms a 360 px con un fallo y un acierto programados, sin intervención. No mide tiempo de lectura ni ayuda humana. En el flujo anterior es imposible reconstruir ese par a partir de la nota. Antes de publicar, probar en orden contrabalanceado localizar el párrafo, explicar el fallo sin pistas, volver a la lección y resolver un caso distinto días después. Registrar segundos, acciones, equivocaciones y ayudas. Acordar qué persistir y cuándo caduca un marcador.

### P1 · Accesibilidad

En la forma A independiente, empezar y avanzar con Intro hasta el segundo PBQ. Antes, a 320/360/390 el documento ocupaba 1115 px, a 768/1024 ocupaba 1387 y a 1366 ocupaba 1494. A 1920 cabía. El foco quedaba en el botón y el grupo en inglés heredaba español. El mínimo intrínseco del fieldset impedía encoger los controles. Ahora el texto se ajusta, el bloque preformateado conserva desplazamiento local por teclado y el foco sigue la leyenda al cambiar de elemento sin reiniciarse con cada actualización del reloj. En los siete anchos, documento igual al viewport y leyenda en inglés a 96 px. La revisión sigue en español. Axe no detectó el fallo de idioma ni el desbordamiento a 320. En escritorio se detectó una discrepancia entre nombre accesible y texto del enlace del panel. Se conserva el texto visible en el nombre.

A 360 px axe detectó 4,13:1 en duración y XP de lab1a, spl1a, opl1a y op1s1, y en la guía de ordenación de lab1a. Tras subir luminosidad y tamaño, cero infracciones en las cuatro entradas. Al duplicar el tamaño de letra raíz, el ancho anterior fue 361 px en las cuatro. Esta prueba no equivale al zoom nativo. Se inspeccionó el árbol de Chromium y se automatizó el teclado, sin una sesión auditiva con NVDA o Narrador. Quedan pronunciación real, orden de anuncios con voz, ampliación nativa, gestos y posibles solapamientos durante todas las notificaciones. No se declara conformidad WCAG.

### P1 · Explicaciones

Se comparó el banco anterior con el editado excluyendo únicamente choiceExplanations. Coinciden los demás campos de las 879 preguntas, incluidas opciones y claves. Cobertura de comentarios separados por alternativa, distinta de la explicación general que ya existía en todas.

| Itinerario | Antes | Después | Selección intencional |
|---|---:|---:|---|
| GCTI | 1/251 | 31/251 | 10 de dirección y requisitos, 3 de fuentes e intercambio, 9 de sesgos y análisis, 8 de comunicación y medida |
| Redes y ENS | 1/264 | 31/264 | 8 de capas, direccionamiento y encaminamiento, 2 de VPN, 10 de servicios, 2 de disponibilidad y 8 del ENS |
| Security+ | 364/364 | 364/364 | 308 usaban una frase genérica en distractores, ahora 306. Se revisaron sp1m1q1, sp3m1q1 y sp7m1q1. Las dos primeras recibieron razones propias |

IDs en src/data/feedback.test.ts. Dificultad editorial, no empírica. Nivel básico para reconocer categorías, protocolos y artículos, medio para aplicar reglas a decisiones, tiempos y máscaras, alto para contrastar hipótesis y separar premisas y pruebas. En GCTI S1 hay cinco de comprensión, cuatro de aplicación y una de análisis, con objetivos GCTI-1, 3 y 5. En el resto se usó el objetivo de lección donde faltan metadatos. En Redes se incluyeron tanto cálculo como casos normativos. Revisar la ambigüedad entre función preventiva y uso compensatorio en sp1m1q1 y entre sintaxis válida y canónica en op1m2q4. Se explica el criterio decisivo. Los absolutos de s5m5q3 son pistas fáciles. Se conservan las opciones por compatibilidad. Las nuevas razones nombran conceptos o valores y evitan letras de opción. La asociación correcta de TCP 853 tiene regresión propia. Se espera que el alumno pueda explicar la diferencia, pendiente de comprobar.

Fuentes de contraste para la muestra: [ciclo de inteligencia](https://www.intelligence.gov/how-the-ic-works), [técnicas analíticas](https://www.cia.gov/resources/csi/static/Tradecraft-Primer-apr09.pdf), [FIRST TLP](https://www.first.org/tlp/), [ENS consolidado](https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191), [servidores raíz](https://root-servers.org/), [responsabilidad compartida](https://aws.amazon.com/compliance/shared-responsibility-model/) y RFC [1878](https://www.rfc-editor.org/rfc/rfc1878), [5952](https://www.rfc-editor.org/rfc/rfc5952), [1812](https://www.rfc-editor.org/rfc/rfc1812), [3032](https://www.rfc-editor.org/rfc/rfc3032), [4364](https://www.rfc-editor.org/rfc/rfc4364), [1034](https://www.rfc-editor.org/rfc/rfc1034), [4033](https://www.rfc-editor.org/rfc/rfc4033), [7858](https://www.rfc-editor.org/rfc/rfc7858), [2131](https://www.rfc-editor.org/rfc/rfc2131), [2132](https://www.rfc-editor.org/rfc/rfc2132), [5905](https://www.rfc-editor.org/rfc/rfc5905), [9110](https://www.rfc-editor.org/rfc/rfc9110), [9112](https://www.rfc-editor.org/rfc/rfc9112).

### P2 · Complemento y orientación

[CompTIA V8](https://www.comptia.org/en-us/certifications/security/v8/) mantiene el lanzamiento el 17 de noviembre de 2026 y [V7](https://www.comptia.org/en-us/certifications/security/v7/) la retirada el 11 de junio de 2027 en inglés y 13 de agosto en español, japonés, portugués y tailandés. El PDF localizado sigue siendo la versión 2.0 enlazada en la matriz anterior. Sin cambio de examen base. En las siete lecciones hay 56 preguntas, 73 tarjetas y 102 términos. Los recuentos no certifican equivalencia entre recursos.

- Cubierto para orientación, el cambio de pesos y ubicación de mitigación. M1 añade un caso para elegir entre evaluar una brecha (5.5) e intervenir (4.1), en consonancia con sp7m1q1.
- Parcial, M2–M3 sobre IA y operaciones, M4 sobre interpretación de señales y M5–M6 sobre acceso y datos. Sigue pendiente práctica de transferencia a escenarios distintos.
- Mencionado, el diseño completo de la evaluación a partir de M1 y M7. Pendiente comprobar cada pareja de tarjeta y entrada de glosario.
- Ausente como desarrollo propio del complemento, 5.1–5.3 según la matriz. No se amplía a un segundo curso.

### P2 · Rendimiento reproducible

ExamPage importaba course y useTrack, SearchPage importaba useTrack. Ambos caminos acababan en TRACKS. Al compilar se seleccionan los datos por pista. El simulacro conserva los mismos pesos, bancos y orden de selección con semilla y Security+ sigue su ruta independiente. Búsqueda conserva texto, pesos y destino de cada campo sin duplicar la normalización en la descarga. El índice normalizado sigue construyéndose al consultar. Se validaron igualdad de resultados, extractos y destinos en ocho consultas por pista y sorteos completos y cortos con dos semillas. Se interrumpieron las cinco importaciones a 320 px y se recuperó la nota anterior al recargar. Scripts check-study.cjs, check-assessment.cjs, check-practice.cjs y check-quiz.cjs con Playwright externo, axe-core para los dos de accesibilidad y CH para el ejecutable.

Para repetir, compilar cfef0ff0 y la versión de estudio en directorios separados y ejecutar `node scripts/measure-study.cjs ruta-anterior dist`. Chromium 390 × 844, Redes y ENS, CPU ×2, 8 Mbps de bajada, latencia 50 ms, sin caché ni HTTPS externo. Cinco pares por ruta, invirtiendo el orden de compilaciones en las rondas pares. Serie completa posterior a la edición de contenido y anterior al ajuste final de contraste y nombre del enlace lateral. Se descartó la serie interrumpida por una compilación. Los bytes y el número de solicitudes JS fueron constantes por grupo. Tiempos en ms como mediana / p75 por rango más próximo / mínimo–máximo. Control disponible mediante clic de prueba. Primera interacción desde el inicio de la acción hasta dos frames tras abrir Sprint, encontrar DNS en el texto o pulsar el primer control de quiz o tarjetas. Incluye Playwright y variación de carga de la máquina. No equivale al INP.

| Ruta | Serie | Transferencia JS B | Decodificado B | Peticiones JS | Control ms | Interacción ms |
|---|---|---:|---:|---:|---|---|
| exam | antes | 1497086 | 4504697 | 11 | 4176 / 5077 / 2860–7251 | 584 / 857 / 274–879 |
| exam | después | 273532 | 874757 | 7 | 2730 / 3431 / 2499–5005 | 600 / 625 / 424–757 |
| search | antes | 1481358 | 4441274 | 8 | 4994 / 5101 / 4086–6930 | 1411 / 1818 / 954–2380 |
| search | después | 459592 | 1558851 | 5 | 4911 / 5768 / 2886–5954 | 1781 / 2046 / 1077–2168 |
| quiz/op1m1 | antes | 139527 | 432892 | 7 | 3536 / 3558 / 2941–5557 | 274 / 339 / 154–387 |
| quiz/op1m1 | después | 139672 | 433228 | 7 | 3335 / 3591 / 2971–4849 | 288 / 310 / 142–500 |
| cards | antes | 369808 | 1084498 | 4 | 4296 / 5032 / 3337–5592 | 557 / 587 / 369–631 |
| cards | después | 369789 | 1084403 | 4 | 4117 / 5231 / 2885–5861 | 470 / 576 / 208–602 |
| glossary | antes | 369234 | 1082739 | 4 | 5735 / 5856 / 5171–8417 | 546 / 631 / 366–895 |
| glossary | después | 369211 | 1082644 | 4 | 5357 / 5839 / 4896–9237 | 614 / 656 / 354–752 |

El examen deja de descargar course, tracks, studyAids, objectives y useTrack. Mantiene QuizEngine, md y video-inventory y añade el banco activo. Búsqueda mantiene lessonText y sustituye los datos de las tres pistas por el texto de una. Transferencia −81,7 % y −69,0 % respectivamente. La mediana de la primera búsqueda aumentó 370 ms y el p75 de disponibilidad subió 667 ms. No se puede afirmar que buscar sea más rápido. Se respetaron los límites decodificados de 500 000 B para quiz y 1 100 000 B para tarjetas y glosario. Los índices más grandes siguen provocando un aviso de tamaño de Vite.

### Verificación y siguientes pasos

[PR 186](https://github.com/llopez-s/ticourse/pull/186). Lotes [accesibilidad](https://github.com/llopez-s/ticourse/commit/da29268e), [correcciones](https://github.com/llopez-s/ticourse/commit/f982491a) y [rendimiento](https://github.com/llopez-s/ticourse/commit/5613e1a2). TypeScript y build correctos. 718 pruebas aprobadas y una omitida en 53 ficheros. 21 recorridos del quiz y 42 entradas de examen y búsqueda, con datos v3 y recarga. Comprobados 275 archivos de public/videos frente a dist/videos, 121 222 599 bytes idénticos, excluidos los WAV de producción audiovisual que el build retira. No se editó ninguna escena. Sin cambios en seguimiento, alojamiento ni sincronización.

1. P1. Validación con voz, ampliación nativa y usuarios que regresan. Incluir convalidaciones, cambios de pista, progreso de varios días y mensajes superpuestos.
2. P1. Priorizar entre las 306 preguntas de Security+ con distractores genéricos mediante revisión experta. Ampliar objetivos de GCTI y Redes que quedaron fuera de la muestra.
3. P2. Perfilar normalización y primera búsqueda con dispositivos estables y consultas más variadas, preservando la relevancia y los enlaces.
4. P2. Completar la trazabilidad por objetivo y recurso de V8. Mantener el aviso histórico de la introducción.

### P1 · Seguimiento visual de la barra de evaluación

Tras el [despliegue de la PR 186](https://github.com/llopez-s/ticourse/actions/runs/49111300909), se repitieron 42 entradas en búsqueda y examen y las cuatro verificaciones de contraste de prácticas en Pages. A 390 px, tras consultar op1m1 completada con op1m2 convalidada, cambiar a GCTI, volver a Redes, recargar y navegar atrás, quedaron la nota del 40 %, la finalización y la convalidación. El panel dirigió a op1m3.

La prueba geométrica inicial era insuficiente. La leyenda a 96 px seguía debajo del reloj a 320 y 1366 px. Se mide el alto real de cabecera y barra al cambiar de tamaño y se reserva espacio para desplazar el foco. Si entre ambas ocupan la mitad de la ventana o más, el reloj deja de fijarse. Al salir se restaura el margen de desplazamiento previo. La regresión usa elementFromPoint sobre la primera línea, el botón de marcar y el reloj. Los tres quedaron descubiertos en las siete anchuras, con la leyenda a 285 px en 320 y 360, 257 en 390 y 179 en los otros cuatro tamaños. También se completaron los 21 recorridos de quiz en Pages tras la PR 186. Sin infracciones de axe en 320 y 1366. TypeScript y build correctos, 718 pruebas aprobadas y una omitida. Esta comprobación cubre el segundo PBQ de la forma A. La lectura con voz sigue pendiente.

[PR 187](https://github.com/llopez-s/ticourse/pull/187) y [Actions/Pages](https://github.com/llopez-s/ticourse/actions/runs/49112421954) correctos. En producción se reprodujeron las siete posiciones finales y la visibilidad de los tres elementos. Las mediciones de JS de la tabla corresponden a la separación por itinerario previa a esta corrección de interfaz.

## Recuperación local · seguimiento desde 5820e774

En Chromium con perfil temporal, la lección op1m1 en Pages pasó de 1800 px a 0 al recargar. Solo existía la clave de progreso. La consulta del prototipo volver.html sugiere separar la vuelta a la lectura de la práctica inmediata.

Se conserva la siguiente lección obligatoria sin completar ni convalidar. Cuando tiene marca, la acción principal lleva al bloque. Otra lectura abierta se ofrece aparte. Entrar desde la sección o recargar una ruta normal mantiene accesibles el inicio y los objetivos con un botón para retomar. Los destinos de bloque y vídeo tienen prioridad. Los checkpoints no se restauran. El porcentaje sigue promediando secciones y ponderando lectura, mejores quizzes, laboratorios y jefes con pesos 40/30/15/15, reajustados según disponibilidad. Las convalidaciones aportan lectura y nota. Es una medida acumulada.

La clave alertopolis-reading-v1 por itinerario admite hasta 150 marcas y 64 000 caracteres. Se identifica contenido por huella y encabezado, con preferencia por el duplicado más próximo. Si ambos desaparecen, se vuelve al inicio. Hay 450 ms de espera y vaciado al ocultar o abandonar. Un cierre forzado antes de escribir puede perder el último salto. Se filtra por generación de reinicio. Sin sincronización ni exportación de marcas. Se ignoran registros incompatibles sin sustituirlos. Para revertir, basta retirar las claves nuevas. No se toca intelforge-v1.

Procedimiento de aceptación con Playwright externo en NODE_PATH y Chromium en CH. Ejecutar node scripts/check-reading.cjs tras compilar y repetir con la URL publicada. En cada pista y anchura se inicia un perfil ficticio v3, se desplaza la lectura, se recarga, se cambia el tamaño y se retoma con teclado y desde el panel. Se comprueba el bloque enfocado con elementFromPoint, la anchura del documento, el reinicio y la conservación de una nota previa del 87 %. La primera prueba de 320 px detectó que el salto programático avanzaba una marca de GCTI. Se desactiva la captura durante el salto hasta la siguiente interacción.

La línea base con cuatro procesos dio 718 pruebas aprobadas y una omitida. Durante la verificación hubo tiempos de espera de cinco segundos en pruebas de carga. El límite ampliado solo se aplica a la ejecución local. El build compara con los originales mediante SHA-256 en una comprobación separada de 275 recursos publicados (121 222 599 bytes), excluidos WAV de producción. No se modifican escenas ni audios.

Capturas locales de [móvil](lectura-local/reading-390.png) y [escritorio](lectura-local/reading-1366.png).
Verificación local del lote de lectura con dos procesos y un límite de 60 s por prueba. 725 aprobadas y una omitida, TypeScript y compilación correctos. Pasaron los 21 recorridos locales.

## Cuaderno y repaso breve

La [PR 189](https://github.com/llopez-s/ticourse/pull/189) se integró en [0f797b79](https://github.com/llopez-s/ticourse/commit/0f797b79). [Actions y Pages](https://github.com/llopez-s/ticourse/actions/runs/49122289551) terminaron y se repitieron correctamente en producción los 21 recorridos de lectura. En esa versión se confirmó un fallo en el quiz de GCTI, se recargó y desapareció su corrección. Solo se observó la clave del perfil.

### Decisiones

- Se registran las respuestas confirmadas de quizzes de lecciones en las tres pistas. El examen común de GCTI y Redes escribe al terminar, incluidas las preguntas sin responder. Los simulacros independientes de Security+, las pruebas de nivel, los checkpoints y los jefes quedan fuera. No se infieren errores de notas previas.
- El cuaderno recupera la última elección equivocada o en blanco, con contadores separados. Guarda el índice original, el ID y una huella de enunciado, opciones y clave. Si cambia la huella se omite la corrección. Las preguntas de examen sin lección propia enlazan al dominio cuando existe. Los errores recurrentes son preguntas con dos o más fallos y se pueden filtrar por sección y lección. No se infiere que dos enunciados diferentes midan el mismo concepto.
- El repaso permite una pregunta concreta y grupos de hasta tres, cinco o diez. La respuesta se confirma al elegir. El resumen conserva el enunciado, el dominio y el acceso al contenido. No acredita XP, rachas ni mejoras en el perfil. Una recarga conserva los intentos confirmados y descarta la sesión en curso.
- Se reutiliza review de las tarjetas con estados separados. Un fallo reinicia la secuencia. Se cuentan aciertos espaciados solo al cumplirse tanto el vencimiento como 24 horas desde el último intento o consulta de la corrección en el cuaderno. Se sale de pendientes con dos aciertos espaciados. Es un criterio operativo para ordenar el repaso, sin evidencia de dominio real. Ver una explicación fuera del cuaderno no se rastrea.
- alertopolis-errors-v1 por itinerario admite 400 preguntas y 200 000 caracteres. Se retienen los errores más recientes. Se ignoran generaciones anteriores al restablecimiento del perfil. Sin sincronización, exportación ni fusión entre pestañas. Al deshabilitar el almacenamiento, agotar la cuota o encontrar un registro incompatible, se avisa sin reemplazarlo. Borrar las claves del cuaderno elimina solo este historial.
- Reproducir con node scripts/check-notebook.cjs y repetir pasando la URL de Pages. El primer recorrido reveló una carga que no terminaba. Se sustituyó la creación de un componente diferido durante el render por una carga cancelable al cambiar de itinerario, con reintento explícito. La inspección visual motivó corregir los singulares y añadir una aserción.

### Auditoría del banco compilado

Ejecutar node scripts/audit-feedback.mjs dist tras compilar. Comprueba ID repetido, opción correcta ausente, alternativas idénticas y correcciones ausentes dentro de listas o vacías. Heurísticas separadas para campos de objetivo ausentes, posiciones, longitud, circularidad, referencias de lección por prefijo, distribución y similitud por trigramas. Los avisos requieren lectura humana y pueden solaparse. El script no verifica la validez conceptual de un objetivo ni todos los destinos de enlaces.

| Sección | Con explicación por alternativa / total | Con frase genérica |
|---|---:|---:|
| GCTI 1 | 11/71 | 0 |
| GCTI 2 | 0/50 | 0 |
| GCTI 3 | 3/46 | 0 |
| GCTI 4 | 9/42 | 0 |
| GCTI 5 | 8/42 | 0 |
| Redes 1 | 9/40 | 0 |
| Redes 2 | 2/40 | 0 |
| Redes 3 | 10/48 | 0 |
| Redes 4 | 2/40 | 0 |
| Redes 5 | 0/40 | 0 |
| Redes 6 | 8/56 | 0 |
| Security+ 1 | 51/51 | 50 |
| Security+ 2 | 60/60 | 60 |
| Security+ 3 | 53/53 | 52 |
| Security+ 4 | 85/85 | 85 |
| Security+ 5 | 59/59 | 59 |
| Complemento 801 | 56/56 | 0 |

Cobertura inicial y final iguales en este lote. Sin errores deterministas. 500 preguntas sin objetivo explícito, 17 alertas de longitud y cuatro distribuciones sesgadas antes de barajar. Las 918 coincidencias de posible circularidad son fragmentos, no preguntas distintas. Queda la revisión editorial.

La [ficha oficial de V8](https://www.comptia.org/en-us/certifications/security/v8/) indica lanzamiento el 17 de noviembre de 2026. El [documento de objetivos](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/efe4d00ab0b7980a594b83edf67db802/CompTIA_Security__SY0-801_Exam_Objectives__2.0_.pdf) consultado es versión 2.0. Al revisar 5.1 a 5.3 hay que distinguir las normas y procedimientos, el análisis de riesgo con su responsable y el seguimiento contractual de terceros. La mera aparición del término riesgo en operaciones no acredita cobertura de estos objetivos.

Verificación local con 730 pruebas aprobadas y una omitida, TypeScript y compilación correctos. Los 21 recorridos probaron recarga, corrección, acierto inmediato, respuesta en blanco y conservación de las métricas. El Sprint de Redes mantuvo el cuaderno vacío hasta finalizar con 40 en blanco y permitió repasar tres. Sin diferencias en los 275 recursos audiovisuales. Capturas de [móvil](lectura-local/notes-390.png) y [escritorio](lectura-local/notes-1366.png).

## Preparación de búsqueda y comparación reproducible

[PR 190](https://github.com/llopez-s/ticourse/pull/190) integrada en [dfd7e27e](https://github.com/llopez-s/ticourse/commit/dfd7e27e). [Actions y Pages](https://github.com/llopez-s/ticourse/actions/runs/49124127122) correctos. En producción se repitieron los 21 recorridos del cuaderno y el Sprint de 40 en blanco con sesión de tres.

El primer uso normalizaba 2348 campos de Redes en el hilo principal, unía sus textos, filtraba términos, calculaba pesos, preparaba extractos y ordenaba. La interfaz monta todas las coincidencias. En Chromium CPU ×2, nueve índices nuevos con DNS dieron 39 resultados y una mediana de 101 ms frente a 2 ms al repetir la misma consulta sin interfaz (scripts/profile-index.cjs). Esta diferencia incluye cachés de extractos, candidatos y calentamiento. No identifica por sí sola el origen de los 370 ms de otra serie histórica.

Se adelanta parte del trabajo en intervalos de unos 4 ms con pausas de 8 ms, comprobando el presupuesto tras cada fila. Al consultar se completa lo pendiente en orden. Se cancela la preparación al salir. Se mantiene la caché del filtro anterior y de extractos por contenido. Sin trabajador adicional ni duplicación del texto normalizado descargado. Hay pruebas de equivalencia de todos los resultados en frío, a mitad de preparación y con índice listo. La disponibilidad inicial y las consultas posteriores requieren seguimiento.

### Comparación 5820e774 frente al lote de búsqueda sobre dfd7e27e

Builds de producción en directorios separados con las mismas dependencias. Chromium a 390 × 844, CPU ×2, 8 Mbps y 50 ms de latencia, caché desactivada y perfil temporal de Redes. Sin pruebas ni compilaciones de TICourse simultáneas. Ocho pares y cuatro adicionales por dispersión, orden invertido en vueltas pares. Fijar ROUNDS en 12 y ejecutar node scripts/measure-study.cjs ruta-base/dist dist con Playwright en NODE_PATH y CH apuntando a Chromium. Redirigir la salida a un archivo y pasarlo a node scripts/summarize-study.mjs. [Serie original](lectura-local/mediciones.jsonl).

Tiempos en ms como mediana / p75 / mínimo–máximo / rango intercuartílico. JS cuenta peticiones hasta la disponibilidad por clic de prueba. Primera acción hasta dos frames tras Sprint, DNS o primer botón de quiz o tarjetas. Segunda acción con otra opción, Mostrar respuesta o TCP. Última columna con suma de duraciones de tareas largas observadas desde la navegación hasta la segunda acción. Incluye Playwright y variaciones del equipo. No es INP.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam | Base | 12 | 273520 | 874774 | 7 | 2800/2988/2211–3249/707 | 401.5/442/208–542/100 | 122/143/93–196/43 | 799/982/469–1015/257 |
| exam | Nueva | 12 | 275544 | 879416 | 8 | 2528/2652/1780–3084/226 | 399.5/411/260–536/72 | 127/130/99–255/18 | 727.5/792/465–907/213 |
| quiz/op1m1 | Base | 12 | 139662 | 433245 | 7 | 2505.5/2843/1737–3006/604 | 149.5/155/113–225/14 | 144.5/178/113–321/48 | 517/532/266–911/199 |
| quiz/op1m1 | Nueva | 12 | 141555 | 437892 | 8 | 2675.5/2825/1813–3244/429 | 158/171/107–576/35 | 149/162/98–211/49 | 497.5/558/252–720/102 |
| search | Base | 12 | 459587 | 1558868 | 5 | 2566.5/2677/2117–2897/342 | 805/898/664–1027/167 | 136.5/143/93–187/25 | 965/1123/701–1382/227 |
| search | Nueva | 12 | 461158 | 1563252 | 5 | 2623/2785/2177–3209/525 | 765.5/868/541–985/294 | 154/163/114–180/38 | 981.5/1087/612–1268/214 |
| cards | Base | 12 | 369782 | 1084420 | 4 | 2452.5/2684/2115–3673/477 | 252/303/205–385/79 | 216/229/165–312/32 | 750/834/654–1083/136 |
| cards | Nueva | 12 | 371185 | 1088418 | 4 | 2593/2693/2166–4201/328 | 257.5/304/227–316/65 | 225/231/177–260/34 | 757/879/634–1276/205 |
| glossary | Base | 12 | 369205 | 1082661 | 4 | 4883.5/5142/2645–5550/1840 | 408/976/285–1801/651 | 214.5/227/116–246/51 | 748/819/499–1375/140 |
| glossary | Nueva | 12 | 370610 | 1086659 | 4 | 4977/5132/3345–5999/1127 | 319.5/379/214–1688/75 | 235.5/271/95–379/128 | 768/922/576–1540/299 |

En búsqueda la primera acción baja 39,5 ms, con rango intercuartílico de 294 ms. La disponibilidad empeora 56,5 ms y la segunda acción 17,5 ms. No se demuestra una mejora general ni una recuperación de los 370 ms. Los bytes incluyen los dos lotes de recuperación. Examen y quiz añaden una petición de cargadores compartidos con el cuaderno. Búsqueda mantiene lessonText y la proyección activa, tarjetas y glosario mantienen studyAids. Los tres presupuestos decodificados se cumplen. El coste de renderizado y ordenación por separado queda pendiente de instrumentación.

733 pruebas aprobadas y una omitida, TypeScript y compilación correctos. 42 entradas en Chromium con interrupción de las descargas a 320 px, navegación atrás, escritura rápida, enlace de bloque, recarga y conservación de la nota ficticia. SHA-256 sin diferencias en los 275 recursos. [Móvil](lectura-local/search-opo390.png) y [escritorio](lectura-local/search-gcti1366.png).

## Security+ · 60 preguntas revisadas

[PR 191](https://github.com/llopez-s/ticourse/pull/191) integrada en [cc59f669](https://github.com/llopez-s/ticourse/commit/cc59f669), [Actions y Pages](https://github.com/llopez-s/ticourse/actions/runs/49125892793) correctos y 42 entradas de búsqueda y examen verificadas en producción.

Se sustituyeron las cuatro correcciones por pregunta en 27 preguntas del dominio 1 y 33 del dominio 5. Las genéricas quedan en 23, 60, 52, 85 y 26 respectivamente, 246 en total. El complemento no cambia. El campo reviewed conserva la fecha de clasificación del banco original. Se revisó especialmente la ambigüedad entre identidad y permisos en sp1m2q7 y entre error involuntario y riesgo interno en sp5m8q3. Las correcciones explicitan cuándo la otra lectura sería razonable. En sp5m3 se detallan unidades, frecuencia y valor perdido, incluidas las operaciones que producen distractores.

Referencias de contraste para controles y decisiones de acceso en [NIST SP 800-53](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final), [FIPS 199](https://csrc.nist.gov/pubs/fips/199/final), [FIPS 186-5](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf), [RFC 2903](https://www.rfc-editor.org/rfc/rfc2903.html) y [SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final). Para cambios, continuidad, proveedores y formación se consultaron [SP 800-128](https://csrc.nist.gov/pubs/sp/800/128/upd1/final), [SP 800-34](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final), [SP 800-161](https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final) y [SP 800-50](https://csrc.nist.gov/pubs/sp/800/50/r1/final). Las cantidades son supuestos de los ejercicios.

node scripts/compare-feedback.cjs ruta-base/dist dist verifica igualdad de las 879 preguntas excepto las explicaciones por alternativa. 733 pruebas aprobadas y una omitida, TypeScript y compilación correctos. 21 recorridos del quiz, revisión abierta y sin desbordamiento, capturas de [móvil](lectura-local/secplus-review-390.png) y [escritorio](lectura-local/secplus-review-1366.png). 275 archivos audiovisuales idénticos.

## GCTI · fundamentos, fuentes, razonamiento y comunicación

[PR 192](https://github.com/llopez-s/ticourse/pull/192), [integración](https://github.com/llopez-s/ticourse/commit/e47a6454) y [Pages](https://github.com/llopez-s/ticourse/actions/runs/49126972150) correctos. Pasaron los 21 recorridos en producción.

Se añadieron 200 explicaciones a 50 preguntas. Cobertura por sección de GCTI tras el lote de 28/71, 0/50, 10/46, 21/42 y 22/42. En total 81/251. Se compara incertidumbre con confianza, evidencia independiente con repetición de fuentes y contradicción con falta de respaldo. Se contextualizan los plazos del catálogo ficticio. Se conservan las 879 preguntas y sus claves. Contraste con [ICD 203](https://www.dni.gov/files/documents/ICD/ICD-203.pdf), [psicología del análisis](https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2/), [técnicas estructuradas](https://www.cia.gov/resources/csi/static/Tradecraft-Primer-apr09.pdf), [TLP](https://www.first.org/tlp/) y el [modelo histórico de JP 2-0](https://edocs.nps.edu/2012/December/jp2_0.pdf#page=23).

733 pruebas aprobadas y una omitida, TypeScript y compilación correctos. 21 recorridos del quiz con teclado, revisión desplegable y recarga. Comprobados 275 recursos audiovisuales. Capturas de [móvil](lectura-local/gcti-review-390.png) y [escritorio](lectura-local/gcti-review-1366.png).

### Redes y ENS · sexta entrega

La PR #193 superó los 21 recorridos en Pages. Redes pasa de 31 a 81 de 264, por sección 18/40, 6/40, 23/48, 9/40, 3/40 y 22/56. Se revisan también 25 alusiones al orden en las explicaciones generales. La comparación con la compilación inicial conserva 879 enunciados, opciones, claves e identificadores. Cambian 160 conjuntos de explicaciones en los tres itinerarios. Quedan 246 correcciones genéricas de Security+.

Referencias de contraste para el lote [ENS](https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191), [LOPDGDD](https://www.boe.es/buscar/act.php?id=BOE-A-2018-16673), [RGPD](https://www.boe.es/buscar/doc.php?id=DOUE-L-2016-80807), [Cisco](https://www.cisco.com/c/en/us/td/docs/solutions/CVD/Campus/cisco-campus-lan-wlan-design-guide.html), [Windows Time](https://learn.microsoft.com/en-us/windows-server/networking/windows-time-service/how-the-windows-time-service-works), [Entra](https://learn.microsoft.com/en-us/entra/identity/domain-services/overview), [nginx](https://nginx.org/en/docs/http/ngx_http_upstream_module.html), [Kerberos](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-tolerance-for-computer-clock-synchronization) y [RFC Editor](https://www.rfc-editor.org/) para las RFC 791, 9293, 768, 6335, 3022, 4291, 3021, 2131, 2132, 3046, 5905, 8915, 4120, 7938, 1035, 2308, 5936, 2181, 7766, 4512, 4514, 4517, 2663, 1812, 1191, 6066 y 9110.

734 pruebas aprobadas y una omitida, TypeScript y compilación correctos. 21 recorridos del quiz con teclado, revisión desplegable y recarga. Comprobados 275 recursos audiovisuales. Capturas de [móvil](lectura-local/opo-review-390.png) y [escritorio](lectura-local/opo-review-1366.png).

### Lectura accesible · séptima entrega

La PR #194 superó sus 21 recorridos en Pages. Antes de este lote, al duplicar el tamaño de letra en 320 px la anchura del panel llegaba a 598 px en Redes y 549 px en los otros dos cursos. El cuaderno y el quiz llegaban a 361 px. Se observó contraste insuficiente en texto auxiliar y tablas sin acceso por teclado o sin encabezado. La captura del caso de Security+ reveló desplazamiento lateral dentro del enunciado preformateado pese a que la página cabía.

Se ajustaron los grupos del panel y el contraste, la cabecera deja de fijarse si supera un cuarto de la altura y el reloj reserva el espacio efectivo. Las tablas tienen región y foco, el código y los casos ajustan las líneas. Los diagramas que dependen de espacios merecen revisión visual individual. [Texto al 200 %](lectura-local/txt-home.png), [zoom nativo](lectura-local/zoom-quiz.png) y [caso en 320 px](lectura-local/form320.png).

734 pruebas y una omitida, TypeScript y build correctos. SHA-256 de 275 recursos idénticos entre public y dist. Con Playwright y axe-core externos, scripts/check-reading-access.cjs recorre 24 vistas, tres itinerarios por dos anchuras por cuatro páginas. Cero infracciones devueltas por axe a tamaño ordinario en la muestra y anchura de documento ajustada al duplicar la letra. scripts/check-zoom.cjs usa una extensión temporal y comprueba zoom real 2 en ocho rutas, 1366 × 768 pasa a 683 × 384. scripts/check-assessment.cjs recorre PBQ, selección única y múltiple del formulario A en siete anchos y comprueba la primera línea con elementFromPoint. scripts/check-practice.cjs cubre cuatro rutas por siete anchos con ensayo de clic y dos tamaños con axe. Lectura, cuaderno y quiz común pasaron 21 casos cada uno durante el lote.

Se inspeccionaron árbol accesible, idioma, teclado y foco. No había NVDA ni lector activo en la sesión. Narrador de Windows está disponible en el escritorio compartido, sin una sesión auditiva aislada. Quedan pendientes voz real, cambios de pronunciación, teclado virtual físico, avisos transitorios simultáneos y formularios B y C. No inferir conformidad completa de estas muestras.

### De SY0-701 a SY0-801 · octava entrega

La PR #195 superó el despliegue y las pruebas de producción de zoom nativo, texto ampliado, axe, prácticas y simulacro. scripts/check-switch.cjs comprobó en Pages que tras visitar una lectura antigua y cambiar de itinerario por teclado se conserva una convalidación de 93, una nota de 86 y la lección completada. Al recargar se ofrece la tercera lección en los siete anchos.

Se incorpora el ejercicio de documentación, valoración y seguimiento contractual al final de sp7m7 sin modificar el vídeo ni los bloques históricos. El [informe](informe-alertopolis-2026-12-13.md) detalla las fuentes, fechas y la clasificación de los 27 objetivos. [Móvil](lectura-local/case801-390.png) y [escritorio](lectura-local/case801-1366.png). TypeScript, build, 735 pruebas y una omitida. scripts/check-lessons.cjs con CASE801=1 comprueba las 110 rutas a 320 px y el nuevo caso en siete tamaños. Se conserva la separación con el quiz calificable y el programa principal.

### Comparación de cierre

[Datos de las doce parejas adicionales](lectura-local/mediciones-finales.jsonl). Mismos parámetros y alternancia que en el lote de búsqueda. Dos directorios de build, base histórica y versión con todos los cambios. La comparación agrega los costes de los distintos lotes y se mantiene separada de las doce parejas anteriores. Tiempos en ms, mediana / p75 / rango / rango intercuartílico. La última columna suma duraciones por ejecución. El JSONL incluye nombres de módulos y tareas individuales.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam | Base | 12 | 273520 | 874774 | 7 | 2570.5/2724/1589–2755/840 | 381/464/201–554/230 | 128/131/81–180/49 | 726.5/861/346–948/359 |
| exam | Nueva | 12 | 284781 | 908896 | 8 | 2288.5/2504/1655–2893/408 | 415.5/458/149–511/209 | 119/139/80–191/57 | 671/743/287–882/189 |
| quiz/op1m1 | Base | 12 | 139662 | 433245 | 7 | 2239.5/2653/1537–2729/695 | 130/134/76–177/24 | 139/156/98–248/52 | 407/464/265–637/146 |
| quiz/op1m1 | Nueva | 12 | 142803 | 441495 | 8 | 2121.5/2529/1582–2863/607 | 126.5/140/99–172/26 | 145.5/163/97–194/49 | 423/466/256–638/152 |
| search | Base | 12 | 459587 | 1558868 | 5 | 2405.5/2527/1757–2743/426 | 804/831/287–989/341 | 132.5/147/72–185/62 | 987/1087/459–1162/345 |
| search | Nueva | 12 | 461341 | 1563669 | 5 | 2223/2577/1578–2786/818 | 693.5/779/269–928/292 | 128/158/62–213/77 | 797.5/920/254–1128/508 |
| cards | Base | 12 | 369782 | 1084420 | 4 | 2196.5/2435/1415–3022/732 | 218/283/172–438/106 | 187/210/98–369/96 | 630/762/268–919/349 |
| cards | Nueva | 12 | 371369 | 1088835 | 4 | 2404/2610/1281–2732/795 | 227.5/246/136–276/85 | 181.5/231/102–262/116 | 661.5/798/239–823/370 |
| glossary | Base | 12 | 369205 | 1082661 | 4 | 2948/3825/1621–4933/1855 | 611/1172/198–1774/903 | 112/197/70–258/107 | 732/747/264–1487/353 |
| glossary | Nueva | 12 | 370794 | 1087076 | 4 | 3295/3374/1866–4169/1192 | 1188.5/1707/133–1961/1439 | 181/214/66–287/130 | 753.5/810/301–1268/253 |

### Novena entrega · glosario y cabecera ampliada

La PR #196 terminó correctamente en [Actions](https://github.com/llopez-s/ticourse/actions/runs/49132180081). En Pages se recorrieron las 110 lecciones a 320 px y el nuevo caso 801 y el cambio de itinerario en los siete anchos.

Se reprodujo un desbordamiento en los tres glosarios. El texto al 200 % llevaba el documento a 431 px en una pantalla de 320. En 768, la navegación lateral ocupaba 512 px y la fila de XP se salía del documento. Ahora el espacio disponible en relación con la letra determina el modo de navegación. El buscador se adapta al contenedor. En 768 px con la letra duplicada recupera 448 px de ancho en lugar de 128. [320](lectura-local/glossary-320.png), [768](lectura-local/glossary-768.png) y [1366](lectura-local/glossary-1366.png).

La ordenación del glosario se reutiliza por itinerario y el cambio inmediato de la caja de texto no reconstruye las tarjetas de la consulta anterior. Se conserva la lista completa, incluso para imprimir. En scripts/check-glossary.cjs se comprueban 501 entradas de Redes, 248 de GCTI y 798 de Security+ en siete anchos, coincidencias ordenadas para DNS y TCP, vacío, borrado y texto ampliado. En 320 y 1366 se prueban además consulta y recarga, catalán en Redes, axe y estilos de impresión. Estas comprobaciones no sustituyen una prueba de impresión en papel. 735 pruebas aprobadas, una omitida, TypeScript y compilación correctos. 275 recursos verificados por SHA-256.

El criterio anterior para DNS podía cumplirse en la lista sin filtrar. Se exige ahora URL, recuento y contenido correspondiente. En Redes se esperan 24 y 23 entradas del glosario para DNS y TCP, y 39 y 42 resultados de búsqueda con enlaces a bloques. Si cambia el catálogo, revisar estos recuentos. Se descartó una primera ejecución interrumpida por un error de codificación del propio script.

[Datos corregidos](lectura-local/mediciones-glosario.jsonl) de 12 pares alternos por ruta. ROUNDS=12 y ROUTES=glossary,search con scripts/measure-study.cjs y las compilaciones de e2a20b0d y este lote, en directorios separados. Misma emulación de Redes y ENS. No mezclar con la serie previa. Mediana / p75 / rango / rango intercuartílico en ms. La última columna recoge la suma de las tareas largas por ejecución.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| glossary | Base | 12 | 370794 | 1087076 | 4 | 2305/3439/1440–4017/1652 | 388.5/548/115–1033/389 | 109.5/147/65–305/66 | 547.5/721/50–828/511 |
| glossary | Nueva | 12 | 370867 | 1087317 | 4 | 2681/2936/1340–4262/1279 | 321/457/116–1599/285 | 99/113/65–230/48 | 368/527/130–1656/329 |
| search | Base | 12 | 461341 | 1563669 | 5 | 1886/2190/1523–2426/557 | 414/582/135–869/396 | 173.5/250/82–380/138 | 527.5/668/236–894/341 |
| search | Nueva | 12 | 461384 | 1563830 | 5 | 1885.5/2287/1458–2632/721 | 307.5/430/120–716/189 | 214/312/82–485/163 | 537.5/817/223–1059/519 |

**Interpretación del glosario**. Primera consulta mediana 388,5 → 321 ms y p75 548 → 457 ms. La mediana de disponibilidad inicial sube de 2.305 a 2.681 ms. Al sumar disponibilidad y primera interacción por ejecución, la mediana pasa de 2.798 a 2.975,5 ms y el p75 de 3.796 a 3.222 ms. La dispersión es alta. En búsqueda el conjunto pasa de 2.166,5 a 2.262 ms de mediana y de 2.694 a 2.717 ms en p75. No se acredita una reducción uniforme del tiempo total. El aumento del glosario es de 73 bytes transferidos y 241 decodificados (1.087.317 de un presupuesto de 1.100.000). El beneficio comprobado es que el alumno puede ampliar el glosario sin que se salga de pantalla. No se elimina contenido ni se cambian los criterios de coincidencia.

### Décima entrega · privacidad, gobierno y criptografía del SY0-701

Tras la PR #197 se comprobaron en Pages los tres glosarios en siete anchuras, zoom, simulacro, cambio de itinerario y accesibilidad de lectura. [Ejecución](https://github.com/llopez-s/ticourse/actions/runs/49134647498).

Se sustituyen 132 explicaciones de 33 preguntas. En sp1m6 se revisan 5 y en sp1m7 se revisan 8. En sp5m2 son 7, en sp5m6 son 7, en sp5m7 son 3 y en sp5m8 son 3. La corrección distingue quién decide el uso de datos y quién lo ejecuta, pérdida de licencia frente a pérdida de reputación, firma frente a cifrado y declaración formal frente a evidencia. Se explica por qué el retraso de revocación por sí solo no permite identificar con certeza el mecanismo y por qué las ventajas de rendimiento de una curva dependen de la operación y el equipo.

Genéricas por sección de Security+ (1–5 y 7) antes del lote 23, 60, 52, 85, 26, 0. Después 10, 60, 52, 85, 6, 0. Quedan 213 frente a 306 al comienzo. Auditor sin errores de estructura. Dos alertas de longitud de alternativas en sp1m7q4 y sp1m7q6. Se conservan las opciones, incluida la redacción que describe la práctica de recuperación en sp1m7q6. Esto no valida la ausencia de pistas en preguntas no revisadas.

**Contraste editorial**. [RGPD, artículos 4, 17, 28, 30 y 33](https://www.boe.es/buscar/doc.php?id=DOUE-L-2016-80807), [Directrices del CEPD sobre responsable y encargado](https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-072020-concepts-controller-and-processor-gdpr_en), [NIST CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) y [SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) sobre funciones, evidencias, formación y revisión independiente. El caso de conservación es hipotético y no presupone una jerarquía universal de normas.

Para criptografía se usaron [FIPS 197](https://csrc.nist.gov/pubs/fips/197/final), [SP 800-56A](https://csrc.nist.gov/pubs/sp/800/56/a/r3/final), [FIPS 186-5](https://csrc.nist.gov/pubs/fips/186-5/final), [SP 800-111](https://csrc.nist.gov/pubs/sp/800/111/final), [SP 800-57, tabla 2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), [RFC 2986](https://www.rfc-editor.org/rfc/rfc2986.html), [RFC 9525](https://www.rfc-editor.org/rfc/rfc9525.html), [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html), [RFC 6960](https://www.rfc-editor.org/rfc/rfc6960.html), [BitLocker](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/), [AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html), [Rotación de claves](https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html).

735 pruebas aprobadas y una omitida. TypeScript, build y 275 recursos verificados. scripts/compare-feedback.cjs conserva 879 identificadores, preguntas, alternativas y claves y contabiliza 193 conjuntos revisados frente a 5820e774. Con REVIEW_SECURITY=1, scripts/check-quiz.cjs comprueba las parejas de texto y explicación de las seis lecciones tras el barajado, con teclado, resultados y enlace a la lección. 17 recorridos, las seis lecciones en 390 y 1366 y una por cada una de las otras cinco anchuras. [Móvil](lectura-local/security-governance-390.png) y [escritorio](lectura-local/security-governance-1366.png).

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

## Recompensas durante la práctica

En ff149cf5 se reprodujeron avisos sobre los controles al subir de nivel en tarjetas y al completar la primera lección de Redes. Criterios de aceptación en scripts/check-rewards.cjs para tres itinerarios y ocho tamaños, incluidos 640 × 360 y 360 × 420. Se comprueba que la región de avisos no se cruce con los rectángulos de los controles ni con párrafos y encabezados principales, que se pueda actuar en los controles y que la salida mida al menos 44 px. La comprobación geométrica es necesaria porque pointer-events permite acertar con elementFromPoint aunque la recompensa tape el texto. Se conserva el comportamiento específico de la revisión del examen. scripts/test-quiz-review-browser.mjs comprueba en 390 px las ocho omisiones entre 40 preguntas, el filtro por teclado, el foco, la posición de las recompensas y la recarga.

scripts/check-assessment.cjs amplía la muestra a los formularios A, B y C en siete anchos. Se busca un caso por tipo en cada formulario y ancho. Se comprueban foco y visibilidad bajo el reloj, y se aplica axe a la segunda pregunta en 320 y 1366. No implica revisión de los 270 ítems. Las capturas y límites se detallan en el informe.

Validación local de este lote con 736 pruebas superadas y una omitida, TypeScript, build, 275 recursos coincidentes por SHA-256, 24 recorridos de recompensas, 21 combinaciones de formulario y ancho, pruebas de prácticas, quiz, revisión del examen y 24 vistas con axe.

## Security+ · Datos, continuidad y ciclo de vida

En d406dcb6 aún aparecían 213 preguntas con la fórmula genérica. Se detectaron referencias a posiciones, una afirmación que excluía la destrucción de la sanitización, inferencias excesivas sobre la jurisdicción de los datos y la confusión entre diferencia de recuentos y activos concretos sin registrar. Se revisó sp1m6q7 y el contenido de sp3m6, sp3m7 y sp4m3. Quedan 189 preguntas con esa fórmula. Por secciones 1–5 y 7 quedan 9, 60, 36, 78, 6 y 0. Dos matices para revisión futura de los enunciados son la duración indeterminada del corte eléctrico en sp3m7q6 y el uso de sanitization como abreviatura de los métodos compatibles con reutilización en sp4m3q4.

- Para pagos, se contrastaron la [visualización del PAN](https://www.pcisecuritystandards.org/faqs/1146/) y los [tokens reversibles](https://www.pcisecuritystandards.org/documents/Tokenization_Product_Security_Guidelines.pdf) con PCI SSC. Reemplazar el PAN no permite concluir por sí solo que un sistema quede fuera del alcance.
- Para integridad, secreto empresarial y datos internacionales se usaron [FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final), [OMPI](https://www.wipo.int/en/web/trade-secrets/tradesecrets_faqs) y [CEPD](https://www.edpb.europa.eu/topics/international-transfers-and-international-cooperation/standard-contractual-clauses_en). Los ejemplos no determinan la ley aplicable a un caso real.
- [NIST SP 800-34 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-34r1.pdf) respalda la comparación de sitios y ejercicios. [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/failover-clustering/failover-clustering-overview) ilustra que un clúster puede combinar reparto y conmutación.
- [NIST SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) para CM-8, CP-7, CP-9, SA-4 y SI-12. [NIST SP 800-88 Rev. 2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf) para métodos, condiciones de borrado criptográfico y registro de seriales. Se conserva la clave de sp4m3q4 y se precisa el alcance de la comparación.

Con REVIEW_SECURITY=continuity, scripts/check-quiz.cjs ejecuta 18 recorridos en siete anchos, coteja cada asociación visible con el banco original después de barajar y verifica teclado, idioma, revisión y enlace de vuelta. En local pasaron los 18 y se inspeccionaron capturas a 320, 390 y 1366. El validador no encontró errores estructurales. Las heurísticas de posición bajaron de 85 a 75 y las de posible circularidad de 639 a 567. Huella SHA-256 sin cambios en los 879 registros ordenados por identificador con enunciado, opciones, respuesta y objetivos, a9574cc05107e5bf1f82ba5b62aa39b218971df3a22eeaa4a4eec23a2eece4fd. Suite con 737 pruebas superadas, una omitida, TypeScript, build y 275 recursos audiovisuales verificados.

## Interrupción del examen común

En Pages se respondió una pregunta del Sprint en Redes y GCTI. Al recargar en la segunda pregunta se volvió al selector sin entrada de examen ni aviso previo. La actividad ya podía haberse contabilizado. Se mantiene la semántica de salida y se evita que la aplicación afirme que la nota está guardada. Un borrador reanudable necesitaría controlar el doble cómputo de actividad y la posible revelación de aciertos al salir. Esta intervención no almacena un borrador ni cambia esos cálculos.

El aviso de inicio aparece asociado a los dos botones de examen. El controlador de beforeunload solo se registra mientras haya trabajo en un examen común sin finalizar. scripts/check-interruption.cjs usa 21 contextos ficticios en Chromium. En 14 se cancela una recarga real tras responder o dejar en blanco, se comprueba la segunda pregunta, se adelanta el reloj 46 minutos y se confirma que queda exactamente una entrada de historial incluso después de recargar. En 13 de estos 14 se cancela también una recarga con la selección aún sin confirmar. En los otros siete se verifica que el selector de Security+ siga su ruta independiente sin este aviso. Se inspeccionaron capturas a 320 y 1366. TypeScript, build, 737 pruebas aprobadas y una omitida. SHA-256 de 275 recursos coincidente. No se garantiza el aviso al finalizar un proceso móvil ni en cambios de ruta internos.

## Salidas accidentales desde la navegación de la aplicación

La PR #203 superó las 21 combinaciones de interrupción o aislamiento de itinerario en Pages. El informe incorpora los 168 recorridos de rendimiento que comparan 5820e774 con 996bf051, incluidos los resultados del quiz que empeoraron.

En 996bf051, al pulsar una flecha en la pestaña activa a 390 px o el enlace de tarjetas a 1366 px durante la segunda pregunta del Sprint de GCTI, se perdía el intento sin aviso. Una respuesta contaba para la actividad y el historial de exámenes seguía vacío. Para evitarlo se comprueba la presencia de respuestas en el examen común antes de cambiar de itinerario o seguir un enlace interno de la aplicación en la misma pestaña. Se usa una confirmación nativa al intentar salir. No cambia la forma de puntuar ni se añade persistencia. El diálogo no pausa el plazo. Quedan fuera el historial nativo del navegador y la edición manual de la URL.

scripts/check-interruption.cjs amplía los 14 casos de GCTI y Redes y ENS y los siete de aislamiento de Security+. Se comprueban flechas, clic, enlace con Intro, cancelación, foco de la pestaña seleccionada, actividad y XP sin cambios antes de entregar, y salida confirmada en un segundo intento. En la primera comprobación tras cancelar con clic, el foco quedaba en el itinerario descartado. Se corrigió antes de publicar y se conserva la aserción. Capturas del estado posterior al diálogo en el informe. 737 pruebas y una omitida, TypeScript, build y 275 recursos audiovisuales verificados. Comprobaciones adicionales del cambio de itinerario, cuaderno, quiz, Sprint con ocho omisiones, 24 vistas con axe y zoom nativo al 200 %.

## Confianza, calibración e idioma

En b0ff3d1a, el árbol accesible mostraba tres botones sin agrupar con etiquetas como «Possible+5/−0». Los términos ingleses heredaban español y la altura era de 34 px. Ahora las alternativas tienen un grupo distinto del selector de confianza. El selector usa fieldset con leyenda, idioma inglés en cada término y una descripción en español de lo que se gana o pierde. Altura mínima de 44 px. Los indicadores del perfil conservan recuentos, redondeo, umbrales, valores de XP y elección inicial. Se corrigió la interpretación de la [ICD 203, sección de incertidumbre](https://archive.dni.gov/files/documents/ICD/ICD-203.pdf#page=5). Las metas de práctica no acreditan preparación ni capacidad de análisis.

Axe detectó contraste deficiente en «sin hacer» y enlaces dependientes del color. Se aumentó el contraste y se añadió subrayado. En Redes, a 320 px con texto al 200 %, la tabla de supuestos y el ancho mínimo del campo de sincronización contribuían al desbordamiento de la página. El documento medía 501 px. Se acotó el desplazamiento al interior de la tabla y se limitó el ancho mínimo del campo a su contenedor sin cambiar la lógica de sincronización. El documento ahora mide 320 px.

scripts/check-confidence.cjs recorre los tres itinerarios y siete anchos con perfiles ficticios de versión 3, expansión con teclado, muestras sin datos y de 7/10 y 1/1, selección de confianza alta, una respuesta y comprobación de los tres contadores. Comprueba el árbol accesible, los idiomas, los tamaños, la ampliación y el desplazamiento de la tabla con flecha. Ejecuta axe en el contenido principal de perfil y quiz en 320 y 1366. Es inspección estructural, pendiente de escucha real. En local pasaron los 21 perfiles, 737 pruebas con una omitida, TypeScript, build y comparación de 275 recursos mediante SHA-256.

## Evidencia en GCTI y comparación de opciones

El banco compilado de 1b1199f7 no ofrecía explicaciones por alternativa en ninguna de las 50 preguntas de la sección 2 de GCTI. Se revisaron las explicaciones generales y 48 alternativas de s2m3q1, q3 y q5–9 y s2m4q1, q3, q4, q6 y q8. Los apartados 4, 5, 8 y 9 del [artículo original del modelo Diamond](https://www.activeresponse.org/wp-content/uploads/2013/07/diamond.pdf) permiten distinguir papeles, metadatos, secuencias de eventos y agrupaciones. Se precisa que el modelo admite tanto eventos individuales como secuencias dentro de un grupo y que una secuencia observada puede estar incompleta.

El validador confirma 12/50, sin errores estructurales. La distribución original de claves en S2 es 4, 39, 6 y 1 por posición antes de barajar. Se conserva para mantener la correspondencia con los intentos guardados. La huella de los 879 registros se mantiene en a9574cc05107e5bf1f82ba5b62aa39b218971df3a22eeaa4a4eec23a2eece4fd.

El guion centraba la lista expandida completa y podía colocar su título parcialmente bajo la cabecera. Los 14 ensayos iniciales con teclado mostraron que el control era visible al abrirlo y solo medía unos 14 px de altura. Se amplió a 44 px y se comprueban con elementFromPoint los bordes superior e inferior al abrir y antes de capturar. REVIEW_EVIDENCE=1 en scripts/check-quiz.cjs verifica los dos quizzes en siete anchos incluidos los emparejamientos de alternativa y explicación. Sin la variable se prueban los tres itinerarios en siete anchos. Suite con 737 pruebas superadas y una omitida, TypeScript, build y 275 recursos audiovisuales coincidentes.

## Identidad y gestión de permisos

En b87320d2, op5m5 no ofrecía explicaciones por alternativa y sp4m8 conservaba once correcciones genéricas. Se revisaron op5m5q1–8 y sp4m8q1–8. Cada una tiene una explicación general y cuatro correcciones específicas en el idioma de la pregunta. La clave de sp4m8q5 se conserva, con una nota explícita sobre el alcance de la comparación. La pregunta de AAL3 distingue la incompatibilidad expresa de una descripción incompleta del autenticador. La pregunta de ABAC usa un ejemplo de nóminas para separar administración, consulta, decisión y aplicación de la política.

- [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), apartados 2.3, 3.1.1, 3.1.3 y 3.2.9, para factores, longitudes, comprobación y medios restringidos. [RFC 6238, §4](https://www.rfc-editor.org/rfc/rfc6238.html#section-4) para la parte entera de la división.
- [WebAuthn Level 3](https://www.w3.org/TR/webauthn-3/) y [borrador Level 4](https://www.w3.org/TR/webauthn-4/) para los términos del glosario y estado de publicación. [NISTIR 7316](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir7316.pdf) y [SP 800-162](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-162.pdf) para separación de funciones, modelos y componentes.
- Microsoft sobre [acceso condicional](https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview), [solo informe](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-report-only), [cuentas de emergencia](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access), [revisión de permisos](https://learn.microsoft.com/en-us/entra/id-governance/access-reviews-overview) y [activación temporal](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure). [NIST SP 800-63C-4](https://pages.nist.gov/800-63-4/sp800-63c.html) para las aserciones de federación.

REVIEW_EVIDENCE=identity en scripts/check-quiz.cjs recorre ambos quizzes en siete anchos y compara todas las parejas de opción y explicación con el banco compilado después del barajado.

Validación local con 737 pruebas aprobadas y una omitida, TypeScript y compilación correctos. Las 879 preguntas conservan identificadores, opciones y claves. Coinciden los 275 recursos audiovisuales de la compilación. Se verificaron 14 recorridos en Chromium. La primera captura de escritorio mostró una pregunta aleatoria todavía genérica. La prueba ahora busca la comparación de sp4m8q1 y comprueba su visibilidad efectiva. Queda por distinguir los nombres accesibles de los enlaces cuando hay varios vídeos para una misma lección.

## Títulos de los vídeos en las soluciones

En 3e8f5140 la captura de la revisión de sp4m8 muestra dos enlaces llamados «Volver al caso en vídeo» que apuntan a casos distintos. El quiz usa ahora los títulos ya publicados en el inventario. La prueba con REVIEW_EVIDENCE=identity exige dos enlaces identificables por su nombre, comprueba los destinos con inicio en cero, mueve el foco y verifica los 44 px y el centro de cada enlace mediante elementFromPoint. Es una comprobación de la interfaz y del destino del enlace. No mide la comprensión del vídeo ni su reproducción externa.

La suite local pasó con 737 pruebas y una omitida. TypeScript y compilación correctos. Los 275 archivos audiovisuales coinciden por SHA-256. Chromium completó 14 recorridos de identidad y 21 generales. En la captura a 390 px el segundo título ocupa dos líneas dentro del mismo contorno de foco.

## Redes y ENS · De la medida a la decisión

La compilación de 3101435e tenía 0/8 preguntas con explicaciones por alternativa en op2m4 y 2/8 en op2m5. El lote cubre op2m4q1–8 y op2m5q3–8. Dos matices reciben también una prueba de contenido. En op2m4q6 hay que distinguir un ejemplo de umbral del valor exigido universalmente para la voz. En op2m5q6 la comparación entre VPLS y EVPN se refiere al aprendizaje remoto. EVPN también puede aprender localmente en el plano de datos. Se recomienda explicitar «remoto» en una futura revisión del enunciado y matizar «no fijan umbrales» como «no prescriben un porcentaje universal para voz». Se mantienen textos de las opciones, enunciados, objetivos y claves.

Fuentes contrastadas para este lote

- [MEF 70.2](https://www.mplify.net/wp-content/uploads/MEF-70.2.pdf), §13 y ejemplos de selección de camino, para los valores en un sentido, los límites y la distinción entre servicio y acceso. [RFC 10090](https://www.rfc-editor.org/rfc/rfc10090.html) para el sistema lógico de control y la distinción entre segmentos. [Mplify 117.1](https://www.mplify.net/wp-content/uploads/Mplify-117.1.pdf) para el alcance de ZTNA y el caso de acceso remoto.
- [RFC 4364](https://datatracker.ietf.org/doc/html/rfc4364), §§1.2, 1.5 y 7 para el intercambio de rutas entre sede y proveedor. [RFC 7432](https://www.rfc-editor.org/rfc/rfc7432.html#section-9), §9, y [RFC 4762](https://www.rfc-editor.org/rfc/rfc4762.html#section-4.4) para el aprendizaje de direcciones y la restricción de reenvío en la malla.
- [Real Decreto 4/2010, artículo 13](https://www.boe.es/buscar/act.php?id=BOE-A-2010-1331#a13) y [NTI de requisitos de conexión, II.3–4](https://www.boe.es/buscar/act.php?id=BOE-A-2011-13173) para separar el uso preferente de SARA de la asignación del proveedor de acceso local.

Con REVIEW_EVIDENCE=transport, scripts/check-quiz.cjs exige cobertura completa de ambas lecciones y coteja todas las parejas de opción y explicación después de barajar. Comprueba también el regreso al contenido y la conservación de una nota de una versión anterior.

Validación local con 738 pruebas aprobadas y una omitida, TypeScript y compilación correctos. Las 879 preguntas conservan enunciados, opciones, claves y objetivos. Cero errores estructurales. Coinciden los 275 recursos audiovisuales de la compilación. Se completaron 14 recorridos de Chromium y se revisaron las capturas de 390 y 1366 px.

## Comprobación del catálogo en ambos sentidos

En e28dfde4 se copiaron los archivos quiz y lesson de dist/assets a un directorio temporal, excluyendo quiz-op2m4. Solo en la copia de quiz-s1m1 se sustituyó GCTI-5 por GCTI-999. El comando node scripts/audit-feedback.mjs con la raíz de la copia aceptó 32 preguntas de la sección en vez de 40 y devolvió cero errores. Tras el cambio devuelve código 1 con 13 incidencias. Son siete defectos simulados, un quiz ausente y seis cambios de código que a la vez apuntan a un objetivo desconocido.

Para reproducir el control en la revisión actual se ejecutan npm run build y node scripts/audit-feedback.mjs. El argumento opcional selecciona una raíz de compilación con carpeta assets. La comparación usa los datos fuente de la revisión desde la que se ejecuta. Para auditar otra versión hay que usar sus fuentes correspondientes. El script utiliza esbuild, ya instalado, para leer el catálogo en memoria. No modifica la aplicación, la configuración de publicación ni los datos del alumno.

- Se consideran errores los archivos de lección o de quiz ausentes, sobrantes o repetidos, las preguntas discordantes, los objetivos alterados o inexistentes, las referencias de objetivos a lecciones ausentes y la mezcla de los códigos de SY0-701 con las lecciones opcionales de SY0-801.
- Se marcan para revisión humana las relaciones entre preguntas y objetivos de otra lección, la falta de códigos y los objetivos disponibles solo como prosa de lección. Los resultados no prueban una correspondencia semántica. Las coincidencias de palabras y longitudes siguen siendo indicios.
- El catálogo contiene 110 lecciones y 107 quizzes. Las tres lecciones sin quiz son s6m1, s6m2 y sp6m1. La comprobación de inventario se basa en los datos fuente y admite estas excepciones sin una lista fija. Los cuatro casos de regresión incluyen un reemplazo de pregunta sin alterar el recuento.

Validación local con 742 pruebas aprobadas y una omitida, TypeScript y compilación correctos. Se repitió el caso negativo después del build y se verificó la compilación real con cero errores. Coinciden los 275 recursos audiovisuales. Se completaron los 21 recorridos del quiz compartido y se inspeccionaron las capturas de 390 px de los tres itinerarios.

## GCTI · Qué conclusión permite cada evidencia

En 6224107b, s4m4 y s4m5 presentaban 0/10 y 0/10 preguntas con correcciones por alternativa. Se revisan s4m4q1–5, q9 y q10 y s4m5q1–2, q4–7, q9 y q10. Se mantiene la correspondencia original, sin alterar los identificadores ni las claves, y se señalan matices para una futura revisión del enunciado.

- En s4m5q10 la respuesta se interpreta bajo la hipótesis del enunciado, que aporta una confianza explícita. [OASIS STIX 2.1, §§3.2, 4.2, 4.9 y 5.1](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html) hace opcional confidence y permite representar la atribución por separado. El ejemplo de un único objetivo en s4m5q7 no excluye campañas con varios objetivos relacionados.
- En s4m5q2 la referencia a fuentes no técnicas mezcla categorías. Las [preguntas frecuentes de la NSA](https://www.nsa.gov/about/faqs/sigint-faqs/) describen fuentes técnicas de inteligencia de señales. La corrección explica la necesidad de demostrar dirección o apoyo, sin dar por supuesto que un beneficiario haya encargado una actividad.
- [MITRE sobre los nombres de grupos](https://attack.mitre.org/groups/index.html) y [Mandiant sobre la agrupación de actividad](https://cloud.google.com/blog/topics/threat-intelligence/clustering-and-associating-attacker-activity-at-scale) para el solapamiento parcial y el carácter revisable de las agrupaciones. [ICD 203](https://archive.dni.gov/files/documents/ICD/ICD-203.pdf) para valorar explicaciones alternativas, comunicar incertidumbre y atender a las decisiones del destinatario. [Guía del Gobierno británico, §7.2.3](https://hodigital.blog.gov.uk/wp-content/uploads/sites/161/2020/03/Cyber-Threat-Intelligence-A-Guide-For-Decision-Makers-and-Analysts-v2.0.pdf) para los límites de la atribución.

REVIEW_EVIDENCE=attribution en scripts/check-quiz.cjs compara cada alternativa explicada con la compilación original del mismo lote tras el barajado. Las capturas seleccionan por contenido las preguntas sobre el solapamiento de agrupaciones y el carácter opcional de la confianza.

Localmente pasaron 743 pruebas con una omitida, TypeScript, la compilación, 14 recorridos en Chromium y la comparación de 275 recursos audiovisuales. Se revisaron las capturas móvil y de escritorio. Las 879 preguntas conservan claves, identificadores, enunciados, objetivos y opciones. El control de referencias no detectó errores estructurales. La concentración de 35 claves en la segunda posición de las 42 preguntas de la sección 4 corresponde al banco de origen. Se estudia por separado el orden que ve el alumno en los reintentos.

## Repetir el contenido sin fijar la posición

En e57d7617 se compararon dos intentos completos por enunciado en s4m5, op2m4 y sp1m1. Las posiciones de las alternativas cambiaron en 0/10, 0/8 y 0/7 preguntas respectivamente. Al desplegar las explicaciones en los resultados, las listas conservaban la asociación entre alternativa y explicación pero retomaban el orden de origen. Coincidieron con el orden mostrado al responder en 0/16, 0/16 y 0/14 casos. El resultado depende de esas tres lecciones. No significa que una respuesta tenga siempre la misma posición en cualquier actividad.

El quiz común usaba la longitud del cuestionario, el modo y el identificador de pregunta para barajar las alternativas. Esos datos permanecían constantes al reintentar. Ahora se comparte una semilla de la sesión de la lección con su número de intento, sin escribirla en el almacenamiento. Los modos que ya recibían una semilla conservan su funcionamiento. La lista desplegable del motor común consulta el mismo orden del intento y utiliza los índices originales para recuperar las explicaciones.

La prueba scripts/check-retry-order.cjs recorre dos intentos por lección en un perfil temporal de Chromium a 390 px, confirma la estabilidad al responder y compara cada enunciado con su revisión. Exige que cambie alguna permutación en cada lección y permite que un ítem vuelva a salir en el mismo orden. Los enunciados de la muestra son distintos. Varias preguntas de Security+ comparten el conjunto de alternativas, por lo que identificar una pregunta únicamente por ese conjunto produciría falsos duplicados.

En la muestra local, el orden cambió entre intentos en 10/10, 8/8 y 7/7 preguntas y se mantuvo en 16/16, 16/16 y 14/14 comparaciones. Se verificaron 21 recorridos del quiz y 21 del cuaderno, un Sprint con 40 omisiones y sesiones de 3, 5 y 10. Pasaron 743 pruebas, una omitida, TypeScript y compilación. Sin errores estructurales del auditor ni cambios en los identificadores, claves, objetivos u opciones de las 879 preguntas. Coinciden los 275 recursos audiovisuales. Se inspeccionaron las capturas del mismo intento de Redes y la corrección de STIX.

## Security+ · Nube y automatización

La compilación de 18462993 contenía seis correcciones genéricas en sp3m1 y siete en sp4m9. Se revisan sp3m1q2–7 y sp4m9q1–7, incluidas las opciones abreviadas que recibe el alumno tras la transformación editorial de Security+. Se conserva sp3m1q1, ya revisada. REVIEW_EVIDENCE=cloud en scripts/check-quiz.cjs coteja todas las parejas de respuesta y explicación de las dos lecciones tras barajar. Las capturas seleccionan por contenido las preguntas sobre desviaciones y controles.

Fuentes y decisiones

- [Microsoft, reparto de responsabilidades](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility) y [AWS, rol de ejecución de una función](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html). En sp3m1q5 se aclara que el proveedor sigue operando servidores. Los permisos excesivos también pueden afectar a otras arquitecturas. Es la mejor respuesta entre las ofrecidas, sin pretender que el riesgo sea exclusivo.
- [AWS, detección de desviaciones en CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html) y [NIST SP 800-204 sobre microservicios](https://csrc.nist.gov/pubs/sp/800/204/final). Para sp3m1q3–4 y q6 se distingue la definición del estado deseado de la verificación posterior, y se evita atribuir aislamiento automático a un cambio de arquitectura.
- [AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html) reconoce controles preventivos, de detección y proactivos. En sp4m9q2 la respuesta marcada describe el caso de aplicación activa de una política. Un informe puede formar parte de un control de detección. Se recomienda precisar el alcance de la pregunta cuando se revisen enunciados.
- [AWS, procedimientos operativos](https://docs.aws.amazon.com/wellarchitected/latest/framework/ops05-bp01.html), [NIST SP 800-204D, integración de comprobaciones en la entrega de software](https://csrc.nist.gov/pubs/sp/800/204/d/final) y [Microsoft, límites de la retirada de acceso](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access). Se distingue el objetivo de reducir la demora de una garantía de ejecución instantánea en cualquier aplicación.

En local se completaron 14 recorridos en siete anchos y se revisaron las capturas de 390 y 1366 px. Pasaron 744 pruebas con una omitida, TypeScript y compilación. Sin errores estructurales. Coinciden los 275 recursos audiovisuales. Las 879 preguntas conservan identificadores, enunciados, objetivos, claves y opciones.

## P0 · Escritura tardía después de reiniciar un perfil

En dfa6ddaa se reprodujo el problema en memoria y en Chromium con perfiles ficticios. El lector filtraba los marcadores por generación y el cuaderno interpretaba cualquier generación distinta como historial vacío. En ambos casos una pestaña que conservaba un perfil anterior podía reemplazar el contenido más reciente. La reproducción controlada de scripts/check-stale-study.cjs adelanta únicamente la generación de los datos de estudio, simulando la ventana anterior a la recepción del evento de almacenamiento. Fuerza la descarga del marcador pendiente al ocultar la página y la confirmación de una respuesta en el quiz antiguo. Antes del cambio ninguno de los seis registros permaneció intacto. En local, tras el cambio, se conservaron los seis, byte por byte.

La lectura y el cuaderno consultan el aviso de reinicio ya existente y comprueban que los registros no sean de una generación posterior a la del documento. Un marcador pendiente de otra lección o generación también se rechaza. Los tests unitarios comprueban el inicio desde cero, la apertura de la solución, el aviso previo al primer registro y la posibilidad de continuar desde el perfil nuevo. No hay migración, cambio de claves, sincronización ni modificación de la fórmula de calificación. El control protege los datos ya visibles al leer el almacenamiento. No puede garantizar exclusión mutua entre una lectura y una escritura concurrentes.

La suite pasó con 746 pruebas y una omitida. TypeScript, compilación y auditor de referencias correctos. Las 879 preguntas y los 275 recursos audiovisuales mantienen sus comprobaciones de integridad. Chromium completó los tres escenarios de escritura tardía, 21 de lectura, 21 de cuaderno y el Sprint de 40 omisiones con sesiones de 3, 5 y 10. Se revisaron las capturas móvil de lectura y de escritorio del cuaderno.

## Security+ · Respuesta a incidentes y evidencia

En 29495092, las dos lecciones sp4m10 y sp4m11 mantenían texto genérico en las ocho preguntas de cada una. El lote sustituye las 16 correcciones generales y las 64 explicaciones por alternativa. La prueba REVIEW_EVIDENCE=response recorre las dos lecciones completas y exige que cada opción mostrada siga asociada al texto correcto.

- [Objetivos oficiales de SY0-701, apartado 4.8](https://lecbyo.files.cmp.optimizely.com/download/cf25ec24b8a511ef9ecbb69c0f9687be) para el orden que evalúa sp4m10q1. [NIST SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-61r3.pdf) para la respuesta, la mejora continua y la comprobación de la integridad antes de restaurar. La reaparición de un problema en sp4m10q3 no demuestra que haya persistido desde el incidente anterior. [FEMA HSEEP](https://www.fema.gov/sites/default/files/2020-04/Homeland-Security-Exercise-and-Evaluation-Program-Doctrine-2020-Revision-2-2-25.pdf) para distinguir discusión de ejecución y atribuir responsables y plazos a las mejoras.
- [NIST SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) y [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227.html) para las propiedades de los distintos tipos de evidencia. [Adobe Acrobat](https://helpx.adobe.com/acrobat/desktop/edit-documents/edit-pdf-properties/pdf-properties.html) y [RFC 5321 §4.4](https://www.rfc-editor.org/rfc/rfc5321.html#section-4.4) para distinguir una fecha declarada de los datos de tránsito de un mensaje. [Microsoft sobre eventos de inicio de sesión](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4624) y [registros de procesos](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table) para matizar qué datos pueden estar disponibles.
- Se acota el ejemplo de sp4m11q2 al contexto civil federal estadounidense. La [regla 37(e)](https://www.uscourts.gov/sites/default/files/2025-02/federal-rules-of-civil-procedure-dec-1-2024_0.pdf#page=82) contempla la conservación de información en previsión de un litigio. En sp4m11q3 se corrige la afirmación categórica de que un intervalo sin documentar basta para excluir una prueba. La [regla 901](https://www.uscourts.gov/sites/default/files/2025-02/federal-rules-of-evidence-dec-1-2024.pdf#page=39) plantea la autenticación en función del respaldo disponible. La [actualización de diciembre de 2026](https://www.txnd.uscourts.gov/news/amendments-federal-rules-practice-and-procedure-effective-december-1-2026?page=1) no cambia este criterio. Son ejemplos para el temario, sin extrapolación automática a otras jurisdicciones.

En local se completaron 14 recorridos en siete anchos y se inspeccionaron las capturas móvil y de escritorio. Pasaron 747 pruebas con una omitida, TypeScript y compilación. El auditor no registró errores estructurales. Las 879 preguntas conservan identificadores, enunciados, objetivos, claves y opciones. Los 275 archivos audiovisuales coinciden por SHA-256.

## Recuperación de la búsqueda y el foco

En 1b1ea436 se reprodujo el retorno desde una lección a 390 px con las consultas DNS, Sherman Kent y security. En los tres itinerarios la consulta seguía intacta y «Lecciones» pasaba de pulsado a inactivo. El foco quedaba en BODY y los filtros medían 28 px de alto. El cambio mantiene el filtro en el parámetro kind y solo recuerda en memoria el último enlace abierto y su entrada de historial e itinerario. No añade almacenamiento ni seguimiento. No intenta recuperar el foco tras cerrar la pestaña. scripts/check-study.cjs comprueba el destino con bloque, el regreso por teclado, el filtro, la visibilidad del enlace con elementFromPoint, la recarga sin resultados, el borrado y la restauración de «Todo».

En local pasaron 747 pruebas, con una omitida, TypeScript, la compilación, el auditor de referencias y los 42 recorridos de búsqueda y examen. Se revisaron las capturas del retorno a 390 y 1366 px. Coinciden los 275 recursos audiovisuales. La tabla y los datos están en el informe y en [mediciones-orden-busqueda.jsonl](lectura-local/mediciones-orden-busqueda.jsonl).

Para reproducir la comparativa, conservar dist de 1b1ea436 en otro directorio y ejecutar node scripts/measure-study.cjs con ambos directorios como argumentos, primero la base. Se usaron ROUNDS=12 y ROUTES=search, después 6 rondas de exam,quiz/op1m1,cards,glossary. Ante la variabilidad se añadieron 6 de search,exam,quiz/op1m1,cards,glossary y 6 de search. El orden base/nueva se alterna y se mantuvieron separadas las pruebas de rendimiento de las compilaciones y de las pruebas intensivas. Se conservaron los 144 registros completos con phase y round para reconstruir las parejas. El resumen se obtiene con node scripts/summarize-study.mjs docs/lectura-local/mediciones-orden-busqueda.jsonl.

## Redes y ENS · Disponibilidad y reparto

En 579066c1, op4m2 tenía 2/8 preguntas con explicaciones por alternativa y op4m4 tenía 0/8. La corrección de op4m4q4 usaba una referencia a la posición que podía resultar falsa al barajar. Se revisan 14 explicaciones generales y se añaden 56 explicaciones individuales. Se conserva el enunciado de op4m4q3 y se advierte que el intervalo de 30 segundos presupone un destino de tipo instancia o IP. El tiempo hasta la próxima sonda condiciona el cálculo. En op4m4q4 se especifican el contexto HTTP y el caso de destinos registrados pero no saludables.

Se contrastaron los criterios de selección, temporización y retirada con la [configuración de HAProxy 3.4](https://docs.haproxy.org/3.4/configuration.html) y su [guía de gestión](https://docs.haproxy.org/3.4/management.html). Para AWS se consultaron las [comprobaciones de salud de ALB](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html) y el [retraso de baja](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-target-group-attributes.html). Las demás comparaciones siguen la [documentación de hash de NGINX](https://nginx.org/en/docs/http/ngx_http_upstream_module.html), la [RFC 2391](https://datatracker.ietf.org/doc/html/rfc2391) y la [RFC 5880](https://www.rfc-editor.org/rfc/rfc5880.html).

El control de regresión compara los umbrales de retirada y recuperación. Con REVIEW_EVIDENCE=availability, scripts/check-quiz.cjs exige las 16 preguntas en Chromium, comprueba los pares de alternativa y explicación y abre con teclado un ejemplo por lección en los siete anchos.

La primera matriz local pasó aunque en la captura a 390 px aparecían acentos graves literales alrededor de balance leastconn. El comparador ahora aplica el mismo formato en línea que la pregunta. La prueba contrasta el texto visible y exige un elemento de código para ese término. Tras la corrección pasaron 748 pruebas, una quedó omitida y finalizaron TypeScript, la compilación, 14 recorridos específicos y 21 compartidos con teclado. Se revisaron las capturas a 390 y 1366 px. La huella de los 879 registros se mantiene para identificadores, enunciados, opciones, claves y objetivos. Coinciden los 275 recursos audiovisuales de la compilación.

## Reanudación local del repaso

En a80b0364, BASELINE=1 con scripts/check-review-resume.cjs confirmó en tres itinerarios a 390 px que el blanco quedaba registrado y no había control de reanudación. La serie se guardaba solo en memoria. Ahora se guarda al empezar y al responder, en alertopolis-review-v1 por itinerario, con un tope de 10 preguntas y 4.096 caracteres. Se contrasta el contenido con el cuaderno y se comprueba la generación del perfil y la copia leída antes de escribir. Una serie dañada o de una generación posterior no se sobrescribe. No hay sincronización entre dispositivos ni bloqueo entre pestañas.

La primera prueba de retorno pulsó Atrás antes de que terminase de cargar la lección. El cuaderno permanecía montado con la corrección activa y la prueba esperaba un botón de reanudación. Se verifican ambos casos, con QUICK_BACK=1 para el regreso inmediato y esperando el contenido en el recorrido ordinario. Pasaron 21 casos de reanudación y 21 de cuaderno en siete anchos y tres itinerarios, tres regresos inmediatos a 320 px y el Sprint de 40 omisiones con series de 3, 5 y 10. Se comprobaron los índices originales, el foco, el resumen tras recargar, la estabilidad de XP y de la nota previa y las capturas a 390 y 1366 px. Pasaron 751 pruebas, una quedó omitida y se completaron TypeScript y la compilación. Coinciden los 275 recursos audiovisuales.

## Reanudar desde el panel

Sobre ff679da3, con PAUSED_REVIEW=1 y BASELINE=1, scripts/check-plan.cjs mostró cero enlaces de reanudación a 390 px en los tres itinerarios. Con dos respuestas guardadas de cinco aparecía una oferta de hasta tres preguntas. Ahora la tarjeta enlaza a la pregunta 3 de 5. Al entrar se retira el parámetro de reanudación para que una pausa posterior sobreviva a una recarga. El panel coteja las referencias con el historial local sin importar bancos de preguntas. Al abrir la serie el cuaderno coteja las firmas con las preguntas actuales.

En local pasaron 21 recorridos nuevos del panel con PAUSED_REVIEW=1, 21 de los perfiles anteriores y 21 de scripts/check-review-resume.cjs. Incluyen los tres itinerarios y los siete anchos. Se revisó el foco por teclado, la visibilidad con elementFromPoint, el ancho con texto al 200 % y capturas a 390 y 1366 px. Pasaron 751 pruebas, una omitida, TypeScript y la compilación. Coinciden los 275 recursos audiovisuales. Una carga local nueva por ruta de Redes registró 448.217 bytes de JavaScript decodificado en quiz/op1m1, 1.094.658 en tarjetas y 1.092.965 en glosario. Son controles de tamaño independientes de las comparativas de tiempos.

## Security+ · Aislamiento y funciones de red

En fdb7a56f el auditor encontró 30 preguntas con correcciones genéricas en Arquitectura. Las siete de sp3m2 y las ocho de sp3m4 incluían distractores cuya explicación repetía el texto de la alternativa sin aclarar la diferencia conceptual. Se revisan las explicaciones generales y las cuatro alternativas de cada pregunta. La corrección de sp3m4q3 delimita el caso de bloqueo directo del flujo original por un sensor de red. En sp3m4q4 la independencia del sensor respecto del camino de servicio no garantiza que instalar cualquier componente físico carezca de impacto. En sp3m4q5 se reconoce que un mismo equipo puede desempeñar varias funciones. En sp3m4q7 se distingue el caso en que todos los destinos fallan.

Se contrastaron el [aislamiento físico](https://csrc.nist.gov/glossary/term/air_gap) y las [zonas y medios extraíbles en OT](https://csrc.nist.gov/pubs/sp/800/82/r3/final) con NIST. La [RFC 7426](https://www.rfc-editor.org/rfc/rfc7426.html) define el plano de control. [NIST SP 800-190](https://csrc.nist.gov/pubs/sp/800/190/final) distingue el núcleo compartido del invitado de una máquina virtual y [SP 800-125](https://csrc.nist.gov/pubs/sp/800/125/final) aborda la proliferación de imágenes.

Para el segundo bloque se consultaron [NIST SP 800-41 rev. 1](https://csrc.nist.gov/pubs/sp/800/41/r1/final), [SP 800-94, secciones 3 y 4](https://csrc.nist.gov/pubs/sp/800/94/final), [Azure Bastion](https://learn.microsoft.com/en-us/azure/bastion/bastion-overview), el [módulo proxy de NGINX](https://nginx.org/en/docs/http/ngx_http_proxy_module.html), la [terminación HTTPS de AWS](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/create-https-listener.html) y las [comprobaciones de salud de ALB](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html). Los ejemplos de producto ilustran las funciones y sus límites.

La primera captura de escritorio mostró una indicación de seguir un diagrama que la pregunta no incluía. Se sustituyó por un ejemplo de un segundo de análisis. La segunda ejecución pasó 752 pruebas con una omitida, TypeScript, la compilación y 14 recorridos en Chromium con REVIEW_EVIDENCE=architecture. Se revisaron las capturas a 390 y 1366 px. La huella de los 879 registros se mantiene para enunciados, opciones, claves, objetivos e identificadores. Se conservaron los 275 recursos audiovisuales. Arquitectura pasa a 15 correcciones genéricas de 53 y el total pendiente de Security+ baja de 152 a 137.

## GCTI · Difusión y evaluación de fuentes

En 4b16d234, s5m3 y s5m4 tenían 0/10 preguntas con explicaciones por alternativa en cada lección. El lote cubre s5m3q1–6, q8 y q10 y las diez de s5m4. Se mantienen pendientes s5m3q7 y q9. La distribución original de claves en la sección es 2, 37, 3 y 0. Es una alerta de revisión editorial. En el quiz las alternativas se barajan, por lo que esa distribución no describe el orden presentado al alumno.

Según [FIRST TLP 2.0](https://www.first.org/tlp/), el destinatario necesita permiso explícito de la fuente para ampliar la distribución. Eliminar detalles sensibles por sí solo no amplía el permiso. [STIX 2.1](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html) permite omitir valid_until. Los datos sobre autoría y fase se aportan cuando se conocen y no son campos obligatorios de todo indicador. [TAXII 2.1](https://docs.oasis-open.org/cti/taxii/v2.1/os/taxii-v2.1-os.html) regula el intercambio y [NIST SP 800-150](https://csrc.nist.gov/pubs/sp/800/150/final) orienta la definición de objetivos y alcance.

Para los casos históricos se contrastaron el [estudio de Moonlight Maze](https://securelist.com/penquins-moonlit-maze/77883/), que considera prematura una conclusión firme sobre la continuidad, el [informe de Mandiant sobre APT1](https://cloud.google.com/blog/topics/threat-intelligence/mandiant-exposes-apt1-chinas-cyber-espionage-units/), la [evaluación del FBI sobre Sony](https://www.fbi.gov/news/press-releases/update-on-sony-investigation) y el [relato de la investigación del DNC](https://www.crowdstrike.com/en-us/blog/bears-midst-intrusion-democratic-national-committee/). La lectura a través del modelo Diamond es retrospectiva. Las fuentes del Departamento de Justicia sobre [las elecciones de 2016](https://www.justice.gov/archives/opa/pr/grand-jury-indicts-12-russian-intelligence-officers-hacking-offenses-related-2016-election) y [los proveedores de servicios gestionados](https://www.justice.gov/usao-sdny/pr/two-chinese-hackers-associated-ministry-state-security-charged-global-computer) advierten que las acusaciones no acreditan culpabilidad. La captura inicial mostraba como correcta una opción que describía las alegaciones como pruebas avaladas judicialmente. Se corrige el texto de esa opción en s5m4q9, conservando el índice original 1. Para que el cuaderno admita el cambio se comprueba exclusivamente el paso de la firma 1726519192 a −1708240334 en ese identificador. Se conserva la firma anterior en el historial para mantener las series en curso. Una modificación posterior de la pregunta o del orden deja de coincidir.

Pasaron 754 pruebas, con una omitida, TypeScript y la compilación. Se verificaron 14 recorridos específicos con REVIEW_EVIDENCE=dissemination, 21 de cuaderno, 21 de reanudación, un Sprint de 40 omisiones con series de 3, 5 y 10 y una serie previa de s5m4q9 a 390 px. Al acertar se conservaron el fallo previo, su índice y su firma. Se revisaron las capturas a 390 y 1366 px. La huella del banco de 879 preguntas coincide con la calculada al sustituir únicamente el texto de la opción documentada. Coinciden los 275 recursos audiovisuales. La sección pasa de 22/42 a 40/42.

## Foco y visibilidad del bloque consultado

Sobre bd7cf59d, scripts/check-reading.cjs con BASELINE=1 abrió un bloque alto distinto de la marca en tres itinerarios y dos anchos. El foco llegó a 0 de 6 destinos. A 390 px el borde superior quedó en −56 px en Security+, −195 en GCTI y 16 en Redes, en los tres casos fuera de la zona legible. A 1366 px el borde superior era visible. Los seis casos conservaron la marca sin interacción de desplazamiento.

Se unificó la llegada al bloque, al vídeo y a la marca de lectura. El navegador enfoca el destino sin desplazarlo, alinea su comienzo y reserva la altura de la cabecera fija más 16 px. Si el final del documento impide alinearlo pero ya resulta visible, se evita un desplazamiento adicional. Los controles comprueban el foco, el índice del bloque, la marca guardada y la visibilidad efectiva en un punto interior del borde superior con elementFromPoint.

En local pasaron 754 pruebas, una omitida, TypeScript y compilación. Coinciden los 275 recursos audiovisuales. Se comprobaron 21 casos de lectura con cambio de ancho, enlaces de vídeo y bloques con texto al 200 %, 42 recorridos de búsqueda y examen y 24 vistas con axe y árbol de accesibilidad. El zoom nativo al 200 % dejó un área de 683 × 384 px en 11 rutas. Las tres rutas con enlaces directos pasaron además axe y la comprobación de visibilidad. Las capturas de 390 y 1366 px muestran el comienzo del párrafo largo. Falta comprobar la experiencia auditiva con un lector real.

## Redes y ENS · Directorio e identidad federada

En 249f075e había 0/8 preguntas con explicaciones por alternativa en op5m2 y 1/8 en op5m4. Se revisan las ocho del directorio y las siete restantes de identidad híbrida y federación. Se mantienen los enunciados, los índices originales, las claves y los objetivos. En op5m2q1 se explica que el maestro de esquema es el único de ámbito de bosque entre las opciones, aunque existe un segundo rol de ese ámbito. En op5m4q3 se aclara que tres agentes es una recomendación para producción y cuarenta es el límite del servicio.

Fuentes de Microsoft para [roles FSMO](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/fsmo-roles), [procesamiento de directivas](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing), [tipos y ámbitos de grupos](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups), [catálogo global](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-adts/54fb1015-3590-44e2-b4a1-b6bf4abaf7ba), [niveles funcionales](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/active-directory-functional-levels) y [política de bloqueo](https://learn.microsoft.com/en-us/windows/security/threat-protection/security-policy-settings/account-lockout-threshold). La tabla de valores iniciales y la recomendación de la línea base cumplen funciones distintas. Las cifras del Consorcio pertenecen al supuesto ficticio.

Se contrastaron por separado los intervalos de [PHS](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization) y del [programador general](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-sync-feature-scheduler) y las recomendaciones de [PTA](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-pta-quick-start). El [perfil web SAML 2.0](https://docs.oasis-open.org/security/saml/v2.0/saml-profiles-2.0-os.pdf) separa los enlaces de petición y respuesta y define la respuesta no solicitada en 4.1.5. La [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) distingue la fuerza de las recomendaciones en 2.1.2 y 2.4. La [RFC 7636](https://www.rfc-editor.org/rfc/rfc7636.html) separa el método predeterminado del exigido al cliente capaz de usar S256. [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) precisa las condiciones de la excepción a la firma, que no viene dada por TLS por sí solo.

La primera captura de escritorio todavía presentaba como obligación el mínimo recomendado de tres agentes. Se corrigió la frase en op5m4q3. En op5m4q4 se sustituyó la afirmación absoluta sobre el tamaño de toda respuesta por la limitación del perfil web, que excluye Redirect aunque una respuesta concreta sea breve (SAML Profiles, 4.1.3, paso 5). Se mantienen las claves 0 y 3. La correspondencia del cuaderno se limita a las parejas de firmas verificadas, 383734704 a 1230147514 y −205503354 a −2132705481. La huella del banco coincide con la prevista al cambiar solo esas dos alternativas.

Pasaron 757 pruebas, una omitida, TypeScript, la compilación, 14 recorridos específicos con REVIEW_EVIDENCE=directory, 21 de cuaderno, 21 de reanudación, el Sprint de 40 omisiones y las tres series anteriores de scripts/check-review-compatibility.cjs. Se revisaron las capturas a 390 y 1366 px. Coinciden los 275 recursos audiovisuales. La sección pasa de 11/40 a 26/40 y el itinerario de 117/264 a 132/264.

## Descarga del simulacro común

En b9df2fc7 el módulo del examen de Redes ocupaba 509.571 bytes sin comprimir y el de GCTI, 353.185. Se enviaban los bancos de todas las lecciones, aunque el sorteo siempre agota primero las preguntas reservadas de cada dominio. En Redes hay 40 reservadas por dominio. Ningún Sprint de 40 ni simulacro de 100 necesita las 264 de las lecciones. En GCTI hay 56 reservadas de Requirements. Sus 71 de lección quedan fuera de ambos tamaños. De los otros cuatro dominios se mantienen las 180 de lección para cubrir el simulacro de 82.

El nuevo módulo pesa 202.465 bytes en Redes y 283.258 en GCTI. Al compilar se calculan las necesidades para ambos formatos con la misma función que durante el sorteo. Se mantiene la capacidad original por dominio para desempatar al redondear. Permanecen las preguntas reservadas completas, las explicaciones, los bancos de cada quiz y las referencias del cuaderno. Si se introduce un tercer tamaño habrá que incluirlo en la proyección y en el test. Una petición que requiera un banco omitido falla explícitamente.

Se compararon antes y después los objetos completos de 100 sorteos por formato e itinerario, con semillas case-0 a case-99. Coincidieron los SHA-256 de los resultados JSON concatenados.

| Curso | Tamaño | SHA-256 |
|---|---:|---|
| Redes | 40 | 5b5b7906b955a894705c90e1bed6d60ad9be979663ccc5fc26392f20130ce0ad |
| Redes | 100 | 523b2e573135c0e30eec70be80ec98c9c39e84bc500b6c3183ca8ce9e742ebd1 |
| GCTI | 25 | 588f160c1d0a7ee5f41449e4a40a4c45e5c0fa4f87a2e586334b3a7d3965e115 |
| GCTI | 82 | 9a4adacaa59b7c4799101a3237e62780f66c6c80f8d9ffc70743a01e3471e696 |

La prueba de proyección compara el reparto y los bancos alcanzables con los datos íntegros. La nueva prueba de navegador check-full-exam.cjs deja vencer el reloj y comprueba IDs únicos, omisiones, 16 preguntas procedentes de lecciones en GCTI y la reapertura de todas las filas tras recargar el cuaderno.

Las [mediciones del examen](lectura-local/mediciones-examen.jsonl) recogen 288 cargas locales. Los tiempos y sus límites se detallan en el [informe](informe-alertopolis-2026-12-13.md).

Tras corregir el desplazamiento del resultado al terminar la animación se repitieron TypeScript, la compilación, 759 pruebas aprobadas y una omitida, y la comparación SHA-256 de los 275 recursos audiovisuales. En Chromium local pasaron 14 simulacros completos, 42 recorridos de búsqueda y examen, 21 de interrupción, 21 de cuaderno, 21 de quiz y un Sprint en blanco con sesiones de 3, 5 y 10. Se revisaron las capturas a 390 y 1366 px. Las pruebas de quiz y simulacro comprueban que el encabezado recibe el foco y queda visible al terminar.

## Borrar una búsqueda y escribir sin esperar

En Pages con d8aa7c91 se agotó dos veces la espera del filtro Todo, a 360 y 1920 px. Una reproducción aislada de Redes a 360 px partió de una búsqueda sin coincidencias con Lecciones seleccionado. Tras pulsar Borrar y enviar DNS inmediatamente, la URL volvió a incluir kind=lesson y se mostraron 13 de los 39 resultados. El manejador de escritura reutilizaba el filtro del último renderizado mientras React Router aún procesaba el borrado.

Ahora el filtro solicitado se actualiza de forma síncrona en memoria con cada cambio. Al navegar por el historial se vuelve a leer de la URL. La regresión automatizada reproduce los dos eventos en el mismo turno a partir de un texto distinto, comprueba la URL, el campo, Todo y los 39 resultados de DNS en Redes. Se mantiene la comprobación previa con teclado, navegación hacia atrás, foco real y descarga interrumpida.

Pasaron 759 pruebas locales, una omitida, TypeScript, la compilación, 42 recorridos de búsqueda y examen y la comparación de 275 recursos audiovisuales. Revisión visual a 390 y 1366 px. Las [mediciones de búsqueda](lectura-local/mediciones-borrado.jsonl) siguen el protocolo del examen, ahora limitado a la ruta modificada. No cuantifican la retención del alumno.

## Security+ · Decisiones operativas y gestión de dispositivos

El punto de partida f4d18dde contiene 15 correcciones genéricas de 53 en Arquitectura y 47 de 85 en Operaciones. Se revisan las siete preguntas de sp3m3 y cuatro de Operaciones (sp4m1q2, sp4m1q5, sp4m2q4 y sp4m2q5). Cada pregunta incorpora cuatro comparaciones y una explicación general en inglés.

- En sp3m3q2 se elimina la afirmación de que la disponibilidad tiene prioridad absoluta. [NIST SP 800-82 rev. 3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf) trata los requisitos temporales, la seguridad de las personas y las consecuencias de una interrupción. En sp3m3q5 se separa el plazo máximo de la latencia media. La sola elección del sistema operativo tampoco garantiza el plazo del conjunto.
- En sp3m3q3 la transferencia financiera tiene límites, como señala [NIST IR 8286B](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8286B-upd1.pdf). En sp3m3q4 y q7 se matiza la diversidad de productos y se distingue el fin de comercialización del fin del soporte. La [guía británica sobre productos conectados de consumo](https://www.gov.uk/guidance/regulations-consumer-connectable-product-security) ilustra los requisitos sobre configuración inicial y periodos de actualización. Su ámbito jurídico no se extiende aquí a equipos industriales.
- En sp3m3q6 se ilustra la [escalabilidad](https://learn.microsoft.com/en-us/azure/well-architected/performance-efficiency/principles) con una tasa de mensajes constante por sensor. En sp4m1 se compara desplegar una configuración con comprobar que se mantiene y gestionar las desviaciones, según [NIST SP 800-128](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-128.pdf).
- En sp4m2q4 la alternativa visible define CYOD por el catálogo. Se explicita que [NIST SP 800-124 rev. 2, apartado 5.1.3.3](https://nvlpubs.nist.gov/nistpubs/specialpublications/NIST.SP.800-124r2.pdf) describe la compra por el empleado. El curso usa una acepción más amplia. La propiedad y la autorización del uso personal deben comprobarse por separado. La corrección de sp4m2q5 explica la separación del [perfil de trabajo de Android](https://support.google.com/work/android/answer/14772109?hl=en) y el alcance del borrado.

En local pasaron TypeScript, la compilación, 760 pruebas con una omitida y 21 recorridos de teclado en Chromium. Se compararon las alternativas barajadas con el banco compilado, el foco y el idioma. Se inspeccionaron las capturas móvil y de escritorio. Las huellas de los 275 recursos audiovisuales coinciden. En las 879 preguntas se conserva el SHA-256 aa513ed8bdda2cf8d10dfc15cbd81ecbb20d648acc73ee9ad752c01397b5ec41 de identificadores, enunciados, opciones, respuesta y objetivos.

El auditor encuentra cero errores deterministas. En el lote señala una posible pista por longitud en sp4m2q5. La opción válida detalla tanto el método de gestión como el alcance del borrado. Se conserva la redacción para mantener la correspondencia con los errores guardados. Conviene revisar los distractores en una futura revisión del enunciado. El vídeo de sp4m2 aborda otro apartado de la lección, indicado por su título. Para el caso de compra de teléfonos interesa el enlace al objetivo 4.1.

## XP de los simulacros y lectura de los logros

Las capturas de la PR #224 reproducen un intento en blanco al expirar el examen con una recompensa de 40 XP. El resultado de GCTI omitía la diferencia entre fallo y omisión. En la primera comprobación del 75 % aparecieron 200 XP en un perfil nuevo. Corresponden a 100 por la nota de aprobado y 100 por un logro que se concede una sola vez. Otro logro de 150 XP se llamaba «GCTI slayer» aunque su condición también admitía resultados de Redes. Se cambian los textos y se mantienen las condiciones, los identificadores, las cifras y las fechas.

Las pruebas de estado comprueban los límites del 70 % y del 75 %, el hito del 85 %, cada aviso, los puntos acumulados y la repetición sin duplicar logros. El resumen de los dos exámenes comunes distingue omisiones y errores. Los porcentajes por dominio de Redes se identifican como aciertos antes de descontar fallos. El contador de combo permanece junto a su etiqueta.

En la primera ejecución de axe a 320 px se detectó contraste insuficiente en los requisitos de logros pendientes. Al eliminar la transparencia se mantiene la distinción de color entre conseguidos y pendientes, junto a la marca de fecha. También se identifica cada estado con texto para lectores de pantalla.

Tras el ajuste pasaron 765 pruebas con una omitida, TypeScript, la compilación, 21 perfiles ficticios de la versión 3 en la sala de logros sin infracciones detectadas por axe, 14 exámenes completos, 21 recorridos de interrupción y 21 de quiz. Se comprobaron los tres itinerarios y los siete anchos en las vistas compartidas. Las pruebas conservan la fecha de ambos logros y los XP históricos y verifican la visibilidad de la nota tras el tiempo límite. En móvil se comprueba que la etiqueta y el contador de combo compartan línea incluso si el emoji usa otra fuente. Se inspeccionaron las capturas móvil y de escritorio. Los SHA-256 de los 275 recursos audiovisuales publicados coinciden.

## ENS · Responsabilidades y revisión del riesgo

Antes de editar había 22 explicaciones por alternativa en 56 preguntas de la sección. La revisión de ocho enunciados amplía las correcciones con 32 comparaciones y deja la cobertura en 30/56. Se contrastó el [Real Decreto 311/2022 consolidado en el BOE](https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191), consultado el 14 de diciembre. Los artículos 2.3, 5, 11 a 13 y 41 delimitan el ámbito contractual, la política, los requisitos, la independencia y la categorización. El artículo 28.2 identifica quién firma la Declaración de Aplicabilidad. El artículo 31 y el anexo III, apartado 1.1.d, diferencian los plazos del análisis de riesgos y la auditoría.

El validador da cero errores deterministas. En las ocho preguntas señala que los objetivos existen en la lección sin un código por pregunta. Revisión manual de op6m1 según el orden de objetivos de la lección. Las preguntas 3 y 4 tratan el ámbito (objetivo 1), la 5 y la 7 los responsables (5), la 6 los requisitos (3) y la 8 la estructura (2). En op6m6 la 7 trata la competencia de aprobación (4) y la 8 desarrolla la gestión de riesgos (1).

En local pasaron TypeScript, la compilación, 766 pruebas con una omitida, 14 recorridos en Chromium con teclado, comprobación del orden y foco, y la comparación de 275 recursos audiovisuales. Se inspeccionaron las capturas a 390 y 1366 px. La huella del contenido evaluable de las 879 preguntas coincide con la anterior.

## Security+ · Evidencias, intención y gestión de equipos

El banco compilado en 3fca5c84 conservaba 60 correcciones genéricas de 60 en el segundo dominio. En sp2m1q1 se repetía en cada alternativa una conclusión injustificada sobre el plazo en que un grupo criminal necesariamente habría obtenido dinero. La nueva corrección señala la incertidumbre de la inferencia. Las siete preguntas de sp2m1 distinguen motivación, relación de confianza, recursos e intención. Fuentes consultadas el 14 de diciembre, [Centro Canadiense de Ciberseguridad](https://www.cyber.gc.ca/en/guidance/introduction-cyber-threat-environment) y [CISA, guía de riesgo interno](https://www.cisa.gov/sites/default/files/2022-11/Insider%20Threat%20Mitigation%20Guide_Final_508.pdf).

En sp2m3q5 se separa la comprobación independiente de la petición de la aprobación por otra persona, conforme a las recomendaciones del [FBI sobre fraude en pagos](https://www.fbi.gov/how-we-can-help-you/common-frauds-and-scams/business-email-compromise). En sp2m3q6 se diferencia la intención del autor de la de quien comparte el mensaje, según la [definición de UNESCO](https://www.unesco.org/en/query-list/d/disinformation).

En sp2m8q3, q5 y q8 se comparan la configuración de referencia, el registro de activos, la retirada de datos y la autorización por función. Referencias [NIST SP 800-53 rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), controles CM-6, CM-8 y AC-6, y [NIST SP 800-88 rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final). La alerta de longitud de sp2m8q3 es pertinente porque la alternativa correcta describe el estado esperado y su corrección. Se mantienen los textos de opción y su correspondencia con el historial. Queda por equilibrar la longitud de los distractores.

Se revisaron 12 preguntas y 48 alternativas. Quedan 48 genéricas en el dominio y 114 en el curso. Cero errores estructurales. Las 879 preguntas conservan su huella de enunciado, opciones, respuesta, identificador y objetivo. Pasaron 767 pruebas y una quedó omitida. Se comprobaron TypeScript, la compilación, 275 recursos audiovisuales, 21 recorridos locales de teclado en Chromium con comprobación del barajado y capturas a 390 y 1366 px.

## Pistas por longitud en Security+ y compatibilidad

Con 7192c0f3 se reprodujeron ocho avisos de longitud en Security+. Se revisan los distractores de sp1m7q4, sp1m7q6, sp2m8q3, sp4m2q5 y sp4m9q6. Las cuatro alternativas se mantienen en el mismo orden y con el mismo significado. Se conserva literalmente la opción válida. Entre los ejemplos se distingue la respuesta de estado que acompaña al certificado de la publicación de una lista de revocación, según [RFC 6961](https://www.rfc-editor.org/rfc/rfc6961.html) y [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html). Para los otros casos se mantienen las fuentes de gestión de dispositivos, configuración y automatización de sus lotes originales. Quedan tres avisos para revisar en sp2m5q4, sp4m2q2 y sp7m1q7.

El SHA-256 de los 879 registros ordenados por ID con enunciado, texto de respuesta válida, índice y objetivos se mantiene en 2d4714ed30900b66bf55893ea0e54bd8dc324ebdc438ca80c8394839f390a53b. La huella que incluye todos los distractores cambia a fe43738673c670e0e8e6e5edbd47bdf2ead58ec41f6281855a21dad621da3e34. El cuaderno admite exclusivamente las parejas de firmas revisadas. Se prueban todos los índices incorrectos y la omisión en cada pregunta. El control sigue rechazando invertir las opciones o cambiar el índice válido.

En local pasaron 772 pruebas, una omitida, TypeScript, la compilación, 28 recorridos de quiz con comprobación del barajado, ocho series anteriores, 21 perfiles de cuaderno y el Sprint de 40 omisiones con sesiones de 3, 5 y 10. Cero errores de estructura. Se inspeccionaron las capturas móvil y de escritorio y se cotejaron 275 recursos audiovisuales.

## Progreso general cuando falla el almacenamiento

Con 52042053 y un perfil de prueba se reprodujo en Pages un fallo al confirmar una respuesta de GCTI con la cuota agotada. El error interrumpió la corrección. También se comprobó que la primera respuesta podía sustituir un perfil con JSON roto o de una versión futura. El objetivo es que la corrección siga siendo utilizable, se avise de la pérdida potencial y se conserve el perfil anterior.

La PR #231 comprueba la versión y los contenedores principales antes de hidratar el perfil general. No intenta reparar todos los campos anidados ni fusionar cambios concurrentes. Si la lectura inicial falla se impide guardar sobre la copia local durante esa sesión. Si falla solo la escritura, el próximo cambio reintenta guardar el estado completo en memoria. Los errores que el cuaderno no pudo guardar durante una falta de espacio no se pueden reconstruir. No se toca el formato de sincronización, ni se ha probado con cuentas reales.

En local pasaron 792 pruebas, con una omitida, TypeScript y compilación. Se compararon por SHA-256 los 275 recursos publicados de vídeo con la salida local sin WAV, 121.222.599 bytes. En Chromium se comprobaron 105 escenarios de almacenamiento en los tres itinerarios a 320, 360, 390, 768, 1024, 1366 y 1920 px. El guion `scripts/check-storage.cjs` incluye cuota agotada y recuperada, acceso denegado, perfil dañado, versión futura y cuaderno dañado. Se inspeccionaron las capturas a 390 y 1366. Además pasaron siete cambios de itinerario, tres comprobaciones con pestañas anteriores al reinicio y 21 recorridos por cada función de lectura, cuaderno y quiz, con un Sprint adicional de 40 omisiones y series de 3, 5 y 10.

La comparación de descargas y tiempos frente a 5820e774 se detalla en el [informe](informe-alertopolis-2026-12-13.md) y en los [datos de 288 cargas](lectura-local/mediciones-5820e774-pr231.jsonl).

## Firma electrónica y servicios de confianza

En la compilación anterior las ocho preguntas de op6m7 tenían una explicación global y ninguna disponía de justificación individual de las alternativas. Se añadieron 32 comparaciones, manteniendo las ocho respuestas y la huella conjunta de las 879 preguntas, alternativas, soluciones y objetivos. Las correcciones separan la firma de una persona, la autenticación del portal, el origen de un documento y la constancia de su fecha.

Se contrastaron los artículos 3, 20, 25, 35 y 41 de [eIDAS](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A02014R0910-20241018), 4 y 16 de la [Ley 6/2020](https://www.boe.es/buscar/act.php?id=BOE-A-2020-14046), 38, 41 y 42 de la [Ley 40/2015](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10566) y 9 y 11 de la [Ley 39/2015](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565).

En local pasaron TypeScript, la compilación, 793 pruebas con una omitida y la comparación de 275 recursos audiovisuales. Se recorrió el quiz de Redes en siete anchos de Chromium con teclado, comprobación del foco y comparación del texto visible de cada opción con su explicación tras barajar. Se inspeccionaron las capturas a 390 y 1366 px.

## Conectividad e identidad en Security+

En d4ed4840 las ocho preguntas de sp3m5 y cinco de sp4m2 conservaban explicaciones genéricas. Se revisaron sp3m5q2, q3, q4, q6 y q7 y sp4m2q1–q3. Las 32 comparaciones reducen de 114 a 106 las correcciones genéricas pendientes.

En sp4m2q2 se afirmaba que SAE eliminaba el intercambio de cuatro mensajes. Se corrigieron tanto la explicación como el texto largo de la opción fuente. El texto abreviado que se muestra al estudiante ya era correcto y se conserva. La [documentación de Extreme Networks](https://documentation.extremenetworks.com/WiNG/7.9.3/WING_CLI_REF/GUID-D237A63F-B31E-42CD-BF97-B27003EF0931.shtml) distingue el acuerdo inicial y el uso de la clave maestra en el intercambio posterior. En sp4m2q3 se decía que EAP-TLS eliminaba las credenciales. Los certificados también son credenciales. Se contrastaron [los requisitos de certificados de Microsoft](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/certificate-requirements-eap-tls-peap), los roles de [RFC 3580](https://www.rfc-editor.org/rfc/rfc3580.html) y las [mediciones de cobertura de Cisco](https://www.cisco.com/c/en/us/support/docs/wireless/5500-series-wireless-controllers/116057-site-survey-guidelines-wlan-00.html).

Para los demás casos se revisaron [las rutas de VPN](https://learn.microsoft.com/windows/security/operating-system-security/network-security/vpn/vpn-routing), [las conexiones entre pasarelas de RFC 4301](https://www.rfc-editor.org/info/rfc4301/), [la integración de conectividad y seguridad en SASE](https://www.cisco.com/c/en/us/products/collateral/plus-as-a-service/secure-connect-now-ds.html) y [las funciones de UTM](https://www.fortinet.com/resources/cyberglossary/unified-threat-management).

Pasaron TypeScript, la compilación, 794 pruebas y una omitida, el control de 275 recursos por SHA-256 y 14 recorridos con teclado en Chromium a siete anchos. La huella de las 879 preguntas compiladas con sus alternativas, soluciones y objetivos coincide con la de d4ed4840. Se inspeccionaron las capturas a 390 y 1366 px. En esta última se observó que una pregunta sobre cookies enlazaba al vídeo sobre WPA3 de la lección. Queda revisar la pertinencia de ese enlace.

## Enlaces temáticos desde las correcciones y el cuaderno

En la [captura anterior](lectura-local/sp4m2-sae-1366.png) se observa el enlace de WPA3 tras la pregunta de cookies. El componente ofrecía cada vídeo integrado en la lección bajo todas sus preguntas. Se comprobó que los siete enunciados de sp4m2 corresponden a cuatro encabezados. Se anotan los destinos en cada pregunta, sin cambiar su identificador, y se comprueba la correspondencia de los encabezados al ejecutar las pruebas. No se guarda ningún índice nuevo en el perfil. Una edición de los bloques de la lección podría exigir actualizar los destinos. El resto de los bancos conserva enlaces a la lección completa.

La primera captura de la nueva navegación seguía mostrando la misma explicación repetida bajo las alternativas de cookies. Se revisaron las ocho comparaciones de sp4m2q6 y sp4m2q7 con el [estándar HTML](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html), la [sección 4.1.2 de RFC 6265](https://www.rfc-editor.org/rfc/rfc6265.html#section-4.1.2) y la [referencia de Set-Cookie de MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie).

Se verificaron TypeScript, compilación, 798 pruebas aprobadas y una omitida, 275 recursos audiovisuales por SHA-256 y la huella de las 879 preguntas compiladas. Pasaron 14 recorridos específicos de Security+, ocho sesiones antiguas, 21 recorridos de quiz y 21 de cuaderno en Chromium más el Sprint. En siete anchos se comprobó el destino de cada pregunta, la presencia del vídeo solo en los dos casos de autenticación, el acceso con teclado al bloque de aplicaciones y la recuperación del foco al recargar. También se ensayó el salto a movilidad desde una sesión guardada con la redacción anterior. Se revisaron las capturas a 390 y 1366 px.

## Reconstrucción de la búsqueda y descarga del enlace de repaso

Se reprodujeron dos criterios de espera en [96 cargas históricas](lectura-local/busqueda-cfef0ff0-5613e1a2.jsonl). Se contrastaron cfef0ff0 y 5613e1a2, con 24 pares para cada espera. En ambos casos se alternó el orden de compilación. Se completó la búsqueda de DNS en los 96 casos. Las diferencias medianas emparejadas de primera interacción fueron +11,5 ms con la espera de texto y +7 ms con la lista de resultados. No se pudo reproducir el incremento histórico de 370 ms. Faltan las trazas originales para identificar la causa exacta. La reconstrucción de la segunda compilación difiere de aquella en 17 bytes decodificados.

Tras observar una petición adicional de 75 bytes en el quiz y el examen de la PR #234, se integró la construcción de enlaces en el módulo de repaso que ambas páginas ya cargaban. Se hicieron 24 pares por ruta con seis rutas tanto frente a [132b5174](lectura-local/mediciones-132b5174-pr235.jsonl) como frente a [5820e774](lectura-local/mediciones-5820e774-pr235.jsonl). En total se midieron 672 cargas entre las tres series, sin otras compilaciones ni pruebas simultáneas del proyecto. Las tablas, diferencias emparejadas y comandos figuran en el [informe](informe-alertopolis-2026-12-13.md).

Pasaron 801 pruebas con una omitida, TypeScript, compilación y los 275 recursos audiovisuales. Las tres pruebas nuevas distinguen métodos de espera, rechazan series incompletas o desordenadas y preservan el formato anterior. En Chromium se comprobaron 14 recorridos de enlaces, ocho sesiones anteriores, 21 quizzes, 21 cuadernos más Sprint y 42 recorridos de búsqueda y examen. Se revisaron las capturas móvil y de escritorio del enlace a la lección.

## PR #236 · Mantener el repaso espaciado cuando se agota la cuota

En producción con 2af7f24c se simuló un registro vencido con una repetición válida. Al bloquear únicamente la escritura del cuaderno durante la apertura de la solución y volver a permitirla justo antes del acierto, los tres itinerarios registraron dos repeticiones e indicador de práctica falso. El aviso seguía visible aunque la escritura posterior había funcionado.

Se conserva como máximo un borrador por itinerario en la pestaña, con el mismo límite de 400 filas y 200.000 caracteres serializados. Antes de reintentar se cotejan la generación del perfil y la copia original del cuaderno. Una discrepancia impide la escritura. No se fusionan cambios concurrentes ni se garantiza atomicidad entre pestañas. Se necesita una lectura válida inicial. El borrador no sustituye al guardado permanente ni conserva cambios tras cerrar o recargar.

Se ejecutó `scripts/check-review-quota.cjs` en los tres itinerarios y siete anchos. Tras ver la solución, el acierto inmediato mantuvo una repetición y quedó marcado como práctica. Una omisión con cuota agotada se pudo guardar una sola vez. Tras simular dos visitas posteriores se verificaron los dos mensajes, la salida de pendientes y la conservación en el historial sin próxima fecha. También se ensayó la ida y vuelta al panel. Las capturas permitieron detectar y eliminar la respuesta correcta duplicada y separar los botones de resumen y pausa. Se comprueba la distancia entre ambos controles y la visibilidad efectiva del foco.

En local pasaron TypeScript, compilación y 804 pruebas con una omitida. Se verificaron 21 casos de cuota del repaso, 105 de almacenamiento general, tres de pestañas antiguas, 21 de cuaderno, 21 de quiz y siete de cambio de itinerario, más Sprint. Coinciden los 275 recursos audiovisuales y la huella de las 879 preguntas compiladas. Se revisaron las capturas móvil y de escritorio. Los tamaños decodificados locales fueron 452.139 bytes en quiz, 1.098.029 en tarjetas y 1.096.336 en glosario. La comparación emparejada de tiempos anterior corresponde a la PR #235.

## PR #237 · Identificación de preguntas con teclado y ampliación

En ed5f13a7 se abrieron tres errores ficticios por itinerario a 320 px. El árbol de Chromium repetía los mismos nombres de control y carecía de encabezados por error y grupo de respuestas. La altura del desplegable era de 40 px. El análisis automático con axe no detectó infracciones en ese estado.

El guion `scripts/check-notebook-access.cjs` recorre tres itinerarios y once configuraciones por itinerario. Incluye texto al 200 % en los siete anchos, vista normal a 390 y 1366, horizontal a 768 × 320 y zoom nativo al 200 % con una extensión temporal y perfil desechable de Chromium. En las 33 combinaciones se comprobaron cinco estados con axe, 165 análisis sin infracciones detectadas. Se verificaron los nombres en el árbol de accesibilidad, el idioma declarado, el orden de tabulación, el foco por teclado y la ausencia de desplazamiento horizontal de la página. Se utilizó `elementFromPoint` sobre el foco antes de recolocar la pantalla para las capturas.

La primera captura de Playwright de la página desplazada con zoom nativo apareció uniforme aunque la prueba del árbol pasaba. Se reprodujo en cuatro capturas consecutivas. La captura de la superficie visible de Chromium mostró el contenido en las cuatro. El guion se sirve de esa superficie, rechaza imágenes sin suficientes píxeles claros y conserva muestras para inspección visual. Se revisaron las capturas a 390 px con y sin texto ampliado y a 1366 px con zoom real. No se verificaron la voz de un lector real ni un teclado táctil físico.

En local pasaron 804 pruebas y una quedó omitida. Se verificaron TypeScript, la compilación y los 275 recursos audiovisuales. A los 33 recorridos de accesibilidad se suman 21 de cuota, 21 de cuaderno, un Sprint, 21 de reanudación, ocho de compatibilidad y tres comprobaciones de barajado.

## PR #238 · Prioridades, plazos y fuentes de GCTI

En 189abbdd faltaban las explicaciones por alternativa en 18 preguntas seleccionadas de s1m2, s1m4, s1m5 y s3m1. Se añadieron 72 comparaciones. Se comprobó que la pregunta sobre el plazo de entrega separa pertinencia y oportunidad, que la de registros existentes distingue producir una respuesta de recoger información nueva y que el límite temporal forma parte de la conclusión.

La lección usa expresamente la edición de 2013 de [JP 2-0, capítulo I, pp. I-8 a I-10](https://www.usna.edu/Training/_files/documents/References/2C%20MQS%20References/2015-2016%20MQS/Joint%20Publication%20JP%202-0%20Joint%20Intelligence.pdf#page=27) como modelo histórico para una empresa ficticia. La adaptación de responsabilidades al CISO es una analogía del curso. No se presenta la publicación de 2013 como doctrina actual. Para el análisis se revisaron [ICD 203](https://archive.dni.gov/files/documents/ICD/ICD-203.pdf), [el modelo de Robert M. Lee](https://www.robertmlee.org/cyber-intelligence-part-5-cyber-threat-intelligence/), [NIST SP 800-30 Rev. 1, tarea 2-1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-30r1.pdf) y [NIST SP 800-150](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-150.pdf). Para interpretar el alcance de las observaciones se contrastaron [NIST SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf), [RFC 7011](https://www.rfc-editor.org/rfc/rfc7011.html) y [RFC 9162](https://www.rfc-editor.org/rfc/rfc9162.html).

La huella de las 879 preguntas compiladas con sus alternativas, soluciones y objetivos se mantuvo. El validador no encontró errores deterministas. Persiste la concentración de 41 de 46 claves de la sección 3 en el segundo índice original. El quiz baraja la presentación y la prueba comprueba las parejas de texto y explicación visibles. Se conservó el orden de los datos originales. Pasaron 805 pruebas locales con una omitida, TypeScript, compilación, 275 comparaciones audiovisuales y 28 recorridos del quiz en Chromium. Se revisaron las capturas a 390 y 1366 px.


## PR #239 · Decisiones operativas de Security+

En 0b663b53 quedaban 38 preguntas con corrección genérica en la sección 4. Se sustituyeron once con 44 explicaciones de alternativas. Se retiró de la corrección de sp4m1q1 la suposición de que la cámara estaba accesible desde internet. La pregunta solo menciona una interfaz web. En sp4m5q3 se diferencia la puntuación base de las métricas de amenaza y de entorno. El ejemplo de sp4m5q6 presenta un criterio de revisión que depende de la organización, sin atribuir a todas las auditorías un requisito idéntico.

Fuentes consultadas para la configuración y los tiempos de respuesta de equipos industriales, [NIST SP 800-53 Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) y [SP 800-82 Rev. 3](https://csrc.nist.gov/pubs/sp/800/82/r3/final). Para priorización, tratamiento del riesgo y excepciones se revisaron [FIRST CVSS 4.0](https://www.first.org/cvss/v4.0/user-guide), [NIST IR 8286B](https://csrc.nist.gov/pubs/ir/8286/b/upd1/final) y [CSF 2.0, ID.RA-06 y 07](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf). Para la correlación y revisión de alertas se contrastaron [SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf) y [la guía de Microsoft](https://learn.microsoft.com/en-us/defender-xdr/investigate-alerts).

Pasaron TypeScript, la compilación, 806 pruebas con una omitida, los 275 recursos audiovisuales por SHA-256 y 21 recorridos en Chromium con REVIEW_EVIDENCE=exceptions. Se inspeccionaron capturas a 390 y 1366 px. La huella conjunta de las 879 preguntas, alternativas, objetivos y soluciones sigue siendo fe43738673c670e0e8e6e5edbd47bdf2ead58ec41f6281855a21dad621da3e34. El validador no encontró errores deterministas.


## PR #240 · Conservar el trabajo en la evaluación independiente

En e0cc1830, con un perfil ficticio de Chromium en Pages, se simuló un fallo de cuota solo para alertopolis-security-learning-v1 después de iniciar la forma A. La primera respuesta se perdió al marcar la pregunta. La combinación de datos daba preferencia a la copia anterior del navegador incluso después de una escritura fallida.

Ahora se conserva el estado pendiente en memoria y se compara la copia leída con la que sirvió de base al cambio antes de reintentar. Una versión desconocida, un fallo inicial de lectura o datos ilegibles impiden escribir sobre ese cuaderno. La comparación y la escritura son operaciones separadas. No se garantiza atomicidad entre pestañas ni se reconstruyen respuestas que ya se perdieron. No se añadieron datos al perfil sincronizado, campos al fichero de evidencias ni cambios de puntuación.

Pasaron 813 pruebas con una omitida, TypeScript, la compilación y los 275 recursos audiovisuales. En Chromium se usaron los siete anchos en tres pruebas.

- scripts/check-security-quota.cjs cubre las formas A, B y C y la salida de fundamentos. En 28 recorridos se comprueban respuesta, marca, identificador y hora límite tras guardar y recargar. A 390 px se cancela una recarga real en cada evaluación. Se comprobó el botón por teclado y con elementFromPoint. Se revisaron las capturas y axe a 390 y 1366 px en la forma A.
- scripts/check-assessment.cjs recorre tres tipos de pregunta en cada simulacro, con 21 combinaciones y seis comprobaciones axe.
- scripts/check-interruption.cjs verifica en 14 combinaciones los exámenes comunes y en siete el acceso independiente desde Security+.

Se observó además que al recargar desde el segundo elemento se vuelve al primero. La conservación de la posición se evalúa por separado.


## PR #241 · Posición en evaluaciones independientes

Al recargar después de avanzar al segundo elemento, la página volvía al primero porque el índice solo existía en el componente. Ahora, al navegar, se conserva un marcador local de hasta 1024 caracteres por evaluación en alertopolis-assessment-position-v1 seguido del identificador de la forma. Guarda la versión, el intento, la revisión y el identificador de la pregunta. No incluye las opciones seleccionadas. No se exporta ni se sincroniza. Si se navega simultáneamente en dos pestañas del mismo intento prevalece la última posición que se haya podido guardar.

Una reordenación conserva el destino por identificador. Se descartan para la navegación los marcadores de preguntas eliminadas, intentos ajenos, vencidos o entregados y revisiones distintas. Si el navegador no permite guardar la posición, se recomienda anotar el número. No se reinicia el reloj ni se modifica la corrección.

En local pasaron TypeScript, la compilación, 819 pruebas con una omitida y las 275 comparaciones audiovisuales. scripts/check-security-position.cjs cubre las cuatro evaluaciones en siete anchos. Se recargó tras cambiar el ancho, se salió a la pantalla de evaluaciones y se volvió con Atrás. Se comprobó el mismo enunciado, el foco por teclado con elementFromPoint, la marca y la igualdad del intento almacenado. A 390 px también se agotó el reloj simulado y se comprobó que un intento nuevo comienza por el primer elemento. La prueba espera la salida efectiva del formulario antes de volver. Se inspeccionaron las capturas a 390 y 1366 px. Se repitieron además 28 comprobaciones de cuota y 21 de los tres tipos de pregunta en simulacros. Los tres scripts suman diez análisis con axe.


## PR #242 · Conmutación, encaminamiento y wifi

En 50e724a1 había 22 preguntas sin comparación en la primera sección de Redes. Se revisaron op1m3q1–6 y q8, op1m4q1 y q3–8 y op1m5q2–8, con 84 justificaciones por alternativa. Los ejercicios explicitan los supuestos que condicionan la solución, como el reparto habitual por flujo, una elección inicial en OSPF, los valores predeterminados del fabricante o el ancho de los canales de radio.

Fuentes contrastadas por tema

- Conmutación. Documentación técnica de Cisco sobre [campos de 802.1Q](https://www.cisco.com/c/en/us/support/docs/lan-switching/8021q/17056-741-4.html), [tabla de direcciones](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/cdp-lldp-mac-udld/cdp-lldp-mac-udld-configuration-guide/c-configure-mac.html), [RSTP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst3560/software/release/12-2_25_sea/configuration/guide/3560scg/swmstp.pdf#page=6), [encaminamiento externo entre VLAN](https://www.cisco.com/c/en/us/support/docs/lan-switching/inter-vlan-routing/14976-50.html) y [agregación de enlaces](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/etherchannel/etherchannel-configuration-guide.pdf#page=13).
- Encaminamiento. [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html#section-5.2.4.3), [distancias de Cisco](https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/15986-admin-distance.pdf#page=4), [elección inicial en OSPF](https://www.rfc-editor.org/rfc/rfc2328.html#section-9.4), [BGP](https://www.rfc-editor.org/rfc/rfc4271.html), [RIPv2](https://www.rfc-editor.org/rfc/rfc2453.html) y [VRRPv3](https://www.rfc-editor.org/rfc/rfc9568.html). Se conserva la terminología del enunciado y se explica el término activo de la RFC 9568.
- WAN y wifi. [Calidad de servicio en la RFC 4364](https://www.rfc-editor.org/rfc/rfc4364.html#section-14), [CAPWAP](https://www.rfc-editor.org/rfc/rfc5415.html), [planificación de canales](https://documentation.meraki.com/Wireless/Design_and_Configure/Architecture_and_Best_Practices/Channel_Planning_Best_Practices), [cuadro nacional de frecuencias de 2026](https://www.boe.es/eli/es/o/2026/07/10/tdf732/dof/spa/pdf#page=178), [itinerancia en dispositivos Apple](https://support.apple.com/en-hk/guide/deployment/dep98f116c0f/web), [potencia en destino](https://www.cisco.com/c/en/us/td/docs/solutions/Verticals/Lighting/Partner-Guide/DigBldg-Partner-Guide/DigBldg-Partner-Guide-doc.html) y [Wi-Fi 6E](https://www.cisco.com/c/en/us/support/docs/wireless/catalyst-9166-series-access-points/220526-configure-and-verify-wi-fi-6e-band-opera.html).

Pasaron TypeScript, la compilación, 820 pruebas con una omitida, las 275 comparaciones audiovisuales y 21 recorridos en Chromium con REVIEW_EVIDENCE=networks. Se inspeccionaron las capturas a 390 y 1366 px. Las 879 preguntas con sus opciones, soluciones y objetivos mantienen la huella fe43738673c670e0e8e6e5edbd47bdf2ead58ec41f6281855a21dad621da3e34. La auditoría automática dio cero errores deterministas.


## PR #243 · Medidas, auditoría y responsabilidades del ENS

En 8869e832 quedaban 18 preguntas de la sección sin explicación por alternativa. Se revisaron las ocho de op6m3, las preguntas 3 a 7 de op6m4 y las 3 a 6 de op6m6. Son 68 justificaciones. Se conservó sin editar op6m4q8. No se pudo confirmar con una fuente primaria el estado exacto de la transposición española de NIS2 a 26 de noviembre de 2026 y el número de asunto que cita la corrección. La [ficha de medidas nacionales en EUR-Lex](https://eur-lex.europa.eu/legal-content/ES/NIM/?uri=CELEX%3A32022L2555) no devolvió datos suficientes para ese corte histórico.

En el [Real Decreto 311/2022](https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191) se contaron las filas de medidas del anexo II por prefijo, con 4 organizativas, 33 operacionales y 36 de protección. Se comprobaron los apartados 2 y 6 del anexo, org.4.8, op.cont, op.acc.5, op.exp.8 y mp.info, además de los artículos 28 y 31 a 33. Se aclara la condición que presupone op6m4q3 sobre la posible repercusión del cambio en las medidas requeridas.

La [instrucción de auditoría](https://www.boe.es/buscar/act.php?id=BOE-A-2018-4573) fija el mes para la presentación del plan. La [instrucción de informe del estado, III.2 y III.3](https://www.boe.es/buscar/act.php?id=BOE-A-2016-10108) admite la delegación y distingue el mínimo anual. La [instrucción de notificación, IV.3](https://www.boe.es/buscar/act.php?id=BOE-A-2018-5370) incluye el impacto alto en el supuesto planteado. Para requisitos y orientación sobre controles se contrastaron las fichas de [ISO/IEC 27001](https://www.iso.org/standard/27001) e [ISO/IEC 27002](https://www.iso.org/standard/75652.html).

Pasaron TypeScript, la compilación, 821 pruebas con una omitida, los 275 recursos audiovisuales por SHA-256 y 21 recorridos de Chromium con REVIEW_EVIDENCE=compliance. Se inspeccionaron las capturas a 390 y 1366 px. Las 879 preguntas con opciones, soluciones y objetivos mantienen la huella fe43738673c670e0e8e6e5edbd47bdf2ead58ec41f6281855a21dad621da3e34. El validador no encontró errores deterministas.


## PR #244 · Interpretación de mensajes de servicios de red

En be91955f quedaban 25 preguntas de servicios sin desglose. Se añadieron comparaciones a op3m1q7–8, op3m2q3–7, op3m3q6–7, op3m6q1 y op3m6q4–8. La primera lección de DNS ya tiene ocho de ocho.

- DNS. Se contrastaron la dirección inversa y el límite de UDP con las [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html), [3596](https://www.rfc-editor.org/rfc/rfc3596.html), [2181, sección 9](https://www.rfc-editor.org/rfc/rfc2181.html#section-9) y [7766](https://www.rfc-editor.org/rfc/rfc7766.html). El ejercicio de reenvío presupone una caché sin respuesta válida y los reenviadores de la lección. Se consultaron la [terminología DNS](https://www.rfc-editor.org/rfc/rfc9499.html), los [registros SRV de Microsoft](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/verify-srv-dns-records-have-been-created), los [códigos de IANA](https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml) y las especificaciones de [UPDATE](https://www.rfc-editor.org/rfc/rfc2136.html), [TSIG](https://www.rfc-editor.org/rfc/rfc8945.html) y [DS](https://www.rfc-editor.org/rfc/rfc4034.html#section-5).
- DHCP. Se matiza op3m3q6 porque [IANA registra TCP 647](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?search=647). Es un valor usado por [Windows Server](https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/dhcp-failover), sin exclusividad. Se contrastaron los [estados de Microsoft](https://learn.microsoft.com/en-us/windows/win32/api/dhcpsapi/ne-dhcpsapi-fsm_state) con el [borrador caducado](https://datatracker.ietf.org/doc/html/draft-ietf-dhc-failover-12), la [RFC 3074](https://www.rfc-editor.org/rfc/rfc3074.html) y la [RFC 8156](https://www.rfc-editor.org/rfc/rfc8156.html). Para IPv6 se revisaron la [marca M](https://www.rfc-editor.org/rfc/rfc4861.html#section-4.2) y la [RFC 9915](https://www.rfc-editor.org/rfc/rfc9915.html), que distingue el puerto de origen recomendado del destino obligatorio.
- Supervisión. Se comprobaron las [notificaciones SNMP](https://www.rfc-editor.org/rfc/rfc3416.html), [transporte](https://www.rfc-editor.org/rfc/rfc3417.html), [contadores](https://www.rfc-editor.org/rfc/rfc2863.html), [prioridad en syslog](https://www.rfc-editor.org/rfc/rfc5424.html#section-6.2.1), [límites de la entrega con TLS](https://www.rfc-editor.org/rfc/rfc5425.html#section-6.3), [UDP](https://www.rfc-editor.org/rfc/rfc5426.html) e [IPFIX](https://www.rfc-editor.org/rfc/rfc7011.html#section-10.1). La corrección de op3m6q6 aclara que la retransmisión de TCP no implica que la aplicación haya conservado el mensaje.

Pasaron TypeScript, la compilación, 822 pruebas con una omitida, 275 comparaciones audiovisuales y 28 recorridos locales en Chromium con REVIEW_EVIDENCE=services. Se inspeccionaron las capturas a 390 y 1366 px. La huella de las 879 preguntas con opciones, soluciones y objetivos se mantiene en fe43738673c670e0e8e6e5edbd47bdf2ead58ec41f6281855a21dad621da3e34. El validador no encontró errores deterministas.


## PR #245 · Infraestructuras de comunicaciones

En 1553ce85 quedaban 20 preguntas sin explicación por alternativa. Se revisaron op2m1q2, q4, q7 y q8, las ocho de op2m2 y las ocho de op2m3. La prueba de regresión comprueba que las 40 preguntas de la sección tienen el mismo número de comparaciones que de opciones.

- Campus. La [guía de Cisco](https://www.cisco.com/c/en/us/td/docs/solutions/CVD/Campus/cisco-campus-lan-wlan-design-guide.html) aconseja valorar un núcleo al conectar al menos tres distribuciones. Se distingue ese criterio de una obligación universal y los ejemplos de sobresuscripción de la fórmula de la [RFC 7938](https://www.rfc-editor.org/rfc/rfc7938.html). Se contrastaron la [separación de tablas](https://www.cisco.com/c/en/us/td/docs/IIOT/switches/ie3x00/config/ip-routing/ip-routing/g_configuring-vrf-lite/vrf-lite_configuration_guidelines.html) y las filas mp.com.4 y op.acc.6 del [anexo II del ENS](https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191).
- Túneles. La [RFC 7296](https://www.rfc-editor.org/rfc/rfc7296.html) permite usar el puerto 4500 aun sin NAT. El ejercicio de op2m2q1 presupone el inicio habitual y ESP nativo. Se comprobaron los ejemplos de negociación y renovación, el [registro de protocolos de IANA](https://www.iana.org/assignments/protocol-numbers), la [arquitectura IPsec](https://www.rfc-editor.org/rfc/rfc4301.html), la [encapsulación UDP](https://www.rfc-editor.org/rfc/rfc3948.html), el [cálculo de sobrecarga](https://www.rfc-editor.org/rfc/rfc4106.html#section-7) y las [RFC 8247](https://www.rfc-editor.org/rfc/rfc8247.html) y [9395](https://www.rfc-editor.org/rfc/rfc9395.html).
- Acceso remoto. Se contrastaron [NIST SP 800-77 Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-77r1.pdf), [SP 800-46 Rev. 2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-46r2.pdf), [SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf), [DTLS 1.3](https://www.rfc-editor.org/rfc/rfc9147.html), la [especificación de WireGuard](https://www.wireguard.com/papers/wireguard.pdf#page=14) y el [ejemplo mínimo de EAP](https://www.rfc-editor.org/rfc/rfc7296.html#section-2.16). El recuento de ocho mensajes se limita a ese diagrama.

Pasaron TypeScript, la compilación, 823 pruebas con una omitida, 275 comparaciones audiovisuales y 21 recorridos locales en Chromium con REVIEW_EVIDENCE=infrastructure. Se inspeccionaron las capturas a 390 y 1366 px. La huella de las 879 preguntas con opciones, soluciones y objetivos se mantiene en fe43738673c670e0e8e6e5edbd47bdf2ead58ec41f6281855a21dad621da3e34. El validador no encontró errores deterministas.


## PR #246 · Quórum, afinidad y TLS

En c0ca0518 faltaba el desglose de op4m1q5 y de los bancos de op4m3 y op4m5. Se añadieron 68 justificaciones para 17 preguntas. La prueba unitaria comprueba las 40 preguntas de las cinco lecciones y distingue la afinidad de la disponibilidad del estado. Se matiza op4m5q6 para acotar la persistencia por IP a los métodos del caso. En op4m5q8 se compara la duración de la operación con la estabilidad del camino, sin descartar categóricamente TCP.

- Se contrastaron el [quórum con dos nodos y testigo](https://learn.microsoft.com/en-us/windows-server/storage/storage-spaces/quorum), el [estado compartido](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/app-state?view=aspnetcore-10.0), los [modos de persistencia de HAProxy](https://docs.haproxy.org/3.2/configuration.html#4.2-cookie), su [protocolo PROXY](https://github.com/haproxy/haproxy/blob/master/doc/proxy-protocol.txt) y la [lectura previa del saludo en NGINX](https://nginx.org/en/docs/stream/ngx_stream_ssl_preread_module.html).
- Para HTTP y TLS se consultaron [Forwarded](https://www.rfc-editor.org/rfc/rfc7239.html), [cookies](https://www.rfc-editor.org/rfc/rfc6265.html), [SNI](https://www.rfc-editor.org/rfc/rfc6066.html#section-3), [ALPN](https://www.rfc-editor.org/rfc/rfc7301.html#section-3.2), [Client-Cert](https://www.rfc-editor.org/rfc/rfc9440.html), [ECH](https://www.rfc-editor.org/rfc/rfc9849.html) y la [ficha vigente de TLS 1.3](https://www.rfc-editor.org/info/rfc9846/). El [apartado 4.4.2](https://www.rfc-editor.org/rfc/rfc9846.html#section-4.4.2) recoge la solicitud de certificado.
- Se revisaron la [rotación histórica de direcciones DNS](https://www.rfc-editor.org/rfc/rfc1794.html) y la [estabilidad en anycast](https://www.rfc-editor.org/rfc/rfc4786.html).

Pasaron TypeScript, la compilación, 824 pruebas con una omitida, 275 comparaciones audiovisuales y 35 recorridos locales en Chromium con REVIEW_EVIDENCE=continuityOpo. Se inspeccionaron las capturas a 390 y 1366 px. La huella de las 879 preguntas con opciones, soluciones y objetivos se mantiene en fe43738673c670e0e8e6e5edbd47bdf2ead58ec41f6281855a21dad621da3e34. El validador no encontró errores deterministas.


## PR #247 · Identidad corporativa

En 86344f7f faltaban comparaciones individuales en 14 preguntas de identidad. Se revisaron op5m1q3–7 y op5m3q1 y q3–8. Las 48 justificaciones distinguen las condiciones de cada escenario, con especial atención a los valores predeterminados frente a las recomendaciones. Quedan fuera del lote op5m1q8 y op5m3q2.

- Para LDAP se contrastaron el [protocolo y los códigos de respuesta](https://www.rfc-editor.org/rfc/rfc4511.html#section-4.2), la [autenticación y los estados de autorización](https://www.rfc-editor.org/rfc/rfc4513.html), la [representación de filtros](https://www.rfc-editor.org/rfc/rfc4515.html#section-3) y la distinción de Microsoft entre [firma](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing) y [enlace de canal](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-channel-binding). Se explicita que el supuesto de Windows Server 2025 se refiere a un despliegue nuevo.
- Para Kerberos se revisaron las [recomendaciones del apartado 8.2 de la RFC 4120](https://www.rfc-editor.org/rfc/rfc4120.html#section-8.2), la [actualización criptográfica](https://www.rfc-editor.org/rfc/rfc8429.html), los valores de [vigencia](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-lifetime-for-user-ticket) y [renovación](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-lifetime-for-user-ticket-renewal), la [delegación restringida](https://learn.microsoft.com/en-us/windows-server/security/kerberos/kerberos-constrained-delegation-overview) y las [cuentas protegidas](https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/protected-users-security-group).
- Las fichas de [Windows](https://learn.microsoft.com/en-us/windows/whats-new/deprecated-features) y [Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server) distinguen la retirada de NTLMv1 del desuso de la familia. En op5m3q5 se matiza que la disponibilidad efectiva depende también de la directiva del equipo.

Pasaron TypeScript, la compilación, 825 pruebas con una omitida, 275 comparaciones audiovisuales y 35 recorridos locales en Chromium con REVIEW_EVIDENCE=accounts. En op5m1 y op5m3 se comprobó a 390 y 1366 px que cada alternativa de la comparación seleccionada cabe a lo ancho y que elementFromPoint alcanza tanto su primera como su última línea. Se inspeccionaron las capturas del bloque desplegado. La huella de las 879 preguntas con opciones, soluciones y objetivos se mantiene en fe43738673c670e0e8e6e5edbd47bdf2ead58ec41f6281855a21dad621da3e34. El validador no encontró errores deterministas.


## PR #248 · Recarga del quiz de lección

En 45325845, al recargar s1m1, sp1m1 y op1m1 se perdía la selección y reaparecía «Responder» incluso tras confirmar. El efecto de navegación al inicio de la página podía ocultar la corrección recuperada. La prueba detectó el fallo con elementFromPoint y se reprodujo a 390 px con la corrección de Redes a 803 px del borde superior en 800 px de alto. Se revela después de restablecer el desplazamiento de la ruta.

Se usa sessionStorage con clave alertopolis:quiz:v1 por identificador de lección, exclusivo de cada itinerario, y hasta 4096 caracteres por lección. Se comprueban generación, orden, firmas del banco, selección y respuestas. Se reconstruye la corrección con índices originales sin volver a llamar a recordAnswer. No se repite el aviso efímero de XP. Si falla la escritura se intenta quitar el borrador propio que ha quedado obsoleto y se avisa. Si se pierde acceso al almacenamiento, no se puede garantizar esa retirada. Duplicar una pestaña puede copiar su estado, sin coordinación posterior. El borrador y la persistencia del perfil no forman una transacción. No se modifican la sincronización ni las fórmulas.

832 pruebas aprobadas y una omitida. TypeScript y compilación correctos. check-quiz-resume.cjs comprueba en 21 combinaciones selección, confianza, corrección visible, siguiente pregunta, descarte o resultado y ausencia de doble registro. Añade cuatro fallos de almacenamiento y un recorrido atrás y adelante entre itinerarios. Se inspeccionaron capturas a 390 y 1366 px. check-quiz.cjs y check-interruption.cjs añaden 42 recorridos. Se mantienen los 879 enunciados, alternativas, soluciones y objetivos, sin errores deterministas. Coinciden 275 archivos audiovisuales por SHA-256.

### Medición frente a 45325845

Compilaciones separadas en tic-before248 y dist, sin compilar ni lanzar pruebas en paralelo. Se ejecutó measure-study.cjs con ROUNDS=24 y ROUTES=exam,exam-gcti,quiz/op1m1,search,cards,glossary. Se repitió solo glossary en otra serie de 24 pares. [Datos de las seis rutas](lectura-local/mediciones-45325845-pr248.jsonl) y [segunda serie del glosario](lectura-local/glosario-pr248.jsonl). Los registros incluyen dependencias y tareas largas. Se puede regenerar cada tabla con summarize-study.mjs. Las columnas temporales muestran mediana, p75, rango y recorrido intercuartílico en ms.

El quiz añade 1249 bytes de transferencia. La mediana de la diferencia emparejada de disponibilidad fue −48 ms con recorrido intercuartílico de 392 ms. Para la primera interacción fue −3,5 ms en quiz y +4,5 ms en búsqueda. No se infiere una mejora estable. Se respetan los presupuestos. A Flashcards le quedan 1000 bytes.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam | Base | 24 | 205435 | 644178 | 8 | 1252/1295/925–1488/124 | 136.5/163/105–268/36 | 66/81/64–98/16 | 203.5/223/57–347/103 |
| exam | Nueva | 24 | 205600 | 644541 | 8 | 1279/1301/882–1389/105 | 147/169/104–227/50 | 65.5/81/64–99/16 | 160.5/225/70–322/104 |
| exam-gcti | Base | 24 | 238955 | 727813 | 8 | 1303.5/1423/1133–1554/187 | 131/137/88–213/18 | 66/82/65–98/17 | 163/239/57–322/171 |
| exam-gcti | Nueva | 24 | 239120 | 728176 | 8 | 1308/1397/1222–1655/138 | 120.5/146/88–211/29 | 66/82/64–84/17 | 177.5/227/0–310/113 |
| quiz/op1m1 | Base | 24 | 147116 | 453106 | 8 | 1208/1243/900–1441/178 | 80/87/54–123/17 | 66/98/65–99/33 | 130/152/62–235/64 |
| quiz/op1m1 | Nueva | 24 | 148365 | 455783 | 8 | 1148/1228/879–1449/183 | 81.5/94/53–106/28 | 66/99/63–100/34 | 63.5/158/0–258/101 |
| search | Base | 24 | 465433 | 1574498 | 5 | 1346/1414/1185–1654/136 | 172/206/132–251/64 | 115/132/64–164/34 | 201/253/57–340/128 |
| search | Nueva | 24 | 465436 | 1574507 | 5 | 1338/1353/1188–1599/51 | 173/212/135–250/48 | 101/131/66–164/34 | 176.5/244/104–350/123 |
| cards | Base | 24 | 375151 | 1098996 | 4 | 1236/1274/1001–1356/141 | 117/129/69–155/34 | 83.5/99/67–131/16 | 192.5/248/50–336/118 |
| cards | Nueva | 24 | 375152 | 1099000 | 4 | 1219.5/1295/1011–1467/158 | 103/122/71–161/32 | 83.5/98/79–100/16 | 128.5/190/0–389/123 |
| glossary | Base | 24 | 374600 | 1097303 | 4 | 1602.5/1716/1197–2430/357 | 133.5/198/89–438/85 | 66/82/50–116/18 | 141/247/0–522/165 |
| glossary | Nueva | 24 | 374604 | 1097312 | 4 | 1477/1833/1189–2778/572 | 251.5/297/84–559/167 | 66/80/50–113/16 | 143/229/51–891/154 |

En el glosario las medianas de primera interacción pasan de 133,5 a 251,5 ms en la primera serie y de 121,5 a 119,5 ms en la segunda. La ralentización no se reproduce de forma estable.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| glossary | Base | 24 | 374600 | 1097303 | 4 | 1461/1525/1211–1743/255 | 121.5/329/86–504/229 | 65/66/47–83/17 | 150/287/0–409/221 |
| glossary | Nueva | 24 | 374604 | 1097312 | 4 | 1446/1497/1149–1679/238 | 119.5/280/86–631/180 | 64/65/45–97/16 | 112.5/230/0–335/169 |


## PR #249 · Límites de la evidencia en Security+

En 259797b4, sp4m6q1, q2 y q5, sp4m7q1, q3, q4, q6 y q7 y sp4m8q9 devolvían una comparación genérica que repetía las dos alternativas. Ahora cada pregunta recibe una explicación y cuatro razones específicas. En sp4m6q2 se explicita el supuesto de contenido legible. En sp4m7q1 se explica que el receptor decide y que un remitente externo puede estar autorizado. Las soluciones siguen siendo las mejores de las cuatro bajo los supuestos indicados. Conviene comprobar con alumnos si el enunciado permite distinguir estas condiciones antes de leer la corrección.

Para interpretar el volumen se consultaron [los contadores IPFIX de IANA](https://www.iana.org/assignments/ipfix/) y [la confidencialidad de TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html). Para el intercambio de comprobaciones se utilizó [NIST SP 800-126 Rev. 4](https://csrc.nist.gov/pubs/sp/800/126/r4/final). La distinción entre alineación e interpretación local de la política sigue [RFC 9989](https://www.rfc-editor.org/rfc/rfc9989.html). Para los controles del equipo se contrastaron [admisión de dispositivos](https://learn.microsoft.com/en-us/intune/device-security/integrate-network-access-control), [historial de cambios](https://learn.microsoft.com/en-us/azure/defender-for-cloud/file-integrity-monitoring-review-changes) y [políticas de SELinux](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/using_selinux/getting-started-with-selinux_using-selinux). La separación de redes se contrastó con [NIST, DMZ](https://csrc.nist.gov/glossary/term/DMZ) y el papel de cada ticket con [RFC 4120](https://www.rfc-editor.org/rfc/rfc4120.html).

El contador de explicaciones genéricas pasó de 27 a 18 en S4 y de 93 a 84 en Security+. Se mantienen las 879 preguntas con idénticos enunciados, opciones, claves y objetivos. Cero errores deterministas. 833 pruebas aprobadas y una omitida, TypeScript y compilación correctos. Con REVIEW_EVIDENCE=evidence, scripts/check-quiz.cjs verificó en Chromium las 26 preguntas de las tres lecciones a siete anchos y comparó las parejas de respuesta y explicación después de barajar. Se revisaron las capturas a 390 y 1366 px. Los 275 archivos audiovisuales coinciden por SHA-256.


## PR #250 · GCTI y la cobertura real de un registro

En 7765c6c9 las doce preguntas de s1m6 tenían corrección general y ninguna incluía el desglose por alternativa. Se revisaron las doce y se añadieron 48 explicaciones. En s1m6q4 se acota la ausencia de datos a las fuentes citadas. Una prueba calcula las fechas límite en UTC desde el 2 de julio de 2026 y verifica el intervalo desde el 27 de febrero.

Se siguió la clasificación de [Hutchins, Cloppert y Amin, p. 3](https://sustainability.lockheedmartin.com/content/dam/lockheed-martin/rms/documents/cyber/LM-White-Paper-Intel-Driven-Defense.pdf#page=3). Para metadatos de flujo se contrastaron [RFC 3954](https://www.rfc-editor.org/rfc/rfc3954.html), [RFC 7011](https://www.rfc-editor.org/rfc/rfc7011.html) y [el registro IPFIX](https://www.iana.org/assignments/ipfix/). La visibilidad de las solicitudes en un proxy HTTP depende tanto del [destino de la petición](https://www.rfc-editor.org/rfc/rfc9112.html#section-3.2.2) como del [formato del registro](https://www.squid-cache.org/Doc/config/logformat/). Para correlación y alcance se utilizaron [la documentación de Zeek](https://docs.zeek.org/en/v7.2.2/logs/dns.html), [los eventos de Sysmon](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/sysmon-events), [el evento 4688 de Windows](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4688) y [RFC 3227, reloj y volatilidad](https://www.rfc-editor.org/rfc/rfc3227.html).

834 pruebas aprobadas y una omitida. TypeScript, compilación y auditoría sin errores deterministas. Los 879 enunciados, alternativas, soluciones y objetivos mantienen su huella. Los 275 archivos audiovisuales coinciden. REVIEW_EVIDENCE=retention en scripts/check-quiz.cjs verifica a siete anchos que el banco completo mantiene las 48 relaciones entre opciones y explicaciones después de barajar. Al inspeccionar la primera captura se detectó que el ejemplo móvil variaba con el orden. Ahora se elige el cálculo de 125 días y se comprueba mediante elementFromPoint la visibilidad de los extremos de cada explicación en las capturas a 390 y 1366 px.


## PR #251 · Evitar aciertos espaciados tras recuperar una solución

Con 1f2e2e57 en Pages se simuló un fallo de tres días de antigüedad en op1m1, s1m1 y sp1m1. La recarga mostraba la respuesta confirmada pero mantenía attempted sin cambios. Al repetir de inmediato la solución en el cuaderno, las tres preguntas sumaban una repetición. Se conserva la fórmula de espaciado y se aplica la regla de consulta que ya tenía el cuaderno. No se recalculan intentos históricos.

La recuperación de la corrección y el regreso a la pestaña con la corrección abierta actualizan la hora de consulta. En los resultados del quiz de lección se agrupan las soluciones que alcanzan el 50 % de intersección con el viewport. Solo se actualizan filas existentes con identificador y firma compatibles en el itinerario de la lección. Si no cambia ninguna, se evita la escritura. No se guardan coordenadas ni eventos de navegación y no se envía información al servidor.

La intersección es una aproximación. Puede contar un vistazo al desplazarse, no detecta toda superposición ni una relectura si se mantiene la misma pantalla abierta. Sin IntersectionObserver se conserva la protección al recuperar la corrección pero falta la de la lista final. Esta intervención no modifica simulacros, pruebas de nivel ni jefes.

Se ejecutaron 835 pruebas con éxito y una quedó omitida. TypeScript y compilación correctos. Las pruebas unitarias cubren el milisegundo anterior a las 24 horas, el límite, el retroceso del reloj y una solución de otra versión. En Chromium se usaron check-quiz-recall, check-quiz-resume, check-notebook, check-quiz y check-interruption con los tres itinerarios y siete anchos. Pasaron 110 recorridos locales, además del Sprint en blanco y los repasos. Se verificaron el foco, el punto central del aviso con elementFromPoint y su asociación mediante aria-describedby. Las capturas de 390 y 1366 px se inspeccionaron visualmente. Falta prueba auditiva. Se mantienen la huella de las 879 preguntas y los 275 recursos audiovisuales.

### Medición frente a 1f2e2e57

Compilaciones separadas en tic-before251 y dist. Se utilizó scripts/measure-study.cjs con ROUNDS=24 y ROUTES=exam,exam-gcti,quiz/op1m1,search,cards,glossary. La primera invocación se detuvo antes de abrir Chromium por una ruta errónea del ejecutable. Se corrigió para usar la misma revisión 1248. No se ejecutaron pruebas ni compilaciones durante la comparación. Los [registros por carga](lectura-local/mediciones-1f2e2e57-pr251.jsonl) incluyen dependencias, orden y tareas largas. La tabla se regenera con scripts/summarize-study.mjs y muestra mediana, p75, rango y recorrido intercuartílico en ms.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam | Base | 24 | 205610 | 644541 | 8 | 1264.5/1308/950–1412/132 | 135/151/105–211/30 | 66/67/64–99/2 | 153.5/216/67–355/100 |
| exam | Nueva | 24 | 206146 | 645998 | 8 | 1258/1320/890–1400/232 | 136/154/104–209/34 | 66/81/63–100/16 | 212.5/236/0–342/103 |
| exam-gcti | Base | 24 | 239130 | 728176 | 8 | 1297/1463/1210–1653/194 | 133.5/137/89–196/20 | 66/66/64–82/1 | 164/222/0–313/122 |
| exam-gcti | Nueva | 24 | 239666 | 729633 | 8 | 1315.5/1385/966–1682/151 | 122.5/137/105–161/17 | 66/67/64–83/2 | 144.5/198/0–245/78 |
| quiz/op1m1 | Base | 24 | 148373 | 455783 | 8 | 1191.5/1256/891–1519/208 | 85.5/95/54–105/30 | 67/97/63–115/32 | 126/155/0–278/94 |
| quiz/op1m1 | Nueva | 24 | 148928 | 457274 | 8 | 1177/1254/915–1349/202 | 81.5/86/54–114/18 | 66.5/98/64–99/33 | 92.5/145/0–260/86 |
| search | Base | 24 | 465446 | 1574507 | 5 | 1359/1452/1188–1749/176 | 173/197/133–372/43 | 100/130/64–274/48 | 210/237/56–531/108 |
| search | Nueva | 24 | 465505 | 1574673 | 5 | 1302/1460/1197–1557/211 | 177/207/128–276/56 | 107.5/131/63–167/34 | 208.5/245/104–377/108 |
| cards | Base | 24 | 375164 | 1099000 | 4 | 1235.5/1283/1033–1358/116 | 100.5/127/71–212/40 | 83/99/80–130/17 | 131/215/0–287/149 |
| cards | Nueva | 24 | 375225 | 1099171 | 4 | 1216.5/1253/1058–1631/74 | 102/130/71–199/45 | 83/84/81–163/2 | 118.5/206/0–379/144 |
| glossary | Base | 24 | 374614 | 1097312 | 4 | 1475/1559/1125–2128/262 | 165/394/68–515/288 | 65/67/48–113/3 | 132/209/0–443/138 |
| glossary | Nueva | 24 | 374672 | 1097478 | 4 | 1489.5/1566/1225–2272/235 | 130.5/371/85–558/269 | 65/66/31–130/2 | 161/242/57–383/133 |

El quiz añade 555 bytes de transferencia. La mediana de la diferencia por pareja fue +13 ms para la disponibilidad y 0 ms en ambas interacciones. En búsqueda la primera interacción tuvo una diferencia emparejada de −18,5 ms con recorrido intercuartílico de 66 ms. Las medianas por versión fueron 173 y 177 ms. No se puede afirmar una mejora estable. Se mantienen los tres presupuestos y quedan 829 bytes decodificados de margen en tarjetas. Se ampliaron los casos con mayor dispersión en la primera interacción del glosario y en el tiempo de tareas largas del examen de Redes con [otros 24 pares por ruta](lectura-local/extra-pr251.jsonl).

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| glossary | Base | 24 | 374614 | 1097312 | 4 | 1534.5/1612/1203–2119/307 | 144.5/414/83–514/297 | 64/66/33–83/3 | 155/227/0–406/165 |
| glossary | Nueva | 24 | 374672 | 1097478 | 4 | 1515/1682/1208–2031/270 | 147.5/382/82–595/275 | 65/80/48–98/17 | 173.5/232/0–359/138 |
| exam | Base | 24 | 205610 | 644541 | 8 | 1276.5/1301/913–1397/170 | 142.5/149/113–188/27 | 66/81/64–83/16 | 166.5/192/60–241/69 |
| exam | Nueva | 24 | 206146 | 645998 | 8 | 1236/1314/929–1402/253 | 156.5/174/107–199/42 | 66/81/64–98/16 | 180.5/233/51–365/118 |

En la segunda serie la mediana de la primera interacción del glosario pasó de 144,5 a 147,5 ms. En el examen las tareas largas aumentaron en las dos series, de 153,5 a 212,5 ms y de 166,5 a 180,5 ms. Conviene aislar la carga del motor compartido en un equipo estable antes de atribuirle una causa.


## PR #252 · Servicios de red y continuidad de las preguntas revisadas

En 3b6a8aa2 faltaba el desglose de op3m3q8, op3m5q3 a op3m5q8 y op3m6q3. Se añadieron 32 explicaciones específicas y se revisaron las ocho correcciones generales. También se eliminaron referencias relativas a la posición que perdían sentido al barajar las alternativas.

En op3m6q3, «algoritmos de RFC vigentes» permitía defender la alternativa de la RFC 3414 original, que también describe autenticación y privacidad. Ahora el enunciado excluye expresamente sus algoritmos originales y exige que cada variante corresponda al documento citado. La clave permanece en el índice 2, contando desde cero. Se conserva el error previo mediante la equivalencia exacta de las firmas 333594 y 1975858213. El borrador de lección acepta las mismas equivalencias revisadas que el cuaderno y comprueba el identificador y la posición de cada pregunta. No acepta una clave distinta ni cambios de orden no revisados.

Para DHCP se compararon [la política de confianza de Cisco](https://www.cisco.com/c/en/us/support/docs/ip/dynamic-host-configuration-protocol-dhcp-dhcpv6/217055-operate-and-troubleshoot-dhcp-snooping.html), [las rutas de la opción 121](https://www.rfc-editor.org/rfc/rfc3442.html) y [los saltos del agente de retransmisión](https://www.rfc-editor.org/rfc/rfc1542.html). El 407 y los túneles se verificaron en [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html). Se distinguieron los registros IANA de [8080](https://www.iana.org/assignments/service-names-port-numbers?search=8080) y [3128](https://www.iana.org/assignments/service-names-port-numbers?search=3128) de la [convención de Squid](https://www.squid-cache.org/Doc/config/http_port/). Se contrastaron el [borrador histórico de WPAD](https://datatracker.ietf.org/doc/html/draft-ietf-wrec-wpad-01), el [registro DHCP de IANA](https://www.iana.org/assignments/bootp-dhcp-parameters) y la [interpretación de listas PAC en navegadores](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Proxy_servers_and_tunneling/Proxy_Auto-Configuration_PAC_file).

El puerto de autenticación se contrastó con [RFC 2865](https://www.rfc-editor.org/rfc/rfc2865.html) y el de contabilidad con [RFC 2866](https://www.rfc-editor.org/rfc/rfc2866.html). Para la VLAN se confrontaron los [atributos RADIUS de RFC 3580](https://www.rfc-editor.org/rfc/rfc3580.html#section-3.31) con la [opción 82 de DHCP](https://www.rfc-editor.org/rfc/rfc3046.html). Para SNMPv3 se distinguieron el [nivel de seguridad](https://www.rfc-editor.org/rfc/rfc3411.html), los [protocolos originales](https://www.rfc-editor.org/rfc/rfc3414.html), [SHA-2](https://www.rfc-editor.org/rfc/rfc7860.html) y [AES con clave de 128 bits](https://www.rfc-editor.org/rfc/rfc3826.html).

837 pruebas aprobadas y una omitida. TypeScript, compilación y auditoría sin errores deterministas. Sustituyendo en memoria solo el enunciado nuevo por el anterior se reproduce la huella SHA-256 fe43738673c670e0e8e6e5edbd47bdf2ead58ec41f6281855a21dad621da3e34 de los 879 enunciados, opciones, claves y objetivos. Coinciden los 275 recursos audiovisuales. En Chromium, REVIEW_EVIDENCE=protocols con check-quiz cubrió tres lecciones a siete anchos. Se inspeccionaron las capturas a 390 y 1366 px. check-review-compatibility cubrió nueve casos, incluido el borrador anterior de op3m6. check-quiz-resume y check-notebook añadieron 47 recorridos y el Sprint de 40 preguntas en blanco con repasos de 3, 5 y 10.

### Medición frente a 3b6a8aa2

Se alternaron 24 pares por ruta con scripts/measure-study.cjs para exam, exam-gcti, quiz/op1m1, search, cards y glossary, usando los directorios tic-before252 y dist sin pruebas ni compilaciones concurrentes. Los [registros de cada carga](lectura-local/mediciones-3b6a8aa2-pr252.jsonl) incluyen dependencias y tareas largas. La tabla de scripts/summarize-study.mjs presenta mediana, p75, rango y recorrido intercuartílico en ms.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam | Base | 24 | 206146 | 645998 | 8 | 1203.5/1260/921–1412/246 | 152/171/89–211/34 | 66/81/64–98/16 | 165.5/231/52–298/111 |
| exam | Nueva | 24 | 206186 | 646046 | 8 | 1226/1262/855–1375/227 | 146/153/109–209/19 | 66/80/63–99/15 | 210.5/264/55–435/122 |
| exam-gcti | Base | 24 | 239666 | 729633 | 8 | 1341/1400/1130–1623/141 | 135.5/150/88–209/31 | 66/67/62–99/2 | 166.5/224/0–316/107 |
| exam-gcti | Nueva | 24 | 239706 | 729681 | 8 | 1332/1465/1003–1623/221 | 135.5/154/103–201/34 | 66.5/81/64–83/16 | 200/225/63–333/98 |
| quiz/op1m1 | Base | 24 | 148928 | 457274 | 8 | 1121/1244/926–1389/232 | 82/95/55–126/23 | 66/98/64–99/33 | 119.5/134/0–219/65 |
| quiz/op1m1 | Nueva | 24 | 149032 | 457471 | 8 | 1105.5/1241/902–1458/270 | 84.5/93/54–128/18 | 66.5/98/64–100/33 | 118/168/0–288/101 |
| search | Base | 24 | 465505 | 1574673 | 5 | 1355/1478/1226–1605/189 | 191.5/230/122–322/65 | 106/131/66–196/49 | 226/289/67–360/148 |
| search | Nueva | 24 | 465544 | 1574721 | 5 | 1352.5/1429/1225–1615/130 | 173/198/135–276/47 | 98.5/115/67–210/32 | 198.5/232/56–296/106 |
| cards | Base | 24 | 375225 | 1099171 | 4 | 1206.5/1302/930–1412/228 | 116.5/124/71–142/26 | 83/98/81–117/16 | 193.5/233/0–324/106 |
| cards | Nueva | 24 | 375264 | 1099219 | 4 | 1240/1278/999–1341/155 | 107/117/72–150/15 | 84/99/81–132/16 | 153.5/231/55–314/108 |
| glossary | Base | 24 | 374672 | 1097478 | 4 | 1520/1732/1157–2153/364 | 130/167/85–491/64 | 66/81/32–166/32 | 167/279/50–480/217 |
| glossary | Nueva | 24 | 374711 | 1097526 | 4 | 1561.5/1635/1237–2079/200 | 129/163/69–476/70 | 64/66/48–98/3 | 171.5/289/0–787/171 |

El quiz añade 104 bytes de transferencia. La mediana de la diferencia por pareja fue −20 ms para la disponibilidad y +7,5 ms y 0 ms en las dos interacciones. En búsqueda la primera interacción tuvo una diferencia emparejada de −18,5 ms con recorrido intercuartílico de 77 ms. No se puede afirmar una mejora estable. Se mantienen los tres presupuestos y quedan 781 bytes decodificados de margen en tarjetas. En los exámenes de Redes y GCTI el tiempo de tareas largas tuvo una diferencia emparejada de +15 y +33 ms con recorridos intercuartílicos de 145 y 101 ms. Se ampliaron los dos exámenes y el glosario con [otros 24 pares por ruta](lectura-local/extra-pr252.jsonl).

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| glossary | Base | 24 | 374672 | 1097478 | 4 | 1520/1695/1264–1974/240 | 122/155/82–595/68 | 65.5/80/49–97/16 | 133/222/54–450/153 |
| glossary | Nueva | 24 | 374711 | 1097526 | 4 | 1533/1600/1103–2047/245 | 125/261/87–493/160 | 65/68/32–81/5 | 135/215/0–365/137 |
| exam | Base | 24 | 206146 | 645998 | 8 | 1228.5/1273/906–1456/236 | 142.5/158/117–216/30 | 66/80/64–99/15 | 187.5/230/53–298/115 |
| exam | Nueva | 24 | 206186 | 646046 | 8 | 1241.5/1284/897–1409/191 | 143/161/115–189/38 | 66/67/64–83/2 | 196/226/113–249/77 |
| exam-gcti | Base | 24 | 239666 | 729633 | 8 | 1271.5/1335/947–1607/124 | 126/144/88–318/26 | 66/67/64–95/2 | 136.5/197/0–385/100 |
| exam-gcti | Nueva | 24 | 239706 | 729681 | 8 | 1276/1324/1064–1624/98 | 124.5/137/104–196/21 | 66/67/64–83/2 | 166.5/240/0–331/126 |

En la segunda serie la mediana del tiempo de tareas largas pasó de 187,5 a 196 ms en Redes y de 136,5 a 166,5 ms en GCTI. La dirección del cambio se mantuvo, pero su tamaño varió y no se ha aislado una causa. Conviene estudiar las tareas de arranque de ambos exámenes.


## PR #253 · Maquetación y tareas largas al abrir los exámenes

La comparación de las PR #251 y #252 sugería un aumento del tiempo en tareas largas. Se desglosaron las observaciones por inicio de la tarea, antes o después de disponer del control. En la primera serie de la PR #252 las tareas anteriores al control del examen de Redes sumaron una media de 112,9 y 141,0 ms. Las posteriores, 67,8 y 66,0 ms. Por eso se investigó primero el montaje. No se da por hecho que la diferencia entre versiones la causara el contenido.

### Reproducción y alcance

Se usaron directorios de compilación separados, Chromium 1248, perfiles ficticios de 390 × 844, CPU ×2, red de 1 MB/s con latencia de 50 ms y caché desactivada. No se solaparon compilaciones ni pruebas intensivas con las mediciones. Las versiones 0 y 1 se alternan en cada ronda. Para repetir, establecer ROUTES=exam,exam-gcti y ROUNDS=24 y ejecutar `node scripts/measure-study.cjs directorio0 directorio1` con Playwright en NODE_PATH y CH apuntando a Chromium. Cada archivo se puede analizar con `node scripts/summarize-study.mjs archivo.jsonl` y `node scripts/summarize-tasks.mjs archivo.jsonl`. Este último exige pares completos y alternados. Las nuevas opciones de diagnóstico solo se ejecutan en el proceso de prueba y sus páginas desechables. No se instala instrumentación en Pages.

En las tablas de tareas se presenta la mediana de la suma por carga y la mediana de diferencias emparejadas. Antes y después se asignan por inicio de la tarea. Las medianas de las dos fases no tienen por qué sumar la mediana del total. Exceso suma por tarea los milisegundos que superan 50. Es un indicador de sensibilidad al umbral, no una medición de TBT de Lighthouse. Un cambio de 49 a 51 ms añade 51 al total observado y solo 1 al exceso. Los tiempos se redondean a milisegundos.

Para las trazas se usa STUDY_TRACE=1. Se alinea el reloj de CDP con una marca del documento, restringiendo los eventos al hilo de esa marca. Se admite una diferencia de inicio menor de 5 ms y una diferencia de duración de hasta el mayor valor entre 12 ms y el 30 %. Se conservan hasta cinco eventos internos de al menos 3 ms, sin argumentos ni URL completas. El resumen clasifica por el evento más largo retenido y destaca Layout si alcanza la mitad de su duración. No suma tiempos anidados. La última columna mide por separado la mediana de la suma de eventos Layout de 50 ms o más, incluidos los que no figuran en Long Tasks. Una traza afecta a los tiempos, por lo que las series instrumentadas se mantienen separadas.

### Control con dos copias idénticas

Se verificó la igualdad SHA-256 de los módulos JavaScript de ambas copias de 713757c0. En [96 cargas sin trazas](lectura-local/aa253.jsonl) de ambas rutas la mediana emparejada de la diferencia de tareas largas en Redes alcanzó +50,5 ms aun sin cambio de código. El exceso fue +5 ms. Así se comprueba que la variación por umbral y ejecución puede ser relevante.

| Ruta | Versión | Cargas | Total | Antes | Después | Exceso | Tareas de 50–59 ms |
|---|---|---:|---:|---:|---:|---:|---:|
| exam | 0 | 24 | 117 | 66 | 54.5 | 20 | 14/45 |
| exam | 1 | 24 | 128 | 112 | 56.5 | 25 | 17/51 |
| exam | Δ por pareja | 24 | 50.5 | 24 | 8.5 | 5 |  |
| exam-gcti | 0 | 24 | 137.5 | 114.5 | 58 | 35.5 | 23/56 |
| exam-gcti | 1 | 24 | 135.5 | 119.5 | 25 | 28 | 16/49 |
| exam-gcti | Δ por pareja | 24 | -3 | 19.5 | -8.5 | 1 |  |

### Identificación de las tareas

En [otras 96 cargas](lectura-local/profile253.jsonl) se compararon 1f2e2e57 y 713757c0 con STUDY_TRACE=1 y STUDY_HEADER=0, sin medir aún el acceso a la altura. Se distinguen la evaluación de módulos, la ejecución del módulo principal y la maquetación. En esta muestra las tareas posteriores a la disponibilidad del botón se clasificaron como Layout en ambas versiones. No se puede concluir que una corrección editorial específica causara las diferencias.

| Ruta | Versión | Cargas | Total | Antes | Después | Exceso | Tareas de 50–59 ms |
|---|---|---:|---:|---:|---:|---:|---:|
| exam | 0 | 24 | 145.5 | 122 | 62 | 38.5 | 15/54 |
| exam | 1 | 24 | 176.5 | 125 | 61.5 | 38 | 16/55 |
| exam | Δ por pareja | 24 | 40.5 | 34.5 | 0 | 12 |  |
| exam-gcti | 0 | 24 | 150 | 94 | 65.5 | 32.5 | 19/55 |
| exam-gcti | 1 | 24 | 133 | 101 | 63 | 31 | 11/50 |
| exam-gcti | Δ por pareja | 24 | -10 | 1 | -3.5 | -2.5 |  |

| Ruta | Versión | Tareas por fase y evento | Lecturas de altura | Lecturas ≥50 ms | Maquetación ≥50 ms |
|---|---|---|---:|---:|---:|
| exam | 0 | inicio FunctionCall main 12, inicio Layout 3, inicio v8.evaluateModule 21, uso Layout 18 | — | — | 286.5 |
| exam | 1 | inicio FunctionCall main 10, inicio Layout 7, inicio v8.evaluateModule 22, uso Layout 16 | — | — | 264 |
| exam-gcti | 0 | inicio FunctionCall main 12, inicio Layout 1, inicio v8.evaluateModule 22, uso Layout 20 | — | — | 281.5 |
| exam-gcti | 1 | inicio FunctionCall main 11, inicio Layout 2, inicio v8.evaluateModule 20, uso Layout 17 | — | — | 292.5 |

### Lectura de la altura

Con STUDY_TRACE=1 y la sonda de altura activa por defecto, [12 pares por ruta de la misma versión](lectura-local/probe253.jsonl) mostraron que la cabecera leía dos veces su altura. En cuatro cargas de Redes la primera lectura coincidió con una maquetación larga. La prueba check-header-layout reprodujo la lectura anterior a la primera entrega de ResizeObserver en Pages.

| Ruta | Versión | Cargas | Total | Antes | Después | Exceso | Tareas de 50–59 ms |
|---|---|---:|---:|---:|---:|---:|---:|
| exam | 0 | 12 | 194 | 134 | 61.5 | 44 | 8/29 |
| exam | 1 | 12 | 184 | 126 | 77.5 | 81.5 | 7/26 |
| exam | Δ por pareja | 12 | 14 | -17.5 | 6.5 | 16.5 |  |
| exam-gcti | 0 | 12 | 223 | 158 | 66 | 73 | 5/31 |
| exam-gcti | 1 | 12 | 210.5 | 145.5 | 62.5 | 67.5 | 5/29 |
| exam-gcti | Δ por pareja | 12 | -11.5 | -8 | -3.5 | -11.5 |  |

| Ruta | Versión | Tareas por fase y evento | Lecturas de altura | Lecturas ≥50 ms | Maquetación ≥50 ms |
|---|---|---|---:|---:|---:|
| exam | 0 | inicio FunctionCall main 8, inicio Layout 1, inicio v8.evaluateModule 11, uso Layout 9 | 24 | 1 | 287.5 |
| exam | 1 | inicio FunctionCall main 4, inicio Layout 3, inicio v8.evaluateModule 9, uso Layout 10 | 24 | 3 | 338.5 |
| exam-gcti | 0 | inicio FunctionCall main 10, inicio v8.evaluateModule 11, uso Layout 10 | 24 | 0 | 329.5 |
| exam-gcti | 1 | inicio FunctionCall main 10, inicio v8.evaluateModule 11, uso Layout 8 | 24 | 0 | 332 |

### Efecto de eliminar la lectura inicial

Se eliminó la llamada inmediata a measure en Layout. El observador sigue midiendo al recibir el tamaño inicial y los cambios. Se conserva la reacción al redimensionamiento de la ventana y la regla de dejar de fijar la cabecera si supera un cuarto de la altura disponible.

La [comparación con sonda, 24 pares por ruta](lectura-local/diag253.jsonl) pasó de 96 lecturas en 48 cargas a 48 en otras tantas. Las seis lecturas de al menos 50 ms de la base se redujeron a cero. La maquetación sigue siendo necesaria y puede ejecutarse fuera de la tarea de JavaScript. Estos datos aíslan una lectura redundante, sin explicar por sí solos toda la diferencia histórica.

| Ruta | Versión | Cargas | Total | Antes | Después | Exceso | Tareas de 50–59 ms |
|---|---|---:|---:|---:|---:|---:|---:|
| exam | 0 | 24 | 195.5 | 130 | 68 | 63.5 | 13/60 |
| exam | 1 | 24 | 160 | 123 | 68.5 | 51.5 | 11/52 |
| exam | Δ por pareja | 24 | -12 | -8.5 | 0 | -8.5 |  |
| exam-gcti | 0 | 24 | 153 | 104 | 54 | 39.5 | 13/48 |
| exam-gcti | 1 | 24 | 157.5 | 115 | 59 | 39.5 | 17/54 |
| exam-gcti | Δ por pareja | 24 | 4.5 | -6 | 4 | 0 |  |

| Ruta | Versión | Tareas por fase y evento | Lecturas de altura | Lecturas ≥50 ms | Maquetación ≥50 ms |
|---|---|---|---:|---:|---:|
| exam | 0 | inicio FunctionCall main 14, inicio Layout 4, inicio v8.evaluateModule 24, uso Layout 18 | 48 | 4 | 356 |
| exam | 1 | inicio FunctionCall main 13, inicio Layout 1, inicio v8.evaluateModule 20, uso Layout 18 | 24 | 0 | 330.5 |
| exam-gcti | 0 | inicio FunctionCall main 10, inicio Layout 2, inicio v8.evaluateModule 22, uso Layout 14 | 48 | 2 | 290.5 |
| exam-gcti | 1 | inicio FunctionCall main 13, inicio Layout 1, inicio v8.evaluateModule 22, uso Layout 18 | 24 | 0 | 298.5 |

### Medición frente a 713757c0

En la [serie sin trazas](lectura-local/total253.jsonl) se desactivó STUDY_TRACE y se usó ROUTES=exam,exam-gcti,quiz/op1m1,search,cards,glossary. Son 288 cargas adicionales. Las columnas temporales de la primera tabla muestran mediana, p75, rango y recorrido intercuartílico en ms.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam | Base | 24 | 206186 | 646046 | 8 | 1256/1322/916–2270/146 | 144.5/186/103–454/66 | 66/82/64–127/17 | 198/257/0–772/130 |
| exam | Nueva | 24 | 206184 | 646036 | 8 | 1272.5/1324/939–2187/159 | 150.5/162/118–350/28 | 66/82/63–113/17 | 189/219/0–559/80 |
| exam-gcti | Base | 24 | 239706 | 729681 | 8 | 1316/1384/1023–2251/124 | 128.5/146/104–340/30 | 66/82/64–150/17 | 198/227/0–640/105 |
| exam-gcti | Nueva | 24 | 239704 | 729671 | 8 | 1308/1399/962–2480/155 | 126.5/145/103–458/28 | 66.5/82/64–146/17 | 188.5/216/0–703/112 |
| quiz/op1m1 | Base | 24 | 149032 | 457471 | 8 | 1186.5/1242/986–2206/216 | 80.5/92/53–165/22 | 82/98/64–148/33 | 114/146/0–307/83 |
| quiz/op1m1 | Nueva | 24 | 149030 | 457461 | 8 | 1191/1273/876–1825/235 | 83/91/54–147/17 | 96/99/64–227/34 | 138/215/0–331/96 |
| search | Base | 24 | 465544 | 1574721 | 5 | 1293/1406/1170–2230/165 | 191/206/138–405/43 | 124.5/146/66–234/47 | 234/316/109–589/170 |
| search | Nueva | 24 | 465543 | 1574711 | 5 | 1307/1374/1191–2234/119 | 185/232/132–445/80 | 117/133/67–242/35 | 197/277/0–746/144 |
| cards | Base | 24 | 375264 | 1099219 | 4 | 1271/1328/1098–2083/129 | 101.5/130/71–207/43 | 83/98/81–166/16 | 159/239/0–621/127 |
| cards | Nueva | 24 | 375264 | 1099209 | 4 | 1204.5/1274/1011–1771/141 | 117/126/71–228/38 | 84/99/81–166/17 | 171/216/50–496/149 |
| glossary | Base | 24 | 374711 | 1097526 | 4 | 1511.5/1705/1275–2984/339 | 146.5/343/82–1810/240 | 65/80/48–199/16 | 171/274/0–1353/207 |
| glossary | Nueva | 24 | 374711 | 1097516 | 4 | 1585.5/1756/1200–3167/351 | 155/299/86–543/195 | 65.5/79/32–165/15 | 156/209/0–456/88 |

| Ruta | Versión | Cargas | Total | Antes | Después | Exceso | Tareas de 50–59 ms |
|---|---|---:|---:|---:|---:|---:|---:|
| exam | 0 | 24 | 198 | 129.5 | 69.5 | 61.5 | 14/57 |
| exam | 1 | 24 | 189 | 129 | 70.5 | 50 | 16/60 |
| exam | Δ por pareja | 24 | -18 | -8.5 | -1 | -13 |  |
| exam-gcti | 0 | 24 | 198 | 132 | 58 | 57 | 13/57 |
| exam-gcti | 1 | 24 | 188.5 | 134.5 | 55 | 42 | 14/53 |
| exam-gcti | Δ por pareja | 24 | -33 | -24.5 | 1.5 | -21 |  |
| quiz/op1m1 | 0 | 24 | 114 | 114 | 0 | 24 | 11/36 |
| quiz/op1m1 | 1 | 24 | 138 | 138 | 0 | 38 | 8/43 |
| quiz/op1m1 | Δ por pareja | 24 | 20.5 | 20.5 | 0 | 9 |  |
| search | 0 | 24 | 234 | 128.5 | 82.5 | 65 | 24/74 |
| search | 1 | 24 | 197 | 124.5 | 70.5 | 58.5 | 20/71 |
| search | Δ por pareja | 24 | -14 | -2 | -10.5 | 11.5 |  |
| cards | 0 | 24 | 159 | 147 | 0 | 59 | 9/51 |
| cards | 1 | 24 | 171 | 125 | 56 | 36.5 | 19/56 |
| cards | Δ por pareja | 24 | 4 | -17.5 | 3.5 | -13.5 |  |
| glossary | 0 | 24 | 171 | 138 | 0 | 71 | 8/52 |
| glossary | 1 | 24 | 156 | 133.5 | 0 | 59.5 | 9/45 |
| glossary | Δ por pareja | 24 | -45.5 | -6 | 0 | -7.5 |  |

### Segunda serie sin trazas

La dispersión afectó a todas las rutas. Se realizó [otra serie de 288 cargas](lectura-local/extra253.jsonl) con el mismo protocolo, sin descartar los valores extremos de la primera. Se alcanzan así 48 pares por ruta sin trazas entre la compilación anterior y la modificada.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam | Base | 24 | 206186 | 646046 | 8 | 1254.5/1294/949–1519/129 | 152/157/90–190/36 | 65/66/64–83/1 | 171.5/242/0–326/170 |
| exam | Nueva | 24 | 206184 | 646036 | 8 | 1274.5/1306/1004–1437/116 | 136.5/160/104–188/39 | 65/80/63–82/15 | 190/221/0–283/107 |
| exam-gcti | Base | 24 | 239706 | 729681 | 8 | 1282.5/1433/1041–1667/237 | 142/156/116–176/36 | 67/82/64–99/17 | 183/221/0–329/98 |
| exam-gcti | Nueva | 24 | 239704 | 729671 | 8 | 1322.5/1443/1001–1714/180 | 127.5/144/101–167/24 | 66/80/65–83/15 | 166/274/0–337/161 |
| quiz/op1m1 | Base | 24 | 149032 | 457471 | 8 | 1174/1222/908–1462/142 | 75/86/54–108/22 | 66/98/64–99/33 | 131.5/170/0–259/103 |
| quiz/op1m1 | Nueva | 24 | 149030 | 457461 | 8 | 1209/1252/924–1500/128 | 78/85/54–98/17 | 66.5/98/64–99/33 | 109.5/158/50–237/91 |
| search | Base | 24 | 465544 | 1574721 | 5 | 1308/1425/1200–1964/162 | 177.5/203/123–517/53 | 116/133/64–379/35 | 215.5/254/0–550/128 |
| search | Nueva | 24 | 465543 | 1574711 | 5 | 1368/1430/1191–1964/160 | 168/212/133–479/61 | 100/146/80–281/63 | 199/258/53–489/123 |
| cards | Base | 24 | 375264 | 1099219 | 4 | 1213/1327/976–1560/301 | 120.5/151/78–209/56 | 83.5/98/81–147/16 | 185/224/0–312/132 |
| cards | Nueva | 24 | 375264 | 1099209 | 4 | 1268.5/1301/1059–1662/127 | 100.5/122/70–155/33 | 83/97/81–100/15 | 165.5/216/0–517/145 |
| glossary | Base | 24 | 374711 | 1097526 | 4 | 1517/1606/1270–1970/201 | 119/429/86–549/328 | 65/65/48–99/2 | 159.5/259/0–509/131 |
| glossary | Nueva | 24 | 374711 | 1097516 | 4 | 1550.5/1681/1239–2057/296 | 116.5/226/81–626/138 | 65.5/80/32–100/16 | 171.5/309/53–649/210 |

| Ruta | Versión | Cargas | Total | Antes | Después | Exceso | Tareas de 50–59 ms |
|---|---|---:|---:|---:|---:|---:|---:|
| exam | 0 | 24 | 171.5 | 121.5 | 71.5 | 47.5 | 11/51 |
| exam | 1 | 24 | 190 | 132.5 | 62.5 | 50.5 | 12/54 |
| exam | Δ por pareja | 24 | -14 | 5 | -5 | -10 |  |
| exam-gcti | 0 | 24 | 183 | 132.5 | 63 | 51 | 13/56 |
| exam-gcti | 1 | 24 | 166 | 134 | 57.5 | 47 | 10/51 |
| exam-gcti | Δ por pareja | 24 | 4.5 | 4.5 | -2 | 2.5 |  |
| quiz/op1m1 | 0 | 24 | 131.5 | 131.5 | 0 | 35 | 10/38 |
| quiz/op1m1 | 1 | 24 | 109.5 | 109.5 | 0 | 32.5 | 12/37 |
| quiz/op1m1 | Δ por pareja | 24 | -7.5 | -7.5 | 0 | 3 |  |
| search | 0 | 24 | 215.5 | 134.5 | 67.5 | 58.5 | 14/67 |
| search | 1 | 24 | 199 | 120 | 74.5 | 49 | 20/69 |
| search | Δ por pareja | 24 | -9.5 | -23 | -2 | -9.5 |  |
| cards | 0 | 24 | 185 | 131 | 58.5 | 41 | 15/53 |
| cards | 1 | 24 | 165.5 | 136 | 0 | 39 | 10/49 |
| cards | Δ por pareja | 24 | -3 | 5 | -7.5 | 3 |  |
| glossary | 0 | 24 | 159.5 | 137 | 0 | 50 | 13/47 |
| glossary | 1 | 24 | 171.5 | 158 | 0 | 69 | 11/48 |
| glossary | Δ por pareja | 24 | 63 | 38 | 0 | 20.5 |  |


### Balance del cambio de cabecera

Agrupando las dos series sin trazas por ruta y calculando cada diferencia entre la versión nueva y la base de la misma ronda y archivo, se obtienen las siguientes medianas de diferencias en ms. La última columna es el recorrido intercuartílico de la diferencia de tareas largas.

| Ruta | Disponible | Primera | Segunda | Tareas largas | RIC de tareas |
|---|---:|---:|---:|---:|---:|
| Examen Redes | +3 | −1,5 | 0 | −15,5 | 119 |
| Examen GCTI | +31 | −2 | 0 | −21 | 101 |
| Quiz | +5 | +0,5 | 0 | +4,5 | 99 |
| Búsqueda | +4 | +6 | 0 | −9,5 | 157 |
| Tarjetas | −2 | −14 | 0 | 0 | 108 |
| Glosario | +52 | −14 | +1 | −7 | 271 |

En Redes, las medianas de los totales por versión fueron 178 y 189 ms, aunque 26 de 48 parejas tuvieron menor duración en la versión nueva. La diferencia de medianas y la mediana de diferencias miden cosas distintas. En GCTI fueron 193 y 173,5 ms. El cambio evita una lectura síncrona prematura. La variación, incluso entre dos copias idénticas, impide prometer una reducción general de tiempo o atribuir por completo los aumentos históricos a esa lectura. Se mantienen los tres presupuestos y quedan 791 bytes de margen en tarjetas.

### Comprobaciones de regresión

837 pruebas de Vitest aprobadas y una omitida. Tres pruebas adicionales del analizador con `node --test scripts/test-study-trace.cjs`. TypeScript y compilación correctos. Auditoría de 879 preguntas sin errores deterministas. Coinciden los 275 recursos audiovisuales. En Chromium se usaron check-header-layout, check-full-exam, check-assessment, check-reading, check-quiz-recall y check-interruption. En total, 119 recorridos locales. El primero detecta la lectura previa a la entrega del observador, comprueba los tres itinerarios a siete anchos y cambia de 844 a 240 px de alto con texto normal y al 200 %. Verifica la posición calculada, el ancho de página, el centro del control principal mediante elementFromPoint y la apertura con teclado. Se revisaron las capturas móvil y de escritorio.

## PR #254 · Recuperar la corrección del supuesto

En 425c590a, tras responder con 37, entregar la primera fase de op1s1 y recargar a 390 px, «Continuar» abría la segunda fase sin la corrección. El foco pasaba al cuerpo del documento en ambos modos. El simulacro conservaba la respuesta y la hora de inicio. Había que continuar para comprobar cuánto tiempo quedaba.

La práctica conserva el identificador de la fase entregada junto al intento local hasta que se avanza. Se valida contra la última entrega y la posición prevista. Los intentos anteriores sin marcador siguen desde la fase guardada. No se deducen correcciones históricas ni se añade estado a la sincronización. El simulacro ignora el marcador y conserva su plazo. Se confirma el reinicio voluntario y se vuelve a comprobar el vencimiento. El aviso de fallo de guardado también llega a la autoevaluación y al resultado.

Con teclado, las pestañas admiten flechas, Inicio y Fin. Se enfoca el título al avanzar y se asocia a la fase y su estado. Axe detectó que el desplazamiento horizontal de la tabla de corrección quedaba dentro de un grupo deshabilitado. Se hizo enfocable la región y se bloquearon solo los selectores. La prueba desplaza la tabla con flecha derecha. A poca altura el reloj deja de ser fijo.

840 pruebas aprobadas y una omitida, TypeScript y compilación correctos. Los 879 enunciados, opciones, índices y objetivos mantienen la huella e4ddbf3426e0d14b0a4d4839b5cea64b33100b67678be8e0154eed4b37c7b2b3. Coinciden los 275 recursos audiovisuales. En Chromium local, scripts/check-case-resume.cjs comprueba los 11 supuestos en los dos modos a 390 px y op1s1 en los otros seis anchos. Incluye la última corrección, recarga, cancelación, reinicio, vencimiento simulado, foco mediante elementFromPoint y ventanas de 300 px de alto. Se suman check-practice.cjs y check-assessment.cjs. No se ha comprobado la locución.

## PR #255 · Protección de cuadernos locales

En producción, al iniciar op1s1 con una copia ficticia de versión 99, el navegador la sustituyó por una de versión 1. Al abrir el mismo supuesto en dos pestañas y guardar 42 en la segunda, una edición posterior de la primera sustituyó la respuesta por 39 sin avisar.

La sesión recuerda la última cadena leída o guardada. Comprueba que coincida antes de cada escritura, también al reiniciar. Si cambió o no pudo abrir el cuaderno inicial, conserva el trabajo en memoria y respeta el contenido almacenado. Si falla la escritura por cuota, permite reintentar el último estado mientras la copia siga intacta. La comparación y la escritura son operaciones separadas. Un cambio exactamente entre ambas todavía puede perderse. No se combinan sesiones. Al recargar se pierde lo que solo esté en memoria. Se mantiene el límite de diez intentos históricos y el comportamiento anterior de borrado explícito. No hay sincronización de borradores.

Además del contenedor, se comprueba la estructura del intento activo de un supuesto, el modo, las fechas, la fase y las entregas. No se valida la semántica de cada respuesta ni la de todos los campos específicos de cada laboratorio. Los borradores anteriores compatibles siguen funcionando.

847 pruebas aprobadas, una omitida, TypeScript y compilación correctos. Huella sin cambios para las 879 preguntas y los 275 recursos audiovisuales. scripts/check-workbook-storage.cjs comprueba en siete anchos un supuesto y tres laboratorios con datos ficticios. Incluye dos pestañas, cuota, reinicio de laboratorios, formato ilegible, versión futura, índice de fase imposible y dos análisis de axe sobre el aviso. Se añaden los recorridos de check-case-resume, check-practice, check-assessment, check-reading y check-interruption.

### Medición frente a cc826aeb

El perfil solo necesita la limpieza de cuadernos. Se ha separado esa función del editor para no descargar este último al estudiar. El JS principal pasó de 361.440 a 359.120 bytes. En las seis rutas se ahorran 2.320 bytes decodificados y de 835 a 837 transferidos en local. Quedan 3.111 bytes de margen para tarjetas. No se han retirado contenidos.

[576 cargas](lectura-local/mediciones-cc826aeb-pr255.jsonl) de scripts/measure-study.cjs con dos directorios independientes, Chromium a 390 × 844, CPU ×2, 50 ms de latencia, 1 MB/s de bajada, sin caché ni otras pruebas o compilaciones del proyecto simultáneas. Dos series consecutivas de 24 pares alternando las versiones en cada ronda. Se numeran las rondas de la segunda serie del 25 al 48. En ambas versiones se cargan index y main. Los exámenes y el quiz añaden QuizEngine, md, video-inventory y cargadores del banco correspondiente. La búsqueda incorpora SearchPage, lessonText y el índice de Redes. Tarjetas y glosario comparten studyAids.

Se amplió la muestra por dispersión. La mediana de las diferencias emparejadas de la primera búsqueda pasó de +17,5 ms en la primera serie a +10 ms en el conjunto, con RIC de 57 ms. En glosario las tareas largas acumulan +31,5 ms por pareja con RIC de 190 ms. No se atribuye una aceleración general al cambio. La primera tabla muestra mediana, p75, mínimo–máximo y rango intercuartílico en ms, separados por barras. JS cuenta peticiones de scripts.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam | Base | 48 | 206179 | 646036 | 8 | 1257.5/1311/920–1590/145 | 152/184/104–263/56 | 81/82/63–114/17 | 219.5/263/0–400/129 |
| exam | Nueva | 48 | 205342 | 643716 | 8 | 1227.5/1305/924–1513/189 | 149/171/104–288/39 | 73/82/63–114/17 | 202/242/0–386/103 |
| exam-gcti | Base | 48 | 239699 | 729671 | 8 | 1335.5/1432/938–1803/178 | 132/152/97–299/46 | 66/68/64–100/3 | 161/218/0–538/92 |
| exam-gcti | Nueva | 48 | 238862 | 727351 | 8 | 1330/1377/913–1571/125 | 130.5/138/88–186/20 | 66/80/64–83/15 | 176.5/213/0–378/94 |
| quiz/op1m1 | Base | 48 | 149026 | 457461 | 8 | 1150.5/1240/909–1760/180 | 86/97/53–124/20 | 66/97/64–128/32 | 134/157/50–280/84 |
| quiz/op1m1 | Nueva | 48 | 148190 | 455141 | 8 | 1136/1247/870–1788/224 | 84.5/92/55–129/15 | 96/98/63–114/33 | 129.5/166/0–306/101 |
| search | Base | 48 | 465538 | 1574711 | 5 | 1406.5/1457/1164–2033/206 | 173/224/115–301/64 | 115/132/63–166/33 | 211/280/0–386/99 |
| search | Nueva | 48 | 464702 | 1572391 | 5 | 1325.5/1424/1175–1752/158 | 192.5/230/134–417/62 | 115/133/64–298/35 | 202.5/277/52–593/114 |
| cards | Base | 48 | 375257 | 1099209 | 4 | 1263/1302/1005–1353/95 | 107.5/132/70–170/43 | 97/99/66–132/17 | 167.5/231/55–308/111 |
| cards | Nueva | 48 | 374422 | 1096889 | 4 | 1238/1306/994–1467/204 | 115.5/136/70–234/36 | 83/99/80–116/17 | 184.5/241/61–350/119 |
| glossary | Base | 48 | 374704 | 1097516 | 4 | 1514.5/1753/1184–2094/400 | 153/306/84–647/204 | 65.5/81/33–99/17 | 163/230/0–609/156 |
| glossary | Nueva | 48 | 373869 | 1095196 | 4 | 1583.5/1771/1145–2024/325 | 116.5/160/85–652/59 | 65/81/32–114/16 | 166.5/257/58–667/129 |

Cada celda siguiente indica la mediana de la diferencia por pareja en ms (nueva menos base), su rango intercuartílico y los pares en los que la nueva fue más rápida o acumuló menos tiempo en tareas largas. Total suma disponibilidad y las dos interacciones.

| Ruta | Δ B transferidos | Δ B decodificados | Disponible | Primera | Segunda | Total | Tareas largas |
|---|---:|---:|---|---|---|---|---|
| exam | -837 | -2320 | -9.5 / 184 / 25 | 5 / 32 / 19 | -0.5 / 18 / 24 | -19 / 188 / 25 | -7.5 / 86 / 28 |
| exam-gcti | -837 | -2320 | -12.5 / 127 / 28 | -1.5 / 29 / 26 | 0 / 4 / 17 | -11.5 / 128 / 30 | -3.5 / 113 / 25 |
| quiz/op1m1 | -836 | -2320 | 3.5 / 220 / 24 | -1.5 / 25 / 26 | 1 / 18 / 12 | -3.5 / 249 / 25 | -7 / 97 / 25 |
| search | -836 | -2320 | -7.5 / 168 / 26 | 10 / 57 / 17 | 0.5 / 40 / 23 | 23.5 / 234 / 22 | -5 / 136 / 25 |
| cards | -835 | -2320 | -12.5 / 157 / 27 | 6.5 / 25 / 18 | 0 / 31 / 17 | 10 / 160 / 23 | 0 / 91 / 24 |
| glossary | -835 | -2320 | 22.5 / 324 / 22 | -7.5 / 190 / 28 | 0 / 30 / 21 | -9.5 / 195 / 26 | 31.5 / 190 / 18 |

## PR #256 · Qué demuestra la evidencia sobre el proveedor

Se reprodujo la respuesta genérica de sp2m2q6, sp2m4q5 y q7, sp2m5q2, q3, q5, q6 y q7 y sp2m6q5 en los bancos servidos por Pages en c797fce7. La primera captura del lote también mostró que una pregunta sobre fin de soporte enlazaba al vídeo de un tema distinto. Se añadieron nueve destinos concretos de repaso. Se mantuvo el enlace al vídeo para sp2m2q6, sp2m5q2, sp2m5q6 y sp2m6q5 tras consultar el inventario y las transcripciones, sin cambiar esos materiales.

- En sp2m2q6 interesa el canal de entrega y en sp2m4q7 el producto recibido. Una firma válida es compatible con un problema anterior a la firma. Véanse [NIST sobre firma de código, p. 9 del PDF](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.01262018.pdf#page=9) y [NIST sobre proveedores](https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final).
- En sp2m5q3 adquirir equipos y descubrir firmware modificado semanas después justifica revisar la procedencia. No permite atribuir responsabilidad al revendedor ni fechar la alteración. Se conserva la mejor clasificación disponible para la compra descrita y se contrasta con una dependencia de software en sp2m5q7.
- En sp2m5q2 se explica el supuesto de administración ordinaria del cliente y se distingue la posible delegación contractual. Véase [Microsoft sobre cuentas en SaaS](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility). Para sp2m5q5 se separa el fallo de la aplicación de la información que se comunica al visitante según [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html).
- En sp2m5q6 se evita inferir infección a partir de la pérdida de garantías del dispositivo. Véase [Apple sobre modificaciones de iOS](https://support.apple.com/en-am/guide/iphone/iph9385bb26a/27/ios/27). Para el fin de soporte y los programas preinstalados se revisaron [SA-22 y CM-7 de NIST SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf).

857 pruebas aprobadas, una omitida, TypeScript y compilación correctos. node scripts/audit-feedback.mjs detecta cero errores deterministas. La huella de los 879 enunciados, opciones, respuestas y objetivos conserva e4ddbf3426e0d14b0a4d4839b5cea64b33100b67678be8e0154eed4b37c7b2b3. Coinciden 275 archivos audiovisuales. Con REVIEW_EVIDENCE=suppliers, scripts/check-quiz.cjs completa cuatro quizzes en siete anchos y contrasta las alternativas barajadas con el banco. Fuerza fallos en las nueve preguntas, comprueba los enlaces en ambos lugares y sigue un enlace desde cada vista por lección y ancho. Las comprobaciones de foco usan elementFromPoint.

## PR #257 · Valor de la evidencia en GCTI

En los bancos de Pages en 7c928ff4 faltaban explicaciones por alternativa para s1m3q8, s4m3q5, s4m4q6, s4m4q7, s4m4q8 y s4m5q3. En s4m4q7 se describía una única coincidencia como apoyo en varias dimensiones. El texto de la lección pide revisar la decisión si aparece el indicio. El nuevo razonamiento explica por qué merece revisarse y qué corroboración faltaría. En la pregunta de excepción se aclara que la coincidencia es hipotética. Una señal compartida puede obedecer a una causa común. En s4m3q5 se explicita el supuesto de que el hecho ausente habría sido observable.

Las 24 explicaciones se relacionan con el apartado pertinente. Se consultaron [GIAC sobre las áreas de análisis y atribución](https://www.giac.org/certifications/cyber-threat-intelligence-gcti/), [Heuer, capítulo 8 sobre comparación de hipótesis](https://www.cia.gov/resources/csi/static/Psychology-of-Intelligence-Analysis.pdf#page=125), [las normas analíticas de ODNI](https://www.odni.gov/files/documents/ICD/ICD-203_TA_Analytic_Standards_21_Dec_2022.pdf) y [la descripción de Mandiant sobre la revisión de agrupaciones](https://cloud.google.com/blog/topics/threat-intelligence/how-mandiant-tracks-uncategorized-threat-actors/). Los códigos numéricos de los objetivos son internos. Se conservó GCTI-4 en s1m3q8, se añadió GCTI-1 a la comparación de hipótesis, GCTI-2 a las tres preguntas sobre agrupación y ambos a la pregunta sobre sesgos de atribución.

864 pruebas aprobadas y una omitida, TypeScript y compilación correctos. La comparación de los dos bancos compilados conserva enunciados, alternativas e índices de las 879 preguntas y detecta únicamente las cinco ampliaciones de objetivos previstas. La huella que incluye esos metadatos pasa a 186df60d03b00b529ae86be155fb43875076dd21c564a1971eea9be33befc050. El auditor no señala errores deterministas. Coinciden los 275 recursos audiovisuales. REVIEW_EVIDENCE=reasoning en scripts/check-quiz.cjs comprueba las cuatro lecciones en siete anchos y los destinos desde los resultados y el cuaderno. scripts/check-full-exam.cjs comprueba los dos simulacros comunes con todas las preguntas en blanco y la recuperación de los errores tras recargar.

### Medición de GCTI frente a 7c928ff4

El examen común de GCTI incorpora parte del banco de lecciones. [96 cargas locales](lectura-local/mediciones-7c928ff4-pr257.jsonl) con scripts/measure-study.cjs, ROUTES=exam-gcti y ROUNDS=48 en directorios separados, con orden alterno, Chromium 390 × 844, 50 ms de latencia, 1 MB/s, CPU ×2 y caché desactivada. No se ejecutaron otras pruebas o compilaciones del proyecto simultáneamente. Se mantienen index, main, ExamPage, QuizEngine, md, video-inventory, los cargadores y el banco de GCTI. La ampliación añade 1.242 bytes transferidos. No se aprecia una mejora estable de tiempos. Las métricas temporales muestran mediana, p75, mínimo–máximo y rango intercuartílico en ms.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam-gcti | Base | 48 | 238870 | 727351 | 8 | 1276.5/1336/950–1437/118 | 120.5/137/87–174/24 | 66/67/63–83/2 | 113/167/0–265/110 |
| exam-gcti | Nueva | 48 | 240112 | 731278 | 8 | 1266.5/1329/944–1521/128 | 121.5/137/86–161/21 | 66/66/64–83/1 | 116.5/164/0–287/106 |

Cada celda siguiente indica la mediana de la diferencia por pareja en ms (nueva menos base), su rango intercuartílico y los pares en los que la nueva fue más rápida o acumuló menos tiempo en tareas largas. Total suma disponibilidad y las dos interacciones.

| Ruta | Δ B transferidos | Δ B decodificados | Disponible | Primera | Segunda | Total | Tareas largas |
|---|---:|---:|---|---|---|---|---|
| exam-gcti | 1242 | 3927 | 9 / 167 / 21 | -2 / 34 / 25 | 0 / 2 / 21 | 13 / 157 / 20 | 11 / 119 / 20 |

## PR #258 · Atrás y Adelante durante un examen

En 46133be7, en Chromium a 390 px, al pasar de tarjetas al Sprint de Redes o GCTI, confirmar la primera respuesta y elegir la segunda, Atrás cerraba el examen sin preguntar. Adelante abría la pantalla inicial. Ya figuraba una respuesta en la actividad del perfil y no se podía continuar.

La aplicación comprueba la misma marca que protege los enlaces internos. La suscripción se instala en el componente de diseño antes de que el enrutador procese el cambio de historial. La primera prueba de Adelante demostró que suscribirse solo al abrir el examen llegaba tarde en Chromium. Al cancelar, el enrutador conserva el intento montado, el navegador vuelve a la entrada original y se restituye el foco. No se crea una entrada adicional. Se usa el índice del navegador y, si falta, el índice de React Router. Cuando no existe una distancia fiable se evita adivinar el destino. Un cambio manual de fragmento sin índice en un navegador antiguo puede salir sin aviso. Una descarga completa de página sigue dependiendo de beforeunload. No hay persistencia nueva, pausa del reloj ni cambios de fórmulas o sincronización.

867 pruebas aprobadas y una omitida, TypeScript y compilación correctos. La huella de las 879 preguntas coincide con 46133be7 y los 275 recursos audiovisuales coinciden con la compilación. scripts/check-exam-history.cjs recorre ambos exámenes en siete anchos y prueba selección inicial, respuesta enviada o en blanco, cancelación, salida aceptada, caducidad y visibilidad del foco con elementFromPoint. Adelanta 75 segundos antes de cancelar y comprueba que no aumente el plazo. A 360 px se simula la ausencia del índice nativo. En los otros anchos también se cambia el fragmento manualmente. Se completan 91 recorridos locales al sumar check-interruption, check-full-exam, check-reading y check-assessment.

### Medición frente a 46133be7

[576 cargas](lectura-local/mediciones-46133be7-pr258.jsonl) más [96 del glosario](lectura-local/mediciones-glosario-pr258.jsonl). scripts/measure-study.cjs con dos directorios independientes, 48 pares alternados por ruta, Chromium 390 × 844, CPU ×2, 50 ms de latencia y 1 MB/s, sin caché ni compilaciones o pruebas intensivas del proyecto simultáneas. Se conservan las dependencias principales descritas en la PR #255. El cambio añade 553 bytes transferidos a cada examen y entre 110 y 115 a las demás rutas. Las tarjetas conservan 2.885 bytes de margen.

La primera interacción de búsqueda cambia −4,5 ms en la mediana de las diferencias emparejadas, RIC de 50 ms. En glosario la primera serie dio +17,5 ms con RIC de 169 ms y la segunda −2,5 ms con RIC de 88 ms. La diferencia de tareas largas pasó de +39,5 a −6 ms en glosario. No hay un efecto de velocidad estable demostrado. Las filas finales de glosario marcadas como repetición corresponden a la segunda serie. Los tiempos se indican con mediana, p75, mínimo–máximo y rango intercuartílico en ms.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam | Base | 48 | 205345 | 643716 | 8 | 1146.5/1265/893–1414/239 | 140/157/86–187/26 | 66/81/64–83/16 | 189.5/230/58–293/106 |
| exam | Nueva | 48 | 205898 | 644803 | 8 | 1130/1256/892–1377/235 | 147.5/164/107–242/36 | 66/80/64–98/15 | 181/228/60–444/98 |
| exam-gcti | Base | 48 | 240112 | 731278 | 8 | 1314/1405/942–1766/148 | 126.5/137/87–243/31 | 66/81/64–83/16 | 138.5/193/0–310/83 |
| exam-gcti | Nueva | 48 | 240665 | 732365 | 8 | 1338/1402/952–1650/161 | 124/137/89–269/31 | 66/67/64–83/2 | 176/216/0–398/99 |
| quiz/op1m1 | Base | 48 | 148189 | 455141 | 8 | 1127/1227/877–1406/220 | 81.5/94/54–135/22 | 66/97/62–99/32 | 91/139/0–261/84 |
| quiz/op1m1 | Nueva | 48 | 148299 | 455367 | 8 | 1069.5/1203/881–1613/205 | 85/96/52–117/22 | 66/97/64–99/32 | 118/147/0–266/83 |
| search | Base | 48 | 464697 | 1572391 | 5 | 1326/1402/1166–1632/150 | 169.5/195/120–311/40 | 113/128/64–165/31 | 190/232/56–376/99 |
| search | Nueva | 48 | 464812 | 1572616 | 5 | 1334/1415/1192–1571/155 | 168/189/131–308/37 | 100.5/128/64–215/45 | 216.5/261/57–421/135 |
| cards | Base | 48 | 374418 | 1096889 | 4 | 1224/1311/961–1547/248 | 108/119/69–169/25 | 83/84/81–114/2 | 193.5/228/0–342/114 |
| cards | Nueva | 48 | 374533 | 1097115 | 4 | 1219.5/1278/988–1483/172 | 102.5/122/70–158/35 | 83/84/81–166/2 | 129.5/206/0–299/142 |
| glossary | Base | 48 | 373866 | 1095196 | 4 | 1541.5/1654/1132–1892/205 | 114.5/152/82–516/60 | 65/80/47–98/16 | 136.5/201/0–500/131 |
| glossary | Nueva | 48 | 373980 | 1095424 | 4 | 1490.5/1645/1140–1973/325 | 133/346/71–552/242 | 65/66/48–99/3 | 166/220/0–499/111 |
| glossary (repetición) | Base | 48 | 373866 | 1095196 | 4 | 1486.5/1595/1217–3120/200 | 117/285/85–778/182 | 65/66/31–167/3 | 131.5/249/0–437/182 |
| glossary (repetición) | Nueva | 48 | 373980 | 1095424 | 4 | 1483.5/1589/1223–3187/168 | 118/191/69–758/91 | 65/66/32–175/4 | 117.5/182/0–519/127 |

Cada celda siguiente indica la mediana de la diferencia por pareja en ms (nueva menos base), su rango intercuartílico y los pares en los que la nueva fue más rápida o acumuló menos tiempo en tareas largas. Total suma disponibilidad y las dos interacciones.

| Ruta | Δ B transferidos | Δ B decodificados | Disponible | Primera | Segunda | Total | Tareas largas |
|---|---:|---:|---|---|---|---|---|
| exam | 553 | 1087 | -26 / 275 / 27 | 7.5 / 44 / 22 | 0 / 3 / 19 | -7 / 268 / 25 | -15.5 / 126 / 25 |
| exam-gcti | 553 | 1087 | 1 / 155 / 23 | 0 / 36 / 24 | 0 / 2 / 14 | -3.5 / 129 / 25 | 21 / 143 / 20 |
| quiz/op1m1 | 110 | 226 | -16 / 217 / 25 | 1.5 / 35 / 23 | 0.5 / 1 / 11 | 15 / 238 / 23 | 14 / 113 / 20 |
| search | 115 | 225 | 7.5 / 142 / 22 | -4.5 / 50 / 26 | 0 / 35 / 23 | -9 / 128 / 24 | 15.5 / 133 / 21 |
| cards | 115 | 226 | -9.5 / 202 / 25 | 0 / 38 / 20 | 0 / 4 / 19 | -2.5 / 194 / 24 | -29.5 / 145 / 29 |
| glossary | 114 | 228 | -22 / 244 / 30 | 17.5 / 169 / 17 | 0 / 18 / 21 | -26 / 167 / 26 | 39.5 / 144 / 18 |
| glossary (repetición) | 114 | 228 | 22 / 247 / 21 | -2.5 / 88 / 26 | -1 / 18 / 26 | -1.5 / 121 / 24 | -6 / 202 / 27 |

## PR #259 · Momento del acierto y exposición a soluciones en los exámenes

En 3a634c5a se reprodujeron dos casos en los Sprint de Redes y GCTI, en Chromium a 390 px con datos ficticios. El primer acierto, confirmado 23 h 50 min después de un error previo y registrado al vencer el examen 46 minutos simulados después de empezar, elevaba el contador de aciertos espaciados de 0 a 1. Al mostrar su solución tres días después en el resultado, la última exposición del cuaderno no cambiaba.

La confirmación se conserva en memoria con la hora y la fecha local. Al acabar, la aplicación comprueba el intervalo y el día previsto en ese instante de respuesta. El registro del intento, la planificación posterior y la entrega siguen produciéndose al finalizar. No se persiste un nuevo campo ni se envía información durante el simulacro. No se recalculan intentos históricos. Las fórmulas de nota, XP, progreso y repetición espaciada permanecen iguales.

El examen usa el mismo criterio visual que el quiz para volver a mostrar una solución. Cuando al menos la mitad de la respuesta correcta entra en el área visible, se aplaza la siguiente oportunidad de recuperación espaciada de esa pregunta si coincide la firma del contenido. Las escrituras del desplazamiento se agrupan en intervalos de 250 ms y se vacían al salir, ocultar la página o pulsar un control. Al volver a la pestaña se actualizan las respuestas que siguen visibles. Es una aproximación visual mediante IntersectionObserver. No mide atención, lectura auditiva ni recuerdo y no se aplica a los simulacros independientes de Security+. Sin ese observador se mantiene la fecha de entrega.

869 pruebas aprobadas, una omitida, TypeScript y compilación correctos. Las 879 preguntas mantienen la huella 186df60d03b00b529ae86be155fb43875076dd21c564a1971eea9be33befc050 y coinciden 275 archivos audiovisuales. scripts/check-exam-recall.cjs contrasta la opción barajada con el banco del propio despliegue. Incluye una respuesta correcta, una errónea y las demás en blanco. Tras avanzar tres días se muestra una corrección, se simula el regreso a la pestaña dos días después y se reintenta. Se comprueba que la pregunta fuera de vista, la nota, la actividad, los XP y las tarjetas no cambian. La inspección visual inicial detectó «1 aciertos». Se corrigió el singular en resultados e historial y se exige «1 acierto · 1 fallo» en la regresión. En conjunto, check-exam-recall, check-quiz-recall, check-notebook, check-full-exam, check-interruption y check-exam-history cubren 105 recorridos en siete anchos y un Sprint adicional con sesiones de 3, 5 y 10.


### Medición frente a 3a634c5a

[576 cargas](lectura-local/mediciones-3a634c5a-pr259.jsonl) más [192 de repetición](lectura-local/mediciones-repeticion-pr259.jsonl). Dos compilaciones separadas, 48 pares alternados por ruta y serie en Chromium a 390 × 844, sin caché, CPU ×2, 1 MB/s y 50 ms de latencia. Sin pruebas intensivas ni compilaciones concurrentes del proyecto. Los módulos de cada ruta figuran en los registros. Cada tiempo indica mediana, p75, mínimo–máximo y rango intercuartílico en ms.

Ambos exámenes suman 254 bytes transferidos. La primera interacción difiere en −9 ms en Redes y +15 ms en GCTI por pareja de mediana. En la repetición de búsqueda ambas medianas son de 214,5 ms y el glosario acumula 46,5 ms más de tareas largas por pareja de mediana, con rango intercuartílico de 235 ms. La dispersión impide atribuir una mejora estable. Se respetan los presupuestos con un margen de 2.848 bytes en tarjetas y 4.539 en glosario.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam | Base | 48 | 205898 | 644803 | 8 | 1287.5/1484/912–2358/402 | 176/223/105–432/72 | 80/83/63–131/18 | 263.5/357/53–610/178 |
| exam | Nueva | 48 | 206152 | 645537 | 8 | 1235.5/1422/942–2401/380 | 164/205/104–501/54 | 81/82/64–123/17 | 253.5/330/0–794/176 |
| exam-gcti | Base | 48 | 240665 | 732365 | 8 | 1488/1642/893–2699/283 | 148/191/104–463/64 | 67/82/64–131/17 | 246/322/0–796/137 |
| exam-gcti | Nueva | 48 | 240919 | 733099 | 8 | 1422.5/1572/987–3081/302 | 168.5/213/89–453/77 | 81/83/64–148/17 | 239/358/0–979/169 |
| quiz/op1m1 | Base | 48 | 148299 | 455367 | 8 | 1245.5/1393/873–2991/310 | 92/104/55–191/25 | 98/114/64–228/19 | 167.5/211/0–680/85 |
| quiz/op1m1 | Nueva | 48 | 148533 | 456056 | 8 | 1212/1398/915–3449/333 | 89.5/100/54–242/18 | 98/99/64–177/33 | 142/191/0–914/107 |
| search | Base | 48 | 464812 | 1572616 | 5 | 1540/1731/1237–3027/358 | 213.5/357/136–845/186 | 131.5/182/66–526/83 | 322.5/451/83–1265/258 |
| search | Nueva | 48 | 464868 | 1572653 | 5 | 1511.5/1774/1245–3141/401 | 217.5/277/122–708/115 | 132/163/64–340/64 | 320/413/52–1028/210 |
| cards | Base | 48 | 374533 | 1097115 | 4 | 1240.5/1396/967–2139/275 | 124.5/143/70–293/33 | 99/114/80–192/31 | 230.5/292/50–734/135 |
| cards | Nueva | 48 | 374588 | 1097152 | 4 | 1257.5/1451/954–2462/337 | 130/148/70–276/42 | 99/116/81–209/32 | 220.5/315/51–789/174 |
| glossary | Base | 48 | 373980 | 1095424 | 4 | 1727.5/2023/1314–4215/489 | 155.5/373/83–933/269 | 81/98/48–181/33 | 208/373/0–1667/239 |
| glossary | Nueva | 48 | 374037 | 1095461 | 4 | 1724.5/1921/1204–3658/478 | 213.5/458/85–957/339 | 80/98/49–214/33 | 210.5/332/55–979/196 |
| search (repetición) | Base | 48 | 464812 | 1572616 | 5 | 1462.5/1622/1230–2082/274 | 214.5/297/114–394/130 | 131.5/163/65–232/48 | 273/372/66–681/163 |
| search (repetición) | Nueva | 48 | 464868 | 1572653 | 5 | 1446.5/1647/1252–2006/282 | 214.5/265/116–544/79 | 132.5/166/66–396/66 | 268/402/72–699/210 |
| glossary (repetición) | Base | 48 | 373980 | 1095424 | 4 | 1635/1985/1204–3291/562 | 216.5/409/87–1194/282 | 66/82/62–146/17 | 198/293/50–866/151 |
| glossary (repetición) | Nueva | 48 | 374037 | 1095461 | 4 | 1657/1849/1208–2572/312 | 177/411/86–1303/280 | 80.5/82/48–169/18 | 228.5/290/0–842/151 |

Cada celda siguiente indica la mediana de la diferencia por pareja en ms (nueva menos base), su rango intercuartílico y los pares en los que la nueva fue más rápida o acumuló menos tiempo en tareas largas. Total suma disponibilidad y las dos interacciones.

| Ruta | Δ B transferidos | Δ B decodificados | Disponible | Primera | Segunda | Total | Tareas largas |
|---|---:|---:|---|---|---|---|---|
| exam | 254 | 734 | -3.5 / 296 / 25 | -9 / 67 / 28 | 0 / 30 / 21 | -7.5 / 337 / 25 | -1.5 / 121 / 25 |
| exam-gcti | 254 | 734 | -29 / 411 / 27 | 15 / 67 / 19 | 1 / 10 / 12 | -11.5 / 383 / 25 | 17 / 146 / 20 |
| quiz/op1m1 | 234 | 689 | -1 / 380 / 24 | -2 / 20 / 27 | 0 / 32 / 23 | 7.5 / 339 / 22 | -18.5 / 79 / 33 |
| search | 56 | 37 | -24.5 / 263 / 24 | -5.5 / 169 / 25 | 0.5 / 80 / 23 | -40.5 / 344 / 27 | -53 / 154 / 29 |
| cards | 55 | 37 | -28.5 / 411 / 26 | 5.5 / 49 / 22 | 0 / 20 / 18 | -4.5 / 402 / 25 | -18 / 151 / 25 |
| glossary | 57 | 37 | -89.5 / 389 / 27 | 17.5 / 211 / 20 | 1 / 34 / 21 | 53.5 / 303 / 21 | -47.5 / 236 / 27 |
| search (repetición) | 56 | 37 | -3 / 168 / 24 | 1 / 83 / 23 | 3 / 66 / 22 | 19 / 195 / 22 | -18 / 146 / 26 |
| glossary (repetición) | 57 | 37 | -18.5 / 566 / 25 | -17.5 / 199 / 25 | 0 / 32 / 23 | -11 / 311 / 25 | 46.5 / 235 / 16 |


## PR #260 · Volver a una solución abierta del cuaderno

En la versión 336e9f90 se abrió la corrección de un error ficticio de una lección en cada itinerario. A 390 px en Chromium, tras adelantar tres días el reloj y simular el regreso a la pestaña con la respuesta correcta visible, repetir la respuesta dio un acierto espaciado en los tres casos. La apertura inicial del desplegable ya actualizaba la fecha, pero el regreso al texto abierto no lo hacía.

NotebookPage mantiene el registro de apertura explícita y comprueba la firma de la pregunta. Al volver a la página o pestaña y al entrar de nuevo en pantalla, comprueba si al menos la mitad de la altura de la respuesta correcta está a la vista y su centro pertenece al texto según elementFromPoint. Omite las correcciones cerradas. Esta comprobación complementaria agrupa las respuestas visibles y omite las vistas en el último minuto para limitar escrituras. No hay temporizador continuo ni datos personales. Sin IntersectionObserver se conservan apertura y regreso a la página o pestaña. Es una aproximación visual que puede omitir textos muy altos o parcialmente cubiertos. No detecta la atención, ni mide una lectura auditiva. No se modifica la planificación de las tarjetas, la nota, la sincronización ni la estructura almacenada.

En scripts/check-notebook.cjs se comprueban la fecha sin cambio al volver con el desplegable cerrado, la actualización tras volver a la respuesta visible, la conservación de la fecha con la respuesta fuera de pantalla a 320 px de altura y su actualización al desplazarla de nuevo hasta el centro. Se reintenta con teclado y se verifica cero aciertos espaciados, la indicación de práctica y el regreso días después a la explicación de la serie. Se contrastan XP, notas, tarjetas y exámenes antes y después.

En local pasaron 869 pruebas, una omitida, TypeScript y compilación. Se mantienen las 879 preguntas con la huella de la PR #259 y coinciden 275 archivos audiovisuales. En Chromium se comprobaron 108 recorridos con perfiles temporales. Cuaderno, cuota y reanudación suman 63 en los tres itinerarios y siete anchos. Se añaden 33 configuraciones de accesibilidad con axe, teclado, ampliación de texto y zoom nativo, nueve revisiones compatibles y tres bancos barajados. Se hizo además un Sprint con 40 preguntas en blanco y series de 3, 5 y 10. Se revisaron las capturas a 390 y 1366 px.



### Medición frente a 336e9f90

[672 cargas](lectura-local/mediciones-336e9f90-pr260.jsonl) más [192 de repetición](lectura-local/mediciones-repeticion-pr260.jsonl). ROUNDS=48 y ROUTES=errors,exam,exam-gcti,quiz/op1m1,search,cards,glossary en scripts/measure-study.cjs. Repetición con ROUTES=errors,glossary. Dos compilaciones separadas en orden alternado, sin otras pruebas intensivas del proyecto, Chromium a 390 × 844, CPU ×2, sin caché, 1 MB/s, 50 ms de latencia. Cada tiempo indica mediana, p75, mínimo–máximo y rango intercuartílico en ms. Los registros incluyen los módulos descargados.

El nuevo escenario errors prepara diez preguntas en blanco con las firmas de los bancos de op1m1 y op1m2 sin calentar la caché. Se mide hasta poder pulsar «Ver corrección», después hasta mostrar la solución y por último hasta poder ver las opciones del reintento. El cuaderno suma 537 bytes transferidos sin añadir peticiones. La disponibilidad presenta diferencias por pareja de +2,5 y +52,5 ms de mediana con rangos intercuartílicos de 324 y 302 ms. Al abrir la solución las diferencias son −3,5 y +2,5 ms. Conviene seguir midiendo la carga en un equipo estable. El glosario mantiene una dispersión elevada. El margen decodificado es de 43.999 bytes en quiz, 2.903 en tarjetas y 4.595 en glosario.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| errors | Base | 48 | 138768 | 407254 | 8 | 1230/1342/921–1630/268 | 89.5/111/55–195/40 | 81/82/57–130/2 | 223.5/272/81–611/84 |
| errors | Nueva | 48 | 139305 | 408424 | 8 | 1261.5/1343/927–1577/267 | 88.5/103/56–149/32 | 82/83/60–112/4 | 237.5/291/70–418/111 |
| exam | Base | 48 | 206152 | 645537 | 8 | 1100.5/1236/885–1916/264 | 156/175/112–294/35 | 66/81/64–131/16 | 164.5/215/56–520/87 |
| exam | Nueva | 48 | 206128 | 645482 | 8 | 1103.5/1252/904–1679/267 | 152.5/170/104–350/37 | 66/81/64–99/16 | 172.5/230/0–471/110 |
| exam-gcti | Base | 48 | 240919 | 733099 | 8 | 1284/1361/999–1607/186 | 135.5/162/100–222/43 | 66/67/64–109/2 | 169.5/213/55–324/86 |
| exam-gcti | Nueva | 48 | 240895 | 733044 | 8 | 1254/1334/968–2022/245 | 138/159/88–246/39 | 66/81/63–83/16 | 185/233/53–344/100 |
| quiz/op1m1 | Base | 48 | 148533 | 456056 | 8 | 1103/1239/887–1641/241 | 80.5/90/52–193/20 | 66/98/64–148/33 | 129/164/0–269/85 |
| quiz/op1m1 | Nueva | 48 | 148513 | 456001 | 8 | 1106.5/1219/929–1741/194 | 83/93/54–116/19 | 66/98/64–115/33 | 123/148/0–344/79 |
| search | Base | 48 | 464868 | 1572653 | 5 | 1384.5/1459/1196–1767/153 | 168/197/121–331/50 | 115.5/132/66–234/34 | 202.5/256/54–552/125 |
| search | Nueva | 48 | 464845 | 1572598 | 5 | 1376/1468/1175–1888/149 | 171.5/203/133–309/44 | 114.5/132/65–188/33 | 188.5/224/69–421/79 |
| cards | Base | 48 | 374588 | 1097152 | 4 | 1161/1301/981–1502/234 | 108/124/69–147/36 | 83/98/65–117/15 | 159/203/0–364/132 |
| cards | Nueva | 48 | 374566 | 1097097 | 4 | 1175.5/1263/977–1417/188 | 112/136/70–159/46 | 83/83/80–132/1 | 149.5/210/0–394/90 |
| glossary | Base | 48 | 374037 | 1095461 | 4 | 1534/1644/1148–2602/322 | 130/376/71–609/273 | 65/80/48–140/16 | 195.5/324/0–600/199 |
| glossary | Nueva | 48 | 374013 | 1095405 | 4 | 1563.5/1743/1124–2432/430 | 139.5/227/82–565/121 | 65/79/47–116/16 | 123.5/207/0–663/137 |
| errors (repetición) | Base | 48 | 138768 | 407254 | 8 | 1204.5/1339/954–1579/289 | 92/103/56–122/44 | 81/82/62–113/3 | 235/283/69–454/132 |
| errors (repetición) | Nueva | 48 | 139305 | 408424 | 8 | 1241/1323/948–2030/216 | 95.5/104/55–149/30 | 82/96/64–131/17 | 205/255/93–494/113 |
| glossary (repetición) | Base | 48 | 374037 | 1095461 | 4 | 1561.5/1657/1217–2182/261 | 133.5/173/69–525/70 | 65/80/32–98/17 | 157.5/240/0–634/179 |
| glossary (repetición) | Nueva | 48 | 374013 | 1095405 | 4 | 1530.5/1670/1125–1861/243 | 133/288/70–773/184 | 65/66/47–116/2 | 138/209/0–675/145 |

Cada celda siguiente indica la mediana de la diferencia por pareja en ms (nueva menos base), su rango intercuartílico y los pares en los que la nueva fue más rápida o acumuló menos tiempo en tareas largas. Total suma disponibilidad y las dos interacciones.

| Ruta | Δ B transferidos | Δ B decodificados | Disponible | Primera | Segunda | Total | Tareas largas |
|---|---:|---:|---|---|---|---|---|
| errors | 537 | 1170 | 2.5 / 324 / 22 | -3.5 / 23 / 28 | 0 / 19 / 21 | -16 / 340 / 25 | -5 / 134 / 25 |
| exam | -24 | -55 | 7.5 / 138 / 21 | -1 / 39 / 25 | 0 / 2 / 19 | 0 / 162 / 24 | -6 / 120 / 25 |
| exam-gcti | -24 | -55 | -31.5 / 267 / 30 | -3 / 42 / 25 | 0 / 2 / 16 | -40.5 / 225 / 27 | 15.5 / 130 / 19 |
| quiz/op1m1 | -20 | -55 | 16 / 148 / 21 | 1 / 32 / 23 | 0 / 34 / 16 | 15.5 / 147 / 20 | -4.5 / 104 / 26 |
| search | -23 | -55 | 3.5 / 140 / 23 | 1 / 54 / 21 | 0.5 / 52 / 23 | 27.5 / 189 / 19 | 3.5 / 115 / 21 |
| cards | -22 | -55 | 3 / 176 / 23 | 8 / 33 / 19 | 0 / 16 / 20 | -11 / 194 / 25 | -1 / 120 / 25 |
| glossary | -24 | -56 | 37 / 289 / 22 | -4.5 / 216 / 25 | -0.5 / 28 / 24 | -11 / 231 / 25 | -72 / 191 / 34 |
| errors (repetición) | 537 | 1170 | 52.5 / 302 / 21 | 2.5 / 38 / 18 | 2 / 17 / 18 | 62.5 / 316 / 20 | -15.5 / 121 / 26 |
| glossary (repetición) | -24 | -56 | -13.5 / 278 / 25 | 3 / 92 / 22 | 0 / 30 / 23 | 0 / 224 / 24 | -4 / 160 / 24 |


## PR #261 · Interpretar indicios y reconocer los límites de la evidencia

En Chromium a 390 px con perfil temporal, los bancos descargados en Pages para las cinco lecciones de 36e794c6 mostraban tres distractores con el mismo argumento genérico por pregunta y ningún enlace de bloque en los nueve casos. El alumno recibía una respuesta incluso si la pista no demostraba la conclusión. Se sustituyeron las 36 explicaciones de alternativas, se revisaron las nueve síntesis y se vinculó cada pregunta con su apartado del SY0-701. Permanecen 30 de 60 genéricas en la sección 2 y 66 de 306 en el conjunto. La mejora observada es de cobertura editorial. No se ha medido el efecto sobre la comprensión.

- sp2m2q2 separa el canal de llegada del destino según las [alertas de la FTC](https://consumer.ftc.gov/consumer-alerts/2025/04/unexpected-text-scam). sp2m3q1 recomienda comprobar los cambios de cuenta mediante un contacto independiente, como indica el [FBI](https://www.fbi.gov/how-we-can-help-you/common-frauds-and-scams/business-email-compromise). sp2m3q4 compara la norma del grupo con una oferta limitada según [Cialdini](https://www.influenceatwork.com/7-principles-of-persuasion/). sp2m3q8 distingue el cargo del destinatario de la identidad alegada por el remitente según el [glosario del ACSC](https://www.cyber.gov.au/glossary/w?page=1).
- sp2m6q1 separa el efecto sobre la disponibilidad de la amenaza de divulgación y señala que la amenaza por sí sola no prueba una transferencia. Véase [CISA sobre doble extorsión](https://www.cisa.gov/sites/default/files/2025-07/aa25-203a-stopransomware-interlock-072225.pdf#page=2). sp2m6q2 contrasta el propósito aparente del programa con su función observada según [NIST](https://csrc.nist.gov/glossary/term/trojan_horse). sp2m6q8 distingue una carga intensa de CPU de los indicios adicionales que permiten atribuirla a minería no autorizada, de acuerdo con el [ACSC](https://www.cyber.gov.au/guidance/learn-about-cryptomining-malware).
- sp2m7q6 exige documentos distintos para identificar la [colisión definida por NIST](https://csrc.nist.gov/glossary/term/collision). Se precisa la condición sobre el resumen que comprueba el verificador. sp2m8q1 se centra en la restricción efectiva de comunicaciones entre departamentos para contener incidentes según la [guía de CISA](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf#page=16).

879 pruebas aprobadas, una omitida, TypeScript y compilación correctos. Cero errores deterministas en scripts/audit-feedback.mjs. La huella 186df60d03b00b529ae86be155fb43875076dd21c564a1971eea9be33befc050 de los 879 enunciados, opciones, respuestas y objetivos no cambia. Coinciden 275 archivos audiovisuales. REVIEW_EVIDENCE=indicators en scripts/check-quiz.cjs completa cinco quizzes en siete anchos y fuerza errores en las preguntas con enlaces. Comprueba los destinos desde los resultados y el cuaderno, sigue un enlace desde cada vista por lección y ancho y comprueba el foco con elementFromPoint. Se ajustó el encuadre de las capturas a 390 y 1366 px y se comprueba la visibilidad de los extremos de cada explicación de la comparación seleccionada.


## PR #262 · Procedencia, vigencia e intercambio en GCTI

En Chromium a 390 px con datos ficticios se abrió s3m5 en la versión publicada 8cd2f31f. De sus diez preguntas ninguna ofrecía comparación por alternativa ni enlace al bloque. El JSON se podía leer, pero los tres identificadores de ejemplo no respetaban la sintaxis de STIX. A las fechas de creación y modificación les faltaban milisegundos. La corrección de la lección presentaba los canales como si la versión 2.1 definiese cómo obtener datos de ellos.

Se añadieron 32 explicaciones individuales y ocho síntesis con enlaces al bloque 2 o 5. La cobertura pasa de 14 a 22 sobre 46 en la sección 3 y de 162 a 170 sobre 251 en GCTI. En s3m5 las diez respuestas válidas están en el mismo índice original. El orden de presentación se baraja. No se modificaron los índices, las opciones, los enunciados ni las claves de progreso. Cambiaron solamente los identificadores internos del ejemplo ficticio, que no son identificadores de la aplicación. Se conservó la secuencia de bloques y se mantuvo el material audiovisual.

- Para q1, q2, q7, q8, q9 y q10 se revisaron las propiedades comunes, el control de versiones, Indicator y Relationship de [STIX 2.1 de OASIS](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html). Se separan una valoración del creador y una observación posterior. La agrupación de duplicados es un criterio local para evitar contar dos veces el mismo dato y preservar fuentes distintas. No se presenta como una exigencia del estándar.
- Para q3 se distingue retirar del uso habitual de borrar el historial. El [artículo 5.1.e del RGPD](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/) vincula el plazo de conservación a la finalidad cuando se tratan datos personales. No fija siete días universales.
- Para q6, la lección, dos comprobaciones, la tarjeta y el glosario se contrastaron las colecciones y el alcance de los canales con [TAXII 2.1](https://docs.oasis-open.org/cti/taxii/v2.1/os/taxii-v2.1-os.html), secciones 1.6, 5 y 6. Para el marcado se usaron el [ejemplo TLP 2.0 de OASIS](https://github.com/oasis-open/cti-stix-common-objects/blob/main/extension-definition-specifications/tlp-2.0/examples/tlp-amber%2Bstrict.json) y la [guía de FIRST](https://www.first.org/tlp/docs/tlp-a4.pdf#page=3). La regresión valida la sintaxis JSON, la forma de los identificadores, la referencia, la precisión y el orden temporal. No es una certificación de interoperabilidad completa.

889 pruebas aprobadas, una omitida, TypeScript y compilación correctos. La huella 186df60d03b00b529ae86be155fb43875076dd21c564a1971eea9be33befc050 de las 879 preguntas se conserva. Cero errores deterministas de contenido y 275 archivos audiovisuales coincidentes. En los siete anchos, REVIEW_EVIDENCE=stix en scripts/check-quiz.cjs completa el quiz con teclado, verifica correspondencia de explicaciones, destinos y foco del bloque con elementFromPoint. Se revisaron las capturas a 390 y 1366 px. scripts/check-stix-study.cjs comprueba en otros siete recorridos el idioma y foco de la respuesta de fc315, su programación previa sin cambios, la definición del glosario, dos búsquedas y el regreso desde la lección al resultado.



### Medición de GCTI frente a 8cd2f31f

[480 cargas](lectura-local/mediciones-8cd2f31f-pr262.jsonl), [192 de repetición](lectura-local/mediciones-repeticion-pr262.jsonl) y [192 con puertos intercambiados](lectura-local/mediciones-invertida-pr262.jsonl). ROUNDS=48 y ROUTES=exam-gcti,quiz/s3m5,search-gcti,cards-gcti,glossary-gcti con scripts/measure-study.cjs. Repeticiones con ROUTES=search-gcti,glossary-gcti. Dos compilaciones separadas en orden alternado, sin otras pruebas intensivas del proyecto, Chromium a 390 × 844, CPU ×2, sin caché, 1 MB/s, 50 ms de latencia. En el último archivo se invirtieron los directorios que se pasan al programa. En ese archivo version 0 es la nueva y 1 la base. Las tablas mantienen el sentido nueva menos base en las tres series. Cada tiempo indica mediana, p75, mínimo–máximo y rango intercuartílico en ms. Los registros incluyen los módulos descargados.

Se comprobaron TAXII y STIX con 5 y 12 resultados de búsqueda, enlace a la lección y 2 y 6 términos de glosario. El quiz añade 1.979 bytes transferidos, el examen 1.679 y la búsqueda 292. Quedan 43.245 bytes de margen decodificado en quiz, 2.834 en tarjetas y 4.526 en glosario. La búsqueda tarda más en estar disponible en las tres series por pareja de mediana (+31, +47,5 y +8 ms). Para la primera consulta se observan −2,5, +1,5 y −3 ms. El glosario pasa de +28 y +47,5 a −11,5 ms de disponibilidad. La asignación a los servidores y el momento de ejecución cambian juntos. No se puede aislar su efecto ni atribuir causalidad a los textos. Tres pruebas del análisis de trazas aprobadas.

| Ruta | Versión | Pares | B transferidos | B decodificados | JS | Disponible | Primera | Segunda | Tareas largas (ms) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| exam-gcti | Base | 48 | 240891 | 733044 | 8 | 1351/1426/855–2675/166 | 132/156/87–407/38 | 66/82/64–131/17 | 173.5/227/50–690/113 |
| exam-gcti | Nueva | 48 | 242570 | 738394 | 8 | 1324.5/1427/919–1919/167 | 133.5/155/88–390/37 | 66/81/64–112/16 | 155.5/214/0–519/145 |
| quiz/s3m5 | Base | 48 | 147304 | 451405 | 8 | 1081/1178/856–2118/216 | 86/95/54–113/23 | 66/98/64–141/33 | 112/142/0–283/85 |
| quiz/s3m5 | Nueva | 48 | 149283 | 456755 | 8 | 1105/1238/863–2225/276 | 83/95/53–120/26 | 66.5/98/62–209/33 | 114/149/0–482/86 |
| search-gcti | Base | 48 | 274334 | 859959 | 5 | 1314.5/1383/1003–1730/143 | 99/114/70–343/28 | 83/100/63–282/19 | 106.5/150/0–360/96 |
| search-gcti | Nueva | 48 | 274626 | 860713 | 5 | 1340/1445/944–1976/188 | 100/115/70–217/29 | 83/105/64–163/24 | 119/166/0–305/105 |
| cards-gcti | Base | 48 | 374562 | 1097097 | 4 | 1248.5/1320/965–1641/168 | 95.5/120/69–255/39 | 83/98/67–166/16 | 123.5/237/0–436/177 |
| cards-gcti | Nueva | 48 | 374604 | 1097166 | 4 | 1240/1321/981–2010/144 | 96.5/121/69–223/37 | 83/99/66–199/17 | 133/211/0–534/146 |
| glossary-gcti | Base | 48 | 374009 | 1095405 | 4 | 1344/1452/1050–2662/194 | 105.5/130/48–439/43 | 64/65/31–115/17 | 143.5/212/0–530/131 |
| glossary-gcti | Nueva | 48 | 374052 | 1095474 | 4 | 1337/1469/1121–2544/179 | 94/105/51–489/32 | 63/65/32–122/16 | 128.5/185/0–933/120 |
| search-gcti (repetición) | Base | 48 | 274334 | 859959 | 5 | 1313.5/1411/924–1537/153 | 103/126/70–202/39 | 83/99/64–133/33 | 116.5/151/0–237/86 |
| search-gcti (repetición) | Nueva | 48 | 274626 | 860713 | 5 | 1358/1442/882–1695/138 | 103.5/121/71–305/33 | 82/98/65–198/32 | 119.5/159/0–442/93 |
| glossary-gcti (repetición) | Base | 48 | 374009 | 1095405 | 4 | 1301.5/1422/1025–1697/215 | 102.5/173/53–296/89 | 63/65/31–83/17 | 135.5/192/0–464/129 |
| glossary-gcti (repetición) | Nueva | 48 | 374052 | 1095474 | 4 | 1356/1442/1107–1705/152 | 89.5/115/53–267/34 | 49/65/31–81/17 | 131/172/0–355/107 |
| search-gcti (puertos intercambiados) | Base | 48 | 274334 | 859959 | 5 | 1339.5/1433/909–2471/250 | 105.5/130/69–371/43 | 82/98/63–182/27 | 113/193/0–378/128 |
| search-gcti (puertos intercambiados) | Nueva | 48 | 274626 | 860713 | 5 | 1344.5/1417/918–2188/209 | 117/134/69–426/47 | 83/114/65–288/47 | 130/188/0–681/128 |
| glossary-gcti (puertos intercambiados) | Base | 48 | 374009 | 1095405 | 4 | 1338/1434/1068–4174/180 | 101/142/51–247/56 | 64.5/65/32–67/17 | 142/224/0–667/147 |
| glossary-gcti (puertos intercambiados) | Nueva | 48 | 374052 | 1095474 | 4 | 1338/1448/1111–1805/196 | 97/117/52–250/36 | 62.5/64/31–82/17 | 129.5/172/0–266/114 |

Cada celda siguiente indica la mediana de la diferencia por pareja en ms (nueva menos base), su rango intercuartílico y los pares en los que la nueva fue más rápida o acumuló menos tiempo en tareas largas. Total suma disponibilidad y las dos interacciones.

| Ruta | Δ B transferidos | Δ B decodificados | Disponible | Primera | Segunda | Total | Tareas largas |
|---|---:|---:|---|---|---|---|---|
| exam-gcti | 1679 | 5350 | -10 / 190 / 26 | -3.5 / 48 / 26 | 0 / 17 / 21 | -31 / 239 / 29 | -36.5 / 132 / 28 |
| quiz/s3m5 | 1979 | 5350 | 17.5 / 151 / 22 | -0.5 / 28 / 24 | 0 / 2 / 17 | -10 / 210 / 25 | 3 / 81 / 20 |
| search-gcti | 292 | 754 | 31 / 137 / 18 | -2.5 / 37 / 27 | -0.5 / 32 / 24 | 20.5 / 164 / 21 | 9 / 135 / 20 |
| cards-gcti | 42 | 69 | -1 / 232 / 24 | 3.5 / 40 / 23 | 0 / 31 / 17 | 3 / 273 / 24 | 8 / 102 / 20 |
| glossary-gcti | 43 | 69 | 28 / 167 / 21 | -12.5 / 53 / 29 | 0 / 19 / 21 | 3 / 160 / 24 | 9 / 154 / 23 |
| search-gcti (repetición) | 292 | 754 | 47.5 / 157 / 15 | 1.5 / 41 / 19 | 0 / 32 / 23 | 44.5 / 179 / 16 | 17.5 / 116 / 20 |
| glossary-gcti (repetición) | 43 | 69 | 47.5 / 167 / 16 | 0 / 100 / 23 | -1.5 / 32 / 25 | 31.5 / 138 / 18 | -11 / 157 / 25 |
| search-gcti (puertos intercambiados) | 292 | 754 | 8 / 240 / 20 | -3 / 59 / 26 | 1 / 33 / 20 | -12.5 / 238 / 25 | 0 / 149 / 23 |
| glossary-gcti (puertos intercambiados) | 43 | 69 | -11.5 / 213 / 27 | -14.5 / 51 / 30 | -1 / 14 / 26 | -19.5 / 164 / 31 | -55.5 / 168 / 32 |
