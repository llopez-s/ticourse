# Movimiento 2D en el estudio Blender · plan de implementación

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Objetivo:** que el estudio local mueva las escenas por defecto y ofrezca vocabulario 2D (anclas, viajeros, diagramas,
composiciones, transiciones, imagen en la respuesta, sonido automático y revisión de la quietud) sin más poses de Cycles
que las de los viajeros.

**Arquitectura:**
- `layout.py` construye un guion de tiras por escena (`Board`) y `vse.py` lo convierte en tiras del secuenciador.
- Todo lo nuevo son **claves de transformación** en esas tiras (`keys`), con una curva de suavizado que Python y Blender
  calculan igual.
- Las anclas se proyectan **en Python puro**: la cámara es ortográfica y su fórmula está en `props.camera`, así que no
  hace falta tocar `cycles.py` ni `models.py`, que entran en la clave de caché de todas las maquetas.
- Todo se activa con `"version": 2` en el diseño del episodio. La versión 1 monta exactamente igual que hoy.

**Tecnología:** Python 3.12 (numpy, Pillow), Blender 5.3 (VSE), Node 22 (`scripts/lib/studio.mjs`), `unittest` y `node --test`.

**Spec:** `docs/superpowers/specs/2026-12-17-estudio-movimiento-2d-design.md`. Léela entera antes de empezar: este plan
remite a sus secciones con «§».

## Restricciones globales

- Sin poses nuevas de Cycles salvo una por imagen de viajero (spec §3). No se tocan `cycles.py`, `models.py` ni
  `props.py`. Las anclas solo cambian `maquetas/campus.py` y `maquetas/leafspine.py`, lo que supone una única
  reconstrucción de esas dos maquetas, aceptada.
- Un diseño con `version: 1` produce el mismo `montaje.json` byte a byte (spec §12).
- Texto ≥ 32 px (≥ 48 px en datos clave), contraste ≥ 4,5, cajas dentro de x 40-1880 e y 24-870 **en todos los
  fotogramas de un movimiento**.
- Entre `from` y `answerAt` de una pregunta no cambia nada salvo los papeles `count` y `timer`: ni claves, ni `pin`, ni
  `ring`, ni pose, ni efectos automáticos.
- Suavizado: `ease(t) = (1 - cos(pi*t)) / 2`. En Blender es la interpolación `SINE` con `EASE_IN_OUT`.
- Duraciones:
  - `slide`: 8-12 fotogramas, con un desplazamiento de 24-40 px;
  - `exit`: 6-8 fotogramas;
  - transición de composición: 12-15;
  - `ring`: 12-15;
  - acercamiento: ×1,08 por cada 300 fotogramas de espera;
  - escala de una tira de maqueta ≤ 1,0.
- Quietud: fallo con más de 300 fotogramas entre cambios y aviso desde 240. Quedan exentas las preguntas (`from` a
  `answerAt`) y los pasos con `still: true`, que exigen `stillWhy`.
- Efectos automáticos: como máximo uno cada 120 fotogramas y 6 por cada 1.800. Solo sonidos de `sfx/sfx.json`. Ceden
  ante un efecto de `narration.json` que caiga a menos de 120 fotogramas.
- Textos de interfaz y mensajes de error en español; comentarios de código en inglés.
- Nunca subir, publicar ni tocar episodios grabados, aprobados o publicados. Commits en la rama de trabajo; nada de push
  ni merge sin pedírselo a Lidia.

## Puntos que más pueden fallar

1. **Un movimiento que sale bien en los extremos pero, a medio camino, invade la banda de subtítulos o sale del
   escenario.** Debe fallar. Prueba: `test_keys.test_validate_rejects_midway_overflow` (tarea 3).
2. **Una espera de 60 s.** El acercamiento se detiene en escala 1,0 y no sigue creciendo. Prueba:
   `test_default_motion.test_push_clamps_at_native_resolution` (tarea 5).
3. **Dos pasos con la misma maqueta y una pregunta entre ellos.** La tira continua se corta en la pregunta y la pregunta
   queda sin maqueta. Prueba: `test_default_motion.test_continuous_strip_breaks_at_question` (tarea 5).
4. **Un `pin` sobre un ancla junto al borde, sin sitio.** El validador da un error claro con el nombre del ancla, sin
   recortar el rótulo. Prueba: `test_anchors.test_pin_without_room_names_anchor` (tarea 8).
5. **Un efecto automático que cae en la cuenta atrás o junto a uno dirigido.** Se descarta en silencio y se anota en el
   informe. Prueba: `test_auto_sfx.test_drops_inside_countdown_and_near_directed` (tarea 12).

---

**Pruebas.** Desde la raíz del repositorio, con el intérprete del estudio (`$STUDIO_PYTHON`, ver
`video/engine/docs/estudio-local.md` §2):

```sh
"$STUDIO_PYTHON" -B -m unittest discover -s video/engine/studio -p "test_*.py"
node --test video/engine/scripts/lib/studio.test.mjs
```

**Orden y paralelismo.**
- 1 → 2 → 3 → 4 → 5 → 6 van en serie.
- Las tareas 7, 12 y 13 dependen solo de la 1 y pueden ir en paralelo.
- La 8 necesita la 3 y la 7. La 9, la 10 y la 11 necesitan la 5.
- La 14 y la 15 van al final.

### Tarea 1: Versión 2 del diseño y montaje de referencia de la versión 1

**Archivos:**
- Modificar `video/engine/scripts/lib/studio.mjs` (`plan()`, línea con `design.version === 1`).
- Modificar `video/engine/studio/layout.py` (`scene_score`, `composition`).
- Crear `video/engine/studio/fixtures/montaje-v1.json` y `video/engine/studio/test_compat.py`.
- Prueba en `video/engine/scripts/lib/studio.test.mjs`.

**Interfaces:**
- Produce:
  - `plan()` acepta `design.version` 1 o 2 y devuelve `designVersion: 1|2` y `autoSfx: boolean` (por defecto `true`).
  - Firma nueva: `scene_score(artwork, sc, tl, assets, track, order, version=1)`.
  - `composition(job, …)` pasa `job.cfg.get("designVersion", 1)`.

- [ ] **Paso 1.** Antes de tocar `layout.py`, escribe en `test_compat.py` la función `build_reference_scores()`. Debe
  reutilizar las escenas sintéticas de `test_visual.py`: escena automática, escena con pregunta, `formula`, `steps`,
  `levers` y `comparison`, con `assets` falsos como allí. Genera con ella `fixtures/montaje-v1.json` (JSON ordenado,
  `indent=1`). Añade `test_v1_score_is_byte_identical`, que vuelve a construir y compara la cadena JSON.
- [ ] **Paso 2.** Ejecuta las pruebas. Deben pasar: es el estado de partida.
- [ ] **Paso 3.** Añade a `studio.test.mjs`:
  - `plan acepta version 2 y la expone`: con `design.version = 2`, `plan(...).designVersion === 2`.
  - `plan rechaza version 3`: lanza «El plan de planos no corresponde al guion».
- [ ] **Paso 4.** Haz los cambios en `plan()` y en la firma de `scene_score`, que aún no usa `version`. Ejecuta las dos
  baterías: todo debe pasar.
- [ ] **Paso 5.** Commit: `feat(estudio): versión 2 del diseño y montaje de referencia v1`.

### Tarea 2: Claves de transformación con suavizado

**Archivos:**
- Crear `video/engine/studio/keys.py` y `video/engine/studio/test_keys.py`.
- Modificar `video/engine/studio/layout.py` (`Board.put`), `video/engine/studio/vse.py` (`animate`, `regular`) y
  `video/engine/studio/compact.py` (`changes`, `compressed`).

**Interfaces:**
- Produce:
  - `ease(t: float) -> float`.
  - `sample(row: dict, frame: int) -> tuple[float, float, float, float]`: devuelve `(x, y, scale, alpha)` en el
    fotograma local de la escena. Fuera del tramo con claves mantiene el valor de la clave más cercana. Sin `keys`
    devuelve `(row["x"], row["y"], row.get("scale", 1), 1)`.
  - `keyed_frames(row) -> range`: los fotogramas cubiertos por las claves.
  - `Board.put(..., keys=None)`: `keys` es una lista de `[frame, x, y, scale, alpha]` en fotogramas locales,
    estrictamente crecientes y dentro de `[a, b)`. Es incompatible con `grow`.
  - `regular(scene, eased: frozenset[str])`: deja `LINEAR` en todas las curvas salvo las de las tiras cuyo nombre esté en
    `eased`, que pasan a `SINE`/`EASE_IN_OUT`.

- [ ] **Paso 1.** Pruebas en `test_keys.py`:
  - `test_ease_endpoints_and_midpoint`: `ease(0) == 0`, `ease(1) == 1`, `ease(0.5) == 0.5`, `ease(0.25) < 0.25`.
  - `test_sample_holds_outside_and_interpolates_inside`: con las claves `[[10,100,200,1,0],[20,300,200,1.2,1]]`,
    `sample(row,5)` vale `(100,200,1,0)`, `sample(row,25)` vale `(300,200,1.2,1)` y `sample(row,15)` vale
    `(200,200,1.1,0.5)` con tolerancia 1e-6.
  - `test_put_rejects_keys_with_grow_and_unordered_keys`: `ValueError` en ambos casos.
  - `test_changes_includes_every_keyed_frame`: `compact.changes` contiene los fotogramas 10 a 20.
  - `test_compressed_keeps_key_span_contiguous`: los fotogramas con claves siguen contiguos en el carrete; si no, error
    «Interpolación incompleta».
- [ ] **Paso 2.** Ejecuta: falla con `ModuleNotFoundError: keys`.
- [ ] **Paso 3.** Implementa `keys.py`. Amplía `Board.put` y `compact`. En `vse.animate`, para cada clave inserta
  `offset_x = x-960`, `offset_y = 540-y`, `scale_x = scale_y = scale` y `blend_alpha`, en `start + frame - a`.
  `add` devuelve el conjunto de nombres con claves, que `begin` o quien llame a `regular` le pasa como `eased`. Revisa
  ese flujo en `vse.py`.
- [ ] **Paso 4.** Ejecuta las pruebas, incluida `test_compat`: todo debe pasar.
- [ ] **Paso 5.** Commit: `feat(estudio): claves de transformación con suavizado en el montaje`.

### Tarea 3: Controles del montaje (legibilidad en movimiento, quietud, preguntas, maqueta sobre texto)

**Archivos:**
- Modificar `video/engine/studio/layout.py` (`validate`) y `video/engine/studio/plates.py`.
- Pruebas en `video/engine/studio/test_keys.py` y en el nuevo `video/engine/studio/test_stillness.py`.

**Interfaces:**
- Consume `sample` y `keyed_frames` (tarea 2).
- Produce:
  - `stillness(score: dict) -> dict(gaps=list[[a,b]], warnings=list[[a,b]], exempt=list[[a,b]])`, en `layout.py`.
  - `validate(scene, version=1)`. Con `version=2` aplica también la quietud, la regla ampliada de preguntas y el solape
    entre maqueta y texto.
  - `opaque_box(path) -> tuple[int,int,int,int] | None`, en `plates.py`: caja del alfa > 16, en píxeles de la imagen, con
    `lru_cache`.
  - Cada tira `model` guarda `box`: la caja opaca de su pose ya escalada y colocada en pantalla, ver tarea 5.

- [ ] **Paso 1.** Pruebas:
  - `test_validate_rejects_midway_overflow`: un texto con claves de y=500 a y=500 que pasa por y=900 en el fotograma
    central falla con «Recorte o invasión de subtítulos».
  - `test_stillness_flags_gap_over_300_and_warns_over_240`: con tiras en 0 y 301 falla con «Escena quieta más de 10 s»;
    con tiras en 0 y 250, `warnings == [[0,250]]`.
  - `test_question_window_is_exempt`: con una pregunta de `from` 0 a `answerAt` 500 y nada más, no falla y
    `exempt == [[0,500]]`.
  - `test_still_beat_requires_reason`: `still: true` sin `stillWhy` falla con «Falta el motivo de la quietud».
  - `test_nothing_moves_during_question_v2`: una tira con claves, un `pin` o un `ring` activos dentro de la ventana fallan
    con «Movimiento durante la pregunta». El contador no falla.
  - `test_model_box_must_not_cover_text_v2`: una tira de maqueta cuya `box` corta la de un texto activo falla con
    «La maqueta tapa un rótulo».
  - `test_v1_validate_unchanged`: los mismos casos con `version=1` dan el resultado de hoy.
- [ ] **Paso 2.** Ejecuta: fallan.
- [ ] **Paso 3.** Implementa `stillness` con los cambios de `compact.changes` más los fotogramas con claves, sin contar
  las tiras de `role="progress"`, que crecen durante toda la escena. Amplía `validate`. En `frames.schedule` pasa la
  versión guardada en el montaje: `score.get("version", 1)`.
- [ ] **Paso 4.** Ejecuta las pruebas, `test_compat` incluida: todo debe pasar.
- [ ] **Paso 5.** Commit: `feat(estudio): controles de quietud y de movimiento en el montaje`.

### Tarea 4: Control de movimiento con tiras transformadas

**Archivos:** modificar `video/engine/studio/motion.py` (`Motion.pose`) y `video/engine/studio/frames.py` (`schedule`).
Pruebas en `video/engine/studio/test_motion.py`.

**Interfaces:**
- Consume `sample` (tarea 2).
- `Motion.pose(item, i)` calcula la huella con el `(x, y, scale, alpha)` del fotograma `item["a"] + i`.

- [ ] **Paso 1.** Prueba `test_pose_footprint_follows_keys`: una tira de maqueta escalada de 0,77 a 0,85 da la huella del
  fotograma 20 con la escala que devuelve `sample`, no con la fija.
- [ ] **Paso 2.** Ejecuta: falla.
- [ ] **Paso 3.** Implementa.
- [ ] **Paso 4.** Ejecuta todo: pasa.
- [ ] **Paso 5.** Commit: `fix(estudio): el control de poses sigue las tiras animadas`.

### Tarea 5: Movimiento por defecto (versión 2)

**Archivos:**
- Modificar `video/engine/studio/layout.py` (`Board.slide`, `Board.exit`, `Board.move`, `Board.push`, `Board.model`,
  `Board.explain`, `scene_score`).
- Crear `video/engine/studio/test_default_motion.py`.

**Interfaces:**
- Consume `keys` (tarea 2) y `validate(…, version)` (tarea 3).
- Produce:
  - `Board.slide(row_index, frames=10, dy=32)`: añade claves de entrada.
  - `Board.exit(row_index, frames=7)`: añade claves de salida.
  - `Board.move(row_index, at, frames, x, y, scale)`.
  - `Board.push(row_index, a, b, focus=None)`.
  - `Board.model(..., box=None)` guarda la caja opaca. La resuelve `artwork.pose_path(uid, frame)`, que `composition`
    asigna con la ruta de `media/planos`; en las pruebas, un sustituto.
  - En `scene_score(version=2)`, los pasos seguidos con la misma maqueta y la misma composición comparten **una** tira
    de maqueta; se corta en preguntas, pausas de reflexión, mensajes y cambios de maqueta.

- [ ] **Paso 1.** Pruebas:
  - `test_push_grows_8_percent_per_300_frames`: en una espera de 300 fotogramas con escala base 0,77, la escala final es
    0,77×1,08 (tolerancia 1e-3).
  - `test_push_clamps_at_native_resolution`: en una espera de 1.800 fotogramas la escala máxima es 1,0.
  - `test_continuous_strip_breaks_at_question`: dos pasos con la misma maqueta y una pregunta entre ellos dan dos tiras
    de maqueta, y ninguna está activa durante la pregunta.
  - `test_headlines_slide_in_and_exit`: el titular de `explain` lleva claves de entrada de 8-12 fotogramas y alfa de 0
    a 1, y otras de salida antes de `b` cuando el siguiente paso cambia el titular.
  - `test_still_beat_has_no_push`: `still: true` deja la tira sin claves.
  - `test_v2_automatic_scene_has_no_gap_over_300`: la escena automática de `test_visual` (600 fotogramas) pasa
    `stillness` en versión 2.
- [ ] **Paso 2.** Ejecuta: fallan.
- [ ] **Paso 3.** Implementa solo para `version == 2`. El acercamiento se recentra hacia el ancla `foco` si existe
  (tarea 7); sin anclas, hacia el centro.
- [ ] **Paso 4.** Ejecuta todo, `test_compat` incluida: pasa.
- [ ] **Paso 5.** Commit: `feat(estudio): acercamiento, entradas y salidas por defecto`.

### Tarea 6: Composiciones `protagonista` y `doble` con transiciones

**Archivos:** modificar `video/engine/studio/layout.py`. Pruebas en `video/engine/studio/test_default_motion.py`.

**Interfaces:**
- El paso acepta:
  - `layout: "lateral"|"protagonista"|"doble"|"diagrama"`;
  - `second: {"model": str, "options": {}, "pose": int, "label": str}` para `doble`. `plates.assemble` debe registrar
    también la segunda maqueta: amplía el bucle que recorre los pasos con `model`.
- Las medidas son las de la spec §4: maqueta en 250-770 en vertical, titular en 190-250 a ≥ 48 px y detalle en 780-850
  a ≥ 40 px.

- [ ] **Paso 1.** Pruebas:
  - `test_protagonista_fits_stage_and_scales_down_not_text`: con una caja opaca demasiado alta baja la escala de la
    maqueta, y los tamaños de texto no cambian.
  - `test_protagonista_rejects_formula_style`: `style: "formula"` con `protagonista` falla con «Estilo solo en lateral».
  - `test_same_model_layout_change_moves_strip`: de `lateral` a `protagonista` con la misma maqueta hay una sola tira, con
    claves de movimiento de 12-15 fotogramas.
  - `test_doble_places_two_models_with_labels`: dos tiras de maqueta y dos rótulos, sin solaparse.
  - `test_model_change_keeps_crossfade`: si cambia la maqueta, se mantiene el `fade` de hoy.
- [ ] **Paso 2.** Ejecuta: fallan. **Paso 3.** Implementa. **Paso 4.** Ejecuta todo: pasa.
- [ ] **Paso 5.** Commit: `feat(estudio): composiciones protagonista y doble con transición`.

### Tarea 7: Anclas proyectadas en Python

**Archivos:**
- Crear `video/engine/studio/anchors.py` y `video/engine/studio/test_anchors.py`.
- Modificar `video/engine/studio/plates.py` (`assemble`), `video/engine/studio/library.json` (clave nueva `"anchors"`),
  `video/engine/studio/maquetas/campus.py` y `video/engine/studio/maquetas/leafspine.py` (literal `ANCHORS`).

**Interfaces:**
- Produce:
  - `read_anchors(name) -> dict[str, tuple[float,float,float]]`: lee el literal `ANCHORS` de `maquetas/<name>.py` con
    `ast.literal_eval`, sin importar el módulo, porque importarlo arrastra `bpy`.
  - `project(point, camera: tuple, options: dict, size=(1120, 1024)) -> tuple[float, float]`: píxeles en la imagen de la
    pose, con el origen arriba a la izquierda. `camera` es el `CAMERA` de la maqueta: `(width, z, angle, elev)`.
    `options` puede sustituir `width`, `angle`, `elevation` y `scale`. Reproduce `props.camera` y `models.construct`:
    - objetivo en `(0, 0, z)`;
    - cámara en `objetivo + 20·(sin a·cos e, −cos a·cos e, sin e)`;
    - orientación `to_track_quat("-Z", "Y")`;
    - `ortho_scale = width` sobre el lado mayor (1120);
    - el punto se multiplica por `scale` del grupo.
  - `assemble` añade a cada recurso `anchors: {name: [px, py]}` y comprueba que los nombres coinciden con
    `library.json["anchors"][name]` (error «Las anclas de la maqueta difieren de la biblioteca · <name>»).
  - `screen(asset_anchor, row, frame) -> (X, Y)`, en `anchors.py`: convierte a pantalla con `sample(row, frame)`. La
    imagen de la pose se centra en `(x, y)` y se escala por `scale`.

- [ ] **Paso 1.** Pruebas:
  - `test_target_projects_to_centre`: `project((0,0,z), CAMERA, {})` ≈ `(560, 512)` (±0,5 px) para cualquier ángulo y
    elevación.
  - `test_width_sets_pixels_per_unit`: con `angle=0` y `elev=0`, un punto en `(1,0,z)` cae en `560 + 1120/width`.
  - `test_screen_follows_push`: con la tira en `(1395,488)`, la escala 0,77→0,85 y el ancla en el centro de la imagen, el
    punto queda fijo en `(1395, 488)`; un ancla desplazada se aleja proporcionalmente.
  - `test_library_and_literal_must_match`: un nombre que falta da el error de la interfaz.
- [ ] **Paso 2.** Ejecuta: fallan. **Paso 3.** Implementa con numpy, sin `mathutils`.
- [ ] **Paso 4.** Declara `ANCHORS` en `campus.py` y en `leafspine.py`. Saca las posiciones de su código:
  - campus: `DIST1`, `DIST2`, `CPD` y `planta-1/2/3`, junto al conmutador de acceso de cada planta;
  - leafspine: `espina-1..n` y `hoja-1..n`.
- [ ] **Paso 5. Comprobación manual con Blender**, una vez: construye `campus` con un script suelto (como
  `C:/Users/lidie/AppData/Local/Temp/claude/s/797958029430/scratchpad/eevee/spike.py`) y compara
  `world_to_camera_view` con `project` para cada ancla. La diferencia debe ser ≤ 1 px; anota los valores en el commit.
- [ ] **Paso 6.** Ejecuta todo: pasa. Commit: `feat(estudio): anclas de maqueta proyectadas sin Blender`.

### Tarea 8: `pin` y `ring`

**Archivos:** modificar `video/engine/studio/layout.py`. Pruebas en `video/engine/studio/test_anchors.py`.

**Interfaces:**
- Consume `screen` (tarea 7), `slide` (tarea 5) y `validate` (tarea 3).
- El paso acepta:
  - `pins: [{"anchor": str, "text": str, "word": str}]`;
  - `rings: [{"anchor": str, "word": str}]`.
- El rótulo, de ≥ 40 px, va fuera de la caja opaca, en el lado con sitio, unido al ancla por un trazo de 3 px dibujado
  como imagen con `shape`.

- [ ] **Paso 1.** Pruebas:
  - `test_pin_label_outside_opaque_box`: la caja del rótulo no corta la `box` de la maqueta.
  - `test_pin_without_room_names_anchor`: un ancla pegada al borde derecho, sin sitio a ningún lado, falla con
    «Sin sitio para el rótulo · DIST2».
  - `test_ring_runs_12_to_15_frames_once`: el anillo crece una vez y desaparece.
  - `test_auto_ring_when_anchor_matches_motion`: un paso con `motion: "single"` en una maqueta con ancla `single` añade
    un anillo; sin ancla, ninguno.
- [ ] **Paso 2.** Ejecuta: fallan. **Paso 3.** Implementa. **Paso 4.** Ejecuta todo: pasa.
- [ ] **Paso 5.** Commit: `feat(estudio): rótulos anclados y anillos`.

### Tarea 9: Viajeros

**Archivos:**
- Modificar `video/engine/studio/graphics.py` (iconos `packet` y `envelope`, que se dibujan con Pillow) y
  `video/engine/studio/layout.py`.
- Pruebas en `video/engine/studio/test_default_motion.py`.

**Interfaces:**
- El paso acepta `travel: [{"icon": "packet"|"envelope", "path": [punto…], "from": palabra, "to": palabra,
  "stops": {índice: palabra}, "ring": bool}]`. Un punto es `{"anchor": str}`, `{"node": str}` (tarea 10) o `[x, y]`.
- Cada viajero es una tira `image` con claves por tramo y suavizado.
- La imagen de un viajero sacada de una maqueta (`{"model": str, "pose": int}`) se pide como una pose más a
  `plates.frames_for`; es el único coste de render.

- [ ] **Paso 1.** Pruebas:
  - `test_travel_reaches_each_point_on_its_word`: en cada palabra de parada, `sample` da el punto previsto (±1 px).
  - `test_travel_speed_limit`: un recorrido de más de 1.400 px en menos de 15 fotogramas falla con «Viajero demasiado
    rápido».
  - `test_travel_ring_on_arrival`: con `ring: true`, el anillo empieza en el fotograma de llegada.
- [ ] **Paso 2.** Ejecuta: fallan. **Paso 3.** Implementa. **Paso 4.** Ejecuta todo: pasa.
- [ ] **Paso 5.** Commit: `feat(estudio): viajeros`.

### Tarea 10: Diagramas

**Archivos:**
- Crear `video/engine/studio/diagram.py`, con la disposición de nodos y la geometría de las flechas.
- Modificar `video/engine/studio/layout.py`.
- Crear `video/engine/studio/test_diagram.py`.

**Interfaces:**
- Produce `place(kind: "linea"|"extremos"|"pila"|"estrella", n: int) -> list[tuple[x, y]]`, dentro de x 110-1810 e
  y 250-800.
- El paso `style: "diagram"` acepta:
  - `nodes: [{"id", "label", "color": "cyan"|"amber"|"coral", "icon"?, "word"}]`, hasta 5;
  - `edges: [{"from", "to", "label"?, "word", "back"?: bool}]`;
  - `marks: [{"edge", "text", "word", "side": "top"|"bottom"}]`.
- Las flechas crecen desde el origen. Generaliza `grow` a cualquier dirección: tira girada o con claves de escala en un
  eje; elige quien lo construya.

- [ ] **Paso 1.** Pruebas:
  - `test_layouts_fit_stage`: todas las disposiciones con 2-5 nodos caben, y sus etiquetas de ≥ 40 px no se pisan.
  - `test_six_nodes_rejected`: 6 nodos fallan.
  - `test_each_element_enters_on_its_word_and_stays`: cada nodo, arista y marca empieza en su palabra y dura hasta el
    final del paso.
  - `test_extremos_matches_ntp_shape`: dos nodos con ida (`back: false`) y vuelta (`back: true`), con las flechas
    separadas en vertical como en NTP.
- [ ] **Paso 2.** Ejecuta: fallan. **Paso 3.** Implementa. **Paso 4.** Ejecuta todo: pasa.
- [ ] **Paso 5.** Commit: `feat(estudio): diagramas que se construyen con la voz`.

### Tarea 11: Imagen en la respuesta

**Archivos:** modificar `video/engine/studio/layout.py` (`Board.quiz`). Pruebas en `video/engine/studio/test_visual.py`.

**Interfaces:**
- `Board.quiz(..., version=1, model=None)`. `model` es la maqueta de la escena: `(uid, frame, box)`.
- Con `version=2` y `model`:
  - desde `answerAt`, la respuesta (≥ 56 px) y la explicación (≥ 44 px) van en una columna de 960 px y la maqueta entra
    con `slide` en x ≈ 1150-1780;
  - si no cabe en alto, se usa la composición de hoy;
  - el paso puede dirigir `reveal: {"motion", "pins", "rings"}`.

- [ ] **Paso 1.** Pruebas:
  - `test_answer_image_when_explanation_fits`: con un `why` corto aparece la maqueta en `answerAt`, y no antes.
  - `test_answer_full_width_when_too_long`: con un `why` de 6 líneas no hay maqueta y la composición es la de hoy.
  - `test_reveal_motion_starts_after_answer`: la acción de `reveal` empieza en `answerAt` o después.
  - Las pruebas de pregunta que ya existen siguen pasando sin cambios.
- [ ] **Paso 2.** Ejecuta: fallan. **Paso 3.** Implementa. **Paso 4.** Ejecuta todo: pasa.
- [ ] **Paso 5.** Commit: `feat(estudio): la respuesta enseña la maqueta`.

### Tarea 12: Efectos automáticos

**Archivos:**
- Modificar `video/engine/studio/layout.py`: `Board.data["sfx"]` guarda `[nombre, fotograma local, motivo]`.
- Modificar `video/engine/studio/mix.py`.
- Crear `video/engine/studio/test_auto_sfx.py`.

**Interfaces:**
- Produce `auto_sfx(specs, tl, directed: list[tuple[str,int]], enabled: bool) -> tuple[list[tuple[str,int]], list[dict]]`
  en `mix.py`. Devuelve los efectos admitidos en fotogramas absolutos y los descartados, con su motivo.
- Eventos y sonidos:

  | Evento | Sonido de `sfx/sfx.json` |
  | --- | --- |
  | Llegada de viajero | `ping2` |
  | Anillo | `ding` |
  | Cambio de composición | `whoosh` |

- `mix()` suma los admitidos a `events` antes de la comprobación «Pista sonora prematura» y antes de calcular la clave de
  `efectos`. Solo con `designVersion == 2` y `autoSfx`.

- [ ] **Paso 1.** Pruebas:
  - `test_rate_limits`: 10 eventos en 1.800 fotogramas dejan como máximo 6, separados ≥ 120.
  - `test_drops_inside_countdown_and_near_directed`: un evento dentro de `from`..`answerAt` y otro a 60 fotogramas de un
    efecto dirigido se descartan, con los motivos «pregunta» y «dirigido».
  - `test_disabled_returns_nothing`: `enabled=False` devuelve `[]`.
  - `test_v1_mix_key_unchanged`: con la versión 1, `events` y la clave de `efectos` son las de hoy.
- [ ] **Paso 2.** Ejecuta: fallan. **Paso 3.** Implementa. **Paso 4.** Ejecuta todo: pasa.
- [ ] **Paso 5.** Commit: `feat(estudio): efectos automáticos en los eventos de movimiento`.

### Tarea 13: Revisión visual automática

**Archivos:**
- Crear `video/engine/studio/stillness.py` y `video/engine/studio/test_stillness_report.py`.
- Modificar `video/engine/studio/frames.py` (`review`), `video/engine/studio/viewer.html` (o `viewer.py`, según dónde se
  pinte el informe) y `video/engine/docs/ficha-calidad.md`.

**Interfaces:**
- Produce:
  - `freeze_spans(ffmpeg: str, master: str) -> list[[start_s, end_s]]`. Usa `fps=10`, `scale=480:-1` y
    `freezedetect=n=0.002:d=3`. Un `freeze_start` sin `freeze_duration` se cierra con la duración del archivo.
  - `summary(spans, exempt_s, duration_s) -> dict(pct, longest, exemptPct, overTen: list)`.
  - `contact_sheet(ffmpeg, master, dest, every_s=15)`: JPEG de 480 px por fotograma, con el tiempo y el capítulo.
  - `band(spans, exempt, duration_s, dest)`: PNG de 1.600×40 px: ámbar para tramos quietos, gris para exentos y coral
    para los de más de 10 s.
- `review()` añade `stillness` a `imagen.json` con `reference = {"ntp": {"pct": 43, "longest": 14.3}, "campus":
  {"pct": 94, "longest": 23.2}}`.
- En el visor, al pulsar la banda se salta a ese segundo.

- [ ] **Paso 1.** Pruebas, con vídeos sintéticos generados con ffmpeg en un directorio temporal, como hace
  `test_compact_video.py`:
  - `test_static_file_counts_terminal_freeze`: 6 s de imagen fija dan un tramo de `[0, 6]`.
  - `test_push_is_not_frozen`: un acercamiento de ×1,04 en 10 s no da ningún tramo.
  - `test_summary_excludes_exempt`: el porcentaje no cuenta los tramos exentos.
  - `test_band_colours`: los píxeles de un tramo de más de 10 s son coral.
- [ ] **Paso 2.** Ejecuta: fallan. **Paso 3.** Implementa. Añade a `ficha-calidad.md`, en «Medición», la fila
  «Quietud: % quieto, tramo más largo, composiciones distintas, frente a NTP 43 % / 14,3 s».
- [ ] **Paso 4.** Ejecuta todo: pasa.
- [ ] **Paso 5.** Commit: `feat(estudio): hoja de contacto y banda de quietud en la revisión`.

### Tarea 14: Documentación

**Archivos:**
- `video/engine/docs/estudio-local.md` §3: el vocabulario `version`, `layout`, `pins`, `rings`, `travel`, `diagram`,
  `still`/`stillWhy`, `reveal`, `autoSfx` y `sfx: false`, con un ejemplo de versión 2 abreviado y el literal `ANCHORS`
  en «Para un nuevo recurso 3D».
- `video/engine/docs/produccion-blender.md`, «Montaje en Blender»: la regla de quietud y la de la imagen en la
  respuesta.
- `CLAUDE.md` del repositorio: una línea en «State & gotchas».

- [ ] **Paso 1.** Escribe y comprueba que todos los nombres de campo coinciden con el código de las tareas 1-12.
- [ ] **Paso 2.** Commit: `docs(estudio): vocabulario de movimiento 2D`.

### Tarea 15: Banco de pruebas con campus (privado)

**Archivos:** crea `video/campus-arcedo/out/estudio/diseno-v2.json` (fuera de Git), copiando
`video/engine/studio/episodes/campus-arcedo.json`. **No** edites el diseño compartido.

- [ ] **Paso 1.** Prepara dos variantes:
  - `diseno-v2-minimo.json`: solo `"version": 2`, para medir el movimiento por defecto;
  - `diseno-v2.json`: con `protagonista`, `doble`, un diagrama `extremos` con viajero, `pins` sobre `DIST1/DIST2` y una
    respuesta con `reveal: {"motion": "single"}`.
- [ ] **Paso 2.** Con cada variante, ejecuta `npm run video:studio -- --video campus-arcedo producir --design <archivo>`
  y después `revisar --detalle`. Esto es el piloto, no el episodio. Pide `request_keep_awake` antes.
- [ ] **Paso 3.** Anota en la spec, en una sección final «Resultado del banco de pruebas»:
  - el porcentaje quieto, el tramo más largo y las composiciones distintas de cada variante, frente a NTP y campus;
  - las poses nuevas de Cycles y los segundos del secuenciador.

  Objetivo: < 50 % quieto y ningún tramo de más de 10 s fuera de lo exento.
- [ ] **Paso 4.** Fotogramas a 800 y 480 px con subtítulos al principio, en medio y al final de cada `move`, de cada
  diagrama y de cada respuesta. Envíaselos a Lidia con `SendUserFile` y pide su opinión antes de cerrar.
- [ ] **Paso 5.** Commit solo de la spec actualizada: `docs(estudio): resultado del banco de pruebas de movimiento 2D`.
