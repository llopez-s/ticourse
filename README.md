# ◆ Alertópolis — GCTI, Security+, Redes y ENS y ACTIC avanzado

Alertópolis ofrece cuatro itinerarios. GCTI, CompTIA Security+ (SY0-701 y ampliación opcional SY0-801) y Redes y ENS se estudian en español. La preparación del nivel 3 del ACTIC se imparte en catalán. Los puntos y la racha se comparten entre itinerarios. Las misiones y las prácticas conservan su propio progreso.

[Abrir ACTIC 3 en Alertópolis](https://llopez-s.github.io/ticourse/#/actic) · [Guía del curso](docs/actic-avancat.md) · [Matriz de objetivos](docs/actic-cobertura.md) · [Informe de pruebas](docs/actic-verificacio.md)

El simulacro en curso se conserva en el navegador y la dirección donde lo iniciaste. La copia de perfil incluye el historial cerrado y el cuaderno de ACTIC. La sincronización comparte solo los campos compatibles del perfil general.

**▶ [Jugar en el navegador](https://llopez-s.github.io/ticourse/)** · [Manual y recorrido completos](USER-GUIDE.md). El manual conserva la descripción detallada, ejemplos y cifras de la edición anterior; para el catálogo actual usa la tabla de este README.

> Material original, no oficial e independiente; no reproduce ni está afiliado a SANS, GIAC, CompTIA ni administración o tribunal de selección. FOR578, GCTI, CompTIA y Security+ pertenecen a sus titulares. Consulta las bases y objetivos oficiales vigentes; las notas internas no equivalen a puntos oficiales.

## 🚀 Arrancar

```bash
npm install
npm run dev      # http://localhost:5173
npm test
npm run build    # dist/
npm run check    # validación y build
```

GitHub Pages publica cada push a main (tests → build → Pages; no publicar sin autorización). Base `/ticourse/`; raíz de dominio: `BASE_PATH=/ npm run build`. HashRouter evita reglas de reescritura. Añade rutas de dependencias nuevas al sparse-checkout del flujo si procede. Progreso local en navegador: claves antiguas `intelforge-v1` y `intelforge-sync` se conservan; no borrar para actualizar.

### 🔄 Sincronizar entre dispositivos (opcional)

Por defecto no sale progreso del navegador; Perfil → Sincronización permite combinar progreso mediante código privado fuerte (botón Generar). Trátalo como contraseña; se envía hash SHA-256, no el código, nombre o correo. La sincronización combina avance, salvo revocaciones de exenciones; por consistencia eventual, espera y vuelve a sincronizar si falta un registro. Borradores y cuadernos de prácticas **solo locales**, exporta JSON/Markdown para copia. [Detalles](USER-GUIDE.md#-sincronizar-entre-dispositivos-opcional).

## 📚 Qué incluye

<!-- course-statistics:start -->

| | CTI · GCTI | Security+ (SY0-701) | Security+ (SY0-801) · ampliación | Redes y ENS | ACTIC 3 |
|---|---:|---:|---:|---:|---:|
| Lecciones | 28 | 42 | 7 | 33 | 19 |
| Preguntas de quiz | 251 | 308 | 56 | 264 | — |
| Checkpoints obligatorios | 103 | 135 | 0 | 175 | — |
| Checkpoints opcionales | 15 | 37 | 36 | 0 | — |
| Laboratorios | 12 | 15 | 0 | 17 | 19 |
| Flashcards | 133 | 226 | 73 | 206 | 43 |
| Entradas de glosario | 248 | 696 | 102 | 501 | 43 |
| Jefes | 5 | 5 | 0 | 6 | 5 |
| Preguntas de nivel | 60 | 60 | 0 | 0 | 15 + 55 opcionales |
| Supuestos prácticos | 0 | 0 | 0 | 11 | — |

**[ACTIC avanzado](docs/actic-avancat.md)** · 60 horas orientativas en catalán. Cada acierto en el diagnóstico convalida el bloque evaluado y acorta el calendario. También se puede convalidar una misión o un distrito enteros con una prueba y un 80 % de bloques demostrados, usar una segunda pregunta por bloque y sumar los aciertos de simulacros y retos. La [matriz de cobertura](docs/actic-cobertura.md) detalla 70 indicadores y 208 resultados de aprendizaje. Incluye 41 archivos de práctica opcionales y 300 actividades de simulacro en un banco independiente (60 en A, 60 en B y 180 adicionales). Los guiones indican formatos que se trabajan en el itinerario propio.

<!-- course-statistics:end -->

Cifras del catálogo activo; los bancos reservados y la ruta de fundamentos tienen su propio alcance. Regenera con `node scripts/course-statistics.mjs --write` después de editar el catálogo. GCTI y Security+ usan terminología/exámenes en inglés, Redes y ENS en español. En los tres itinerarios en español, un 80 % o más en la prueba de nivel permite convalidar la teoría de forma reversible. Los laboratorios y los retos se mantienen. En ACTIC 3, la [convalidación por bloque](docs/actic-avancat.md#com-adaptar-la-durada) conserva los retos y simulacros.

## Ampliaciones prácticas de identidad y CTI

Material profesional complementario separado del simulacro/boss/prueba de nivel; conservar IDs, pesos y progreso. [Currículo, fuentes y sesiones](docs/practical-curriculum.md) · [detalle](USER-GUIDE.md#ampliaciones-prácticas-de-identidad-y-cti).

### Laboratorios: práctica guiada y retos

Objetivos, autoguardado local, exportación e historial; casos sintéticos inertes, retos opcionales con rúbricas, sin XP ni acreditación. No requieren muestras maliciosas ni cuentas. [Guía](docs/laboratories.md) · [detalle](USER-GUIDE.md#laboratorios-práctica-guiada-y-retos).

## Novedades del SY0-801 (sección opcional de Security+)

S7 queda fuera del cálculo SY0-701 y sus evaluaciones. [Mapa y objetivos](USER-GUIDE.md#novedades-del-sy0-801-sección-opcional-de-security).

## Redes y ENS (tercera pista)

Redes, infraestructuras, servicios, alta disponibilidad, identidad y ENS, con simulacro con penalización (−1/3 por error), casos y glosario. [Bloques, fuentes, supuestos y límites](USER-GUIDE.md#redes-y-ens-tercera-pista).

## 🎮 Gamificación

XP, confianza, rachas, misiones, jefes por sección, dossier de campaña y tarjetas SM-2. [Reglas](USER-GUIDE.md#-gamificación); las metas internas no predicen notas oficiales.

## 🗺️ Itinerario sugerido

Lección → quiz → lab → boss; flashcards diarias, simulacros y revisión de áreas débiles. [Itinerarios por pista](USER-GUIDE.md) (sección «Itinerario sugerido»).

## Producción de vídeos

[AGENTS.md](AGENTS.md) · [Procedimiento Blender](video/engine/docs/produccion-blender.md) · [Ficha de revisión](video/engine/docs/ficha-calidad.md). Mínimo: [NTP y la hora](https://llopez-s.github.io/ticourse/#/learn/op3m4?video=hora-arcedo&start=0). Conservar material grabado/aprobado/publicado.

## 🧪 Tests

`npm test`: contenido, muestreo, migración y progreso; `npm run check` añade el build. Instrucciones de agentes en [CLAUDE.md](CLAUDE.md); [referencia técnica](DEVELOPMENT-REFERENCE.md) solo según tarea.

## 🛠️ Stack

Vite 7 · React 19 · TypeScript strict · Tailwind 4 · Zustand · HashRouter. Datos en `src/data/`, motor en `src/lib/`, UI en `src/components/` y `src/pages/`. Aplicación estática sin backend obligatorio; Worker de sincronización optativo.

## Security+ desde cero: recorrido con vídeos

Selector Security+ → **Recorrido con vídeos** (`#/security/study`). Fundamentos, aplicación, simulacros; evidencias de preparación separadas del progreso de estudio. [Guía](docs/security-learning.md) · [piloto](docs/security-learning-pilot.md) · [detalle](USER-GUIDE.md#security-desde-cero-recorrido-con-vídeos).
