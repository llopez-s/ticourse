import type { Module } from '../lib/types';

export const S4_MODULES: Module[] = [
  // -------------------------------------------------------------------------
  {
    id: 's4m1',
    sectionId: 's4',
    title: 'Sesgos cognitivos del analista',
    minutes: 13,
    objectives: [
      'Reconocer los sesgos que más dañan el análisis CTI',
      'Detectarlos en afirmaciones reales de analistas',
      'Aplicar contramedidas estructuradas',
    ],
    blocks: [
      {
        t: 'p',
        md: 'El instrumento de medida en CTI eres **tú**: tu cerebro percibe, recuerda y conecta — y lo hace con atajos (*heurísticas*) que funcionan en la vida diaria pero traicionan al análisis. Richards Heuer (CIA, *Psychology of Intelligence Analysis*) lo resumió: los sesgos no se eliminan con fuerza de voluntad; se **mitigan con estructura** (S4M3).',
      },
      {
        t: 'table',
        headers: ['Sesgo', 'Qué hace', 'Ejemplo CTI'],
        rows: [
          [
            'Confirmation bias',
            'Buscas/pesas evidencia que confirma tu hipótesis inicial',
            '«Ya dijimos que era APT-X; este nuevo log también lo confirma» (lo lees forzado)',
          ],
          [
            'Anchoring',
            'El primer dato encuadra todo lo demás',
            'El primer informe dijo «Rusia» y toda evidencia posterior se interpreta desde ahí',
          ],
          [
            'Availability',
            'Lo reciente/memorable parece lo más probable',
            '«Hay ransomware en todas las noticias → esto será ransomware»',
          ],
          [
            'Mirror imaging',
            'Asumes que el adversario razona como tú',
            '«Nadie quemaría un 0-day en un objetivo tan pequeño» — tú no lo harías; ellos quizá sí',
          ],
          [
            'Hindsight bias',
            'Tras saber el resultado, «siempre fue obvio»',
            '«Era evidente que entrarían por el VPN» — nadie lo dijo antes',
          ],
          [
            'Base-rate neglect',
            'Ignoras la frecuencia real de fondo',
            'Horario UTC+8 ⇒ «es China» — millones de personas operan en UTC+8',
          ],
        ],
      },
      {
        t: 'callout',
        kind: 'warn',
        title: 'El más letal',
        md: '**Confirmation bias** es el asesino silencioso de los análisis de atribución: una vez el equipo "sabe" quién fue, cada dato nuevo se dobla para encajar. Por eso ACH (S4M3) obliga a intentar **refutar** hipótesis en vez de confirmarlas.',
      },
      {
        t: 'list',
        items: [
          '**Contramedidas**: técnicas estructuradas (ACH, Key Assumptions Check), revisión por pares hostil (red team analítico), registrar juicios *antes* de conocer el desenlace, lenguaje estimativo explícito y diversidad cognitiva en el equipo.',
        ],
      },
      {
        t: 'check',
        q: {
          q: 'An analyst writes: "Activity occurred during UTC+8 business hours, so the operator is certainly Chinese state-sponsored." The PRIMARY reasoning failure is:',
          choices: [
            'Hindsight bias — the attribution only looks obvious once the real operator has been identified',
            'Base-rate neglect plus overconfidence — timezone is weak, non-diagnostic evidence',
            'Anchoring — over-weighting the first timestamp that appeared in the logs',
            'No failure — consistent working hours are diagnostic of the sponsoring state',
          ],
          answer: 1,
          explain:
            'Billions of people and many actors operate in UTC+8, and timestamps are forgeable. Treating weak evidence as conclusive ignores base rates (and invites false flags).',
        },
      },
      {
        t: 'check',
        q: {
          q: '"A sophisticated actor would never reuse infrastructure, so these incidents must be unrelated." This is:',
          choices: [
            'Mirror imaging — assuming the adversary follows your logic of what is "professional"',
            'Availability bias — recalling only the well-publicized cases of highly disciplined actors',
            'Anchoring — fixing on the first incident and judging the others against it',
            'Sound reasoning — mature actors rotate infrastructure, so reuse rules out a link',
          ],
          answer: 0,
          explain:
            'Projecting your own standards onto the adversary is mirror imaging. Real actors make opsec mistakes constantly.',
        },
      },
      {
        t: 'callout',
        kind: 'exam',
        title: 'Nota de examen',
        md: 'Te darán una frase de analista y pedirán **identificar el sesgo**. Claves: «confirma lo que ya pensábamos» → confirmation; «el primer informe decía…» → anchoring; «está en todas las noticias» → availability; «ningún actor racional haría…» → mirror imaging.',
      },
      {
        t: 'video',
        title: 'Sesgos del analista: el instrumento de medida eres tú',
        youtube: '0CKs-L9M-Ts',
        poster: 'videos/sesgos-analista-poster.png',
        transcript: 'videos/sesgos-analista-transcript.txt',
      },
    ],
    quiz: [
      {
        id: 's4m1q1',
        domain: 'Analysis',
        prompt:
          'After an early vendor report names Group X, the team interprets every subsequent artifact as Group X activity despite contradictions. This is primarily:',
        choices: ['Availability bias from vendor coverage', 'Anchoring plus confirmation bias', 'Hindsight bias about the early report', 'Base-rate neglect of other groups'],
        choiceExplanations: [
          "Availability concerns ease of recall. Here a specific initial claim sets the reference point.",
          "The early name anchors judgment and selective interpretation protects it. Look for an observation that would overturn the claim.",
          "Hindsight makes a known outcome seem predictable. The attribution is still open.",
          "Ignoring background rates can distort estimates, but no frequency comparison explains the selective reading.",
        ],
        answer: 1,
        explain:
          'The first label anchored the analysis; subsequent evidence is bent to confirm it. The classic attribution failure pattern.',
      },
      {
        id: 's4m1q2',
        domain: 'Analysis',
        prompt:
          'Why can biases NOT be removed by simply being aware of them?',
        choices: [
          'Because they are useful heuristics, so experienced analysts rightly keep relying on them rather than on structured methods',
          'Because they operate pre-consciously in perception and memory; only structured external process reliably counters them',
          'Because they stem mainly from poor training, and fade only after analysts accumulate enough attribution cases',
          'Because they are driven by emotion, and fade only when analysts stay detached from high-pressure incidents',
        ],
        choiceExplanations: [
          "Useful shortcuts can still mislead. Their usefulness alone does not explain why awareness fails.",
          "Automatic judgments can precede reflection. Write alternatives down and check evidence against each one.",
          "Even a well-informed analyst can favor a familiar explanation.",
          "An honest analyst can make a biased judgment without choosing to do so.",
        ],
        answer: 1,
        explain:
          'Heuer\'s core point: cognition itself is biased. Structure (SATs, peer review, explicit hypotheses) is the countermeasure, not willpower.',
      },
      {
        id: 's4m1q3',
        domain: 'Analysis',
        prompt:
          '"Last quarter three peers were hit by ransomware, so this anomalous SMB traffic is probably ransomware staging" — before checking alternatives. Which bias?',
        choices: ['Availability', 'Mirror imaging', 'Hindsight', 'Sunk cost'],
        choiceExplanations: [
          "Recent memorable cases are easy to retrieve. Compare them with the frequency of other explanations.",
          "Mirror imaging projects your motives onto someone else. The example relies on salient events.",
          "Hindsight needs a known outcome. Here the analyst is still predicting one.",
          "Sunk cost involves preserving an earlier investment. No investment drives the inference.",
        ],
        answer: 0,
        explain:
          'Recent, memorable events inflate perceived probability. The traffic deserves hypothesis testing, not headline-driven conclusion.',
      },
      {
        choiceExplanations: [
          "Base rates concern how often each explanation occurs in comparable cases. The criticism here depends on knowing the ending.",
          "The outcome makes an earlier signal look decisive in retrospect. Reconstruct the information available to the analyst at that moment.",
          "Anchoring gives excessive weight to an initial estimate. The key distortion here comes from later information.",
          "Authority bias would require deferring to a person because of rank or status. The outcome supplies the apparent certainty.",
        ],
        id: 's4m1q4',
        domain: 'Analysis',
        prompt:
          'A post-incident review concludes "the entry vector was obvious; the SOC was negligent," though no pre-incident document flagged it. The review suffers from:',
        choices: ['Base-rate neglect', 'Hindsight bias', 'Anchoring', 'Authority bias'],
        answer: 1,
        explain:
          'Knowing the outcome makes the path look inevitable. Fair reviews evaluate decisions against information available at the time.',
      },
      {
        choiceExplanations: [
          "A single reviewer can hold the same preferred story throughout the analysis. Concentrating ownership does not force a challenge.",
          "Write down multiple plausible explanations and actively seek evidence each would struggle to explain. That makes a preferred conclusion vulnerable to correction.",
          "Broad reading improves coverage, but selectively interpreting each source can still reinforce the first theory.",
          "An outside conclusion may add evidence later. Waiting for it leaves the team's own reasoning untested.",
        ],
        id: 's4m1q5',
        domain: 'Analysis',
        prompt: 'Which practice BEST counters confirmation bias in attribution work?',
        choices: [
          'Assigning the analysis to one senior expert whose experience filters out weak leads',
          'Explicitly competing multiple hypotheses and seeking evidence that would REFUTE the favorite (ACH)',
          'Reading every available report on the suspected group to build a complete supporting case',
          'Waiting for a law-enforcement indictment before forming any attribution hypothesis',
        ],
        answer: 1,
        explain:
          'ACH inverts the instinct: instead of confirming the pet hypothesis, you try to knock each hypothesis down with disconfirming evidence.',
      },
      {
        choiceExplanations: [
          "Recording an initial estimate may actually strengthen its pull. Deliberate reassessment helps break that anchor.",
          "A dated prediction lets reviewers compare the original wording with the outcome. It prevents later memory from turning uncertainty into foreknowledge.",
          "Memorable events can dominate recall even in a written forecast. Check representative data to address that bias.",
          "A written assessment can still project the analyst's motives onto someone else. Examine the other party's incentives to challenge that assumption.",
        ],
        id: 's4m1q6',
        domain: 'Analysis',
        prompt:
          'Registering analytic judgments in writing BEFORE outcomes are known primarily mitigates:',
        choices: [
          'Anchoring',
          'Hindsight bias',
          'Availability bias',
          'Mirror imaging',
        ],
        answer: 1,
        explain:
          'Written, timestamped judgments prevent retrospective "we always knew" and create a calibration record.',
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's4m2',
    sectionId: 's4',
    title: 'Falacias lógicas aplicadas a CTI',
    minutes: 11,
    objectives: [
      'Distinguir falacias (errores de argumentación) de sesgos (errores de cognición)',
      'Identificar las falacias más comunes en informes y debates CTI',
      'Blindar tus propios argumentos analíticos',
    ],
    blocks: [
      {
        t: 'p',
        md: 'Los **sesgos** distorsionan cómo percibes; las **falacias** rompen cómo argumentas. Un informe puede partir de evidencia sólida y arruinarse en la cadena lógica. Estas son las que más aparecen en CTI:',
      },
      {
        t: 'table',
        headers: ['Falacia', 'Estructura', 'Ejemplo CTI'],
        rows: [
          [
            'Appeal to authority',
            '«Lo dice X, luego es verdad»',
            '«VendorCo lo atribuye a APT-Z, caso cerrado» — sin evaluar su evidencia',
          ],
          [
            'Ad hominem',
            'Atacar la fuente en lugar del contenido',
            '«Ese informe viene de un vendor pequeño, ignóralo» — la evidencia era buena',
          ],
          [
            'Post hoc ergo propter hoc',
            'B siguió a A ⇒ A causó B',
            '«Publicamos el informe y el actor desapareció: nuestro informe lo expulsó»',
          ],
          [
            'Hasty generalization',
            'Muestra mínima ⇒ regla general',
            '«Esta muestra usa DGA ⇒ toda la familia usa DGA»',
          ],
          [
            'False dilemma',
            'Solo dos opciones cuando hay más',
            '«O es un estado o es un script kiddie»',
          ],
          [
            'Circular reasoning',
            'La conclusión es una premisa',
            '«Es APT-X porque usa TTPs de APT-X» (TTPs definidos por… este incidente)',
          ],
        ],
      },
      {
        t: 'callout',
        kind: 'warn',
        title: 'El bucle circular del threat intel',
        md: 'La falacia circular tiene una variante industrial: el **eco de feeds**. Vendor A publica una atribución tentativa; B la cita; C cita a B; A ve «consenso» y sube su confianza. Tres fuentes, cero evidencias nuevas. Cuenta **evidencia independiente**, no repeticiones.',
      },
      {
        t: 'p',
        md: 'Matiz importante: evaluar la **fiabilidad de una fuente** es legítimo y necesario (no es ad hominem). La falacia aparece cuando la identidad de la fuente *sustituye* a la evaluación de su evidencia. «Viene de un vendor con historial de exageración, **así que revisemos su evidencia con lupa**» es rigor; «viene de ese vendor, **luego es falso**» es falacia.',
      },
      {
        t: 'check',
        q: {
          q: '"Three vendors say it is Group Y, so it must be Group Y." If all three trace back to one original report, this argument is:',
          choices: [
            'Strong corroboration — three vendors agreeing on a name raises confidence substantially',
            'An appeal to authority resting on circular citation — one source counted three times',
            'A valid statistical inference — agreement across a sample of three reports is significant',
            'Ad hominem — the vendors\' commercial motives are being used to judge the claim',
          ],
          answer: 1,
          explain:
            'Independence is what makes corroboration. Citation chains create false consensus from a single evidence base.',
        },
      },
      {
        t: 'check',
        q: {
          q: '"After we deployed the new EDR, no APT activity was detected for a month — the EDR stopped them." The reasoning gap is:',
          choices: [
            'Post hoc ergo propter hoc — a quiet month proves neither that the EDR caused it nor that activity stopped',
            'False dilemma — it assumes the EDR either stopped the actor or the actor never existed at all',
            'Hasty generalization — it extends one EDR product\'s result to every tool in the same category',
            'No gap — a month without detections right after deployment is direct evidence that it worked',
          ],
          answer: 0,
          explain:
            'Sequence is not causation: the actor may be dormant, undetected, or finished. Classic post hoc.',
        },
      },
      {
        t: 'callout',
        kind: 'exam',
        title: 'Nota de examen',
        md: 'Diferencia **bias** (cognición: confirmation, anchoring, mirror imaging…) de **fallacy** (argumentación: ad hominem, post hoc, circular…). El examen mezcla ambos en la misma pregunta.',
      },
      {
        t: 'video',
        title: 'Falacias lógicas en CTI: el paso que no se sostiene',
        youtube: 'nWKR9OGxHdY',
        poster: 'videos/falacias-cti-poster.png',
        transcript: 'videos/falacias-cti-transcript.txt',
      },
    ],
    quiz: [
      {
        id: 's4m2q1',
        domain: 'Analysis',
        prompt:
          '"This report must be wrong — it was written by a junior analyst." Evaluating ONLY the author rather than the evidence is:',
        choices: ['Post hoc', 'Ad hominem', 'False dilemma', 'Circular reasoning'],
        choiceExplanations: [
          "Post hoc reasoning infers causation from sequence. No sequence is offered.",
          "The objection targets seniority. Test the report by checking evidence and reasoning instead.",
          "A false dilemma excludes other possibilities by presenting too few choices.",
          "Circular reasoning assumes its conclusion. Here the speaker substitutes a personal attribute for evidence.",
        ],
        answer: 1,
        explain:
          'Dismissing content because of its source is ad hominem. Source reliability informs scrutiny, never replaces evaluation.',
      },
      {
        id: 's4m2q2',
        domain: 'Analysis',
        prompt:
          'Defining a group by the TTPs of one incident, then attributing that incident to the group because the TTPs match, is:',
        choices: ['Hasty generalization', 'Appeal to authority', 'Circular reasoning', 'Availability bias'],
        choiceExplanations: [
          "A small sample is a concern, but the decisive flaw is using the defining case as its own proof.",
          "No expert endorsement is offered as proof.",
          "The conclusion is built into the definition. Seek independent evidence outside the original incident.",
          "Ease of recall does not explain why the same evidence appears on both sides of the argument.",
        ],
        answer: 2,
        explain:
          'The conclusion (it is Group X) is smuggled into the premise (these are Group X TTPs). The definition and the attribution must rest on independent evidence.',
      },
      {
        id: 's4m2q3',
        domain: 'Analysis',
        prompt:
          'Concluding an entire malware family communicates over DNS after analyzing a single sample is:',
        choices: ['Hasty generalization', 'Post hoc reasoning', 'False dilemma fallacy', 'Mirror imaging bias'],
        choiceExplanations: [
          "A single observation cannot establish a family-wide rule. Check the range of cases actually sampled.",
          "The claim generalizes across cases without inferring that one event caused another.",
          "There is no forced choice between two explanations.",
          "The analyst is extrapolating a sample rather than projecting personal motives.",
        ],
        answer: 0,
        explain:
          'One sample is a tiny, possibly unrepresentative sample of a family. Variants differ — generalize only with sufficient sampling.',
      },
      {
        choiceExplanations: [
          "The statement hides intermediate positions. Analysts can describe observed activity with confidence while leaving sponsorship unresolved.",
          "Mentioning a state as a possible actor does not invoke its authority as proof. Look for an appeal to an expert's status instead.",
          "No individual's character is attacked. The flaw lies in restricting the available conclusions.",
          "Knowing what happened and identifying a sponsor are different levels of knowledge. Useful findings can survive uncertainty over identity.",
        ],
        id: 's4m2q4',
        domain: 'Analysis',
        prompt:
          '"Either we attribute this publicly to a nation-state, or we admit we know nothing." The flaw is:',
        choices: [
          'False dilemma — intermediate options such as activity-group tracking or bounded confidence exist',
          'Appeal to authority — it defers to whoever owns the public nation-state attribution decision',
          'Ad hominem — it dismisses analysts who cannot name a sponsor as people who know nothing useful at all',
          'Sound reasoning — without a named sponsor state, the technical analysis has no real value',
        ],
        answer: 0,
        explain:
          'Attribution is a spectrum (machine→operator→sponsor, with confidence levels), not a binary.',
      },
      {
        choiceExplanations: [
          "Market share can explain why a report is influential. It says little about the evidence for this particular judgment.",
          "Inspect the underlying observations, their origin and whether another explanation fits. A named source becomes useful when its reasoning can be evaluated.",
          "Two publishers citing the same report still provide one evidentiary chain. Trace each citation before counting corroboration.",
          "Confident prose indicates how a claim is presented. It cannot establish the reliability of its premises.",
        ],
        id: 's4m2q5',
        domain: 'Analysis',
        prompt:
          'What converts "VendorCo attributes this to APT-Z" from fallacy into legitimate evidence?',
        choices: [
          'VendorCo\'s market share and reputation, which make its public statements authoritative on their own',
          'Independently evaluating VendorCo\'s published evidence and methodology, then weighing its visibility and record',
          'Two more vendors repeating the claim, which turns a single attribution into a broad, well-established industry consensus',
          'The confident wording of the press release, since vendors rarely state attribution without proof',
        ],
        answer: 1,
        explain:
          'Authority is not evidence; evaluated evidence is. Sources earn weight through methodology and track record, and even then their data must be examined.',
      },
      {
        choiceExplanations: [
          "Several copies may arrive almost instantly. Speed is compatible with every copy having the same source.",
          "Trace reports back to the original observation. Ten feeds can provide ten deliveries but only one independent basis for a claim.",
          "Need to know limits who may receive information. Authorized recipients may still be seeing duplicate evidence.",
          "Multiple layers can protect a system. The question concerns the independence of information used in reasoning.",
        ],
        id: 's4m2q6',
        domain: 'Analysis',
        prompt:
          'The "feed echo" problem — many feeds repeating one origin — undermines which analytic principle?',
        choices: [
          'Timeliness of the shared indicators',
          'Independence of corroborating sources',
          'Need to know for sensitive reporting',
          'Defense in depth across detection layers',
        ],
        answer: 1,
        explain:
          'Corroboration requires independent evidence chains. Recirculated copies of one report add zero corroborative weight.',
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's4m3',
    sectionId: 's4',
    title: 'Técnicas estructuradas y ACH',
    minutes: 14,
    objectives: [
      'Conocer las SATs principales y cuándo usarlas',
      'Ejecutar Analysis of Competing Hypotheses paso a paso',
      'Entender diagnosticidad y por qué ACH refuta en vez de confirmar',
    ],
    blocks: [
      {
        t: 'p',
        md: 'Las **Structured Analytic Techniques (SATs)** externalizan el razonamiento: lo sacan de tu cabeza (donde mandan los sesgos) y lo ponen en una estructura revisable. Algunas esenciales:',
      },
      {
        t: 'list',
        items: [
          '**Key Assumptions Check** — lista los supuestos implícitos del análisis y pregúntate: ¿y si este es falso?',
          '**Devil\'s Advocacy** — alguien defiende formalmente la posición contraria a la del equipo.',
          '**What-If Analysis** — asume que ocurrió el escenario improbable y razona hacia atrás qué señales verías.',
          '**Brainstorming estructurado** — generar hipótesis ANTES de pesar evidencia, para no casarse con la primera.',
          '**ACH** — la reina: análisis de hipótesis en competencia.',
        ],
      },
      { t: 'h', text: 'Analysis of Competing Hypotheses (ACH)' },
      {
        t: 'p',
        md: 'Creada por Richards Heuer. La idea que lo cambia todo: en lugar de buscar evidencia que **confirme** tu hipótesis favorita, construyes una matriz y tratas de **refutar todas**. Gana la que sobrevive con menos inconsistencias.',
      },
      {
        t: 'list',
        ordered: true,
        items: [
          'Genera **todas las hipótesis** plausibles (con el equipo, no en solitario), incluidas las benignas o incómodas: actividad interna o autorizada (un pentest, un ejercicio de red team, un administrador). La matriz solo ordena las hipótesis que contiene: si falta la explicación correcta, ninguna puntuación cuidadosa la hará aparecer. Por eso omitir una hipótesis plausible es el fallo más grave del ejercicio — peor que un linchpin o una evidencia mal puntuada, que restan confianza a una conclusión elegida entre los candidatos correctos.',
          'Lista la **evidencia** y los argumentos relevantes.',
          'Construye la **matriz**: evalúa cada evidencia contra cada hipótesis — Consistente (C), Inconsistente (I) o Neutral (N).',
          'Analiza la **diagnosticidad**: la evidencia consistente con TODAS las hipótesis no discrimina nada (vale poco).',
          'Refina, elimina hipótesis con inconsistencias letales.',
          'Concluye con la **menos inconsistente** — no la "más confirmada".',
          'Haz análisis de **sensibilidad**: ¿qué pieza de evidencia, si fuera falsa, cambiaría la conclusión? Vigílala.',
          'Reporta la conclusión **y** las alternativas descartadas con su porqué.',
        ],
      },
      {
        t: 'callout',
        kind: 'tip',
        title: 'Diagnosticidad: el concepto estrella',
        md: '«El actor usa phishing» es consistente con espionaje, crimen y hacktivismo a la vez → **diagnosticidad nula**. «No hay monetización tras 6 meses de acceso» es inconsistente con motivación financiera → **alta diagnosticidad**. ACH te entrena a valorar la evidencia por su poder de *discriminar*, no por su dramatismo.',
      },
      { t: 'h', text: 'La matriz, leída' },
      {
        t: 'p',
        md: 'Un extracto de la matriz ACH de VELVET CICADA (la versión completa la trabajarás en el Lab 4B). Tres hipótesis, cuatro piezas de evidencia. Lee la columna de la derecha: **la diagnosticidad de cada fila importa más que el número de C**.',
      },
      {
        t: 'code',
        lang: 'text',
        title: 'Extracto de matriz ACH — VELVET CICADA (ficticio)',
        text: `C = Consistente | I = Inconsistente | N = Neutral
H1 = espionaje estatal-industrial
H2 = ransomware/crimen financiero
H3 = hacktivismo/insider

EVIDENCIA                                    | H1 | H2 | H3 | Diagnosticidad
---------------------------------------------+----+----+----+---------------
E1 Entrada por spearphishing                 | C  | C  | C  | NULA (no discrimina)
E2 6 meses de acceso, cero cifrado/extorsión | C  | I  | N  | ALTA (mata H2)
E3 Exfil selectiva de diseños de propulsión  | C  | I  | I  | ALTA
E4 Cert TLS compartido con campaña de
   espionaje reportada por el ISAC            | C  | I  | I  | ALTA (strong link)
---------------------------------------------+----+----+----+---------------
Inconsistencias:                               0    3    2

Sensibilidad: si E4 fuera un false flag plantado,
H1 seguiría siendo la menos inconsistente por E2+E3.`,
      },
      {
        t: 'p',
        md: 'Cómo se lee. Gana **H1 por ser la menos inconsistente** (0 vs 3 vs 2) — no «la más confirmada»: nadie *prueba* una hipótesis, se eliminan las demás. **E1 no aporta nada**: es C con las tres, diagnosticidad nula — la evidencia más «obvia» a menudo no discrimina. El trabajo pesado lo hacen **E2, E3 y E4**, que son *I* para las alternativas. Y el **análisis de sensibilidad** es la póliza anti-decepción: E4 es el strong link, justo el tipo de evidencia que un actor podría **plantar** (S4M5, PAPER CRANE) — por eso se comprueba qué pasa si cae. Aquí la conclusión aguanta sin E4, así que es robusta. Si dependiera solo de E4, tu confianza tendría que bajar.',
      },
      {
        t: 'check',
        q: {
          q: 'In this matrix, which row has the HIGHEST diagnostic value and which has essentially ZERO — and why can the zero-diagnosticity row not support the conclusion?',
          choices: [
            'E1 is highest; E4 is zero — spearphishing appears under every hypothesis, so it carries the most overall support',
            'E2 (or E3/E4) is highest; E1 is zero — spearphishing fits all three hypotheses, so it discriminates nothing',
            'All rows are equal — each has one mark per hypothesis, so diagnosticity is uniform across the matrix',
            'E1 is highest; E4 is zero — a strong link is what deception would plant, so it can never count at all',
          ],
          answer: 1,
          explain:
            'Rows that are Inconsistent with alternatives (E2/E3/E4) do the discriminating work. E1 is Consistent with every hypothesis → zero diagnosticity → it cannot favor any hypothesis.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'If E4 (the shared TLS cert) turns out to be a planted false flag, what happens to the conclusion?',
          choices: [
            'It collapses: H1 was entirely dependent on E4, the only strong link tying it to espionage',
            'It holds: H1 is still least-inconsistent on E2+E3, which is exactly what the sensitivity line checks',
            'H2 now wins: removing one Inconsistent mark for H2 makes the ransomware hypothesis the leader',
            'The matrix must be discarded: one planted item means every other row may be deceptive too',
          ],
          answer: 1,
          explain:
            'Sensitivity analysis asks which single item, if false, flips the answer. Here E2+E3 still eliminate H2/H3, so the conclusion is robust to losing E4 — a deception-resistant result.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'In ACH, the winning hypothesis is the one:',
          choices: [
            'With the most consistent evidence after weighting each row by source reliability',
            'With the FEWEST inconsistencies after attempting to refute all hypotheses',
            'Favored by team consensus after a structured group discussion of every item',
            'That best matches the latest vendor report and its published indicator set',
          ],
          answer: 1,
          explain:
            'ACH is refutation-driven: consistent evidence piles up easily (confirmation bias); inconsistencies are what eliminate hypotheses.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'Evidence that is consistent with every hypothesis in the matrix:',
          choices: [
            'Confirms every hypothesis, so it should raise confidence in the leading one',
            'Has low diagnostic value — it cannot discriminate between them',
            'Should be weighted double — it is corroborated under every column',
            'Removes the need for more collection on those same hypotheses',
          ],
          answer: 1,
          explain:
            'Diagnosticity = power to discriminate. Universal evidence (e.g., "uses phishing") moves nothing.',
        },
      },
      {
        t: 'video',
        title: 'ACH: gana la hipótesis que no puedes tumbar',
        youtube: 'Q2-pG0ALFKI',
        poster: 'videos/ach-matriz-poster.png',
        transcript: 'videos/ach-matriz-transcript.txt',
      },
      {
        t: 'callout',
        kind: 'story',
        title: '🎖️ Campaña',
        md: 'En el **Lab 4B: ACH Matrix** enfrentarás tres hipótesis sobre VELVET CICADA (espionaje estatal, crimen financiero, hacktivismo/insider) contra ocho piezas de evidencia. PAPER CRANE ha sembrado señuelos: solo la disciplina ACH los atraviesa.',
      },
    ],
    quiz: [
      {
        id: 's4m3q1',
        domain: 'Analysis',
        prompt: 'The FIRST step of ACH is:',
        choices: [
          'Rating all evidence against your preferred hypothesis first',
          'Generating the full set of plausible competing hypotheses',
          'Drafting the key judgment for the consumer first',
          'Collecting more data before considering any explanation',
        ],
        choiceExplanations: [
          "Scoring requires columns representing competing explanations first.",
          "List plausible alternatives before evaluating them. A missing hypothesis cannot survive even a perfect scoring exercise.",
          "Writing the conclusion first risks turning the matrix into a defense of it.",
          "New collection is more useful after identifying evidence that separates alternatives.",
        ],
        answer: 1,
        explain:
          'Hypothesis generation comes first — ideally as a group — so evidence is later judged against ALL candidates, not one favorite.',
      },
      {
        id: 's4m3q2',
        domain: 'Analysis',
        prompt: 'Why does ACH focus on INCONSISTENT evidence?',
        choices: [
          'Inconsistencies are easier to find in logs, so focusing on them speeds up the whole analysis',
          'Confirming evidence fits many hypotheses at once, while inconsistencies actively eliminate hypotheses',
          'Consistent evidence is usually planted by the adversary, so it must be set aside as deceptive',
          'Counting only inconsistencies shrinks the matrix, which keeps the analysis manageable for large analytic teams',
        ],
        choiceExplanations: [
          "Conflicts can be difficult to spot. Ease of use is not the reason to seek them.",
          "Many explanations predict the same observation. Ask which one would be surprising if the observation were true.",
          "Consistent evidence can be reliable yet have little power to distinguish possibilities.",
          "A mechanical tally ignores reliability and diagnostic value. Examine the strongest contradictions individually.",
        ],
        answer: 1,
        explain:
          'Heuer: you cannot prove a hypothesis by piling up consistent facts (they often fit rivals too); you can disprove with solid inconsistencies.',
      },
      {
        id: 's4m3q3',
        domain: 'Analysis',
        prompt:
          'A "Key Assumptions Check" on the assessment "the actor cannot reach the OT network" would ask:',
        choices: [
          'Which evidence most strongly confirms that the actor lacks OT access, so it can be cited first?',
          'Which unstated premises, such as "IT/OT segmentation works as documented", underpin it, and what if each is wrong?',
          'How confident the senior analyst is, and whether that confidence should set the estimative language?',
          'Which competing hypotheses explain the evidence, and which one shows the fewest inconsistencies?',
        ],
        choiceExplanations: [
          "Supporting evidence tests the claim directly and can leave hidden premises untouched.",
          "Expose what must be true for the judgment to hold. Then ask what would happen if one premise failed.",
          "Seniority and confidence reveal little about an unstated dependency.",
          "Comparing competing explanations is useful in ACH. An assumptions check starts inside the existing explanation.",
        ],
        answer: 1,
        explain:
          'KAC surfaces the invisible load-bearing assumptions and stress-tests the analysis against their failure.',
      },
      {
        choiceExplanations: [
          "A tally of support is a snapshot of the original matrix. Sensitivity requires changing an input and comparing outcomes.",
          "Remove or reassess a disputed observation and recompute the ranking. A reversal reveals evidence that carries disproportionate weight.",
          "Source cost guides collection planning. An inexpensive observation can still determine which explanation survives.",
          "Disagreement identifies a rating to examine. Only recalculating the result shows whether that difference matters.",
        ],
        id: 's4m3q4',
        domain: 'Analysis',
        prompt:
          'Sensitivity analysis at the end of ACH identifies:',
        choices: [
          'Which hypotheses have the most consistent evidence, so they can be ranked by overall support',
          'Which pieces of evidence, if wrong or deceptive, would flip the conclusion and so need extra scrutiny',
          'Which collection sources are cheapest to task, so the next round of gathering is efficient',
          "Which analyst's ratings differ most, so the team can reconcile them before the final matrix",
        ],
        answer: 1,
        explain:
          'Conclusions resting on one or two linchpin items are fragile; sensitivity analysis flags those items explicitly.',
      },
      {
        id: 's4m3q5',
        objectiveIds: ['GCTI-1'],
        reviewTarget: { block: 2, label: 'Hipótesis en competencia', videoId: 'ach-matriz' },
        domain: 'Analysis',
        prompt:
          'Which evidence item has the HIGHEST diagnosticity between "state espionage" and "ransomware affiliate" hypotheses?',
        choices: [
          'The actor sent tailored phishing emails to engineers to gain initial access',
          'The actor used PowerShell and living-off-the-land tools for lateral movement inside the network',
          'Six months of access with data staging and zero encryption or extortion attempts',
          'Activity clustered on weekdays during working hours in a single time zone',
        ],
        answer: 2,
        choiceExplanations: [
          'A tailored approach to engineers fits interest in their work. It also fits an attempt to reach valuable business systems for financial gain.',
          'The same capabilities could serve either goal. Even a detailed account of how someone moved through a system may reveal little about their ultimate purpose.',
          'Six months without a demand or visible disruption weighs against prompt monetization if reporting was reliable. Delayed demands or an abandoned effort remain possible.',
          'Regular hours may suggest an organized work schedule. Paid operators under either hypothesis could keep the same hours, so the schedule separates them poorly.',
        ],
        explain:
          'Ask which observation would be substantially less expected under one explanation. Negative evidence matters only when the team had a reasonable chance to observe the missing event. Neither hypothesis is proved by this record.',
      },
      {
        choiceExplanations: [
          "A bare winner hides uncertainty and gives readers no clue about what would reverse the judgment.",
          "Explain which alternative has the fewest serious contradictions, what evidence separates it from rivals and where uncertainty remains.",
          "The matrix preserves the audit trail. A decision maker still needs an interpretation of its implications.",
          "Indicators can support operational follow-up. A list alone omits competing explanations and the reasoning behind the assessment.",
        ],
        id: 's4m3q6',
        domain: 'Analysis',
        prompt: 'A completed ACH should be reported as:',
        choices: [
          'Only the winning hypothesis, stated as fact so consumers are not confused by rejected options',
          'The least-inconsistent hypothesis with confidence level, PLUS the rejected alternatives and why they fell',
          'The full raw matrix with no conclusion, leaving consumers to weigh each row and hypothesis',
          'A list of IOCs tied to the winning hypothesis, ready for the detection and blocking teams',
        ],
        answer: 1,
        explain:
          'Transparent reasoning — including what was considered and rejected — lets consumers weigh the judgment and future analysts revisit it.',
      },
      {
        choiceExplanations: [
          "Judgment enters the coding, but even perfect agreement about a fact cannot make it exclusive to one explanation.",
          "A prediction shared by several hypotheses cannot distinguish them. Ask under which alternative this observation would be surprising.",
          "There is no universal minimum number of observations. One highly discriminating fact may matter more than many shared facts.",
          "Consistency is recorded and useful for comparison. The trap is equating compatibility with proof.",
        ],
        id: 's4m3q7',
        domain: 'Analysis',
        prompt:
          'Evidence "consistent with espionage" (H1) does NOT prove espionage because:',
        choices: [
          'Consistency marks are subjective, so ACH discards them and scores only the lead analyst\'s confidence',
          'The same fact can be consistent with several hypotheses; only inconsistency eliminates rivals',
          'Espionage hypotheses need an official government indictment before any evidence can count',
          'ACH ignores consistent evidence entirely and never records it anywhere in the matrix',
        ],
        answer: 1,
        explain:
          'ACH is refutation-driven. Many hypotheses can be consistent with the same fact; the discriminating power lives in inconsistencies that kill rivals, not in piling up confirmations.',
      },
      {
        choiceExplanations: [
          "Three contradictions count against H2. Treating them as positive votes reverses the meaning of the column.",
          "H1 has zero recorded contradictions compared with three and two. Prefer it provisionally, then check evidence quality and missing alternatives.",
          "An intermediate count is not a compromise solution. H3 still has two conflicts that H1 avoids.",
          "The counts permit a preliminary ranking. They cannot establish certainty or show how reliable each observation is.",
        ],
        id: 's4m3q8',
        domain: 'Analysis',
        prompt:
          'Given columns of inconsistency counts H1=0, H2=3, H3=2, ACH concludes:',
        choices: [
          'H2, because it has the most entries',
          'H1, the least-inconsistent hypothesis',
          'H3, as a compromise',
          'No conclusion is possible from counts',
        ],
        answer: 1,
        explain:
          'The surviving hypothesis is the one with the fewest inconsistencies after trying to refute all — here H1 with zero. It is "least wrong," not "most confirmed."',
      },
      {
        choiceExplanations: [
          "A what-if exercise explores consequences of an assumed event. Here the immediate need is to expose the belief already shaping interpretation.",
          "Write the sponsorship assumption explicitly, identify its basis and ask what would invalidate it. This targets the hidden premise directly.",
          "Generating alternatives can widen discussion. Unless the team examines its premise, every suggestion may still be interpreted through it.",
          "Adopting another actor's perspective may help later. First establish whether the assumed identity has any evidentiary basis.",
        ],
        id: 's4m3q9',
        domain: 'Analysis',
        prompt:
          'The team keeps unconsciously assuming the intruder is state-sponsored, skewing every reading. Which SAT most directly targets this?',
        choices: [
          'What-If Analysis',
          'Key Assumptions Check',
          'Structured Brainstorming',
          'Red Team Analysis',
        ],
        answer: 1,
        explain:
          'A Key Assumptions Check lists the implicit premises (e.g., "this is state-sponsored") and asks what follows if each is false — the precise remedy for an unexamined baseline.',
      },
      {
        choiceExplanations: [
          "Five compatible facts may also fit every rival. Counting them as votes can conceal a decisive contradiction.",
          "Verify the conflicting observation and the prediction it violates. If both are sound and irreconcilable, shared supporting facts cannot rescue the hypothesis.",
          "Subtracting marks assumes equal diagnostic value. A necessary condition carries a different weight from a merely compatible clue.",
          "Revising an entry requires a reason such as new evidence. Changing ratings to protect a preferred story introduces confirmation bias.",
        ],
        id: 's4m3q10',
        domain: 'Analysis',
        prompt:
          'A hypothesis has five Consistent marks and one lethal Inconsistency. ACH says:',
        choices: [
          'It wins five-to-one, since consistent marks outnumber the single contradiction in the matrix',
          'A single solid inconsistency can eliminate it, however many consistencies it has',
          'The marks cancel out, leaving it tied with any hypothesis that has no entries',
          'It must be re-scored until the inconsistent item reads as consistent with it',
        ],
        answer: 1,
        explain:
          'One well-established inconsistency refutes a hypothesis regardless of how many consistent items it has; consistencies do not "outvote" a genuine contradiction.',
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's4m4',
    sectionId: 's4',
    title: 'Clustering, activity groups y el zoo de nombres',
    minutes: 12,
    objectives: [
      'Construir activity groups con criterios analíticos defendibles',
      'Navegar la proliferación de nombres entre vendors',
      'Evitar fusiones y confusiones (grupo ≠ malware ≠ campaña)',
    ],
    blocks: [
      {
        t: 'p',
        md: 'Agrupar intrusiones (S2M4) a escala produce **intrusion sets / activity groups**: conjuntos de actividad que se comportan como una unidad analítica. Hacerlo bien exige **criterios explícitos**: ¿agrupamos por capability? ¿por infraestructura? ¿por victimología? Cambiar de criterio a mitad de camino fabrica monstruos: grupos que mezclan actores distintos.',
      },
      {
        t: 'callout',
        kind: 'warn',
        title: 'El zoo de nombres',
        md: 'Cada vendor nombra **su propia visibilidad**: el «APT28» de uno y el «Fancy Bear» de otro se solapan mucho — pero **no son por definición lo mismo**, porque cada uno agrupó con datos y criterios distintos. Las tablas «Rosetta» de equivalencias son aproximaciones útiles y peligrosas: fusionar clusters ajenos sin ver su evidencia importa los errores de todos.',
      },
      {
        t: 'table',
        headers: ['Concepto', 'Qué es', 'Error común'],
        rows: [
          [
            'Activity group / intrusion set',
            'Cluster analítico de intrusiones enlazadas por criterios definidos',
            'Tratarlo como una "organización" con empleados',
          ],
          [
            'Campaign',
            'Subconjunto de actividad con objetivo y marco temporal acotados',
            'Confundir una campaña con todo el grupo',
          ],
          [
            'Malware family',
            'Código; puede venderse, compartirse o robarse',
            '«Usa PlugX ⇒ es el grupo X» — el malware compartido no define grupos',
          ],
          [
            'Threat actor (persona/org)',
            'Entidad del mundo real detrás (operadores, sponsor)',
            'Saltar del cluster técnico a personas sin evidencia adicional',
          ],
        ],
      },
      {
        t: 'p',
        md: 'Disciplina de mantenimiento: los clusters **evolucionan**. Documenta los criterios de inclusión, registra qué evidencia metió cada intrusión, y revisa cuando llegue evidencia contradictoria. Divide (split) cuando un cluster mezcla; fusiona (merge) solo con enlaces fuertes en *múltiples* vértices del diamante.',
      },
      { t: 'h', text: 'Dos clusters sobre la mesa' },
      {
        t: 'p',
        md: 'La decisión merge/split, en concreto. Dos dossiers de cluster que aterrizan en tu mesa; cada feature etiquetada por su fuerza como enlace. La pregunta: ¿son el mismo actor?',
      },
      {
        t: 'code',
        lang: 'text',
        title: 'Dossiers de cluster A vs B — decisión de fusión (ficticio)',
        text: `                        CLUSTER-A            CLUSTER-B
                        (Meridian)           (Orbital-2)
------------------------+--------------------+--------------------
Loader / weaponizer     GLASS VIPER          Async RAT commodity   [B: WEAK]
PDB path                D:\\proj\\cicada\\...   (ninguno)             [A: STRONG]
C2                      update-svc-cdn.com   varios dinámicos DNS  [neutral]
Cert TLS                autofirmado reusado  (no observado)        [A: STRONG]
Registrar de dominios   NameFlow LLC         GoDaddy               [distinto]
Victimología            propulsión aeroesp.  RRHH aeroespacial     [WEAK: solo sector]
IP solapada             198.51.100.84 (shared hosting, 300+ dominios) [WEAK]
Actividad               nov-2025 → mar-2026  abr-2026 → hoy        [neutral]
------------------------+--------------------+--------------------
¿Enlaces fuertes compartidos en varios vértices? → NO
Único solape: una IP de shared hosting + mismo sector.
VEREDICTO: mantener SEPARADOS, documentar criterios. Revisar si aparece
un weaponizer o cert compartido.`,
      },
      {
        t: 'p',
        md: 'El veredicto se sostiene sobre qué enlaces **comparten**, no sobre cuántos features tienen. El único solape es una **IP de shared hosting** (300+ dominios de terceros — enlace débil, como enseñó S3M3) y el **mismo sector** (débil: media industria aeroespacial comparte sector, e incluso una misma víctima puede alojar a dos actores sin relación: en la red del DNC, en 2016, se encontraron a la vez dos intrusion sets distintos, cada uno con sus herramientas y su infraestructura — el caso completo está en S5M4). Los enlaces que *de verdad* pesan — el weaponizer propio, el PDB path, el cert autofirmado reutilizado — **no aparecen en B**. Fusionar aquí importaría en tu cluster limpio un RAT commodity y una victimología distinta: fabricarías un monstruo. Regla: **merge solo con enlaces fuertes en múltiples vértices**; ante la duda, mantener separados y documentar el criterio, que es reversible. Y el nombre de cada cluster es una **etiqueta analítica, no una organización**.',
      },
      {
        t: 'check',
        q: {
          q: 'The only overlap between A and B is one shared-hosting IP (300+ tenant domains). Does that justify a merge?',
          choices: [
            'Yes — a shared IP is a strong infrastructure link, because the same server hosted both clusters',
            'No — shared-hosting IPs connect hundreds of unrelated tenants; it is a weak link, not multi-vertex evidence',
            'Yes — any overlap on the infrastructure vertex is enough to merge clusters under the Diamond Model',
            'Only if both clusters also use IPs geolocated in the same country, which would confirm one operator',
          ],
          answer: 1,
          explain:
            'Shared hosting is high-noise (per S3M3): many tenants, no actor control implied. A merge needs rare, actor-controlled links across multiple Diamond vertices.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'A and B both hit aerospace suppliers but use different tradecraft, tooling, and registrars. The right call is:',
          choices: [
            'Merge — consistent victimology over time is the strongest Diamond vertex for linking two clusters',
            'Track separately — a shared sector is a weak link, and distinct tradecraft argues against a common actor',
            'Merge provisionally — the shared sector justifies one cluster until the tooling differences are explained',
            'Delete cluster B — overlapping victims mean its activity is already covered by cluster A',
          ],
          answer: 1,
          explain:
            'Two distinct actors can target the same sector — or even the same victim (DNC). Sector overlap alone is weak; different tradecraft across vertices supports keeping them apart.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'Two vendors publish "Group A" and "Group B" with 70% overlapping indicators. The analytically sound position is:',
          choices: [
            'Treat them as the same group and merge them, because 70% indicator overlap crosses any sensible threshold',
            'Track them as related-but-distinct clusters until your own evidence justifies a merge under explicit criteria',
            'Discard both names and their indicators, since vendor clusters that disagree cannot be relied upon at all',
            'Adopt the name of the vendor with greater visibility, since its larger telemetry makes its cluster definitively correct',
          ],
          answer: 1,
          explain:
            'Different visibility + different clustering criteria = different clusters. Partial overlap is expected; merging requires your own analytic justification.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'Multiple unrelated intrusions all drop the same commodity RAT sold in forums. Clustering them as one actor based on the RAT alone fails because:',
          choices: [
            'RATs rotate hashes per build, so the samples can never be proven identical',
            'Shared/sold capability is a weak link — many actors buy the same tool',
            'Forum-sourced intelligence is TLP:RED and cannot be used for clustering',
            'Commodity RATs leave no host artifacts, so the intrusions cannot be compared',
          ],
          answer: 1,
          explain:
            'Commodity malware appears across unrelated actors. Strong clustering needs rare, actor-controlled features across multiple Diamond vertices.',
        },
      },
      {
        t: 'callout',
        kind: 'exam',
        title: 'Nota de examen',
        md: 'Frases clave: los nombres de grupo son **etiquetas de cluster, no organizaciones**; el malware compartido **no** define grupos; merge/split exige criterios explícitos y enlaces fuertes.',
      },
    ],
    quiz: [
      {
        id: 's4m4q1',
        domain: 'Analysis',
        prompt: 'A vendor\'s named group (e.g., "GLASS VIPER") fundamentally represents:',
        choices: [
          'A legally identified organization, named once the vendor confirms its members and its state sponsor',
          'That vendor\'s analytic cluster of related activity, built from its own visibility and criteria',
          'A malware family, named after the distinctive toolset the vendor first reverse engineered',
          'A government attribution, published by the vendor on behalf of national intelligence agencies',
        ],
        answer: 1,
        choiceExplanations: [
          'A court may establish who was involved much later. Analysts can group related reports while the names of the people involved remain unknown.',
          'Imagine two research teams with access to different customers. Each may group a slightly different set of incidents under a name. Read the criteria and the dates before equating their labels.',
          'A family name classifies software. A group label links observations of activity, which may involve several families over time.',
          'A public agency may use a vendor label when discussing a case. Quoting that label does not give the original vendor report the authority of an official statement.',
        ],
        explain:
          'A label is shorthand for observations grouped under particular criteria. Check whose criteria were used before comparing labels across reports.',
      },
      {
        id: 's4m4q2',
        domain: 'Analysis',
        prompt: 'Why is "uses the same malware" weak evidence for clustering?',
        choices: [
          'Malware analysis is unreliable — sandboxes routinely misclassify families across vendors',
          'Malware is sold, shared, leaked and stolen — multiple unrelated actors operate identical families',
          'Malware changes its hash with every build, so two samples can never be shown to match',
          'It is not weak — a shared family is the strongest single link available for clustering two intrusions',
        ],
        answer: 1,
        choiceExplanations: [
          'Even a perfectly accurate identification leaves a second question open. How many different groups could have used the same software?',
          'Think of two authors using the same word processor. The match tells you what they used. When access to it is widespread, the match does little to show that they worked together.',
          'It is possible to identify two identical files. Even an exact file match says nothing by itself about whether only one group had access to that file.',
          'A match would carry more weight if there were independent reasons to believe use was exclusive. A family name alone provides no such restriction.',
        ],
        explain:
          'A family match tells you about a shared capability. Its value for identifying a group depends on who else could reasonably have used it.',
      },
      {
        id: 's4m4q3',
        domain: 'Analysis',
        prompt: 'A CAMPAIGN differs from an ACTIVITY GROUP in that a campaign is:',
        choices: [
          'A larger, permanent structure that contains several activity groups sharing one sponsor',
          'A time-bounded, objective-bounded subset of activity, while the group is the enduring cluster',
          'A term reserved for nation-state operations, while criminal activity is tracked as an activity group',
          'A synonym used by different vendors for the same enduring cluster of observed activity',
        ],
        answer: 1,
        choiceExplanations: [
          'A single group can pursue several distinct projects. To recognize a campaign, look for a common purpose and a period of activity rather than a higher place in an organization chart.',
          'Suppose one cluster appears in a spring effort and a separate winter effort with a different aim. You can describe two campaigns while retaining one group record.',
          'A shared objective over a defined period can also organize reporting on criminal activity. The status of a sponsor is a different question.',
          'Different vendors may choose different names, but substituting the terms would lose the distinction between the particular effort and the continuing pattern.',
        ],
        explain:
          'Use the period and purpose to identify a campaign. A group can persist across efforts with different goals, and a campaign can be described before its participants are known.',
      },
      {
        id: 's4m4q4',
        domain: 'Analysis',
        prompt:
          'New evidence shows half of a tracked cluster uses different infrastructure patterns, victimology, and hours. Best practice is to:',
        choices: [
          'Ignore it to keep reporting consistent with what customers have already received',
          'Consider SPLITTING the cluster and document the revised criteria and evidence',
          'Merge the cluster with another vendor\'s group that shares the new infrastructure',
          'Rename the group so the new activity is reported under a fresh analytic label',
        ],
        answer: 1,
        choiceExplanations: [
          'Readers do need continuity. Preserve it with a dated explanation of what changed so that they can interpret both the earlier reports and the new assessment.',
          'Several differences appear together in the same subset. Compare the original grouping with a proposed split and record which observations would belong on each side.',
          'An external overlap raises a separate question about that other group. It leaves the internal division unexplained and may apply to only part of the evidence.',
          'Changing a name gives readers no rule for deciding which older cases still belong together. Define the boundary before choosing a label.',
        ],
        explain:
          'When several differences consistently divide the same cases, reassess whether one cluster still explains them. Preserve the earlier grouping so others can evaluate the change.',
      },
      {
        id: 's4m4q5',
        domain: 'Analysis',
        prompt:
          'The safest use of public "Rosetta stone" name-mapping tables is:',
        choices: [
          'Authoritative merging of all listed groups, since the table reflects a broad industry consensus',
          'A navigation aid for reading reports, while maintaining your own clusters on your own evidence',
          'A replacement for internal tracking, so analysts can adopt the most widely used names',
          'Legal attribution evidence, since each row links a vendor name to a known sponsor',
        ],
        answer: 1,
        choiceExplanations: [
          'Several tables can repeat the same original assessment. Agreement among their rows may reflect one source being copied many times.',
          'Use the table like a cross-reference in a library. Follow it to the original reports and check what each author actually included.',
          'Your own incident history may contain cases outside the scope of any public report. Adopting a popular label wholesale risks losing those distinctions.',
          'A name mapping links descriptions used by analysts. Establishing responsibility for particular acts requires evidence about those acts and the parties involved.',
        ],
        explain:
          'Read a mapping as a pointer to reports worth comparing. A shared alias can refer to overlapping sets of cases with different boundaries.',
      },
      {
        id: 's4m4q6',
        objectiveIds: ['GCTI-2'],
        reviewTarget: { block: 4, label: 'Criterios de agrupación' },
        domain: 'Analysis',
        prompt:
          'Which combination BEST justifies merging two internally tracked clusters?',
        choices: [
          'Both use phishing and Cobalt Strike, and both have targeted the same industry sector for years',
          'Strong links on several vertices: a unique shared weaponizer, the same registration pattern, stable victimology',
          'A widely shared researcher post stating the two clusters are the same actor, listing a few indicators',
          'Similar group names in vendor reports, plus overlapping shared-hosting IPs used in both campaigns',
        ],
        answer: 1,
        choiceExplanations: [
          'A long history of similar activity looks persuasive. Repeating a pattern common to many teams in one sector adds little evidence of a shared origin.',
          'Several distinct features converge. Check that they come from independent observations and that one common supplier cannot account for the entire pattern.',
          'A popular assessment deserves a reading. Ten reposts of one analysis still provide a single source, and the original inclusion criteria need review.',
          'Names can reflect one vendor borrowing another label. Shared hosting adds tenants to the same address without establishing a relationship between them.',
        ],
        explain:
          'Compare two explanations for the overlap. Could unrelated groups using the same services produce these similarities? Favor distinct lines of support and record what would cause the team to split the cluster again.',
      },
      {
        id: 's4m4q7',
        objectiveIds: ['GCTI-2'],
        reviewTarget: { block: 4, label: 'Revisar una agrupación' },
        domain: 'Analysis',
        prompt:
          'Which single NEW piece of evidence would most justify merging Cluster-A and Cluster-B?',
        choices: [
          'A second shared-hosting IP overlap between A and B on a large hosting provider',
          'The same custom weaponizer, or the reused self-signed TLS cert, appearing in B',
          'Both clusters targeting aerospace suppliers again in the same quarter',
          'B registering one domain at NameFlow LLC, the registrar that A favors',
        ],
        answer: 1,
        choiceExplanations: [
          'A second overlap is less impressive when the same large service explains both. These observations may be dependent.',
          'A rare match previously restricted to one cluster would justify reassessment. Establish that it is genuinely distinctive and seek independent support before merging.',
          'The sector already overlaps. Adding a common quarter narrows the dates, but many unrelated teams could still be active in that industry at once.',
          'A single transaction with the same registrar provides little context. Its value depends partly on how common the registrar is among unrelated customers.',
        ],
        explain:
          'The question asks which new observation most changes the assessment. Distinguish a reason to reopen a decision from enough evidence to reverse it. The original cases shared only weak similarities.',
      },
      {
        id: 's4m4q8',
        objectiveIds: ['GCTI-2'],
        reviewTarget: { block: 4, label: 'Pesar los indicios' },
        domain: 'Analysis',
        prompt:
          'All of the following are valid reasons to keep A and B separate EXCEPT:',
        choices: [
          'Different weaponizers (bespoke loader vs commodity RAT)',
          'Different registrars and infrastructure patterns',
          'They share a reused self-signed TLS certificate across servers',
          'Overlap limited to one shared-hosting IP and the same target sector',
        ],
        answer: 2,
        choiceExplanations: [
          'Distinctive differences support keeping separate records while the team investigates. One group could change tools, so this is a provisional judgment.',
          'Divergent patterns across the two records give a reason to preserve the distinction. A change of supplier could explain some differences.',
          'A genuinely shared, uncommon certificate would add a positive link. It would merit review of shared services and other explanations before any decision to combine records.',
          'A busy hosting service and a broad sector can connect unrelated cases by chance. That weak overlap leaves the burden of proof for merging unmet.',
        ],
        explain:
          'Read EXCEPT as a request for the observation that changes the direction of the argument. Treat each proposed fact as hypothetical. The original case did not establish a shared certificate.',
      },
      {
        id: 's4m4q9',
        domain: 'Analysis',
        prompt:
          'A vendor "Rosetta" table equates their GLASS VIPER with your Cluster-A. The safe use of it is:',
        choices: [
          'Immediately merge your cluster into theirs, since the vendor has broader telemetry than you',
          'Treat it as a hint to compare evidence, adopting equivalence only after reviewing their criteria and links',
          'Rename your cluster to theirs so that reporting across the community uses a single label',
          'Discard your own cluster as redundant and import their indicators into detection directly',
        ],
        answer: 1,
        choiceExplanations: [
          'Broader coverage could mean the vendor includes your entire cluster plus other activity. Inclusion in a larger set is different from equality.',
          'Compare the cases both reports include and then examine the cases only one includes. The differences help distinguish a partial overlap from a true match.',
          'A shared name would make a briefing shorter, but it could hide a disagreement over the scope of the group. Record the alias separately while reviewing it.',
          'Local notes carry the evidence and uncertainty behind earlier decisions. A mapping table cannot tell you whether every reported item is relevant to your environment.',
        ],
        explain:
          'Test both directions of the proposed equivalence. Does every case in your cluster fit theirs, and does every case in theirs fit yours?',
      },
      {
        id: 's4m4q10',
        domain: 'Analysis',
        prompt:
          'New evidence shows half of Cluster-A used a different weaponizer and operated in a distinct timezone. The disciplined action is:',
        choices: [
          'Ignore it, since the cluster is already published and customers rely on its current scope',
          'Split the cluster along the divergent evidence and document the new inclusion criteria',
          'Merge it with Cluster-B, which might explain the divergent weaponizer and timezone',
          'Delete Cluster-A entirely and restart tracking from scratch with the new evidence',
        ],
        answer: 1,
        choiceExplanations: [
          'A reader who relies on the earlier scope needs to know when that scope becomes doubtful. Leaving the original assessment untouched would conceal that uncertainty.',
          'The same subset differs on two dimensions. A documented provisional split lets reviewers test the new boundaries while retaining the link to the original cluster.',
          'Finding differences within one group does not supply positive evidence linking either part to a different group. That comparison needs its own support.',
          'Starting over would discard the original reasoning. Keep the prior grouping and date the revision so a later reviewer can reconstruct both decisions.',
        ],
        explain:
          'Separate the two subsets provisionally and record why. A change in the observed pattern warrants a review of the grouping without proving that two distinct organizations exist.',
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's4m5',
    sectionId: 's4',
    title: 'Campañas y niveles de atribución',
    minutes: 15,
    objectives: [
      'Distinguir los niveles de atribución: máquina, operador, sponsor',
      'Explicar qué tipo de evidencia desbloquea cada nivel',
      'Diferenciar campaign de intrusion set (y modelarlo en STIX)',
      'Valorar cuándo la atribución aporta (y cuándo no)',
      'Reconocer false flags y sus límites',
    ],
    blocks: [
      {
        t: 'p',
        md: '«¿Quién fue?» tiene tres respuestas de profundidad creciente: **nivel máquina/infraestructura** (qué hosts y herramientas actuaron), **nivel operador** (qué personas/equipo teclearon) y **nivel sponsor** (qué organización o estado dirigió y se benefició). La evidencia técnica llega cómoda al primer nivel, con esfuerzo al segundo, y **rara vez basta sola** para el tercero.',
      },
      { t: 'h', text: 'La escalera de evidencia' },
      {
        t: 'table',
        headers: ['Nivel', 'Evidencia que lo desbloquea', 'Quién suele alcanzarlo', 'Confianza realista'],
        rows: [
          ['**Máquina / infraestructura**', 'Telemetría propia, forense, malware, C2', 'Cualquier defensor con visibilidad', 'Alta'],
          ['**Operador**', 'Errores de opsec humanos: reuso de alias/cuentas, logins personales desde la infra, tradecraft idiosincrático sostenido', 'Vendors con visibilidad global + años de tracking', 'Media'],
          ['**Sponsor**', 'HUMINT/SIGINT, financiación y tasking, registros legales, victimología plurianual alineada a intereses', 'Gobiernos, o fusión público-privada', 'Media para quien dispone de esas fuentes, con lenguaje estimativo explícito; baja con solo telemetría'],
        ],
      },
      {
        t: 'p',
        md: 'Fíjate en el patrón: subir un peldaño no exige *más* evidencia técnica, exige evidencia **de otro tipo**. De máquina a operador pasas de *qué actuó* a *quién tecleó* — y eso lo regalan los **errores humanos**: el operador que entra en su cuenta personal desde la VPN del C2, el alias reutilizado en un foro de 2019. De operador a sponsor pasas de *quién* a **por cuenta de quién** — órdenes, dinero, tasking — y eso **no deja rastro en tu red**. Por eso el sector privado honesto se detiene en el intrusion set con overlaps a nivel operador, y deja el «país X» a quien tiene SIGINT: no es falta de habilidad, es falta de *acceso a ese tipo de evidencia*.',
      },
      {
        t: 'p',
        md: 'La atribución a sponsor suele requerir fusionar inteligencia técnica con fuentes **no técnicas** (HUMINT, SIGINT, contexto geopolítico, errores de opsec acumulados durante años) — capacidades de estados. Por eso los vendors serios hablan de *intrusion sets* y dejan el «país X» a los gobiernos, o lo emiten con confianza explícita y matizada.',
      },
      {
        t: 'callout',
        kind: 'tip',
        title: '¿Necesitas atribución?',
        md: 'Para defender Meridian, saber que «es el cluster VELVET CICADA, busca robo de IP de propulsión, ataca también a sus proveedores» vale oro **aunque jamás sepas el país**. La atribución a estado importa para gobiernos (respuesta diplomática/legal), seguros, y decisiones geopolíticas de negocio. Pregunta del examen y de la vida: ¿qué decisión cambia con el nombre del país?',
      },
      { t: 'h', text: 'Campaña vs. intrusion set, formalizado' },
      {
        t: 'p',
        md: 'Vocabulario de precisión: una **campaign** es actividad acotada en el tiempo con un objetivo concreto; un **intrusion set** es el conjunto persistente de comportamiento, recursos y patrones que atraviesa *varias* campañas — el «actor» tal y como lo conoce un defensor. STIX 2.1 los modela como objetos distintos, y la atribución entre ellos es **una relación con confianza**, no una etiqueta:',
      },
      {
        t: 'code',
        lang: 'json',
        title: 'STIX 2.1 — campaign atribuida a un intrusion set (ficticio)',
        text: `{
  "type": "intrusion-set",
  "spec_version": "2.1",
  "id": "intrusion-set--44af81d9-0f3c-4e55-9b27-meridian0002",
  "name": "GLASS VIPER",
  "description": "Espionage-motivated set targeting aerospace suppliers",
  "first_seen": "2025-11-03T00:00:00Z",
  "resource_level": "organization",
  "primary_motivation": "organizational-gain"
}
{
  "type": "campaign",
  "spec_version": "2.1",
  "id": "campaign--9c0d55e1-7a2b-4f60-bd13-meridian0044",
  "name": "PO-REVISION phishing wave",
  "description": "Credential phishing against Meridian supplier portals",
  "first_seen": "2026-02-27T00:00:00Z",
  "objective": "supplier-portal-credentials"
}
{
  "type": "relationship",
  "spec_version": "2.1",
  "id": "relationship--e1f20c87-3b54-4a09-8d66-meridian0091",
  "relationship_type": "attributed-to",
  "source_ref": "campaign--9c0d55e1-7a2b-4f60-bd13-meridian0044",
  "target_ref": "intrusion-set--44af81d9-0f3c-4e55-9b27-meridian0002",
  "confidence": 75
}`,
      },
      {
        t: 'p',
        md: 'Lo elegante del modelo: la relación `attributed-to` lleva su propio campo `confidence` — la atribución viaja como **afirmación analítica con confianza explícita**, exactamente como debería aparecer en tu informe. Y un peldaño más allá existe el objeto `threat-actor` (personas/grupo humano): el nivel operador también tiene su sitio formal. Si tu herramienta no te deja expresar «campaña X atribuida al set Y con confianza media», la herramienta está aplanando tu análisis.',
      },
      {
        t: 'check',
        q: {
          q: 'In STIX 2.1 terms, a time-bounded phishing wave with a specific objective, run by a persistent adversary you track as GLASS VIPER, is modeled as:',
          choices: [
            'A threat-actor object linked by an indicates relationship to the indicators seen in the wave',
            'A campaign linked by an attributed-to relationship (with explicit confidence) to an intrusion-set',
            'An intrusion-set linked by an attributed-to relationship (with explicit confidence) to a campaign',
            'A single malware object, with the phishing wave recorded as properties of that malware',
          ],
          answer: 1,
          explain:
            'Campaign = bounded activity; intrusion-set = the persistent actor construct behind multiple campaigns; attribution flows campaign → set as a confidence-bearing relationship.',
        },
      },
      { t: 'h', text: 'False flags' },
      {
        t: 'p',
        md: 'Los actores siembran señuelos: strings en otros idiomas, horarios manipulados, herramientas de otros grupos, infraestructura «prestada». Los false flags efectivos atacan la evidencia **barata de falsificar** (idioma, timezone, tooling compartido). Es mucho más difícil falsificar consistentemente la evidencia **estructural**: años de patrones de registro, victimología alineada con intereses concretos, cadenas completas de tradecraft. ACH con sensibilidad a la decepción es tu antídoto.',
      },
      {
        t: 'table',
        headers: ['Evidencia', 'Falsificable', 'Peso para atribución'],
        rows: [
          ['Strings/idioma en el binario', 'Trivial', 'Muy bajo aislada'],
          ['Compile times / horario aparente', 'Trivial', 'Muy bajo aislada'],
          ['Tooling de otro grupo', 'Fácil (si es público/robado)', 'Bajo'],
          ['Victimología sostenida alineada a intereses', 'Cara de sostener', 'Medio-alto'],
          ['Tradecraft estructural multianual + errores de opsec', 'Muy cara', 'Alto (en agregado)'],
        ],
      },
      {
        t: 'check',
        q: {
          q: 'A binary contains Russian-language strings and compile times in a Moscow workday. Alone, this evidence:',
          choices: [
            'Proves Russian state sponsorship, since language and working hours are hard to fake consistently together',
            'Is cheap to fabricate and supports only low-confidence inferences — classic false-flag material',
            'Rules out non-Russian actors, because foreign operators rarely work in another time zone',
            'Is irrelevant in all cases and should be removed from the attribution record entirely',
          ],
          answer: 1,
          explain:
            'Language artifacts and timestamps are trivially forgeable. They contribute only as part of a much larger consistent body of evidence.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'For a private-sector defender, the MOST actionable attribution level is usually:',
          choices: [
            'Sponsor level: the country whose interests the activity serves',
            'Activity-group level: cluster behavior, objectives, and TTPs',
            'Operator level: the names and aliases of individual hackers',
            'None: attribution has no value for private-sector defense',
          ],
          answer: 1,
          explain:
            'Group-level knowledge drives detection, hunting and risk decisions. Sponsor attribution mainly serves governments and policy.',
        },
      },
      {
        t: 'video',
        title: 'Atribución: ¿quién fue? Los tres niveles y las pistas falsas',
        youtube: 'Q2Xk9Lczm6U',
        poster: 'videos/atribucion-cuadro-poster.png',
        transcript: 'videos/atribucion-cuadro-transcript.txt',
      },
      {
        t: 'callout',
        kind: 'exam',
        title: 'Nota de examen',
        md: 'Tres niveles de atribución; cada nivel exige evidencia de **otro tipo**, no solo más; **campaign** (acotada, un objetivo) ≠ **intrusion set** (persistente, varias campañas); la técnica sola rara vez alcanza el sponsor; false flags explotan evidencia barata; el valor de la atribución depende de la **decisión del consumidor**.',
      },
    ],
    quiz: [
      {
        id: 's4m5q1',
        domain: 'Analysis',
        prompt: 'The three commonly cited levels of attribution are:',
        choices: [
          'Tactical, operational and strategic layers of intelligence consumers',
          'Machine/infrastructure, human operator, organization/sponsor',
          'Low, moderate and high confidence in the named actor',
          'IOC, TTP and campaign levels of the observed activity',
        ],
        answer: 1,
        choiceExplanations: [
          'Those categories help tailor a report to the decisions of its audience. A strategic reader and a tactical reader could both ask who was responsible for the same incident.',
          'In the framework used here, ask three increasingly specific questions. Which systems were involved? Who operated them? Who directed or sponsored the work? Each link needs support.',
          'Confidence describes how well a judgment is supported. You can have high confidence in a technical link and low confidence in a claim about sponsorship.',
          'These terms organize observations from individual artifacts to coordinated activity. A campaign can be described in detail while the people responsible remain unknown.',
        ],
        explain:
          'Keep three claims separate. A machine was involved, someone operated it, and an organization may have directed the work. Benefiting from the outcome alone does not establish direction.',
      },
      {
        id: 's4m5q2',
        domain: 'Analysis',
        prompt:
          'Why does sponsor-level attribution usually exceed what technical evidence alone can support?',
        choices: [
          'Technical evidence is always classified, so defenders cannot publish what their telemetry shows',
          'Linking activity to a directing organization usually needs non-technical sources (HUMINT, SIGINT, geopolitics)',
          'Sponsors outsource operations entirely, so no technical evidence ever touches their own systems',
          'It does not: malware hashes and compile metadata reliably identify the sponsoring country',
        ],
        answer: 1,
        choiceExplanations: [
          'Companies regularly publish technical findings. Even if every observation were public, a record of what happened would rarely reveal who gave the order.',
          'Look for evidence about direction or funding beyond the incident records. The wording groups several sources together loosely. Signals intelligence can itself be technical, and political context alone cannot establish sponsorship.',
          'A contractor is one possible explanation for the gap between the operator and the sponsor. The same gap can exist inside a single organization when management decisions are unobserved.',
          'A file identity can connect two reports about an artifact. Its build details do not document the relationship between the person who used it and a government.',
        ],
        explain:
          'Evidence for sponsorship must connect an organization to direction or support. The key distinction is what the evidence establishes, regardless of how it was collected.',
      },
      {
        id: 's4m5q3',
        objectiveIds: ['GCTI-1', 'GCTI-2'],
        reviewTarget: { block: 11, label: 'Pistas engañosas', videoId: 'atribucion-cuadro' },
        domain: 'Analysis',
        prompt:
          'An actor plants another group\'s leaked tool and foreign-language strings. This deception is MOST likely to fool analysis that:',
        choices: [
          'Weighs structural, long-term evidence such as years of domain registration patterns',
          'Anchors on cheap, single-source artifacts without ACH or deception sensitivity',
          'Uses the Diamond Model to relate adversary, capability and infrastructure',
          'Considers victimology sustained across many campaigns and several years',
        ],
        answer: 1,
        choiceExplanations: [
          'Evidence spanning several years gives a basis for comparison beyond the present incident. It still needs scrutiny for common suppliers and repeated reporting.',
          'Anchoring turns an early impression into a conclusion. Apparently different clues from a single source can repeat the same error and create unwarranted confidence.',
          'Mapping relationships gives the analyst other claims to test. A diagram alone cannot rescue an assessment if every link depends on the same assumption.',
          'A history of affected organizations offers a separate comparison when independently documented. Shared interests can still explain overlap.',
        ],
        explain:
          'Separate the origin of an artifact from the identity of its current user. Ask what evidence would still support the conclusion if the most conspicuous clue were misleading.',
      },
      {
        id: 's4m5q4',
        domain: 'Analysis',
        prompt:
          'Which question BEST determines whether to invest in deeper attribution?',
        choices: [
          'Which actor name will attract the most attention on social media?',
          'What consumer decision would change with a more specific answer?',
          'Which country is easiest to blame given the current political climate?',
          'How fast can we publish before another vendor names the actor first?',
        ],
        answer: 1,
        choiceExplanations: [
          'A recognizable name might attract readers. Audience size gives no indication of the cost of making a decision with the information already available.',
          'Ask the recipient what they would do under each plausible answer. If the same action follows either way, another week of research may be better spent addressing a different uncertainty.',
          'Political context can help explain why a question matters. Choosing a conclusion for its convenience would bias which evidence gets considered.',
          'A deadline can constrain the research. It becomes meaningful when tied to a real choice, such as a scheduled review, rather than a race to publish a name.',
        ],
        explain:
          'A useful way to set the research depth is to compare the decisions a recipient would make under competing answers. Weigh the value of more precision against its cost.',
      },
      {
        id: 's4m5q5',
        domain: 'Analysis',
        prompt:
          'Sustained victimology aligned with a specific state\'s collection interests, over years and many campaigns, is valuable attribution evidence because:',
        choices: [
          'Victims always report intrusions accurately, so the targeting record is complete and reliable',
          'It is structurally expensive to fake consistently at scale, unlike strings or timestamps',
          'It is the only evidence available publicly, so it carries weight by default in every report',
          'It identifies the individual operators by name once the targeting pattern becomes stable',
        ],
        answer: 1,
        choiceExplanations: [
          'Reports usually describe only a fraction of those affected. Check whether a pattern could reflect the reporting organization having more customers in one sector.',
          'A pattern that persists across independent cases is harder to explain as an isolated coincidence. Compare other plausible interests before treating the alignment as evidence for one particular sponsor.',
          'Public reporting can include incident chronology, technical observations and assessments from several sources. A source being public does not determine how strongly it separates competing explanations.',
          'Target selection may suggest which interests are being served. Several teams can serve those interests, so the pattern leaves individual identities unresolved.',
        ],
        explain:
          'Compare a sustained pattern with plausible alternatives, including reporting bias. Repeated alignment may support a hypothesis about priorities without proving who issued instructions.',
      },
      {
        id: 's4m5q6',
        domain: 'Analysis',
        prompt:
          'A government publicly attributes a campaign to a foreign intelligence service. A mature CTI team should:',
        choices: [
          'Treat it as one more well-resourced source, noting its evidence basis and confidence, and update assessments',
          'Automatically adopt it as ground truth for clustering, since governments hold sources defenders lack',
          'Ignore it as propaganda, since governments attribute publicly mainly to serve political goals',
          'Delete its own conflicting analysis so the team stays aligned with the government\'s official national position',
        ],
        answer: 0,
        choiceExplanations: [
          'Record the exact claim, its scope and any supporting evidence. Compare it with the existing assessment and state what changed, including any uncertainty left by unpublished sources.',
          'Access to additional information can increase the weight of an assessment. It does not establish that the government and your team grouped exactly the same incidents.',
          'Public statements can serve policy goals and still contain verifiable findings. Evaluate the evidence and the purpose of the statement separately.',
          'A disagreement is useful information for the next reviewer. Preserve the earlier judgment and explain why it was retained or revised.',
        ],
        explain:
          'An official statement may bring new information. Identify exactly which part of your assessment it bears on and whether the public evidence allows an independent check.',
      },
      {
        id: 's4m5q7',
        domain: 'Analysis',
        prompt: 'The distinction between a campaign and an intrusion set is:',
        choices: [
          'They are synonyms used by different vendors for the same persistent cluster of adversary behavior',
          'A campaign is time-bounded activity toward one objective; an intrusion set is the persistent pattern across campaigns',
          'Campaigns are reported publicly by vendors, while intrusion sets are classified government constructs',
          'An intrusion set is always state-sponsored, while a campaign covers criminal and hacktivist operations',
        ],
        answer: 1,
        choiceExplanations: [
          'A report may use both labels for the same example when only one campaign is known. A second effort with a different objective makes the difference clearer.',
          'A campaign groups events around a purpose and period. An intrusion set can connect several such efforts. In STIX a campaign can also have multiple related goals.',
          'Both concepts have public definitions in STIX. Publication restrictions control who can read a particular report, regardless of which concept it describes.',
          'The distinction is about the scope of the activity being grouped. An intrusion set can be tracked for years without a judgment about government involvement.',
        ],
        explain:
          'Use a campaign to describe a bounded effort and an intrusion set to describe a pattern that may span efforts. A campaign can have several related objectives.',
      },
      {
        id: 's4m5q8',
        domain: 'Analysis',
        prompt:
          'Which evidence typically UNLOCKS operator-level (vs. machine-level) attribution?',
        choices: [
          'More C2 domain telemetry: passive DNS history and certificate data across the operation\'s full infrastructure',
          'Human opsec failures: personal logins from operation infrastructure, alias reuse, idiosyncratic habits',
          'A larger IOC feed: more hashes and IPs from partners that track the same intrusion set',
          'Sandbox detonation reports: full behavioral traces of every sample linked to the operation',
        ],
        answer: 1,
        explain:
          'Moving from "what machines acted" to "who typed" requires evidence about humans — which mostly surfaces through their mistakes.',
      },
      {
        id: 's4m5q9',
        domain: 'Analysis',
        prompt:
          'A reputable vendor reports "GLASS VIPER intrusion set, moderate-confidence operator overlap with previously reported activity" instead of naming a country. This restraint reflects:',
        choices: [
          'Fear of legal action only, since naming a country exposes the vendor to suits from that state',
          'Evidence-type honesty: sponsor claims need access (SIGINT, HUMINT, financial records) private telemetry lacks',
          'Lack of analytic skill, since a mature team would always be able to name the sponsoring country',
          'Marketing strategy: a vague label keeps the intrusion set available for future paid reporting',
        ],
        answer: 1,
        choiceExplanations: [
          'Legal review might affect publication, but the wording identifies a specific level of confidence and a limited claim. It gives no evidence about the legal advice the author received.',
          'The report supports a possible link between operators. To go further, ask what establishes direction by a sponsor. Access to that evidence varies, even among private analysts.',
          'Knowing where the evidence runs out is a mark of calibrated judgment. A more specific conclusion would require further support.',
          'The label can be useful for tracking related reports. Inferring a sales motive would add another unsupported claim about the author.',
        ],
        explain:
          'The confidence qualifier applies to the reported operator overlap. It cannot simply be carried forward to a different claim about national sponsorship.',
      },
      {
        id: 's4m5q10',
        domain: 'Analysis',
        prompt:
          'In STIX 2.1, attribution of a campaign to an intrusion set is expressed as a relationship object carrying its own confidence value. This design matters because:',
        choices: [
          'It reduces bundle size, since relationship objects are smaller than embedding attribution in each campaign',
          'It forces attribution to travel as an explicit, confidence-qualified claim, not an implicit binary label',
          'It encrypts the attribution so only consumers with the right TLP marking can read the claim',
          'It makes attribution permanent, since STIX relationship objects can never be revoked or revised',
        ],
        answer: 1,
        choiceExplanations: [
          'A separate record needs its own identifier and references to both objects. The reason to keep it is the ability to describe the link independently of the records it connects.',
          'The stated example includes a confidence value. It can express uncertainty about the link even when both endpoints are well established. STIX 2.1 makes confidence optional.',
          'A handling marking communicates limits on sharing. It does not encrypt the contents of a STIX relationship.',
          'New evidence can change a judgment. A producer can publish a revised version of the relationship or revoke it while preserving both endpoint records.',
        ],
        explain:
          'In this example, the producer includes confidence on the attributed-to relationship. STIX 2.1 allows this field to be omitted. The link can have a different confidence from either object it connects.',
      },
    ],
  },
];
