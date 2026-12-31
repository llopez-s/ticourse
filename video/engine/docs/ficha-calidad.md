# Revisión de un vídeo de Alertópolis

Copia esta ficha en la carpeta local de entrega. Si `revisar` ya la ha creado, completa esa y no abras otra. Sigue el [procedimiento](produccion-blender.md).
Deja pendiente cada comprobación sin evidencia. Si un paso no corresponde al encargo, explica el motivo.
Tras cualquier cambio, abre de nuevo las comprobaciones afectadas y vincúlalas al nuevo máster.

| Identificación | Rellenar |
| --- | --- |
| Episodio, pista, lección y perfil | |
| Versión del guion, fecha y fuentes contrastadas | |
| Encargo y alcance de producción, subida e integración | |
| Voz real, procedencia, versión, léxico y referencia | |
| Blender, escenas, música, créditos y licencias | |
| Fecha de revisión, responsable y SHA-256 del MP4 | |

Anota el alcance, el diseño usado y el identificador de ejecución que figura en `estado.json`. En el
[estudio local](estudio-local.md) acompaña la ficha con `control.json`, `diccion.json`, `acento.json`,
`logs/<ejecución>/fases.json` y `revision/reproduccion.json`. Verifica que el SHA-256 del archivo revisado
coincide en ambos controles. Conserva los informes previos al corregir una toma. El estudio guarda la
ficha de cada versión bajo `revision/fichas/`, junto a las copias de los controles y de la dicción.
La copia automática se conserva al repetir la reproducción. Completa la parte humana y las fuentes.
En el panel de sonido de `revision/comparar.html` reproduce las tres pistas de cada intervalo y anota
en la ficha qué cambia en la voz, el fondo y los efectos.

| Medición | Resultado, unidad y condiciones |
| --- | --- |
| Versión de Blender, CPU o GPU, hilos y lote de voz | |
| Trabajo en frío, en caliente, espera por memoria y cola | |
| Pico de memoria y almacenamiento, reutilización y correcciones | |
| Acento: ces y zetas medidas y con seseo (`acento.json`), tomas «sin medir» y quién las escuchó | |
| Alertas de voz revisadas, comparación a igual sonoridad y dispositivo de escucha | |
| Fotogramas de lectura, pausas, capítulos y reapertura del editable y del visor | |
| Quietud: % quieto, tramo más largo, composiciones distintas, frente a NTP 43 % / 14,3 s | |
| Variedad: avisos «Variedad · …» de `validar` (ninguno, o el motivo de cada uno), imágenes marcadas como tales | |
| Maquetas distintas y mínimo pedido, cuántas son nuevas y pasos con acción 3D, frente a NTP (14 maquetas en 5:18) | |
| Detalle: protagonista reconocible a 480 px, color y cámara propios y reacción en cada acción, maqueta a maqueta | |

## Antes de producir

Compara las mismas tareas con [NTP](produccion-blender.md#qué-comparar) y las mismas frases entre
las tomas candidatas. Anota tiempos concretos. Una descripción como «suena bien» deja la decisión pendiente.

| Prueba | Escena o tiempo del piloto | Qué se ve y se oye, corrección y segunda comprobación |
| --- | --- | --- |
| Apertura, intención y continuidad de voz | | |
| Cifras, siglas, nombres y respiraciones | | |
| Acción, dato y consecuencia en el plano más denso | | |
| Lectura a 800 y 480 px con subtítulos | | |
| Pregunta o decisión, pausa, solución y distractor | | |

**Decisión del piloto** · Pendiente. Si pierde claridad respecto a NTP, revisa el tramo antes de producir el resto.

## Antes de entregar

- [ ] He comprobado las tomas una a una. Dejo anotadas las discrepancias con la transcripción automática, las repeticiones y los empalmes revisados.
- [ ] La voz suena a español de España: `acento.json` sin seseo, y una persona ha escuchado las tomas sin medir, la melodía y las eses.
- [ ] He visto el montaje completo con la voz definitiva. Los datos, las marcas, el resumen y las preguntas se corresponden con la lección.
- [ ] He comparado la voz, el programa y el AAC en los pasajes suave y fuerte, en una pausa, una transición y el cierre. Anoto los tiempos.
- [ ] He comprobado los ajustes de exportación de imagen y sonido. Adjunto el informe con tasa del AAC, sonoridad, pico, fotogramas, lectura máxima, capítulos y huellas.
- [ ] He revisado la sincronía en cada capítulo y al final, los cortes, la portada, los subtítulos y la transcripción con las opciones.
- [ ] He reabierto la copia editable en otra ruta, comprobado medios, audio y fuentes y comparado renders de muestra.
- [ ] He probado la copia de estudio sin conexión si forma parte de la entrega.

| Tiempo o toma | Incidencia | Cambio aplicado | Evidencia al repetir la prueba |
| --- | --- | --- | --- |
| | | | |

**Decisión de entrega** · Pendiente. Identifica quién escuchó la pieza completa y en qué dispositivo. La reproducción automática del navegador se ejecuta en silencio. Si falta una prueba aplicable o persiste un defecto, corrige y vuelve a comprobar.

## Cuando se haya pedido la publicación

| Paso | Estado y evidencia |
| --- | --- |
| Subida a Alertópolis, ID, privacidad, procesamiento HD, lista, miniatura y subtítulos | Pendiente |
| Autorización de publicación o publicación confirmada por la propietaria, enlace e inserción pública | Pendiente |
| Registro del montaje, huellas públicas, inventario, pruebas y despliegue | Pendiente |
| Enlace a la lección, reproducción completa, capítulos, transcripción y cuestionario | Pendiente |
| Navegadores, anchos revisados, comprobaciones manuales y límites de la automatización | Pendiente |

Conserva la ficha y las evidencias en privado. Comparte en la revisión del proyecto solo los resultados,
las limitaciones y los enlaces aptos para un repositorio público.
