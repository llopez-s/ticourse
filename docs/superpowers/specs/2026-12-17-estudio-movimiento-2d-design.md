# Movimiento 2D en el estudio Blender: un motor que dé más por defecto

Fecha: 2026-12-17. Estado: diseño pendiente de aprobación.

## Por qué

Lidia pidió animaciones «más curradas y creativas» en los vídeos que produce el estudio local (Blender + Norte).
Al comparar `campus-arcedo` (op2m1, primer episodio entero del estudio, 8:58) con la referencia «NTP y la hora»
(`hora-arcedo`, 5:18) se vio lo siguiente:

| Medida (`freezedetect`, 10 fps, 480 px, umbral 0,002, tramos ≥ 3 s) | NTP | campus |
| --- | ---: | ---: |
| Tiempo en tramos sin cambio | 136 s de 318 (43 %) | 505 s de 538 (94 %) |
| Tramo quieto más largo | 14,3 s | 23,2 s |

Las causas son estas:

- **Siempre la misma composición.** La maqueta aparece en `Board.model` con x = 1395, y = 488 y escala 0,77, y el texto
  ocupa la columna izquierda.
- **Las acciones 3D apenas se ven.** Campus tenía muchas acciones dirigidas (`jam`, `vlan`, `storm`, `border`…), pero
  duran unos 12-30 fotogramas, son sobre todo piezas que se encienden y se apagan, y a 480 px no se aprecian. Después
  la escena se congela.
- **Las preguntas no tienen imagen.** `Board.quiz` no pone ninguna maqueta.
- **El secuenciador solo sabe dos animaciones.** `vse.animate` hace aparecer las tiras con un fundido (`fade`) y alarga
  barras (`grow`), siempre con interpolación lineal. Nada se desplaza ni se acerca. La carta que viaja por el diagrama
  de NTP se hizo con scripts propios de ese episodio, fuera del estudio.

Lidia eligió que el **motor dé más por defecto, al coste de render de hoy**. Lo descartado fue dirigir más cada episodio
o pagar más movimiento 3D en Cycles.

## La restricción que manda: el coste

- Una pose de Cycles cuesta unos 23 s en el portátil de producción. La reducción de ruido es el 80 % de ese tiempo, y
  más hilos o procesos no ayudan.
- El secuenciador cuesta unos 61 ms por fotograma.
- Por tanto, todo lo nuevo vive en el **montaje 2D** (`layout.py` → `vse.py`) o se calcula al construir la maqueta
  (sin renderizar).
- Lo único que cuesta poses nuevas son las imágenes de los objetos viajeros: una pose fija por objeto, que se
  reutiliza en todo el episodio.

## Objetivos

1. **Quietud medible y acotada.** Ningún tramo de más de 10 s sin cambios en la imagen, salvo los que se declaren
   expresamente. Menos del 50 % del vídeo en tramos quietos de 3 s o más (NTP da 43 %).
2. **Que el motor mueva por sí solo** las escenas que el diseño del episodio no dirige, sin que haya que escribir más
   JSON por escena.
3. **Vocabulario nuevo para dirigir cuando haga falta**: objetos que viajan, rótulos anclados a piezas 3D, diagramas
   que se construyen, composiciones distintas y transiciones entre ellas.
4. **Las respuestas de las preguntas tienen imagen** y la pregunta nunca da pistas (§8 explica por qué no durante la
   pregunta).

## Fuera de alcance

- Volver a renderizar episodios grabados, aprobados o publicados. Campus solo se vuelve a producir si Lidia lo pide;
  aquí sirve de banco de pruebas privado.
- Mover la cámara 3D o alargar acciones en Cycles. Un cambio de motor de render (EEVEE) es una prueba aparte (ver
  «Después»).
- Arte generado con Magnific, cambios en la voz Norte, en la mezcla o en el formato de entrega.

## Lo que no puede pasar (anti-objetivos)

- **Movimiento que distrae.** Nada de vaivén continuo, rebotes ni rotaciones decorativas. Cada movimiento sigue a la
  voz (entra en una palabra o una marca) o es el acercamiento lento de un plano largo.
- **Pistas durante la cuenta atrás.** Entre el inicio de una pregunta y `answerAt` no se mueve ni cambia nada salvo el
  contador y la barra de tiempo.
- **Perder legibilidad.** Se mantienen 32 px como mínimo (48 px para datos clave), contraste ≥ 4,5 y la banda
  872-1046 libre para subtítulos, también **en cada fotograma de un movimiento**, no solo al final.
- **Invalidar la caché 3D.** Cambiar el montaje no debe volver a renderizar poses ya hechas. Las anclas cambian el
  recibo de la maqueta: ver «Anclas».
- **Romper los controles.** `motion.py` comprueba que la maqueta cambia donde toca una pose. Si la tira de la maqueta
  se desplaza o se escala, el control debe leer la transformación de ese fotograma, no la fija.

## Enfoques considerados

| Enfoque | Qué cuesta | Decisión |
| --- | --- | --- |
| **A. Vocabulario 2D y movimiento por defecto en el montaje** | Código del estudio. El render apenas cambia: una pose por objeto viajero. | **Elegido por Lidia.** Ataca directamente la quietud. |
| B. Más dirección por episodio con el motor actual (escala, cambios de pose) | Horas de diseño por episodio. No hay viajeros ni diagramas. | Descartado como solución. Su regla de quietud pasa al control automático de A. |
| C. Más movimiento 3D (cámara, acciones largas, objetos con carácter) | Unos 23 s por fotograma: 10 s de cámara son unas 300 poses (2 h). | Descartado ahora. Solo como prueba de EEVEE. |

## Diseño

### 1. Transformaciones animadas en el secuenciador

`Board.put` acepta una lista opcional de claves `keys = [(frame, x, y, scale, alpha), …]` en fotogramas locales de la
escena. `vse.animate` las inserta en `transform.offset_x/offset_y/scale_x/scale_y` y `blend_alpha`. Se usa curva Bézier
con suavizado de entrada y salida (*ease in-out*), no lineal. El suavizado vive en un único sitio. `regular(scene)`
hoy fuerza la interpolación lineal; debe respetar la de estas claves.

Primitivas de alto nivel construidas sobre `keys`:

- **`slide`**: entrada desde un desplazamiento corto (24-40 px) con fundido, 8-12 fotogramas. Sustituye al fundido
  solo en titulares, filas de pasos y detalles.
- **`exit`**: salida con fundido de 6-8 fotogramas antes del final de la tira, en vez de un corte seco. Se aplica cuando
  el siguiente paso cambia el titular.
- **`move`**: de una posición y escala a otra entre dos fotogramas, con suavizado. Sirve para las transiciones (§4) y
  los viajeros (§3).
- **`push`**: acercamiento lento de la maqueta durante una espera (§5).

### 2. Anclas: de un punto 3D a un punto de la pantalla

- Cada maqueta puede declarar, junto a sus acciones, un diccionario de **anclas**: nombre → posición 3D, por ejemplo
  `"DIST1"`, `"CPD"`, `"planta-2"` o `"espina-1"`.
- Las anclas se declaran como un literal `ANCHORS` en el módulo de la maqueta. El estudio las proyecta **en Python, sin
  Blender**, con la misma fórmula de la cámara ortográfica de `props.camera`, la `CAMERA` de la maqueta y sus `options`,
  y obtiene coordenadas en píxeles de la imagen de la maqueta (1120 × 1024). Una prueba manual compara el resultado con
  `world_to_camera_view` en Blender (≤ 1 px).
  - *Decisión del plan:* así no se tocan `cycles.py` ni `models.py`. Esos dos archivos entran en la clave de caché de
    todas las maquetas, y cambiarlos obligaría a volver a renderizar todas las poses.
- `library.json` registra los nombres de las anclas de cada maqueta, igual que las acciones. El estudio exige que
  coincidan con el literal.
- Las anclas son de la **pose de reposo**. Una pieza que se mueve en una acción no se ancla.
- `Board` convierte un ancla a coordenadas de pantalla con la posición y escala de la tira de la maqueta en ese
  fotograma (incluido un `push` en curso).

Usos:

- **`pin`**: un rótulo corto unido al ancla por una línea fina dibujada en 2D. Entra con `slide` en su palabra.
  El rótulo se coloca fuera de la maqueta, en el lado con sitio; si no cabe sin pisar otro rótulo ni salirse del
  escenario, el validador falla.
- **`ring`**: un anillo que se expande una sola vez sobre el ancla, en 12-15 fotogramas, para señalar dónde ocurre algo.
  Solo color de acento, nunca durante la cuenta atrás.

Añadir el literal `ANCHORS` cambia el archivo de la maqueta y, con él, su clave de caché. Para `campus` y `leafspine`
se acepta una única reconstrucción: no tienen calibración que perder en `regions.json`. Debe quedar anotada en el
informe.

### 3. Viajeros

Un **viajero** es un objeto pequeño que recorre un camino mientras la voz lo cuenta: un paquete, una carta, una trama
o una petición.

- **Imagen del viajero:**
  - Un icono 2D de `graphics.py` (un rectángulo redondeado con su etiqueta, un sobre o un punto con estela). No cuesta
    render.
  - O una **pose fija** de una pieza de la biblioteca (`props.py`/`maquetas`) renderizada una vez en RGBA. Cuesta una
    pose por objeto y se reutiliza.
- **Camino:** una lista de puntos. Cada punto es un ancla de la maqueta, un nodo de diagrama (§6) o una coordenada de
  escenario. Puede ir por línea recta o curva suave.
- **Tiempo:** sale en una palabra y llega en otra (`from`/`to`, resueltas como hoy con `sync`/`time_of`). Puede llevar
  paradas en palabras intermedias. Al llegar puede disparar un `ring` en el destino.
- La velocidad sigue la curva de suavizado. Nunca recorre más de 1.400 px en menos de 15 fotogramas.

### 4. Composiciones y transiciones

Hay un campo `layout` por paso (`beat`), con estos valores:

| `layout` | Maqueta | Texto | Para qué |
| --- | --- | --- | --- |
| `lateral` (hoy, por defecto) | Derecha, escala 0,77 | Columna izquierda | Explicar con la maqueta al lado |
| `protagonista` | Centro, escala máxima sin ampliar la imagen (§7) | Titular corto arriba a la izquierda y detalle bajo la maqueta, por encima de 870 | Ver la acción 3D en grande |
| `doble` | Dos maquetas (o dos poses de la misma) a izquierda y derecha, con un rótulo debajo de cada una | Titular arriba | Antes y después, o dos opciones |
| `diagrama` | Ninguna, o pequeña en una esquina | El diagrama ocupa el escenario (§6) | Recorridos, intercambios, jerarquías |

*Decisiones del diseño sobre `protagonista`:*

- **Espacio.** La maqueta, en su parte opaca, ocupa como máximo de 250 a 770 en vertical. El titular (≥ 48 px) va en la
  franja 190-250, sustituyendo a la etiqueta superior (`eyebrow`). El detalle, de una línea de ≥ 40 px, va en
  780-850.
- **Encaje.** Si no cabe, baja la escala de la maqueta, nunca el texto.
- **Estilos.** Solo `normal`, `warning` y `closing` admiten `protagonista`. Los demás (`steps`, `formula`, `levers`,
  `comparison`, `conversion`) siguen en `lateral`, y el validador lo exige.

*Decisión del diseño sobre `pin`:* «fuera de la maqueta» quiere decir fuera de su **parte opaca** en la pose de ese
momento (máscara alfa), no fuera del rectángulo de la imagen. El rótulo puede ocupar el margen transparente. No puede
pisar la maqueta, otros rótulos, la columna de texto ni la banda de subtítulos. En `lateral` apenas queda sitio, así que
los `pin` son sobre todo para `protagonista`.

**Transición:** cuando dos pasos seguidos usan la misma maqueta y cambian de `layout`, la tira de la maqueta no se corta.
Se desplaza y se escala con `move` en 12-15 fotogramas mientras el texto anterior sale (`exit`) y entra el nuevo
(`slide`). Si cambia la maqueta, se mantiene el fundido cruzado de hoy.

### 5. Movimiento por defecto (sin dirección)

El motor aplica esto a toda escena, salvo que el paso lo desactive con `still: true`:

1. **Acercamiento en esperas.** Si la maqueta va a mostrar la misma pose durante más de 4 s, la tira se acerca despacio,
   ×1,08 por cada 10 s de espera, durante toda la espera. Se recentra ligeramente hacia el ancla `foco` si la maqueta la
   define. El acercamiento nunca supera el límite de resolución (§7); al llegar al límite, se queda quieto ahí.
   - **Una sola tira continua.** Mientras los pasos seguidos usen la misma maqueta y la misma composición, la maqueta es
     una única tira, de modo que el paso siguiente continúa desde la escala a la que llegó el acercamiento: no hay
     saltos.
   - **Vuelta a la escala base.** La escala vuelve a la base, en 12-15 fotogramas y con suavizado, cuando cambia la
     composición o cuando la siguiente acción 3D necesita verse entera.
   - **Control de movimiento.** `motion.py` y `frames.py` leen la posición y la escala de esa tira en cada fotograma.
   - *Decisión del diseño:* ×1,08 en vez de ×1,06, para que el cambio se aprecie a 480 px.
   - Medido el 2026-12-17 sobre un fotograma de campus: con `freezedetect` (480 px, umbral 0,002), un acercamiento de
     ×1,04 en 10 s ya cuenta como movimiento, y la imagen fija como quieta. ×1,08 deja margen.
2. **Entradas y salidas suaves** (`slide`/`exit`) en todos los rótulos de `explain`.
3. **Acción visible.** Si el paso tiene `motion` y la maqueta declara un ancla con el mismo nombre que la acción, se
   añade un `ring` en ese ancla al empezar la acción. Si no la declara, no se añade nada: el motor no adivina.
4. **Rellenar la quietud.** El control de quietud (§8) señala los tramos de más de 10 s. Si un tramo largo cae en una
   espera de la maqueta, el acercamiento del punto 1 ya cuenta como cambio. Si cae sobre texto puro, el control falla
   y pide dirección: el motor no inventa contenido.

### 6. Diagramas

Hay un estilo nuevo, `style: "diagram"`, con `layout: "diagrama"`:

- **Nodos:** hasta 5. Cada uno lleva una etiqueta de ≥ 40 px, un icono o pose fija opcional y un color con significado
  (cian, sistema; ámbar, aviso; coral, fallo).
- **Disposiciones predefinidas:**
  - `linea`: de izquierda a derecha.
  - `extremos`: dos nodos con flechas de ida y vuelta, como cliente y servidor en NTP.
  - `pila`: niveles de arriba abajo.
  - `estrella`: un centro y hasta 4 alrededor.
- **Aristas:** flechas dibujadas en 2D con etiqueta opcional, cada una entrando en su palabra. Se dibujan creciendo
  desde el origen; se reutiliza `grow`, generalizado a cualquier dirección.
- Admite viajeros (§3) entre nodos y marcas de tiempo o valor junto a una arista (como T1-T4).
- Cada elemento entra en una palabra del guion. Lo que ya ha entrado sigue visible hasta el final del paso, para poder
  comparar.

### 7. Límite de resolución de la maqueta

Las poses se renderizan a 1120 × 1024. Una tira a escala 1,0 muestra la imagen a su resolución nativa. Por encima de 1,0
se ampliarían píxeles, así que **la escala máxima de una tira de maqueta, incluido el acercamiento, es 1,0**. Con la
escala 0,77 de hoy queda margen hasta ×1,3. `protagonista` usa la mayor escala con la que la parte opaca de la maqueta
(recortada por alfa) cabe en el escenario (190-850 en vertical). El validador lo comprueba. No se sube la resolución de
render en este diseño.

### 8. Imagen en la respuesta de cada pregunta

**Medición (2026-12-17).** Se probaron las 218 preguntas de los guiones (`video/*/narration.json`) con la fuente del
estudio.

- **Durante la pregunta, con una columna izquierda de 960 px** (opciones de 850 px y maqueta a la derecha, como en NTP):
  - solo caben **18 (8 %)**;
  - 166 no caben en alto y 117 tienen un escenario de más de 3 líneas.
- **Tras la respuesta**, con la opción correcta y su explicación en esa misma columna: caben **213 (98 %)**.

*Decisión del diseño*, por esos datos:

- **Durante la pregunta**, desde `from` hasta `answerAt`, se mantiene la composición de hoy, a todo el ancho y **sin
  imagen**. Así tampoco hay riesgo de pista.
- **Al responder**, la respuesta y su explicación pasan a una columna izquierda de 960 px. La maqueta de la escena entra
  a la derecha (x ≈ 1150-1780) con `slide`, en la pose de ese momento.
  - Si la explicación no cabe (en alto, a ≥ 44 px en el texto y ≥ 56 px en la respuesta), se usa la composición de hoy,
    sin maqueta.
  - La trampa sigue en su panel a todo el ancho, debajo.
- **Comprobación.** El validador comprueba que la parte opaca de la maqueta no pisa ningún texto. Hoy `validate` solo
  compara texto con texto, así que hay que ampliarlo.
- El fondo sigue siendo el `neutral` de hoy.
- Tras la respuesta, el paso puede dirigir `reveal: {motion, pins, rings}` para mostrar la consecuencia en la maqueta.
  Por ejemplo, en campus, la planta que se queda aislada (`single`).
- El validador amplía la regla actual: ninguna tira con `keys`, `ring`, `pin` ni cambio de pose puede estar activa entre
  `from` y `answerAt`, salvo `count` y `timer`.

### 9. Control de quietud

Se aplica en dos sitios:

- **En el montaje (`validate`).** Se calcula, a partir del guion de tiras, la lista de instantes en que algo cambia:
  - el inicio o el final de una tira;
  - cualquier fotograma dentro de unas claves, un `grow` o un `fade`;
  - un cambio de pose de la maqueta;
  - un cambio de contador.

  Si dos cambios seguidos están a más de 300 fotogramas (10 s), falla. A partir de 240 (8 s) da un aviso. Quedan exentos:
  - un paso con `still: true`, que debe llevar el motivo (`stillWhy`);
  - **automáticamente, cada pregunta entre `from` y `answerAt`**: la lectura del enunciado y la cuenta atrás son una
    quietud buscada (en campus, de 11,6 a 18,2 s antes de que empiece el contador).

  Esos tramos exentos se cuentan aparte en el informe y no entran en el objetivo del 50 %. Después de `answerAt`, la
  explicación sigue las reglas normales, y el acercamiento por defecto puede actuar sobre la maqueta de la respuesta
  sin necesidad de un `reveal`.
- **En la revisión del máster (`revisar`).** Se mide `freezedetect` como en la tabla del principio. El porcentaje y el
  tramo más largo van al informe y a la ficha de revisión (`ficha-calidad.md`), junto a los valores de NTP y campus.
  Es solo un aviso: la decisión sigue siendo humana.

### 10. Sonido ligado a los eventos de movimiento

El motor coloca solo un efecto suave en los eventos nuevos:

| Evento | Sonido |
| --- | --- |
| Llegada de un viajero | Toque corto |
| Anillo sobre un ancla | Destello agudo y breve |
| Cambio de composición | Barrido suave |

- **Sonidos.** Solo los de la biblioteca con licencia verificada (`video/engine/sfx`). Qué sonido va en cada evento lo
  decide quien lo construya, y se anota en el diseño del episodio.
- **Límites.**
  - Como máximo un efecto automático cada 4 s y 6 por minuto.
  - Nunca entre `from` y `answerAt` de una pregunta.
  - Nunca encima de un efecto ya dirigido en `narration.json` (se le da preferencia al dirigido).
- **Volumen.** Los efectos van por la misma pista y la misma ganancia (`fxGain`) que hoy. La mezcla y los controles de
  sonoridad no cambian.
- **Opciones.** `"autoSfx": false` en el diseño del episodio los desactiva todos; `sfx: false` en un paso, los de ese
  paso.
- **Prueba.** Comprobar a igual volumen voz sola, programa y AAC en los tres tipos de evento, como pide «Mezcla y
  entrega».

### 11. Revisión visual automática

`revisar` (y `revisar --previa`, para verlo ya en el piloto) añade al informe y al visor de revisión:

- **Hoja de contacto.** Un fotograma cada 15 s a 480 px de ancho, con el tiempo y el capítulo encima de cada uno.
- **Línea de tiempo de quietud.** Una banda con todo el vídeo que marca:
  - en ámbar, los tramos quietos de 3 s o más;
  - en gris, los exentos (preguntas y `still`);
  - en coral, los que pasan de 10 s.

  Al pulsar un tramo, el visor salta a ese instante.
- **Comparación con la referencia.** El porcentaje quieto, el tramo más largo y el número de composiciones distintas
  usadas, junto a los de NTP (43 %, 14,3 s) y campus (94 %, 23,2 s).
- **Ficha.** La ficha de revisión (`ficha-calidad.md`) recoge estas tres cifras. Si el tramo más largo pasa de 10 s
  fuera de lo exento, la ficha queda «pendiente» hasta que alguien lo justifique o lo corrija.
- **Medida.** Se toma sobre el MP4 decodificado con `freezedetect` (10 fps, 480 px, umbral 0,002), contando también un
  tramo quieto que llegue al final del archivo: `freezedetect` lo marca con `freeze_start` sin `freeze_duration`.

### 12. Compatibilidad con episodios anteriores

- Todo lo nuevo, incluidos los controles de quietud y de preguntas, se activa con `"version": 2` en el diseño del
  episodio (`episodes/<slug>.json`). Un diseño `version: 1` (campus, nueves-arcedo) debe producir **el mismo
  `montaje.json`** que hoy y pasar los controles de hoy. Una prueba lo fija comparando con un montaje guardado.
- Que cambie `vse.py` puede obligar a volver a montar en el secuenciador los episodios antiguos (unos 61 ms por
  fotograma). Se acepta, siempre que el resultado no cambie.
- Así se respeta la regla de no tocar episodios grabados, aprobados o publicados.

## Pruebas y verificación

- **Pruebas unitarias:**
  - interpolación y suavizado de `keys`;
  - proyección de anclas (una maqueta mínima con un ancla en el origen cae en el centro esperado);
  - conversión de ancla a pantalla con `push`;
  - validador de quietud, de preguntas sin movimiento y de legibilidad en todos los fotogramas de un `move`;
  - `motion.py` con una tira escalada.

  Se amplían `test_visual.py` y `test_motion.py`, y se añade `test_anchors.py`.
- **Banco de pruebas:**
  - un piloto privado de `campus-arcedo` con un diseño alternativo pasado con `--design` (nunca el compartido),
    que use `protagonista`, `doble`, un diagrama con viajero, `pins` sobre `DIST1/DIST2` y una pregunta con imagen y
    `reveal`;
  - el mismo piloto sin dirección nueva, para medir solo el movimiento por defecto;
  - se comparan los dos con la medida de quietud y con NTP.
- **Lectura:** fotogramas a 800 y 480 px con subtítulos en el inicio, el centro y el final de cada `move`, cada diagrama
  y cada pregunta antes y después de la respuesta.
- **Coste:** el informe de producción anota las poses nuevas (solo viajeros) y el tiempo del secuenciador antes y
  después. Se espera el mismo número de poses de Cycles más las de los viajeros.

## Documentación que cambia

- `estudio-local.md` §3: el vocabulario nuevo (`layout`, `keys`/`move`, `pin`, `ring`, viajeros, `diagram`, `still`,
  `reveal`) con un ejemplo corto.
- `produccion-blender.md` «Montaje en Blender»: la regla de quietud y la de preguntas.
- `ficha-calidad.md`: una fila para la medida de quietud.
- La plantilla de maqueta: cómo declarar anclas.

## Lo que queda en manos de quien lo construya

- Los nombres internos, la estructura del código y cómo generalizar `grow`.
- Las curvas exactas de suavizado y las duraciones dentro de los márgenes dados.
- Qué maquetas existentes reciben anclas primero. Como mínimo `campus` (DIST1, DIST2, CPD y las tres plantas) y
  `leafspine` (hojas y espinas), para el banco de pruebas.
- Qué iconos 2D de viajero se dibujan primero (al menos el paquete y el sobre).

## Resultado del banco de pruebas (2026-12-17)

El banco no se hizo sobre `campus-arcedo`: su carpeta tiene una subida privada y el estudio la protege
(«Producción protegida»). Se hizo sobre **`nueves-arcedo`** con `--ensayo`, que escribe aparte y no toca el episodio
(`out/estudio/ensayos/…`). El diseño del banco vive fuera de Git (`out/estudio/diseno-v2.json`) y cambia la maqueta de
la apertura de `portal` a `sede`, porque las maquetas de nueves no tienen anclas. Lleva:

- `protagonista` en la apertura, con un rótulo anclado y un anillo sobre la sede;
- `lateral` → `protagonista` → `doble` con el ascensor («Fuera de servicio» a la derecha);
- un diagrama `extremos` del MTTR («Avería» → «En servicio») con un paquete viajando de nodo a nodo;
- la pregunta de las dos propuestas, con el cálculo que entra por partes.

| | Imagen quieta | Tramo quieto más largo | Composiciones |
|---|---|---|---|
| **Banco con el motor nuevo** (1:47) | **34,3 %** | **6,2 s** | 4 |
| NTP (`hora-arcedo`) | 43 % | 14,3 s | — |
| Campus (`campus-arcedo`) | 94 % | 23,2 s | — |

La pregunta (19,8 % del vídeo) se cuenta aparte. Ningún tramo pasa de 10 s y la ficha no queda pendiente. La revisión
detallada (`revisar --detalle`) no encontró problemas: 26 de 26 subtítulos, como mucho dos líneas a 480 px.

El banco destapó cuatro fallos que las pruebas unitarias no veían, todos corregidos en la tanda posterior a PR #283:

- un fotograma casi negro al revelar la respuesta (la respuesta entraba desde transparente);
- el control previo de Node rechazaba `style: "diagram"`;
- el control técnico tomaba el movimiento de composición por un corte ajeno al montaje;
- un paso de pregunta con `after` quedaba quieto más de 10 s (ahora el cálculo entra por partes).

**Coste:** el render del máster tardó 2010 s la primera vez, con el diseño mínimo. El banco completo tardó 1060 s,
reutilizando parte de ese render. La primera ejecución de `montar` en un episodio v2 añade las vistas previas de
Cycles de cada clip que se usa.

**Sin comprobar todavía:** el suavizado LINEAR del secuenciador y el crecimiento de flechas giradas solo se han visto en
estos fotogramas, no medidos fotograma a fotograma; y el diseño mínimo sin dirección nueva (solo movimiento por
defecto) no se midió aparte con el banco completo.

## Resultado: desviaciones aceptadas

- **Sin control de quietud en `revisar --previa` (§11).** El vídeo previo no sirve para medir la quietud:
  `edit.materialize` ajusta cada pose de la maqueta al inicio, la mitad o el final de su clip, así que en la previa
  una maqueta en movimiento aparece congelada y la banda marcaría tramos quietos que el máster no tiene. Además, esa
  revisión es solo de Node (`revisar-blender.mjs` lee `previa.mp4`) y no ejecuta `frames.review` ni
  `stillness.report`. La banda, la hoja de contacto, las cifras frente a NTP y campus y la fila de la ficha salen solo
  en el `revisar` del máster. El control de `validate` al montar (escena quieta más de 10 s) sigue cubriendo el piloto.

## Después (fuera de este diseño)

- **EEVEE.** Primera prueba (2026-12-17) con la maqueta de campus en el portátil de producción, en segundos por pose
  una vez en marcha:

  | Motor | Segundos por pose | Cómo se ve |
  | --- | ---: | --- |
  | Cycles con los ajustes actuales | 8,0 | La referencia |
  | EEVEE 64 muestras | 3,1 | Casi igual: algo más plano, menos brillo y sombras más duras |
  | EEVEE 32 | 1,9 | Grano fino |
  | EEVEE 16 | 1,4 | Grano visible |

  - EEVEE solo funciona con `--gpu-backend opengl`; con Vulkan, Blender se cuelga.
  - Cada proceso compila los sombreadores una vez, unos 40 s.
  - Prueba en movimiento (2026-12-17, EEVEE 64 frente a Cycles, fondo del vídeo):

    | Plano | EEVEE, segundos por fotograma | Cycles, segundos por fotograma |
    | --- | ---: | ---: |
    | Acción de campus, 42 fotogramas, cámara fija | 2,9 | 9,3 |
    | Giro de cámara de 18° con acercamiento del 15 %, 60 fotogramas | 4,4 | 16,5 |

    - En las zonas quietas, EEVEE no parpadea entre fotogramas (diferencia media 0,000). Cycles tiene un ruido mínimo
      (0,001-0,008 sobre 255).
    - Con la cámara en movimiento, el ruido temporal de los dos motores es el mismo.
    - Diez segundos de cámara costarían unos 22 minutos con EEVEE y unos 80 con Cycles.
  - Falta por decidir si EEVEE se integra en el estudio para mover la cámara. Necesita su propio diseño: caché de poses
    por fotograma, el proceso aparte con OpenGL y la revisión de la luz frente a Cycles.
- Maquetas con más carácter, como los objetos de NTP: la torre del reloj o el sello.
