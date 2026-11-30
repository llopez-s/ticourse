# GCTI: que la app sea el libro

> Diseño del 2026-11-30. Lidia eligió el enfoque A («ampliar las 27 lecciones donde están»).
> Contexto: la revisión del mismo día (`docs/reviews/2026-11-30-cobertura-preguntas.md`) mostró que las
> lecciones cubren sus propias preguntas, pero la comparación con el examen real mostró que la pista
> se queda corta para aprobar el GCTI.

## Intención y porqué

Lidia va a presentarse al **GIAC GCTI sin el curso FOR578 ni sus libros**. El examen deja llevar
material impreso, pero sus preguntas salen de esos libros. Por tanto la pista GCTI tiene que ser la
**fuente completa**: lo que estudie en la app es lo que imprimirá y llevará al examen.

Formato oficial (giac.org, consultado el 2026-11-30): 1 examen supervisado, **82 preguntas, 3 horas,
aprobado 71 %**. Nueve objetivos oficiales:

1. Analysis of Intelligence
2. Campaigns and Attribution
3. Collecting and Storing Data Sets
4. Intelligence Application
5. Intelligence Fundamentals
6. Kill Chain, Diamond Model, and Courses of Action Matrix
7. Malware as a Collection Source
8. Pivoting
9. Sharing Intelligence

## Estado de partida (medido el 2026-11-30 en `origin/main` 26d2a3e9)

- 27 lecciones (`s1`–`s5` × 5, `s6` × 2). Texto por lección: `s1m1` 435, `s1m2` 362, `s1m3` 479,
  `s1m4` 299, `s1m5` 292, `s2m*` 550–700, `s3m*` 1.100–1.600, `s4m1` 290, `s4m2` 506, `s4m3` 665,
  `s4m4` 1.304, `s4m5` 713, `s5m1` 587, `s5m2` 290, `s5m3` 1.283, `s5m4` 799, `s5m5` 1.962 palabras
  (sin contar ampliaciones prácticas ni vídeos). Security+ y Redes y ENS: 1.500–4.000.
- 210 preguntas de quiz (6–10 por lección), casi todas de recordar una definición; ninguna lleva
  `cognitiveLevel`. 60 de nivelación (12 por sección), que hoy son también todo el `examBank`.
- Simulacro completo: 50 preguntas en 60 minutos. Aprobado de la app: 75 %.
- Los 9 objetivos tienen lección, pero dos van flojos: **Pivoting** (solo `s3m3` y la cápsula de
  Maltego) y la parte de **Intelligence Fundamentals** sobre las tecnologías que dan los datos
  (indicadores de red, repositorios de logs, herramientas forenses).
- 23 vídeos de YouTube colocados en lecciones GCTI; `content.test.ts` fija cada uno a su lección.

## Objetivos

1. **Lecciones que hacen de libro.** Cada lección de `s1`–`s5` pasa a **1.800–3.000 palabras** de
   texto propio, con tablas, ejemplos resueltos, la trampa típica de examen y los términos en inglés
   tal como los usa la disciplina.
2. **Los 9 objetivos cubiertos a fondo.** Dos lecciones nuevas:
   - `s1m6` «Las fuentes de datos del analista»: indicadores de red, NetFlow, proxy/DNS logs, SIEM y
     repositorios de logs, EDR y artefactos forenses del host, qué pregunta responde cada uno.
   - `s3m6` «Pivoting y análisis de enlaces»: pivotar por WHOIS, DNS pasivo, certificados, hashes,
     servicios en escaneos de Internet; grafos de enlaces y sus trampas (nodos concentradores, hosting
     compartido, pivotes débiles).
   El resto de huecos se cubren dentro de las lecciones. Hoy no hay un mapa escrito objetivo → lección:
   **construirlo es el primer paso del plan**, antes de escribir nada (por objetivo: qué enseña ya cada
   lección, qué falta y dónde va).
3. **Preguntas al nivel del examen.**
   - Quiz de cada lección: **10–12 preguntas**, al menos el 60 % con escenario y un calificador
     («BEST», «FIRST», «MOST likely»), etiquetadas con `cognitiveLevel` (`understand`, `apply`,
     `analyze`) y `objectiveIds` con el número del objetivo GIAC (1–9).
   - **Banco reservado** para el simulacro: unas **200 preguntas nuevas** (≈40 por sección) que nunca
     salen en un quiz, sumadas a las 60 de nivelación. Cada objetivo GIAC con al menos 15 en el banco.
4. **Simulacro con el formato real:** completo de **82 preguntas en 180 minutos**; el sprint se queda
   como está. Aprobado de la app: se mantiene en 75 % (margen sobre el 71 %).
5. **Versión imprimible.** Una página por sección que muestra todas sus lecciones seguidas, lista para
   imprimir (reutilizando el `@media print` / `.print-area` que ya usa el glosario), y un **índice
   alfabético** de términos que remite a sección, lección y apartado. Es el material open-book.
6. **Dossier de fuentes** en `docs/superpowers/sources/2026-11-30-gcti-fuentes.md`: cada dato que se
   enseñe sale de una fuente pública primaria y se cita ahí.

## No objetivos

- Vídeos nuevos (otro proyecto; los 23 existentes se quedan donde están).
- Tocar las pistas Security+ y Redes y ENS.
- Reescribir la nivelación: sus 60 preguntas se quedan (con los arreglos de la revisión del
  2026-11-30 que sigan abiertos, p. ej. `pl-s1q5`).
- Laboratorios nuevos.

## Antiobjetivos (fracaso aunque funcione)

- **Reproducir o parafrasear material de SANS/FOR578** o preguntas filtradas de GIAC. Solo fuentes
  públicas y texto propio. El aviso de no afiliación se mantiene.
- Datos de memoria sin fuente: cada cifra, fecha, definición atribuida o caso histórico lleva su
  fuente en el dossier y el revisor la contrasta.
- Romper el progreso de quien ya estudia: ids de lecciones y de preguntas conservadas no cambian;
  `quizBest`, `lessons` y `srs` siguen valiendo.
- Lecciones largas pero huecas: el relleno no cuenta. Cada apartado nuevo tiene que poder generar
  preguntas de examen.

## Restricciones

- Idioma: lecciones en español con la terminología en inglés; preguntas, opciones y tarjetas en
  inglés, como el resto de la pista.
- Tests que la ampliación debe seguir pasando o actualizar: longitud de la clave
  (`GCTI answer-length cues` en `content.test.ts`), vídeos fijados a su lección, siglas
  (`acronyms.test.ts`: toda sigla nueva va al glosario), ids únicos, y los totales de la pista donde
  estén fijados.
- Escenario: los ejemplos siguen el canon de VELVET CICADA (`docs/superpowers/canon/velvet-cicada.md`;
  Meridian Dynamics). Un ejemplo que no encaje dice que es otro caso.
- Los enlaces `?block=` los genera la búsqueda en tiempo de ejecución (`lib/courseSearch.ts`), así que
  insertar bloques en medio de una lección es seguro. Los vídeos se mueven con su texto.

## Enfoques considerados

- **A. Ampliar las lecciones donde están (elegido).** Un solo sitio donde estudiar e imprimir. Exige
  cuidado con vídeos, ids y tests, y es el más caro.
- B. Una lección de profundización por sección. Menos riesgo, pero el temario se lee dos veces y el
  impreso queda partido.
- C. Un manual imprimible aparte y luego el banco. Antes hay papel, pero app y manual divergen.

## Cómo se hace (decidido)

- **Por secciones, un PR cada una**, en este orden: `s1` → `s4` → `s2` → `s5` → `s3` (de la más floja
  a la más completa). La infraestructura común (simulacro 82/180, página imprimible, índice,
  `objectiveIds` 1–9, test de cobertura por objetivo) va en el primer PR.
- Por sección: dossier de fuentes → un escritor por lección (subagentes en paralelo, un fichero cada
  uno) → revisor de exactitud contra las fuentes (solo lectura) → **pasada a ciegas**: un revisor que
  solo lee las lecciones responde el quiz y el banco de la sección; objetivo ≥ 95 % y cada fallo se
  arregla en la lección o en la pregunta.
- Edición en el sitio: se reescriben los bloques de `s1.ts`…`s5.ts`; las preguntas que se conservan
  mantienen su id, las nuevas siguen la numeración (`s1m1q7`…). El banco vive aparte
  (`src/data/gcti-bank/sN.ts`, ids `gb-sN-NNN`) y se suma a `examBank` en `tracks.ts`.
- Merge: Lidia lo pide PR a PR (fusionar en `main` publica la web).

## Decisiones tras la revisión del diseño (mías, Lidia puede corregirlas)

- **Fuentes.** *Qué* enseñar lo marcan los 9 objetivos de giac.org y el temario público de FOR578 en
  sans.org (solo como lista de temas, nunca como texto). *Cómo* se enseña sale de fuentes citables:
  primarias cuando existen (paper de la Kill Chain de Hutchins et al., Diamond Model de Caltagirone
  et al., ICD 203, Heuer, MITRE ATT&CK, OASIS STIX/TAXII, FIRST TLP, documentación de MISP) y también
  secundarias reconocidas (libros publicados de CTI, informes de fabricantes, ISAC, CISA), citadas como
  tales en el dossier. Un tema sin fuente citable no se enseña como hecho.
- **Simulacro.** Sigue muestreando por los 5 dominios del curso con peso 0,2; `objectiveIds` 1–9 sirve
  para el test de cobertura (≥ 15 por objetivo en el banco), no para el muestreo. No cambia `Domain`
  ni los medidores de preparación.
- **Preguntas existentes.** Las que ya están al nivel se quedan con su id. Las de pura definición que no
  valgan se retiran y las nuevas llevan id nuevo; nunca se reescribe una pregunta distinta bajo un id
  viejo. El progreso del quiz se guarda por lección (`quizBest`), así que retirar ids no rompe nada.
- **Nivelación y lecciones nuevas.** La exención se queda como está: quien ya convalidó `s1` o `s3`
  tendrá que leer `s1m6`/`s3m6`, que son contenido nuevo. Sin migración del store. La nivelación sigue
  eximiendo las lecciones ampliadas (aprobar con ≥ 80 % sigue demostrando dominio de la sección).
- **Recuento de palabras.** Cuenta el texto de la lección base (párrafos, listas, tablas, callouts);
  no cuentan checkpoints, bloques de código, vídeos ni las ampliaciones prácticas.

## Criterio de éxito

- Cada objetivo GIAC tiene al menos un apartado de lección que lo enseña y ≥ 15 preguntas en el banco.
- Ninguna lección de `s1`–`s5` por debajo de 1.800 palabras.
- La pasada a ciegas acierta ≥ 95 % del quiz y del banco de cada sección.
- Simulacro completo de 82 preguntas en 180 minutos, con al menos 142 preguntas no vistas en quiz
  (60 nivelación + banco) para que dos simulacros seguidos no se repitan mucho.
- La sección impresa se lee bien en A4 y el índice encuentra cada término del glosario GCTI.

## Para quien lo construya

- El plan detalla, por sección, el esquema de cada lección (apartados y qué objetivo cubren), la lista
  de fuentes y el reparto del banco.
- Decides tú: el formato exacto del índice (apartado vs. número de página impresa), cómo se ve la
  página imprimible, el número exacto de preguntas por lección dentro de 10–12, y si alguna lección
  más allá de `s1m6`/`s3m6` merece partirse en dos.
- Fecha de examen: Lidia no ha dado ninguna; no hay plazo.
