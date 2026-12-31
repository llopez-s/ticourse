# Piloto de alta disponibilidad y comparación del proceso

Este informe complementa la [reconstrucción de NTP](mediciones-blender.md) y los
[ensayos por componente](resultados-estudio.md). Las órdenes para repetir las mediciones están
[al comienzo de esos ensayos](resultados-estudio.md#cómo-repetir-la-medición). La entrega de
«Alta disponibilidad» es privada. Se seleccionaron la visita a la sede, el ejemplo del ascensor y la
segunda pregunta de examen. Son tres escenas del guion `nueves-arcedo` de la pista de oposición.

## Qué se compara

- El **control** usa cuadros completos de las maquetas y el secuenciador nativo. El
  **estudio** usa las regiones calibradas de esas maquetas y el mismo secuenciador.
  El guion, la voz, los parámetros artísticos, la edición, los entregables y los controles técnicos
  son los mismos. En ambos se empieza con carpetas nuevas. Las herramientas y los modelos ya
  están instalados. No se vació la caché del sistema operativo.
- La **biblioteca preparada** representa una producción posterior que aprovecha todos los modelos
  3D del ejemplo. El episodio, sus tomas, su línea de tiempo, los rótulos, la mezcla y los clips
  empiezan vacíos. Es un caso favorable. Una historia que necesite otra maqueta paga ese coste.
- En **caliente** se repite la orden en la misma carpeta. El motor relee archivos y recibos, comprueba
  las huellas y recupera la verificación previa de la misma entrega. `qa` permite forzar un control
  nuevo y `revisar` reproduce toda la película. Ambas órdenes siguen disponibles por separado.
- Las pruebas de extremo a extremo empiezan con una dirección ya escrita y terminan con el
  control técnico. Incluyen la previa, la exportación, los editables, el visor, la decodificación
  y la reapertura del proyecto. El visionado, la escucha y el criterio de una persona se contabilizan
  aparte. Ningún factor mide el tiempo de escribir, decidir el enfoque, corregir y aprobar una lección.

Los scripts anteriores estaban ligados a los relojes, materiales, marcas y directorios de NTP. No
hay un cronómetro del flujo completo anterior para este guion. El control aísla el cambio a regiones
en la cadena de producción nueva. Para la voz sí se ejecutaron las dos implementaciones con las
mismas frases. No se suman los ahorros de operaciones que pueden solaparse.

## Tiempo de una producción

En el piloto de **1 min 47 s** se ahorraron **22 min 19 s de máquina** al empezar con la caché vacía
del estudio. De media, se pasó de **41 min 31 s a 19 min 12 s**. Es una reducción del **53,8 %**, o
2,16×. En la primera pareja se ahorraron 23 min 57 s y en la segunda 20 min 41 s. El objetivo de 2× se
alcanzó en las dos parejas. Para un montaje parecido, reservar la mitad del tiempo del control da
una primera orientación. Hay que sumar las tareas editoriales y el tiempo del visionado completo.

Cuando las tres maquetas ya estaban disponibles, el promedio fue de **12 min 26 s**, un **70,0 %**
menos que el control y un 35,2 % menos que el motor optimizado en frío. La primera pasada tuvo una
espera de 57,6 s y un 21,2 % de carga externa media. La segunda tuvo 0,8 s y un 6,2 %. En ambos
ensayos de biblioteca, aun generando de nuevo las diez tomas y los tres clips, la huella SHA-256
del MP4 coincidió con la del máster revisado.

El ahorro procede sobre todo del render 3D. Las 129 poses pasaron de 1.812,8 a 487,1 s en promedio,
una relación de 3,72×. Su diferencia explica 1.325,7 s de los 1.338,8 s ahorrados. La configuración
con regiones mantuvo la resolución, el muestreo y la iluminación. Se calcularon enteras siete poses
que sirven de fondo. En las otras 122 se actualizaron las zonas validadas. Una maqueta todavía sin
calibrar se renderiza entera.

### Ejecuciones y alcance de la media

Se usaron directorios nuevos, en el orden `control3`, `rapido1`, `rapido2`, `control4`. La pareja de
biblioteca compartida se midió antes y después de esa serie. Cada primera producción tuvo dos
repeticiones inmediatas sin cambios. El informe compara las mismas diez tomas, 87,867 s de voz en
bruto, la misma cronología y mezcla, los mismos modelos y versiones de herramientas registradas.
Se usaron siete hilos para Cycles y cuatro para Norte, con un máximo de cuatro tomas por lote.

| Caso | Ejecuciones | Media | Intervalo | Ahorro medio | Reducción | Factor | Repetición media (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Control | 2 | 41 min 31 s | 39 min 26 s – 43 min 35 s | — | — | — | 6,33 |
| Regiones | 2 | 19 min 12 s | 18 min 45 s – 19 min 38 s | 22 min 19 s | 53,8 % | 2,16× | 6,97 |
| Biblioteca preparada | 2 | 12 min 26 s | 9 min 38 s – 15 min 15 s | 29 min 04 s | 70,0 % | 3,34× | 6,74 |

Cada media de primera producción resume dos tiempos, por lo que coincide con la mediana. En
caliente hay cuatro tiempos por configuración. Las cifras de esta tabla son medias aritméticas.
Los extremos son los observados en el mismo equipo y el mismo guion. No son un intervalo de
confianza para otras lecciones. El orden, las esperas y el uso de la CPU por otras aplicaciones
importan. Para preparar una nueva historia conviene estimar aparte los minutos de locución y las
poses nuevas. Las 12 escenas del episodio completo tienen otra combinación de personajes, planos y
pausas. Multiplicar los minutos de este piloto por la duración del guion entero no daría un plazo fiable.

| Ensayo | Reloj (s) | Cola (s) | Espera (s) | Neto (s) | Caliente 1 (s) | Caliente 2 (s) | Nuevos / aciertos |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| control3 | 2645,283 | 30,147 | 0,800 | 2615,136 | 6,659 | 6,233 | 380 / 0 |
| control4 | 2366,224 | 0,001 | 0,780 | 2366,222 | 6,328 | 6,108 | 380 / 0 |
| rapido1 | 1178,463 | 0,001 | 0,770 | 1178,461 | 7,580 | 6,313 | 502 / 0 |
| rapido2 | 1125,243 | 0,001 | 0,780 | 1125,242 | 7,623 | 6,347 | 502 / 0 |
| comun1 | 915,392 | 0,002 | 57,610 | 915,390 | 7,332 | 6,900 | 113 / 389 |
| comun2 | 577,587 | 0,001 | 0,780 | 577,586 | 6,433 | 6,292 | 113 / 389 |

El tiempo neto es el de lanzamiento a cierre menos la cola para el turno compartido. Incluye la
espera por memoria, también indicada aparte. La primera columna de tiempos incluye todo el reloj.
El recuento de nuevos y aciertos de caché corresponde a la primera ejecución. Se omitieron
reconstrucciones en las doce repeticiones. Hubo 260 aciertos por repetición del control y 382 en
las otras dos configuraciones. Se verificaron los recibos, las huellas de los archivos y el control
técnico ya realizado. Las referencias al MP4 no cambiaron en ninguna vuelta caliente.

La primera medición de referencia `control2` había durado 68 min 24 s, con otro estado de carga
y antes de los últimos cambios en el estudio. Se conserva en los [ensayos de componentes](resultados-estudio.md#control-previo-al-ajuste-de-la-caché-de-sonido).
Al compararla inicialmente con `comun1` se observaba un ahorro de 53 min. El cálculo repetido de
esta sección usa las versiones finales y distingue el trabajo con y sin maquetas ya preparadas.

### Desglose de los tiempos netos

| Mediana (s) | control3 / control4 | rapido1 / rapido2 | comun1 / comun2 |
| --- | ---: | ---: | ---: |
| Lanzamiento y preparación | 1,54 | 1,38 | 1,59 |
| `voz` | 240,80 | 226,96 | 337,91 |
| `alinear` | 57,90 | 57,87 | 68,81 |
| `tiempos` | 1,95 | 2,15 | 2,33 |
| `subtitulos` | 0,19 | 0,19 | 0,20 |
| `maquetas` | 3,84 | 2,48 | 0,35 |
| `montar` | 6,77 | 6,98 | 6,95 |
| `mezcla` | 23,95 | 23,53 | 16,15 |
| `previa` | 112,23 | 107,40 | 76,09 |
| `render` | 1996,99 | 681,57 | 192,20 |
| `exportar` | 1,23 | 1,16 | 1,26 |
| `editable` | 8,95 | 8,48 | 9,05 |
| `qa` | 32,96 | 30,30 | 32,19 |
| Total neto | 2490,68 | 1151,85 | 746,49 |
| Síntesis por minuto de voz | 164,43 | 154,98 | 230,74 |
| Poses originales de Cycles | 1812,76 | 487,07 | 0,00 |
| Montaje final de clips | 157,30 | 151,39 | 180,33 |
| Ejecución caliente | 6,28 | 6,96 | 6,67 |

Los nombres coinciden con las órdenes de producción. Las dos filas de poses y montaje desglosan
parte de `render` y ya están en el total. La síntesis se normaliza por minuto de voz bruta. El
lanzamiento incluye lo que se mide fuera de las fases, entre ello la lectura de fuentes y el cierre.
La composición final en el secuenciador incluye codificar H.264. `exportar` reúne las pistas.

| Maqueta | Poses | Cuadro entero (s) | Regiones (s) | Cuadro entero (s/pose) | Regiones (s/pose) | Factor |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Fachada | 32 | 448,99 | 75,22 | 14,03 | 2,35 | 5,97× |
| Ascensor | 69 | 989,22 | 309,81 | 14,34 | 4,49 | 3,19× |
| Palancas | 28 | 374,56 | 102,05 | 13,38 | 3,64 | 3,67× |

| Escena | Cuadros | Control (s) | Regiones (s) | Biblioteca (s) | Control (ms/cuadro) | Regiones (ms/cuadro) | Biblioteca (ms/cuadro) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| s01-hook | 264 | 10,59 | 10,50 | 16,37 | 40,10 | 39,78 | 62,02 |
| s04-mtbf | 1467 | 66,63 | 67,37 | 79,80 | 45,42 | 45,93 | 54,39 |
| s05-p2 | 1466 | 80,08 | 73,51 | 84,16 | 54,63 | 50,15 | 57,41 |

Los tiempos de Cycles proceden de cada recibo nuevo. Los milisegundos por fotograma son la mediana
de los dos montajes finales por configuración en 1.920 × 1.080. Las palancas intervienen en el final
de la segunda escena y vuelven para el cierre de la tercera. Su coste figura una sola vez.

### Recursos y voz

| Ensayo | CPU máx. (%) | Externa media (%) | Pico (MiB) | Individual (MiB) | Mín. libre (MiB) | Escrito (MiB) | Huella (MiB) | Variación máx. (MiB) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| control3 | 44,6 | 6,4 | 3138,2 | 3141,7 | 3428,0 | 1887,1 | 1316,3 | 1856,0 |
| control4 | 44,6 | 4,2 | 3137,6 | 3142,3 | 3734,0 | 1789,4 | 1316,3 | 1845,0 |
| rapido1 | 44,6 | 5,6 | 3138,8 | 3142,6 | 3767,0 | 1780,8 | 1315,7 | 1909,0 |
| rapido2 | 44,6 | 4,9 | 3142,9 | 3143,6 | 3998,0 | 1781,9 | 1315,7 | 1925,0 |
| comun1 | 37,5 | 21,2 | 3131,8 | 3135,6 | 2332,0 | 1643,6 | 1073,8 | 1430,0 |
| comun2 | 28,2 | 6,2 | 3133,1 | 3135,4 | 3568,0 | 1629,9 | 1073,8 | 1418,0 |

Los picos muestreados de CPU y RAM se refieren al árbol de cálculo. La memoria individual es
la máxima de un solo proceso registrada por el sistema. Las escrituras incluyen temporales. La
huella mide el directorio del ensayo y la variación mide la bajada de espacio libre del volumen,
incluido el efecto de programas externos. En los ensayos con biblioteca compartida ya existían los
recursos del estudio fuera del directorio medido. La biblioteca compartida, incluidos trabajos
anteriores, ocupaba 355,18 MiB de 3D, 82,54 MiB de música y 5,29 MiB de Norte al medir la segunda
serie de cambios. El equivalente generado en el ensayo aislado `rapido1` ocupó 157,09, 82,53 y
2,24 MiB respectivamente. Los modelos instalados se contabilizan aparte.

En el ciclo completo, el pico de RAM muestreado fue en promedio de **3.138 MiB en el control y
3.141 MiB con regiones**. No hubo reducción significativa. Norte determinó el máximo en los dos.
Por separado, al comparar con el sintetizador original, el pico individual medio sí bajó un 19,8 %
de 3.921 MiB a 3.143 MiB. La fase de voz de las dos pasadas con regiones tardó 226,96 s de media
frente a 440,05 s en los dos [ensayos anteriores](mediciones-blender.md#equipo-y-línea-base).
Equivale a 154,98 frente a 300,49 s por minuto de voz. Los cuatro juegos de diez WAV coincidieron
en sus huellas. Hubo distinta carga externa. Estas cifras miden la síntesis, sin atribuir esa
diferencia al cambio de render.

## Coste de las correcciones

Los cambios se aplicaron sobre la misma entrega, por separado, con vuelta al original después de
cada uno. Se midió en dos directorios y se invirtió el orden. Esta tabla incluye las
diez correcciones nuevas con sus controles. La recuperación de la versión anterior se midió aparte.

- La división de una línea de `s04-02` cambió el SRT, sus demás representaciones y los paquetes
  que las contienen. Se copiaron las pistas de vídeo y audio sin volver a codificarlas.
- El rótulo de `s01-hook` cambió el vídeo de esa escena y conservó la voz, los subtítulos y la música.
- La selección de compases y el nivel de fondo son dos pruebas distintas con la misma pieza autorizada.
  Se comprobó que solo cambiaban la pista musical, la mezcla y el AAC. No se generó ningún clip de imagen.
- Una nueva lectura con la semilla 728 en `s01-01` cambió la interpretación de la apertura. Se conservó
  la duración del montaje. Se regeneraron el código de voz, la toma, el reconocimiento y el ajuste
  temporal de esa única frase. Cambiaron la pista de voz, la mezcla, la imagen de apertura y los tiempos
  de subtítulo. La música se volvió a evaluar por su relación con la voz y se comprobó su contenido.

En todos los casos se inspeccionaron las tareas realizadas además del resultado material. Se verificaron
las tomas, los archivos WAV, las pistas elementales de vídeo y audio, el SRT y los clips conservados.
Tras cada cambio se recuperó la huella del máster de partida sin reconstrucciones. Se excluyen del
tiempo incremental tanto esa restauración como la inspección externa de las huellas del ensayo.
Las fases de comprobación del producto sí cuentan en el tiempo.

| Cambio | Incremental (s) | Mediana (s) |
| --- | ---: | ---: |
| Subtítulo | 56,26 / 48,70 | 52,48 |
| Rótulo | 85,54 / 67,66 | 76,60 |
| Compases | 63,02 / 58,87 | 60,95 |
| Nivel del fondo | 67,69 / 63,24 | 65,46 |
| Frase | 168,71 / 117,04 | 142,88 |

Las correcciones de texto y montaje tardaron entre 52 y 77 s de media según el cambio. Para sustituir
la lectura de la primera frase hicieron falta 2 min 23 s. La síntesis del segundo ensayo pudo reutilizar
20 proyecciones de texto. En ambas pruebas de voz se calcularon de nuevo los códigos y el WAV de una
sola toma. Las otras nueve conservaron la huella original. La vuelta al máster inicial tardó una mediana
de 7,58 s en las diez restauraciones.

La producción desde cero con biblioteca preparada tardó de media 746,49 s para el **diseño inicial**.
Corregir un subtítulo tardó 52,48 s y, de ellos, 39,17 s se dedicaron a comprobar el resultado.
El primer ensayo adicional para producir desde cero el **diseño ya corregido** registró 26.170 s y
solo 112 muestras de carga. Se interrumpió ese ensayo y se excluyó. Sin dos producciones nuevas por
cada diseño corregido no se acredita una aceleración de 10× para las correcciones. Para hacer la
[comparación exacta](resultados-estudio.md#ensayos-de-corrección) el medidor exige además las mismas
pistas y tomas. Las doce repeticiones sin cambios de la primera tabla sí son directamente comparables.

En las columnas dobles figura primero `comun1` y después `comun2`. La comprobación de cada versión
modificada incluye volver a abrir el proyecto y revisar los medios.

| Cambio | Nuevos + reutilizados | Control (s) | Recuperar inicial (s) | Pico de RAM (MiB) |
| --- | ---: | ---: | ---: | ---: |
| Subtítulo | 5 + 377 / 5 + 377 | 43,55 / 34,80 | 9,99 / 7,04 | 1172,90 / 1047,60 |
| Rótulo | 8 + 374 / 8 + 374 | 39,42 / 35,97 | 7,78 / 7,87 | 1843,20 / 1847,50 |
| Compases | 9 + 375 / 9 + 375 | 35,78 / 30,75 | 7,50 / 7,57 | 1232,10 / 1231,40 |
| Nivel del fondo | 8 + 374 / 8 + 374 | 38,44 / 37,22 | 7,49 / 8,05 | 1230,50 / 1232,20 |
| Frase | 38 + 384 / 18 + 404 | 42,13 / 28,52 | 7,59 / 7,41 | 2812,80 / 2808,60 |

Tiempos medianos de las principales fases de cada corrección, en segundos.

| Cambio | Voz | Alineación | Mezcla | Previa | Render | Exportación | Editable | Control |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Subtítulo | 0,21 | 0,23 | 0,32 | 0,63 | 1,09 | 0,92 | 6,23 | 39,17 |
| Rótulo | 0,21 | 0,24 | 0,34 | 7,40 | 16,28 | 1,27 | 9,31 | 37,70 |
| Compases | 0,22 | 0,23 | 15,43 | 0,81 | 0,99 | 0,84 | 5,46 | 33,27 |
| Nivel del fondo | 0,22 | 0,23 | 15,16 | 0,62 | 1,08 | 1,07 | 5,52 | 37,83 |
| Frase | 45,07 | 9,54 | 16,58 | 7,65 | 14,74 | 1,27 | 8,53 | 35,32 |

### Prueba de lotes de Norte

Como comprobación adicional se sintetizaron las diez mismas tomas en lotes de tres y seis. Se hizo
una producción nueva por tamaño de lote, con dos repeticiones en caliente por directorio. La carga
externa era distinta. Las veinte huellas coinciden con la referencia de cuatro hilos y lote de cuatro.
El lote de seis necesitó unos 252 MiB más que el de tres. Se conserva el máximo habitual de cuatro
por el compromiso entre memoria y tiempo observado en las producciones completas. Estas dos
observaciones adicionales no bastan para declarar un nuevo tamaño óptimo.

| Prueba | Hilos × lote | Voz (s) | Carga del actor (s) | s/min | Pico individual (MiB) | CPU externa (%) | Repeticiones netas (s) | WAV iguales |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| voz4x3b | 4 × 3 | 338,625 | 12,41 | 231,23 | 3065,9 | 15,3 | 2,163 / 1,629 | 10/10 |
| voz4x6a | 4 × 6 | 275,578 | 11,56 | 188,18 | 3317,7 | 11,8 | 2,146 / 1,839 | 10/10 |

## Memoria durante la composición final

Una producción se detuvo con 2.607 MiB libres. Había completado las ocho primeras fases y conservaba
las 129 poses. Para la salida final, la reserva de 2.160 MiB más 768 MiB de margen pedía 2.928 MiB.
Se midió el mismo montaje cuatro veces en procesos nuevos de Blender, con cinco hilos efectivos y
orden B–A–A–B. El tiempo incluye los tres clips y la codificación. Se cotejaron las entradas antes
y después y se decodificaron los 3.197 fotogramas de cada versión contra la misma referencia.

| Límite (MiB) | Hilos | Segundos | Pico (MiB) | CPU propia / externa (%) | Cuadros coincidentes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 256 | 5 | 139,563 | 1694,1 | 16,54 / 7,19 | 3197 |
| 640 | 5 | 127,563 | 2135,5 | 17,94 / 5,76 | 3197 |
| 640 | 5 | 164,093 | 2130,5 | 17,82 / 14,87 | 3197 |
| 256 | 5 | 228,797 | 1696,5 | 16,34 / 14,04 | 3197 |

Con el límite de 256 MiB el pico mediano del árbol de render bajó de 2133,0 a 1695,3 MiB
(20,5 %). La mediana de tiempo subió de 145,828 a 184,180 s (26,3 %). Los procesos
del escritorio variaron entre mediciones. Las dos parejas tardaron más con menos caché. Los doce
clips conservaron todos los píxeles decodificados. Se identificaron además las doce pistas H.264
con FFmpeg. Sus SHA-256 coincidieron con los de control. En los contenedores MP4 se contaron
entre cuatro y seis bytes distintos por archivo.

Por ello, en la salida nativa se mantiene el límite de 640 MiB salvo si hay menos de 3.200 MiB
disponibles. Con 256 MiB de caché se reservan 1.824 MiB, más de 120 MiB por encima del mayor pico de
esas pruebas, y se conservan los 768 MiB de margen. El mínimo para lanzar el proceso pasa a
2.592 MiB. Se limita cada sesión de montaje a tres escenas y se mide de nuevo antes de la siguiente.
Estas cifras describen la composición. El pico del ciclo completo se mide por separado.

## Precisión del tiempo restante

El historial mezclaba tiempos de programas distintos en una misma carpeta. A las 122 poses de 129,
`estado` mostraba 38 s para la operación y una estimación de más de 28 min para la fase a partir de
otro render. Ahora el historial se separa por orden y por configuración. Se usa el último trabajo
completo comparable, sin la espera de recursos. La estimación queda en blanco si faltan datos.

También se estudió el contador en vivo del propio Blender. Se reconstruyó la estimación al acabar
cada pose, desde la quinta hasta la penúltima, en el orden de cálculo. Para cada prefijo se usaron
solo el tiempo transcurrido y el plan de poses pendiente. El error es la diferencia absoluta, en
segundos redondeados, entre la previsión y lo que tardaron los pases restantes. Se excluyeron los
arranques de proceso, la composición posterior y la cola. Esta prueba mide la estimación del contador,
no predice el tiempo de todas las fases de un episodio.

Al principio todas las poses pesaban igual. Se ensayó la superficie de cada región. En una segunda
serie mejoró la media pero la mediana empeoró. Se estimó una recta con los segundos frente a la
fracción de superficie de cada pose. La ordenada en el origen correspondía al 3,53 % y al 4,93 % del
tiempo de un cuadro completo en las dos series. Se adoptó un peso de 0,04 + 0,96 × superficie.
Se conserva la velocidad observada en poses por segundo. El peso solo cambia el tiempo estimado.

| Serie | Previsiones | Error medio por pose uniforme (s) | Solo superficie (s) | Con coste fijo (s) | Mediana por pose uniforme / con coste fijo (s) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Calibración del piloto | 124 | 166,17 | 50,28 | 71,72 | 72 / 38 |
| Pases de producción | 124 | 86,88 | 62,72 | 35,61 | 44,5 / 37 |
| Red | 33 | 41,42 | 11,21 | 16,30 | 18 / 10 |
| rapido1 | 124 | 63,34 | 37,17 | 21,58 | 35,5 / 16,5 |
| rapido2 | 124 | 72,01 | 28,41 | 24,65 | 26,5 / 16,0 |

Se fijó el 4 % antes de los dos últimos ensayos. En esas dos series inéditas la media de errores
absolutos pasó de 67,68 a 23,12 s frente al recuento uniforme. La estimación no añade esperas futuras
por memoria. Los cambios de carga de otras aplicaciones pueden modificar lo que queda de la tarea.

Tras la interrupción de la prueba de subtítulos se añadió la detección de intervalos de más de
30 segundos entre muestras. La prueba con reloj simulado verifica que se mantienen los segundos
transcurridos, se oculta la estimación de la fase afectada y el último historial sano sigue disponible.
El informe también rechaza un registro antiguo de más de un minuto con menos de una muestra por
cada tres segundos de media. Las seis producciones de la comparación reúnen entre 552 y 2.523
muestras por ejecución, con más de nueve mediciones por cada diez segundos de proceso.

## Qué se conservó en la imagen y el sonido

Se revisó el máster del piloto con huella que empieza por `33fe87f28337`. Se comparó con la edición
publicada de NTP para valorar la dirección artística y con el control de este mismo guion para medir
el efecto de las regiones. Una métrica de píxeles entre dos lecciones distintas carecería de sentido.

| Función del plano | NTP (s) | Piloto (s) | Resultado a 800 y 480 px |
| --- | ---: | ---: | --- |
| Apertura | 2 | 2 | La sede, el terminal y el servidor ocupan la mitad derecha. La pregunta inicial entra en dos líneas. |
| Acción | 108,4 | 14,267 | El ascensor ilustra servicio, avería y recuperación. Las puertas se cierran antes de que suba la cabina. |
| Operación | 130,53 | 40,033 | Se leen el numerador y el denominador de la disponibilidad y se distinguen los dos intervalos junto al ascensor. |
| Cifras | 151,833 | 47,833 | Se explica el paso de días a horas. La fracción y la equivalencia caben con los subtítulos. |
| Examen | 167,93 | 59,7 | Se ven a la vez el problema, las dos propuestas y las cuatro opciones. La cuenta empieza después de escuchar el enunciado. |
| Cierre | 285,9 | 97,8 | La palanca de la recuperación corresponde al repuesto que se nombra en la conclusión. |

El piloto tiene 3.197 fotogramas a 30 fps constantes, con capítulos en 0, 264 y 1.731.
Los cinco segundos de respuesta van del cuadro 2.215 al 2.364, ambos incluidos. La opción C aparece
resuelta en el 2.365 y el distractor A se explica desde el 2.695. La prueba interactiva retiene
la solución hasta que se responde o se elige continuar. Se comprobaron los atajos de teclado.
El visor cargó sin red, mostró los 26 subtítulos completos y terminó sin descartes de presentación.
La reproducción duró 106,889 s y la orden de revisión detallada 125,904 s, aparte de 315,701 s en cola.
La revisión de cada bloque a dos anchos generó 52 capturas privadas accesibles desde la ficha. Para este máster se comprobaron
además 229 instantes a 480 px, cada medio segundo, en los fotogramas de mayor duda y en los límites
de los cambios. Se revisó el audio completo decodificado a PCM estéreo a 48 kHz y se contrastaron cinco
pasajes entre voz, mezcla y AAC. El navegador automático reproduce en silencio. Quedan pendientes el
visionado y la escucha de una persona en sus dispositivos y su decisión editorial.

Se comprobaron los 106 rótulos del plan. En el análisis a 480 px hubo tres cambios de pose con poca
señal. En el cuadro 418, a resolución completa, se detectaron 851 píxeles activos y el 99,65 %
se movía en el sentido esperado. Los cuadros 424 y 1.678 separan los dos movimientos del ascensor
y los dos de las palancas. Se comprobó la pausa de las guías y el movimiento que la sigue.
Se reabrió el editable con sus 371 imágenes y sus cuatro pistas de audio. Solo estaba activa la
mezcla. Se compararon 27 renders con el vídeo terminado, incluidos los dos lados de los cortes y
de la resolución. La mayor diferencia media absoluta por muestra fue 0,447 en escala de 0 a 255.

### Mismo guion con y sin recorte de los pases

Las 129 poses coincidieron en número y geometría. La PSNR mínima de las composiciones respecto
al cálculo completo de `control2` fue de 48,362 dB. En el peor caso el 0,0003 % de los píxeles
superó la diferencia de 32 niveles. Se verificaron también los clips ya montados en los dos MP4.

| Escena | Fotogramas | SSIM medio | SSIM mínimo | Peor fotograma | PSNR mínima (dB) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Apertura | 264 | 0,999784 | 0,999530 | 36 | 57,45 |
| Ascensor | 1.467 | 0,999799 | 0,999221 | 629 | 54,47 |
| Pregunta | 1.466 | 0,999894 | 0,999475 | 2.933 | 57,10 |

El SSIM global fue 0,999841 y la PSNR global 62,263 dB. Hay diferencias pequeñas en la imagen.
El audio y el texto del MP4, la línea de tiempo, los capítulos, la transcripción, el SRT y el VTT
coincidieron. El programa AAC estéreo a 48 kHz dio 254,263 kb/s, −16,0 LUFS y −4,7 dBTP. Las
ventanas a 1, 9, 58 y 99 s dieron un desfase de cero muestras con la mezcla y una correlación de
al menos 0,999950. Ningún subtítulo excedió dos líneas, 42 caracteres por línea ni 16,98 caracteres/s.

### Repeticiones con el motor definitivo

Se cotejaron los 3.197 cuadros de cada pareja. Las cuatro comparaciones conservaron las pistas
de voz y subtítulos, los capítulos, la cronología, la transcripción, el SRT, el VTT y la mezcla.
Se descomprimieron y alinearon las dos pistas de imagen para comparar cada fotograma en FFmpeg.

| Pareja | SSIM global | SSIM mínimo | PSNR global (dB) | PSNR mínima (dB) |
| --- | ---: | ---: | ---: | ---: |
| `control3` con `rapido1` | 0,999841 | 0,999221 | 62,24 | 54,47 |
| `control4` con `rapido2` | 0,999841 | 0,999221 | 62,25 | 54,47 |
| `rapido1` con el máster revisado | 0,999984 | 0,999636 | 72,64 | 58,64 |
| `rapido1` con `rapido2` | 0,999983 | 0,999572 | 72,26 | 57,96 |

Las dos últimas comparaciones dieron 2.933 cuadros idénticos en el ascensor y la pregunta.
Las diferencias de las pasadas frías se concentran en la fachada. En las vueltas calientes se
exigió la huella exacta del archivo completo. La similitud estructural entre variantes sirve para
localizar qué revisar. La calidad narrativa y perceptiva se valora aparte.

## Alcance entre pistas e intervenciones

Se recorrieron los 110 manifiestos de la copia de referencia con `validar` en modo piloto y en modo
episodio. La validación lee las fuentes incluso cuando la producción está bloqueada. Las 220 lecturas
produjeron un plan. En el piloto, de los quince avisos de longitud del texto completo,
tres correspondían a las tomas elegidas. Se comprobó la lectura de esas tres frases en la mezcla.

| Pista | Guiones | Estado `scripted` | Ejemplo de composición | Escenas del ejemplo |
| --- | ---: | ---: | --- | ---: |
| Redes y ENS | 33 | 22 | `nueves-arcedo` | 12 |
| GCTI | 26 | 2 | `examen-indice` | 11 |
| Security+ | 51 | 0 | `capas-halden` | 12 |

En las 35 escenas de estos tres ejemplos se ensayó la composición con fuentes reales y tiempos
artificiales. Para GCTI también se generó una intervención secundaria de Microsoft Pablo de 4,679 s,
independiente de la locución de Norte. Tras el efecto se comprobó su transcripción y la presentación en
dos subtítulos. El episodio de Security+ ya estaba integrado y se preservó. Solo se produjo un máster,
el piloto de tres escenas de Redes y ENS. No se infiere que los 110 guiones estén listos para producir.

El [recuento de intervenciones](mediciones-blender.md#qué-se-puede-automatizar) baja de doce grupos
de órdenes a dos, `producir` y `revisar`, un 83,3 % en el recorrido descrito. El programa registra los
aciertos, el progreso, las esperas y los archivos verificados. El esfuerzo de documentarse, diseñar,
dirigir y revisar cada pieza sigue dependiendo de su contenido. No se cronometró el trabajo de una
persona ni se atribuye ese porcentaje al tiempo humano.

Se hizo una pausa solicitada durante la producción de las maquetas. El corte dejó siete poses completas
con sus recibos. Tras reanudar, las siete conservaron su SHA-256 y su fecha. Esa intervención y la
[prueba de cesión automática por memoria](mediciones-blender.md#ensayos-con-otras-aplicaciones-activas)
se miden por separado de las ejecuciones continuas.

La producción aislada de la pregunta con `render --scene s05-p2` reutilizó 58 resultados. Generó
un solo clip de 3.816.926 bytes. En este intento el render duró 75,19 s y el proceso de cálculo completo
85,38 s, con un pico de 2.146,4 MiB. Se verificó la huella del máster del ensayo antes y después.

Se probó el selector `siguiente` con el inventario completo. Propuso `campus-arcedo` para Redes y
ENS y `examen-indice` para GCTI. Ambos superaron `validar`. En Security+ indicó que no quedaban
guiones nuevos. Desde el 2026-12-29 el orden es el de las lecciones; el alfabético solo desempata.

## Límites y prioridades

- **Tiempo.** Los factores pertenecen a un piloto y un equipo. Conviene registrar el siguiente episodio
  entero con maquetas nuevas y anotar aparte las horas de guion, diseño y revisión. Una escena inédita
  necesita comprobar sus regiones antes de aplicar la optimización.
- **Recursos.** El techo de RAM sigue dependiendo de Norte. Las pruebas de pesos alternativos se
  descartaron por coste o cambios en la voz. Este equipo no permitió validar Cycles en GPU. Las
  bibliotecas y los ensayos ocupan disco. Los ficheros de producción, modelos y voces son privados.
- **Calidad.** La imagen del piloto se contrastó con la referencia y el control. La decisión editorial
  requiere una persona. Las alarmas de reconocimiento de voz y movimiento indican en qué pasajes
  detenerse. La futura mejora de la verificación incremental debe conservar la decodificación completa
  y la comprobación del paquete que efectivamente se entregue.
- **Publicación.** Se verificaron los seis archivos de la entrega de NTP contra el registro original.
  El piloto de «Alta disponibilidad» se mantiene local, sin alta en el inventario ni subida a YouTube.
