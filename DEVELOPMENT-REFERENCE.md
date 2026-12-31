# Development reference — TICourse (Alertópolis, formerly IntelForge Academy)

Guidance for working in this repository. Part of the `D:\LLM projects` collection — see
`../PROJECTS.md` for the cross-project index. The Spanish `README.md` is the authoritative
content/feature doc.

## What this is

**Alertópolis** (renamed from IntelForge Academy on 2026-09-26; storage keys keep the old name on purpose) — a gamified, **unofficial** web study companion with **three tracks** sharing one engine.

- **gcti** — GIAC GCTI (SANS FOR578 Cyber Threat Intelligence). Campaign «Operación VELVET CICADA».
- **secplus** — CompTIA Security+ SY0-701 in domains sp1–sp5 and exam prep sp6. The optional sp7 section covers SY0-801. Campaign «Operación GLASS HARBOR». For authoring recipes see the per-domain specs and plans in `docs/superpowers/`.
- **opo** — Redes y ENS, for public-administration IT syllabuses. Includes practical cases and a mock with negative marking.

The [README](README.md#-qué-incluye) lists the current catalog totals. Run
`node scripts/course-statistics.mjs --write` after changing the catalog.
Lessons are in Spanish. GCTI and Security+ use English exam terminology, quiz questions and flashcards. Redes y ENS uses Spanish questions and cards.

> Independent, original material. **Not affiliated with SANS/GIAC or CompTIA** — keep both
> disclaimers intact (see `README.md` and `TRACKS[*].disclaimer`).

Fully **client-side**, static-deployable. **No backend** — all user progress persists in browser
`localStorage` under the store key `intelforge-v1` (persist **version 4**; `migrateProgress` in
`lib/store.ts` upgrades v1 data by adding `track` and stamping exams, v2 data by adding the
placement test's `exempt` and `placement` fields, and v3 data by adding `practical` (practical XP) and
`supuestos` (best grade per mode)).

## New lesson videos

Start with the [production procedure](video/engine/docs/produccion-blender.md) and its review sheet.
For “Produce el siguiente vídeo pendiente de Alertópolis en local”, follow the
[shared procedure](video/engine/docs/produccion-blender.md#encargo-común-para-las-tres-pistas).
Fetch `origin/main` and run `npm run video:studio -- siguiente` for a new video without a specified slug.
Follow the [local studio guide](video/engine/docs/estudio-local.md) for that slug, through pilot, episode
and local delivery. Respect any narrower brief. Report any listening or editorial decisions still pending.
The minimum for future videos on all three tracks is the released **«NTP y la hora»** (`hora-arcedo`, op3m4).
Use original Blender scenes and the Locutor es-ES voice for synthetic narration by default (episodes already made with Norte keep it, see `video/engine/studio/voces.json`). Honour a
requested human recording or another brief and apply the same quality checks. Verify the actual voice
in the finished media. Leave recorded, approved and published episodes untouched.

The Remotion recipes below describe that engine only. They do not generate the Blender timeline or its voices.
Keep local voice references, editable projects, renders and channel credentials out of Git. Separate local
production, authorised private upload, publication and verified lesson integration.

## Stack & layout

Vite 7 · React 19 · TypeScript (strict) · Tailwind CSS 4 · Zustand (`persist` middleware) ·
react-router-dom 7 (**HashRouter**).

```
src/
  main.tsx, App.tsx        entry + HashRouter routes (11 routes)
  lib/                     engine: types.ts, xp.ts (XP/ranks), srs.ts (SM-2 spaced repetition),
                           store.ts (Zustand persisted store), util.ts, md.tsx (markdown-lite)
  data/                    CONTENT as data:
    tracks.ts              TRACKS registry (TrackMeta per track: sections, modules, cards,
                           glossary, labs, domains+weights, exam config, campaign, ranks)
    course.ts              global lookups (ids unique across tracks) + track-scoped helpers
                           (sectionsOf, modulesOfTrack, examReadiness(track), sampleExam)
    course-gcti.ts, s1–s6.ts, flashcards.ts, glossary.ts   GCTI content
    secplus/               Security+ content: sections.ts, spN.ts (= spN-partK.ts aggregators),
                           sp6.ts, flashcards.ts + glossary.ts (spread spN-cards.ts),
                           labs.ts (spreads labs-spN.ts)
    labs.ts                GCTI_LABS + merged LABS/CLASSIFY_DATA/ORDER_DATA/SELECT_DATA (both tracks)
    achievements.ts, quests.ts
  components/              Layout (TrackSwitcher, useTrack, useSyncTrack), Toasts,
                           BlockRenderer, QuizEngine, Bits, labs/ (8 lab engines)
  pages/                   Dashboard, Section, Module, Quiz, Lab, Boss, Exam, Cards, Glossary,
                           Achievements, Profile
dist/                      prebuilt static output
.claude/                   launch.json (intelforge-dev, port 5173), settings.local.json
```

Routes: Dashboard `/`, Section, Module/learn, Quiz, Lab, Boss, Exam, Cards, Glossary,
Achievements, Profile. ~13k lines across ~45 files; the bulk is content data.

## How to run

```bash
npm install
npm run dev      # http://localhost:5173  (or use .claude/launch.json -> intelforge-dev)
npm run build    # tsc --noEmit && vite build  -> static dist/
npm run preview  # preview the production build
npm test         # vitest (content integrity, exam sampling, store migration, achievements)
```

Node comes from **fnm**; in Bash run `eval "$(fnm env)"` first if `npm` is not on PATH. The
Browser-pane launch config `intelforge-dev` lives in `../.claude/launch.json` (root), port 5173.

**Deployed at https://llopez-s.github.io/ticourse/** (repo `llopez-s/ticourse`, public). Every
push to `main` runs `.github/workflows/deploy.yml`: `npm ci` → `npm test` → `npm run build` →
Pages. `vite.config.ts` sets `base` to `/ticourse/` for that sub-path; build with
`BASE_PATH=/ npm run build` for a root-hosted deploy. HashRouter avoids server rewrite rules.

## Architecture notes (read before editing content)

- **Tracks.** `TrackId = 'gcti' | 'secplus' | 'opo'`. The active track is `store.track` (persisted);
  `useTrack()` returns its `TrackMeta`; content pages call `useSyncTrack(sectionId)` so deep
  links switch tracks. Progress maps (`lessons`, `quizBest`, `labs`, `bosses`, `srs`) are keyed by
  globally unique ids, so they are per-track for free; XP/level/streak/quests/calibration are one
  shared profile. `ExamResult.track` scopes exam history. Rank *names* come from
  `TRACKS[t].ranks` (same level thresholds).
- **Id conventions (must stay globally unique):** GCTI `s1`/`s1m1`/`s1m1q1`/`fc101`/`lab1a`;
  Security+ `sp1`/`sp1m1`/`sp1m1q1`/`fcp101`/`spl1a`; achievements `sp-*`.
- **Content-as-data.** Lessons are structured `Block[]` unions (paragraph, table, code, callout,
  inline checkpoint) rendered by `components/BlockRenderer.tsx`. Quizzes are typed `Question[]`
  tagged by `Domain` (5 GCTI + 5 SY0-701 domains). `sampleExam(track, n, seed)` samples by the
  track's official domain weights (Sec+ 12/22/18/28/20), capped at available questions, skipping
  empty domains. **Mock exam (2026-11-30):** each domain is filled first from the track's reserved
  `examBank` (questions that never appear in a lesson quiz; GCTI starts with its placement
  questions; opo's is `OPO_BANK`, 40 per block) and only then from the lesson quizzes. `ExamPage` passes one
  seed per attempt, so the choice order changes on every retry (Security+ forms shuffle by attempt
  id too). `exam.penalty` (opo: 1/3) turns on negative marking and a «Dejar en blanco» button;
  `ExamResult.pct` is then the net score (`lib/examScore.ts`, floored at 0) and the optional
  `wrong`/`blank`/`penalty` fields are stored. Banner, history colour and exam XP all read the
  track's `exam.passPct`. To add/edit course material, edit `src/data/**/*.ts` — don't hardcode content in
  components. **To add a Security+ domain N (recipe used for D2):** write a plan like
  `docs/superpowers/plans/2026-09-04-security-plus-domain2.md` (lesson outlines, labs, card
  list); scaffold `data/secplus/spN-part1..4.ts` (2 lessons each), `spN.ts` aggregator,
  `spN-cards.ts` (`SPN_FLASHCARDS`, `SPN_GLOSSARY`), `labs-spN.ts` (`SPN_LABS`, data maps);
  spread them into `secplus/flashcards.ts`, `secplus/glossary.ts`, `secplus/labs.ts`, and add
  `SPN_MODULES` to `TRACKS.secplus.modules`; add a completeness test in `content.test.ts`; then
  dispatch parallel content subagents (one per file) + one read-only accuracy reviewer.
- **Gamification engine** is the differentiator:
  - **Confidence-betting** on answers (Possible / Likely / Almost certain, ±XP) — doubles as
    **ICD 203 estimative-language calibration** training.
  - XP with **7 analyst ranks**; narrative campaign ("Operación VELVET CICADA") where each
    section's **boss battle** unlocks a dossier fragment.
  - Daily **streaks** with freezes; rotating daily **quests**; **29 achievements**
    (23 general + 3 Security+ `sp-*` + 2 placement `pl-*` + 1 practical case);
    per-section exam-readiness meters.
- **Placement test.** `TRACKS[t].placement` holds one `PlacementBlock` (12 dedicated questions,
  never reused from the lesson bank) per content section. Passing at ≥80% lets the learner
  *convalidate* that section's theory: `store.exempt` maps moduleId → `ExemptEntry`, read
  everywhere through `isDone`/`exemptScore` in `lib/placement.ts`. Labs and bosses are never
  exempted. Exemption is revocable, which is why `mergeProgress` is **no longer monotonic for
  `exempt`** — that field is last-write-wins by `at`. Persist version **4**. Both tracks now
  ship one: `SP_PLACEMENT` (`secplus/placement.ts`) and `GCTI_PLACEMENT` (`placement-gcti.ts`,
  spreading `placement-gcti-sN.ts`). A track with an empty `placement` still degrades cleanly —
  the Dashboard, Profile and `/placement` all check for it.
  **ACTIC does not use `placement`/`exempt`.** Its credits are per indicator and live in the ACTIC
  workbook (`alertopolis:actic:v1`), derived by `diagnosticAwards` in `lib/actic/credits.ts` from
  the saved answers: first question (`diag-*`/`extra-*`), second question (`retry-<code>`), mission
  and district tests (`lib/actic/validation.ts`, ≥80% of blocks) and `proven-<code>` for blocks
  fully right in a mock or in the first attempt of a challenge. Mocks and challenges can therefore
  credit blocks, but are never credited themselves, and no credit grants XP.
- **SM-2 spaced repetition** (`lib/srs.ts`) drives flashcards (10 new cards/day).
- State shape and persistence live in `lib/store.ts` (Zustand + `persist`, key `intelforge-v1`).
  Changing the store shape can invalidate a user's saved progress — migrate carefully.

- **Brand (matches the YouTube channel art).** `lib/brand.ts` holds `APP_NAME`, `APP_WORDMARK` +
  `WORDMARK_PARTS` (ALERT white / ÓPOLIS cyan), `APP_TAGLINE` ("Ciberseguridad en español, con chispa") and
  `SITE_URL`. `components/Brand.tsx` draws the lockup (`BrandMark` = the videos' diamond, `Wordmark`);
  `components/Skyline.tsx` + `lib/skyline.ts` draw the Dashboard's night city (seeded, deterministic; windows
  dim/cyan/amber = routine/data/warning, rose beacon on the tallest tower near the right edge, everything
  left of `RISE_FROM` stays under `LOW_MAX` so text can sit above it). `public/favicon.svg` is the avatar
  (diamond + rose badge); `public/apple-touch-icon.png` and `public/og-image.png` are the channel avatar and
  a banner crop. OG/Twitter meta in `index.html` use absolute `SITE_URL` paths; `brand.test.ts` pins all of it.
  Track icons must not reuse the app's `◆`.

## State & gotchas

- **Studio 2D motion (design `version: 2`, 2026-12-17).** Default zoom/slide/exit, `layout` (`protagonista`/`doble`/`diagrama`), model `ANCHORS` with `pins`/`rings`/`travel`, answer image (`reveal`), `autoSfx` and a stillness check (10 s limit, `still`+`stillWhy`); vocabulary in `video/engine/docs/estudio-local.md` §3, spec `docs/superpowers/specs/2026-12-17-estudio-movimiento-2d-design.md`, plan `docs/superpowers/plans/2026-12-17-estudio-movimiento-2d.md`. Since 2026-12-19, opt-in curved travellers (`curve`, `trail`), six new icons with `color`, and ink `stamps` (module `studio/icons.py`, tests `test_creative.py`); vocabulary in estudio-local.md §3. Since 2026-12-22, opt-in montage and
  gestures: `transition`, `shots` (that pose also renders at 200 %), `layout: "datos"`, `style: "cifra"`, `emphasis`, `enter`, `rowCues`
  (modules `transitions.py`, `shots.py`, `datos.py`, `emphasis.py`, `crop.py`), reusable 3D moves in `maquetas/gestos.py` and the `balanza`
  maquette; guide «Montaje y gestos», spec `docs/superpowers/specs/2026-12-22-estudio-montaje-gestos-design.md`. Never edit `props.py`,
  `models.py`, `cycles.py` or `maquetas/__init__.py` for a new effect: every cached pose would render again.

- **Security+ final forms A/B/C (2026-11-30).** `src/data/security/exams.ts` builds the three 90-item forms
  (`/security/assessment/form-A|B|C`) from `exam-seeds-d1.ts`…`d5.ts`: one seed per slot in slot order (11/20/15/22/18,
  `multi` = select two), and each seed's three cases (A, B, C) carry their **own** four options and Spanish reasons
  (`ExamCase` in `exam-seed.ts`). Before this, the three forms shared one option set per slot and keyed a different
  option each, so A + B answered C by elimination. `content.test.ts` now requires, per slot, at most one shared label
  between any two forms and never one form's key as another form's distractor; closed taxonomies (control types, CIA,
  AAA, risk responses…) use the bare list in one form only and a different angle in the other two. It also caps the
  key being the unique shortest option below 25% per form. Item ids are `exam2-<form>-dN-i` (PBQs `exam2-<form>-pbq-N`)
  and `LEARNING_REVISION` is `sy0-701-learning-2026-11-30-v2`, so attempts on the leaked first revision neither qualify
  in `preparationEvidence` nor mark the new forms as repeats, and `exhausted` only counts current-revision attempts.
  Changing an item's options again means bumping both. The tests compare exact labels only: a key reworded as
  another form's distractor (same concept or scenario) passes them, so content edits need a keyed cross-form read
  as well as a blind answer pass (both done on 2026-11-30, 258/258 keys matched). Out of scope so far: PBQ drag-and-drop, `why.en` in Spanish.

- **Supuestos prácticos (2026-11-26).** A *supuesto* is a practical case: a dossier of documents plus 4-6
  chained phases of typed tasks, in practice mode (correction per phase, hints) or timed *simulacro*.
  Engine: `lib/supuesto.ts` (types + `validateSupuesto`), `supuestoGrade.ts` (grading, variants, score),
  `supuestoFlow.ts`, `supuestoClock.ts`, `supuestoReport.ts`; UI in `components/supuestos/`; pages
  `/supuestos` and `/supuesto/:id?mode=practice|exam`. Data lives in `data/opo/supuestos/` (`opNsM.ts`, one
  case per file, lazy-loaded through `LOADERS` in `data/supuestos/index.ts`; hand-written metadata in
  `meta.ts`, checked against the data by `supuestos.test.ts`). The first real case is `op1s1`. Progress is a
  workbook per case and mode, `alertopolis-labs-v1:supuesto/<id>/<mode>/v<version>` (the same store as the labs,
  **not** in the synced snapshot), so bumping a case's `version` starts everyone clean. Results go to the store:
  `supuestos[id][mode]` keeps the best grade and `practical['<id>:<mode>']` the **practical XP** (60 practice /
  120 simulacro, doubled for an integrator), paid once, only at grade >= 5, and kept apart from `xp`/level.
  Persist is **v4**, and there is one new achievement (29 in all). `SYNC_SCHEMA` deliberately **stays 1**: the
  deployed Worker only accepts `v=1`, so bumping it needs the Worker deployed first. An old client can push a
  blob without `practical`/`supuestos`; the merge restores them from the other device. Authoring guide, review
  checklist and how to register a case: `docs/supuestos.md`. Browser check: `scripts/test-lab-browser.mjs`
  plays `op1s1` end to end (practice = 10,0 and 60 XP; simulacro with reload and expiry).

- **Third track `opo`, «Redes y ENS» (2026-11-24).** Networks, network services and the Spanish ENS for
  public-administration IT syllabuses; unofficial, with its own disclaimer. Lives in `src/data/opo/`
  (`sections.ts`, `op1.ts` + one lesson per file `op1-m1.ts`…`op1-m5.ts`, `op1-cards.ts`, `labs-op1.ts`, the same
  for `op2`, `op3`, `op4`, `op5` and `op6`, `labs.ts`, `opo.test.ts`, `op2-labs.test.ts` … `op6-labs.test.ts`). Ids: `op1` / `op1m1` / `op1m1q1` / `fco101` / `opl1a`;
  block 2: `op2` / `op2m1`–`op2m5` / `op2m1q1` / `fco201`–`fco230` / `opl2a`–`opl2c` / `op2s1`–`op2s2`;
  block 3: `op3` / `op3m1`–`op3m5` / `op3m1q1` / `fco301`–`fco330` / `opl3a`–`opl3c` / `op3s1`–`op3s2`;
  block 4: `op4` / `op4m1`–`op4m5` / `op4m1q1` / `fco401`–`fco430` / `opl4a`–`opl4c` / `op4s1`–`op4s2`;
  block 5: `op5` / `op5m1`–`op5m5` / `op5m1q1` / `fco501`–`fco532` / `opl5a`–`opl5c` / `op5s1`–`op5s2`;
  block 6: `op6` / `op6m1`–`op6m7` / `op6m1q1` / `fco601`–`fco648` / `opl6a`–`opl6c` / `op6s1`–`op6s2`. Six blocks exist (one per syllabus topic; the track is complete):
  block 1 («Redes de comunicaciones», 5 lessons, 40 questions, 2 labs, 30 cards, 111 glossary terms) and block 6
  («ENS y normativa», 2026-11-26: 7 lessons — ENS framework and roles, categorisation, Annex II measures,
  conformity/audit/incidents, GDPR/LOPDGDD, security governance, eIDAS e-signature and identification — 56
  questions at article/annex level, 37 checkpoints, 3 classify labs `opl6a` categories / `opl6b` who is notified /
  `opl6c` Annex II measures, 48 cards, 104 glossary entries of which 20 have `ca`, 2 supuestos «La sede electrónica
  del Consorcio» and «El cifrado del registro de entrada», boss PAPEL MOJADO / EL CUMPLIMIENTO DE FACHADA).
  Block 3 («Servicios de red», 2026-11-26, section `op3`, `num: 3`, between op1 and op6 in `OP_SECTIONS`): 5 lessons
  (`op3m1` DNS: cómo funciona; `op3m2` DNS en la organización; `op3m3` DHCP; `op3m4` NTP y la hora; `op3m5` Servicios de
  conectividad), 40 questions, 26 checkpoints, 3 labs (`opl3a` order DORA with relay; `opl3b` classify DNS records;
  `opl3c` classify faults by service), 30 cards, 67 glossary entries of which 5 have `ca`, 2 supuestos `op3s1` «El edificio
  anexo de la sede» and `op3s2` «Un lunes sin hora ni nombres» (each with its own `src/data/opo/op3s1.calc.test.ts` /
  `op3s2.calc.test.ts`, which recomputes its figures), boss NOMBRE EQUIVOCADO / EL RELOJ QUE ADELANTA. Sources: dossier
  `docs/superpowers/sources/2026-11-26-op3-fuentes.md` (RFCs from rfc-editor.org and IANA; DHCPv6 is RFC 9915, which
  obsoletes 8415; DHCPv4 failover and WPAD are expired drafts, so they are labelled as such; Microsoft/ISC values are
  labelled as vendor behaviour). Design `docs/superpowers/specs/2026-11-26-opo-op3-servicios-design.md`, plan
  `docs/superpowers/plans/2026-11-26-opo-op3-servicios.md`.
  Block 4 («Balanceo y alta disponibilidad», 2026-11-27, section `op4`, `num: 4`, between op3 and op6): 5 lessons (`op4m1`
  alta disponibilidad: nueves, MTBF/MTTR, serie y paralelo, quórum y cerebro dividido; `op4m2` balanceo en capa 4;
  `op4m3` capa 7 y persistencia; `op4m4` comprobaciones de salud; `op4m5` descarga de TLS y publicación), 40 questions,
  27 checkpoints, 3 labs (`opl4a` classify L4 vs L7; `opl4b` order a member going DOWN and UP with HAProxy 3.4 defaults;
  `opl4c` classify persistence / TLS mode), 30 cards, 59 glossary entries of which 5 have `ca`, 2 supuestos `op4s1` «El
  registro, sin una sola caída» and `op4s2` «El último día de plazo» (each with its own `opNsM.calc.test.ts`), boss SESIÓN
  PERDIDA / EL NODO QUE MIENTE. Sources: dossier `docs/superpowers/sources/2026-11-27-op4-fuentes.md` — TLS 1.3 is RFC
  9846 (July 2026, obsoletes 8446, renumbers sections), ECH is RFC 9849, VRRP is RFC 9568 (obsoletes 5798, «Master» →
  «Active Router»: op1m4 may still use the old names); nearly all balancing is vendor behaviour (HAProxy 3.4 default
  algorithm is `random`, 3.2/3.0 `roundrobin`; NGINX `sticky` free since 1.29.6), always labelled. The canon §7d holds
  the ADC pair and its groups. Spelling: «recifrado» (no hyphen). Design
  `docs/superpowers/specs/2026-11-27-opo-op4-balanceo-design.md`, plan `docs/superpowers/plans/2026-11-27-opo-op4-balanceo.md`.
  Block 2 («Infraestructuras de comunicaciones», 2026-11-27, section `op2`, `num: 2`, between op1 and op3): 5 lessons
  (`op2m1` redes corporativas; `op2m2` VPN IPsec e IKEv2; `op2m3` acceso remoto y confianza cero; `op2m4` SD-WAN; `op2m5`
  conectividad entre centros: VPN MPLS y Red SARA), 40 questions, 28 checkpoints, 3 labs (`opl2a` order IKEv2 with NAT-T;
  `opl2b` classify site interconnect; `opl2c` classify remote access), 30 cards, 65 glossary entries of which 5 have `ca`,
  2 supuestos `op2s1` «Teletrabajar sin abrir la puerta» and `op2s2` «La excavadora y el túnel» (each with its calc
  test), boss TÚNEL APAGADO / EL RESPALDO QUE NADIE PROBÓ. Dossier `docs/superpowers/sources/2026-11-27-op2-fuentes.md`:
  IKEv1 is Historic (RFC 9395), RFC 9329 obsoletes 8229, RFC 10090 (Nov 2026) covers SD-WAN, MEF is now Mplify, SP
  800-207 never says «ZTNA», VTI is in no RFC. Acronym clashes settled: in this track RD = Route Distinguisher only inside
  MPLS text (always «Real Decreto» in full in op2), PE = Provider Edge (zero trust's Policy Engine is spelled out), DPD =
  delegado de protección de datos (dead peer detection is spelled out). Canon §7e. Design/plan
  `docs/superpowers/specs|plans/2026-11-27-opo-op2-infraestructuras*`.
  Block 5 («Identidad corporativa», 2026-11-29, section `op5`, `num: 5`, between op4 and op6): 5 lessons (`op5m1`
  directorios y LDAP; `op5m2` Active Directory; `op5m3` Kerberos y la seguridad del dominio; `op5m4` identidad en la nube y
  federación; `op5m5` MFA, modelos de control de acceso y acceso condicional), 40 questions, 31 checkpoints, 3 labs (`opl5a`
  order a Kerberos logon; `opl5b` classify access-control models; `opl5c` classify identity protocols), 32 cards, 82 glossary
  entries of which 4 have `ca`, 2 supuestos `op5s1` «El correo se muda a la nube» (design, all of it a labelled supuesto)
  and `op5s2` «La cuenta que bloquea a todos» (a service-account lockout loop with the canon's 10/15/15 policy; its calc test
  recomputes the lockout times), boss LLAVE MAESTRA / LA CUENTA QUE NADIE DIO DE BAJA. Lessons are defined by what
  Security+ `sp4m8` does not cover (protocol, messages, defaults, design) and link to it. Dossiers
  `docs/superpowers/sources/2026-11-29-op5-fuentes.md` (standards: NIST SP 800-63-4 is final since July 2025 — 15-char
  single-factor passwords, no composition rules or periodic change; WebAuthn Level 3 is a Recommendation since 2026-08-25;
  OAuth 2.1 is still a draft; RFC 9700 = BCP 240; OIDC Core = ISO/IEC 26131:2024; RFC 6614 RADIUS/TLS is Experimental) and
  `…-op5-fuentes-microsoft.md` (AD DS and Entra ID, always «valor del fabricante: Microsoft»; Default Domain Policy lockout
  threshold is 0; NTLMv1 removed in Windows 11 24H2 / Server 2025; a successful logon resets the bad-password counter).
  Canon §7f holds the directory facts (one-domain forest, DC1 with the five FSMO roles, OU tree, `adm-*`/`svc-*`/AGDLP
  conventions, the Consorcio's 12/24/10/15/15 password and lockout policy with a 15-char PSO for `adm-*`, an internal CA
  for LDAPS, NOM-APP `10.20.72.14`; the cloud and `SYNC1` `10.20.72.13` exist only as supuesto). Acronym rules: the
  mandatory model is never «MAC»; Kerberos' PAC is «PAC de Kerberos»; Kerberos' AS only as `AS-REQ`/`AS-REP`; conditional
  access is never abbreviated. In ENS `op.acc.*` the columns are the dimension level (BAJO/MEDIO/ALTO), not the category.
  Design/plan `docs/superpowers/specs|plans/2026-11-29-opo-op5-identidad*`.
  All the regulation in op6 comes from the dossier
  `docs/superpowers/sources/2026-11-26-op6-fuentes.md` (consolidated BOE and EUR-Lex text, consulted 2026-11-26;
  NIS2 not yet transposed on that date; the CCN-STIC guides 803/804/808/817/824 could not be read, so nothing is
  claimed as their content; ISO 27001/27002 only at the level of what they are). Design
  `docs/superpowers/specs/2026-11-26-opo-op6-ens-design.md`; the canon `docs/superpowers/canon/arcedo.md` §7b holds
  the Consorcio's security organisation (§7c holds the op3 network-services facts, §7d the op4 balancers, §7e the op2 WAN and remote access, §7f the op5 directory), and bodies named by the law (CCN, CCN-CERT, AEPD, INCIBE-CERT, Cl@ve) are
  named in content. Differences from the other two tracks: **everything is in
  Spanish, questions included** (the real exams are not in English); six `Domain` values in Spanish, in syllabus
  order (`Redes de comunicaciones`, `Infraestructuras de comunicaciones`, `Servicios de red`, `Balanceo y alta
  disponibilidad`, `Identidad corporativa`, `ENS y normativa`; the old `Servicios de red y balanceo` was split in two),
  with equal weights (1/6) in the mock exam, not official ones; the mock is 100 q / 120 min (sprint 40 q / 45 min), drawn only from the reserved bank
  `src/data/opo/bank/opN.ts` (`ob-opN-NNN`, 40 per block, 2026-12-01: ≥ 1/4 «señale la INCORRECTA», no prompt shared with a
  quiz or checkpoint, keys spread, explanations never cite an option by position because the mock shuffles them —
  `bank/bank.test.ts`; three reviewers answered all 240 blind, two of them searching the lessons rather than reading them whole and one
  admitting prior networking knowledge; the 33 questions replaced or reworded afterwards got their own blind pass, 33/33,
  plus a cross-bank check for questions that give away another's key); the video engine's `OPO_BLOCKS` is `Redes,
  Infraestructuras, Servicios de red, Balanceo, Identidad, ENS y normativa`; no placement test and no
  achievements yet (`content.test.ts` now requires a placement test only for GCTI and Security+).
  `GlossaryEntry.ca` is the optional Catalan term, shown and searchable in `GlossaryPage`; set it only when
  confirmed in TERMCAT (Cercaterm answers 401 to plain fetches: use the Browser pane with `?type=basic`,
  ~2 s apart) or the Catalan Wikipedia — 42 of the 111 block-1 entries have it. Lesson links to another
  track use `{ t: 'links', items: [{ href: '/learn/sp3m5' }] }` (a leading `/` makes it a router link).
  `opo.test.ts` recomputes the subnet lab (`opl1a`) from the CIDR in each category label, so labels must
  keep the `a.b.c.d/nn` form. The store shape did not change (no migration). Scenario: the fictional
  Consorcio Provincial de Arcedo — sede 10.20.10/20/30/99.0/24 by VLAN, oficinas comarcales in
  10.20.8.0/22, CPD 10.20.72.0/21; block op3 adds VLAN 50 `10.20.50.0/23` (annex, supuesto `op3s1`) and an
  office on `10.20.9.0/24` (supuesto `op3s2`); keep new lessons on those ranges. One version of the scenario (2026-11-25): the
  offices reach the sede over the operator's MPLS layer-3 VPN with an IPsec backup, and each office's /30 is its link to
  the operator's router; the sede's two layer-3 distribution switches route between VLANs (SVI); Internet is one
  operator, one public address (`203.0.113.10`) and a static default route, so BGP, an own AS or a second public address
  are always a labelled «supuesto»; VLAN 20 holds the sede's floor servers and the corporate applications live in the
  CPD (a room in the sede building); Valdecierzo (`10.20.40.0/22`) is a training centre hanging off the sede by the
  Consorcio's own fibre with OSPF, not a fourth office. An example that needs anything else says «supuesto» or «otra red». Tests pinning totals that a new block
  must update: `practical.test.ts` (`originals`), `src/lib/labChallenge.test.ts` (lab count, now 44), `acronyms.test.ts`, and in
  `src/data/opo/opo.test.ts` the «block 2…» to «block 5…» tests (exact card and glossary totals), the «block 6 (ENS y normativa) lessons follow the shape» test (≥ 2 questions per lesson that cite
  an article or annex, and an «Artículo · Qué regula» table), and the block's own lab test (`op3-labs.test.ts`, `op6-labs.test.ts`).

- **SY0-801 novelties, section `sp7` (2026-10-21).** Optional Security+ section «Novedades SY0-801»: 7 lessons
  `sp7m1`–`sp7m7` (`data/secplus/sp7-m1.ts`…`sp7-m7.ts`, aggregated in `sp7.ts`), 73 cards `fcp701`–`fcp773` and 102
  glossary terms in `sp7-cards.ts`. It follows the `sp6` precedent (domain `null`, boss `null`), so it is outside
  `contentSections`, placement, campaign, the mock exam and the per-domain readiness; the 701 numbers are untouched.
  `OPTIONAL_SECTIONS = ['sp7']` / `isOptionalSection` in `course.ts` keep it out of `nextModule` (the Dashboard
  «Continuar» never lands there), out of the «siguiente lección» link at the end of `sp6m1`, out of the Dashboard grid
  (own «Novedades del SY0-801 · opcional» card) and in its own «Opcional» sidebar group; `SectionPage` hides the exam
  panel for it. Since 2026-11-29 each lesson has an 8-question quiz (`sp7mNq1..q8`, 56 in all; English, domain by the
  801 draft objective, no `objectiveIds` so the review screen never shows 801 numbers as 701 objectives). `sampleExam`
  skips optional sections, so they never reach the mock; their best scores do feed the sp7 section mastery. Every `check` is `optional` (the flag lives in `q`, not on the block), and
  reading a lesson gives normal XP and counts as a lesson. Its cards come last in `track.flashcards`, so `buildQueue`
  serves them after the 701 deck. Source: CompTIA's SY0-801 objectives **v2.0 draft** (pre-launch, expected launch
  «on or around» 2026-11-17), kept out of git; the text was extracted with `pdftotext -layout`. IoT and virtualization are
  still named by the 801; truly absent from its lists: containerization, ICS/SCADA, RTOS, embedded systems, SDN and
  attribute-based access control — they still count for the 701. `sp7.test.ts` pins the isolation, the structure and a
  per-lesson keyword coverage table. **Follow-up:** after the launch, compare the section with the final objectives.
  Design `docs/superpowers/specs/2026-10-20-sy0-801-novedades-design.md`, plan
  `docs/superpowers/plans/2026-10-21-sy0-801-novedades.md`.

- **Lab workbooks and optional challenges (2026-10-19).** `lib/labWorkspace.ts` owns
  local, versioned workbooks (`alertopolis-labs-v1:` per lab/mode/case/content
  version), separate from `ProgressSnapshot`, persist migrations and sync. All
  eight guided engines use `LabWorkspaceProvider`/`useLabState`, record first and
  latest step results before revealing feedback, and retain ten prior runs.
  `data/lab-guides.ts` enriches the two track registries with objectives and
  prerequisites. `lab3a`, `lab5b`, `spl4a` have two optional cases each under
  `data/lab-challenges/`, lazy-loaded by LabPage; query params `mode=challenge`
  and `case=...` preserve navigation on reload. Challenges never call completeLab
  or grant XP. Only structured facts are autograded; writing has explicit self
  assessment and commented examples. Public fixtures are not blind assessments.
  YARA free-writing uses its own workbook (`lab3b/free/v1`). See
  `docs/laboratories.md`; `scripts/test-lab-browser.mjs` verifies all eight engines
  and six cases using Playwright, with optional `PLAYWRIGHT_MODULE_PATH` and
  `LAB_TEST_URL`. Screenshots default to ignored `node_modules/.cache/lab-browser/`.
  Profile's «Resetear progreso» also calls `clearLabWorkbooks()` (a restored finished
  run would otherwise show a lab as done with no XP). The challenge panel is the
  app's only lazy chunk; `ChallengeBoundary` in LabPage keeps a failed load inside it.


- **GCTI deepening (from 2026-11-30).** The learner sits GIAC GCTI (82 q, 3 h, 71 %) *without* the FOR578 books, so
  the track must be the whole source. Design `docs/superpowers/specs/2026-11-30-gcti-profundizar-design.md`, plan
  `docs/superpowers/plans/2026-11-30-gcti-profundizar.md`, objective map (GIAC objectives `GCTI-1`…`GCTI-9`, per-lesson
  outlines, `[H]` = course heuristic that no keyed question may depend on) `…/plans/2026-11-30-gcti-mapa-objetivos.md`,
  sources `docs/superpowers/sources/2026-11-30-gcti-fuentes.md`. One PR per section, order s1 → s4 → s2 → s5 → s3.
  Engine: reserved bank `src/data/gcti-bank/sN.ts` (`gb-sN-NNN`, domain = section's), summed into `examBank` after the
  placement questions; `GCTI_DEEPENED` lists finished sections and `gcti-deep.test.ts` enforces on them ≥ 1,800 base
  words per lesson (`lessonWords` in `lib/lessonText.ts`: p/h/list/table/callout/quote, before practical expansions),
  quiz 10–12 with ≥ 60 % `apply`/`analyze` and `objectiveIds`, ≥ 40 bank questions, no bank id/prompt shared with a
  quiz or placement; once all five are in, ≥ 15 bank questions per objective. Full mock is now 82 q / 180 min.
  Printable pages `#/print/:sectionId` and `#/print/index` (`PrintSectionPage`, `PrintBlocks`, `lib/printIndex.ts`:
  glossary terms → lesson + nearest heading; acronyms ≤ 4 chars match case-sensitively), linked from GCTI section pages.
  **s1 done:** one file per lesson `s1-m1.ts`…`s1-m6.ts` (new `s1m6` «Las fuentes de datos del analista»), 2,700–3,000
  words each, 71 quiz questions, 44 bank; a blind reader of the lessons alone answered all 158 s1 items right. Lee's
  Sliding Scale and INSA's levels are followed literally (CISO/CIO = operational audience). Published video G02
  (`FW0X9_djBv4`, s1m3) contradicts the lesson on three points; a callout under it says the text prevails.
- **MISP and Maltego (2026-11-30).** `data/practical/platforms.ts` appends official (not «complementary») material to
  s3m3 (Maltego: entity/transform/link/graph/machine, hub nodes, the Basic plan's 24-results cap, time-less links) and
  s3m4 (MISP: data model, distribution levels 0–4 and how they drop at a sync boundary, TLP tag ≠ distribution, to_ids,
  warninglists, correlation, feeds, exports). Its 6 checks are **base** (`optional: false`), which `practical.test.ts`
  allows only for `PLATFORM_EXPANSIONS`; cards `fc-p23..p28`. Sources: circl.lu MISP user guide, misp-project.org
  features, docs.maltego.com (consulted 2026-11-30; MISP 2.5 production, 3.0 test build).
- **Glossary acronyms (2026-11-05).** Every acronym used in either track's content has a
  glossary term that spells it (own entry `'SOC (Security Operations Center)'` or appended to
  the concept's term, `'... (PAM)'`). Glossaries now hold GCTI 193 / Security+ 796 entries
  (practical and sp7 ones included). `src/data/acronyms.test.ts` pins the list per track and term
  uniqueness: when content introduces a new acronym, add it there and to the glossary.
  **Official SY0-701 acronym list (2026-11-30):** all 321 acronyms of the Exam Objectives v5.0 appendix
  (plus OWASP) are pinned in `src/data/secplus-acronyms.ts`; `secplus/acronyms/official.test.ts` requires a
  glossary entry with acronym **and** expansion per sense and one appearance outside the glossary. The
  coverage lives in `secplus/acronyms/spN.ts` (append-only lesson blocks via `withAcronymExpansion`, cards
  `fcpaN##`, optional checks only); map in `docs/superpowers/plans/2026-11-30-secplus-siglas.md`.
  Deliberately left out: campaign codenames, all-caps question words, case/video ids, units
  and brand/cert names (CompTIA, GIAC, SANS).
- **Practical curriculum (2026-10-19).** Thirteen existing lessons append typed blocks
  from `data/practical/` through `withPracticalExpansion` in `tracks.ts`. Original
  block indices and lesson/question/lab IDs stay stable (one exception: on 2026-12-15, 15 lessons gained section
  headings, which shifted their indices once; reading places follow by fingerprint, see «Lote 7» in
  `docs/auditoria-aprendizaje-2026-12-14.md`). New totals: GCTI 109 cards /
  119 glossary entries; Security+ 168 cards / 250 entries, 135 base checkpoints plus
  2 optional. Twenty-one professional checks across tracks use `CheckQ.optional`:
  excluded from lesson completion and XP, never added to exam/placement pools.
  Fundamentals are base; Microsoft-specific and CTI professional practice are
  labelled complementary. s5m5 also carries the TaHiTI threat-hunting capsule
  (`practical/hunting.ts`, FI-ISAC NL v2.0, CC BY 4.0, GCTI only; s1m3 points to it);
  sp4m7 carries a **Suricata** capsule (`practical/network-suricata.ts`, 4 optional checks, cards `fcp-p09..13`,
  `fc-p22`; s3m5 links to it); its rules and EVE sample were checked against Suricata 7.0.3 on synthetic pcaps.
  Its interactive lab (`{ t: 'suricata-practice' }`, `components/SuricataPractice.tsx`, workbook `sp4m7/suricata/v1`)
  runs `lib/suricataSim.ts`, a rule-subset simulator held to real Suricata by `suricataSim.test.ts`, which replays
  `src/data/suricata-parity-7.json` and `-8.json` (99 cases recorded by `scripts/suricata-parity.py` with 7.0.3 here
  and 8.0.8 on Lidia's machine, carried over with `--digest`/`--from-digest`, which checks the file's SHA-256; `--check`
  for staleness). Where the versions agree the simulator must match exactly; where they differ (a buffer-less http/tls
  alert with `flow:established` + direction fires in 7, never in 8) it must flag the rule instead of picking one.
  The OISF package leaves `/etc/suricata` root:suricata 0750, so `verify.py` hints at `usermod -aG suricata`.
  Out-of-subset syntax is reported as such, never guessed. `public/labs/suricata-practice/` holds the corpus, missions,
  reference rules, a stdlib pcap generator and `verify.py` (real engine); `scripts/package-suricata-practice.py --check`.
  `practical/index.ts` merges expansion sets that touch the same lesson. `links` and `yara-practice` are searchable block types.
  The YARA editor neither compiles nor sends anything: it autosaves the draft locally
  (workbook `lab3b/free/v1`) and downloads it as text; Forge remains a label-based simulation.
  Real `yara-python==4.5.4` validation is optional tooling in `.venv-yara/` (ignored).
  `scripts/package-yara-practice.py --check` detects a stale downloadable ZIP;
  regenerate after changing its five source files. `scripts/test-yara-practice.py`
  exercises real compilation, controls, missed variants, syntax errors and ZIP
  portability. Map and study route: `docs/practical-curriculum.md`.

- **Complete / functional** product, not a scaffold. GCTI: see the track line at the top. Security+: all 5 domains (see above). Fresh `dist/`
  build present. The weighted 90-question mock samples 11/20/16/25/18 across the five SY0-701
  domains, matching the official 12/22/18/28/20 weights exactly.
- **Git repo** initialized 2026-09-05, remote `llopez-s/ticourse` (public), default branch `main`.
- **Progress sync (opt-in, currently OFF).** `src/lib/sync.ts` (pure merge + hashing + HTTP client),
  scheduler / tab-hide triggers), `syncSchedule.ts` (the write-rate policy),
  `components/SyncPanel.tsx` (Profile UI), `worker/` (Cloudflare Worker + KV, deployed manually
  with `wrangler deploy`, **not** in CI). The code is SHA-256'd in
  Worker + KV, deployed manually with `wrangler deploy`, **not** in CI). The code is SHA-256'd in
  the browser; only the digest reaches the Worker. Conflicts resolve via `mergeProgress`, which is
  commutative and idempotent, and monotonic for every field **except `exempt`**: a placement
  exemption can be revoked, so that field is last-write-wins by `at` instead — otherwise an older
  grant synced in from another device could resurrect a revocation. 54 tests in `sync.test.ts`,
  7 in `syncSchedule.test.ts`.
  Spec: `docs/superpowers/specs/2026-09-05-progress-sync-design.md`.
  **Live** at `https://ticourse-sync.ojamajo.workers.dev` (KV namespace
  `4bf63897857f4ee1af821e0f756a2857`, account subdomain `ojamajo`). `SYNC_URL` in `sync.ts` holds
  that URL and is typed `string` so `syncEnabled()` stays meaningful; setting it back to `''`
  disables the whole feature cleanly.
  **Writes, not reads, are the free-tier constraint:** Cloudflare KV allows 1,000 writes a day
  against 100,000 reads. The original 5 s debounce spent roughly one write per answered question
  and tripped a quota alert on 2026-09-06; `syncSchedule.ts` now floors the gap between syncs at
  3 minutes, the tab-hide push only fires when the snapshot actually differs from the last one
  pushed, and both "did anything change?" guards use `stableStringify` (key-order blind) rather
  than `JSON.stringify`, which reported a change on every sync between two devices.
  The Worker endpoint is **public, unauthenticated and unrate-limited** — anyone who learns the
  URL can spend the quota or fill the 1 GB with 512 KB `PUT`s that have no TTL and no DELETE path.
  **Cloudflare KV is eventually consistent and caches misses for up to ~60 s**, so a first `pull()`
  on a new device can return 404 even though the bucket exists. `syncNow` then treats it as a new
  bucket and pushes local state, overwriting the remote until the other device re-pushes. It
  converges, because `mergeProgress` is commutative/idempotent (and monotonic outside `exempt`)
  and each device keeps its own copy locally, but it is the one place where a device whose
  `localStorage` was cleared *before* its next push can lose data. Retrying once after a 404 on
  the first sync for a code would shrink the window.
- **Tests:** vitest, `npm test` (492 tests in `src/**/*.test.ts`, 34 files). Content tests assert
  Domain 1–5 completeness, that every Security+ boss section has ≥12 questions, 4 choices + valid
  answer per question, ids unique, lab data present, and (placement blocks) that every content
  section has exactly one 12-question block with contiguous ids and non-empty text. Partial
  placement coverage fails for **every** track; shipping none at all is still allowed. A
  `lesson videos` suite walks every `t: 'video'` block of both tracks (assets exist, relative,
  < 50 MB, VTT header, no shared assets) and pins SIEM to sp4m6 and the forensics capsule to sp4m11.
- **Lesson videos (`t: 'video'` blocks), Remotion workflow.** The shared engine in `video/engine/` (scripts,
  UI, overlays, theme, fonts, timeline types — see its `README.md`) and one folder per video with a
  `video.json` (output name, composition/poster ids, `profile` principal|capsula|principal-yt|capsula-yt|caso-yt|caso-principal-yt, `track`):
  `video/siem/` (sp4m6, ~6:07, ElevenLabs voice Sarah) and `video/forense-adquisicion/` (sp4m11,
  capsule ~2:52, edge-tts Elvira until the ElevenLabs quota resets on 2026-10-25 — re-voice steps in
  its README). **Case-and-exam videos (Security+, from 2026-10-16)** use the `caso-yt` (240–330 s) /
  `caso-principal-yt` (420–600 s) profiles: a case told in chapters with on-screen exam questions (a segment's
  `question` in `narration.json`: scenario, four options, a silent countdown, the answer and its trap; no think
  prompts; the engine README's «Pregunta de examen» has the fields). Spec
  `docs/superpowers/specs/2026-10-16-secplus-casos-examen-design.md`, engine plan
  `docs/superpowers/plans/2026-10-16-video-engine-caso-examen.md`, video plan «Tanda 6». The pilot, **V28
  `video/controles-halden/`** (sp1m1, YouTube `y9bjWKwN5fg`, 4:24), was approved by Lidia in private on 2026-10-17 and
  is now the first Halden video in course order; V29–V38 were frozen the same day. The question panel shows only the
  «EXAMEN · SY0-701 · N.N» badge, not the «pregunta tipo examen · ejemplo» label the fichas ask for (registry
  contradiction 17): a scene that needs it draws it itself. **V29 `video/identificacion-halden/`** (sp4m4, YouTube
  `TuXDvIcJOj0`, 4:24, published 2026-10-17) is the first to do so (`parts/Tags.tsx` `QuestionTag`, under the panel); the tanda 6
  fichas (V29–V32) are in `docs/superpowers/plans/fichas-tanda6/`.
  **V30 `video/baseline-halden/`** (sp4m1, YouTube `NO2ZOT2crCo`, 4:22, published 2026-10-17) is the first video of sp4
  in course order (no adversary, so V21 stays SILENT PAGER's first). **V32 `video/activos-halden/`** (sp4m3, YouTube
  `1JFdRT7Gkxs`, 4:25, published 2026-10-20) follows one network disk through the asset's life; its trap line s07-03 was
  missing from the main recording, so Lidia recorded it alone on 2026-10-20 and it went in with `--only` and `--lufs` =
  the excerpt's LUFS + the full import's gain (1.8 dB). **V35 `video/actores-halden/`** (sp2m1, YouTube `aODnqnaMy7w`,
  4:38, published 2026-10-20) sorts the six threat actors into three pairs. **V36 `video/vectores-halden/`** (sp2m2,
  YouTube `E0iZgu8LxHo`, 4:23, published 2026-10-20; re-uploaded the same day with her last take of s05-01, `8pYBEcZk7SQ` is obsolete) maps the ways into the port's front desk (vector vs. attack surface).
  **V34 `video/ingenieria-halden/`** (sp2m3, `caso-principal-yt`, YouTube `-a8r3pd_Ilo`, 7:23, published 2026-10-20; re-uploaded the same day with her last take of s11-01, `JEKT8yGqCx4` is obsolete) reads
  social engineering by channel, request, disguise and intent, with four exam-style questions. **V38
  `video/vulnerabilidades-halden/`** (sp2m5, YouTube `l0uQFtEGN4s`, 4:41, published 2026-10-20) asks where the flaw was
  born (hypervisor, cloud, phone) and sits before the lesson's last check, not before its closing paragraph.
  **V37 `video/mitigacion-halden/`** (sp2m8, YouTube `H7-dijBeFfs`, 4:30, published 2026-10-20) picks the BEST
  mitigation by the cause, just before the paragraph that closes Domain 2. **V45 `video/nube-halden/`** (sp3m1, YouTube
  `vUBVKXDS9HM`, 4:44, published 2026-10-20) is now the first video of sp3 in course order (IaC, serverless, microservices;
  no BLIND ARCHITECT, so V16 stays her first). **V46 `video/aislamiento-halden/`** (sp3m2, YouTube `8r0OvoLgKTk`, 4:39,
  published 2026-10-20) moves two office apps from VMs to containers: what the image fixes and what the host keeps.
  **V33 `video/malware-halden/`** (sp2m6, `caso-principal-yt`, YouTube `PbBKS_xuJ68`, 7:28, −16.0 LUFS) names malware
  from what it does, with five exam-style questions; **V31 `video/orquestacion-halden/`** (sp4m9, `caso-yt`, YouTube
  `G5ywhPJ7LbQ`, 4:26, −16.5 LUFS, SILENT PAGER intercept) tells automation from orchestration. Both were rendered on
  2026-10-17 and waited for her review; they went up through the API with `--privacy public` on 2026-10-22 and YouTube
  honoured it. Their lessons got the blocks in this PR, after the Halden callout (V33) and the last check (V31).
  **V47 `video/ot-halden/`** (sp3m3, YouTube `qANC8-P3v1Y`, 4:52; first published 2026-10-22 as `5VbbpEGktdI` over the generated ambient bed, re-mastered over the library music and uploaded again the same day) asks three questions of what must
  not stop (what rules, does it answer in time and fit, is there a patch and can it go on) over a drawn quay crane, after
  the lesson's last check; no network and no BLIND ARCHITECT, so V16 stays the first of both.
  The Remotion commands below take `--video <slug>`. Pipeline: `narration.json` →
  `scripts/tts-elevenlabs.mjs` (ElevenLabs v3, one request per scene with `<tag>` emotion
  directions; needs `ELEVENLABS_API_KEY` in the git-ignored `.env.local`; free plan = 10k chars/month,
  premade voices only + "Voz: ElevenLabs" credit) — or `scripts/tts-chatterbox.mjs` (Chatterbox, local
  MIT model on CPU, voice `chatterbox/<es-es|mtl>/<default|clip>`; a Python worker in the git-ignored
  `video/engine/.venv-chatterbox` synthesises each segment and transcribes it with faster-whisper for
  word timings + a script-match retry; ~4–6 GB RAM, slow) — or `scripts/tts.py` (edge-tts) →
  `scripts/build-timeline.mjs` (`src/timeline.json` + transcript + WebVTT) → `scripts/render.mjs`
  (bundles first, then MP4 + poster, ffprobe/A-V-sync checks). Rendering is local only (not in CI).
  Voice clips live in `video/<slug>/public/` (Remotion `--public-dir`), never in the app's `public/`.
  The video content plan (ranking, batches, briefs) is
  `docs/superpowers/plans/2026-09-25-lesson-videos.md`. The old EDR video (`video/edr/`, a separate,
  older pipeline) was replaced in sp4m7 by V1 «Defensa en capas» (YouTube `GfjE0lP2H0s`) on 2026-09-28
  and its `public/videos/edr-blue-team.*` files retired; `video/edr/` stays until P2. **Remotion's `-yt` profiles**:
  livelier writing (now «narración hablada», see below), intercepted adversary messages, optional quota
  estimates for older voices in `scripts/voice-plan.mjs` and `scripts/youtube-meta.mjs` (writes
  the title/description/tags for upload) — the MP4 renders to `video/<slug>/out/` (git-ignored) and is
  published to YouTube instead of being committed to `public/videos/`; the app embeds it via a
  `youtube` block id, not an MP4 file. Design:
  `docs/superpowers/specs/2026-09-26-video-narration-style-design.md`. Intercepted messages can now be
  voiced: `narration.json` → `adversaryVoice` (SAPI Pablo + the `machine` fx preset, via `tts-adversary.mjs`)
  and `sfx` (11-sound library + per-cue key moments, via `sfx_generate.py`) — `capas-halden` (sp4m7) ships
  both. Design: `docs/superpowers/specs/2026-09-28-adversary-voice-sfx-design.md`.
  **V3 `video/diamond-e7/`** (s2m3, GCTI, YouTube `rwMIu0XBoWQ`, 7:54) is the first GCTI video: exam
  cards are track-aware (`EXAM_BADGE`/`GCTI_DOMAINS` in `scripts/lib/profiles.mjs` — a GCTI card names a
  course domain, badge «GCTI»), and every scene draws the shared `src/scenes/parts/Diamond.tsx`.
  **V4 `video/pivot-infra/`** (s3m3, GCTI, YouTube `69gfP6duB00`, 8:08, published 2026-09-30 on the Alertópolis
  channel) is the first narrated by Lidia's own recording end to end: `verify-voice.mjs` re-transcribes every clip
  as the video plays it and `render.mjs` refuses a recording with cut words or leftover takes; and the first with
  **library music** instead of the generated bed — `video.json` → `"music"` names a YouTube Audio Library track in
  the git-ignored `video/engine/music/library/` (licences in `music/LICENSES.md`), which `music_kit.py` re-arranges
  to the story. YouTube does not allow external links in the channel's descriptions, so `youtube-meta` writes none.
  **V5 `video/ir-halden/`** (sp4m10, Security+, YouTube `AvtZI9iylQc`, 8:19, published 2026-10-01) continues the
  Halden case (the morning after V1/SIEM/V2) and is the reason for the **new production order** in the video plan §8
  «Orden de trabajo»: read the campaign's **canon registry** first (`docs/superpowers/canon/glass-harbor.md`,
  `velvet-cicada.md` — every on-screen fact of the published videos with `path:line`, plus the contradictions found
  between sources), run `canon-check.mjs --video <slug>` (writes `out/canon-refs.md` for the accuracy reviewer),
  freeze the script (`video.json` → `"frozen": "YYYY-MM-DD"`; until then the recording sheet is a «BORRADOR»), build
  scenes while the narrator records, and fix bad cuts from her own takes with `recut_recording.py` before asking for a
  re-record. V5's script had to change twice after review because the SIEM video's *screen data* (01:52 logon from
  `ADM-WS-07`, morning triage) and V1's (16:04 alert, 16:11 isolation) contradicted it — transcripts alone miss this.
  Engine additions from V5: `principal-yt` up to 600 s; reading-sheet tones in Spanish; `video.json` → `"tags"` for
  YouTube topic tags; a machine-wide **heavy-job lock** (`lib/heavy-lock.mjs`: render, qa-frames and both Whisper
  passes queue; `RENDER_LOCK=0` skips it); Windows/worktree fixes (bundle rename/remove retries, repo-relative
  qa-frames folder for paths under `.claude`, `CHATTERBOX_PYTHON` to borrow the main checkout's venv, since this
  exFAT drive allows no junctions).
  **V5b `video/ir-halden-pruebas/`** (sp4m10, Security+, `capsula-yt`, YouTube `dzLWHM7VpsI`, 3:33, published
  2026-10-01): tabletop vs simulation and threat hunting, the first capsule made with the §8 order end to end. Lessons:
  check the validator's arithmetic at design time (one exam card per scene and none in the closing one forced a sixth
  scene; think prompts ≤ 48 chars); Lidia's real reading lands at ~88 % of `--estimate`; `verify-voice` cannot hear a
  restart Whisper merges into the next words («Pues… digo… Pues igual» passed as one clean sentence), so after
  importing, compare the full-recording ASR with each clip and look for non-word speech inside clips; and a
  `--only` re-import must reuse the full import's gain (`--lufs=<excerpt LUFS + that gain>`), because `--match`
  measured on one sentence gave it ~1 dB more.
  **V7 `video/attack-piramide/`** (s2m5, GCTI, `capsula-yt`, YouTube `mRNyVVrRujw`, 3:59, published 2026-10-03): the
  s2m5 process tree read with ATT&CK and the Pyramid of Pain, and the two loader hashes shown as two photos of
  `ENG-WS-041` (registry §5.1 resolved only in part; §7 has the rest). Lessons: Lidia's reading landed at 93 % of
  `--estimate` this time (V5 ~88 %, V5b 85 %), so aim the estimate near the profile's ceiling minus ~10 %; an abandoned first take
  of the next sentence can stick to a clip's end (`verify-voice` flags it as edge energy) — rebuild that clip from her
  own take with `recut_recording.py --part` and re-import with `--only <id> --lufs=<excerpt LUFS + full import gain>`;
  in YouTube Studio, typed tags do not turn into chips — fill the field with `form_input`, then read the chips back and
  delete any garbled one.
  **V6 `video/iam-halden/`** (sp4m8, Security+, `principal-yt`, YouTube `RdUWXFQxOkY`, 9:19, published 2026-10-03):
  identity and access in Halden from the 01:52 logon to the vault of 27-10 (lifecycle, SAML, OAuth, MFA, PAM; SILENT
  PAGER ×3). Lessons: when all three Whisper passes agree on a *different word* («el privilegio se pierde» for «se
  pide»), ask Lidia to listen before rendering — it was a misreading, re-recorded; an RMS envelope of the master
  (`soundfile`, 20 ms frames) settles ASR artefacts instead (a «se Se» stutter and a dropped «y su baja» were both
  Whisper's); the `--only` re-import repeated V5b's `--match` mistake (s10-02 ~1.4 dB under its neighbours in the
  published video) — always `--lufs=<excerpt LUFS + full import gain>`; an `sfx` stamp that must coincide with a word
  needs its own cue on that word (`{done}Hecho.`), which changes neither the script nor the recording sheet; in
  YouTube Studio this time, typing the comma-separated tags and pressing Enter did create the chips (read them back
  either way). To preview a worktree, `preview_start` reads the **main checkout's** `.claude/launch.json`: add a
  temporary entry `cmd /c npm --prefix "<worktree, forward slashes>" run dev -- --port 5174 --strictPort`, start it,
  and restore the file at once.
  **V8 `video/stix-isac/`** (s3m5, GCTI, `capsula-yt`, YouTube `jNqhrLgGFmY`, 3:53, published 2026-10-04): the
  ISAC's expired STIX indicator reaches Meridian's platform on 2-7 through its first TAXII pull — not blocked, hunted
  backwards; the graph («indicates», «uses») and «STIX describe, TAXII transporta» (HOLLOW LANTERN ×1). Fixes the
  lesson's «today» (2026-07-02) in the VELVET CICADA registry. Lidia's reading landed at 92 % of `--estimate`, as
  predicted; she uploaded it to YouTube herself, so the id came from the channel's public feed
  (`https://www.youtube.com/feeds/videos.xml?channel_id=UCe0XBMwoI3bI61K8qolacJA`).
  **V9 `video/ach-matriz/`** (s4m3, GCTI, `principal-yt`, YouTube `Q2-pG0ALFKI`, 8:17, published 2026-10-04): the
  analysis meeting's «todo encaja» earned the hard way — Key Assumptions Check and Devil's Advocacy, the lesson's
  ACH extract cell by cell, E1's null diagnosticity, «gana la menos inconsistente» (0/3/2) and the sensitivity check
  without E4 (0/2/1). First on-screen PAPER CRANE (×3), voiced `sapi/Microsoft Laura` + `machine` — no new effect.
  Sits after s4m3's checks and before the Lab 4B callout. Lidia's reading landed at 91 % of `--estimate` (9:14).
  **Re-uploads (YouTube cannot swap a file).** After the take checks and the quiet master of 2026-10-10, V11
  (2026-10-10, `SAx6KSeEOwU`) and V5, V5b, V6, V9 and V14 (2026-10-12; V14 is `pjGQiqy0CdE`) were uploaded again with
  re-recorded sentences, so the ids in this file and in the lessons are the second uploads. The order that keeps the
  site whole: upload as private → Lidia publishes → re-point the lesson, `content.test.ts`, the canon registry and the
  transcript → merge → only then delete the old video (V11's was deleted first and sp1m6 embedded a dead id for two
  days). The older video worktrees have no upload script: copy the MP4, timeline, captions and clips into a worktree
  on main and upload from there. V4, V7, V8, V10 (`k51SLJxEiPc`) and V12 (`IlOHl8Lmq_w`) went up again on
  2026-10-16 with the quiet master. V13 (`5pGLeaGeT7c`), V15 (`Xbd_x8mOAqc`), V16 (`64jGEA0_ttM`) and V17 (`HzzY9C4cDNw`)
  were also uploaded again with the quiet master and published on 2026-10-16/17. Their lessons,
  `content.test.ts` and canon registries point at these public uploads (verified with the YouTube API on 2026-10-18).
  **Unrecorded Remotion lessons only.** Follow [Voz y lectura](video/engine/README.md#voz-y-lectura) when preparing
  each new manifest. Set `"clarity": true` before recording, keep `"music"` and omit legacy `"mix"` overrides.
  Check text after scaling at 800 and 480 px with captions. Leave already recorded videos and manifests untouched.
  **Mastering** (Python, venv + `pedalboard pyloudnorm librosa soundfile scipy`): `scripts/master_voice.py`
  on the narrator's WAV *before* `import-recording` (time-aligned EQ/de-ess/compression, no denoise).
  After fixing the clips run `scripts/balance_voice.py --video <slug>` before `produce.mjs`. Check the same
  quiet and loud passages before and after the adaptive music mix, then check captions, sync and the decoded
  delivery (target −16 LUFS, true peak ≤ −1.5 dBTP). **Every `video.json` needs
  `"music"`**: without it `master_mix` falls back to its generated ambient bed, which sounded like background noise
  and lowered the voice to −18 LUFS (V47, AP01–AP04, first V49/V50 masters, 2026-10-22), so `render.mjs --master`
  now refuses to run (`--generated-bed` overrides) and a hand-run stage 1 warns. In a git worktree, run `render.mjs` with
  `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=safe.directory GIT_CONFIG_VALUE_0=*` (its git-ignore check
  otherwise trips on "dubious ownership"), and `npm ci` there first — the scripts resolve Remotion and
  ffmpeg from the worktree's own `node_modules`.
  **From V4 on, scripts follow «Narración hablada»** (2026-09-28; rules only in the video plan §1, design
  `docs/superpowers/specs/2026-09-28-spoken-narration-design.md`), which replaces «con chispa» — V1 and V3
  still sounded read aloud, and they are **not** redone. Talk like a person (no stage directions, spoken
  connectors instead of colons, idea before its name, repeat what matters, never spell out domains/hosts/
  hashes — they go on screen), **4–6 key concepts per principal** (2–3 per capsule; `-yt` exam cards now 5–8 /
  3–5), `wordBudget` at 2.7 words/s, and a read-only **naturalness reviewer** next to the accuracy one. The
  `-yt` validator warns on colon connectors, spelled identifiers and «¿Y …?» formulas (it no longer asks for
  a question per scene). Own recordings can be sped up: `narration.json` → `"recording": { "tempo": 1.08,
  "maxPauseMs": 250 }` (provisional values; absent = tempo 1, older videos re-import unchanged).
- **Video pipeline checks (2026-10-26).** `scripts/pending-scripts.mjs` builds the recording sheets from **origin/main's**
  text and flags branches/worktrees whose text differs (`textSource`, `diverges`); `video/engine/scripts/produce.mjs --video
  <slug>` runs audio → programme WAV → master stage 1 → frames → master stage 2 → report and stops at the first error (`--upload`
  also uploads, private); `import-recording.mjs` now drops zero-length Whisper word runs, trims ghost words, pushes clip edges
  to silence (`Comprobación de bordes`), saves `out/recording/<name>/import-gain.json` for `--only` re-imports and defaults
  `--only`'s voice name to narration.json's. Details: engine README «Guardias del importador», plan «Orden de trabajo» 0/6/7.
- **Remotion on this machine:** when the CPU is busy, the CLI's bundling blocks the event loop and
  Chrome's connection times out after 25 s. `render.mjs`/`qa-frames.mjs` therefore bundle first;
  for ad-hoc renders do `remotion bundle` then render from the bundle dir. In the Bash tool,
  Remotion renders need the sandbox disabled.
- **Bash gotcha in this harness:** commands containing backticks fail to parse before running —
  write patch scripts to a file (or use Edit/Write) instead of inline heredocs with backticks.
- `.claude/settings.local.json` has **stale hardcoded Bash paths** from a previous location
  (`/c/1ALLDOCUMENTS/ClaudeCodeProjects/TICourse`). Harmless but outdated — safe to fix if editing
  that file.
