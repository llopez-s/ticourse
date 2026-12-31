# Estudio local de Alertópolis

Elige una historia para la lección, configura sus acciones y genera el **piloto**. El estudio se ocupa de la
síntesis, los pases, el montaje y las verificaciones técnicas. La dirección del episodio y la aceptación
de cada entrega siguen el [procedimiento](produccion-blender.md) y la [ficha de revisión](ficha-calidad.md).
El [informe de mediciones](mediciones-blender.md) distingue la referencia histórica, los ensayos en este equipo
y las mejoras que requieren comprobación en otra máquina.

## 1. Comprobar el encargo

Para un encargo sin identificador sigue el [procedimiento común](produccion-blender.md#encargo-común-para-las-tres-pistas).
`npm run video:studio -- siguiente` propone un guion nuevo y devuelve su orden de validación.
La consulta no reserva el guion ni genera medios. Desde la raíz del repositorio sustituye `<slug>` por la carpeta del guion.

```sh
git fetch origin main
npm run video:studio -- --video <slug> validar
```

`validar` lee el guion completo y devuelve la selección, las marcas, el texto visible y hablado, la semilla
y los avisos. Funciona incluso en guiones ya cerrados porque no escribe. Añade `--episodio` para examinar
todas las tomas. Las pistas `opo`, `gcti` y `secplus` comparten el validador del curso y sus perfiles.

Comprueba la ficha de campaña, encargos de locución, ramas, otras copias y entregas fuera del repositorio.
Las fases de producción exigen un único estado `scripted` en el inventario de la copia y el de `origin/main`.
Comprueban las versiones distintas del inventario de las ramas locales y remotas conocidas, las carpetas
de grabación y los árboles de trabajo accesibles, el manifiesto, las entregas y las exclusiones de Git. No consultan servicios externos
ni detectan un encargo aún sin registrar. Si aparece una grabación, detén la síntesis y consérvala. Para
proteger una entrega aprobada aún sin integrar, deja el marcador `aprobado` en `out/estudio/` del episodio.

## 2. Preparar una máquina

Usa Git, Node 22 o posterior, Python 3.12, Blender 5.3 con Cycles y secuenciador, y FFmpeg completo con
`libx264`, AAC, `ebur128`, `blackdetect`, `mov_text` y subtítulos SRT. Se verificó Blender 5.3.1. Cuando
cambie la versión, prueba los extremos, la cámara, la lectura de los rótulos y la reapertura del ZIP.
Se requiere también FFprobe. El motor puede usar el de Remotion que instala `npm ci`.

Una instalación aislada en PowerShell evita tocar otras voces o entornos de Python. Si ya hay un entorno
preparado, activa su intérprete con `STUDIO_PYTHON`. El programa reconoce también `.venv-chatterbox`.

```powershell
npm ci
py -3.12 -m venv video/engine/.cache/estudio-python
$env:STUDIO_PYTHON = (Resolve-Path 'video/engine/.cache/estudio-python/Scripts/python.exe').Path
& $env:STUDIO_PYTHON -m pip install -r video/engine/studio/requirements.txt
npm install --prefix video/engine/.cache/studio-browser --ignore-scripts --no-save --no-package-lock playwright-core@1.58.2
```

La última dependencia sirve para comprobar la reproducción en Chrome instalado. Para usar Edge,
`npm run video:review -- --video <slug> --browser msedge`. El navegador de pruebas usa un perfil
temporal sin cuentas. El estudio funciona con modelos ya preparados en disco.

Si `narration.json` pide una voz de simulación (`adversaryVoice`), instala PowerShell 7 y la voz de
Windows indicada en el propio guion. El estudio lee el mensaje **antes** de la respuesta de Norte,
aplica el efecto declarado en `adversary_fx.py` y añade la intervención al texto y a los subtítulos.
Verifica la dicción de esa intervención después del efecto. Sin voz secundaria el mensaje se mantiene
en pantalla y en el texto de consulta durante la pausa escrita.

| Recurso local | Configuración |
| --- | --- |
| Ejecutables | `BLENDER`, `FFMPEG`, `FFPROBE` o PATH. Usa una compilación completa de FFmpeg. |
| Voces | Recupera las [referencias sintéticas privadas](produccion-blender.md#voz), Locutor y Norte, y comprueba su identidad. |
| Qwen3-TTS Base 1.7B, 12 Hz | `QWEN_MODELS` o `video/engine/.cache/modelos`. Usa la exportación ONNX compatible con el perfil. |
| Transcripción | `WHISPER_MODEL` o `video/engine/.cache/whisper-small`. Directorio local del modelo CTranslate2 de faster-whisper, con su vocabulario y tokenizer. |
| Música | Copia la pista autorizada en `video/engine/music/library/`. Se cotejan su nombre y SHA-256 con [LICENSES.md](../music/LICENSES.md). |
| Gráfica y efectos | Fuentes variables, licencia y efectos de `video/engine/src/fonts` y `video/engine/sfx`. |

Se necesitan `config.json` y los grafos `talker`, `code_predictor`, `text_embed`, `speaker_encoder`,
`codec_embed` y `residual_embed` con extensión `.onnx` en `base-1.7B/cpu_int8/`. En `qwen/` van
`tokenizer.json` y `decoder_12hz_fp32.onnx`. Un conjunto cualquiera de pesos de Qwen no sustituye
estos grafos. No descargues ni conviertas otra voz para suplir un perfil ausente.

Puedes guardar las rutas de la máquina en `video/engine/.cache/studio.local.json`. Las relativas se
resuelven desde `.cache`. Las variables de entorno tienen prioridad. Ejemplo de estructura local.

```json
{
  "studio_python": "estudio-python/Scripts/python.exe",
  "blender": "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe",
  "ffmpeg": "C:/Herramientas/ffmpeg/bin/ffmpeg.exe",
  "ffprobe": "C:/Herramientas/ffmpeg/bin/ffprobe.exe",
  "models": "modelos",
  "asr": "whisper-small"
}
```

```sh
node video/engine/scripts/qa-blender.mjs --voz video/engine/voices/qwc-locutor-radio
npm run video:studio -- --video <slug> doctor
npm run video:studio -- --video <slug> preparar
```

`doctor` muestra versiones, memoria, espacio y dispositivos que detectan ONNX Runtime y Cycles. La ruta
validada trabaja con CPU. La presencia de una GPU en Windows no garantiza que sea compatible con ambos
motores. `preparar` deja `plan.json` y `desglose-generado.md`. La hoja agrupa por toma el texto,
la lectura, las marcas, los efectos y las pausas. Señala las escenas que necesitan dirección. El estudio
la vuelve a generar al preparar el proyecto. El diseño elegido se conserva. Si el guion tiene reservada
una grabación real, respeta ese encargo. Esta ruta está pensada para producir con las [voces sintéticas](produccion-blender.md#voz).

Antes de cargar el modelo, cada orden de producción comprueba los programas, paquetes y archivos que
necesitará hasta la última fase solicitada. Esto permite corregir de antemano una ruta de fuente errónea,
una pista sin licencia verificada o la ausencia del modelo de transcripción.

Los recursos privados (`video/engine/.cache`, las voces en `video/engine/voices` y la música de biblioteca) cuelgan
de la carpeta del motor de cada copia de trabajo y están fuera de Git. Un árbol de trabajo nuevo (`git worktree`)
no los tiene, y `doctor` falla ahí, por ejemplo con «No module named 'psutil'». Produce desde la copia que tiene
los medios: cámbiala a la rama del vídeo y deja el árbol de trabajo sin rama (`git switch --detach`).

## 3. Diseñar el piloto

Cuando falta un diseño, `preparar` crea `out/estudio/piloto/diseno-sugerido.json` sin sobrescribir un
borrador anterior. Edítalo ahí o guarda una copia y pásala mediante `--design`. La sugerencia toma la apertura,
la escena con la frase más larga y la primera pregunta, si la hay. Ajusta la selección para que incluya el
concepto difícil y la decisión completa. Revisa las escenas con diseño automático, el orden, la puesta en escena
y el ritmo antes de considerar terminado el vídeo.

El archivo [nueves-arcedo.json](../studio/episodes/nueves-arcedo.json) ilustra la apertura, el ascensor,
la fórmula y la pregunta. Es la dirección de **un piloto**, no la dirección de las doce escenas del episodio.
Elige para cada guion una metáfora visual y un movimiento ligado a los datos. Mantén en pantalla lo que haya
que comparar. Un fondo común por sí solo no resuelve el relato.

El diseño predeterminado es `video/engine/studio/episodes/<slug>.json`. Usa `--design ruta/plan.json` para
probar cambios privados. Guarda solo instrucciones de edición en un diseño compartido. Ejemplo abreviado
para una escena cuyo guion ya contiene la marca `inicio` y las palabras que activan las dos palancas.

```json
{
  "version": 1,
  "slug": "ejemplo",
  "title": "Dos maneras de mejorar",
  "pilot": ["s01-01"],
  "takes": {"s01-01": {"seed": 727}},
  "scenes": {
    "s01": {
      "model": "switches",
      "label": "UN SERVIDOR",
      "beats": [{
        "at": "inicio",
        "style": "levers",
        "big": "Fallar menos",
        "detail": "Volver antes",
        "sync": {"step1": "falle", "step2": "vuelva"},
        "motion": "lever",
        "actionCues": {"1": "falle", "15": "vuelva"}
      }]
    }
  },
  "mix": {"profile": "claro", "musicDb": -3}
}
```

- `pilot` enumera tomas en el orden del guion. Incluye la resolución, el distractor y las marcas necesarias.
  Conserva las escenas en el mismo orden para aprovechar la caché. Los cambios de plano se sitúan en `at`
  o en la primera coincidencia de `word` a partir de esa marca dentro de la toma.
- `takes` ajusta la voz de una toma: `seed`, `spoken`, `tempo`, `breath`, `captionBreaks`, `acento` y `emocion`, el
  [ejemplo de entonación de su voz](produccion-blender.md#voz) (con el Locutor, `sorpresa`, `calidez`,
  `complicidad` o `neutra`). En la versión 2 también admite [`reveal`](#versión-2-movimiento-2d).
  Otra clave falla con «Ajuste de toma desconocido».
- `shortTitle` acorta el título de cabecera. `label` admite una etiqueta general o propia de un paso.
  `big`, `detail`, `title`, `rows` y `comparison` controlan el titular, los datos y las comparaciones.
  Usa los estilos `normal`, `question`, `warning`, `times`, `steps`, `formula`, `levers` y `closing`. La
  versión 2 añade `diagram` y `cifra`.
  La fórmula admite `top`, `bottom`, `result`, `conversion`, `resultAt`. En `sync` enlaza `top`,
  `bottom`, `line`, `detail`, `conversion`, `step1` y `step2` con sus palabras de entrada.
- `model` selecciona una acción física en [models.py](../studio/models.py). `portal` y `network` tienen
  `connect`. `lift` usa `up`, `fault` y `recover`. `switches` anima `lever`. Las acciones de cada maqueta
  están en [library.json](../studio/library.json): por ejemplo, `triaje` (`clasificar`, `rasguno`, `reclasificar`),
  `niveles` (cinco dimensiones con sus niveles y la torre de la categoría) y `obra` (encargo, firma, levanta,
  corrige: quien encarga, quien decide y quien construye). El plano puede cambiar de
  maqueta en un paso. `firstPose` elige el inicio y `actionCues` ordena esperas antes de poses concretas.
  Se conserva cada fotograma en movimiento. El motor se detiene si falta tiempo para completar la acción.
- `options` permite ajustar `width`, `angle`, `elevation` y `scale` de la maqueta. `network`, `switches` y `balanceo`
  aceptan `units` para el servidor (`balanceo`, de 2 a 4). `scale` dentro de un paso cambia el tamaño en el montaje. Comprueba
  el encuadre tras cada cambio. Las cámaras personalizadas usan el cuadro completo.
- Las preguntas de cuatro opciones, tarjetas de examen, pausas de reflexión y mensajes simulados se derivan
  del guion. Para dos propuestas puedes resumir el escenario con `prompt`, `ask` y `proposals`. El bloque
  `after` permite mostrar dos cálculos después de la cuenta. Coteja cualquier resumen numérico con la fuente.
- Cuando `style` es `formula`, el validador comprueba una fracción numérica y su porcentaje redondeado
  si los términos tienen la misma unidad. En `after`, usa `equalPercent: true` para comprobar que dos
  divisiones numéricas dan el porcentaje común mostrado. Las conversiones entre unidades, las fórmulas
  simbólicas y los supuestos del ejercicio requieren comprobación editorial.
- `music` toma una pista firmada de la biblioteca. Los perfiles de `mix` son `claro` y `suave`.
  Ajusta el fondo con `musicDb` y los efectos con `fxGain`. `musicEnergy` entre 0 y 1 dirige la selección
  de los compases. Estos ajustes se aplican antes del limitador. La sonoridad y el pico real se miden
  sobre el WAV y sobre el AAC decodificado.
- Para un nuevo recurso 3D, combina `person`, `building`, `server`, `router`, `terminal` y `link_signal`
  con los materiales, cámara, luces, mallas compartidas y curvas de [props.py](../studio/props.py).
  Crea `maquetas/<nombre>.py` con `CAMERA` y `build(parent, cfg)`, como [el ascensor](../studio/maquetas/lift.py).
  Registra los intervalos devueltos en [library.json](../studio/library.json). Importa los componentes
  mediante `from maquetas.server import server` o un módulo explícito equivalente. El estudio rastrea esos
  imports para invalidar solo las maquetas que usan cada pieza. Usa `maquetas/__init__.py` para las
  constantes comunes. Evita las importaciones dinámicas dentro de las maquetas.
  El validador del diseño y el constructor de pases deben coincidir en las acciones. Actualiza la
  prueba de planos. Comprueba el movimiento completo, las sombras y reflejos antes de permitir cualquier recorte.
  Estas escenas usan claves y controladores deterministas. No se simulan partículas ni fluidos.
  Para que las etiquetas 2D se anclen, declara en el módulo un literal `ANCHORS = {"nombre": (x, y, z)}` con los
  puntos de la pose de reposo (o `ANCHORS_FN = "nombre_de_funcion"`, una función pura de
  [puntos.py](../studio/maquetas/puntos.py) que devuelve ese diccionario, como `sede` y `perimetro`). El estudio los lee
  del código fuente y los proyecta sobre la pose sin abrir Blender. Si la función acepta un segundo argumento,
  recibe las `options` de la maqueta (así `balanceo` coloca de 2 a 4 servidores con `units`) y puede devolver
  menos anclas de las que lista la biblioteca, nunca otras. Usa el nombre de una acción (`fault`, `unlock`) para
  que el anillo automático se ponga donde ocurre, y `foco` para el punto hacia el que se acerca el plano.

### Versión 2: movimiento 2D

Con `"version": 2` en el diseño, el montaje añade movimiento por defecto y varios controles. Con
`"version": 1` todo queda como antes, fotograma a fotograma. Un diseño de versión 1 no se rehace a mano:
basta con cambiar el número y revisar. Pruébalo primero como ensayo (`--ensayo <id>`) sobre `nueves-arcedo`,
nunca sobre un episodio entregado.

Qué hace sin pedírselo (versión 2):

- Cada rótulo de `explain`, y el antetítulo de `lateral`, entra desplazándose 32 px desde abajo (10 fotogramas) y
  sale con un fundido de 7, salvo si el mismo rótulo continúa de un paso al siguiente. La barra del antetítulo no se
  desplaza. En `protagonista`, `doble` y `diagrama` el titular entra desde arriba, para no cruzar la maqueta.
- La maqueta que vuelve tras una pregunta o tras un diagrama (también la de un «para pensar» que sigue a un
  diagrama) entra con un fundido de 6 fotogramas. Entre dos pasos `doble` con otra segunda maqueta, la nueva aparece mientras la anterior se funde, en
  los mismos 6 fotogramas.
- La maqueta se acerca a velocidad constante en cada espera de pose fija de más de 120 fotogramas, sin pasar
  de la escala 1,0 de la pose, sin tapar un rótulo ni la franja de subtítulos. El acercamiento pivota sobre el
  ancla `foco` de la maqueta; `focus` en un paso nombra otra ancla. Antes de la acción siguiente vuelve a la
  escala base en 14 fotogramas.
- Los pasos seguidos con la misma maqueta y la misma colocación forman una sola tira, sin saltos. Un cambio de `focus` por sí solo abre una tira nueva: hay un corte, no un movimiento.
- En una pregunta, el cálculo de `after` de la respuesta se construye por etapas.
- La caja de cada maqueta sale de las vistas previas de Cycles (inicio, medio y final de cada clip). Si `previa` no
  ha corrido aún, el primer `montar` de un episodio en versión 2 renderiza esas vistas previas, que quedan en caché
  para las siguientes. Ya en esa primera ejecución están todas las cajas, así que el montaje no cambia en la segunda.
- Si una espera larga no tiene sitio para acercar la maqueta y la imagen pasa más de 10 s sin otro cambio, falla con
  «sin sitio para acercar la maqueta», el paso, los fotogramas y el motivo, y pide cambiar la composición o dirigir el paso.
- En `protagonista` y `doble` la maqueta ya llena su sitio (o llega a su escala 1,0), así que no se acerca sola:
  una espera de más de 10 s ahí necesita `motion` o `still` con `stillWhy`.
- Un paso con recuadro (`comparison`, `conversion`) o `still` abre una tira nueva: su cambio de composición es un
  corte, no un movimiento.
- Un viajero que sea una pose fija de una maqueta no está construido: falla con «Viajero de maqueta sin
  implementar · usa el icono packet o envelope». Usa cualquiera de los iconos de `travel`.
- El validador calcula los instantes en que cambia algo y falla con «Escena quieta más de 10 s», con el nombre de la escena y del paso, si pasan más de
  10 s sin ningún cambio.

Ejemplo abreviado (el resto del diseño es igual que en versión 1). Cada paso necesita su marca `at`, que el guion
de la escena contiene (aquí `inicio`, `comparar`, `recorrido` y `pausa`), y su titular `big`; sin `big` falla con
«Falta el titular big del paso». Las palabras de `pins`, `rings`, `travel` y `stamps` se buscan a partir de la marca del paso.
[test_docs.py](../studio/test_docs.py) monta tal cual este ejemplo y el de «Montaje y gestos».

```json
{
  "version": 2,
  "autoSfx": true,
  "scenes": {
    "s02": {
      "model": "sede",
      "beats": [
        {
          "at": "inicio",
          "layout": "protagonista",
          "big": "La planta se queda sin respaldo",
          "detail": "Un solo enlace",
          "pins": [{"anchor": "DIST1", "text": "Distribución 1", "word": "primera"}],
          "rings": [{"anchor": "fault", "word": "falla"}],
          "motion": "fault",
          "focus": "fault"
        },
        {
          "at": "comparar",
          "layout": "doble",
          "big": "Dentro y fuera",
          "detail": "La sede",
          "second": {"model": "perimetro", "pose": 1, "label": "El borde"}
        },
        {
          "at": "recorrido",
          "layout": "lateral",
          "big": "Un paquete cruza la sede",
          "travel": [{"icon": "packet", "path": [{"anchor": "internet"}, {"anchor": "router"}, {"anchor": "CPD"}],
                      "from": "sale", "to": "llega", "stops": {"1": "pasa"}, "ring": true}]
        },
        {"at": "pausa", "big": "La regla", "still": true, "stillWhy": "El oyente lee la regla"}
      ]
    }
  }
}
```

Vocabulario de la versión 2. Todos los campos son del paso (`beats[]`) salvo `version` y `autoSfx`. Las transiciones,
los acercamientos, los datos y los énfasis tienen su propia tabla en [Montaje y gestos](#montaje-y-gestos).

| Campo | Qué hace |
| --- | --- |
| `version` | `2` activa el movimiento por defecto y los controles de esta sección. `3` añade [la maqueta amplia y el acabado nuevo](#versión-3-maqueta-amplia-y-mejor-acabado). Sin él, o con `1`, nada cambia. |
| `layout` | Composición del paso: `lateral` (la de siempre, por omisión), `protagonista` (maqueta grande con titular y detalle), `doble` (dos maquetas con su rótulo), `diagrama` (con `style: "diagram"`, ver `diagram`) o `datos` (con `data`, ver [Montaje y gestos](#montaje-y-gestos)). Un valor desconocido falla con «Composición desconocida». Fuera de `lateral` solo valen los estilos `normal`, `warning` y `closing`, sin `comparison` ni `conversion` («Estilo solo en lateral»), y las tarjetas de examen solo van en `lateral`. Al cambiar de composición con la misma maqueta, la tira se mueve 12 fotogramas con suavizado; si cambia la maqueta, hay un fundido de 6. Entre dos maquetas con la misma composición, `transition` permite otro cambio. Un tramo más corto que ese movimiento falla con «Composición demasiado breve para el cambio». |
| `protagonista` | La maqueta se coloca entre 250 y 770 de alto, con la mayor escala que cabe (nunca más de 1,0): se reduce la maqueta, nunca el texto. El titular (`big`, 52 px) va en la franja 190-250 y el detalle (`detail`, 44 px) en 780-850. |
| `doble` y `second` | Dos maquetas, la primera a la izquierda y la segunda a la derecha, cada una con su rótulo de 44 px debajo: `detail` para la primera y `second.label` para la segunda. `second` es `{"model", "options", "pose", "label"}`; sin `model` usa otra pose de la maqueta del paso. Si falta un rótulo, falla con «Falta el rótulo de cada maqueta · doble». La segunda maqueta tiene una pose fija y no se acerca. |
| `pins` | `[{"anchor", "text", "word"}]`. Un rótulo de 40 px o más, fuera de la caja de la maqueta, por debajo de la cabecera (y ≥ 120) y a 24 px como mínimo de cualquier otro texto (pegados, se leen como una sola frase), en el primer lado con sitio (derecha, izquierda, arriba, abajo), unido al ancla por un trazo de 3 px que la sigue aunque la maqueta se mueva. Sin sitio, falla con «Sin sitio para el rótulo · ancla». Con `"side": "izquierda"` (o `derecha`, `arriba`, `abajo`) solo prueba ese lado: úsalo si el trazo cruza otra pieza y parece nombrarla. Un ancla que aún no es visible en esa pose falla con «Ancla oculta en esa pose». |
| `rings` | `[{"anchor", "word"}]`. Un anillo que crece una vez sobre el ancla durante 14 fotogramas y desaparece. Si el nombre de la acción (`motion`) coincide con el de un ancla, el anillo se añade solo al empezar la acción. Sin sitio, «Sin sitio para el anillo · ancla». |
| `travel` | Viajeros: `[{"icon", "path", "from", "to", "stops", "ring", "curve", "trail", "color"}]`. `icon` es `packet`, `envelope`, `document`, `folder`, `key`, `bell`, `person` o `shield`; otro falla con «Icono de viajero desconocido». Un punto de `path` es `{"anchor"}`, `{"node": id}` (solo dentro de un diagrama, en el centro del nodo) o `[x, y]`. El nodo debe estar ya dibujado cuando llega el viajero («El viajero llega al nodo antes de que aparezca»). `from`, `to` y `stops` (índice del punto, palabra) son las palabras en que sale, llega y pasa. Con `ring: true` el destino, que debe ser un ancla, recibe un anillo al llegar. Falla con «Viajero demasiado rápido» si recorre más de 1.400 px en menos de 15 fotogramas. `curve` lo lleva en arco, y cada tramo entre dos puntos hace el suyo: con `true` la altura es automática (el 22 % del tramo, 260 px como mucho, sin salirse del escenario por arriba) y con un número son los píxeles de altura, entre −400 y 400 (positivo hacia arriba, negativo hacia abajo). Otro valor falla con «Curva de viajero no válida · true o entre -400 y 400 px, sin cero», y un arco que se sale, con «Viajero fuera del escenario». `trail: true` añade una estela: tres copias siguen al viajero y se apagan («La estela de un viajero es true o false»). `color` es `cyan` (por omisión), `amber` o `coral` («Color de viajero desconocido»); `packet` y `envelope` solo van en cian («El icono packet solo va en cian · usa uno de document, folder, key, bell, person, shield»). |
| `stamps` | Sellos: `[{"text", "word", "anchor" \| "at": [x, y], "color", "tilt"}]`, dos por paso como mucho («Como mucho 2 sellos por paso»). Solo en versión 2 («Los sellos exigen la versión 2 del diseño»). Un ancla que la acción aún no ha mostrado en esa palabra falla con «Ancla oculta en esa pose»: mueve el sello a una palabra posterior o dale un punto `at`. Un sello de tinta cae de golpe en la palabra, se asienta y se queda hasta el final del paso. `text` lleva hasta 14 caracteres en mayúsculas, a 54 px («Un sello lleva hasta 14 caracteres en mayúsculas»). `color` es `coral` (por omisión), `amber` o `cyan` («Color de sello desconocido»). `tilt` es el giro, de ±12 grados como mucho y −8 por omisión («Giro de sello fuera de ±12 grados»). Va en un ancla o en un punto, nunca en los dos ni en ninguno («Un sello va en un ancla o en un punto, no en los dos»). Con `anchor` sigue a la maqueta, y acaba con su tira si esta termina antes que el paso; sin maqueta falla con «Un sello con ancla necesita una maqueta». Con `at` queda fijo, con el centro dentro de 200-1700 × 150-800 («Punto de sello fuera de 200-1700 × 150-800»). Otros errores: «Falta la palabra del sello», «Palabra fuera del paso», «Sello sin tiempo para leerse» (menos de 30 fotogramas hasta el final del paso), «Sello fuera del escenario», «El sello pisa un rótulo» y, en un diagrama, «Un diagrama no admite sellos». |
| `diagram` | Un paso con `layout: "diagrama"` y `style: "diagram"` (los dos juntos, y solo en versión 2) dibuja un diagrama sin maqueta, con el titular `big` de 52 px. `arrange` elige la disposición: `linea`, `extremos`, `pila` o `estrella`. `nodes` (de 2 a 5): `{"id", "label", "color": "cyan"\|"amber"\|"coral", "icon"?, "word"}`; `icon` es cualquiera de los ocho de `travel`, siempre en cian, y cada nodo entra en su palabra. `edges`: `{"from", "to", "label"?, "word", "back"?, "id"?}`; la flecha crece desde su origen, y `back: true` la dibuja como vuelta, separada de la de ida (como en NTP). `marks`: `{"edge", "text", "word", "side": "top"\|"bottom"}`, donde `edge` es el índice de la flecha o su `id`. Cada pieza se queda hasta el final del paso. Un diagrama no admite `pins`, `rings`, `stamps`, `detail`, `label`, `rows`, `motion`, `second`, `focus`, `comparison`, `conversion`, `transition`, `shots` ni tarjeta de examen. Tras el diagrama, la maqueta vuelve con un fundido. Errores frecuentes: «La flecha entra antes que sus nodos», «La marca entra antes que su flecha», «La flecha cruza otro nodo», «Un rótulo del diagrama pisa un nodo». |
| `still`, `stillWhy` | Declara que el paso queda quieto a propósito. `stillWhy` es obligatorio; sin él falla con «Falta el motivo de la quietud». |
| `reveal` | Va por toma, en `design.takes["<toma>"].reveal` de la toma que hace la pregunta (no en un paso: ahí falla con «reveal va en design.takes»); exige la versión 2 y, si la narración trae otro, manda el del diseño. `{"motion", "actionCues", "pins", "rings"}` dirige la maqueta que enseña la respuesta (`actionCues` ata sus poses a palabras de la respuesta, como en un paso), que entra en su columna (1150-1780) y se acerca como cualquier tira si nadie la dirige. `{"still": true, "stillWhy": "…"}` exime de la quietud el tramo posterior a la respuesta; `stillWhy` es obligatorio. Empieza 12 fotogramas después de `answerAt`. Sin sitio para la maqueta, falla con «La respuesta no deja sitio para la maqueta». Una respuesta quieta más de 10 s falla nombrando la pregunta y pide `reveal.still` con `stillWhy` o una acción `reveal.motion`. |
| `autoSfx` | En el diseño. `false` desactiva los efectos automáticos del episodio. Con `true` (por omisión) suenan `ping2` en la llegada de un viajero, `ding` en un anillo, `whoosh` en un cambio de composición y `lock` cuando cae un sello. |
| `sfx: false` | En un paso. Desactiva los efectos automáticos de ese paso. |

Un paso con un viajero en arco, con estela, y un sello. Es solo un fragmento de `beats[]`, no un diseño completo,
y ninguna prueba lo monta.

```jsonc
{
  "at": "recorrido",
  "layout": "lateral",
  "big": "El contrato llega al CPD",
  "travel": [{"icon": "document", "color": "amber", "curve": true, "trail": true,
              "path": [{"anchor": "internet"}, {"anchor": "router"}, {"anchor": "CPD"}],
              "from": "sale", "to": "llega", "stops": {"1": "pasa"}, "ring": true}],
  "stamps": [{"text": "POR ESCRITO", "word": "escrito", "anchor": "CPD", "color": "amber", "tilt": -8}]
}
```

En una pregunta, desde `answerAt` la respuesta (de 67 a 56 px) y la explicación (de 50 a 44 px) van en una columna de 960 px y la
maqueta de la escena entra a su derecha, entre x 1150 y 1780. Si la explicación no cabe en alto, se mantiene la
composición de ancho completo, sin maqueta. Nada de esto aparece antes de `answerAt`.

Reglas de los efectos automáticos: un efecto cada 4 s como mínimo y seis cada 1.800 fotogramas como máximo, nunca
entre `from` y `answerAt` de una pregunta y nunca a menos de 4 s de un efecto dirigido en `narration.json`. Un
viajero que llega con anillo suena solo como anillo. El sello suena `lock` cuatro fotogramas después de su
palabra, cuando golpea, y cumple las mismas reglas: si cae demasiado cerca de otro efecto, se descarta. Los efectos descartados quedan con su motivo («pregunta»,
«dirigido» o «ritmo»).

La **quietud** de la escena se mide dos veces. El validador del montaje falla si pasan más de 10 s sin cambios
(la lectura de una pregunta entre `from` y `answerAt` no cuenta, ni un paso `still`, ni una respuesta con `reveal.still`). Al revisar, el informe añade la
medida sobre el vídeo terminado: porcentaje quieto, tramo más largo, banda de tiempo y hoja de contactos, con el
número de composiciones distintas. Es un aviso, no frena la revisión; se compara con NTP (43 %, 14,3 s) y campus
(94 %, 23,2 s).

### Versión 3: maqueta amplia y mejor acabado

Los episodios nuevos se diseñan con `"version": 3`. Conserva todo lo de la versión 2 y añade lo que sigue. Un
episodio con `"version": 2` se monta igual que antes, byte a byte (`fixtures/montaje-v2.json` lo comprueba), así que
los entregados no cambian. El código está en `studio/acabado.py`.

| Qué cambia | Cómo queda |
| --- | --- |
| `layout: "amplia"` y `"amplia-izquierda"` | La maqueta ocupa seis décimas partes de la imagen (a la derecha, o a la izquierda), entre 112 y 866 de alto y a una escala de hasta 0,95: cerca de un 30 % más grande que en `protagonista`. El texto va al lado, en una columna de 580 px: antetítulo (`label`), titular (hasta 3 líneas), filete y detalle (hasta 5). Admite `transition` entre dos pasos con la misma composición, `shots`, `rings`, `travel`, `stamps` y `emphasis`. Solo valen los estilos `normal`, `warning` y `closing`, sin `comparison` ni `conversion`, y las tarjetas de examen siguen en `lateral`. Un `pin` casi nunca cabe: usa `protagonista`. En la versión 2 falla con «exige la versión 3 del diseño»; la 1 no tiene composiciones y la ignora. |
| Columna de texto | En `lateral` y en las dos amplias, el titular, el filete y el detalle forman un bloque centrado a la altura de la maqueta. El antetítulo no se mueve de un paso a otro; si no cabe en un renglón y lleva un solo «·», se parte por él y el punto desaparece. En un titular, un código («L3», «28.3») no empieza renglón separado de su palabra si cabe una línea más; en un párrafo se evita cuando se puede. El estilo `question` conserva su sitio de siempre. En `protagonista`, `doble`, `diagrama` y `datos` el titular sube a la franja 165-219, para no rozar la maqueta |
| Cortes de línea | Los titulares se reparten en líneas parecidas, los párrafos no dejan una palabra suelta al final y ninguna línea acaba en un artículo o una preposición si se puede evitar. Un salto escrito a mano se respeta. |
| Fondo | La luz y el aro se colocan detrás de la maqueta en cada composición y cambian con un fundido de 10 fotogramas. Cada capítulo lleva uno de cuatro tonos. En las preguntas el fondo es neutro y no se mueve. |
| Preguntas | El enunciado baja 24 px para separarse de la cabecera, y la respuesta se centra a la altura de su maqueta. |

```json
{
  "version": 3,
  "scenes": {
    "s06": {
      "model": "sede",
      "beats": [
        {"at": "hoy", "big": "La sede trabaja como siempre", "detail": "supuesto · un lunes por la mañana", "layout": "amplia"},
        {"at": "borde", "big": "El cortafuegos corta la conexión", "model": "perimetro", "layout": "amplia", "transition": "cortina"},
        {"at": "aviso", "big": "El aviso a la Agencia", "detail": "72 horas como mucho", "model": "sede", "layout": "amplia-izquierda"}
      ]
    }
  }
}
```

Cómo repartirlas: `amplia` para el gesto principal, `amplia-izquierda` cuando cambia la maqueta y quieres que la
escena respire hacia el otro lado, `lateral` para tarjetas, tablas y filas, y `protagonista` cuando haya que
señalar partes con `pins`. Para que luzcan, las maquetas llenan entre el 75 % y el 90 % del alto de la pose.

### Montaje y gestos

Con la versión 2 también puedes cambiar la forma de pasar de una maqueta a otra, acercarte a una parte, construir un
dato y destacar unas palabras. Todo es opcional: un paso que no usa estos campos se monta como siempre. Cada
movimiento empieza o termina en una palabra que se oye, y nada se mueve mientras el alumno piensa una respuesta.

Ejemplo abreviado, con las marcas `hoy`, `borde` y `aviso`. La sede deja paso al borde de la red, se subraya lo
importante y el plazo se cuenta a la vista.

```json
{
  "version": 2,
  "scenes": {
    "s05": {
      "model": "sede",
      "beats": [
        {
          "at": "hoy",
          "big": "Una mañana normal",
          "detail": "Nadie sospecha nada",
          "enter": "lado"
        },
        {
          "at": "borde",
          "model": "perimetro",
          "transition": "empuje",
          "big": "Una conexión extraña",
          "detail": "El cortafuegos la corta",
          "motion": "block",
          "emphasis": [{"text": "la corta", "as": "subraya", "word": "corta"}]
        },
        {
          "at": "aviso",
          "word": "Agencia",
          "layout": "datos",
          "big": "El aviso a la Agencia",
          "data": {"kind": "cifra", "from": 0, "to": 72, "unit": "horas", "note": "Desde que se conoce", "word": "setenta"}
        }
      ]
    }
  }
}
```

Las palabras de `data`, `emphasis`, `shots` y `rowCues` se buscan a partir de la marca del paso, dentro de su toma.
`validar` comprueba que estén todas, y también los nombres, las cantidades y los campos incompatibles de estos
controles y de los diagramas. Las medidas, las posiciones y los tiempos reales se comprueban al montar.

| Campo | Qué hace |
| --- | --- |
| `transition` | Cómo entra la maqueta nueva: `fundido` (6 fotogramas, por omisión), `empuje` (la anterior sube y sale mientras la nueva llega desde abajo, 14), `relevo` (la anterior encoge hacia su ancla `foco` y la nueva crece, 14) o `cortina` (una línea cian cruza y la descubre, 16). Termina en la palabra del paso, así que empieza sobre el final del anterior. La maqueta que sale tiene que estar quieta en ese tramo («La maqueta anterior aún se mueve · transición»), y si venía de un acercamiento, haber vuelto al conjunto («El plano anterior no vuelve al conjunto · transición»). Los anillos, rótulos anclados, viajeros y sellos del paso anterior terminan cuando empieza la transición. Solo vale si cambia la maqueta y los dos pasos usan `lateral`, o los dos `protagonista` («Transición sin cambio de maqueta en la misma composición»); tampoco al empezar la escena ni justo después de una pregunta. Si el paso anterior lleva `comparison` o `conversion`, usa el fundido: la maqueta nueva pasaría por encima de sus números. |
| `shots` | Hasta tres planos por paso: `[{"anchor": "router", "zoom": 1.8, "word": "router"}, {"whole": true, "word": "conjunto"}]`. La imagen se acerca al ancla, puede pasar a otra y volver al conjunto con `whole`. Cada movimiento empieza en su palabra y dura 18 fotogramas. `zoom` es obligatorio al ir a un ancla y va de 1,2 a 2,2. Si falta resolución, el error dice el máximo posible («Sin resolución para acercar el plano · router · como mucho 2,00»). La maqueta tiene que estar quieta, así que con acción los planos van después («El plano empieza antes de que la maqueta esté quieta»). El último necesita 18 fotogramas antes de acabar el paso. Solo en `lateral` y `protagonista`, y sin `pins`, `still`, `comparison` ni `conversion`. Un anillo o un sello cuya ancla quede fuera falla con «Ancla fuera del plano». Si el paso no acaba con `whole`, el siguiente entra por corte. |
| `layout: "datos"` y `data` | Un dato a todo el ancho, sin maqueta, con el titular `big` arriba. `data.kind` elige la forma: `cifra`, `barras` o `linea`, que se explican debajo. No admite `motion`, `detail`, `label`, `rows`, `second`, `focus`, `comparison`, `conversion`, `transition`, `shots`, `pins`, `rings`, `travel`, `stamps`, `model`, otro `style` que `normal` ni tarjeta de examen. Con `emphasis` solo puedes destacar palabras del titular. |
| `style: "cifra"` | La misma cifra al lado de la maqueta, en `lateral`. Lleva `data` con `kind: "cifra"` y ocupa el sitio del titular grande; `big` va encima, más pequeño. Debajo cabe una sola línea: `detail` o `note`. |
| `emphasis` | Hasta dos por paso: `[{"text": "diez días", "as": "subraya", "word": "diez"}]`. `as` puede ser `subraya` (una línea crece debajo), `tacha` (una línea coral cruza una idea falsa, que se sigue leyendo), `marca` (un fondo ámbar crece detrás y el texto pasa a tinta oscura) o `recuadra` (un marco se dibuja alrededor). `text` son palabras enteras de un rótulo del paso, que salen una sola vez y en una sola línea; los números de una `cifra` no se pueden destacar. Errores frecuentes: «El texto del énfasis no está en los rótulos del paso», «El texto del énfasis aparece 2 veces en el paso», «El texto del énfasis queda partido en dos líneas», «El énfasis llega antes que su rótulo» y «Énfasis sin tiempo antes de acabar el paso» (necesita cerca de un segundo desde su palabra). |
| `enter` | Cómo entran los rótulos del paso: `sube` (por omisión), `lado` (32 px desde la izquierda) o `escalonada` (cada línea, 4 fotogramas después de la anterior; pide un paso más largo cuantas más líneas haya). No va con `still`. En un paso de `datos` o un diagrama solo mueve el titular. |
| `rowCues` | En `steps` y `times`, la palabra de cada fila: `{"1": "primero", "2": "después"}`. Cada fila aparece cuando se nombra, en vez de salir todas a la vez. Desde la primera fila con palabra, todas las siguientes necesitan la suya («Falta la palabra de la fila 3»). |

Las tres formas de `data`:

| `kind` | Cómo se escribe | Qué se ve |
| --- | --- | --- |
| `cifra` | `{"kind": "cifra", "from": 0, "to": 72, "unit": "horas", "word": "setenta"}`. `from` es 0 si no lo pones. `decimals` (de 0 a 3) y `note` (una línea debajo) son opcionales. | Antes de la palabra, solo el titular. En ella empieza a contar y a los 20 fotogramas se para en el valor exacto. La unidad está siempre a la vista. |
| `barras` | `{"kind": "barras", "unit": "horas", "rows": [{"label": "Antes", "value": 8, "word": "ocho"}, {"label": "Ahora", "value": 2, "word": "dos", "color": "amber"}]}`, con 2 a 5 barras. `color` es `cyan` (por omisión), `amber` o `coral`. | Cada barra crece en su palabra, con el valor en la punta. La escala empieza en cero y la barra mayor marca el ancho. Con `max` lo fijas tú, y se ve cuánto falta. Si una barra mide menos de 6 px, falla: «esa comparación necesita otra imagen». |
| `linea` | `{"kind": "linea", "items": [{"label": "Lo sabemos", "when": "0 h", "word": "sabe", "at": 0}, {"label": "Aviso", "when": "72 h", "word": "aviso", "at": 72}]}`, con 2 a 5 hitos en orden. | Un punto sale hacia cada hito en su palabra, llega 12 fotogramas después y deja la línea pintada. Con `at` en todos, las distancias son proporcionales. Sin `at`, son iguales y se lee «sin escala». Dos palabras muy seguidas fallan con «El punto se queda sin tiempo para llegar». |

Escribe los números sin comillas, sin espacios y con punto decimal (`0.95`, `8760`). En pantalla salen con coma y con
espacio en los miles. En `layout: "datos"`, el primer dato entra como mucho 75 fotogramas después del titular:
con más espera la pantalla parece vacía y el montaje lo rechaza. Una cifra necesita unos 50 fotogramas desde su palabra hasta el final del paso para que dé
tiempo a leerla; si no los tiene, falla con «Entra sin tiempo dentro de su paso».

**Cuándo usar cada uno, y cuándo no.**

- **Transiciones.** `empuje` va bien cuando una cosa lleva a la siguiente, `relevo` cuando una sustituye a otra y
  `cortina` al cambiar de lugar o de asunto. El fundido sigue siendo la opción discreta. No cambies de transición en
  cada paso solo por variar.
- **Planos.** Úsalos cuando la voz nombra una pieza que a 480 px no se distingue bien. Si la pieza ya se ve, basta con
  un anillo. Acaba con `whole` cuando lo que viene después necesite el conjunto.
- **Datos.** Una `cifra` para el número que hay que recordar, `barras` para comparar cantidades de la misma unidad y
  `linea` para plazos. Con dos valores muy distintos, una de las barras apenas se verá: busca otra imagen. Si el
  número no viene de la fuente o del caso, el rótulo dice «supuesto».
- **Énfasis.** Guárdalo para la palabra que decide la idea. Si se subraya todo, nada destaca. `tacha` solo va sobre
  algo falso, y nunca antes de que se dé la respuesta de una pregunta.
- **Entradas y filas.** `escalonada` ayuda a leer un titular con su detalle. `rowCues` encaja cuando la voz enumera; si
  las filas se comentan en conjunto, déjalas salir juntas.

**Cuánto cuesta.** Las transiciones, los datos y los énfasis no añaden poses, solo unos minutos de montaje. `shots` sí
añade render: cada pose que se enseña de cerca se renderiza además al doble de resolución. En la única medición
hecha hasta ahora (`sede`, 8 hilos, 22-12-2026) esa pose tardó 46 s; otra maqueta puede tardar más. La pose queda en caché, así que repetir el montaje no vuelve a costar.

**Gestos para las maquetas nuevas.** [gestos.py](../studio/maquetas/gestos.py) trae hechos los movimientos que más se
repiten. Importa solo los que uses, con `from maquetas.gestos import gesto, cae`. Todos llegan justo al valor final y se
quedan quietos ahí.

| Función | Qué hace |
| --- | --- |
| `gesto(ob, campo, inicio, fin, desde, hasta, previo=.08, pasa=.06)` | Retrocede un poco, va, se pasa y se asienta. Sirve para casi todo: una puerta, una palanca, una ficha. |
| `cadena(n, inicio, cada)` | Reparte el arranque de varias piezas, una detrás de otra. |
| `cae(ob, inicio, fin, desde, hasta)` | Acelera, golpea, se aplasta un poco y se recompone. La pieza debe tener el origen en su base. `golpe(inicio, fin)` da la pose del golpe, para que ahí reaccione otra pieza. |
| `lanza(ob, inicio, fin, desde, hasta, altura)` | Va de un punto a otro en arco. |
| `sacude(ob, inicio, fin, grados)` | Un temblor que se apaga, para un fallo o un golpe. |

El estudio mide cada acción en su primera pose, la del medio y la última. Un salto o un rebote puede llegar más lejos
entre ellas y acabar tapando un rótulo. Si pasa, declara en la maqueta esas poses con un literal, por ejemplo
`EXTREMOS = [12, 31]`, y también se medirán. `picos(inicio, fin)` te dice dónde retrocede y se pasa más un
`gesto`. No añadas `EXTREMOS` ni gestos a una maqueta ya usada en un episodio: habría que renderizar de nuevo todas sus
poses.

La maqueta [balanza](../studio/maquetas/balanza.py) usa los cinco gestos y sirve de modelo. Compara dos cosas que pesan,
con `carga`, `inclina` y `equilibra`. Es solo un fragmento de `beats[]`, y ninguna prueba lo monta:

```jsonc
{
  "at": "comparar",
  "model": "balanza",
  "transition": "relevo",
  "big": "Fallar menos o volver antes",
  "motion": "inclina",
  "enter": "escalonada"
}
```

### Ambición y variedad

El mínimo es NTP: 14 maquetas en 5:18, cada una con su objeto, su color y su gesto. Un vídeo que vuelve una y otra
vez a la misma maqueta se ve repetido aunque cada escena tenga acción. Por eso, **antes de escribir las escenas,
haz el reparto de maquetas**: una fila por idea del guion con el objeto que la cuenta, el gesto que hace, los
detalles que lo hacen creíble y las escenas donde sale. Pasa a las escenas cuando el reparto cumpla los mínimos de maquetas y acciones de esta tabla.

| Qué se pide a cada vídeo (versión 2) | Aviso de `validar` si no se cumple |
| --- | --- |
| Una maqueta distinta por cada 100 palabras de guion, unos 40 s. Son 8 en un vídeo de 5 min y medio y 13 en uno de 9. | «Variedad · pocas maquetas · 7 de 13» |
| Ninguna maqueta en más del 30 % de los pasos. | «Variedad · maqueta demasiado repetida · niveles · 31 de 55 pasos» |
| Acción 3D en al menos el 80 % de los pasos con maqueta. No cuentan los diagramas, los pasos de `datos` ni los pasos `still`. | «Variedad · pocos pasos con acción 3D · 41 de 55» |
| La misma acción desde la misma pose, dos veces como mucho: al explicarla y, si hace falta, en el resumen. Otra etapa (otro `firstPose`) es un gesto nuevo. Lo que mueve una respuesta también cuenta. | «Variedad · acción repetida · obra.firma · 5 veces» |
| Con cuatro cambios de maqueta o más dentro de una misma composición, al menos dos transiciones distintas. Si no pones `transition`, cuenta como `fundido`. | «Variedad · siempre la misma transición · fundido · 14 cambios» |
| `emphasis` en el 40 % de los pasos como mucho. Se cuentan todos, con maqueta o sin ella. | «Variedad · demasiados énfasis · 5 de 9 pasos» |
| Tres recursos distintos por paso como mucho, entre `shots`, `emphasis`, `travel`, `stamps`, `pins` y `rings`. | «Variedad · paso recargado · s02 · inicio · shots, emphasis, travel, rings» |

Los porcentajes de maquetas y acciones se miden desde cuatro pasos con maqueta, y el de énfasis, desde cuatro pasos. Los
episodios ya hechos usan siempre el fundido, así que pueden recibir el aviso de las transiciones: no hay que rehacerlos. Además, al menos la mitad de las maquetas son nuevas o no han salido en los dos vídeos anteriores de la pista. Esto
no lo mide `validar`: anótalo en la ficha. Las maquetas de la biblioteca sirven para el lugar del caso (`sede`,
`portal`, `campus`); la idea que se explica merece su propio objeto.

`validar` también mira cada escena. Avisa con
«Variedad · escena sin acción 3D» cuando una escena explicativa (sin pregunta) no dirige ninguna acción, y en la
versión 2 con «Variedad · escena con una sola composición» cuando todos sus pasos usan la misma. Son avisos y no
detienen la producción, pero no pases al render con ninguno pendiente: corrige el diseño o explica el motivo en la
ficha. Para cada escena:

- **Una metáfora por idea, no por vídeo.** Una maqueta por concepto: cambia de maqueta cuando cambia la pregunta que responde la escena. Con `model`
  en el paso, la escena salta de una a otra (en `categoria-arcedo`: las cinco columnas de niveles, el triaje de urgencias
  para «el síntoma más grave», la obra para «quién valora, quién decide, quién construye»). Toda imagen que no sea el
  caso lo dice en pantalla («imagen · no es el Consorcio»), y un dato del caso dentro de esa imagen lo nombra en el
  detalle («imagen · en el Consorcio, la Unidad de Seguridad»).
- **Alterna composiciones.** `amplia` y `amplia-izquierda` (versión 3) para el gesto principal, `lateral` para las
  tarjetas y las tablas, `protagonista` para señalar partes de la maqueta,
  `doble` para comparar dos estados, `diagrama` para una relación de 2 a 5 piezas y `datos` para una cifra, unas
  barras o un plazo. Lo que no esté en el canon
  lleva «supuesto» en el rótulo, el detalle o la etiqueta.
- **Cambia el punto de vista al volver.** Si una maqueta sale otra vez, enséñala desde otro ángulo: repite `model` en
  el paso y añade `options` con `angle` y `elevation`. Los rótulos anclados y los anillos siguen a la nueva cámara.
  Cada punto de vista es otra tanda de poses que renderizar, así que reserva el cambio para cuando enseñe algo
  nuevo, y comprueba en `maquetas` que el objeto importante no queda tapado.
- **Que la pregunta también se mueva.** Al dar la respuesta, dirige la maqueta con `reveal.motion`: que el gesto
  demuestre por qué es esa la opción correcta.
  Después de la respuesta, da un paso a la trampa (`trap-N`) y otro a la regla (`rule-x`): una escena de
  pregunta sin pasos acaba en «Escena quieta más de 10 s». Si esa marca lleva tarjeta de examen, el paso va en
  `lateral` («Tarjeta de examen solo en lateral»).
- **Divide las acciones en etapas.** Una acción siempre se reproduce hasta su último fotograma dentro del paso, y las
  palabras de `actionCues` solo se buscan en la toma del paso, sin distinguir tildes: «cuando» y «cuándo» son la misma y gana la primera. Si una acción tiene que pararse a mitad (tres bloques
  encendidos de cinco, la torre aún sin sello), pártela en la maqueta: `escalon` y `vaciar`, `nomina` y `categoria`.
  Pídelo al escribir la maqueta, no después.
- **Detalles legibles a 480 px.** Un objeto que explica algo ocupa al menos 1/20 del ancho del cuadro; un sello, una
  ficha o un piloto pequeño necesitan un anillo o un rótulo para leerse.
  El control final lo comprueba: una acción de tres poses o más que a 480 px cambia en menos de la cuarta parte de sus fotogramas falla con
  «Acción congelada · maqueta · f<fotograma>» al final del render (en `categoria-arcedo`, una línea tachada en la
  lista de la obra). Un anillo sobre el ancla, en la palabra que la dispara, lo hace visible y pasa el control. Los
  saltos de una o dos poses antes de una espera no cuentan.

**Detalle de cada maqueta.** Pide esto en el encargo de cada una y compruébalo en `pruebas/` antes de dirigir escenas:

- **Un protagonista claro.** Un objeto grande que se reconoce a 480 px sin leer el rótulo (en NTP, un reloj, un
  candado, una carta) y ocupa al menos la mitad del ancho de la maqueta. Evita el disco lleno de piezas pequeñas
  del mismo tamaño.
- **Tres capas de detalle.** La silueta; las piezas que la explican (puertas, cajones, pantallas, cables, asas); y el
  acabado (cantos, tornillos, juntas, pilotos, letras grabadas, sombras de contacto).
- **Contexto con vida.** Dos o tres elementos secundarios del lugar, como personas, mobiliario, plantas o papeles,
  que no compiten con el protagonista.
- **Color propio.** Además del azul de la marca, un volumen grande en otro color de la paleta (ámbar, coral, marfil o
  menta). Dos maquetas seguidas no comparten silueta ni color dominante. El coral sigue significando fallo o alerta.
- **Tres acciones como mínimo, de gesto completo.** Cada una con preparación, gesto y asiento, y con una reacción
  en otra pieza: cae la ficha y se enciende el piloto, se abre la puerta y la persona entra. Mueve al menos dos
  piezas y cambia algo que se vea a 480 px. Una luz que se enciende sola no cuenta como gesto. Los movimientos de
  `gestos.py` ya traen la preparación y el asiento ([Montaje y gestos](#montaje-y-gestos)).
- **Su propia cámara.** `CAMERA` cambia de giro y elevación de una maqueta a otra. No copies la de la anterior. Lo que
  tenga que mirar a cámara toma el giro de `cfg.get("angle", CAMERA[2])`, para que siga de frente desde otro ángulo.
- **Etapas para repartir el movimiento.** Cada pose dura un fotograma: una acción de 30 poses pasa en un segundo. Divide
  cada acción en tres o cuatro etapas que acaben en reposo, para que `actionCues` las reparta por las palabras de la toma.
- **Un límite de poses.** De 30 a 60 poses por acción y unas 150 por maqueta. El render crece con las poses, así que suma
  las del reparto antes de encargar nada.

**Movimiento que cuenta.** Los viajeros y los sellos de la versión 2 cuentan el guion. No son adorno.

- **Lo que viaja en el guion se ve viajar.** Una petición, un aviso, un contrato o unas carpetas cruzan la pantalla
  con su icono (`document`, `folder`, `key`, `bell`, `person`, `shield`). Si es el protagonista del paso, va en arco
  (`curve`) y con estela (`trail`).
- **Un sello para el veredicto que hay que recordar.** Prohibido, un plazo, «por escrito». Unos diez por vídeo como
  mucho, y nunca para adelantar la respuesta de una pregunta.
- **El color conserva su significado.** Coral es fallo o prohibido, ámbar es aviso o plazo y cian es correcto. Vale
  igual para viajeros y sellos.
- **Mínimo recomendado.** Al menos un viajero o un sello en cada escena explicativa. `validar` no lo mide: anótalo
  en la ficha.

**Producción en paralelo.** Con varias maquetas nuevas, escribe primero un contrato breve a partir del reparto:
nombre de cada maqueta, protagonista, detalles, color dominante, acciones con sus intervalos, anclas, cámara y qué
escenas las usan. Luego:

1. Lanza la voz en segundo plano (`subtitulos --episodio`, que encadena voz, alineación y subtítulos; unos 25 s por toma con Norte en CPU). Mientras corre no
   abras Blender: solo texto, código y diseño. Al terminar, resuelve los avisos de acento antes de dirigir las escenas: cambiar una
   toma mueve los tiempos.
2. Un subagente por maqueta escribe `maquetas/<nombre>.py` y nada más, en tandas de tres o cuatro. Pásale la lista de
   detalle de arriba y una maqueta terminada como ejemplo (`triaje` por las personas, aunque su ficha solo mira a la cámara original; `niveles` por los rebotes). El coordinador registra las acciones y anclas
   en `library.json`, añade la maqueta a `PORCELANA` en `test_models.py` y pasa las pruebas.
3. Un subagente por bloque de escenas escribe su fragmento de diseño con los fotogramas reales de las acciones. El
   coordinador los une en un diseño (`--design`), y otro subagente, de solo lectura, coteja cada rótulo con la
   lección, las fuentes y el canon.
4. Mientras corre la voz, el coordinador reparte el resto en paralelo: un subagente por bloque de escenas, uno para
   las pruebas del motor si se toca, uno para la documentación y, cuando haya fragmentos, uno de solo lectura para la
   exactitud de los rótulos. Cada uno tiene un único archivo o conjunto de archivos propio, y nadie más lo edita.
5. Cuando termina la voz, prueba cada maqueta con `maquetas --ensayo maq-<nombre>` y examina `pruebas/`.
6. Itera `montar --episodio --design <archivo>` (unos 6 s por pase cuando las poses están en caché). Los errores
   nombran el paso y la escena: «Sin sitio para el rótulo · torre · paso «Titular del paso» (inicio)». Corrige el rótulo o el
   ancla que se nombran y repite hasta que pase; después `bocetos`, `previa` y el piloto.

El error «La maqueta tapa un rótulo» se calcula con la extensión de la pose visible en cada fotograma, no con la
unión de toda la tira. Así, una acción que se extiende en otro paso no bloquea este.

## 4. Producir y revisar

Una vez configurado el episodio, la producción habitual del piloto requiere una orden.

```sh
npm run video:studio -- --video <slug> producir
```

Todas las fases calculan sus dependencias. Se puede inspeccionar el trabajo antes de invertir en la versión
de máxima calidad. Sustituye `producir` por la fase que corresponda.

| Fase | Resultado o uso |
| --- | --- |
| `voz`, `alinear`, `subtitulos` | WAV por toma, transcripción de contraste, timbre, [acento](produccion-blender.md#voz) y alertas, cronología, VTT, SRT y texto. |
| `dudas` | Página con solo las tomas que hay que oír y por qué. También sale al terminar `subtitulos`. Ver [Escuchar solo lo dudoso](#escuchar-solo-lo-dudoso). |
| `escuchar` | Copias privadas igualadas a −18 LUFS o al nivel común que evita saturación. Añade `--contra ruta/tomas.json` para una escucha A/B en orden ciego. |
| `maquetas` | Construcción y extremos a media resolución. Examina `pruebas/`. |
| `pases`, `comparar` | Acciones 3D a resolución final. `pases --hitos` solo procesa extremos y centros. `comparar` genera mapas de diferencia. Añade `--todas` para comprobar cada pose o `--proponer` para buscar fondos reutilizables. |
| `montar`, `bocetos` | Planos y textos, comprobación geométrica, muestras del secuenciador. |
| `mezcla` | Voz, música, efectos, mezcla PCM y AAC. En la versión 2 monta antes, porque los efectos automáticos salen del montaje. Solo suena la mezcla en el editable. |
| `previa`, `revisar --previa` | Montaje continuo a 960 × 540 con poses de referencia y el audio definitivo. El visor lo reproduce con subtítulos. |
| `render` | Vídeo 1080p por escena, sin mezclar el sonido. |
| `exportar` | Ensamblado con copia de imagen y audio, capítulos y texto opcional. |
| `editable` | Añade .blend, portada, medios, créditos y ZIP de edición y de estudio. |
| `qa` | Repite el control de archivo, la comprobación de medios y el contraste visual aun con aciertos de caché. |
| `revisar` | Reproduce la copia de estudio extraída sin conexión. Comprueba los subtítulos y los controles de lectura a 800 y 480 px. Añade `--detalle` para guardar también las imágenes de cada subtítulo. |

Para un guion nuevo, examina los bocetos y la previa con sonido antes de producir el máster. Tras aceptar
el piloto, completa su dirección visual y cierra el guion. Repite con `--episodio` en la orden de producción,
la de revisión y las de seguimiento. El episodio usa el guion completo y los límites de su perfil.
Una orden nunca sube el vídeo ni lo incorpora a la aplicación. Para rehacer uno ya subido, sigue
[Corregir un vídeo ya subido](produccion-blender.md#corregir-un-vídeo-ya-subido) y añade `--rehacer <id de YouTube>`.

```sh
npm run video:studio -- --video <slug> estado --resumen
npm run video:studio -- --video <slug> pausa
npm run video:studio -- --video <slug> reanudar
npm run video:studio -- --video <slug> producir --episodio
npm run video:studio -- --video <slug> revisar --episodio
```

Los resultados privados viven en `video/<slug>/out/estudio/piloto/` o `episodio/`. En cada alcance,
`entrega/` contiene MP4, HTML, póster, transcripción, VTT, SRT, ZIP de estudio y ZIP editable.
Abre el HTML junto al MP4 o extrae el ZIP de estudio entero en otra carpeta. La revisión de navegador
es **silenciosa** y comprueba reproducción, textos y controles. Escucha el MP4 completo, las uniones y
la mezcla en altavoz y auriculares. La aceptación de contenido, naturalidad, ritmo y legibilidad es humana.
El comando `revisar` guarda una ficha por ejecución verificada y SHA en
`revision/fichas/<ejecución>-<huella>/ficha-calidad.md`. Extrae las medidas del control del máster
y conserva los informes de esa revisión. Los campos humanos y las fuentes siguen pendientes. Una
nueva reproducción de la misma versión respeta las anotaciones. Es la única ficha de calidad: no escribas otra aparte
ni copies cifras a mano. Quietud, acento, variedad, maquetas y tomas escuchadas salen de los controles. Tras una corrección, repite el
visionado y completa la ficha del nuevo máster. Con controles anteriores a esta función, repite
`qa` y luego `revisar` para crearla.

Consulta `control.json` junto a la reproducción. El bloque `frames.motion` contrasta el movimiento de las
maquetas con los cambios observados en la película a 480 px. La lista `insufficientSignal` señala los
pasos con pocos píxeles útiles o durante una entrada gradual. Fuera de las entradas graduales, el
estudio vuelve a medir esos pares en el máster a 1.920 × 1.080. En `fullResolution`, `verified` indica
movimiento comprobado y `samePose` una coincidencia en las guías de luminancia. Revisa las coincidencias
y las dudas restantes a tamaño completo. Una pose puede repetir exactamente la anterior entre dos
acciones. El análisis separa las esperas previstas de los movimientos y busca el cambio en la zona
que debe moverse, aunque aparezca un título en otra parte. Comprueba también el instante en que cambia
cada cifra del contador. Las comprobaciones de contraste y cobertura del texto no reconocen su significado.

Con `revisar --detalle` el estudio crea `revision/lecturas/<huella>/index.html`. Abre el índice que
indica la consola o el enlace de la ficha generada con esa opción. Puedes saltar a cada escena o al
bloque con mayor velocidad de lectura. Cada fila une el texto y su intervalo con las capturas del
mismo fotograma a 480 y 800 px. Haz clic para abrir una captura a tamaño natural. El estudio verifica
las imágenes copiadas y conserva el índice si una revisión posterior produce otras capturas.
El visionado completo permite comprobar además las entradas, las pausas y los cambios de plano.

Abre `revision/comparar.html` para revisar la apertura, la acción, la explicación densa, las preguntas y
el cierre. La página busca los archivos locales de NTP y coteja sus huellas con el registro de entrega.
Si faltan o han cambiado, ofrece el enlace a la referencia publicada. Enlaza las escuchas que corresponden
a las tomas de la copia revisada. Guarda la carpeta en privado y conserva la estructura de directorios.
La comparación no se distribuye con el material del alumno.

Con `revisar --detalle` y una referencia local verificada, el navegador también guarda parejas
`par-480-01.png`, `par-800-01.png` y sucesivas. El encabezado identifica el vídeo y el reloj de cada
captura. `reproduccion.json` conserva los tiempos de ambos archivos en `comparison.samples`.
Los botones reproducen la explicación desde su inicio. Las capturas estáticas esperan a que se
vea la última cifra cuando el paso tiene marcas de entrada.

En **Escucha por pistas** prueba `Voz`, `Mezcla` y `AAC` en la misma sección. Cada botón vuelve al
inicio del pasaje. Al pasar a otra pista se detiene la anterior. `Esc` interrumpe la escucha.
Los botones reproducen la voz nivelada del montaje, la mezcla WAV y el audio del propio MP4,
respectivamente. Usa un volumen común para juzgar el cambio. Aquí se conservan los niveles reales
del programa. Para comparar dos interpretaciones de la misma frase a igual sonoridad usa `escuchar`.

El control busca dos ventanas de tres segundos dentro de las tomas de Norte. La comparación de
sonoridad usa la voz mono en ambos canales y descarta las ventanas con más del 24 % de bloques
de 50 ms por debajo del umbral de actividad. En tomas breves acorta la ventana y, si falta evidencia,
omite los extremos. También incluye la primera transición, las cuentas de respuesta y el cierre.
Anota la escucha de cada sección en la tabla de la ficha. Para controles anteriores sin este apartado,
repite `qa` y `revisar`.

### Orden de un episodio nuevo

Lo caro son las poses y la voz: varias horas cada una. Lo que puede obligar a repetirlas se comprueba antes.
Todas estas órdenes llevan `--episodio`; las de Python, no.

| Paso | Orden | Qué se mira |
| --- | --- | --- |
| 1 | `validar`, `preparar`, `maquetas` | El diseño y las maquetas. |
| 2 | `python -X utf8 video/engine/studio/roces.py <slug> [maqueta ...]` | Piezas enrasadas. |
| 3 | `pases --hitos` | Tres imágenes finales de cada acción. Míralas todas: `pases` las aprovecha. |
| 4 | `python -X utf8 video/engine/studio/seco.py <slug> [s04 ...]` | Las escenas con una voz simulada, rápida, lenta e irregular. |
| 5 | `python -X utf8 video/engine/studio/turnos.py <slug>` | La voz y el resto de las poses. Al terminar la voz, la persona escucha `dudas/index.html`. |
| 6 | `seco.py` otra vez, con las tomas hechas | Con duraciones reales, antes de montar. |
| 7 | Piloto, `producir`, `revisar --detalle` | El vídeo en movimiento y con sonido. |

**Piezas enrasadas.** Si dos piezas tienen una cara en el mismo plano y se pisan, Cycles deja manchas oscuras
que las pruebas no siempre enseñan. `roces.py` abre los modelos ya construidos, tarda alrededor de medio minuto
por maqueta y dice qué piezas se pisan y en qué poses. También cuenta las que tapa otra pieza: corrige solo las
que se ven. Separa las caras 3 o 4 mm o haz la pieza con un solo contorno.

**Corregir una maqueta** obliga a repetir todas sus poses. Junta los arreglos de todas y reanuda una sola vez.

**Solo las poses que se usan.** `pases` calcula todas las acciones de cada maqueta, también las que el episodio
no enseña. Sirve para adelantar mientras no hay voz. Con la voz terminada, sáltatela: `previa` y `producir` piden
solo las poses del montaje. Si `pases` está a medias, páusala y usa `reanudar previa` y `reanudar producir`: aprovechan
las que ya están. En `remoto-arcedo` sobraban 293 de 2.414, todas de tres maquetas de biblioteca.

**Turnos.** La voz y las poses se hacen de una en una. `turnos.py` saca primero los hitos, da paso a la voz
cuando hay sitio de sobra y vuelve a las poses cuando no. Si la voz se para por falta de memoria, pierde el
lote en curso; por eso espera más y pide más margen antes de cada nuevo intento. No cierra programas
ajenos. `--voz-desde 22:00` reserva la voz para una hora tranquila y `--horas` limita la espera. El detalle
queda en `video/<slug>/out/turnos-<fase>.log`.

Lo que más cuenta es tener el equipo libre: con otros programas pesados abiertos, una pose pasa de unos
segundos a más de un minuto y la voz puede no caber. Pide a la persona que cierre lo que pueda antes de
empezar. Mientras trabaja, no abras otro Blender ni pases pruebas largas. Leer, escribir y mirar imágenes ya
hechas no molesta.

No dejes audios ni vídeos sueltos en `video/<slug>/out/`: el estudio los toma por un episodio ya grabado y se
detiene con «Producción protegida», que nombra el archivo. Para una escucha usa el nombre `escucha-….mp3` o
`escucha-….wav`; nunca se lo pongas a una grabación.

### Escuchar solo lo dudoso

Cuando termina la voz, el estudio deja `video/<slug>/out/estudio/episodio/dudas/index.html`. Trae solo las tomas con algún
aviso, dice qué ha notado en cada una y salta al segundo que hay que oír. Las que no se pudieron medir van
aparte, al final. La persona pulsa «Vale» o «Repetir», copia las respuestas y las pega en la conversación.

```sh
npm run video:studio -- --video <slug> dudas --episodio --respuestas respuestas.txt
```

Guarda en ese archivo el texto tal como lo ha pegado. Las respuestas quedan en `escucha.json`, cada una unida a la
huella de la toma que se oyó: si la toma cambia, vuelve a salir. Las que tienen «vale» ya no se piden, permiten seguir
aunque el control de acento avise y constan en la ficha. Para las de «repetir», cambia la semilla y lanza `subtitulos`: la
página pedirá solo las nuevas. **Nunca escribas una respuesta que no haya dado una persona.**

Pide esta escucha antes del render, mientras salen las poses. Oír las tomas dudosas no sustituye a ver el vídeo entero.

**Voz antes que imagen.** Cuando la voz termine, y antes de gastar horas en el resto de las poses, lee los avisos
«Acento» y «Escucha» de `turnos-voz.log`. Los primeros se corrigen siempre. Los segundos dicen la toma, la palabra y el segundo
que alguien debe oír: ces o zetas dudosas y eses finales flojas. Están también en la página. Si no se puede escuchar pronto, prueba otra semilla.

## 5. Corregir sin rehacer

| Cambio | Qué revisar y qué se conserva |
| --- | --- |
| Una frase | Cambia el guion, su lectura `[visible\|hablado]`, el léxico del episodio o `takes.<id>.spoken`. Para otra interpretación ajusta solo `seed`. Usa `voz --take <id>` y `alinear --take <id>`. Se conservan las demás tomas. |
| Acento | `acento.json` nombra la palabra y el segundo. Cambia `seed` en esa toma; si fallan varias con la misma emoción, el problema es el ejemplo. Lo dudoso sale en `doubtful` y `weak`: no detiene nada, pero se escucha ese segundo o se prueba otra semilla. Si alguien la ha oído y está bien, guarda su «vale» con `dudas --respuestas`. |
| Respiración confirmada | `breath` contiene ternas de segundo inicial, final y atenuación en dB de la toma cruda. Se aplican rampas suaves sin recortar tiempo. `tempo` acepta 0,858–1. Escucha el resultado en contexto. |
| Subtítulos | `captionBreaks` enumera todos los bloques de esa toma. Usa `\n` para un salto dentro de un bloque. El texto y el orden deben coincidir. Se conserva la imagen y el AAC. |
| Rótulo | Edita un paso y prueba `bocetos --scene <id>` (deja en la carpeta solo los de esa escena) o `render --scene <id>`. Reutiliza las poses y las otras escenas si coinciden sus tiempos y capas. |
| Música | Ajusta `music` o `mix.musicDb` y vuelve a producir. No se vuelven a renderizar las escenas. |

`voz --take <id>` genera `parciales/tomas/<id>/<id>.wav`. `render --scene <id>` guarda el vídeo sin
sonido en `parciales/escenas/<id>/<id>-imagen.mp4`. Para ver una escena con sonido y subtítulos, ejecuta
`previa --scene <id>` y `revisar --previa --scene <id>`. Vuelve a ejecutar `producir` con el mismo diseño
para integrar las correcciones. Una variación de duración desplaza capítulos y subtítulos posteriores.
Solo exige recalcular la imagen de las escenas cuyos elementos o tiempos internos cambien.
Las variantes `spoken` aparecen en el desglose y en la revisión de dicción aunque coincidan con el audio
reconocido. Se conservan las marcas del texto original al alinear. El léxico del episodio tiene prioridad
sobre [el común](../studio/lexicon.json). En `diccion.json`, `adjustedStarts` conserva las marcas
originales y los inicios ajustados sobre el WAV de una toma. Comprueba en contexto las pausas
y las palabras afectadas, sobre todo si activan un rótulo. Whisper puede escribir
«2.000» donde la voz dice «dos mil». Revisa `diccion.json`, las palabras sin duración, las discrepancias,
la energía de las sibilantes y respiraciones, los niveles y la similitud con Norte. El reconocimiento no
certifica una pronunciación.

## 6. Recursos y recuperación

El proceso de Node adquiere `heavy-lock` para toda la operación. Los hijos de Blender, Python y FFmpeg
se ejecutan por fases. No inicies otro render manual ni desactives la exclusión. En Windows trabajan con
prioridad reducida. `--threads N` y `--batch N` establecen techos. El presupuesto usa núcleos físicos,
procesadores lógicos, carga y memoria disponible. Reserva memoria adicional para Windows y al menos
1 GiB de disco además de la estimación de la fase. Una petición de pausa se aplica en un punto seguro,
por ejemplo al terminar una pose, un lote o una escena. Algunos procesos externos tardan hasta el final
de la unidad en devolver el control. Nunca se cierra una aplicación ajena.

Para Cycles se vuelve a medir el presupuesto al despachar cada grupo de poses. Si solo queda un hilo
en un equipo de varios núcleos, se realiza un pase y se comprueba de nuevo. Con más holgura el proceso
conserva los datos de escena durante hasta 32 poses. Solo se reduce la prioridad de procesos propios y se
restaura cuando vuelve a haber margen. EEVEE es la excepción: conserva su prioridad, por debajo de la normal.
Espera a la gráfica y casi no usa el procesador, pero con la prioridad mínima y el equipo lleno no le toca
turno y el cálculo se para (20 minutos sin una sola pose en `remoto-arcedo`, 30-12-2026). El visor espera a tener 1.536 MiB libres en Windows.

Antes de calcular las poses, `estados.py` guarda una huella de cada fotograma de la maqueta: la posición,
la escala y la visibilidad de cada objeto. Si dos poses tienen la misma huella y el mismo recorte, Cycles
calcula solo la primera y la otra recibe una copia de su PNG, con `sameAs` en el recibo. La semilla es
fija, así que la imagen es la misma. Si la maqueta anima otra cosa (materiales, luces, cámara,
modificadores o canales que la huella no ve), el registro anota el motivo y se calculan todas las poses.
La medición de tiempos al comparar calcula siempre cada pose.

Las maquetas limpian el ruido con OpenImageDenoise en calidad «equilibrada». En este equipo la
limpieza ocupaba unas cuatro quintas partes de cada pose. Frente a la calidad alta, el modo equilibrado
ahorró entre un 35 y un 45 % por pose. Las diferencias medidas fueron de 45 a 47 dB de PSNR, sin cambio
visible a ×3 ni en los rótulos (campus-arcedo, 17-12-2026). Más hilos o dos procesos de Blender a la vez
resultaron más lentos en este portátil, porque su potencia está limitada. Este ajuste cambia la huella
de todas las maquetas. Los perfiles de `regions.json` calibrados con la calidad alta dejan de coincidir,
así que esas maquetas renderizan el cuadro entero hasta que vuelvas a calibrarlas con `comparar`.

Ante ocho muestras consecutivas por debajo de 512 MiB durante los pases, el motor permite que
Cycles termine la pose y cierre su proceso. Comprueba los recursos antes de lanzar el siguiente grupo
desde la primera pose pendiente. Se admiten hasta dos recuperaciones de memoria por orden. La columna
`memoryYields` del estado registra esta intervención. Si la presión se repite, no hay espacio en disco
o se pide una pausa manual, el trabajo se detiene. Son motivos independientes.

Conserva el mismo perfil de hilos y tamaño de lote al corregir una frase. La voz depende de los cálculos
de ONNX y una modificación puede cambiar el sonido y la duración, aun con la misma semilla. La política
normal en este equipo usa cuatro hilos y lotes de hasta cuatro tomas. Si no caben el modelo y la reserva,
el proceso lo dice («Esperando recursos»), espera hasta cinco minutos y queda en pausa. Si falta sitio
para la voz, usa [`turnos.py`](#orden-de-un-episodio-nuevo) o adelanta los pases con `reanudar pases`: piden menos memoria y no la necesitan. En caso de presión sostenida
de memoria o menos de 1 GiB libre en disco, también solicita una pausa. El código de salida 75 identifica
la pausa. Comprueba `estado` antes de reanudar. Las unidades sin recibo válido se recalculan.

En otra consola usa `estado --resumen`. Resume el avance por fases, la operación en curso, la
velocidad y las estimaciones restantes, junto con la CPU, la memoria y el disco. Distingue las fases
terminadas del progreso de la operación. El coste de cada fase depende de la caché y la carga del equipo.
Omite `--resumen` para recibir los campos completos en JSON. Repite el alcance y `--ensayo`, si
corresponden. Cuando otra orden ocupa el equipo, el estado del último trabajo puede seguir visible.

Consulta `estado.json` y `logs/<ejecución>/`. `unitsPerSecond` y `operationRemaining` describen la tarea
en curso. Cycles cuenta las poses por segundo y estima lo que queda ponderando la superficie de
cada pase pendiente, con un 4 % de coste fijo por pose. Los fondos cuentan como un cuadro entero. `stageRemaining` estima la
fase y `etaSeconds` el conjunto según la última ejecución completa de la misma orden y configuración
en esa carpeta, descontando la espera de recursos. Se distinguen, por ejemplo, los renders completos
y los que emplean regiones. Los tiempos están en segundos y pueden ser nulos durante una espera o
si falta historial. La carga, la iluminación y la caché pueden cambiar mucho el tiempo real.
La RAM es la suma muestreada de los procesos de cálculo. La variación de espacio libre del volumen
puede incluir otras aplicaciones. La cola, la espera por recursos y el cálculo se registran por separado.
El bloque `utilization` resume las lecturas del equipo y de cada fase. Muestra cuántas muestras hubo,
la carga media propia y externa y el porcentaje de intervalos con al menos un 75 % de CPU externa.
Se estima la carga externa por diferencia. No identifica qué otras aplicaciones están activas.
Los intervalos muy cortos pueden no tener muestras.

Si transcurren más de 30 segundos sin observación, `sampleGapSeconds` conserva la mayor laguna.
Se mantiene el tiempo de reloj. El estudio deja de estimar el resto de esa fase, conserva el historial
anterior y señala el problema en `estado --resumen`. El informe rechaza el ensayo afectado. También
descarta registros de más de un minuto con menos de una lectura por cada tres segundos en promedio.
Para volver a medir usa otro nombre de ensayo. La entrega y sus recibos siguen disponibles.

- `reanudar` recupera la solicitud, vuelve a leer las fuentes y comprueba las huellas. Mientras dura una pausa, las demás
  fases no arrancan. `reanudar <fase>` la levanta para hacer antes otra (por ejemplo, `reanudar voz` con los pases a
  medias). Conserva el diseño, los hilos y el tamaño de lote de la orden pausada, no su escena ni su toma. Al terminar
  bien, la orden pausada vuelve a quedar pendiente y `reanudar` la continúa con lo ya terminado. Repite `--ensayo` o
  `--episodio` si el trabajo los llevaba. Si la máquina tiene poca memoria, espera a que vuelva a estar
  disponible. No borres el candado de una sesión activa. Un lanzador nuevo espera también a los hijos
  supervivientes registrados para la sesión anterior. Las recuperaciones de un candado abandonado
  se hacen por turnos. Si Windows deniega el acceso de forma persistente, el motor informa del fallo.
- Una tarea escribe primero un archivo parcial. Solo un resultado con recibo, versión compatible, tamaño,
  dependencias y SHA-256 válidos puede reutilizarse. Las salidas dañadas se reconstruyen en otra parte y
  se instalan de forma atómica. Para recalcular las huellas de todos los modelos usa `STUDIO_REHASH=1`.
- La revisión técnica necesita el cierre correcto de la ejecución y las copias verificadas del control,
  las tomas y la dicción. Si se perdieron, `producir` repite la verificación. Si solo se perdió la
  copia extraída del visor, vuelve a extraerla del ZIP y verifica sus huellas. `qa` siempre repite
  la comprobación completa y guarda la nueva evidencia.
- `cache/` bajo `out/estudio/` sirve al piloto y al episodio. `video/engine/.cache/` comparte la referencia
  procesada, las proyecciones de vocabulario, los pases 3D y el análisis musical. Conserva todo este material
  fuera de Git. Los modelos y las voces privadas quedan también fuera de los ZIP de entrega.
- `--sin-recorte` fuerza poses de cuadro completo. `--vse` exporta todo el montaje en Blender.
  `--compacto` guarda imágenes del secuenciador cuando cambia un elemento y reconstruye los intervalos
  estáticos a 30 fps en FFmpeg. En [el ensayo de montaje](resultados-estudio.md#montaje-de-las-tres-escenas)
  adelantó la pregunta y retrasó la apertura. Las escrituras de disco aumentaron. El secuenciador
  nativo es la opción normal. Compara en el mismo equipo, sobre todo con pausas largas.
- En la salida nativa se encargan hasta tres escenas por sesión de Blender. El estudio vuelve a
  comprobar los recursos entre sesiones. Para el máster, si quedan menos de 3.200 MiB disponibles,
  el límite de caché del secuenciador baja de 640 a 256 MiB. La reserva de la tarea baja de 2.160
  a 1.824 MiB, además del margen de 768 MiB para otras aplicaciones. Si falta memoria, el estudio
  espera. En `tasks.jsonl`, busca `presupuesto-vse` para saber qué perfil se utilizó. La resolución,
  el muestreo de Cycles y los ajustes de vídeo se conservan.

### Elegir el motor de imagen

Cycles es el motor por omisión. Un episodio puede usar EEVEE si su `video.json` lleva `"renderer": "eevee"`; el otro
valor válido es `"cycles"`. El motor vale para el episodio entero: no se mezclan los dos en un mismo vídeo ni se
cambia en uno ya producido.

- EEVEE trabaja con la tarjeta gráfica integrada, a través de OpenGL. Con Vulkan se queda colgado en este equipo.
- Lleva activados los reflejos por trazado de rayos en pantalla y 64 muestras por imagen (16 en las pruebas a menor
  resolución). La luz queda muy cerca de la de Cycles. Las sombras de contacto son más suaves y el suelo puede tener
  algo de grano.
- Cada arranque prepara los materiales durante cerca de un minuto. Por eso Blender sigue abierto hasta 400 poses, en
  lugar de 32.
- Calcula siempre el cuadro entero: no usa los recortes de `regions.json`. Reserva unos 800 MiB más que Cycles.
- Sus imágenes y sus tiempos se guardan aparte de los de Cycles, así que probar un motor no invalida lo hecho con el otro.
- `comparar` sigue usando Cycles.

Medido el 30-12-2026 con la maqueta `tubo` y el equipo libre: 15,4 s por pose con Cycles y 5,3 s con EEVEE, en las mismas
poses. Con el equipo ocupado por otros programas, 32 s y 10 s. En un episodio entero la ventaja es menor: `remoto-arcedo` fue a 6,1 s por
pose sin contar una tanda atascada, y los cuatro episodios anteriores con Cycles, a 12,6 s de media (arranques incluidos).

### Calibrar una nueva animación

1. Elige la escena y abre sus extremos con `maquetas --scene <id>`. Verifica encuadre, sombras y función
   de cada movimiento. Un perfil de cámara sin calibrar renderiza siempre el cuadro entero.
2. Usa `comparar --scene <id> --proponer` para renderizar la referencia a resolución final y estudiar
   todas las poses. En `comparacion/candidatas.json`, `models` identifica cada maqueta por su huella exacta.
   En `windows` cada fila contiene la primera y la última pose del
   intervalo, la pose de fondo y los límites izquierdo, inferior, derecho y superior entre 0 y 1. Los ejes
   son los de la región de Blender. Las poses originales no se modifican. `relativeArea` es la fracción
   estimada de superficie nueva. No mide tiempo ahorrado.
3. Inspecciona la propuesta. El algoritmo compara también la transparencia, reserva margen para el filtro
   y cuenta el coste de cada fondo completo. La iluminación indirecta y el reductor de ruido pueden
   comportarse de forma distinta al renderizar un borde. La simulación no habilita recortes por sí sola.
4. Prueba la propuesta con `comparar --scene <id> --regiones <ruta-a-candidatas.json>` en el mismo
   ensayo privado. Se verifican la versión de la maqueta, los intervalos, el fondo y los límites.
   El motor compara todas las poses reales y solo admite perfiles de prueba en esta fase. Revisa
   `comparacion/comparacion.json` y los PNG `-x6`. El control señala pares con PSNR inferior a 47,5 dB
   o más de un 0,001 % de píxeles con desvío superior a 32 niveles. Son avisos de este estudio.
   Examina también los límites entre ventanas y el movimiento a velocidad normal. Si hay saltos, pérdidas
   o una región sin verificar, usa `--sin-recorte` y revisa el diseño.
5. Tras comprobar el resultado, integra solo las entradas validadas en [regions.json](../studio/regions.json).
   No cambies la huella a mano para adaptar un perfil antiguo. Vuelve a verificar con `comparar --todas`.
   Las maquetas de otra versión de Blender o con geometría, materiales o cámara distintos necesitan su
   propia calibración. Mientras tanto se usa el cuadro completo.

## 7. Pruebas y mediciones

`npm run video:studio:test` agrupa las pruebas específicas y usa el mismo intérprete que el estudio.
Para cubrir también el motor anterior, la tipificación y la web, ejecuta las suites completas.

```sh
node --test "video/engine/scripts/lib/*.test.mjs"
python -B -m unittest discover -s video/engine/studio -p "test_*.py"
python -B -m unittest discover -s video/engine/scripts -p "test_*.py"
npm run video:check
npm run check
```

Usa el Python del entorno preparado. Los ensayos de regresión no necesitan voces privadas ni arrancar
Blender. La prueba de las tres pistas usa fuentes reales y tiempos artificiales. No acredita la sincronía
de una grabación. Para medir el ciclo completo ejecuta en carpetas nuevas y alterna el orden de las parejas.

```sh
npm run video:bench -- --video <slug> --ensayo control-1 --sin-recorte --vse --threads 7 --batch 4
npm run video:bench -- --video <slug> --ensayo estudio-1 --threads 7 --batch 4
```

Cada orden mide una ejecución sin resultados previos y una repetición caliente. Usa `--calientes 2` para
dos repeticiones, `--fase voz` para aislar síntesis, o `--fase render` para medir la cadena de imagen.
Para simular **otro episodio** con recursos del estudio ya preparados, usa un tercer ensayo nuevo con
`--biblioteca`. Empieza sin tomas, montaje ni máster del episodio. Puede reutilizar el análisis de música,
la referencia, las proyecciones y las maquetas y poses comunes. El registro distingue este caso de la
caché totalmente aislada. Úsalo también en un ensayo para **ver** un cambio de diseño: sin `--biblioteca`
se vuelven a renderizar todas las poses, incluidas las ya hechas, y eso puede costar más de una hora. El sistema operativo puede mantener archivos y modelos en memoria en ambos casos.
La salida `out/estudio/ensayos/<nombre>/mediciones.json` contiene tiempos, hardware, memoria, huellas,
escenas, pases y resultados técnicos. No borres una caché de producción para medir. Mantén el mismo
guion, diseño, voz y criterios de aceptación. Compara cada operación con su equivalente y declara
si cambian la carga, los hilos efectivos, los modelos, la duración o las imágenes.

Para comparar ensayos ya terminados indica los nombres separados por comas. La orden lee los informes
privados y escribe Markdown en la consola. No vuelve a producir el vídeo.

```sh
npm run --silent video:bench -- --video <slug> --informe control-1,estudio-1,estudio-2,control-2
```

El cálculo agrupa por caché, render, montaje, hilos y lote. La primera configuración es la referencia.
El informe muestra la mediana de tiempo neto, la cola, la espera por recursos, las fases y los picos
observados. También indica la media, los extremos y el tiempo ahorrado por primera ejecución frente a
la referencia. Una cifra negativa indica tiempo adicional. Quedan fuera del promedio las vueltas en
caliente. Para calcular la aceleración y el ahorro hacen falta dos primeras ejecuciones por grupo
como mínimo, con iguales versiones registradas de las herramientas, tomas y cronología. Asegúrate de
que el equipo, las versiones y los criterios visuales son comparables. Los ensayos con pausa quedan
fuera de la tabla. Consulta sus registros de fase para estudiar la recuperación.

Para medir el coste de cada corrección sobre un ensayo terminado, usa
[`--cambio` y los diseños de prueba](resultados-estudio.md#ensayos-de-corrección). La orden comprueba
las pistas del MP4 y la restauración del máster original. El [balance del piloto](balance-piloto.md)
distingue el tiempo de producción, el de revisión y las intervenciones manuales.
