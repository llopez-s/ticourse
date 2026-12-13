import type { Module } from '../lib/types';

export const S5_MODULES: Module[] = [
  // -------------------------------------------------------------------------
  {
    id: 's5m1',
    sectionId: 's5',
    title: 'Productos de inteligencia por audiencia',
    minutes: 14,
    objectives: [
      'Elegir el tipo de producto correcto para cada consumidor',
      'Gestionar el trade-off entre puntualidad y completitud',
      'Reconocer las secciones obligatorias de un flash alert',
      'Estructurar un catálogo de productos con SLAs',
    ],
    blocks: [
      {
        t: 'p',
        md: 'La diseminación falla más por **desajuste de audiencia** que por mal análisis. Antes de escribir una línea, responde: ¿quién lo lee? ¿qué decisión tiene delante? ¿cuánto tiempo tiene? ¿qué formato consume (ticket, informe, briefing oral)?',
      },
      {
        t: 'table',
        headers: ['Producto', 'Audiencia', 'Disparador', 'Longitud'],
        rows: [
          ['Flash alert / advisory', 'SOC, IR, IT', 'Amenaza activa que exige acción YA', '1 página, BLUF + acciones'],
          ['Informe de campaña', 'Hunters, detección, CTI peers', 'Cluster de actividad consolidado', '3–10 págs, TTPs + IOCs anexos'],
          ['Assessment estratégico', 'CISO, dirección, board', 'Ciclo periódico o decisión concreta', '2–5 págs, juicios + implicaciones'],
          ['Respuesta a RFI', 'Quien preguntó', 'Request for Information', 'Lo que pida la pregunta'],
          ['Feed técnico curado', 'Herramientas (SIEM/EDR/TIP)', 'Continuo', 'Indicadores con contexto'],
        ],
      },
      {
        t: 'callout',
        kind: 'tip',
        title: 'Puntualidad vs. completitud',
        md: 'La inteligencia **perfecta y tardía no existe**: llega tarde, luego no es inteligencia. Resuelve con productos escalonados: flash alert a las 2 horas («esto pasa, haz X, confianza media, seguirá informe»), informe completo a los 5 días. Comunica lo que sabes, lo que no, y cuándo habrá más.',
      },
      { t: 'h', text: 'Un producto sobre el papel: el flash alert' },
      {
        t: 'p',
        md: 'La teoría se vuelve concreta cuando ves el producto entero. Este es el esqueleto que usa el equipo de Meridian — una página, sin scroll, cada sección con un trabajo:',
      },
      {
        t: 'code',
        lang: 'text',
        title: 'Flash alert — esqueleto completo (ficticio)',
        text: `MERIDIAN CTI — FLASH ALERT MER-FA-2026-014        TLP:AMBER
Issued: 2026-04-18 11:40 UTC | Next review: 2026-04-25

BLUF: We assess with moderate confidence that GLASS VIPER
is running an active credential-phishing wave against
Meridian supplier portals. Block the indicators in annex A
and force MFA re-enrollment for supplier accounts TODAY.

WHAT WE KNOW
- 41 phishing emails to supply-chain staff since 06:00 UTC
- Lure: "urgent PO revision", spoofed supplier domain
- Live credential harvesting on cdn-sync-status.example

WHAT WE DO NOT KNOW YET
- Whether any credentials were submitted (under review)

ACTIONS REQUESTED (by 18:00 UTC)
1. Block domain + URL set (annex A) at proxy and gateway
2. Force password reset + MFA re-enroll: portal users
3. Report clicks to IR via #ir-hotline

NEXT UPDATE: 2026-04-18 17:00 UTC or on material change
Contact: cti@meridian.example | Ref: MER-2026-011`,
      },
      {
        t: 'p',
        md: 'Desglose: el **BLUF** lleva juicio + confianza + acción con plazo (no «se ha observado actividad»); **what we do not know** evita que el lector sobre-interprete y compra tiempo honestamente; las **acciones llevan deadline** y dueño implícito; y **next update** convierte el silencio posterior en señal («sin noticias = sin cambios»), no en duda. Todo lo que no ayuda a decidir en los próximos minutos — atribución fina, narrativa, ACH — se va al informe de campaña.',
      },
      {
        t: 'table',
        headers: ['Producto', 'SLA típico', 'Decisión que habilita'],
        rows: [
          ['Flash alert', '≤ 2–4 h desde confirmación', 'Bloqueo y contención inmediatos'],
          ['Informe de campaña', '3–5 días tras consolidar el cluster', 'Hunting, ingeniería de detección, priorización'],
          ['Assessment estratégico', 'Trimestral o ligado a una decisión', 'Presupuesto, postura, apetito de riesgo'],
          ['Respuesta a RFI', '24–72 h según complejidad', 'La decisión concreta del solicitante'],
          ['Feed curado', 'Continuo (latencia de minutos)', 'Bloqueo y correlación automatizados'],
        ],
      },
      {
        t: 'callout',
        kind: 'example',
        title: 'El mismo hallazgo, dos audiencias',
        md: 'Hallazgo: GLASS VIPER registró 3 dominios nuevos esta noche. **Para el SOC:** «Dominios añadidos al blocklist (anexo); reglas Sigma 14–16 actualizadas; hunt sugerido sobre autenticaciones de proveedores entre 00:00 y 06:00 UTC.» **Para el CISO:** «La campaña contra nuestros proveedores continúa y se acelera. Riesgo principal: acceso a diseño de propulsión vía cuentas de terceros. Recomendamos adelantar la revisión de accesos de proveedores prevista para Q4.» Mismo análisis, distinto verbo: el SOC recibe acciones; el CISO recibe riesgo y una decisión. Ninguno recibe el volcado de datos.',
      },
      {
        t: 'check',
        q: {
          q: 'Why does a disciplined flash alert template include a "WHAT WE DO NOT KNOW YET" section?',
          choices: [
            'To shift legal liability onto consumers who act before the full campaign report is published',
            'To prevent over-reading, set honest expectations, and signal what the follow-up will address',
            'To list open questions so consumers can answer them before intel finishes the analysis',
            'Because TLP requires every product to declare its gaps before it can be shared outside the team',
          ],
          answer: 1,
          explain:
            'Explicit unknowns are analytic honesty in product form: consumers act on what is known without assuming more, and they know an update is coming.',
        },
      },
      {
        t: 'p',
        md: 'Un equipo maduro publica un **catálogo de productos**: nombres, plantillas, audiencias, SLAs y clasificación TLP por defecto. Los consumidores saben qué pedir y qué esperar; el equipo deja de reinventar formatos bajo presión.',
      },
      {
        t: 'check',
        q: {
          q: 'An active phishing wave is hitting your company right now. The FIRST product to ship is:',
          choices: [
            'A 10-page campaign report with full ACH analysis, so every action rests on complete evidence',
            'A one-page flash alert: what is happening, what to do now, confidence, and when more will follow',
            'A quarterly strategic assessment placing the wave in sector trends, with judgments for the board',
            'An RFI to the sector ISAC asking whether members see the wave, holding all action until it replies',
          ],
          answer: 1,
          explain:
            'Timeliness beats completeness when action is needed. The deep report follows once the dust settles.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'The board asks how espionage trends should shape next year\'s security budget. The right product is:',
          choices: [
            'An IOC feed of the espionage actors active in our sector, refreshed weekly',
            'A strategic assessment with judgments, confidence, and business implications',
            'A Sigma rule pack mapped to espionage TTPs, with detection coverage statistics',
            'A sandbox report on the latest espionage malware, with full behavioral detail',
          ],
          answer: 1,
          explain:
            'Strategic consumers need analytic judgments tied to decisions — never raw technical indicators.',
        },
      },
      {
        t: 'video',
        title: 'Del flash alert al BLUF: probabilidad y confianza',
        youtube: 'JAbH56on6CA',
        poster: 'videos/producto-bluf-poster.png',
        transcript: 'videos/producto-bluf-transcript.txt',
      },
    ],
    quiz: [
      {
        id: 's5m1q1',
        domain: 'Dissemination',
        prompt: 'The first question to answer before producing ANY intelligence product is:',
        choices: [
          'Which template and TLP marking will the product use?',
          'Who is the consumer and what decision do they face?',
          'How many indicators and sources can we cite in it?',
          'Which analytic technique best supports the findings?',
        ],
        choiceExplanations: [
          "Format and sharing restrictions matter once you know the audience.",
          "Identify who must decide what and by when. Use that answer to choose depth and timing.",
          "A target count rewards volume even when one observation would settle the issue.",
          "The technique should fit the uncertainty the reader needs resolved.",
        ],
        answer: 1,
        explain:
          'Audience and decision drive format, depth, language and timing. Everything else follows.',
      },
      {
        id: 's5m1q2',
        domain: 'Dissemination',
        prompt:
          'Why are staged products (flash alert → full report) better than waiting for complete analysis?',
        choices: [
          'They multiply the products the team ships, which raises output metrics and shows a productive program',
          'Late intelligence fails its purpose; staged delivery gives actionable knowledge at each moment with honest caveats',
          'Flash alerts let the team skip the full analysis whenever the first assessment proves accurate enough',
          'Consumers can wait for the final report while the flash alert simply records that the team knew first',
        ],
        choiceExplanations: [
          "More outputs can increase workload without improving a decision.",
          "Send the time-sensitive judgment with explicit limits and schedule an update. Review the cost of waiting.",
          "An early alert still needs verification and a clear statement of uncertainty.",
          "Some decisions expire before the full report is ready.",
        ],
        answer: 1,
        explain:
          'Decisions cannot wait for perfection. Deliver what is known, mark confidence, promise the follow-up.',
      },
      {
        id: 's5m1q3',
        domain: 'Dissemination',
        prompt: 'An RFI (Request for Information) process exists so that:',
        choices: [
          'Consumers can task the intel team with specific questions through a defined channel, feeding the requirements process',
          'The team can redirect ad hoc questions away from analysts so standing collection plans are never disrupted',
          'Vendors can be asked for extra feeds whenever a consumer question exceeds what internal collection covers',
          'Consumers can request copies of finished reports from the archive without contacting analysts directly',
        ],
        choiceExplanations: [
          "An RFI gives the consumer a route to ask a focused question and receive a tracked answer.",
          "Routing a difficult query elsewhere is a possible administrative step, not the purpose of intake.",
          "A vendor may help answer a request. The process also works with internal sources.",
          "Retrieving an existing document is only one possible response to an information need.",
        ],
        answer: 0,
        explain:
          'RFIs formalize ad hoc consumer questions — and reveal recurring needs that should become standing requirements.',
      },
      {
        choiceExplanations: [
          "Correct analysis can still go unused. No conflicting evidence is provided to show that the assessment itself was wrong.",
          "An executive needs the decision, consequences and timing up front. Preserve technical detail in an annex for readers who need it.",
          "A restrictive marking could limit circulation. Nothing here identifies the marking or suggests forwarding was necessary.",
          "Assuming disinterest overlooks the observable mismatch in length and detail. Test a decision-focused summary before judging motivation.",
        ],
        id: 's5m1q4',
        domain: 'Dissemination',
        prompt:
          'A 40-page deeply technical report sent to executives generates no action. The MOST likely failure is:',
        choices: [
          'Analytic error: the judgments were wrong, so executives rightly disregarded them',
          'Audience mismatch: wrong product, length and language for strategic consumers',
          'Marking error: TLP:RED was too strict, so executives could not forward the report',
          'Consumer apathy: executives rarely act on cyber intelligence, whatever its format',
        ],
        answer: 1,
        explain:
          'Right analysis in the wrong vehicle fails. Strategic consumers need short, judgment-led products with implications.',
      },
      {
        choiceExplanations: [
          "A catalog can help explain the team to sponsors. Templates and service commitments primarily shape day-to-day expectations.",
          "Readers can match their decision deadline to a product, and authors know what it must contain. Predictability matters during urgent work.",
          "A template describes expected content. Evidence of approval requires a record of what actually happened to a particular product.",
          "Different templates support different levels of detail. A time-critical alert should not wait for a long-form analysis.",
        ],
        id: 's5m1q5',
        domain: 'Dissemination',
        prompt: 'A product catalog with templates and SLAs primarily provides:',
        choices: [
          'Marketing: a polished brochure of the team\'s offerings that helps justify its budget to leadership',
          'Predictability: consumers know what to request and expect; the team keeps consistent quality under pressure',
          'Compliance: documented evidence for auditors that every product passed a formal approval step',
          'Depth: a guarantee that every product follows the full long-form template, whatever the time pressure',
        ],
        answer: 1,
        explain:
          'Standardized products professionalize dissemination and set expectations on both sides.',
      },
      {
        choiceExplanations: [
          "A quarterly outlook may help a SOC manager plan capacity. A shift analyst typically needs information usable in immediate triage.",
          "Attribution tags add context but still leave directors to infer business impact. Start a board briefing with the decision required.",
          "Campaign-level patterns give these readers an appropriate basis for evaluating defensive coverage. The product matches the decision horizon.",
          "A strategic PDF suits human review. An automated consumer needs structured fields with consistent semantics.",
        ],
        id: 's5m1q6',
        domain: 'Dissemination',
        prompt:
          'Which pairing is CORRECT?',
        choices: [
          'SOC analysts → quarterly geopolitical trends assessment with sector outlook',
          'Board of directors → raw IOC feed with actor attribution and kill chain tags',
          'Threat hunters → campaign report with TTPs and detection opportunities',
          'TIP/SIEM → strategic assessment PDF with judgments and business implications',
        ],
        answer: 2,
        explain:
          'Hunters consume operational intelligence: how the actor behaves and where to look. The other pairings are classic mismatches.',
      },
      {
        choiceExplanations: [
          "Waiting for a complete report leaves an urgent decision unsupported. A preliminary product can label uncertainty and promise an update.",
          "In this course's catalog the short alert comes first. State what is known, what remains uncertain, who must act and when the team will update them.",
          "Quarterly analysis can capture investment implications later. The current incident requires communication on a shorter timescale.",
          "Raw records may help a specialist immediately. Sending them to everyone shifts the interpretation burden onto recipients.",
        ],
        id: 's5m1q7',
        domain: 'Dissemination',
        prompt:
          'An active intrusion is confirmed at 09:00. Per a mature product catalog, the intel team\'s FIRST deliverable and timing should be:',
        choices: [
          'A full campaign report within 5 days, nothing before, so no partial judgment ever needs revising',
          'A one-page flash alert within ~2–4 hours: BLUF, known/unknown, actions with a deadline, next-update time',
          'A strategic assessment at quarter end, placing the intrusion in sector-wide trends and its budget implications',
          'A raw log export immediately, so every consumer can run its own analysis of the intrusion in parallel',
        ],
        answer: 1,
        explain:
          'Staged delivery starts with the fast, action-oriented product under its SLA; depth follows in the campaign report.',
      },
      {
        choiceExplanations: [
          "Sharing restrictions come from the sender's marking. A missed update does not automatically change the audience.",
          "Recipients need to know whether silence means no change or delayed analysis. A scheduled update can explicitly report no change.",
          "Confidence depends on the basis for the judgment. Passing a triage deadline does not mechanically alter it.",
          "The initial tasks may be complete while uncertainty persists. A closeout or next update prevents people relying indefinitely on stale advice.",
        ],
        id: 's5m1q8',
        domain: 'Dissemination',
        prompt: 'A flash alert that omits a "next update" commitment causes which failure mode?',
        choices: [
          'Marking drift: without a scheduled update the alert reverts to TLP:RED and recipients can no longer share it',
          'Silence-anxiety: recipients cannot tell "no change" from "no one is watching", so they chase analysts or act on stale data',
          'BLUF decay: the bottom line loses its confidence level once the alert outlives the SOC\'s standard triage window',
          'None: updates are optional, since a flash alert is complete once the immediate actions in it have been executed',
        ],
        answer: 1,
        explain:
          'A stated update cadence turns later silence into information ("no news = no change") instead of uncertainty.',
      },
      {
        choiceExplanations: [
          "The reader learns that work is underway but cannot tell who is affected or what decision is needed.",
          "The lead supplies a judgment, scope, confidence and a deadline for action. Those features make it the strongest summary among the choices.",
          "A promise of analysis next week leaves today's reader without an immediate decision or a useful assessment of scope.",
          "A large annex can preserve evidence. It cannot replace a lead explaining why the material matters now.",
        ],
        id: 's5m1q9',
        domain: 'Dissemination',
        prompt:
          'Which BLUF is correctly built for a flash alert?',
        choices: [
          '"Suspicious activity has been observed in the environment over the past few days; various indicators are being investigated by the team."',
          '"We assess with moderate confidence that an active phishing wave targets supplier portals; block annex A indicators and force MFA re-enrollment today."',
          '"A phishing wave may be affecting some users; a full analysis with confidence levels, attribution and recommended actions will follow next week."',
          '"See annex A for 4,000 indicators from the phishing wave, including sender addresses, URLs, attachment hashes and supplier portal logs."',
        ],
        answer: 1,
        explain:
          'A flash BLUF carries judgment + confidence + immediate action with a deadline. Passive observations, promises, or data dumps do not drive decisions.',
      },
      {
        choiceExplanations: [
          "Executives may be authorized to read technical material. Relevance to their decision is the reason to adapt the report.",
          "The CISO can change priorities while operators maintain controls. Keep the factual assessment consistent and tailor each requested action.",
          "Counting products would reward duplication even when nobody acts. Judge success by whether each reader can use the finding.",
          "TLP addresses permissible distribution. It does not prescribe a separate writing style for every job level.",
        ],
        id: 's5m1q10',
        domain: 'Dissemination',
        prompt:
          'The CISO version of a finding says "supplier-account risk to propulsion data; advance the Q4 access review" while the SOC version lists blocked domains and updated rules. This split exists because:',
        choices: [
          'Policy forbids executives from seeing technical data, so a sanitized version must always be produced for them',
          'Each audience receives the verb it can act on: decisions and risk for strategic consumers, technical actions for operators',
          'Two versions double the team\'s output metrics, which is how dissemination value is usually reported to leadership',
          'TLP requires separate documents whenever the same finding goes to audiences at different levels of the same organization',
        ],
        answer: 1,
        explain:
          'Same analysis, different actionable language per consumer. Sending either version to the other audience produces shelfware.',
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's5m2',
    sectionId: 's5',
    title: 'Escribir inteligencia: BLUF y lenguaje estimativo',
    minutes: 14,
    objectives: [
      'Escribir con BLUF y línea analítica clara',
      'Usar el vocabulario estimativo de ICD 203',
      'Separar probabilidad del evento y confianza en el juicio',
    ],
    blocks: [
      {
        t: 'p',
        md: '**BLUF — Bottom Line Up Front**: la conclusión va primero. El lector decide en 30 segundos si necesita seguir. Estructura canónica: juicio principal (con confianza) → hallazgos clave → evidencia/análisis → implicaciones → recomendaciones → anexos técnicos.',
      },
      {
        t: 'callout',
        kind: 'example',
        title: 'BLUF de manual',
        md: '«**We assess with high confidence that VELVET CICADA, an espionage-motivated intrusion set, exfiltrated propulsion design data from Meridian between March and May.** We assess with moderate confidence that supplier portals were the initial access vector. Further targeting of Meridian suppliers is likely in the next 90 days.»',
      },
      { t: 'h', text: 'Lenguaje estimativo (ICD 203)' },
      {
        t: 'p',
        md: 'Las palabras de probabilidad significan cosas distintas para cada lector… salvo que las **estandarices**. La comunidad de inteligencia de EE. UU. (ICD 203) fija bandas:',
      },
      {
        t: 'table',
        headers: ['Expresión', 'Probabilidad aproximada'],
        rows: [
          ['almost no chance / remote', '01–05%'],
          ['very unlikely / highly improbable', '05–20%'],
          ['unlikely / improbable', '20–45%'],
          ['roughly even chance', '45–55%'],
          ['likely / probable', '55–80%'],
          ['very likely / highly probable', '80–95%'],
          ['almost certain / nearly certain', '95–99%'],
        ],
      },
      {
        t: 'callout',
        kind: 'warn',
        title: 'Probabilidad ≠ confianza',
        md: 'Dos diales independientes: la **probabilidad** habla del evento («likely» ≈ 55–80%); la **confianza** habla de tu base analítica (calidad de fuentes, cantidad de evidencia, solidez del razonamiento: low/moderate/high). Puedes emitir «likely, low confidence» (evidencia escasa apunta en una dirección) o «unlikely, high confidence» (evidencia sólida dice que no). **No digas «high confidence» para subir el “likely” a “very likely”** — son ejes distintos.',
      },
      {
        t: 'list',
        items: [
          'Prohibido el **weasel wording**: «podría posiblemente quizás» no informa nada — toda frase con «could/might/may» es técnicamente cierta y analíticamente vacía.',
          'Un juicio por frase; la evidencia separada del juicio («We assess X **based on** Y and Z»).',
          'Los hechos se citan; los juicios se *poseen*: «we assess», no «it is believed».',
        ],
      },
      {
        t: 'check',
        q: {
          q: 'Per ICD 203 bands, "very likely" corresponds to approximately:',
          choices: ['20–45%', '45–55%', '55–80%', '80–95%'],
          answer: 3,
          explain:
            '"Very likely" sits at 80–95%. "Likely" is 55–80%; "almost certain" is 95–99%.',
        },
      },
      {
        t: 'check',
        q: {
          q: '"We assess it is LIKELY the actor will target suppliers (LOW confidence)." This statement means:',
          choices: [
            'A contradiction: a "likely" judgment requires high confidence, so it should be rewritten as "possible"',
            'The thin evidence points to a 55–80% probability, but the analytic basis is weak and could shift with new evidence',
            'The probability is low: LOW confidence pulls the estimate below 50%, so the event is more unlikely than likely',
            'The analyst trusts the sources fully but doubts whether the actor has the capability to target suppliers',
          ],
          answer: 1,
          explain:
            'Probability describes the event; confidence describes the strength of the evidence base. They vary independently.',
        },
      },
      {
        t: 'callout',
        kind: 'exam',
        title: 'Nota de examen',
        md: 'Memoriza las bandas ICD 203 (las practicarás en el **Lab 5A: Calibration Range**) y la separación probabilidad/confianza. Es de lo más preguntado del dominio de diseminación.',
      },
    ],
    quiz: [
      {
        id: 's5m2q1',
        domain: 'Dissemination',
        prompt: 'BLUF means:',
        choices: [
          'Putting all technical detail first so consumers can verify it before the conclusion',
          'Leading with the bottom-line judgment so consumers get the conclusion immediately',
          'Building the evidence in sequence so the conclusion lands at the end, fully supported',
          'Bolding key lines and adding headers so skimming readers find the important parts',
        ],
        choiceExplanations: [
          "Leading with technical detail makes the reader reconstruct the decision.",
          "Put the main judgment and its implication first. Check whether the opening alone answers the question.",
          "A chronological argument delays the takeaway until the end.",
          "Typography highlights text but does not determine the order of the argument.",
        ],
        answer: 1,
        explain:
          'Bottom Line Up Front: conclusion first, support after. Respect the consumer\'s time.',
      },
      {
        choiceExplanations: [
          "This interval is near the extreme low end of the scale. It communicates substantially stronger doubt than unlikely.",
          "On the course's ICD 203 scale, unlikely spans roughly 20–45 percent. Confirm the scale in use before interpreting another organization's wording.",
          "This range sits above an even chance and belongs on the likely side. Check the direction before comparing endpoints.",
          "Such high values indicate strong expectation of occurrence. Low confidence in evidence would be a different dimension.",
        ],
        id: 's5m2q2',
        domain: 'Dissemination',
        prompt: 'Per ICD 203, "unlikely" maps approximately to:',
        choices: ['01–05%', '20–45%', '55–80%', '80–95%'],
        answer: 1,
        explain:
          'Unlikely/improbable ≈ 20–45%. Very unlikely is 5–20%.',
      },
      {
        id: 's5m2q3',
        domain: 'Dissemination',
        prompt: 'Analytic CONFIDENCE (low/moderate/high) expresses:',
        choices: [
          'The probability of the event occurring, expressed with words of estimative probability',
          'The strength of the analytic basis: source quality, evidence quantity, reasoning soundness',
          'How strongly the analyst personally believes the judgment, regardless of the evidence base',
          'The sensitivity of the sources behind the judgment, which determines its TLP marking',
        ],
        choiceExplanations: [
          "Likelihood describes the event. An unlikely event can be assessed with high confidence.",
          "Confidence concerns the quality, consistency and sufficiency of support. Review what evidence would change that rating.",
          "Personal conviction can be strong even when the evidence is thin.",
          "Sensitivity governs handling. A restricted source can still be unreliable.",
        ],
        answer: 1,
        explain:
          'Confidence qualifies the judgment\'s foundation — independent from the event\'s probability.',
      },
      {
        choiceExplanations: [
          "Could possibly doubles the hedge, and an open-ended horizon gives the reader little basis for deciding when to act.",
          "An unnamed source and an unexplained confidence claim make the basis difficult to evaluate. Explain why limited evidence warrants that confidence.",
          "The judgment specifies a target, a 30-day horizon and supporting observations. For stricter ICD 203 writing, put the confidence explanation in a separate sentence.",
          "Urgency is a poor substitute for a calibrated estimate. The observation alone does not establish certainty or justify a recommendation covering every system.",
        ],
        id: 's5m2q4',
        domain: 'Dissemination',
        prompt:
          'Which sentence is the BEST-written analytic judgment?',
        choices: [
          '"The actor could possibly target backup infrastructure at some point in the future, given the reconnaissance activity and credentials seen recently."',
          '"It is believed by some that the actor might be planning something against backups (high confidence), although evidence remains limited at this time."',
          '"We assess it is likely (moderate confidence) the actor will target backup infrastructure within 30 days, based on staged credentials and reconnaissance of backup servers."',
          '"Backup infrastructure is at risk!! Staged credentials and backup-server reconnaissance mean an attack is coming soon, so act immediately on all systems."',
        ],
        answer: 2,
        explain:
          'Owned judgment ("we assess"), calibrated term (likely), explicit confidence, time bound, and stated evidence basis. The others are weasel-worded, unowned (with a confidence that contradicts its own evidence), or alarmist without any calibration.',
      },
      {
        choiceExplanations: [
          "Possibility alone leaves the reader unable to compare priorities. Add a time horizon, an assessed likelihood and the basis for the judgment.",
          "The sentence supplies no information about connectivity. Inferring a specific path would add an unsupported assumption.",
          "Identifying the asset can improve clarity. What is missing is an estimate of the event within a defined period.",
          "Would can express a conditional outcome. Replacing a hedge with unearned certainty leaves the evidence problem unresolved.",
        ],
        id: 's5m2q5',
        domain: 'Dissemination',
        prompt: 'Why is "the actor COULD compromise the OT network" analytically weak?',
        choices: [
          '"Could" is true of nearly anything possible, so it conveys no probability: unfalsifiable and decision-useless',
          'It implies the OT network is reachable from IT, which segmentation standards assume is never the case',
          'It is too precise: naming the OT network commits the team to a target before the evidence is complete',
          'It should say "would", since estimative language states assessed outcomes as certain once they are judged',
        ],
        answer: 0,
        explain:
          'Mere possibility is not assessment. Estimative language exists to communicate HOW likely.',
      },
      {
        choiceExplanations: [
          "A scheduled release is convenient but users may act on the earlier estimate in the meantime. Delay can compound the effect of an error.",
          "Show the old assessment, the new evidence and the reason for revision. Readers can then reconsider decisions made using the previous version.",
          "A sharing restriction cannot correct the substance of the original judgment. Recipients still need to learn what changed.",
          "Confidence and event probability can change independently. Reassess both and tell readers how the new evidence affected the conclusion.",
        ],
        id: 's5m2q6',
        domain: 'Dissemination',
        prompt:
          'New, solid evidence arrives that contradicts a published "likely" judgment. The team should:',
        choices: [
          'Stay silent until the next scheduled report, so a reversal does not damage the team\'s credibility',
          'Publish an update that revises the judgment and explains what new evidence changed it and why',
          'Re-mark the original report TLP:RED so that it stops circulating, and issue no further comment',
          'Keep the judgment but lower its confidence to LOW, without telling consumers what evidence arrived',
        ],
        answer: 1,
        explain:
          'Updating judgments on new evidence is the discipline working as intended. Hiding reversals destroys long-term credibility.',
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's5m3',
    sectionId: 's5',
    title: 'Diseminación técnica: IOCs, reglas y TLP aplicado',
    minutes: 15,
    objectives: [
      'Diseminar indicadores con contexto y caducidad',
      'Leer la anatomía de una regla YARA y una regla Sigma',
      'Reconocer cómo STIX/TAXII empaquetan y transportan indicadores',
      'Aplicar TLP a productos reales',
    ],
    blocks: [
      {
        t: 'p',
        md: 'La diseminación táctica tiene su propio oficio. Un dump de 5.000 IOCs sin contexto es trabajo para tu SOC, no inteligencia. Reglas mínimas: **contexto** (actor/campaña/fase/confianza), **fechas** (first/last seen, caducidad sugerida), **formato consumible** (STIX, CSV bien tipado, reglas listas) y **canal pactado** (TIP, TAXII, ticket — no un PDF con tablas). El contexto no es adorno: decide si el receptor **bloquea** o **caza**. Un valor de infraestructura compartida (un hosting o CDN que también sirve a terceros, quizá a tus propios receptores) enviado como valor pelado se lee como orden de bloqueo y tumba servicios legítimos el primer día; con actor, fase y una confianza baja se enruta a hunting. La caducidad no lo arregla: limita cuánto vive el indicador, no qué hacer con él mientras es válido.',
      },
      {
        t: 'list',
        items: [
          '**Indicadores** → para bloqueo/búsqueda inmediata; vida corta; con TTL.',
          '**Reglas de comportamiento** (YARA/Sigma) → detección duradera; arriba en la Pyramid of Pain.',
          '**Informes** → transfieren *comprensión*; alimentan hunting e ingeniería de detección.',
        ],
      },
      { t: 'h', text: 'El oficio de la regla: YARA' },
      {
        t: 'p',
        md: 'Una regla YARA describe **contenido de ficheros o memoria**: strings, bytes, metadatos. Tres secciones: `meta` (contexto para el humano), `strings` (qué buscar) y `condition` (la lógica que decide). Lee esta regla ficticia para el loader de GLASS VIPER:',
      },
      {
        t: 'code',
        lang: 'yara',
        title: 'Regla YARA — loader de GLASS VIPER (ficticia)',
        text: `rule GLASSVIPER_Loader_MemMap
{
    meta:
        author      = "Meridian CTI"
        description = "GLASS VIPER stage-1 loader: section map + named pipe"
        date        = "2026-04-18"
        reference   = "Internal report MER-2026-011"
        tlp         = "AMBER"

    strings:
        $api  = "MapViewOfSection" ascii
        $pipe = "vc_pipe_%08x" ascii wide
        $op   = { 6A 40 68 00 30 00 00 }
        $pdb  = "D:\\\\proj\\\\cicada\\\\loader\\\\Release\\\\ldr.pdb"

    condition:
        uint16(0) == 0x5A4D
        and filesize < 250KB
        and ( $pdb or 2 of ($api, $pipe, $op) )
}`,
      },
      {
        t: 'p',
        md: 'La `condition` es **el arte**. `$api` aparece en miles de binarios legítimos: solo, generaría una tormenta de falsos positivos. Por eso exige **co-ocurrencia** (`2 of`) o un artefacto de alta especificidad por sí solo (el **PDB path** del desarrollador). `uint16(0) == 0x5A4D` ancla el `MZ` de un ejecutable PE y `filesize` acota el coste de escaneo. Regla de oro: cada string genérico debe ganarse su disparo acompañado; los artefactos únicos (PDB, pipe con formato propio, mutex) pueden disparar solos.',
      },
      { t: 'h', text: 'Sigma: el comportamiento en los logs' },
      {
        t: 'p',
        md: 'YARA mira *contenido*; **Sigma** mira *eventos*. Es un formato YAML genérico que se **convierte** al lenguaje de tu SIEM (Splunk, Sentinel, Elastic…) — no se ejecuta directamente. Esta regla ficticia caza el staging de GLASS VIPER con un `certutil` renombrado:',
      },
      {
        t: 'code',
        lang: 'sigma',
        title: 'Regla Sigma — certutil renombrado decodificando payload (ficticia)',
        text: `title: GLASS VIPER Staging via Renamed Certutil
id: 4b8d2f6a-9c31-4e02-b7aa-meridian0042
status: experimental
description: Renamed certutil.exe decoding a staged payload
references:
    - Internal report MER-2026-011
logsource:
    product: windows
    category: process_creation
detection:
    selection:
        OriginalFileName: 'CertUtil.exe'
        CommandLine|contains:
            - '-decode'
            - '-urlcache'
    filter_expected:
        Image|endswith: '\\certutil.exe'
    condition: selection and not filter_expected
falsepositives:
    - Admin tooling that copies certutil under another name (rare)
level: high`,
      },
      {
        t: 'p',
        md: 'Detalle elegante: el actor renombra `certutil.exe` a `wcssvc.exe`, pero **`OriginalFileName` viene del PE header**, no del nombre en disco — renombrar no lo cambia. La regla selecciona por identidad real del binario y excluye el uso con su nombre legítimo. Esto es detección **de comportamiento**: sobrevive a que el actor cambie dominios, hashes y nombres de fichero.',
      },
      {
        t: 'table',
        headers: ['', 'YARA', 'Sigma'],
        rows: [
          ['Examina', 'Ficheros y memoria (contenido binario)', 'Eventos de log (telemetría)'],
          ['Corre en', 'Scanner, sandbox, EDR, repo de muestras', 'SIEM, tras convertirla al backend'],
          ['Detecta', 'Familias de malware, tooling, documentos armados', 'Comportamiento: procesos, command lines, accesos'],
          ['Sobrevive a', 'Rotación de infraestructura (C2, dominios) y, si se ancla en artefactos estables del binario (PDB path, estructura de secciones, strings propios), re-compilaciones que sí cambian el hash; no a un cambio de packer ni a reescribir el código', 'Rotación de infraestructura, re-compilación y renombrado de herramientas (mira el comportamiento, no el fichero); no a un cambio de técnica'],
          ['Nivel Pyramid of Pain', 'Tools (artefactos del binario)', 'TTPs (comportamiento observable)'],
        ],
      },
      {
        t: 'check',
        q: {
          q: 'A YARA rule with condition `any of ($s*)` over generic API strings floods the SOC with false positives. The BEST fix is:',
          choices: [
            'Delete the generic strings section and rely on filesize and PE header checks to keep the rule selective',
            'Require co-occurrence (e.g., 2 of) and anchor on high-specificity artifacts like a PDB path or named pipe',
            'Raise the filesize limit to 10MB so the rule evaluates larger samples and dilutes the false positive rate',
            'Convert the rule to Sigma so it runs on process logs, where generic API strings no longer cause noise',
          ],
          answer: 1,
          explain:
            'Generic strings must earn their trigger together; unique developer artifacts can fire alone. That balance is the craft of the condition.',
        },
      },
      {
        t: 'video',
        title: 'YARA y Sigma: del indicador a la regla',
        youtube: 'OHxUu9cjnVA',
        poster: 'videos/reglas-aeropuerto-poster.png',
        transcript: 'videos/reglas-aeropuerto-transcript.txt',
      },
      { t: 'h', text: 'STIX/TAXII: el indicador empaquetado' },
      {
        t: 'p',
        md: '**STIX** es el formato (objetos JSON tipados y relaciones); **TAXII** es el protocolo de transporte (collections de las que los consumidores hacen *pull*, o canales *push*). Un indicador STIX serio lleva el patrón, su **caducidad como dato** y su contexto como relación:',
      },
      {
        t: 'code',
        lang: 'json',
        title: 'STIX 2.1 — indicator + relationship (ficticio)',
        text: `{
  "type": "bundle",
  "id": "bundle--c4e6f0aa-2b1d-4c77-9e01-meridian0007",
  "objects": [
    {
      "type": "indicator",
      "spec_version": "2.1",
      "id": "indicator--7d1f43b2-55aa-4f0e-8c11-meridian0031",
      "created": "2026-04-18T09:30:00Z",
      "name": "GLASS VIPER credential-harvest domain",
      "pattern": "[domain-name:value = 'cdn-sync-status.example']",
      "pattern_type": "stix",
      "valid_from": "2026-04-18T00:00:00Z",
      "valid_until": "2026-07-18T00:00:00Z",
      "confidence": 80,
      "labels": ["malicious-activity"]
    },
    {
      "type": "relationship",
      "spec_version": "2.1",
      "id": "relationship--a90b77c3-1e42-4d18-a2f4-meridian0090",
      "relationship_type": "indicates",
      "source_ref": "indicator--7d1f43b2-55aa-4f0e-8c11-meridian0031",
      "target_ref": "intrusion-set--44af81d9-0f3c-4e55-9b27-meridian0002"
    }
  ]
}`,
      },
      {
        t: 'p',
        md: 'Fíjate en lo que el JSON *obliga* a hacer bien: `valid_until` materializa el **TTL** (el retiro del indicador deja de depender de la memoria del consumidor), `confidence` viaja con el dato, y la `relationship` hacia el `intrusion-set` responde el «¿y esto de quién es?» sin abrir un PDF. El TIP del consumidor ingiere la collection TAXII, deduplica y enruta cada tipo a su destino (dominios → proxy, hashes → EDR, reglas → SIEM).',
      },
      {
        t: 'callout',
        kind: 'example',
        title: 'TLP aplicado',
        md: 'Informe completo de VELVET CICADA con detalles de víctima → **TLP:AMBER+STRICT** (solo interno). Anexo de IOCs reescrito sin datos de víctima para el ISAC del sector → **TLP:AMBER** o **GREEN** según acuerdo. Advisory genérico «se está explotando X, parchea» → **TLP:CLEAR**. Un mismo análisis, tres productos, tres marcas.',
      },
      {
        t: 'callout',
        kind: 'exam',
        title: 'Nota de examen',
        md: 'Trampas recurrentes: **STIX = formato, TAXII = transporte** (no los intercambies); el TLP de un feed lo hereda **cada objeto** que contiene (en STIX viaja como marking-definition); un indicador **sin caducidad** no es más completo — es deuda para el consumidor; y Sigma **no se ejecuta** en el SIEM: se convierte a su lenguaje nativo.',
      },
      {
        t: 'p',
        md: 'Cierra siempre el bucle: ¿los IOCs produjeron hits? ¿las reglas dispararon? ¿alguien usó el informe? La telemetría de uso es tu **feedback** (S1M4) y tu argumento de presupuesto (S5M5).',
      },
      {
        t: 'check',
        q: {
          q: 'You share a victim-detail-rich report internally and a sanitized IOC annex with your sector ISAC. The appropriate markings are:',
          choices: [
            'Both TLP:CLEAR, since the ISAC annex is sanitized and the internal report never leaves the company',
            'Internal report TLP:AMBER+STRICT; sanitized ISAC annex TLP:AMBER/GREEN per community agreement',
            'Both TLP:RED, since the annex derives from a report with victim detail and inherits its marking',
            'Internal report TLP:CLEAR since it stays in-house; ISAC annex TLP:RED to protect the shared data',
          ],
          answer: 1,
          explain:
            'Derivative products get their own markings: strictest for victim detail, community-appropriate for sanitized technical data.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'Which dissemination form provides the LONGEST-lived detection value?',
          choices: [
            'A curated list of C2 IP addresses with first and last seen',
            'Behavioral Sigma/YARA rules capturing the actor\'s tradecraft',
            'A hash blocklist covering every sample of the actor\'s malware',
            'A daily feed of newly registered phishing domains of the actor',
          ],
          answer: 1,
          explain:
            'Behavioral rules sit high on the Pyramid of Pain and survive infrastructure rotation.',
        },
      },
    ],
    quiz: [
      {
        id: 's5m3q1',
        domain: 'Dissemination',
        prompt: 'The MINIMUM context that should accompany a disseminated indicator includes:',
        choices: [
          'Nothing beyond the value and type, since structured feeds infer the rest',
          'Associated actor/campaign, kill chain phase, first/last seen, and confidence',
          'The analyst\'s narrative opinion of the actor\'s motives and likely sponsor',
          'The originating vendor, its feed price tier, and the licence that applies to it',
        ],
        answer: 1,
        choiceExplanations: [
          "A platform can tell that a value represents a domain. It cannot infer when the producer saw it or whether the underlying assessment is tentative.",
          "Dates and confidence help the recipient judge relevance. Include the campaign and phase when supported, distinguishing direct observations from inferred associations.",
          "A motive may belong in an assessment for leadership. Speculating about a sponsor gives the recipient little basis for deciding whether the observation is still relevant.",
          "License conditions may limit reuse and must be respected. The price of a subscription tells an analyst very little about the evidence for a particular claim.",
        ],
        explain:
          "Treat the list as a guide to useful context, not a mandatory STIX schema. Report when the observation was made, what it may mean and how much confidence to place in it. If the actor or phase is unknown, say so. Naming a sponsor is unnecessary for sharing a useful observation.",
      },
      {
        id: 's5m3q2',
        domain: 'Dissemination',
        prompt: 'Why should disseminated IOCs carry an expiration/TTL guidance?',
        choices: [
          'To keep feeds small, because consumer platforms reject files above a fixed indicator count',
          'Because infrastructure is recycled; stale indicators degrade into false-positive generators',
          'Because the TAXII protocol rejects any indicator object that is sent without an expiry date',
          "So partners delete the producer's data on schedule, as TLP requires for AMBER material",
        ],
        answer: 1,
        choiceExplanations: [
          "Retiring outdated material may reduce the size of a feed. There is no single capacity limit shared by every receiving platform that determines when an observation loses relevance.",
          "An address can acquire an unrelated owner. Treating every later match as evidence of the original activity can generate false alarms.",
          "TAXII defines how systems exchange objects. STIX 2.1 allows an Indicator without valid_until, so a missing end date alone does not make transfer invalid.",
          "TLP:AMBER limits further distribution. A retention agreement could impose a deletion date, but the label itself supplies no such schedule.",
        ],
        explain:
          "Imagine a hosting address reassigned to a new customer. The original observation can remain historically accurate even though a present-day match has a different explanation. A review date helps separate those two uses.",
      },
      {
        id: 's5m3q3',
        domain: 'Dissemination',
        prompt:
          'A partner asks for your campaign report to share with their clients. The report is TLP:AMBER+STRICT. You should:',
        choices: [
          'Let them share it, since TLP:AMBER+STRICT allows recipients to pass it to clients on a need-to-know basis',
          'Decline, or produce a re-marked sanitized version: AMBER+STRICT limits sharing to the recipient organization',
          'Re-mark the original report TLP:CLEAR retroactively so the partner and its clients can all use it freely',
          'Send it to the partner unchanged and let them strip the marking, since clients only need the technical content',
        ],
        answer: 1,
        choiceExplanations: [
          "Ordinary TLP:AMBER can include clients with a protective need to know. The STRICT suffix removes that extension to clients.",
          "Declining is appropriate without authorization. The source can approve a separate version with sensitive details removed and a marking suitable for the intended recipients.",
          "TLP:CLEAR would allow much wider distribution than the requested client briefing. A recipient cannot grant itself those rights by changing a label.",
          "Removing a marking changes what clients see, not what the source authorized. Technical details remain subject to the same distribution limits as the rest of the report.",
        ],
        explain:
          "Start by identifying the source and the proposed audience. TLP:AMBER+STRICT keeps distribution inside the recipient organization. A recipient must obtain explicit permission from the source before sharing more widely. Only release a revised version if the source authorizes that audience and content.",
      },
      {
        id: 's5m3q4',
        domain: 'Dissemination',
        prompt: 'Measuring whether shared rules fired and reports were used serves to:',
        choices: [
          'Identify consumers who ignore products so that their access to intelligence can be cut',
          'Close the feedback loop and demonstrate the intel function\'s value with usage evidence',
          'Raise the team\'s volume metrics by counting every rule deployment as a delivered product',
          'Keep TAXII collections in sync by confirming each consumer has polled the latest objects',
        ],
        answer: 1,
        choiceExplanations: [
          "Low use may reveal late delivery or a mismatch with the audience. Cutting access would remove the opportunity to learn which problem to correct.",
          "Evidence of use helps the team ask better follow-up questions. Even frequent alerts need a quality check before they count as evidence of useful results.",
          "One report can support many deployments. Counting each as a new product inflates production figures and leaves the original question about usefulness unanswered.",
          "A retrieval record establishes that a system requested data. It cannot establish that an analyst used the report in a decision.",
        ],
        explain:
          "Separate delivery, use and outcome. A report may arrive, be read and still change no decision. Ask the consumer what they did differently and whether the result was useful before claiming an improvement.",
      },
      {
        id: 's5m3q5',
        domain: 'Dissemination',
        prompt:
          'Your SOC receives 5,000 uncontextualized IOCs weekly from a partner and ignores them. The root problem is:',
        choices: [
          'The SOC lacks the discipline to triage partner data, which is a staffing problem, not a dissemination one',
          'Data dumped without context or prioritization is unconsumable: dissemination without audience design',
          'The IOCs arrive as CSV instead of STIX, so the SOC cannot ingest them automatically into the SIEM',
          'The partner breaks TLP by sharing that volume, so the SOC is right to quarantine the data unread',
        ],
        answer: 1,
        choiceExplanations: [
          "Staffing can affect throughput, but the case gives no measure of analyst capacity. It explicitly tells us that the material lacks context.",
          "The recipient has no basis for ranking 5,000 values by urgency or local relevance. Agreeing on priorities with the SOC addresses that gap.",
          "Changing formats could reduce manual entry. A structured record can still omit the reason a particular observation matters to this organization.",
          "TLP governs who may receive information. A large batch can respect those limits just as a single report can violate them.",
        ],
        explain:
          "Ask the SOC which decisions it must make during a shift. A small, prioritized set with dates, confidence and a reason for relevance can be tested against those needs. The weekly count alone says little about the usefulness of the exchange.",
      },
      {
        id: 's5m3q6',
        domain: 'Dissemination',
        prompt: 'STIX/TAXII-based machine-to-machine sharing is MOST appropriate for:',
        choices: [
          'Strategic board assessments that need consistent formatting across every quarter',
          'High-volume, structured indicator and relationship data flowing into TIPs and SIEMs',
          'Sensitive HR or insider investigations that must stay with a few named analysts',
          'Replacing human-readable reports, since analytic narrative can be encoded as objects',
        ],
        answer: 1,
        choiceExplanations: [
          "Directors usually need consequences, uncertainty and choices in concise prose. A regular reporting schedule alone is a weak reason to automate object exchange.",
          "Tools can consume typed objects and follow relationships without a person retyping every entry. This is especially helpful when updates arrive frequently.",
          "The decisive requirement here is limiting access to named people. Selecting an exchange format alone says nothing about who can retrieve the records.",
          "STIX can carry narrative in a report object. A machine-readable container does not relieve the author of explaining assumptions and implications to readers.",
        ],
        explain:
          "Look for repeated exchanges of information that both systems can interpret consistently. STIX supplies a common representation and TAXII provides a way to exchange it. People still decide how the information should affect a business decision.",
      },
      {
        id: 's5m3q7',
        domain: 'Dissemination',
        prompt:
          'The actor rotates C2 domains weekly and recompiles payloads so hashes never repeat, but always stages tools with a renamed certutil. The LONGEST-lived detection investment is:',
        choices: [
          'A domain blocklist updated weekly from the partner feed, pushed automatically to every DNS resolver and proxy',
          'A hash feed with daily updates covering every recompiled payload, enforced by the EDR on all managed endpoints',
          'A Sigma rule on process_creation matching OriginalFileName CertUtil.exe with decode flags under a different image name',
          'Blocking certutil.exe for all users through application control, so the staging technique can never run again',
        ],
        answer: 2,
        explain:
          'Behavioral logic keyed to PE metadata survives infrastructure and hash rotation. Blocklists chase artifacts the actor changes for free; banning certutil outright breaks legitimate admin use.',
      },
      {
        id: 's5m3q8',
        domain: 'Dissemination',
        prompt: 'In a STIX 2.1 indicator, the field that operationalizes indicator aging/TTL is:',
        choices: ['confidence', 'valid_until', 'pattern_type', 'spec_version'],
        answer: 1,
        choiceExplanations: [
          "Confidence expresses how strongly the producer believes the information. Even an assessment made with high confidence can become outdated.",
          "The timestamp marks the end of validity. Software can use it to retire the indicator from current use while retaining its history.",
          "Pattern type identifies the language in which the pattern is written. Knowing how to interpret an expression does not tell you when it expires.",
          "The specification version tells software which edition of STIX to interpret. Two objects using the same edition can have different periods of validity.",
        ],
        explain:
          "Think of a calendar rather than a countdown. In STIX 2.1, valid_until is an optional timestamp later than valid_from. Its absence supplies no upper time bound in the object. Consumers can still set a local review date.",
      },
      {
        id: 's5m3q9',
        domain: 'Dissemination',
        prompt:
          'A Sigma rule selects on OriginalFileName: CertUtil.exe. The adversary renames the binary to wcssvc.exe before use. The rule:',
        choices: [
          'Stops matching: OriginalFileName is read from the image path, which changes when the file is renamed',
          'Still matches: OriginalFileName comes from the PE header, which renaming on disk does not alter',
          'Matches only in sandboxes, since live EDR telemetry records the on-disk name instead of PE metadata',
          'Matches only if a YARA rule also scans the file, because Sigma cannot see the PE header by itself',
        ],
        answer: 1,
        explain:
          'PE-header metadata identifies the real binary regardless of its on-disk name — exactly why the rule keys on it instead of the image path.',
      },
      {
        id: 's5m3q10',
        domain: 'Dissemination',
        prompt: 'The correct division of labor between STIX and TAXII is:',
        choices: [
          'STIX is the transport protocol (collections, polling); TAXII is the content format that defines the objects and their patterns',
          'STIX is the content format (typed objects and relationships); TAXII is the transport protocol (collections, push/pull)',
          'They are competing formats for the same job: STIX is favoured by vendors and TAXII by government sharing programs',
          'TAXII is a sharing-policy layer that replaces TLP, while STIX defines how indicators are stored inside a TIP',
        ],
        answer: 1,
        choiceExplanations: [
          "A collection is a TAXII resource. Definitions of object types and relationship properties belong to STIX, so the roles in this description are reversed.",
          "STIX describes the information. TAXII provides operations such as adding objects to a collection and requesting them from it, subject to permissions.",
          "One organization can use both standards in a single workflow. Choosing one for content leaves the choice of exchange mechanism open.",
          "A transport can restrict access to a collection, but TLP still guides what the recipient may share afterward. STIX also leaves internal database design to the product.",
        ],
        explain:
          "Try two questions. What does the relationship between these objects mean? Consult STIX. How can an authorized client retrieve the objects in a collection? Consult TAXII. The two specifications solve different parts of one exchange.",
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's5m4',
    sectionId: 's5',
    title: 'Casos históricos: de MOONLIGHT MAZE a APT10',
    minutes: 16,
    objectives: [
      'Extraer lecciones CTI de cinco casos canónicos',
      'Trazar la evolución de la atribución pública',
      'Aplicar el Diamond Model a un caso real',
      'Conectar los casos con los conceptos del curso',
    ],
    blocks: [
      {
        t: 'p',
        md: 'Cinco campañas que definieron la disciplina. No memorices fechas exactas: memoriza **qué enseñó cada caso** y qué concepto del curso ilustra.',
      },
      { t: 'h', text: 'MOONLIGHT MAZE (años 90)' },
      {
        t: 'p',
        md: 'Campaña de espionaje sostenida contra redes gubernamentales y de investigación de EE. UU., exfiltrando volúmenes masivos de documentación. Una de las primeras intrusiones estatales investigadas a gran escala. **Lecciones**: el ciberespionaje estatal es *antiguo*; las investigaciones requieren años y cooperación multiagencia; análisis posteriores relacionaron su tooling con actividad muy posterior (Turla) — la **persistencia de los actores** supera la memoria de los defensores.',
      },
      { t: 'h', text: 'APT1 (informe Mandiant, 2013)' },
      {
        t: 'p',
        md: 'Mandiant publicó un informe que documentaba años de espionaje económico y atribuía la actividad, con evidencia técnica masiva (infraestructura, personas, horarios, victimología), a una unidad militar china concreta (Unidad 61398 del PLA). **Lecciones**: primera gran **atribución pública privada** con evidencia publicada; demostró el modelo de *naming and shaming*; fijó el estándar de informe de actor (TTPs + infraestructura + victimología + apéndices de indicadores); años después, EE. UU. presentó una acusación formal contra oficiales del PLA (2014).',
      },
      {
        t: 'table',
        headers: ['Vértice del Diamond', 'En el caso APT1'],
        rows: [
          ['**Adversary**', 'Unidad 61398 del PLA; operadores individuales identificados con personas y alias'],
          ['**Capability**', 'Familias de malware propias y TTPs documentadas a lo largo de años de actividad'],
          ['**Infrastructure**', 'Bloques de red en Shanghai, dominios y C2 reutilizados de forma persistente'],
          ['**Victim**', '~141 organizaciones; sectores alineados con prioridades industriales estatales'],
        ],
      },
      {
        t: 'p',
        md: '¿Por qué APT1 pudo llegar a **sponsor-level** cuando casi nadie llega? Convergencia de los cuatro vértices **sostenida durante años**, más meta-features que apuntaban al mismo sitio: horarios laborales coherentes con Shanghai, configuraciones de teclado/idioma, y una victimología que solo tenía sentido leída desde el **eje socio-político** (¿a quién beneficia?). Ninguna evidencia aislada lo probaba; la *acumulación convergente* sí. Ese es el patrón general de la atribución seria: no hay una pistola humeante, hay un peso de evidencia.',
      },
      { t: 'h', text: 'Sony Pictures / Lazarus (2014)' },
      {
        t: 'p',
        md: 'Ataque **destructivo** (wiper) más filtraciones masivas contra Sony Pictures, atribuido públicamente por el gobierno de EE. UU. a Corea del Norte. **Lecciones**: los estados también ejecutan ataques destructivos y de coerción (no solo espionaje); la atribución gubernamental puede basarse en fuentes que el público no ve (SIGINT) — confianza sin evidencia completa publicada; el sector privado y el gobierno juegan **roles complementarios** en atribución; la motivación puede ser política (represalia por una película), no económica.',
      },
      { t: 'h', text: 'DNC / APT28 y APT29 (2016)' },
      {
        t: 'p',
        md: 'Durante la investigación de la intrusión en el Democratic National Committee se encontraron **dos intrusion sets rusos distintos en la misma red**, con tooling, infraestructura y tradecraft diferentes, operando sin coordinación aparente — reporting público posterior los asoció a servicios distintos (GRU y SVR). Parte de lo robado se **publicó armado** (hack-and-leak vía personas ficticias y sitios de filtraciones) como operación de influencia. En 2018, una acusación formal de EE. UU. nombró a oficiales del GRU, coincidiendo en buena parte con el clustering técnico privado. **Lecciones**: dos actores del mismo estado pueden pisarse la misma víctima → se rastrean como **clusters separados** aunque la victimología coincida (S4M4); la exfiltración no siempre es sigilosa — los datos robados pueden ser munición pública; y el ciclo *vendor report → atribución gubernamental → indictment* valida (o corrige) el análisis privado.',
      },
      { t: 'h', text: 'APT10 / Cloud Hopper (2016–2018)' },
      {
        t: 'p',
        md: 'Campaña de espionaje que comprometió **Managed Service Providers (MSPs)** para saltar desde ellos a docenas de clientes finales en múltiples países. Destapada por investigación conjunta público-privada; siguió acusación formal de EE. UU. (2018) contra operadores vinculados al MSS chino. **Lecciones**: la **cadena de suministro/proveedores como vector** escala el espionaje (un MSP = cientos de víctimas); tu perímetro incluye los accesos de tus proveedores; la cooperación internacional público-privada madura la respuesta.',
      },
      { t: 'h', text: 'Los cinco casos, lado a lado' },
      {
        t: 'table',
        headers: ['Caso', 'Época', 'Atribución alcanzada', 'Evidencia clave', 'Lección central'],
        rows: [
          ['MOONLIGHT MAZE', 'años 90', 'Estatal (años después)', 'Forense multiagencia; lineage de tooling relacionado mucho después', 'La persistencia del actor supera la memoria del defensor'],
          ['APT1', '2013', 'Sponsor-level pública (unidad militar)', 'Infraestructura + horarios + victimología + personas, todo publicado', 'Atribución privada creíble = evidencia publicable acumulada'],
          ['Sony / Lazarus', '2014', 'Sponsor por gobierno', 'SIGINT no publicada + evidencia técnica parcial', 'Atribución gubernamental: peso único, base opaca'],
          ['DNC / APT28+29', '2016', 'Operator → sponsor (indictment 2018)', 'Dos clusters técnicos separados; luego acusación formal coincidente', 'Clusters separados aunque la víctima coincida; hack-and-leak'],
          ['APT10 / Cloud Hopper', '2016–18', 'Sponsor + indictment', 'Investigación conjunta público-privada', 'El acceso vía MSP escala el espionaje a toda su cartera'],
        ],
      },
      {
        t: 'video',
        title: 'Cinco casos históricos y lo que enseñó cada uno',
        youtube: 'R8Wz-jIkG6U',
        poster: 'videos/casos-espejo-poster.png',
        transcript: 'videos/casos-espejo-transcript.txt',
      },
      {
        t: 'check',
        q: {
          q: 'During the 2016 DNC investigation, two separate Russia-linked intrusion sets were found in the same network with different tooling and infrastructure. The correct analytic handling was to:',
          choices: [
            'Merge them into one group, since the same victim and the same presumed sponsor outweigh any differences in their tooling',
            'Track them as separate activity groups based on their distinct technical evidence, regardless of shared victimology',
            'Discard the quieter set as a likely false positive, since two state actors rarely work inside the same network',
            'Attribute both to the louder set and treat the different tooling as the same operator changing its toolkit',
          ],
          answer: 1,
          explain:
            'Clustering follows technical evidence (strong links), not victim overlap or presumed sponsor. The two sets showed no operational coordination.',
        },
      },
      {
        t: 'callout',
        kind: 'exam',
        title: 'Nota de examen',
        md: 'Asocia caso ↔ lección: MOONLIGHT MAZE = espionaje estatal temprano y persistencia de actores; APT1 = atribución pública privada con evidencia (y el Diamond completo); Sony/Lazarus = ataque destructivo estatal + atribución gubernamental; DNC = clusters separados en la misma víctima + hack-and-leak; APT10/Cloud Hopper = supply chain vía MSPs + acusaciones formales.',
      },
      {
        t: 'check',
        q: {
          q: 'Which case demonstrated that compromising service providers scales espionage to their entire customer base?',
          choices: ['MOONLIGHT MAZE', 'APT1 / Mandiant report', 'Sony Pictures / Lazarus', 'APT10 / Cloud Hopper'],
          answer: 3,
          explain:
            'Cloud Hopper targeted MSPs as a hop into dozens of downstream victims — the canonical supplier-access espionage case.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'The APT1 report\'s historical significance lies in:',
          choices: [
            'Being the first public analysis of state ransomware, with a full timeline of the encryption and extortion stages',
            'A private company publicly attributing state espionage to a specific military unit, with extensive evidence',
            'Showing that attribution cannot be proven publicly, since the evidence relied on classified government sources',
            'Introducing the intrusion kill chain model, which it used to map each phase of the unit\'s espionage campaigns',
          ],
          answer: 1,
          explain:
            'APT1 set the template for public, evidence-backed private-sector attribution reporting.',
        },
      },
      {
        t: 'callout',
        kind: 'story',
        title: '🎖️ Campaña',
        md: 'VELVET CICADA reproduce estos patrones: espionaje persistente (MOONLIGHT MAZE), evidencia técnica acumulada (APT1) y ataques que alcanzan también a sus proveedores (Cloud Hopper). En el **Lab 5B: Report Forge** escribirás el informe final del caso.',
      },
    ],
    quiz: [
      {
        id: 's5m4q1',
        domain: 'Dissemination',
        prompt: 'MOONLIGHT MAZE is historically significant because it:',
        choices: [
          'Was the first publicized ransomware campaign against government networks, forcing new disclosure rules',
          'Demonstrated large-scale, sustained state cyber espionage decades ago, with tooling links persisting for years',
          'Introduced STIX as the shared format that agencies used to exchange indicators throughout the long investigation',
          'Was attributed to a hacktivist collective, showing that non-state groups could sustain long intrusions',
        ],
        answer: 1,
        choiceExplanations: [
          "Long-running theft of information and extortion for payment have different objectives. The historical account centers on espionage, with no ransom demand needed to explain it.",
          "The duration and scale are the historical lesson. Treat the proposed links across years as research leads rather than proof of one continuous team or sponsor.",
          "STIX belongs to a later period. A modern analyst could describe old observations using STIX today without implying it was available to the original investigators.",
          "A prolonged operation alone cannot identify its sponsor. The published history does not establish a hacktivist collective as the explanation.",
        ],
        explain:
          "Place Moonlight Maze in the late 1990s. The case documents sustained espionage long before modern sharing standards. Later researchers identified possible technical continuity with more recent activity but explicitly considered a firm link premature. Keep the historical record separate from the later hypothesis.",
      },
      {
        id: 's5m4q2',
        domain: 'Dissemination',
        prompt:
          'What evidence style characterized the APT1 report?',
        choices: [
          'Anonymous claims from government officials, with no technical data released for independent verification',
          'Massive published technical evidence: infrastructure, victimology, operator details and indicators tied to one unit',
          'Classified annexes shared only with cleared partners, while the public version contained judgments alone',
          'A single decisive artifact, a screenshot of an operator session, presented as proof of the unit\'s involvement',
        ],
        answer: 1,
        choiceExplanations: [
          "Anonymous briefings can provide leads. The defining feature here was the volume of material that readers could examine in the published report.",
          "The authors connected observations about victims, systems and operator identities to a proposed organizational explanation. Different parts of that argument can be evaluated separately.",
          "Some investigations do rely on restricted annexes. The public APT1 release itself included extensive evidence beyond the headline attribution.",
          "A screenshot can illustrate one event. The argument about organizational responsibility depended on patterns across many events.",
        ],
        explain:
          "Distinguish a public assessment from the material offered in support of it. Mandiant published its reasoning about Unit 61398 alongside extensive observations. Readers can evaluate the connections the authors drew while retaining their own confidence judgments.",
      },
      {
        id: 's5m4q3',
        domain: 'Dissemination',
        prompt: 'The Sony Pictures attack expanded the threat model by showing that state actors:',
        choices: [
          'Only conduct espionage, so the wiper must have been planted by a criminal group working in parallel',
          'Conduct destructive and coercive operations driven by political motives, not only quiet collection',
          'Never target private companies directly, relying instead on proxies to reach commercial victims',
          'Focus on financial theft, using leaks of stolen data only as cover for the real monetization scheme',
        ],
        answer: 1,
        choiceExplanations: [
          "The assumption that states only collect information forces an extra actor into the explanation. The public assessment itself included deliberate harm.",
          "Disruption and pressure on a private company can serve a political objective. Those effects deserve consideration alongside loss of confidential information.",
          "The affected company was a private business. Its ownership did not prevent the FBI from assessing state responsibility.",
          "A large financial loss to the victim does not establish a financial gain for the responsible party. The stated assessment emphasized intimidation.",
        ],
        explain:
          "Compare the effects on Sony Pictures with the purpose described in the FBI statement. The FBI reported damage to systems and assessed an intent to intimidate and restrict expression. A model limited to quiet information collection would miss those consequences.",
      },
      {
        id: 's5m4q4',
        domain: 'Dissemination',
        prompt:
          'Government attribution statements (as in the Sony case) may rest on sources the public cannot review. For CTI consumers this means:',
        choices: [
          'They are always unreliable, because sources that cannot be reviewed publicly are effectively unverifiable claims',
          'They can carry unique (e.g., SIGINT-derived) weight but must be weighed as evaluated sources with their own purposes',
          'They override all technical evidence, since government sources are by definition more complete than any vendor reporting',
          'They are automatically TLP:RED, so consumers may read them but must never cite them in their own reporting',
        ],
        answer: 1,
        choiceExplanations: [
          "Limited disclosure restricts independent verification. You can still compare the published claims with other accounts and explain the remaining uncertainty.",
          "Evaluate the source, its purpose and the information it could access. Describe any undisclosed basis as unknown instead of assuming a particular intelligence source was used.",
          "A public office can have information others lack and still make a disputed inference. Conflicting evidence should be assessed and reported.",
          "TLP markings describe permitted distribution. Official authorship does not assign TLP:RED to an openly published statement.",
        ],
        explain:
          "Record who made the judgment, what evidence is public and which parts you cannot independently assess. A government may have access to additional sources. That possibility warrants attention, but it does not tell you what those sources said.",
      },
      {
        id: 's5m4q5',
        domain: 'Dissemination',
        prompt: 'The defensive lesson of Cloud Hopper for organizations like Meridian is:',
        choices: [
          'MSPs are inherently malicious, so managed services should be brought back in-house as soon as possible',
          'Provider and supplier access is part of your attack surface: monitor, constrain and contractually govern it',
          'Outsourcing transfers the risk to the provider, whose contract makes it solely responsible for any breach it causes',
          'Only domestic providers are safe, so supplier selection should be decided by the provider\'s home country',
        ],
        answer: 1,
        choiceExplanations: [
          "A provider can itself be a victim. Bringing work in-house changes who operates the service without automatically resolving excessive access or weak oversight.",
          "Agree on responsibilities, limit access to the service actually purchased and review its use. A contract and ongoing oversight address different parts of the dependency.",
          "An agreement may allocate costs or liability. The customer can still lose service or face disruption even when compensation is available.",
          "Jurisdiction can influence legal obligations. A domestic address alone supplies no evidence about the quality of access management or oversight.",
        ],
        explain:
          "The Cloud Hopper case highlights a business dependency. A provider may manage several customers, but each customer still needs to know which services depend on it, what access is necessary and how problems will be reported. Review those responsibilities throughout the contract.",
      },
      {
        id: 's5m4q6',
        domain: 'Dissemination',
        prompt:
          'Across these cases, public attribution evolved from internal investigation toward:',
        choices: [
          'Total secrecy, with governments discouraging vendors from publishing attribution in order to protect their own sources',
          'A public-private ecosystem: vendor evidence reports, government statements and legal indictments reinforcing each other',
          'Abandoning attribution, as vendors concluded it added legal risk without improving anyone\'s defenses',
          'Crowdsourced attribution, where open communities on social media vote on the most likely responsible actor',
        ],
        answer: 1,
        choiceExplanations: [
          "Protecting some sources is compatible with publishing selected findings. Both the APT1 report and the public Sony statement illustrate disclosure.",
          "Different institutions can contribute evidence and interpretations that readers compare. Repetition of the same original claim across publications still counts as a single evidentiary basis.",
          "Publishing an attribution can involve legal risk. The historical reports demonstrate that some investigators nevertheless chose to explain their judgments publicly.",
          "Public debate can uncover contrary evidence. Agreement among many readers carries little weight if they all rely on one unsupported claim.",
        ],
        explain:
          "Compare the products of different institutions. A private investigation can document observations, a government can publish an assessment and a prosecutor can allege conduct by named people. Before counting these as independent support, check whether they rely on the same underlying source.",
      },
      {
        id: 's5m4q7',
        domain: 'Dissemination',
        prompt:
          'The DNC hack-and-leak operation differed from classic espionage in that:',
        choices: [
          'No data was actually stolen; the leaked documents were fabricated by the operators to discredit the targeted campaign',
          'Stolen material was weaponized publicly through leak personas and sites to influence events, not quietly exploited',
          'It used no malware at all, relying only on stolen credentials, which made it invisible to endpoint tooling',
          'It targeted only government agencies, while classic espionage operations had focused on private companies',
        ],
        answer: 1,
        choiceExplanations: [
          "Questions about the authenticity of individual items require their own evidence. The indictment describes theft and release of material, which contradicts a blanket fabrication account.",
          "The distinguishing feature is public dissemination in pursuit of influence. The allegation about purpose should be attributed to the source when summarizing the case.",
          "The question turns on how information was used. A claim about a particular method of collecting it would not explain why it was subsequently made public.",
          "The DNC is a political organization. Both public and private entities can be subjects of espionage, so sector alone cannot distinguish the two purposes.",
        ],
        explain:
          "Identify what happened after information was obtained. The 2018 US indictment alleged a coordinated public release intended to interfere with the election. That alleged use of the material distinguishes the case from collection kept private for analysis.",
      },
      {
        id: 's5m4q8',
        domain: 'Dissemination',
        prompt:
          'What made sponsor-level attribution achievable in the APT1 case when most assessments stop at operator level?',
        choices: [
          'A single decisive log line, captured during one session, that recorded the operator\'s military unit identifier',
          'Years of convergent evidence across all four Diamond vertices, plus meta-features (working hours, language) and victimology',
          'An anonymous tip from a former operator, later corroborated by a government statement naming the same unit',
          'A public confession by the actor, issued after the report appeared, which confirmed the analysts\' conclusions',
        ],
        answer: 1,
        choiceExplanations: [
          "Even an explicit unit name in one record would require interpretation and corroboration. The report made its case across many observations.",
          "Victim selection, timing and other observations were considered together. Shared working hours or language can fit many organizations, so consider alternatives before assigning weight.",
          "An anonymous lead could prompt further research. The public case rested on a documented body of work that readers could examine independently of any such lead.",
          "A later admission could change a future assessment. It could not have been the basis of the earlier published conclusion.",
        ],
        explain:
          "Moving from a group of related events to an organizational sponsor requires an additional argument. Mandiant combined a long record of observations with contextual evidence. The course maps this reasoning onto the Diamond Model retrospectively. The model alone cannot identify a sponsor.",
      },
      {
        id: 's5m4q9',
        domain: 'Dissemination',
        prompt:
          'Criminal indictments of state-linked operators (APT10, GRU officers) provide value to CTI even without arrests because they:',
        choices: [
          'Guarantee that the activity stops, since publicly named operators can no longer travel or work for the state sponsor',
          'Publish specific allegations that analysts can compare with their own assessments and name the people charged',
          'Replace the need for technical analysis, since court findings settle attribution for every related cluster',
          'Declassify all related intelligence, giving vendors full access to the government\'s collection on the actor',
        ],
        answer: 1,
        choiceExplanations: [
          "Public identification can impose costs, but a charge alone provides no guarantee about later activity or travel.",
          "The useful contribution is a specific public account that analysts can test against their own grouping. A grand jury charge does not establish guilt or automatically validate that grouping.",
          "The charges concern particular alleged conduct. They cannot resolve every related assessment, especially where the private grouping covers other events.",
          "Public filings disclose selected claims and supporting details. Their release does not make all underlying government information available.",
        ],
        explain:
          "An indictment is a formal accusation. It does not establish guilt or prove every allegation true. Public allegations can supply names and dates to compare with a private assessment. Check each link independently.",
      },
      {
        id: 's5m4q10',
        domain: 'Dissemination',
        prompt:
          'Your team finds a second, technically distinct intrusion set in a victim you already track. Following the DNC lesson, you should:',
        choices: [
          'Merge both into the existing group to keep reporting simple, since victim overlap is the strongest link usually available',
          'Open a separate cluster, linking it later only if strong evidence such as shared capability or infrastructure emerges',
          'Assume the two sets coordinate and report them as one campaign run by two teams under the same sponsor',
          'Stop tracking the first set and reassign its activity to the new one, since only the most recent cluster matters',
        ],
        answer: 1,
        choiceExplanations: [
          "A prominent organization may interest unrelated parties. Merging because of a common victim would make the shared identity an assumption built into later analysis.",
          "Separate records preserve what was observed in each case. Revisit the relationship if independent, distinctive evidence supports a link and alternative explanations have been considered.",
          "Coordination and common sponsorship are two additional judgments. Neither follows from two groups appearing in one organization.",
          "New evidence may change the earlier interpretation. Preserve the earlier observations so that changes can be explained and checked.",
        ],
        explain:
          "Treat a shared victim as a question about a possible connection. CrowdStrike reported two distinct groups at the DNC with different timelines. Keep separate records while assessing the connection so that one observation is not accidentally credited to both groups.",
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's5m5',
    sectionId: 's5',
    title: 'Feedback, métricas y madurez del equipo',
    minutes: 11,
    objectives: [
      'Medir el valor del equipo CTI sin métricas vanidosas',
      'Operar el bucle de feedback con consumidores',
      'Reconocer estadios de madurez del programa',
    ],
    blocks: [
      {
        t: 'p',
        md: 'Lo que no se mide, se recorta. Pero medir mal es peor: optimizar «IOCs procesados» produce equipos que procesan IOCs — no inteligencia. Las métricas sanas miden **resultados sobre decisiones y detección**, no volumen.',
      },
      {
        t: 'table',
        headers: ['❌ Métrica vanidosa', '✅ Métrica de valor'],
        rows: [
          ['Nº de IOCs ingeridos', 'Detecciones/hunts originados por intel que encontraron actividad real'],
          ['Nº de informes publicados', 'Requirements respondidos y decisiones informadas (con feedback del consumidor)'],
          ['Feeds contratados', 'Cobertura del CMF sobre los PIRs (gaps cerrados)'],
          ['Páginas por informe', 'Tiempo requisito→respuesta; satisfacción del consumidor'],
        ],
      },
      {
        t: 'p',
        md: 'El **feedback** es fase del ciclo, no cortesía: tras cada producto relevante, pregunta — ¿respondió tu pregunta? ¿llegó a tiempo? ¿qué decisión apoyó? ¿qué falta? Y registra los **éxitos atribuibles**: «el hunt del martes nació del informe X y encontró Y» es la frase que financia equipos.',
      },
      {
        t: 'list',
        items: [
          '**Madurez típica**: (1) reactivo — consume feeds, apaga fuegos; (2) en desarrollo — requirements escritos, productos regulares, CMF; (3) maduro — intel integrada en decisiones, métricas de resultado, producción propia que la comunidad consume. La madurez se **demuestra** con decisiones que citan las evaluaciones del equipo como base, comprobables a posteriori; ni los asientos en comités o grupos de compartición ni el volumen o la regularidad de la producción lo prueban por sí solos — estar en la sala sin decisión trazable es participación, y producir sin que ninguna decisión dependa de ello es el estadio 2.',
          'La trampa del estadio 1→2: comprar plataforma antes que proceso. El TIP no sustituye a los requirements.',
        ],
      },
      {
        t: 'video',
        title: 'Métricas, feedback y madurez de un equipo CTI',
        youtube: '4HCiCUA9itY',
        poster: 'videos/feedback-madurez-poster.png',
        transcript: 'videos/feedback-madurez-transcript.txt',
      },
      {
        t: 'check',
        q: {
          q: 'Which metric BEST demonstrates a CTI team\'s value to leadership?',
          choices: [
            '"We ingested 2.4M indicators this quarter from 14 feeds, a 60% increase that kept every TIP collection current"',
            '"Intel-driven hunts and detections found 7 real intrusions before damage; 9 of 11 PIRs answered with consumer sign-off"',
            '"We subscribed to 3 new premium feeds and integrated all of them with the SIEM, the TIP and the EDR this quarter"',
            '"We published 48 reports this quarter, average length grew 40%, and every product shipped within its SLA window"',
          ],
          answer: 1,
          explain:
            'Outcome metrics tied to detection and answered requirements demonstrate value. Volume metrics demonstrate activity.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'A team buys an expensive TIP before defining any requirements or products. The likely outcome is:',
          choices: [
            'Instant maturity: the platform\'s built-in workflows supply all of the missing process',
            'An indicator warehouse with no consumers: tooling cannot substitute for process',
            'Automatic PIRs: the platform derives requirements from the feeds it ingests',
            'Reliable attribution: correlating all feeds in one place resolves the actors',
          ],
          answer: 1,
          explain:
            'Platforms amplify a process; they cannot create one. Requirements → products → then tooling to scale.',
        },
      },
    ],
    quiz: [
      {
        id: 's5m5q1',
        domain: 'Dissemination',
        prompt: 'Why is "number of indicators processed" a poor primary KPI?',
        choices: [
          'Feed licences forbid reporting indicator counts, so the KPI cannot be shared with leadership',
          'It measures activity, not outcomes, and incentivizes volume over analysis and relevance',
          'It is too hard to compute reliably, because TIPs deduplicate indicators in different ways',
          'Auditors reject it because it is not tied to a control framework such as NIST or ISO 27001',
        ],
        choiceExplanations: [
          "Licensing can constrain use but does not explain why a count lacks outcome information.",
          "Volume measures activity. Pair it with a decision or a change in coverage that the work enabled.",
          "An easily automated count can still measure the wrong thing.",
          "An auditor accepting a count would not establish its value to consumers.",
        ],
        answer: 1,
        explain:
          'Teams optimize what is measured. Volume KPIs produce busywork; outcome KPIs produce defended organizations.',
      },
      {
        id: 's5m5q2',
        domain: 'Dissemination',
        prompt: 'Structured consumer feedback after each major product primarily enables:',
        choices: [
          'Building a larger archive of past products, so future analysts can reuse earlier assessments',
          'Refining requirements and products each cycle: the lifecycle\'s feedback phase operating as designed',
          'Rating individual analysts for performance reviews, based on how consumers scored each of their products',
          'Justifying longer, more detailed reports, since consumers nearly always ask for more depth',
        ],
        choiceExplanations: [
          "Archiving more reports does not reveal what readers could act on.",
          "Ask what changed and what arrived too late. Feed the answers into the next requirements cycle.",
          "A staff rating can miss a recurring mismatch between product and audience.",
          "Feedback may call for a shorter alert. Length is a design choice.",
        ],
        answer: 1,
        explain:
          'Did it answer the question, on time, for a decision? That loop is how the program improves.',
      },
      {
        id: 's5m5q3',
        domain: 'Dissemination',
        prompt: 'A mature CTI program is BEST characterized by:',
        choices: [
          'The largest feed and platform budget in its sector, which ensures it never misses any indicator published anywhere',
          'Intelligence integrated into organizational decisions, outcome metrics, and original production others consume',
          'The most analysts per employee, since headcount is the most reliable predictor of intelligence coverage',
          'Zero successful incidents per year, since a mature program should prevent every intrusion it studies',
        ],
        choiceExplanations: [
          "More feeds can multiply duplicate observations.",
          "Look for repeatable links between analysis, decisions and feedback. Trace one product to a documented action.",
          "Staffing is an input. Headcount alone says little about how analysis is used.",
          "No incidents could reflect luck or poor visibility. Review evidence of decisions under uncertainty.",
        ],
        answer: 1,
        explain:
          'Maturity = integration and demonstrated outcomes, not headcount or spend.',
      },
      {
        choiceExplanations: [
          "A complete archive supports audit, but the useful feature is the documented connection between a specific product and an outcome.",
          "The record traces a report to a decision and a result. It supports a contribution claim without pretending the report alone produced the outcome.",
          "TLP specifies sharing boundaries. It does not mandate a downstream performance register.",
          "Documenting discovery does not resolve an incident. Follow-up responsibilities remain even when the source of the finding is known.",
        ],
        id: 's5m5q4',
        domain: 'Dissemination',
        prompt:
          'Documenting "this hunt originated from report X and found intrusion Y" matters because it:',
        choices: [
          'Fills the archive with completed records, which auditors count when assessing program maturity',
          'Creates attributable evidence of intelligence value for feedback, metrics and budget defense',
          'Is required by TLP, which obliges producers to record every downstream use of their products',
          'Lets the hunt replace incident response, since the finding is already documented end to end',
        ],
        answer: 1,
        explain:
          'Attributable wins are the strongest currency an intel team has.',
      },
      {
        choiceExplanations: [
          "Buying a platform first can lock the team into measuring whatever that platform produces. Identify the decisions it should serve before procurement.",
          "Begin with people and questions, design repeatable outputs, then automate demonstrated bottlenecks. This gives tools a clear purpose.",
          "High volume can conceal irrelevant or repeated information. A consumer's decision provides a better test of value.",
          "A supplier also needs clear requirements. Waiting a year to define them makes service quality hard to assess.",
        ],
        id: 's5m5q5',
        domain: 'Dissemination',
        prompt: 'The healthiest sequencing when building a CTI capability is:',
        choices: [
          'Buy a TIP → hire analysts to run it → find consumers for whatever the platform produces',
          'Define consumers and requirements → establish products and process → add tooling to scale',
          'Subscribe to feeds → forward them raw to consumers → measure success by indicator volume',
          'Hire a vendor for everything → review its reports → define requirements after the first year',
        ],
        answer: 1,
        explain:
          'Process first, platforms second. Tools amplify whatever exists — including dysfunction.',
      },
      {
        choiceExplanations: [
          "Writing time is only one part of delivery. A short drafting period can conceal a long queue before analysis begins.",
          "The interval spans receipt of the question to delivery of an answer. Compare it with the decision deadline and assess answer quality separately.",
          "Feed latency concerns one technical input. The consumer may still wait for interpretation after ingestion.",
          "A reader survey can assess presentation. Elapsed time measures responsiveness regardless of formatting.",
        ],
        id: 's5m5q6',
        domain: 'Dissemination',
        prompt:
          'Time from requirement to answered requirement is a useful metric because it measures:',
        choices: [
          'How quickly analysts write and format products once analysis is done',
          'The team\'s responsiveness to consumer needs across the whole lifecycle',
          'The latency between a feed publishing an indicator and the TIP ingesting it',
          'The quality of report formatting as rated by consumers after delivery',
        ],
        answer: 1,
        explain:
          'End-to-end cycle time reflects planning, collection, analysis and dissemination working together.',
      },
    ],
  },
];
