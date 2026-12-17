# Producción de Blender, auditoría y mediciones

Corte local de diciembre de 2026. La [guía del estudio](estudio-local.md) explica cómo reproducir las
pruebas. Los tiempos se indican en segundos de reloj, salvo las columnas que especifican otra unidad.
La referencia histórica es el máster local de [«NTP y la hora»](https://llopez-s.github.io/ticourse/#/learn/op3m4?video=hora-arcedo&start=0).
Los [resultados de la producción y las correcciones](resultados-estudio.md) incluyen las órdenes para repetirlos.
El piloto de «Alta disponibilidad» es material privado de prueba. Este cambio no publica una lección nueva.

## Qué costó crear NTP

El archivo terminado dura 318,4 s y contiene 9.552 fotogramas, 33 tomas, 50 marcas, 84 subtítulos,
5 tarjetas de examen, 3 preguntas y 8 capítulos. En los registros locales de `hora-arcedo/out/blender`
se distinguen tres clases de trabajo.

1. **Puesta en marcha.** Elección de voces y herramientas, preparación y descarga de modelos, comparación
   de timbres, diseño y selección de Norte entre siete propuestas, pruebas de color, creación de materiales,
   sistema de geometrías, rótulos, mezclador, validador y visor. Conservar la referencia sintética y el
   motor evita repetir esta exploración en cada episodio.
2. **Trabajo editorial propio de la lección.** Contrastar la explicación, fijar los giros del relato,
   resolver los cálculos, dibujar el movimiento y las comparaciones, preparar los distractores, escuchar
   los empalmes y comprobar el resultado con subtítulos. Este trabajo se mantiene. En NTP se corrigieron
   diez tramos de respiración en cinco tomas, después de la escucha.
3. **Trabajo repetible.** Desglosar marcas y pronunciación, sintetizar y alinear, preparar planos,
   renderizar, mezclar, empaquetar y comprobar. Aquí se concentra la comparación de rendimiento.

### Reconstrucción de la ruta anterior

| Fase | Evidencia y coste recuperado | Decisión aplicada |
| --- | --- | --- |
| Guion, léxico y planificación | Revisión previa, marcas de datos y capítulos. El manifiesto de grabación inicial difería de la voz acabada. | El plan usa el analizador del curso. Los créditos identifican la voz efectiva. Se comprueba el inventario antes de escribir. |
| Voz | `voz-lote.log` registra 1.930 s para 30 tomas nuevas, 232,375 s de voz, 498,3 s por minuto. Se reutilizaron tres. Las 33 originales sumaban 256,482 s. | La ruta previa ya ordenaba lotes, conservaba el modelo, vinculaba búferes y usaba INT8. El estudio evita cargar una tabla completa de 1,24 GB y separa predicción y decodificación. |
| Transcripción y revisión | Las marcas del registro de ASR cubren unos 416 s sin el arranque ni la primera toma. Hubo confusiones en palabras y siglas. | Reutilizar cada toma por su contenido, conservar los avisos y revisar el audio en contexto. |
| Maquetas y pases | 14 maquetas y 641 poses finales. `extremos.log` aporta 28 en 783,96 s, `medidor-claves.log` dos en 98,32 s y `movimiento.log` 611 en 13.979,78 s. | 14.862,06 s de render acumulado, 23,19 s por pose. Solo la aguja necesitó 73 poses y 1.743,39 s. Prioridad al ahorro de pases y sombras estáticas. |
| Previa y montaje | 14 pruebas de maqueta en 141,71 s. El secuenciador final en ocho tramos suma 582,56 s, unos 61 ms por fotograma. El ensamblado tardó alrededor de 14,8 s. | Tiempo local por escena, recursos externos incluidos en la huella y ensamblado con copia de H.264 y AAC. |
| Verificación y entrega | `revision-video.log` registra unos 46 s de lectura y láminas de control. Hubo verificaciones adicionales de sincronía, reapertura, visor y reproducción. | Reproducir y decodificar, comprobar la copia extraída y separar el resultado técnico de la decisión humana. |

La voz y el render llegaron a solaparse. La suma de los tiempos anteriores **no da el tiempo total de NTP**.
No se conservan un reloj único de principio a fin, un pico global de memoria ni un registro fiable del tiempo
humano de todas las revisiones. Se mide de nuevo una carga común para comparar el ciclo completo.

**Fallos de reutilización observados.** En el material histórico, `narrar.py` podía aceptar un WAV existente
sin cotejar la huella calculada y `timbre.py` podía devolver una secuencia agotada sin fin natural.
`planos.py` tomaba el tamaño de un PNG como prueba de terminación. `grafica.py` dibujaba antes de consultar
el resultado. `exportar.py` identificaba el proyecto entero sin cubrir el contenido de cada referencia
externa. `control.py` podía perder la última congelación. También se podía readquirir por error el candado
dentro de un mismo proceso. Los recibos por resultado, la validación del fin de voz, el análisis hasta el
último fotograma y los tokens del candado cubren estas situaciones.

## Equipo y línea base

Windows, Intel Core i7-1260P de 12 núcleos y 16 procesadores lógicos, 16.068 MiB de RAM. Blender 5.3.1
solo enumeró CPU en Cycles. ONNX Runtime 1.30.0 ofreció CPU y Azure. Se ejecutó todo localmente en CPU.
La disponibilidad de memoria y la carga del equipo cambiaron durante las pruebas. No se cerraron procesos
de usuario. Python 3.12.4, NumPy 1.26.4, faster-whisper 1.2.1, FFmpeg 9.0.2 y FFprobe 7.1.

Antes de cambiar el flujo se tomaron dos lecturas del guion, dos controles del máster, dos series de Cycles
y dos ensayos de ASR. Para voz se repitieron aparte las funciones originales con las mismas frases del piloto,
en directorios privados con salidas vacías. Los originales se conservaron en su sitio.

| Prueba | Primera | Segunda | Observación |
| --- | ---: | ---: | --- |
| Desglose del guion | 0,196 | 0,345 | Lectura, sin comprobación de otras copias ni producción. |
| Control histórico del MP4 de NTP | 41,951 | 97,341 | Informes iguales, incluido el SHA del archivo. |
| Whisper anterior, cuatro tomas, primera pasada | 58,395 | 28,176 | Pico del proceso aproximado de 765 MiB, mismo material en ambas. |
| Whisper anterior, cuatro tomas con datos guardados | 4,634 | 8,137 | Este microensayo no equivale a alinear las diez tomas del piloto. |
| Norte anterior, diez frases, lotes de cuatro | 410,654 | 469,440 | Pico individual de 3.774 y 4.067 MiB, CPU máxima del 25 %. |
| Cycles, fotograma 38 de la aguja, ocho muestras | 27,02 | 39,83 | Misma cámara, resolución 1010 × 952 y reducción de ruido. |
| Muestreo adaptativo, mínimo cuatro, umbral 0,055 | 20,77 | 23,22 | Mismo RGBA que el ensayo anterior. |
| Otra petición de hilos en el script | 21,27 | 31,54 | La orden de Blender fijaba seis. No permite atribuir la diferencia al número de hilos. |
| Sin reducción de ruido | 7,39 | 6,01 | Rechazado. La pérdida de detalle y el ruido se midieron contra la misma referencia. |
| Referencia de 20 muestras | 107,21 | 38,27 | Referencia visual, sin pretensión de medir una mejora global a partir de este fotograma. |

Frente a la referencia de 20 muestras, los renders filtrados dieron 38,86 dB de PSNR en RGB y el render
sin filtro 30,78 dB, con diferencias de hasta 199 niveles. Se mantiene la reducción de ruido. La configuración
conserva geometría enlazada, iluminación estable, datos persistentes de Cycles y semilla fija. Véanse
[muestreo de Cycles](https://docs.blender.org/manual/en/5.0/render/cycles/render_settings/sampling.html) y
[rendimiento](https://docs.blender.org/manual/en/5.0/render/cycles/render_settings/performance.html).
Las cifras proceden de las ejecuciones locales.

### Voz, dicción y mezcla

Se conservan la pronunciación española de Norte, el perfil acústico, los grafos INT8 ya utilizados y
el decodificador FP32. La sesión limita hilos, evita esperas activas y mantiene los datos de contexto.
La proyección de texto lee solo las filas necesarias en una revisión verificada por SHA-256. Para otras
revisiones se ejecuta el grafo íntegro con una reserva de memoria mayor. La prueba independiente de
393 vectores dio diferencia máxima cero con tres, cuatro y cinco hilos. Se verificaron los WAV completos
además de los vectores. No hay evidencia local suficiente para introducir una cuantización adicional.

Fuentes de diseño y comprobación técnica del modelo y del paralelismo en
[Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS/blob/main/qwen_tts/inference/qwen3_tts_model.py),
[configuración de hilos de ONNX Runtime](https://onnxruntime.ai/docs/performance/tune-performance/threading.html)
y [cuantización](https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html).

En la primera ejecución válida del estudio se sintetizaron 87,867 s de voz cruda en 294,047 s de fase,
200,8 s por minuto. El proceso completo tardó 295,8 s y el pico muestreado fue de 3.133 MiB.
La referencia ya estaba preparada tras un intento interrumpido. Se separa esta cifra de las series
íntegramente frías. Los WAV resultaron idénticos por SHA-256 en las diez frases frente a ambas series
anteriores. La escucha a igual sonoridad incluyó «MTBF», «MTTR» y el ejemplo de 150 días. La equivalencia
de los WAV no certifica por sí sola el ritmo tras la conformación o la inteligibilidad con música.

### Prueba de regiones

Quince posiciones de tres maquetas, doce pares distintos y tres primeras poses compartidas. El primer
recorte era demasiado estrecho para algunos reflejos y sombras. En el ascensor se observaron 40,79 dB
y un 0,111 % de píxeles con desviación superior a 32 niveles. Se amplió la zona de rellanos y zócalo
y se incluyeron los reflejos de los mandos. El segundo cotejo arrojó de 47,81 a 53,60 dB entre las
imágenes distintas y como máximo el 0,0003 % de píxeles por encima de ese umbral.

Los tiempos individuales de los quince pases sumaron 315,50 s para regiones y 365,52 s para cuadro
completo, con carga variable. Se usaron los tiempos originales de los recibos de render porque la segunda
comparación ya tenía los cuadros completos en caché. Los mapas de error amplificado se revisaron sobre
fondo oscuro. El motor usa cuadro completo en una maqueta nueva o con parámetros de cámara distintos.

Un control posterior de las 129 poses mostró el riesgo de limitar la revisión a los extremos y al
centro de una acción. En la posición 6 de la fachada se encontraron diferencias superiores a 32 niveles
en el 0,02032 % de los píxeles de la primera versión del piloto. La diferencia era local y podía
pasar inadvertida en una medida global. Respecto al máster sin recorte se obtuvo un SSIM medio de
0,999767 y una PSNR media de 60,38 dB en el vídeo, con las mismas pistas de programa. Se decidió
comprobar todas las poses reales y conservar cualquier cuadro entero que no supere el cotejo.

La versión inicial de la comparación de vídeo usaba el hash de los paquetes de cada pista. El texto
de los subtítulos coincidía, aunque en los archivos SRT y VTT dos límites entre entradas habían
cambiado un fotograma al volver a reconocer el mismo audio. Por eso se cotejan también los tiempos
del texto y la cronología completa antes de comparar el rendimiento.

**Segundo perfil.** Se calcularon 55 intervalos de las tres maquetas con siete fondos completos y
122 regiones. La suma de superficies que hay que renderizar con este perfil inicial equivale al 20,93 %
del cuadro completo. Se volvió a renderizar cada región en Cycles y se comparó la composición con el
cuadro completo sobre azul oscuro. El umbral de revisión fue de 47,5 dB de PSNR por imagen y 0,001 %
de píxeles con desvíos de más de 32 niveles. Se examinaron los mapas de error ampliado de las peores poses.

| Maqueta | Poses | Regiones | PSNR mínima (dB) | Máximo sobre 32 (porcentaje) |
| --- | ---: | ---: | ---: | ---: |
| Fachada | 32 | 30 | 53,67 | 0 |
| Ascensor | 69 | 66 | 48,36 | 0,0003 |
| Palancas | 28 | 26 | 50,82 | 0,0001 |

En las 129 poses, los tiempos registrados por Cycles sumaron 6.541,21 s de cuadro completo y
1.172,45 s para el perfil, contando el tiempo de generación original de los siete fondos en ambos.
Estas cifras incluyen poses separadas por pausas, horas y cargas de CPU muy desiguales. Tampoco
incluyen el pegado de cada pase ni el arranque de Blender. Para medir velocidad se usa el ciclo
independiente de las series en frío.

### Secuenciador, color y portabilidad

La primera previa nativa de 960 × 540 con poses de prueba necesitó 130,64 s para los tres clips en Blender,
más 1,06 s para ensamblar. Al ajustar la música y la atenuación de nueve posibles respiraciones en cinco
tomas, se conservaron los tres clips. Se necesitaron 40,25 s de proceso y 3,13 s de preparación, más
194,8 s de espera detrás de otro trabajo. Una espera de cola puede dominar una corrección corta.

El primer experimento de montaje por estados eliminaba fotogramas repetidos pero llamaba al render de
imagen fija una vez por cambio y escribía PNG de 6,23 MB. El montaje final de ese intento necesitó 699,97 s
y 3.086 MiB de datos nuevos en disco, con tres hilos y carga variable. Se descartó esa implementación.
La segunda versión construye una secuencia corta de estados en Blender, conserva todos los pasos de
interpolación y los procesa de 24 en 24. En la apertura los 51 PNG fueron idénticos al decodificar y
pasaron de 317.868.210 a 37.217.874 bytes. Las pruebas usaron distinto número de hilos, por lo que la
comparación de velocidad se hace aparte con los ensayos completos.

El control detectó que un PNG con transferencia sRGB podía transmitir esa etiqueta al codificador incluso
cuando el contenedor pedía Rec. 709. La prueba de una imagen confirmó la corrección con `setparams` en
la salida del filtro RGB a YUV. Se exigen las tres etiquetas de color también al leer el archivo final.
Se detectó además una portada magenta al resolver rutas relativas desde el directorio de caché. La
portada se renderiza con las rutas absolutas antes de hacer portátil el proyecto, se comprueba su
contenido y se contrasta con el render del proyecto extraído en otro directorio.

La reapertura del ZIP se probó en copias extraídas a directorios temporales. En cada caso se
reconstruyó y abrió el proyecto y se compararon los píxeles de la portada y 27 muestras contra la
referencia. La caché del secuenciador pertenece a la sesión de Blender y hay que configurar también el
proceso que abre el archivo extraído. Las preferencias de la usuaria no cambian.

| Parámetros en la reapertura | RAM máxima del árbol (MiB) | Segundos de reapertura | Comparación por ejecución |
| --- | --- | --- | --- |
| Ajustes iniciales | 2.984,6 / 2.899,1 | 12,078 / 12,203 | 28 idénticas |
| Límite de 384 MiB | 1.146,3 / 1.150,1 | 15,172 / 16,719 | 28 idénticas |
| Límite de 256 MiB sin guardar la imagen final en caché | 1.025,7 / 1.102,4 | 23,703 / 22,125 | 28 idénticas |

Se eligió 384 MiB. El pico medio de esta operación baja de 2.941,85 a 1.148,2 MiB (61 %).
El coste observado es de 3,8 s adicionales de media. Las primeras cuatro pruebas alternaron los perfiles
en orden B–A–A–B con un tope de seis hilos y cinco efectivos en una de las de referencia. El tercer
ajuste se ensayó después. La carga varió. Este porcentaje se refiere a la reapertura. El pico del ciclo
completo sigue condicionado por la voz. Al guardar el proyecto se resolvieron las fuentes desde la carpeta
de medios y se comprobaron las [propiedades de las tiras de Blender 5.3](https://docs.blender.org/api/5.3/bpy.types.Strip.html)
en los archivos realmente abiertos.

### Validez del piloto

Se escogió `nueves-arcedo`, lección `op4m1`, tras comprobar el estado `scripted` y la ausencia de
grabación o entrega registrada. La prueba usa diez tomas del guion, con tres escenas y una pregunta
completa. La referencia de disponibilidad a largo plazo se contrastó con
[AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel-availability-and-recovery-objectives.html).
Para 150 días de servicio y una hora de recuperación se obtiene 3.600 / 3.601 ≈ 99,97 %.
Al comparar 4.000 / 4.002 con 2.000 / 2.001 el resultado es el mismo, aproximadamente 99,95 %.
Esta comparación asume el modelo sencillo de alternancia de servicio y reparación del ejemplo.

Se repitió el control del máster de NTP tras cambiar la medición de sincronía. Se obtuvieron exactamente
los mismos resultados que al inicio en ambas ejecuciones, de 77,477 y 79,338 s. La variación entre pruebas
del mismo control impide atribuir una mejora global a la agrupación de ventanas de audio.

### Lectura de resultados válidos

Se ensayaron 139 archivos que suman 572.111.035 bytes. Se alternaron tres ejecuciones de la copia
con comprobaciones redundantes y tres de la nueva, con los mismos archivos en origen y destino.
Al verificar un recibo, se conserva durante el trabajo el hash ya calculado. El archivo entregado
se sigue leyendo y verificando. Las lecturas para calcular huellas bajaron de 556 a 278, es decir,
de 2.288.444.140 a 1.144.222.070 bytes por pasada. Los tiempos fueron 3,637 / 3,521 / 3,028 s y
1,898 / 1,984 / 1,641 s. Las medianas de 3,521 y 1,898 s dan 1,86× en esta operación.

## Qué se puede automatizar

Para comparar intervenciones se reconstruyó un recorrido lineal con el diseño ya elegido. Se cuentan
grupos de órdenes, sin atribuirles minutos humanos. La base agrupa las variaciones de voz y su instalación,
y admite combinar las opciones de la mezcla y de `exportar.py --todo`.

| Acción en el procedimiento anterior | Entrada de NTP | Estudio |
| --- | --- | --- |
| Generar e instalar las tomas | `narrar.py` | `producir` |
| Obtener el contraste de ASR | `reconocer.py` | Incluido |
| Conformar las marcas y subtítulos | `tiempos.py` | Incluido |
| Preparar los pases 3D | `planos.py` | Incluido |
| Dibujar los elementos fijos | `grafica.py` | Incluido |
| Componer las tiras | `montaje.py` | Incluido |
| Procesar las pistas y la mezcla | `mezcla.py` | Incluido |
| Construir, renderizar y unir | `exportar.py`, que llama a `editor.py` | Incluido |
| Verificar el vídeo | `control.py` | Incluido |
| Reabrir y archivar | `entrega.py` | Incluido |
| Generar el HTML de estudio | `visor.py` | Incluido |
| Probar el visor en el navegador | `probar_visor.cjs` | `revisar` |

Esto da 12 puntos de intervención operativa frente a 2 órdenes, un 83,3 % menos en ese modelo.
Se excluyen en ambos casos la preparación inicial, las pruebas de dirección, las correcciones y la
aceptación editorial. No hay un registro de pulsaciones, sesiones o minutos humanos que permita
comprobar una reducción del 80 % del trabajo total de una persona. Separar el visionado permite
elegir cuándo ocupar el navegador durante la duración completa del vídeo.

## Ensayos con otras aplicaciones activas

El bloqueo de trabajos pesados abarca las copias del curso en la máquina. Un identificador por adquisición
y el estado de los procesos hijos permiten comprobar si un cálculo sigue activo cuando desaparece su
lanzador. Durante un render se mantuvo el equipo disponible para otras aplicaciones. En una orden de pausa
del piloto, el proceso terminó la pose en curso. Se cotejaron los siete resultados ya guardados antes
y después de reanudar, con el mismo SHA-256 y la misma fecha de escritura. La fase retomó las 109 poses
que faltaban. El tramo reanudado duró 2.339,97 s. Se excluye del ensayo en frío.

En otra prueba de referencia se observaron periodos de uso externo de CPU superiores al 90 % y menos
de 512 MiB de memoria disponible. La protección se activó tras ocho lecturas consecutivas por debajo
del límite. Se observaron además cinco minutos de espera sin iniciar el actor de voz, seguidos de una
pausa con código 75. En esa situación se pudieron procesar pases con `pases` sin cargar el modelo.
La independencia de estas fases es útil en equipos compartidos.

Una pose completa del ascensor tardó 202,284 s cuando solo quedó un hilo. Fijar ese presupuesto durante
las otras 93 poses habría ignorado las oportunidades de recuperar capacidad. Se introdujeron grupos
adaptativos. El primer bloque de 32 poses a seis hilos tardó 2.051,984 s. El siguiente se redujo
a una pose. Al cotejar la orden de Windows con el presupuesto se observó que `-t` conservaba el valor
inicial, aunque el tamaño de cada grupo sí cambiaba. Se pausó el proceso tras 42 poses nuevas y se
corrigió el lanzamiento para construir la orden después de determinar los hilos. La regresión comprueba
el argumento efectivo en tres lanzamientos. En la reanudación, para las 51 poses pendientes, se
cotejaron la configuración del grupo, la orden de Windows y el registro en directo. Los tres coincidieron
al pasar de cinco a siete hilos después de 12 poses. Estas muestras documentan contención y recuperación y
se excluyen de los cálculos de velocidad.

Para probar la cesión automática se envió al coordinador de un trabajo de cinco poses reales la señal
simulada de ocho muestras con 410 MiB libres. No se agotó la memoria del equipo. El primer Blender acabó
una pose, devolvió los recursos y el segundo procesó las cuatro restantes. La primera conservó fecha y
huella. Las cinco coincidieron píxel por píxel con sus referencias. El ensayo ocupó 31 s y un máximo
muestreado de 428,7 MiB. Se verificaron aparte los casos de falta de disco, pausa manual, error real
y señales de otra ejecución. Como máximo se permiten dos recuperaciones de memoria por orden.

### Qué cuenta como frío y qué cuenta como caliente

- **Control.** El mismo motor y guion con cuadro completo y secuenciador nativo. Aísla la decisión de
  imagen. El código histórico de NTP contiene identificadores, tarjetas, voz y capítulos fijos. Producir otro
  episodio de principio a fin con él exigiría reescribirlo. El control de ciclo completo conserva las mejoras
  comunes, incluidas las de voz. No se le suma el ahorro de un microensayo de otra versión.
- **Estudio con caché aislada.** Directorio nuevo para la biblioteca y todo el trabajo del piloto. Los grafos,
  fuentes, efectos y herramientas ya están instalados en la máquina. No se vacía la caché de Windows.
- **Biblioteca preparada.** Otro directorio sin clips, WAV, subtítulos ni montaje. Comparte únicamente la
  biblioteca de recursos cuya huella coincide. El ejemplo vuelve a pedir las mismas maquetas y acciones.
  Una historia con una maqueta nueva paga el coste de sus pases. Es un caso favorable de reutilización.
- **Repetición caliente.** Mismo directorio, parámetros, código y contenido. Se exigen cero reconstrucciones
  y se cotejan las huellas de las tomas, los clips y el máster. La comprobación de la entrega se conserva.

La duración neta excluye la cola global e incluye la espera por recursos. La RAM y CPU del cálculo se muestrean
una vez por segundo en el árbol de Python y sus hijos. El lanzador de Node, el navegador de revisión y las
demás aplicaciones quedan fuera de ese pico. Un proceso breve puede terminar entre dos lecturas. El pico
individual del sistema operativo complementa el muestreo. El tamaño del ensayo y las escrituras acumuladas
miden conceptos distintos. El máximo descenso de espacio libre del volumen incluye cualquier otra escritura
del equipo. En la repetición con biblioteca común, su almacenamiento previo se contabiliza aparte.
