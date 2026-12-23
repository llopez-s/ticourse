# Montaje y gestos: plan de construcción

> **For agentic workers:** seis tareas en paralelo en la misma copia, con archivos separados, y después integración,
> muestra y revisión. Lee también el diseño: los valores y mensajes citados allí mandan.

**Goal:** dar al estudio transiciones, acercamientos, datos animados, énfasis y gestos 3D sin cambiar lo ya hecho.

**Architecture:** cada recurso vive en su módulo; `layout.py` solo lo llama. Todo es opcional en `"version": 2`. El
recorte de una tira sale de una única función pura, `crop.crop_at`.

**Tech Stack:** Python (Pillow, numpy), Blender 5.3 (VSE y Cycles), Node para el validador.

**Spec:** `docs/superpowers/specs/2026-12-22-estudio-montaje-gestos-design.md`

## Global Constraints

- Los seis diseños de `studio/episodes/` dan el mismo montaje que antes. Se comprueba con el comparador privado
  `golden.py`, que recalcula los montajes de los episodios hechos.
- No se tocan `props.py`, `models.py`, `cycles.py`, `maquetas/__init__.py` ni las maquetas existentes.
- Nada se mueve entre `from` y `answerAt`. Texto de 32 px o más (48 en datos clave), contraste ≥ 4,5, y 40-1880 × 24-870.
- Ninguna imagen se amplía por encima de su resolución real.
- Mensajes de error y guía en español natural. Código y comentarios como los del módulo vecino.
- Cada agente edita solo sus archivos, no hace commits, no cambia de rama y no lanza la suite completa.

## Review Focus

- Un paso muy corto o una palabra al final del paso: error claro, nunca una tira de longitud cero.
- Dos recursos en el mismo paso (énfasis y `enter`; transición y `shots`): se combinan o fallan con un mensaje.
- Números españoles: `0,95`, `1.500` y `8 760`; un valor mal escrito falla.
- Texto que se parte en dos líneas o que se repite: el énfasis no puede señalar otra palabra.
- Vista previa a media resolución con recorte y pose `detail`: mismo encuadre que el render final.

## Base ya hecha

- `crop.py`: `window_at`, `crop_at`, `visible_at`, `cropped_frames`, `density`, `folder`. Campos de fila: `window`
  (claves `[fotograma, x0, y0, x1, y1]`) y `detail` (poses a doble resolución en `media/planos/<id>@2/`).
- `layout.py` llama a `datos.bind`, `datos.draw`, `datos.counter`, `emphasis.bind`, `emphasis.entrance` y
  `emphasis.place`; `data["rowFrames"]` (`{fila desde 1: fotograma}`) retrasa cada fila de `steps` y `times`; las filas
  con rol `tally` no se animan solas.

## Tareas en paralelo

### Tarea 1: datos que se construyen

**Files:** `studio/datos.py`, `studio/test_datos.py`

- `bind(beat, resolve) -> dict`: valida `data` y añade `dataTimed`. `resolve(palabra) -> fotograma`.
- `draw(board, a, b, beat, n) -> None`: composición `datos` entre y 270 y 850; el titular ya está dibujado.
- `counter(board, a, b, beat) -> None`: `style: "cifra"` en la columna de `lateral`.
- [ ] Pruebas: la cuenta arranca en su palabra, cambia cada 2 fotogramas, llega a los 20 y acaba exacta; las barras son
  proporcionales y una de menos de 6 px falla; la línea es proporcional con `at` y dice «sin escala» sin él; los pasos
  cortos fallan con mensaje; el montaje completo pasa `validate`.

### Tarea 2: texto con intención

**Files:** `studio/emphasis.py`, `studio/test_emphasis.py`

- `bind(beat, resolve) -> dict`: valida `emphasis` y `enter`, y añade `emphasisTimed` y `rowFrames`.
- `entrance(board, index, mode, order, frames, dy) -> None`: `None`/`sube` hace exactamente `board.slide(index, frames, dy)`.
- `place(board, directed) -> None`: usa `d["data"]`, `d["a"]`, `d["b"]` y `d["rows"]` (tramo de filas del paso).
- [ ] Pruebas: posición exacta de cada marca sobre sus palabras; texto repetido, partido o ausente falla; contraste de
  `marca`; `lado` y `escalonada`; filas en su palabra.

### Tarea 3: recorte en el render y en los controles

**Files:** `studio/crop.py`, `studio/vse.py`, `studio/motion.py`, `studio/compact.py`, `studio/frames.py` y
`studio/editable_vse.py` si leen tiras, `studio/test_crop.py`

- Consume los campos `window` y `detail`. Las tiras sin ellos generan las mismas claves e identidades que hoy.
- [ ] Pruebas: casos puros de `crop_at`; `motion.guide` con recorte y detalle; `compact.compressed` e `identity`; y un
  montaje pequeño en Blender cuyos píxeles coinciden con lo predicho, a tamaño completo y en vista previa.

### Tarea 4: transiciones y acercamientos

**Files:** `studio/layout.py`, `studio/transitions.py`, `studio/shots.py`, `studio/edit.py`, `studio/plates.py`,
`studio/test_transitions.py`, `studio/test_shots.py`

- Produce filas con `window` y `detail`. `edit.materialize` instala las poses dobles y `sources` las lista.
- `preview_boxes` y `plates.extremes` miden además las poses del literal `EXTREMOS` de una maqueta, si lo declara.
- `check_motion` mira la parte visible y ve también recorte y crecimiento durante una pregunta.
- [ ] Pruebas: cada transición acaba en la palabra; saliente en movimiento, primera escena y composición distinta fallan;
  los planos respetan ventana, límite de escala, acción previa y anclas; diseños antiguos idénticos.

### Tarea 5: gestos y `balanza`

**Files:** `studio/maquetas/gestos.py`, `studio/maquetas/balanza.py`, `studio/library.json`, `studio/test_gestos.py`

- `gesto`, `cadena`, `cae`, `lanza`, `sacude`, con la matemática en funciones puras sin `bpy`.
- `balanza`: acciones `carga`, `inclina`, `equilibra`; 120 poses como mucho; `CAMERA`, `ANCHORS`, `EXTREMOS`.
- [ ] Pruebas de llegada exacta y asiento. Vistas previas revisadas a ojo.

### Tarea 6: validador y guía

**Files:** `scripts/lib/studio-plan.mjs`, `scripts/lib/studio.test.mjs`, `docs/estudio-local.md`, `studio/test_docs.py`

- Acepta `style: "cifra"` y `layout: "datos"`; comprueba pronto las palabras de los campos nuevos; tres avisos nuevos.
- [ ] Pruebas de cada aviso en su umbral y por debajo; el ejemplo de la guía se monta tal cual.

## Después

### Tarea 7: integración

- [ ] Comparador idéntico, `npm run video:studio:test`, `npm test`, commit por recurso.

### Tarea 8: muestra

- [ ] Diseño privado de `nueves-arcedo` (s02 y s12) en `out/estudio/`, ensayo `montaje-gestos`, control de calidad,
  revisión a 480 px y medición del coste.

### Tarea 9: revisión de toda la rama y entrega a Lidia
