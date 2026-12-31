# TICourse · Alertópolis

## Búsqueda acotada

Usa `git ls-files` / `rg -l` y abre coincidencias/rangos. Para lógica/UI empieza en `src/lib/`, `src/components/`, `src/pages/` y tests; amplía a worker/scripts/datos si procede. Para contenido localiza pista/lección por ID en `src/data/tracks.ts` y `src/data/course.ts`; lee su módulo, fuentes y tests necesarios. Para vídeo localiza slug/manifiesto en `video/` y referencias en `public/videos/`; no leas arte, medios, inventarios ni bancos completos por defecto. Consulta documentación por sección. Amplía alcance cuando proceda, sin excluir archivos ni omitir verificaciones exigidas.

## Producción de vídeos

Para un vídeo nuevo de cualquier pista, sigue el [procedimiento de producción](video/engine/docs/produccion-blender.md)
y completa la [ficha de revisión](video/engine/docs/ficha-calidad.md). El mínimo es la edición publicada de
[«NTP y la hora»](https://llopez-s.github.io/ticourse/#/learn/op3m4?video=hora-arcedo&start=0).
Usa Blender y, para locución sintética, la voz Locutor en español de España salvo indicación distinta.
Los episodios ya hechos con Norte la conservan ([voces.json](video/engine/studio/voces.json)).
Antes del render, `subtitulos --episodio` debe salir sin avisos de acento, y las tomas «sin medir» se escuchan.
Para «Produce el siguiente vídeo pendiente de Alertópolis en local» usa el
[encargo común](video/engine/docs/produccion-blender.md#encargo-común-para-las-tres-pistas).
Actualiza `origin/main` y ejecuta `npm run video:studio -- siguiente` si falta el identificador.
Sigue el [estudio local](video/engine/docs/estudio-local.md) desde la selección hasta la entrega y su ficha.

Comprueba primero si el guion ya tiene una grabación o una entrega. Conserva los vídeos grabados,
aprobados o publicados. Antes de entregar, verifica el archivo final y revisa la reproducción completa
con subtítulos. Distingue la producción local, la subida privada, la publicación y la integración en el
curso según el alcance del encargo. Para subir e integrar usa `npm run video:subir` y `npm run video:integrar`
(ver [YouTube y plataforma](video/engine/docs/produccion-blender.md#youtube-y-plataforma)), sin copiar scripts. Mantén las referencias de voz y los materiales privados fuera de Git.
