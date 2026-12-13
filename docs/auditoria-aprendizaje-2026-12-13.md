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

## Pendientes ordenados

| Prioridad y evidencia | Propuesta y beneficio | Esfuerzo / riesgo | Cierre verificable |
|---|---|---|---|
| P2 · README y CLAUDE discrepan en cifras GCTI (27 y 28 lecciones) y Redes y ENS (33 y 32) | Acordar qué incluye cada total y generarlo desde el catálogo al publicar. Evitar cifras antiguas y diferenciar ampliaciones | M / bajo | Contrastar totales con el registro activo y comprobar la generación en CI |
| P2 · App protege carga de lecciones y supuestos con RouteLoadBoundary, otras rutas diferidas solo tienen Suspense | Simular interrupciones al cargar rutas secundarias y extender la recuperación donde falle. Evitar dejar al alumno sin una acción útil | M / medio | Fallo de carga controlado y recuperación tras recargar con progreso intacto |
| P2 · La ruta de tarjetas usa useTrack y el registro completo. El arranque del panel usa un catálogo reducido | Perfilar por separado mazos, glosario y contenido compartido antes de dividir paquetes. Reducir transferencia si se confirma el coste | M / medio | Comparar varias cargas frías del mismo build y probar enlaces directos en los tres cursos |
| P2 · El procedimiento audiovisual exige inspección manual a dos tamaños | En futuras grabaciones, adjuntar al control de escena las dos vistas y la revisión de subtítulos para ahorrar repetición | M / bajo | Una escena pendiente revisada a 800 y 480 px, con pasos y texto legibles, sin tocar grabaciones existentes |
| P2 · Los avisos temporales de XP se superponen a la revisión en las capturas | Evaluar su posición o agruparlos para facilitar la lectura | P / bajo | Tras un simulacro con varias recompensas debe poder leerse la primera explicación sin esperar |
| P3 · El panel calcula la lección pendiente por finalización | Evaluar con alumnos un regreso al último bloque leído, independiente de completar o convalidar. Acordar antes el alcance de persistencia | G / medio | Validar con usuarios el regreso en dos dispositivos y la política de borrado antes de publicar |

## Referencias y procedimiento

El [manual de Anki](https://docs.ankiweb.net/manual/studying) muestra la próxima revisión por respuesta. Aquí se usa el cálculo propio de Alertópolis. La [guía del IES](https://ies.ed.gov/ncee/WWC/PracticeGuide/1/Published) recomienda espaciar el estudio y practicar la recuperación. [Microsoft Learn](https://learn.microsoft.com/en-us/certifications/practice-assessments-for-microsoft-certifications) enlaza las explicaciones con material de estudio. Es una referencia para evaluar la revisión de fallos.

Para vídeos aún sin grabar rige [Voz y lectura](../video/engine/README.md#voz-y-lectura). Usar clarity, conservar music y empezar sin mix. Verificar texto efectivo de al menos 32 px y franja de subtítulos de 872 a 1046 px. No regenerar manifiestos, mezclas ni grabaciones publicadas. El muestreo no equivale a certificar sincronía audiovisual ni a revisar exhaustivamente bancos de preguntas. No se modificaron afirmaciones técnicas.

## Comprobaciones del primer lote

- npm run check en Windows con Node 26. Vitest registró 701 casos superados y uno omitido en 50 archivos. TypeScript y compilación correctos. Vite generó el paquete tracks de 4071,86 kB (1354,25 kB gzip). Es tamaño del artefacto, no tiempo de carga. El panel tiene su propia ruta de arranque.
- Chromium en 360, 768 y 1366 px. El ancho final coincidió con cada viewport, incluidos los 768 px que antes daban 785. Al revelar se enfocó el párrafo de respuesta y al avanzar el encabezado de pregunta. La primera valoración se alcanzó por Tab. Al recargar quedaron una pendiente y ocho nuevas. Salir devolvió el foco al botón de inicio.
- En producción también se muestrearon en 390 px Redes y ENS (primera lección, cartas y examen) y Security+ (recorrido, fundamentos, lección y cartas). El ensayo previo de revisión completó tres sprints de Redes y ENS con 40 respuestas por intento, ocho en blanco. La pantalla enumeró las 40 en los tres casos.
