# Resultados del estudio de Alertópolis

El [informe de partida](mediciones-blender.md) reconstruye el proceso de «NTP y la hora» y separa el
coste de crear el estudio del de producir un episodio. Estas mediciones usan «Alta disponibilidad»
(`nueves-arcedo`), con 10 tomas en 3 escenas, 87,867 s de voz sin procesar y 106,567 s de programa.
El piloto tiene apertura, explicación y pregunta resuelta. No representa las doce escenas del guion.
El [balance del piloto](balance-piloto.md) reúne los tiempos por ejecución, los cambios y la revisión del máster.

## Cómo repetir la medición

Prepara el equipo con la [guía del estudio](estudio-local.md). Solo se puede producir con un guion
pendiente. Si el del ejemplo ya tiene una entrega, selecciona otro y usa su propio diseño. Asigna nombres
nuevos a los ensayos. La opción `--calientes 2` mide dos repeticiones tras la primera ejecución en
cada directorio. La carga de otras aplicaciones puede dominar una prueba individual.

```sh
npm run video:bench -- --video <slug> --ensayo control-a --sin-recorte --vse --threads 7 --batch 4 --calientes 2
npm run video:bench -- --video <slug> --ensayo prueba-a --threads 7 --batch 4 --calientes 2
npm run video:bench -- --video <slug> --ensayo prueba-b --threads 7 --batch 4 --calientes 2
npm run video:bench -- --video <slug> --ensayo control-b --sin-recorte --vse --threads 7 --batch 4 --calientes 2
npm run video:bench -- --video <slug> --ensayo comun-a --biblioteca --threads 7 --batch 4 --calientes 2
npm run video:bench -- --video <slug> --ensayo comun-b --biblioteca --threads 7 --batch 4 --calientes 2
npm run --silent video:bench -- --video <slug> --informe control-a,prueba-a,prueba-b,control-b,comun-a,comun-b
```

Para la pareja `comun-a` y `comun-b` primero hay que tener la biblioteca preparada por una producción
local previa. `--biblioteca` comparte recursos entre episodios, pero las tomas y el montaje de cada
ensayo empiezan vacíos. Se indican los tiempos netos de la orden, incluido el arranque y las esperas
de recursos y descontada la cola del candado común. En caliente se comprueban las huellas y se conserva la referencia al control técnico íntegro.
`qa` fuerza una nueva decodificación y reapertura aunque la entrega no haya cambiado.

### Ensayos de corrección

1. Conserva el diseño original y crea copias privadas. En cada una cambia solo un elemento. Prueba
   otra división de una línea de subtítulo, un rótulo, el nivel o selección de compases de la música
   y una lectura alternativa de una toma. Usa `takes.<id>.seed` para pedir otra interpretación sin
   modificar el texto. Mantén los tiempos de las escenas independientes.
2. Usa un ensayo de `producir` completo que conserve su máster y sus resultados en caliente. La
   opción `--cambio` solo actúa en ese ensayo. Repite `--episodio` si se midió el guion completo.
   El motor lee los parámetros de la medición original y exige recuperarla sin reconstrucciones.
3. Indica el tipo y, si procede, el identificador de escena o de toma. Las rutas pueden ser absolutas.
   El orden de las pruebas se puede invertir en el segundo ensayo.

```sh
npm run video:bench -- --video <slug> --ensayo comun-a --cambio subtitulos=texto.json
npm run video:bench -- --video <slug> --ensayo comun-a --cambio rotulo:s01-hook=rotulo.json
npm run video:bench -- --video <slug> --ensayo comun-a --cambio musica=compases.json --cambio musica=nivel.json
npm run video:bench -- --video <slug> --ensayo comun-a --cambio voz:s01-01=lectura.json
```

La orden vuelve a generar la entrega modificada y a continuación exige recuperar el máster original
de la caché. Los registros `cambio-<ejecución>.json` contienen los tiempos de ida y vuelta, tareas
ejecutadas, pistas elementales de vídeo y audio identificadas por SHA-256, tomas, cortes, pistas WAV
y huella del SRT. Se cotejan las pistas reales del MP4 con FFmpeg. Leer estas huellas fuera del motor
queda fuera del tiempo de producción. Si ya se hizo el mismo cambio en esa carpeta, la segunda prueba
puede ser un acierto de caché. Comprueba las tareas creadas y usa otro ensayo para repetir en frío.
Una pausa o un fallo de la orden de producción detiene la prueba para que pueda revisarse su estado.

Para comparar con una producción desde cero del mismo resultado, produce también los diseños
**ya corregidos** en carpetas nuevas. Conserva el mismo alcance, acceso a biblioteca, hilos, lote y
modo de imagen. Por ejemplo, para la corrección del subtítulo en los dos ensayos anteriores se pueden usar estas órdenes.

```sh
npm run video:bench -- --video <slug> --ensayo texto-a --design texto.json --biblioteca --threads 7 --batch 4 --calientes 2
npm run video:bench -- --video <slug> --ensayo texto-b --design texto.json --biblioteca --threads 7 --batch 4 --calientes 2
npm run --silent video:bench -- --video <slug> --informe comun-a,comun-b --recalculos texto-a,texto-b
```

El medidor coteja los archivos después de la última vuelta caliente y guarda el resultado en
`snapshot`. Para comparar, se añaden los ensayos de cada diseño adicional a `--recalculos`, separados
por comas. Se exige que coincidan las huellas del diseño, guion, herramientas registradas, tomas,
maquetas, tiempos, pistas de vídeo y audio, SRT y cuatro pistas WAV del programa. La comparación
lee los registros sin arrancar Blender. El factor se calcula con las medianas de los tiempos netos
solo si hay al menos dos ensayos independientes de cada clase y se conserva la misma configuración.
Para cada diseño y ensayo, solo cuenta el primer cambio que requirió trabajo nuevo. El tiempo
que lleva volver al original aparece aparte.

## Voz y transcripción

Se compararon las diez frases dos a dos en orden oculto por frase y a igual sonoridad, con ganancia
constante, sin compresión ni recorte de las pausas. Los niveles comunes fueron de −19,036 a −18 LUFS.
El perfil de tres hilos, lote cuatro, produjo diez WAV distintos y 90,393 s. Tardó 538,93 s, con un
pico muestreado de 3.076,3 MiB. En la repetición con cuatro hilos y lote cuatro se volvieron a obtener
las diez huellas de referencia. Los niveles de escucha se igualaron después de esta comprobación.

En las dos interpretaciones se reconocen la lectura de MTBF y MTTR, ciento cincuenta días, dos mil
horas y los dos porcentajes. En la toma de las siglas cambia el énfasis tras «avería». En la resolución
hay una inspiración más marcada antes de «un noventa» en el perfil de cuatro hilos. Se suavizó esa
inspiración en la mezcla del piloto. La variante de tres hilos no justificó rehacer la dirección de voz
y las marcas de entrada. Esta escucha del material digital no sustituye la aprobación humana.

Se probó [Whisper en CTranslate2](https://opennmt.net/CTranslate2/python/ctranslate2.models.Whisper.html)
con una sesión, el mismo modelo local y límites independientes de hilos. La prueba siguiente mide el
reconocimiento de las diez tomas. La fase completa de la producción incluye además el análisis de voz.

| Hilos y orden | Reconocimiento (s) | Recuperación (s) | Pico (MiB) | Pico de CPU de la tarea (% del equipo) |
| --- | ---: | ---: | ---: | ---: |
| 2 · primera | 141,031 | 0,406 | 574,0 | 12,9 |
| 4 · primera | 135,844 | 0,250 | 583,6 | 25,6 |
| 4 · segunda | 137,906 | 0,266 | 624,3 | 25,3 |
| 2 · segunda | 196,890 | 3,172 | 763,3 | 12,8 |

Las cuatro series dieron el mismo texto y todas las marcas idénticas. La última terminó con un 96,4 %
de CPU ocupada por otros procesos. No cabe atribuir toda la diferencia a los hilos. En nueve series
de tres tomas con uno, dos, tres y cuatro hilos se repitió también el resultado de ese subconjunto.
Entre ambos grupos sí cambian algunas marcas. Junto a la respiración de «de media, y tarda», el
reconocedor asignó a «y» el principio de la pausa en un caso y el final en el otro. La diferencia de
0,48 s representa 15 fotogramas en la cronología conformada. No equivale al desfase de un subtítulo
completo. Se contrastan las marcas usadas por los rótulos y los límites reales del texto.

Se eligió un límite de cuatro hilos para el reconocimiento en este equipo. Si el usuario o el equipo
admiten menos, el límite disminuye. Al reanudar, el reconocedor conserva el perfil y la huella de
las bibliotecas que condicionan el cálculo. La estimación deja de mostrar un final ficticio si se
agota el tiempo histórico antes de disponer de una velocidad para la siguiente operación.

Para marcar un comienzo dudoso, el estudio contrasta el tiempo reconocido con el WAV antes de la
mezcla. Solo considera un grupo limitado de palabras cortas encajadas entre otras dos. Exige una
única pausa interior clara de al menos 180 ms y la recuperación de la energía vocal en la banda baja.
Guarda las dos marcas en `diccion.json`, sin recortar ni estirar el audio. En la serie de diez tomas,
se corrigieron siete inicios. El de «y tarda» quedó en 5,67 s. Las otras palabras, la división y los
tiempos de los 26 subtítulos se conservaron. El inicio de la conjunción cae en el interior de un
subtítulo. Estos ajustes son ayudas a la revisión. El operador debe cotejar cada aviso con la voz.

En otra sesión se repitió la misma pregunta seis veces, tres al comienzo y tres después de dos
frases distintas. Las seis lecturas coincidieron en la señal de entrada, las características acústicas,
la representación del codificador, el texto y las marcas. El desfase de 15 fotogramas respecto a la
otra lectura de la conjunción quedó en uno. El ensayo no permite atribuir la variación inicial al
número de hilos o al orden de las tomas.

Se repitieron a cuatro hilos las tres frases más sensibles en procesos nuevos. En el primero se
abrió y liberó antes el codificador de hablante de ONNX. En el segundo se ejecutó directamente el
reconocedor. A pesar de que cambió el tratamiento de números diminutos en coma flotante, coincidieron
los hashes de cada señal, las entradas y salidas del codificador de Whisper, el texto y las marcas.
Estas dos lecturas no justifican fijar el orden de arranque de los modelos.

### Recuperación de audio comprobada con tomas reales

Se copiaron los diez códigos acústicos y sus diez WAV a otro ensayo. En esta copia se prepararon
un código con una versión incompatible, un WAV con un byte cambiado sin variar su tamaño, otro con
un recibo sin terminar y otro truncado a la mitad. Se conservaron los originales en el control.

| Daño | Qué se ejecutó | Qué se conservó |
| --- | --- | --- |
| Versión de `s01-01` | Norte predijo solo esta toma, en 43,859 s tras la carga de 12,766 s. | El código reconstruido coincidió y el WAV seguía siendo válido. |
| Datos de `s04-03` | Decodificación desde el código verificado. | Las otras predicciones. |
| Recibo de `s04-04` | Nueva decodificación y recibo completo. | El código acústico intacto. |
| WAV de `s05-03` | Nueva decodificación del archivo cortado. | El código acústico intacto. |

Al terminar, coincidieron por SHA-256 los diez WAV y los diez códigos. Se conservaron las huellas
y las fechas de escritura de los 16 pares intactos de archivo y recibo. La ejecución de Python
tardó 117,77 s, con un pico de 2.815 MiB. Hubo cuatro reparaciones y 40 resultados auxiliares nuevos
porque la biblioteca de esa prueba empezó vacía. La segunda ejecución tardó 0,58 s, con 23,3 MiB
de pico, 20 aciertos y cero reconstrucciones.

## Memoria y carga de Norte

Además de la proyección selectiva del vocabulario, se ensayó la carga de pesos de los dos
predictores con [datos externos de ONNX](https://onnx.ai/onnx/repo-docs/ExternalData.html).
Se trabajó en una carpeta de prueba separada y se comprobaron las huellas antes de cada carga.
Se conservaron los originales y la cuantización de Norte. Las
[opciones de sesión de ONNX Runtime](https://github.com/microsoft/onnxruntime/blob/main/include/onnxruntime/core/session/onnxruntime_session_options_config_keys.h)
permiten guardar pesos preprocesados para el hardware local y también omitir el preprocesamiento.
Se probó cada ajuste en este equipo.

En el primer ensayo se desactivaron el preprocesamiento y el área de memoria reutilizable de CPU.
Los dos grafos se abrieron en poco tiempo y ocupaban 463,8 MiB en memoria al terminar la carga.
Pero predecir la primera frase llevó 668 s y la orden completa, 701,30 s. El pico individual fue
2.274,5 MiB. Cambiaron los códigos de voz y el WAV, que pasó de 6,966 a 7,468 s.
En la escucha A/B a −18 LUFS, la variante A separa «Arcedo» de «tiene». En la B se enlazan y se
marca más la pausa después del segundo «siempre». Se mantuvo la B. No se extendió ese ensayo
al resto de frases.

Para conservar las optimizaciones se probaron después los pesos ya preprocesados. La
preparación de esos dos grafos locales llevó 20,98 y 16,67 s, además de verificar los archivos
y de la conversión previa de 13,66 s. Se añadieron 4.343 MiB de datos de pesos a los 2.227 MiB
de la conversión intermedia. Ese coste de instalación queda fuera de esta tabla.

| Primera toma, cuatro hilos | Tiempo total (s) | Predicción (s) | Pico individual (MiB) | Memoria privada al acabar el lote (MiB) | WAV |
| --- | ---: | ---: | ---: | ---: | --- |
| Configuración habitual | 63,64 | 25,73 | 3.054,4 | 2.758,6 | Idéntico |
| Pesos preparados, con optimización del grafo al abrir | 81,55 | 40,61 | 2.539,7 | 187,1 | Idéntico |
| Pesos preparados, sin volver a optimizar el grafo | 83,58 | 40,17 | 2.538,4 | 186,7 | Idéntico |
| Configuración habitual | 64,95 | 26,55 | 3.054,2 | 2.758,3 | Idéntico |

Cada ejecución usó una carpeta de tomas nueva. El tiempo total incluye lectura, verificaciones,
carga, predicción y decodificación. La memoria privada excluye las páginas respaldadas por archivos.
El pico de memoria residente individual incluye esas páginas cuando se usan. El gran descenso en
memoria privada se tradujo en aproximadamente un 17 % de reducción del pico. Cada variante de
pesos preparados se ensayó una vez sobre la misma frase. A cambio de esta reducción se observó un
mayor tiempo en ambas y se precisan varios GiB y artefactos específicos del equipo. No se adoptó
como ruta de producción. Las medidas sobre diez tomas figuran por separado.

## Calibración de la biblioteca

En una primera composición de la red, el monitor y el encaminador ocultaban la señal cuando pasaba
por detrás. La nueva trayectoria comparte 38 puntos entre el cable luminoso y el objeto animado.
Se comprobó la luz en los 38 fotogramas de la acción y se revisaron las entradas, el paso frente
al equipo y el final. Se guardó la huella de cada maqueta con sus dependencias. Así, modificar el
servidor invalida sus usos y cambiar la ruta de red conserva una maqueta independiente como el ascensor.

| Red a 1.120 × 1.024 | Cuadros completos | Con regiones |
| --- | ---: | ---: |
| Cuadros enteros / regiones | 38 / 0 | 2 / 36 |
| Intervalos con fondo compartido | 0 | 18 |
| Superficie calculada | 100 % | 14,02 % |
| Suma de tiempos de render (s) | 1.249,91 | 174,61 |
| Píxeles claros de la señal en cada posición | 648–795 | 647–796 |

Los centros de la señal, estimados a partir de los píxeles ámbar del destello, difieren como máximo
un píxel entre versiones. La PSNR mínima de las composiciones es 52,58 dB. En el peor fotograma, el
0,0001 % de los píxeles se aparta en más de 32 niveles. Se examinaron los mapas de error amplificado
de las posiciones 6, 26 y 38. Se conservan las leves diferencias de filtrado en reflejos y brillos.

El cociente 7,16× de esta maqueta procede del tiempo de cada pase en los recibos de Cycles,
incluidos los dos fondos compartidos. Cada tiempo se cuenta una vez por ruta. Fueron pasadas sucesivas
con distinta carga, sin contabilizar el arranque, la composición ni la calibración. Esta prueba de
biblioteca no forma parte del piloto y no mide la velocidad del episodio.

### Hilos y lotes de Cycles

Se repitieron un cuadro completo del ascensor (65) y tres posiciones consecutivas con la misma
región (66–68). En cada sesión se abrió el archivo real, se comprobó el presupuesto fijo de hilos en
Blender y se renderizaron las tres posiciones primero por separado o primero como animación. Se
alternaron ambos órdenes. Se usaron ocho muestras, muestreo adaptativo desde cuatro, umbral 0,055,
reducción de ruido de calidad alta con albedo y normales y datos persistentes de Cycles.

| Orden | Hilos efectivos | Completo (s) | Tres llamadas (s) | Una llamada de animación (s) | Pico (MiB) | CPU máxima (%) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 4 | 44,70 | 19,75 | 66,42 | 1.253,6 | 25,7 |
| 2 | 8 | 31,71 | 12,51 | 11,70 | 1.220,4 | 50,4 |
| 3 | 6 | 30,58 | 14,06 | 14,36 | 1.229,8 | 38,0 |
| 4 | 6 | 60,81 | 14,55 | 13,03 | 1.138,9 | 38,1 |
| 5 | 8 | 23,10 | 12,38 | 11,29 | 1.262,9 | 50,6 |
| 6 | 4 | 39,12 | 23,23 | 23,97 | 1.221,9 | 25,3 |

Coincidieron los píxeles RGBA de las 18 parejas, los seis cuadros completos con la referencia y
las mismas poses entre sesiones. Durante la primera animación se llegó a observar 98,9 % de CPU
externa y 1,1 % de la tarea. Los valores extremos se conservan en la tabla. El límite automático
sigue en ocho hilos, condicionado por carga, memoria y número de núcleos. Para la serie de episodios
se pidió un techo común de siete. Una llamada de animación dio un ahorro modesto en los dos ensayos
a ocho hilos. Se conservó la confirmación individual de cada pose dentro de un mismo Blender. Permite
variar la región de cada cuadro y ceder el equipo al terminar cualquier pose.

### Perfiles definitivos

Se adaptó la identidad de cada maqueta para que incluya únicamente las piezas que usa. Se probó
de nuevo la calibración en el control completo con esa identidad. Hubo 55 ventanas, con siete poses
enteras de fondo y 122 regiones. Se eligió el perfil después del cotejo de las 129 composiciones.

| Maqueta | Poses | Regiones | Referencia (s) | Pases del perfil (s) | Peor PSNR (dB) | Máximo de píxeles con desvío mayor de 32 (%) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Fachada | 32 | 30 | 842,096 | 110,17 | 53,676 | 0 |
| Ascensor | 69 | 66 | 1.761,619 | 592,71 | 48,362 | 0,0003 |
| Palancas | 28 | 26 | 495,040 | 178,68 | 50,819 | 0,0001 |

En total, los tiempos de los recibos de Cycles suman 3.098,755 y 881,562 s (3,52×). Ambos
incluyen los mismos 183,435 s originales de los siete fondos. Tras disponer del control, el cálculo
adicional de las regiones, el arranque y la composición llevaron 732,797 s. Son pases con distintas
cargas de CPU. Se separan de los resultados del ciclo completo.

En los mapas de error ampliado de las poses 10 de la fachada, 53 del ascensor y 23 de las palancas
se apreciaron variaciones en los reflejos y el filtrado. Se repitió `comparar --todas` usando los
perfiles integrados. Coincidieron con las propuestas verificadas todas las medidas de las 129 poses
del piloto y las 38 de la maqueta de red. Ninguna superó los umbrales de revisión. Cualquier versión
o conjunto de parámetros sin calibrar vuelve al cuadro entero.

### Recuperación del turno

Se probaron cinco procesos que solicitaban simultáneamente un turno abandonado. Un primer intento
se detuvo por un error `EPERM` al abrir en Windows el archivo que se estaba liberando. El motor
serializa ahora la recuperación del titular y espera como máximo 635 ms repartidos en siete
reintentos ante un conflicto de acceso transitorio. Se comprobaron aparte la denegación persistente,
el cierre del lanzador con un hijo en marcha y el cierre durante la propia recuperación.

En dos series de 40 rondas, una en el volumen de trabajo y otra en el directorio temporal de Windows,
se registraron 400 entradas exclusivas, sin solapamiento. En la mitad de rondas se había simulado
además una recuperación anterior interrumpida. Se verificó la identidad del propietario al final
de cada turno y la retirada de los candados de esa ronda.

## Control previo al ajuste de la caché de sonido

La primera pasada continua de control duró 4.103,803 s sin cola, desde el lanzamiento hasta el
cierre. Las diez tomas fueron idénticas a las de los dos ensayos del sintetizador anterior. Se midieron
324,50 s de voz (221,59 s por minuto), 92,02 de reconocimiento y dicción, 3,89 de conformación,
0,20 de texto, 11,06 de maquetas, 13,24 de planos, 39,80 de mezcla, 200,83 de previa, 3.360,81 de
render, 1,94 de exportación, 11,44 de edición y archivo y 38,20 de comprobación. El resto corresponde
al lanzamiento, la preparación y el cierre. La entrega ocupó 3.197 fotogramas. El árbol de cálculo
llegó al 45,2 % de la CPU del equipo y a 3.102,8 MiB en memoria.

Solo en poses finales, 3.098,755 s entre 129 imágenes suponen 24,02 s por pose. Proceden del tiempo
medido en cada render. La generación de las 32 imágenes de la fachada sumó 842,096 s, la de las 69
del ascensor 1.761,619 s y la de las 28 de las palancas 495,040 s. Al comprobar la configuración,
los cinco grupos de pases de Cycles usaron siete hilos.

Las dos repeticiones tardaron 21,849 y 8,463 s. Conservaron las pistas, los tres clips y el SHA-256
del MP4. En ambas hubo 260 aciertos, sin reconstrucciones, frente a los 380 resultados nuevos en frío.
El recuento en caliente es menor porque se evitan las consultas a las representaciones internas del
modelo y al análisis musical si las tomas y la partitura ya son válidas. Aun así, la fase de mezcla
ocupó 9,81 y 1,58 s. Se investigaron las importaciones de procesado de sonido y se mantuvo el control
de versiones tanto del código como de las bibliotecas de audio.

### Mezcla con las seis salidas válidas

Se conservaron los archivos de código del mezclador antes del cambio. Se generaron por separado las
pistas y la partitura de cada implementación. Los tiempos de primera mezcla de 49,845 y 43,690 s son
orientativos, con presupuestos distintos de siete y cinco hilos. Después se hicieron ocho lecturas
en procesos nuevos, en orden A–B–B–A–A–B–B–A. Cada tiempo va del inicio de la importación del módulo
al retorno de la mezcla. Incluye la verificación de los seis resultados y la instalación del programa.
En las diez ejecuciones se comprobaron contra el control los SHA-256 de voz, música, efectos, mezcla y
AAC. Coincidieron todos.

| Versión | Segundos de cada lectura en caliente | Mediana (s) | Mediana de picos del proceso (MiB) |
| --- | --- | ---: | ---: |
| A · carga de los procesadores al entrar | 2,091 / 2,270 / 2,165 / 1,600 | 2,128 | 99,75 |
| B · carga solo si se necesitan | 0,398 / 0,289 / 0,315 / 0,337 | 0,326 | 27,85 |

La recuperación fue 6,53× más rápida y el pico individual mediano bajó un 72,1 % en esta operación
aislada. Las bibliotecas de procesamiento de señal no llegaron a cargarse en las cuatro lecturas de B.
Si se repara una pista, la mezcla posterior depende de los bytes recuperados. La prueba de regresión
comprueba que recuperar exactamente la voz anterior conserva la mezcla y el AAC.

### Montaje de las tres escenas

Se conservaron las mismas capas, poses, fotogramas, fuentes, letras, transiciones y animaciones
de la primera entrega privada. Se comprobaron los archivos de entrada antes y después del render.
Se compararon los 3.197 fotogramas decodificados con los de referencia. Se midió el render de los
clips, incluida su compresión, sin contar las pruebas de similitud ni el arranque del medidor.

En una primera serie, el montaje por estados calculó 51, 251 y 183 imágenes distintas, 485 en total.
Los 2.712 fotogramas restantes mantienen esas imágenes mientras sigue avanzando la barra de progreso.
Con siete hilos y en orden compacto, nativo, nativo, compacto se midieron 195,516, 260,968, 166,563
y 250,672 s. Las medias de CPU externa fueron 6,43 %, 10,20 %, 4,84 % y 22,45 %, respectivamente.

En la barra del primer montaje compacto apareció un error de cobertura de un píxel. Se midieron
quince instantes y se compararon los bordes en los PNG del editable. La corrección respeta las cinco
filas opacas del secuenciador y la última al 25 % de opacidad en el máster. En la previa son dos
opacas y una al 25 %. La conversión de color se aplica antes de prolongar las imágenes. El avance se
compone después, con un paso por fotograma. La PSNR mínima de los 3.197 fotogramas pasó de 39,06
a 50,33 dB y el SSIM mínimo de 0,998213 a 0,998849. En la primera comprobación corregida hubo cinco
hilos efectivos. Su duración, 215,532 s, queda fuera de las parejas a siete hilos.

La repetición con el avance corregido y siete hilos efectivos dio estos resultados. Se incluyen
los tiempos de codificación en los de escena. El tiempo total abarca también el arranque de Blender.

| Modo y orden | Apertura (s) | Ascensor (s) | Pregunta (s) | Total (s) | Pico (MiB) | Escritura (MiB) | CPU media propia / externa (%) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 · Nativo | 11,138 | 69,839 | 108,922 | 192,578 | 2.131,8 | 10,90 | 20,21 / 5,23 |
| 2 · Compacto | 22,719 | 86,406 | 70,437 | 179,906 | 1.968,4 | 245,76 | 12,51 / 7,13 |
| 3 · Compacto | 27,671 | 82,485 | 72,406 | 182,953 | 1.957,7 | 245,13 | 12,26 / 7,82 |
| 4 · Nativo | 19,511 | 102,263 | 128,636 | 253,156 | 2.129,9 | 10,96 | 20,02 / 10,11 |

Coincidieron los 3.197 fotogramas de las dos pasadas nativas con el control. Los clips compactos
fueron idénticos entre sí por SHA-256. Respecto al control, su SSIM mínimo fue 0,998848 y su PSNR
mínima 50,33 dB. La mediana de tiempo de los tres clips se redujo un 18,6 % de 222,867 a 181,430 s
(1,23×). El pico mediano de RAM bajó un 7,9 %. Las escrituras medianas subieron de 10,93 a 245,45 MiB,
22,46 veces más. La apertura se hizo más lenta en ambas parejas. La pregunta, con pausas largas,
tardó menos en ambas. La carga externa cambió y solo hay dos parejas.

El ajuste normal conserva la salida de Blender. Para una escena larga con pocos cambios o un
proceso iterativo que reutilice muchos estados, se puede ensayar `--compacto`. Hay que tener espacio
suficiente, comprobar la barra, los fundidos y el color y comparar los cuadros de acción. Los ensayos
del ciclo completo con `--vse` permiten estudiar la diferencia debida a las regiones sin sumar el
ahorro parcial del montaje.
