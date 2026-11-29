# Bloque `op5` «Identidad corporativa»: plan de implementación

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Añadir a la pista `opo` el bloque `op5` (cinco lecciones, tres labs, tarjetas, glosario, jefe y dos
supuestos) sobre directorios y LDAP, Active Directory, Kerberos, identidad en la nube y federación, MFA, modelos de
control de acceso y acceso condicional. Es el último bloque por tema: con él se llenan los seis dominios del simulacro.

**Architecture:** Igual que `op2` (`docs/superpowers/plans/2026-11-27-opo-op2-infraestructuras.md`): un archivo por
lección en `src/data/opo/op5-mN.ts`, agregador `op5.ts`, `op5-cards.ts`, `labs-op5.ts` + `op5-labs.test.ts`, supuestos en
`src/data/opo/supuestos/op5sN.ts` + `src/data/opo/op5sN.calc.test.ts`. Dossier antes de escribir; piezas en paralelo,
un archivo por subagente; el controlador conecta, ejecuta las pruebas y confirma.

**Tech Stack:** Vite 7 · React 19 · TypeScript estricto · Vitest. Node vía fnm (`eval "$(fnm env)"`).

**Spec:** `docs/superpowers/specs/2026-11-29-opo-op5-identidad-design.md`

**Worktree:** `C:/Users/lidie/AppData/Local/Temp/alertopolis-voz/op5-identidad`, rama `opo-op5-identidad` desde
`origin/main` (a1ac00d5, con op1–op4 y op6).

## Global Constraints

- Todo en español, preguntas incluidas; protocolos y siglas en su forma habitual, desarrolladas la primera vez.
- Ninguna cifra (puerto, código, tipo de mensaje, valor por defecto, plazo) de memoria: de los dossiers
  `docs/superpowers/sources/2026-11-29-op5-fuentes.md` (estándares) y `…-op5-fuentes-microsoft.md` (Microsoft), con su
  fuente. Lo de Microsoft (AD DS, Entra ID, acceso condicional, LAPS, valores por defecto) se rotula
  «valor del fabricante: Microsoft» o equivalente claro. Lo marcado `⚠ sin fuente` no se pregunta.
- Nunca nombrar una convocatoria ni «como en el examen»/«tipo examen».
- Escenario: canon `docs/superpowers/canon/arcedo.md`, sobre todo §7f (directorio, cuentas, directiva, NOM-APP, nube como
  supuesto), §7c (DC1/DC2, DNS, RADIUS) y §7b (organización de la seguridad). Nada de sistemas nuevos fuera del canon; un
  ejemplo que necesite otra cosa dice «supuesto».
- Siglas que chocan (spec, «Decisiones mías»): el modelo obligatorio se escribe sin sigla MAC; el PAC de Kerberos va
  como «PAC de Kerberos (Privilege Attribute Certificate)»; AS de Kerberos solo en `AS-REQ`/`AS-REP` y «servicio de
  autenticación»; el acceso condicional nunca en siglas.
- Ids: sección `op5`, `num: 5`, entre `op4` y `op6` en `OP_SECTIONS`; lecciones `op5m1`…`op5m5`; preguntas `op5mNqK`;
  tarjetas `fco501`…; labs `opl5a`…`opl5c`; supuestos `op5s1`, `op5s2`. Dominio: `'Identidad corporativa'`.
- Cada lección: `objectives` ≥ 4, `check` ≥ 4, `table` ≥ 2, 8 preguntas de 4 opciones, correcta en ≥ 3 posiciones,
  `links` a Security+ (`/learn/sp4m8`) y a las lecciones de la pista donde ya se explica algo (tabla del spec).
- `ca` solo confirmado (Viquipèdia en catalán).
- Commits con `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`; PR sin merge.

## Review Focus

1. Un valor de Microsoft presentado como estándar, o una cifra que no coincide con su fuente.
2. Estado de normas: RFC sustituidas, revisión de NIST SP 800-63, nivel de WebAuthn, OAuth 2.1.
3. Repetir `sp4m8` en vez de profundizar; contradicciones con `op3m2`/`op3m4`/`op3m5`/`op2m3`/`op6m3`/`op6m7`.
4. Hechos del Consorcio fuera de §7f; la nube presentada como hecho en vez de supuesto.
5. Respuestas de un supuesto visibles antes de su fase (`validateSupuesto` + revisión).

---

### Task 1: Dossiers de fuentes (dos subagentes) — HECHO cuando existan los dos archivos
- [ ] Estándares: LDAPv3 (4510–4519), Kerberos (4120 y actualizaciones), SAML 2.0, OAuth 2.0 (6749, 6750, 7636, 9700,
  7519, 9068; estado de 2.1), OIDC Core, SCIM (7642–7644), HOTP/TOTP, WebAuthn/CTAP, NIST SP 800-63 vigente, RBAC
  (INCITS 359), SP 800-162, RADIUS (estado), punteros al ENS desde el dossier de op6.
- [ ] Microsoft: AD DS, FSMO, GC, grupos, GPO, directivas, Kerberos/NTLM/firma LDAP, niveles y LAPS, Entra ID, identidad
  híbrida, métodos de MFA, acceso condicional. Con URL y «Cambios recientes».

### Task 2: Canon §7f — HECHO (2026-11-29, antes de escribir)

### Task 3: Lecciones `op5m1`–`op5m5` (en paralelo, un subagente por archivo)
**Files:** Create `src/data/opo/op5-m1.ts` (`OP5_M1`) … `op5-m5.ts` (`OP5_M5`). Contenido mínimo: tabla del spec.
- [ ] Brief común (abajo) + fila de la lección. Sin commit; `npx tsc --noEmit -p .` limpio.
- [ ] Revisión de exactitud por lección contra los dossiers; ronda de correcciones; re-revisión acotada.

### Task 4: Conexión y prueba de forma (controlador)
**Files:** Create `src/data/opo/op5.ts` (`OP5_MODULES`); Modify `sections.ts` (sección `op5` con jefe LLAVE MAESTRA /
LA CUENTA QUE NADIE DIO DE BAJA), `tracks.ts`, `practical.test.ts`, `opo.test.ts` (test «block 5 (identidad)…»).

### Task 5: Labs (un subagente)
**Files:** Create `src/data/opo/labs-op5.ts` (`OP5_LABS`, `OP5_ORDER_DATA`, `OP5_CLASSIFY_DATA`), `op5-labs.test.ts`;
el controlador modifica `opo/labs.ts`, `lab-guides.ts`, `src/lib/labChallenge.test.ts` (41 → 44).
- [ ] `opl5a` order (8 momentos de Kerberos: de `AS-REQ` con preautenticación al acceso al recurso); `opl5b` classify
  (12 requisitos → DAC, control de acceso obligatorio, RBAC, ABAC); `opl5c` classify (12 situaciones → LDAP, Kerberos,
  SAML, OIDC/OAuth, SCIM, RADIUS). `why` por elemento con su fuente. Modelo: `labs-op2.ts` y `op2-labs.test.ts`.

### Task 6: Supuestos `op5s1` (diseño) y `op5s2` (avería) (dos subagentes)
**Files:** Create `src/data/opo/supuestos/op5sN.ts`, `src/data/opo/op5sN.calc.test.ts`; el controlador registra
`meta.ts` y `LOADERS`.
- [ ] Según `docs/supuestos.md` y `op2s1.ts`/`op2s2.ts`; 4–6 fases, 100 puntos, `minutes: 60`, `version: 1`,
  `sectionIds: ['op5']`, `refs` a `/learn/op5mN` y a la fuente. Test temporal con `validateSupuesto`, luego borrarlo.

### Task 7: Tarjetas, glosario y siglas (un subagente, después de las lecciones)
**Files:** Create `src/data/opo/op5-cards.ts` (`OP5_FLASHCARDS`, `OP5_GLOSSARY`); el controlador modifica `tracks.ts`,
`acronyms.test.ts`, `opo.test.ts` (totales exactos).

### Task 8: Canon, documentación, revisión final y PR
- [ ] Citas de las piezas en §7f y §9 (desde el punto 99); pasada de coherencia entre piezas.
- [ ] `CLAUDE.md` y `README.md` con `op5` y los totales; `npm test`, `npm run build`.
- [ ] Prueba de navegador (entrada temporal en `.claude/launch.json` del checkout principal, restaurarla enseguida).
- [ ] Revisión final; correcciones; push y PR. Sin merge.

---

## Brief común para los redactores (copiar en cada prompt)

Trabajas en el worktree `C:/Users/lidie/AppData/Local/Temp/alertopolis-voz/op5-identidad` (repo Alertópolis, curso
gratuito de estudio en español). Escribes **un solo archivo** y no haces commit ni tocas otros archivos. Lee antes:
`CLAUDE.md` (sección «Third track `opo`»), el spec `docs/superpowers/specs/2026-11-29-opo-op5-identidad-design.md`, este
plan (Global Constraints), los dos dossiers `docs/superpowers/sources/2026-11-29-op5-fuentes*.md`, el canon
`docs/superpowers/canon/arcedo.md` §7f, §7c, §7b y §1, `src/lib/types.ts` (tipos `Module`, `Block`, `Question`,
`LabMeta`…) y un modelo del mismo tipo de pieza en `op2` (lección: `src/data/opo/op2-m3.ts`; labs: `labs-op2.ts` +
`op2-labs.test.ts`; supuesto: `supuestos/op2s1.ts` + `op2s1.calc.test.ts` y `docs/supuestos.md`). Reglas:
datos solo de los dossiers (cita la fuente en el texto o en la explicación: «RFC 4511 §4.1.9», «valor del fabricante:
Microsoft»); lo `⚠ sin fuente` no se afirma; escenario solo del canon y lo demás «supuesto»; todo en español natural
y sin anglicismos innecesarios (los términos técnicos en inglés van en cursiva la primera vez, con su traducción);
nunca «examen»/«tipo examen» ni ninguna convocatoria; nivel técnico superior con cifras exactas. Al terminar:
`eval "$(fnm env)"; npx tsc --noEmit -p .` limpio en tu archivo, y devuelve un resumen corto (qué cubre, qué fuentes
usaste, dudas y cualquier hecho de escenario que hayas tenido que suponer).
