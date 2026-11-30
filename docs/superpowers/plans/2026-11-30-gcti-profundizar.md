# Profundizar GCTI — plan de implementación

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** que la pista GCTI sea la fuente completa para aprobar el GIAC GCTI sin los libros de FOR578: lecciones largas, preguntas de escenario, banco reservado, simulacro 82/180 y versión imprimible.

**Architecture:** las lecciones se reescriben en su sitio (`src/data/s1.ts`…`s5.ts`); el banco reservado vive en `src/data/gcti-bank/` y se suma a `examBank`; un test (`src/data/gcti-deep.test.ts`) aplica las reglas del diseño solo a las secciones ya profundizadas (`GCTI_DEEPENED`), así cada PR de sección pasa CI por sí solo. La impresión es una página nueva que pinta las lecciones sin interactividad más un índice de términos generado del glosario.

**Tech Stack:** Vite 7 · React 19 · TypeScript strict · Tailwind 4 · vitest · react-router-dom 7 (HashRouter).

**Spec:** `docs/superpowers/specs/2026-11-30-gcti-profundizar-design.md`

## Global Constraints

- Lecciones en español con la terminología en inglés; preguntas, opciones y tarjetas en inglés.
- Ninguna lección de `s1`–`s5` por debajo de **1.800** palabras de texto base (p, h, list, table, callout, quote; sin check, code, video, links ni ampliaciones prácticas); objetivo 1.800–3.000.
- Quiz por lección: **10–12** preguntas; **≥ 60 %** con `cognitiveLevel` `apply` o `analyze`; todas con `cognitiveLevel` y `objectiveIds` (`'GCTI-1'`…`'GCTI-9'`).
- Banco: ≈ **40** preguntas nuevas por sección, ids `gb-sN-NNN`, nunca en un quiz; al terminar, **≥ 15** por objetivo.
- Simulacro completo **82 preguntas / 180 minutos**; `passPct` se queda en **75**.
- Nada de SANS/FOR578 reproducido ni parafraseado; cada dato con fuente en el dossier `docs/superpowers/sources/2026-11-30-gcti-fuentes.md`.
- Ids de lección y de pregunta conservada no cambian; las preguntas retiradas no se reutilizan; nunca una pregunta distinta bajo un id viejo.
- Ejemplos dentro del canon VELVET CICADA (`docs/superpowers/canon/velvet-cicada.md`) o marcados como otro caso.
- Toda sigla nueva → glosario GCTI y `src/data/acronyms.test.ts`.
- Un PR por sección (orden `s1` → `s4` → `s2` → `s5` → `s3`); merge solo cuando Lidia lo pida.
- Bash: nada de backticks en comandos en línea (escribir scripts a fichero).

## Review Focus

1. **Vídeos tras reescribir una lección:** cada vídeo sigue en su lección y junto al texto que resume (el test de `content.test.ts` fija la lección; el revisor comprueba el contexto). → Task 4/5 paso de revisión.
2. **La clave delatada por longitud en preguntas nuevas, también en el banco:** el test `GCTI answer-length cues` se extiende al banco. → Task 2.
3. **Una pregunta del banco que es la de un quiz con otras palabras:** test de prompt idéntico + el revisor a ciegas marca parecidos. → Task 2 y Task 5.
4. **Simulacro de 82 cuando aún solo hay una sección profundizada:** `sampleExam('gcti', 82, seed)` devuelve 82 preguntas únicas. → Task 2.
5. **Tablas anchas o bloques de código largos en A4:** la página imprimible no corta columnas. → Task 3 paso de comprobación visual.

---

### Task 1: Mapa de objetivos y dossier de fuentes de `s1`

**Files:**
- Create: `docs/superpowers/plans/2026-11-30-gcti-mapa-objetivos.md`
- Create: `docs/superpowers/sources/2026-11-30-gcti-fuentes.md`

**Interfaces:**
- Produces: el mapa (por objetivo GCTI-1…9: qué enseña ya cada lección, qué falta, en qué lección va) y, por lección de `s1` (incluida `s1m6`), el esquema de apartados con el objetivo de cada uno; el dossier con la lista de fuentes por sección (url o referencia bibliográfica, fecha de consulta, qué datos sostiene).

- [ ] **Step 1:** leer los 9 objetivos (texto del diseño) y las 27 lecciones; escribir el mapa con una tabla `Objetivo · Lecciones que lo enseñan hoy · Falta · Dónde va`. Incluir los arreglos abiertos de `docs/reviews/2026-11-30-cobertura-preguntas.md` que caen en GCTI (`pl-s1q5`, `pl-s1q2`, `s2m3` «activity thread», `pl-s2q10`, `s3m1q6`, `pl-s3q7`, `pl-s4q7`, `pl-s5q6`, `pl-s5q7`, `pl-s5q11`, `s4m4` control 2) con la lección donde se arreglan.
- [ ] **Step 2:** esquema de `s1m1`–`s1m6`: 5–8 apartados por lección, con su objetivo y las 2–3 preguntas de examen que debe permitir.
- [ ] **Step 3:** dossier `s1`: fuentes consultadas de verdad (fetch), mínimo: ICD 203, Joint Publication 2-0 (ciclo de inteligencia), Robert M. Lee «The Sliding Scale of Cyber Security» (SANS Reading Room, público), Heuer, guía TLP 2.0 de FIRST, documentación pública de NetFlow/Zeek/Sysmon para `s1m6`. Cada entrada: qué afirmación sostiene.
- [ ] **Step 4:** commit `docs: mapa de objetivos GCTI y fuentes de s1`.

### Task 2: Motor — banco, reglas, simulacro 82/180

**Files:**
- Create: `src/lib/lessonText.ts`, `src/data/gcti-objectives.ts`, `src/data/gcti-bank/index.ts`, `src/data/gcti-deep.test.ts`
- Modify: `src/lib/courseSearch.ts` (usar `blockText` de `lessonText.ts`), `src/data/tracks.ts` (`examBank`, `exam.full`), `src/data/content.test.ts:540-590` (extender `GCTI answer-length cues` al banco)

**Interfaces:**
- Produces:
  - `blockText(block: Block): string` y `lessonWords(mod: Module): number` en `lib/lessonText.ts` (cuenta p, h, list, table, callout, quote).
  - `GCTI_OBJECTIVES: { id: GctiObjectiveId; title: string }[]` y `type GctiObjectiveId = 'GCTI-1' | … | 'GCTI-9'` en `data/gcti-objectives.ts` (títulos en inglés, exactos del diseño).
  - `GCTI_BANK: Question[]` en `data/gcti-bank/index.ts` (hoy `[]`; cada sección añade `...SN_BANK` de `gcti-bank/sN.ts`).
  - `GCTI_DEEPENED: string[]` exportado desde `data/gcti-bank/index.ts` (hoy `[]`).
  - `GCTI_BASE_MODULES: Module[]` exportado desde `tracks.ts`: los módulos de `s1`–`s6` antes de `withPracticalExpansion` (para contar palabras base).

- [ ] **Step 1: tests que fallan** en `gcti-deep.test.ts`:

```ts
it('full mock is 82 questions in 180 minutes', () => {
  expect(TRACKS.gcti.exam.full).toEqual({ n: 82, minutes: 180 });
  const qs = sampleExam('gcti', 82, 'deep');
  expect(qs).toHaveLength(82);
  expect(new Set(qs.map((q) => q.id)).size).toBe(82);
});
it('examBank = placement + GCTI_BANK', () => {
  expect(TRACKS.gcti.examBank).toHaveLength(60 + GCTI_BANK.length);
});
it('bank ids follow gb-sN-NNN, are unique and never appear in a quiz', () => { /* regex /^gb-s[1-5]-\d{3}$/, Set size, no id or identical prompt in TRACKS.gcti.modules quiz */ });
it('bank questions carry cognitiveLevel and GCTI objectiveIds, domain = their section domain', () => {});
describe.each(GCTI_DEEPENED)('deepened section %s', (sid) => {
  it('every lesson s1–s5 has ≥ 1800 base words', () => {});        // GCTI_BASE_MODULES, lessonWords
  it('quiz has 10–12 questions, all tagged, ≥ 60 % apply/analyze', () => {});
  it('bank has ≥ 40 questions for the section', () => {});
});
it('when all five sections are deepened, every objective has ≥ 15 bank questions', () => {
  if (GCTI_DEEPENED.length < 5) return;
  /* count per objectiveIds over GCTI_BANK */
});
```

- [ ] **Step 2:** `npx vitest run src/data/gcti-deep.test.ts` → FAIL (módulos inexistentes / `full` 50/60).
- [ ] **Step 3:** implementar los ficheros de *Produces*; en `tracks.ts`: `examBank: [...GCTI_PLACEMENT.flatMap((b) => b.questions), ...GCTI_BANK]`, `full: { n: 82, minutes: 180 }`, y actualizar `realFormat` («82 preguntas en 3 horas, como el examen real»). Extender `GCTI answer-length cues` con un tercer grupo `['bank', GCTI_BANK]`.
- [ ] **Step 4:** `npm test` → todo verde (con `GCTI_DEEPENED = []` las reglas por sección no se aplican).
- [ ] **Step 5:** commit `feat(gcti): banco reservado, reglas de profundidad y simulacro 82/180`.

### Task 3: Versión imprimible e índice de términos

**Files:**
- Create: `src/lib/printIndex.ts`, `src/lib/printIndex.test.ts`, `src/pages/PrintSectionPage.tsx`, `src/components/PrintBlocks.tsx`
- Modify: `src/App.tsx` (rutas `/print/:sectionId` y `/print/index`), `src/pages/SectionPage.tsx` (enlace «🖨️ Versión imprimible» solo si `track === 'gcti'`), `src/index.css` (reglas `.print-page`: A4, tablas `width:100%`, `word-break: break-word`, `pre { white-space: pre-wrap }`, salto de página por lección)

**Interfaces:**
- Consumes: `blockText` de Task 2.
- Produces: `buildIndex(modules: Module[], glossary: GlossaryEntry[]): IndexEntry[]` con `interface IndexEntry { term: string; refs: { moduleId: string; lesson: string; heading: string | null }[] }`, ordenado alfabéticamente.

- [ ] **Step 1: tests que fallan** (`printIndex.test.ts`):

```ts
it('finds a term case-insensitively as a whole word and cites the nearest heading above it', () => {
  // module with blocks [h 'Niveles', p 'The tactical level…'] + entry 'Tactical' → ref heading 'Niveles'
});
it('matches either the term before the parenthesis or the acronym inside it', () => {
  // 'TLP (Traffic Light Protocol)' matches 'TLP' and 'Traffic Light Protocol'
});
it('lists one ref per lesson and drops terms with no hit', () => {});
it('ignores check, code and video blocks', () => {});
```

- [ ] **Step 2:** `npx vitest run src/lib/printIndex.test.ts` → FAIL.
- [ ] **Step 3:** implementar `buildIndex`; `PrintBlocks` pinta p/h/list/table/callout/quote/code con `md.tsx`, omite check/video/links/yara-practice/suricata-practice; `PrintSectionPage` pinta título de sección, sus lecciones en orden (`S1·L3 Título`), y al final el índice de esa sección; `/print/index` pinta el índice de toda la pista GCTI. La página usa fondo blanco también en pantalla (lo que se ve es lo que se imprime) y un botón «Imprimir» (`window.print()`, `no-print`).
- [ ] **Step 4:** `npm test` verde; `preview_start intelforge-dev`, abrir `#/print/s3` (la sección más larga hoy) y `#/print/index`, captura; comprobar que ninguna tabla ni bloque de código sale del ancho de la página.
- [ ] **Step 5:** commit `feat(gcti): versión imprimible por sección e índice de términos`.

### Task 4: Escribir `s1` (seis lecciones)

**Files:**
- Modify: `src/data/s1.ts` (reescritura en el sitio de `s1m1`–`s1m5`, `s1m6` nuevo al final de `S1_MODULES`), `src/data/glossary.ts`, `src/data/flashcards.ts`, `src/data/acronyms.test.ts`
- Create: `src/data/gcti-bank/s1.ts` (`S1_BANK`)

**Interfaces:**
- Consumes: esquema y fuentes de Task 1; `GCTI_DEEPENED`, `GCTI_BANK` de Task 2.

- [ ] **Step 1:** un subagente escritor por lección (6, en paralelo; cada uno solo toca su lección — `s1.ts` se parte en trozos con marcadores y el controlador los une, o cada escritor devuelve el `Module` y el controlador lo pega) con: el esquema de su lección, el dossier, el canon, las reglas de Global Constraints, los vídeos de esa lección (que deben quedar, con su texto vecino) y las preguntas que se conservan (lista de ids). Entregan: bloques, 4–6 checkpoints, quiz 10–12, 2–4 tarjetas nuevas y términos de glosario nuevos.
- [ ] **Step 2:** un subagente escribe `S1_BANK` (≥ 40, `gb-s1-001`…, `domain: 'Requirements'` salvo `s1m6` cuyas preguntas llevan el dominio que dé el mapa), repartido por objetivos según el mapa, sin repetir escenarios del quiz.
- [ ] **Step 3:** añadir `'s1'` a `GCTI_DEEPENED` y `...S1_BANK` a `GCTI_BANK`; `npm test` → verde (palabras, quiz, banco, longitud de clave, vídeos, siglas). Arreglar hasta verde.
- [ ] **Step 4:** commit `feat(gcti): s1 profundizada (s1m1–s1m6) y su banco`.

### Task 5: Revisión de `s1` y PR

**Files:** los de Task 4 según hallazgos; `CLAUDE.md` (línea de estado GCTI: totales nuevos, `GCTI_DEEPENED`, banco, `/print`), `docs/superpowers/plans/2026-11-30-gcti-mapa-objetivos.md` (marcar `s1` hecha).

- [ ] **Step 1:** revisor de exactitud (solo lectura) con las lecciones, el banco y el dossier: cada afirmación contra su fuente; nada parafraseado de SANS; canon; vídeos junto a su texto.
- [ ] **Step 2:** pasada a ciegas: un subagente que solo recibe el texto de las lecciones de `s1` (sin explicaciones ni claves) responde quiz + banco + nivelación `pl-s1`; se compara con las claves; objetivo ≥ 95 %. Cada fallo: arreglar la lección o la pregunta. Marca también preguntas de banco que sean un quiz reescrito.
- [ ] **Step 3:** aplicar arreglos; `npm test` y `npm run build` verdes.
- [ ] **Step 4:** comprobar en el navegador `#/learn/s1m6`, `#/quiz/s1m1`, `#/print/s1`; captura.
- [ ] **Step 5:** commit, push `-u origin gcti-profundizar`, PR «GCTI: s1 profundizada, banco, simulacro 82/180 e impresión». No fusionar: pedir a Lidia.

### Tasks 6–9: `s4`, `s2`, `s5`, `s3`

Cada una, en su propia rama desde `origin/main` tras el merge anterior, repite Task 1 (solo esquema y dossier de la sección; el mapa ya existe), Task 4 y Task 5 con estos datos:

| Task | Sección | Dominio | Lecciones | Fuentes mínimas | Arreglos de la revisión |
|---|---|---|---|---|---|
| 6 | `s4` | Analysis | `s4m1`–`s4m5` | Heuer; ICD 203; Tradecraft Primer (CIA, 2009); MITRE ATT&CK Groups; informes públicos de atribución citados por su autor | `pl-s4q7`, `s4m4` control 2 |
| 7 | `s2` | Intrusion Analysis | `s2m1`–`s2m5` | Hutchins, Cloppert, Amin (2011); Caltagirone, Pendergast, Betz (2013); MITRE ATT&CK; Bianco «Pyramid of Pain» | `s2m3` «activity thread», `pl-s2q10` |
| 8 | `s5` | Dissemination | `s5m1`–`s5m5` | ICD 203/208; FIRST TLP 2.0; STIX 2.1; Sigma spec; informes públicos de los casos de `s5m4` | `pl-s5q6`, `pl-s5q7`, `pl-s5q11` |
| 9 | `s3` | Collection | `s3m1`–`s3m5` + `s3m6` «Pivoting y análisis de enlaces» | OASIS STIX/TAXII 2.1; MISP docs; Maltego docs; RFC 6962/9162 (CT); RDAP RFC 9082/9083; YARA docs | `s3m1q6`, `pl-s3q7`; TLP:CLEAR en `s3m4q2` |

Nota (2026-11-30): los «arreglos de la revisión» de la tabla ya estaban aplicados en `main` (f8c59b95); cada sección solo comprueba que siguen bien.

Task 9 cierra el proyecto: con `GCTI_DEEPENED` completo se activa el test «≥ 15 por objetivo»; si falla, añadir preguntas al banco donde falten. Añade también el test `every GCTI glossary term has at least one index ref` (`buildIndex(GCTI modules, TRACKS.gcti.glossary)` contiene todos los términos) y, si falla, enseña el término en su lección o corrige la entrada del glosario.
