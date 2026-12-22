# Montaje y gestos: más variedad de animación en el estudio

Fecha: 2026-12-22 · Rama: `video-montaje-gestos` · Estado: **pendiente del visto bueno de Lidia**

## Qué se busca

Lidia pidió: «Mejora el motor de creación de videos para hacer animaciones más sofisticadas y variadas». Antes, tras
`categoria-arcedo` y `datos-arcedo`, ya había pedido más maquetas, más movimiento, más detalle y animaciones más
elaboradas en cada vídeo.

Hoy los vídeos se parecen entre sí por cuatro motivos comprobados en el código:

1. Un cambio de maqueta es siempre un fundido de 6 fotogramas (`placement["fade"]` en `layout.scene_score`).
2. Los rótulos entran todos igual (`Board.slide`, 32 px en vertical) y las filas de `steps` y `times` salen a la vez.
3. No hay animación para cifras, comparaciones de valores ni plazos, salvo la barra de `comparison` y la fracción.
4. Cada maqueta programa sus gestos desde cero. `props.py` solo ofrece `move`, `spin` y `zoom` entre claves.

## Objetivos

1. Que quien dirige un episodio tenga más formas de pasar de una maqueta a otra, señalar una parte, construir un dato y
   destacar una palabra, todas sincronizadas con la voz.
2. Que las maquetas nuevas se muevan con preparación, gesto y asiento sin escribir esa matemática cada vez.
3. Que `validar` avise cuando un episodio abusa de un recurso.
4. Una muestra de alrededor de minuto y medio para que Lidia juzgue el resultado antes de integrar nada.

## Fuera de alcance

- Mover la cámara 3D o cambiar de motor de render. Una pose cuesta unos 23 s, así que 10 s de cámara son unas 2 h.
- Rehacer episodios entregados o publicados, y retocar sus maquetas.
- Cambiar la voz, la mezcla, los sonidos de la biblioteca o el motor de Remotion.
- Subir la muestra a YouTube.

## Lo que no puede pasar

- **Cambios en lo que ya existe.** Todo es opcional dentro de `"version": 2`. Los seis diseños de
  `studio/episodes/` deben dar el mismo `montaje.json` que antes, byte a byte.
- **Movimiento decorativo.** Todo gesto del montaje empieza en una palabra o en una marca. No hay vaivén continuo.
- **Pistas en las preguntas.** Entre `from` y `answerAt` no se mueve nada, como ahora (`check_motion`).
- **Texto ilegible.** Se mantienen 32 px como mínimo (48 px en datos clave), contraste ≥ 4,5 y la banda de subtítulos
  libre en todos los fotogramas.
- **Invalidar las poses guardadas.** `props.py`, `models.py`, `cycles.py` y `maquetas/__init__.py` entran en la huella
  de todas las maquetas (`plates.model_sources`), así que **no se tocan**.
- **Maquetas borrosas.** Una tira nunca pasa de la escala 1,0 (`MAX_SCALE`).
- **Cifras falsas.** Un contador acaba en el valor escrito y una barra mide lo que dice su número.

## Caminos considerados

| Camino | A favor | En contra | Decisión |
|---|---|---|---|
| **A. Montaje y gestos** | Mejora el montaje 2D y las maquetas nuevas. Las poses cuestan lo mismo. | Los gestos solo se ven en maquetas nuevas. | **Elegido por Lidia el 2026-12-22.** |
| B. Cámara 3D | Es lo más vistoso. | Unas 2 h de render por cada 10 s de plano. Ya se descartó el 17 de diciembre. | Descartado. |
| C. Solo montaje | Es lo más barato. | Las maquetas seguirían moviéndose como ahora. | Descartado. |

## Diseño

Los nombres de campos y valores, las medidas y los límites de esta sección son propuestas mías, no peticiones de Lidia.

### 1. Transiciones entre maquetas: `transition`

Campo del paso. Vale cuando el paso cambia de maqueta y los dos usan la misma composición, `lateral` o `protagonista`.
En cualquier otro caso (`doble`, `diagrama`, `datos`, tras una pregunta o al empezar la escena) falla con «Transición
sin cambio de maqueta en la misma composición».

| Valor | Qué se ve | Duración |
|---|---|---|
| `fundido` | Lo de ahora. Es el valor por omisión. | 6 |
| `empuje` | La maqueta saliente sube y sale de su hueco mientras la entrante llega desde abajo. | 14 |
| `relevo` | La saliente encoge hacia su ancla `foco` y se apaga; la entrante crece desde el 85 % hasta su escala. | 14 |
| `cortina` | Una línea cian cruza el hueco de la maqueta y descubre la nueva a su paso. | 16 |

- **La transición termina en la palabra del paso.** Empieza 14 o 16 fotogramas antes, sobre el final del paso anterior,
  así que la acción sigue arrancando en su palabra y los rótulos cambian como ahora. La maqueta saliente debe estar
  quieta en ese tramo; si no, falla con «La maqueta anterior aún se mueve · transición».
- `empuje` y `cortina` recortan las dos tiras al hueco de la composición: en `protagonista`, 250-770 de alto; en
  `lateral`, 130-850. Así ninguna maqueta cruza la cabecera, el titular, el detalle ni los subtítulos. Los controles de
  cajas miran la parte visible, ya recortada.

### 2. Plano que se acerca y recorre: `shots`

Lista de hasta 3 por paso: `[{"anchor": "router", "zoom": 1.8, "word": "router"}, {"whole": true, "word": "conjunto"}]`.
La imagen se acerca al ancla, puede pasar a otra y volver al conjunto. Cada movimiento empieza en su palabra y dura 18
fotogramas.

- **Resolución.** Con las poses normales solo se puede ampliar entre 1,03 y 1,66 veces, según la maqueta. Por eso la pose
  que se recorre se renderiza además **al doble de resolución**. `cycles.py` ya acepta el porcentaje, así que no se toca.
  Son cuatro veces más píxeles: calculo alrededor de minuto y medio por pose, que se mide en la muestra. Solo se hace
  para esa pose y queda en caché. Ninguna imagen pasa de su resolución real.
- `zoom` va de 1,2 a 2,2 sobre la escala de reposo. Si aun así falta resolución, falla con «Sin resolución para acercar
  el plano» y dice el máximo posible; nunca se recorta en silencio.
- **La maqueta está quieta durante el recorrido.** Si el paso tiene acción, los planos empiezan cuando termina.
- Lo que sobresale se recorta en una **ventana** con marco fino, que aparece con el acercamiento y se va al volver al
  conjunto. En `protagonista` es su hueco; en `lateral`, x 960-1840 y 130-850. No se admite en `doble` ni `diagrama`.
- Sustituye al acercamiento lento de ese paso. Un paso con `shots` no lleva `pins`: sus rótulos viven fuera de la
  maqueta y se quedarían sin destino. `rings` y `stamps` sí valen, con el ancla dentro de la ventana; si no, falla con
  «Ancla fuera del plano».
- Si el paso no acaba con `whole`, el siguiente entra por corte.

### 3. Datos que se construyen: `layout: "datos"`

Composición a todo el ancho y sin maqueta, como `diagrama`: titular arriba y el dato debajo. El campo `data` lleva un
`kind`:

- **`cifra`**: `{"kind": "cifra", "from": 0, "to": 72, "unit": "horas", "word": "setenta"}`. Cuenta hasta el valor en
  20 fotogramas, cambiando cada 2, y se detiene en él. Empieza en su palabra; antes solo se ve el titular. Admite decimales con coma (`decimals`, de 0 a 3) y miles con
  espacio. La unidad está siempre a la vista. `note` añade una línea debajo.
- **`barras`**: de 2 a 5 filas `{"label", "value", "word", "color"}` con `unit` común. Barras horizontales que crecen en
  su palabra, con su valor al final. La escala empieza en cero y la barra mayor marca el ancho; `max` permite fijarla.
  Si una barra mide menos de 6 px, falla: esa comparación necesita otra imagen.
- **`linea`**: de 2 a 5 hitos `{"label", "when", "word", "at"}` sobre una línea de tiempo. El punto sale hacia cada
  hito en su palabra, llega 12 fotogramas después y la línea queda pintada detrás. Con `at` numérico en todos los hitos, las distancias son
  proporcionales; sin él son iguales y el paso muestra «sin escala».

La `cifra` también puede ir en `lateral`, junto a la maqueta, con `style: "cifra"`. Ocupa el sitio del titular grande.
Un paso de datos no admite maqueta, sellos, viajeros, rótulos anclados ni tarjeta de examen.

### 4. Texto con intención: `emphasis`, `enter` y `rowCues`

- `emphasis`: hasta 2 por paso, `[{"text": "diez días", "as": "subraya", "word": "diez"}]`. `text` debe aparecer una
  sola vez en un único rótulo visible del paso y en una sola línea. `as` admite:
  - `subraya`: una línea crece bajo las palabras.
  - `tacha`: una línea coral las cruza, para una idea falsa. El texto sigue legible.
  - `marca`: un fondo ámbar crece detrás y el texto pasa a tinta oscura, con el contraste comprobado.
  - `recuadra`: un marco se dibuja alrededor.
- `enter`: cómo entran los rótulos del paso. `sube` (por omisión), `lado` (32 px desde la izquierda) o `escalonada`
  (cada línea, 4 fotogramas después de la anterior).
- `rowCues`: en `steps` y `times`, `{"1": "primero", "2": "después"}`. Cada fila aparece en su palabra en vez de salir
  todas a la vez.

### 5. Gestos para las maquetas nuevas: `maquetas/gestos.py`

Módulo nuevo que solo afecta a la huella de las maquetas que lo importan, con `from maquetas.gestos import …` (la
forma que sigue `model_sources`). Escribe claves deterministas con `props.key`:

| Función | Gesto |
|---|---|
| `gesto(ob, campo, inicio, fin, desde, hasta, previo=.08, pasa=.06)` | Retrocede un poco, va, se pasa y se asienta. |
| `cadena(n, inicio, cada)` | Reparte el arranque de varias piezas, una detrás de otra. |
| `cae(ob, inicio, fin, desde, hasta)` | Acelera, golpea, se aplasta un poco y se recompone. |
| `lanza(ob, inicio, fin, desde, hasta, altura)` | Va de un punto a otro en arco. |
| `sacude(ob, inicio, fin, grados)` | Temblor que se apaga, para un fallo o un golpe. |

Todos llegan exactamente al valor final y quedan quietos ahí. La matemática vive en funciones puras, sin `bpy`, para
probarla fuera de Blender.

**Medir los picos.** La caja de una maqueta sale hoy de tres poses por acción: inicio, medio y final. Un salto o un
rebote puede caer entre ellas. Una maqueta podrá declarar `EXTREMOS = [poses]` y el estudio medirá también esas. Las
que no lo declaran se miden como hasta ahora.

**Maqueta nueva `balanza`**, para comparar dos cosas que pesan: tres acciones (`carga`, `inclina`, `equilibra`), 120
poses como mucho, con sus anclas. Usa los cinco gestos y sirve de ejemplo. Entra en la biblioteca y vale para cualquier
pista.

### 6. Avisos de variedad en `validar`

Son consejos y no detienen la producción, igual que los actuales:

- «Variedad · siempre la misma transición»: con 4 cambios de maqueta o más, todos iguales.
- «Variedad · demasiados énfasis»: `emphasis` en más del 40 % de los pasos.
- «Variedad · paso recargado»: más de 3 recursos distintos en un paso, contando `shots`, `emphasis`, `travel`,
  `stamps`, `pins` y `rings`.

## Cómo encaja en el motor

- **Recorte.** `empuje`, `cortina` y `shots` necesitan recortar una tira de maqueta, cosa que hoy no existe. Una función
  pura, `crop_at(row, frame)`, devuelve los píxeles que se quitan por cada lado. La usan todos los sitios que deben
  coincidir: `vse.animate` (claves de `strip.crop`), `motion.Motion.pose`, `compact.changes`, `compact.compressed` (que
  renumera fotogramas) e `identity`, y los controles de cajas de `layout`. Donde escala y recorte cambian a la vez, hay
  una clave por fotograma, porque dos curvas distintas no coinciden entre claves.
- **Preguntas.** `check_motion` solo mira claves, poses, anillos y rótulos anclados. Aprenderá a ver también el recorte
  y el crecimiento de las piezas nuevas, para que nada se mueva antes de `answerAt`.
- **Módulos.** `layout.py` ya tiene 2.308 líneas. Lo nuevo va en `transitions.py`, `shots.py`, `datos.py` y
  `emphasis.py`; `layout.py` solo los llama.
- **Palabras.** Todos los campos `word` se resuelven con `time_of`, como `travel` y `stamps`.
- **Node.** `studio-plan.mjs` acepta los estilos y composiciones nuevos, comprueba pronto las palabras y no detiene un
  campo que Python ya valida.
- **Coste.** Las transiciones y los acercamientos añaden estados únicos, a unos 61 ms cada uno. Con 60 pasos a 35
  fotogramas nuevos son unos 2 minutos por episodio.
- **Caché de episodios.** Cambiar `vse.py` y `compact.py` obliga a repetir el montaje 2D si un episodio se vuelve a
  producir. No obliga a repetir poses ni voz.
- **Coste de las poses.** Aparte de la `balanza` (unos 45 min, una sola vez), solo los `shots` añaden poses.

## Pruebas y aceptación

1. **Compatibilidad:** antes de tocar nada se guarda el `montaje.json` de los diseños cuya voz y poses estén en este
   equipo. Después debe ser idéntico. `test_compat.py` sigue pasando.
2. **Pruebas por recurso:** posición en cada fotograma, arranque de los gestos y final de las transiciones en su palabra, errores con su mensaje, pregunta quieta
   y texto sin tapar. Los gestos prueban que llegan al valor final y se asientan.
3. **Recorte real:** un montaje pequeño en Blender compara los píxeles con los que predice `crop_at`.
4. **Suite completa:** `npm run video:studio:test` y `npm test`.
5. **Muestra:** un ensayo privado con las escenas s02 y s12 de `nueves-arcedo` (218 palabras, alrededor de minuto y medio)
   y un diseño aparte, fuera de Git. El `nueves-arcedo.json` del repositorio no se toca. Las tomas que falten se
   sintetizan en este equipo con Norte. Debe enseñar las tres transiciones nuevas, un recorrido, una cifra, unas barras,
   una línea de tiempo, tres énfasis y la `balanza` («fallando menos o volviendo antes»). Pasa los controles de calidad
   del estudio y se revisa también a 480 px. **Lidia la ve antes de integrar.**

## Entrega

Una sola rama y una sola petición de integración, por fases: texto y datos, transiciones, recorte y planos, gestos con
la `balanza`, y al final avisos, guía y muestra. La guía `estudio-local.md` §3 explica cada campo, y un ejemplo se monta
en `test_docs.py`. La integración espera a que Lidia la pida.

## A criterio de quien lo construya

Curvas y grosores exactos, orden de capas, textos de error no citados, aspecto de la `balanza` dentro de la lista de
detalle de la guía, y qué escenas de `nueves-arcedo` componen la muestra.
