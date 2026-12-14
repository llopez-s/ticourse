import type { Module } from '../lib/types';

export const S3_MODULES: Module[] = [
  // -------------------------------------------------------------------------
  {
    id: 's3m1',
    sectionId: 's3',
    title: 'Collection management y el CMF',
    minutes: 11,
    objectives: [
      'Distinguir threat data, information e intelligence en la práctica de colección',
      'Construir un Collection Management Framework (CMF)',
      'Evaluar fuentes y detectar collection gaps',
    ],
    blocks: [
      {
        t: 'p',
        md: 'Más datos no es mejor inteligencia. El **threat data overload** es el modo de fallo estándar: docenas de feeds, cero preguntas respondidas. La disciplina que lo evita es el **collection management**: saber qué fuentes tienes, qué responde cada una y a qué requirement sirve. Recuerda la escala de S1M1: las fuentes entregan **data** (valores sueltos) o **information** (datos correlacionados); se convierten en **intelligence** solo cuando alguien las analiza contra tus requirements y el resultado sostiene una decisión. Almacenarlas o acumular más no las sube de escalón.',
      },
      {
        t: 'p',
        md: 'La herramienta central es el **Collection Management Framework (CMF)**: una matriz que cruza tus **fuentes** (internas y externas) con los **tipos de dato** que proporcionan y las **preguntas** que pueden responder. Suele incluir: qué cubre la fuente, cuánto tarda (timeliness), cuánto dura el dato (retention) y qué requirement alimenta.',
      },
      {
        t: 'table',
        headers: ['Fuente', 'Qué responde', 'Ejemplo de pregunta'],
        rows: [
          ['EDR interno', 'Ejecución y comportamiento en hosts propios', '¿Se ejecutó este loader en algún equipo?'],
          ['Passive DNS', 'Historial dominio↔IP global', '¿Qué dominios resolvieron a esta IP el mes pasado?'],
          ['Sandbox', 'Comportamiento dinámico de muestras', '¿Qué C2 contacta este fichero?'],
          ['WHOIS/registro', 'Datos de registro de dominios', '¿Quién registró este dominio y cuándo?'],
          ['Netflow/proxy logs', 'Comunicaciones desde tu red', '¿Algún host habló con esta infraestructura?'],
          ['Informes de vendor', 'TTPs y campañas de actores', '¿Cómo opera este intrusion set?'],
        ],
      },
      {
        t: 'callout',
        kind: 'tip',
        title: 'Empieza dentro',
        md: 'La colección **interna** (incidentes propios, EDR, DNS logs, email gateway) es la más relevante que existe: describe a los adversarios que *de verdad* te tocan. Las fuentes externas dan contexto y anticipación.',
      },
      {
        t: 'p',
        md: 'El CMF revela **collection gaps**: requirements sin fuente que los responda. Un gap se cierra comprando/instrumentando una fuente nueva — o se documenta como limitación del análisis. También revela lo contrario: fuentes que no alimentan ningún requirement (candidatas a cancelarse).',
      },
      {
        t: 'callout',
        kind: 'exam',
        title: 'Nota de examen',
        md: 'CMF = mapear fuentes ↔ datos ↔ requirements. Evalúa fuentes por **cobertura, puntualidad, precisión y completitud** — no solo por volumen ni precio.',
      },
      { t: 'h', text: 'Un CMF sobre la mesa' },
      {
        t: 'p',
        md: 'Este es el CMF de Meridian mapeado contra tres PIRs reales. Léelo por columnas — pero fíjate sobre todo en las dos filas marcadas: una fuente que no sirve a ningún PIR (**WASTE**) y un PIR que ninguna fuente responde (**GAP**). Son exactamente lo que el CMF existe para hacer visible.',
      },
      {
        t: 'code',
        lang: 'text',
        title: 'Collection Management Framework — Meridian Dynamics (extracto, ficticio)',
        text: `PIRs activos:
  PIR-1  ¿Se ha ejecutado el loader GLASS VIPER en algún host propio?
  PIR-2  ¿Qué infraestructura nueva registra el actor antes de atacar?
  PIR-3  ¿Algún proveedor de Meridian ha sido comprometido y usado como entrada?

FUENTE               | TIPO DE DATO         | TIMELINESS | RETENTION | SIRVE A
---------------------+----------------------+------------+-----------+---------
EDR interno          | ejecución en host    | segundos   | 90 días   | PIR-1
Proxy / netflow      | comunicaciones red   | minutos    | 30 días   | PIR-1
Passive DNS          | historial dom↔IP     | horas      | años      | PIR-2
WHOIS histórico      | registro de dominios | días       | años      | PIR-2
Sandbox interno      | comportamiento muestra| minutos   | 1 año     | PIR-1
ISAC aeroespacial    | TTPs + avisos sector | días       | -         | PIR-2
Feed comercial "X"   | IOCs genéricos masivos| horas     | -         | (ninguno)   [WASTE]
---------------------+----------------------+------------+-----------+---------
PIR-3 (proveedores)  | -- SIN FUENTE --     |    --      |    --     |  --         [GAP]`,
      },
      {
        t: 'p',
        md: 'Dos hallazgos clásicos, uno en cada extremo. El **GAP** (PIR-3): ninguna fuente ve la seguridad de tus proveedores. No se cierra comprando más IOCs — se cierra **instrumentando** la fuente adecuada (un programa de third-party monitoring, telemetría compartida por contrato con proveedores clave, o un ISAC de la cadena de suministro) o, si no es viable, **documentando la limitación** en cada informe que toque proveedores. El **WASTE** (Feed comercial X): entra un volumen enorme de IOCs genéricos que no responde a ningún PIR. Es candidato a cancelación — libera presupuesto para cerrar el gap. Y observa el patrón general: lo interno (EDR, proxy, sandbox) alimenta el PIR más accionable; lo externo da anticipación. Evalúa cada fuente por **cobertura, puntualidad, precisión y completitud** — no solo por volumen ni precio.',
      },
      {
        t: 'check',
        q: {
          q: 'PIR-3 (supplier compromise) has no source in the matrix. The two VALID responses are:',
          choices: [
            'Subscribe to more commercial IOC feeds, or lower PIR-3\'s priority until a supplier incident actually confirms it',
            'Instrument a source that sees supplier security (e.g., third-party monitoring), or document it as a limitation',
            'Merge PIR-3 into PIR-1, or answer it with the internal EDR telemetry that already covers your endpoints',
            'Wait for a supplier breach to appear in vendor reporting, or drop PIR-3 because no source supports it',
          ],
          answer: 1,
          explain:
            'A collection gap is closed by adding a source that actually answers the PIR — or, if infeasible, by stating the limitation so consumers know the blind spot. Generic feeds do not answer a supplier-security question.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'The commercial feed "X" ingests huge volumes of generic IOCs but serves no PIR. In CMF terms it is:',
          choices: [
            'The most valuable source in the matrix, because its high volume maximizes coverage of every PIR',
            'A cancellation candidate: it answers no requirement, so its budget could fund the PIR-3 gap',
            'A collection gap, because the feed delivers data that no current requirement has asked for',
            'A processing failure, because the TIP should enrich those IOCs until they match some PIR',
          ],
          answer: 1,
          explain:
            'A source feeding no requirement is waste. The CMF surfaces it precisely so it can be cut and the resources redirected to real gaps.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'A requirement asks about pre-attack domain registration patterns, but no current source provides registration data. In CMF terms this is:',
          choices: [
            'A processing failure',
            'A collection gap',
            'A dissemination problem',
            'Threat data overload',
          ],
          answer: 1,
          explain:
            'A requirement with no source able to answer it is a collection gap — close it with a new source or document the limitation.',
        },
      },
    ],
    quiz: [
      {
        id: 's3m1q1',
        domain: 'Collection',
        prompt: 'The PRIMARY purpose of a Collection Management Framework is to:',
        choices: [
          'Store and deduplicate IOCs from every feed in a single central database',
          'Map sources to the data they provide and the requirements they answer',
          'Rank intelligence vendors by price, volume and reputation before renewal',
          'Automate alert triage by scoring incoming indicators against the SIEM',
        ],
        choiceExplanations: [
          "Deduplication removes repeated records without showing what remains unobservable.",
          "Map each source to observable data and gaps. Start with one requirement and trace its coverage.",
          "Vendor rankings can hide complementary sources that answer different questions.",
          "Triage processes events after collection. A coverage map also records events no source can provide.",
        ],
        answer: 1,
        explain:
          'A CMF is the matrix connecting sources ↔ data types ↔ requirements, exposing gaps and waste.',
      },
      {
        id: 's3m1q2',
        domain: 'Collection',
        prompt:
          'Which source would BEST answer "Has any internal host communicated with this C2 infrastructure?"',
        choices: [
          'WHOIS records',
          'Internal proxy/netflow logs',
          'A vendor campaign report',
          'Certificate transparency logs',
        ],
        answer: 1,
        choiceExplanations: [
          'Registration records describe an internet resource and its registration history. They cannot establish that an employee device communicated with it.',
          'Internal connection records are direct evidence about activity visible to the organization. A matching destination alone would still leave the purpose of the communication unsettled.',
          'A campaign report can explain why a destination matters. The report may describe other victims, so local contact requires separate evidence.',
          'Certificate transparency documents the existence of certificates. A certificate can be issued even when no device at Meridian ever contacts the service.',
        ],
        explain:
          'Distinguish information about a destination from evidence of communication by a particular organization. The best source for the latter is an observation of local activity, with a stated observation point and time window.',
      },
      {
        choiceExplanations: [
          "Several feeds can repeat the same observation. Count requirements with adequate coverage before counting subscriptions.",
          "Mapping sources to requirements reveals overlap and an empty supplier row. Check whether each feed serves another requirement before declaring it redundant.",
          "A new source might help, but establish what evidence would answer the supplier question before buying another feed.",
          "Distribution cannot provide evidence the team never collected. The blank mapping identifies an earlier gap.",
        ],
        id: 's3m1q3',
        domain: 'Collection',
        prompt:
          'A team pays for six overlapping IOC feeds while its PIR about supplier compromise has no supporting source. The CMF would reveal:',
        choices: [
          'A strong collection posture, since six overlapping feeds give broad coverage',
          'Redundant sources serving no requirement, plus a collection gap on the PIR',
          'A need for a seventh feed that also carries supplier-related indicators',
          'A dissemination failure, since the PIR\'s consumers never received the feeds',
        ],
        answer: 1,
        explain:
          'Classic CMF findings: waste (sources without requirements) and gaps (requirements without sources).',
      },
      {
        choiceExplanations: [
          "Internal records can require substantial storage, integration and analyst time. Their main advantage is relevance.",
          "Local observations tie an event to the organization. Verify that link before inferring deliberate targeting, since background activity also appears in logs.",
          "Different internal systems can use incompatible formats. Ease of parsing varies independently of local relevance.",
          "A mandate may explain retention. It cannot make a particular record more relevant to an analytic question.",
        ],
        id: 's3m1q4',
        domain: 'Collection',
        prompt: 'Why is internal telemetry usually the highest-value collection source?',
        choices: [
          'It is free, so its cost per indicator is lower than any commercial feed',
          'It describes adversaries that demonstrably target your organization',
          'It is easier to parse than external data because its formats are standard',
          'Regulators require it, so it carries more weight than vendor reporting',
        ],
        answer: 1,
        explain:
          'Your own incidents and logs are ground truth about your real threat population — maximum relevance by definition.',
      },
      {
        choiceExplanations: [
          "Check what the source observes, when it arrives, how often it is right and what is missing. Each property can independently limit a decision.",
          "A recognizable name may help identify a supplier. Its reputation does not establish coverage for this requirement.",
          "A high count can include duplicates or irrelevant records. Measure the useful contribution to the question.",
          "A competitor may face different risks or deadlines. Its procurement choice is weak evidence of fit here.",
        ],
        id: 's3m1q5',
        domain: 'Collection',
        prompt: 'Good criteria for evaluating a collection source include:',
        choices: [
          'Coverage, timeliness, accuracy, completeness',
          'Marketing reach and brand recognition',
          'Number of indicators per day, regardless of context',
          'Whether competitors also buy it',
        ],
        answer: 0,
        explain:
          'Sources are judged by what they cover, how fast, how accurately and how completely — volume alone is not value.',
      },
      {
        choiceExplanations: [
          "Cleaning and organizing data makes it easier to use. The resulting records still need interpretation.",
          "Tie the observation to a stated need and explain how it changes a decision. That is the transition from data to useful intelligence.",
          "A credible producer matters for source evaluation. Its material can be accurate yet irrelevant to this consumer.",
          "Adding context fields enriches the record. The analyst still has to explain why those fields matter for the requirement.",
        ],
        id: 's3m1q6',
        domain: 'Collection',
        prompt:
          'Threat DATA becomes threat INTELLIGENCE when:',
        choices: [
          'It is stored, normalized and deduplicated in a threat intelligence platform',
          'It is analyzed in the context of your requirements and supports a decision',
          'It comes from a vetted government source with a formal confidence rating',
          'It has been enriched with WHOIS, pDNS and geolocation data automatically',
        ],
        answer: 1,
        explain:
          'The data→information→intelligence transformation requires analysis against requirements — collection alone never produces intelligence.',
      },
      {
        id: 's3m1q7',
        domain: 'Collection',
        prompt:
          'To close the PIR-3 (supplier-compromise) gap in Meridian\'s CMF, the BEST first move is:',
        choices: [
          'Add a seventh generic IOC feed so supplier-related indicators are more likely to show up somewhere',
          'Instrument a source that sees supplier security, such as contractual telemetry sharing or a supply-chain ISAC',
          'Extend EDR retention from 90 days to one year so supplier-originated intrusions can be found later',
          'Re-run the sandbox on old samples to extract supplier names from their configurations and strings',
        ],
        answer: 1,
        choiceExplanations: [
          'A larger general feed may improve breadth. The number of entries gives no assurance that any of them describe the suppliers relevant to Meridian.',
          'An agreed reporting arrangement with suppliers could add direct information. An industry sharing group can add context, but its actual membership and coverage still need checking.',
          'Longer retention helps with older events already observed locally. It cannot supply observations about a supplier that were never available to Meridian.',
          'Old samples could contain references to companies. A name in a file is weak evidence of the current security status of that company.',
        ],
        explain:
          'A gap in a collection management framework is a mismatch between a question and the available evidence. For the supplier priority, ask which source can contribute observations about suppliers that the existing sources lack.',
      },
      {
        id: 's3m1q8',
        domain: 'Collection',
        prompt:
          'For "Is this C2 domain being contacted RIGHT NOW?", which source property matters most — and which barely matters?',
        choices: [
          'Retention matters most (years of history); timeliness barely matters since logs arrive eventually',
          'Timeliness matters most (seconds/minutes); long retention barely matters for a live question',
          'Completeness matters most (full packet capture); timeliness barely matters for a yes/no question',
          'Historical pDNS coverage matters most; latency barely matters because resolutions rarely change',
        ],
        answer: 1,
        choiceExplanations: [
          'Years of history help establish a baseline. A complete archive that arrives tomorrow cannot settle a question about the current moment.',
          'Low delay keeps the evidence relevant to a live decision. Coverage still matters, so a prompt report from only one location cannot represent every site.',
          'Richer detail can clarify what happened. Even a very detailed record can be too old for a live status question.',
          'Historical name resolution describes associations over time. That history cannot show whether a particular internal device is communicating at this moment.',
        ],
        explain:
          'The phrase “right now” sets a freshness requirement. Among sources that cover the activity, compare the time of the observation with the time it becomes available to the analyst.',
      },
      {
        choiceExplanations: [
          "A source unable to observe the relevant scope cannot answer the question. Coverage belongs in a sound evaluation.",
          "Timely but inaccurate information and accurate information delivered too late both limit decisions. Evaluate both dimensions.",
          "Price and volume alone omit relevance and processing effort. A cheap stream of repeated items can demand more analyst time than it saves.",
          "Missing fields may prevent a valid comparison even when an event is recorded. Completeness is therefore a useful criterion.",
        ],
        id: 's3m1q9',
        domain: 'Collection',
        prompt: 'When rating a collection source, which is NOT a sound evaluation criterion?',
        choices: [
          'Coverage of the requirement, including whether the source can see the relevant assets',
          'Timeliness and accuracy, measured against the latency the decision actually needs',
          'Raw indicators per day and license price alone, regardless of requirements or analyst effort',
          'Completeness of the data, such as whether records keep the fields analysts pivot on',
        ],
        answer: 2,
        explain:
          'Volume and license price alone cannot establish value. Evaluate requirement coverage, quality, incremental contribution and total cost, including integration and analyst effort.',
      },
      {
        id: 's3m1q10',
        domain: 'Collection',
        prompt:
          'Three purchased feeds and internal netflow all answer PIR-1. The CMF-driven decision is to:',
        choices: [
          'Keep all four, because redundant sources always raise confidence and protect against outages',
          'Assess overlap and keep sources adding unique coverage or timeliness; cut purely redundant paid feeds',
          'Cancel the internal netflow, since the vendor feeds already cover PIR-1 and cost far less analyst effort',
          'Add a fourth paid feed so PIR-1 keeps coverage even if two vendors fail at the same time',
        ],
        answer: 1,
        choiceExplanations: [
          'Two suppliers may repeat one original report. Independent confirmation and resilience are valuable, but the number of subscriptions alone establishes neither.',
          'Compare unique coverage, delay, independence and continuity against cost. A paid duplicate is a candidate for removal when it contributes no additional value on these dimensions.',
          'Local observations answer questions about Meridian that an external report may leave open. Sharing the same priority in the matrix does not make the sources interchangeable.',
          'An additional subscription could help if it has an independent delivery path and meets a documented availability need. Neither condition follows from the existing overlap.',
        ],
        explain:
          'A shared priority in the matrix tells you which decision each source supports. Compare what each contributes to that decision, how soon it arrives and whether reports depend on the same upstream source.',
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's3m2',
    sectionId: 's3',
    title: 'Malware como fuente de colección',
    minutes: 13,
    objectives: [
      'Extraer valor de muestras: estático, dinámico y metadatos',
      'Usar hashes, imphash y fuzzy hashing para pivotar',
      'Entender los riesgos de OPSEC al subir muestras a servicios públicos',
    ],
    blocks: [
      {
        t: 'p',
        md: 'Una muestra de malware es una **mina de colección**: el adversario tuvo que poner ahí todo lo necesario para operar. El análisis se divide en **estático** (sin ejecutar: strings, imports, recursos, firma) y **dinámico** (detonación en sandbox: comportamiento, red, ficheros creados).',
      },
      {
        t: 'list',
        items: [
          '**Hashes criptográficos** (`MD5`, `SHA-256`) — identidad exacta del fichero; cambian con un solo byte.',
          '**Imphash** — hash de imports normalizados de un Portable Executable (PE); genera candidatos por imports compartidos, sin demostrar familia ni compilador común.',
          '**Fuzzy hashing** (`ssdeep`) — similitud aproximada entre ficheros; prioriza candidatos, sin confirmar parentesco ni recompilación.',
          '**Strings y configs** — C2 hardcodeados, user-agents, mutexes, rutas, claves.',
          '**PDB paths (Program Database)** — ruta del símbolo de depuración: filtra el entorno de desarrollo del autor (`C:\\Users\\dev\\proj\\loader\\...`).',
          '**Certificados de firma** — robados o propios: pivote excelente.',
          '**Sandbox reports** — dominios/IPs contactados, persistencia creada, ficheros soltados.',
        ],
      },
      {
        t: 'callout',
        kind: 'example',
        title: 'Pivote desde la muestra',
        md: 'Del loader de VELVET CICADA extraes: C2 `update-svc-cdn.com` (→ pivote de infraestructura), PDB `...\\loader\\Release\\ldr.pdb` (→ pista entre variantes que exige corroboración) y un mutex único (→ regla de detección host). Una muestra alimenta tres vértices del diamante.',
      },
      {
        t: 'callout',
        kind: 'warn',
        title: 'OPSEC: subir muestras tiene precio',
        md: 'Subir una muestra **dirigida** a un servicio público (p. ej. VirusTotal) puede avisar al adversario de que fue descubierto: los actores monitorizan sus hashes. Igual de grave: documentos internos con datos sensibles quedan accesibles a terceros con licencias del servicio. Política sana: **buscar el hash primero** (no sube el fichero) y subir solo cuando el beneficio supere el riesgo.',
      },
      { t: 'h', text: 'Leer un informe de sandbox' },
      {
        t: 'p',
        md: 'Aquí tienes el informe de la muestra de GLASS VIPER que detonó el analista. No es un veredicto: es **input de processing**. Léelo con ojo de triaje — separa lo que es del actor de lo que es ruido del sistema:',
      },
      {
        t: 'code',
        lang: 'text',
        title: 'Informe de sandbox — GLASS VIPER stage-1 (ficticio, MER-2026-023)',
        text: `=== ESTÁTICO ===
SHA-256      : 9f3a2c...e1
Imphash      : 1b8d4f2a...      (comparte tabla de imports con 3 muestras previas)
ssdeep       : 3072:Ab9..:Xk2   (puntuación 94 frente a candidato de 2026-01; no probabilidad)
Compile time : 2026-02-19 (plausible; los actores lo falsean a veces)
PDB path     : D:\\proj\\cicada\\loader\\Release\\ldr.pdb
Imports      : NtMapViewOfSection, CreateNamedPipeA, CreateProcessA
Signing cert : "Bright Meridian Software Kft." (firmante desconocido)

=== DINÁMICO ===
Named pipe   : \\\\.\\pipe\\vc_pipe_4f8a1c9e     (formato propio del actor)
Persistencia : schtasks /create /tn WindowsUpdateCheck
Hosts contactados:
  update-svc-cdn.com:443        → C2 (beacon HTTPS, jitter 60s)
  ocsp-verify-node.example:443  → segundo C2 (fallback)
  time.windows.com:123          → NTP legítimo del SO
  ctldl.windowsupdate.com:80    → CTL legítima de Windows (listas de certificados de confianza)
  www.msftconnecttest.com:80    → prueba de conectividad de Windows`,
      },
      {
        t: 'p',
        md: 'En este caso ficticio, la ficha clasifica dos hosts como C2 y tres como servicios legítimos de Windows. En una investigación real, un contacto observado exige validar función, contexto y tiempo antes de bloquear. El **imphash** encuentra imports compartidos; una puntuación **ssdeep** de 94 prioriza semejanzas, pero no confirma recompilación ni familia. Un **PDB** distintivo y un certificado reutilizado son pistas que también admiten copia, reutilización o engaño. Corrobora con configuración, código y comportamiento, revisa independencia de fuentes y documenta alternativas. Estar firmado no demuestra benignidad; un nombre de firmante desconocido tampoco demuestra malicia. El flujo complementario desarrolla cómo pasar de estas observaciones a una conclusión acotada. **Aclaración del vídeo (02:02):** las frases «delata una variante recompilada» y «salen del mismo taller» son simplificaciones de la grabación. Ni ssdeep ni la ruta PDB confirman eso por sí solos; aplica la corroboración descrita aquí.',
      },
      {
        t: 'video',
        title: 'Lo que cuenta una muestra: triaje de malware en sandbox',
        youtube: 'Xbd_x8mOAqc',
        poster: 'videos/sandbox-muestra-poster.png',
        transcript: 'videos/sandbox-muestra-transcript.txt',
      },
      {
        t: 'check',
        q: {
          q: 'Of the five contacted hosts, which should be actioned as C2 — and what is the risk of blocking all five?',
          choices: [
            'All five, because any host contacted by a confirmed malicious sample should be treated as C2 and blocked',
            'Only update-svc-cdn.com and ocsp-verify-node.example; blocking the three Windows hosts breaks time sync and OS checks fleet-wide',
            'Only time.windows.com, since NTP is commonly abused for C2; the other four are routine OS telemetry',
            'None of them, because sandbox network output is never reliable enough to justify blocking anything',
          ],
          answer: 1,
          explain:
            'Two hosts are actor infrastructure; three are normal OS telemetry. Blindly blocking benign endpoints causes self-inflicted outages — triage before you action.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'A second sample shows the SAME imphash but a DIFFERENT SHA-256; a third shows a 92% ssdeep match. These respectively indicate:',
          choices: [
            'Recompiled copies of one source tree with identical code — proof that both come from the same actor',
            'Shared normalized imports and approximate content similarity — leads that need corroboration',
            'Shared compile timestamps and identical packers — enough on their own to merge the two clusters',
            'Unrelated files whose matches are sandbox false positives, since the SHA-256 values differ',
          ],
          answer: 1,
          explain:
            'Imphash summarizes normalized imports; ssdeep measures approximate similarity. Neither proves shared compiler, family, campaign or actor. Shared components and packing can affect both; corroborate with distinguishing evidence.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'Which artifact lets you prioritize potentially related variants despite different cryptographic hashes?',
          choices: [
            'SHA-256 of the file',
            'Fuzzy hashing (ssdeep)',
            'The original file name',
            'The PE compile timestamp',
          ],
          answer: 1,
          explain:
            'Fuzzy hashes measure similarity between files, sometimes tolerating changes that alter SHA-256; it does not prove family membership.',
        },
      },
      {
        t: 'p',
        md: 'El reporte de sandbox no es el final: es **input de processing**. Sus indicadores deben normalizarse, contextualizarse (¿es ese dominio realmente C2 o telemetría legítima del software?) y convertirse en detecciones o pivotes. Sandbox ≠ veredicto automático.',
      },
      {
        t: 'check',
        q: {
          q: 'A PDB path like C:\\Users\\kaz\\dev\\stage2\\bin\\release\\st2.pdb found in two different samples is valuable because:',
          choices: [
            'It reveals the victim\'s username, identifying which user account was compromised',
            'It is a possible build-environment clue to corroborate; it can be copied or forged',
            'It contains the C2 address the stage-2 loader uses to fetch its next payload',
            'It proves nation-state involvement, since only state teams use structured build paths',
          ],
          answer: 1,
          explain:
            'A distinctive PDB path can prioritize candidates, but paths can be copied, reused or forged. It does not reveal the victim, contain the C2 by definition or prove a nation-state author.',
        },
      },
    ],
    quiz: [
      {
        id: 's3m2q1',
        domain: 'Collection',
        prompt: 'Static analysis differs from dynamic analysis in that static analysis:',
        choices: [
          'Requires detonating the sample in an isolated VM and recording its behavior',
          'Examines the file without executing it (strings, imports, structure)',
          'Only works on packed samples, since unpacking reveals the original imports',
          'Produces network indicators exclusively, by emulating the C2 handshake',
        ],
        answer: 1,
        explain:
          'Static = examine without execution; dynamic = detonate and observe behavior. They complement each other.',
      },
      {
        id: 's3m2q2',
        domain: 'Collection',
        prompt: 'Imphash groups PE files by:',
        choices: [
          'A hash of the PE compile timestamp and linker version, useful for dating builds',
          'A hash of normalized imported libraries/functions, useful for candidate generation',
          'A hash of the file size and PE section layout, useful for spotting packed variants',
          'A hash of embedded icon and version resources, useful for clustering lure themes',
        ],
        answer: 1,
        explain:
          'Imphash summarizes imports, not file identity or authorship. Unrelated binaries may share it and related variants may differ; corroboration is required.',
      },
      {
        id: 's3m2q3',
        domain: 'Collection',
        prompt:
          'Why can uploading a targeted implant to a public multi-AV service harm your investigation?',
        choices: [
          'The service detonates the implant on the open internet, infecting other customers of the platform',
          'Actors monitor public services for their samples, learn they were discovered and rotate infrastructure',
          'Public services strip PE metadata on upload, destroying the imphash and PDB path needed for pivots',
          'Uploading counts as distributing malware, so the case evidence becomes inadmissible in court',
        ],
        answer: 1,
        explain:
          'Sample publication is a signal to the actor (and exposes any embedded sensitive data). Search by hash first; upload deliberately.',
      },
      {
        id: 's3m2q4',
        domain: 'Collection',
        prompt:
          'A sandbox report lists 14 contacted domains. Before adding them to blocklists you should:',
        choices: [
          'Block all 14 at once, since every domain a malicious sample contacts must be attacker-controlled',
          'Separate actor infrastructure from legitimate services the malware abuses and OS background noise',
          'Resolve each domain from the corporate network to confirm which ones are still live right now',
          'Convert all 14 into YARA string rules so future samples contacting them are flagged on disk',
        ],
        answer: 1,
        explain:
          'Sandboxes record ALL traffic — including benign update checks and abused legitimate services. Context before action.',
      },
      {
        id: 's3m2q5',
        domain: 'Collection',
        prompt:
          'Which extracted artifact most directly feeds the INFRASTRUCTURE vertex of the Diamond Model?',
        choices: [
          'The hardcoded C2 domain in the config',
          'The mutex name created when it starts up',
          'The compiler version in the header',
          'The wording of the ransom note',
        ],
        answer: 0,
        explain:
          'C2 domains/IPs are infrastructure. Mutexes and compiler details are capability artifacts.',
      },
      {
        id: 's3m2q6',
        domain: 'Collection',
        prompt:
          'Two samples share an identical, unusual code-signing certificate. The BEST interpretation is:',
        choices: [
          'Coincidence, since code-signing certificates are routinely shared between vendors',
          'A useful pivot on signing material, requiring validation and independent context',
          'Proof the samples are benign, since a trusted CA vetted the signer before issuance',
          'Evidence that the certificate authority itself is operating the malicious campaign',
        ],
        answer: 1,
        explain:
          'Verify certificate fingerprint and signature validity, then seek independent context. Shared or stolen signing material does not by itself establish the same family, campaign or actor, nor benignity.',
      },
      {
        id: 's3m2q7',
        domain: 'Collection',
        prompt:
          'Which artifact offers the most specific build-environment pivot among these options, subject to corroboration?',
        choices: [
          'The compile timestamp showing the developer\'s working hours',
          'The PDB path revealing the developer\'s project directory',
          'The file size, which stays constant across a family\'s builds',
          'The number of imported functions in the import address table',
        ],
        answer: 1,
        explain:
          'A distinctive project path is more specific than size, timestamp or an import count in this comparison. It can still be copied or forged and does not prove the same author.',
      },
      {
        id: 's3m2q8',
        domain: 'Collection',
        prompt:
          'In the report, the named pipe format vc_pipe_%08x versus the contacted host update-svc-cdn.com feed which Diamond vertices respectively?',
        choices: [
          'Both feed Infrastructure, because a named pipe is a communication channel like the C2 domain',
          'The pipe format feeds Capability (an implant artifact); the C2 domain feeds Infrastructure',
          'Both feed Capability, because the domain is hardcoded inside the implant\'s configuration',
          'The pipe feeds Victim (it lives on the host); the domain feeds Adversary (who registered it)',
        ],
        answer: 1,
        explain:
          'A proprietary named-pipe format is an artifact of the malware itself (Capability); the C2 domain is Infrastructure. One sample populates multiple vertices.',
      },
      {
        id: 's3m2q9',
        domain: 'Collection',
        prompt:
          'The sample is digitally signed by "Bright Meridian Software Kft.", an unknown signer. The correct reading is:',
        choices: [
          'It is benign, because a CA validated the publisher before issuing the code-signing certificate',
          'Not benign by default: an unknown signer with a plausible name is a flag and a pivot, not a pass',
          'It is malicious by definition, because any signer missing from your allow-list used a stolen certificate',
          'Signing is irrelevant to analysis, because certificates carry no information worth pivoting on',
        ],
        answer: 1,
        explain:
          'Actors sign with stolen or purpose-registered certificates. "Signed" ≠ "safe"; treat the signer as another artifact to verify and pivot on (appeal-to-authority trap).',
      },
      {
        id: 's3m2q10',
        domain: 'Collection',
        prompt:
          'Before any public upload of this targeted implant, the safer FIRST step is:',
        choices: [
          'Upload it immediately to every multi-AV service, since more detections give the fastest family verdict',
          'Search the hash first, which exposes nothing; upload only if the gain outweighs tipping off the actor or leaking data',
          'Email the sample to the AV vendor, since private submissions never reach shared threat-intel feeds',
          'Post the SHA-256 on social media, so peers can confirm whether the same implant hit them as well',
        ],
        answer: 1,
        explain:
          'Hash lookups reveal nothing new to the actor; uploading the binary can signal discovery and expose sensitive embedded content. Search first, upload deliberately.',
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's3m3',
    sectionId: 's3',
    title: 'Infraestructura: DNS, WHOIS y certificados',
    minutes: 14,
    objectives: [
      'Pivotar con passive DNS, WHOIS y certificados TLS',
      'Reconocer pivotes ruidosos (shared hosting, CDNs, sinkholes)',
      'Leer el ciclo de vida de un dominio malicioso',
    ],
    blocks: [
      {
        t: 'p',
        md: 'La infraestructura es el vértice del diamante más **expuesto**: para operar, el adversario debe registrar dominios, alquilar servidores y servir certificados — todo deja registro público o semipúblico. Tres fuentes dominan el pivoteo:',
      },
      {
        t: 'list',
        items: [
          '**Passive DNS (pDNS)** — historial de resoluciones dominio↔IP recolectado por sensores globales. Responde: «¿a qué apuntó este dominio el año pasado?» y «¿qué más resolvió a esta IP?».',
          '**WHOIS / registro** — registrante, email, registrar, fechas de creación/expiración, nameservers. La privacidad lo oculta a menudo… pero el WHOIS **histórico** y los patrones de registro (mismo registrar+NS+fecha) siguen pivotando.',
          '**Certificados TLS** — fingerprint (SHA-1), subject, SANs, emisor, fechas. Los **Certificate Transparency logs** publican cada certificado emitido por una CA de confianza pública (los autofirmados no aparecen): descubren subdominios e infraestructura nueva en tiempo casi real. La reutilización de un certificado autofirmado entre servidores es un enlace fuerte.',
        ],
      },
      {
        t: 'callout',
        kind: 'example',
        title: 'Cadena de pivotes',
        md: 'Dominio de phishing → su IP de hosting (pDNS) → ¿qué otros dominios viven en esa IP? → uno comparte el **certificado TLS** del C2 conocido → WHOIS histórico del nuevo dominio → mismo email de registro `kazuo.tanji@...` → tres dominios más registrados con ese email. Seis activos nuevos partiendo de uno.',
      },
      { t: 'h', text: 'Pivotes ruidosos: cuándo NO seguir' },
      {
        t: 'table',
        headers: ['Pivote', 'Problema'],
        rows: [
          ['IP de shared hosting', 'Miles de dominios sin relación comparten la IP'],
          ['IP de CDN (Cloudflare, etc.)', 'La IP es del proveedor, no del actor'],
          ['Nameservers genéricos del registrar', 'Compartidos por millones de dominios'],
          ['IP de sinkhole', 'Dominios incautados de actores distintos apuntan ahí'],
          ['Certificados de CA gratuitas masivas', 'Emitidos a millones; solo el fingerprint exacto pivota'],
        ],
      },
      {
        t: 'callout',
        kind: 'warn',
        md: 'Regla del pivoteo: pregunta siempre **«¿cuántos inquilinos tiene este recurso?»**. Un recurso dedicado (VPS propio, cert autofirmado, email de registro) discrimina; un recurso compartido contamina tu grafo con miles de falsos vecinos.',
      },
      {
        t: 'p',
        md: 'Ciclo de vida típico de un dominio malicioso: **registro** (a menudo en lote, con patrones) → **aparcado/dormido** (días o meses para envejecer y evadir reputación por "edad") → **activación** (DNS apunta a infraestructura operativa) → **uso** → **quemado** (detectado/bloqueado) → abandono o reventa. Detectar el patrón de *registro en lote* permite bloquear dominios **antes** de su primer uso. Señales de cada fase: un dominio en los nameservers de parking del registrador que nunca ha resuelto a nada está **durmiente** (puede activarse algún día, pero nada dice cuándo); un registro **MX** configurado o un certificado recién emitido en Certificate Transparency para un nombre que aún no sirve contenido marcan infraestructura que se está **terminando**, a punto de activarse — el momento en que un bloqueo llega antes del primer uso; un dominio **quemado** (retirado y sin resolver desde entonces) ya está abandonado o revendido y no merece capacidad de bloqueo en vivo, como mucho un retro-hunt en tus logs.',
      },
      {
        t: 'check',
        q: {
          q: 'A suspect domain resolves to an IP. Passive DNS shows 14,000 other domains on that IP. Your next step:',
          choices: [
            'Add all 14,000 domains to the blocklist, since sharing an IP with the suspect domain implicates them',
            'Treat the IP as shared hosting, a noisy pivot, and pivot on dedicated features (cert, WHOIS, registration)',
            'Report all 14,000 domains to law enforcement as a single cluster operated by the same actor',
            'Conclude the suspect domain is benign, since malicious infrastructure never sits on shared hosting',
          ],
          answer: 1,
          explain:
            'Mass co-hosting means the IP discriminates nothing. Pivot on dedicated, actor-controlled features instead.',
        },
      },
      {
        t: 'video',
        title: 'Pivotar por la infraestructura: passive DNS, WHOIS y certificados',
        youtube: '69gfP6duB00',
        poster: 'videos/pivot-infra-poster.png',
        transcript: 'videos/pivot-infra-transcript.txt',
      },
      {
        t: 'callout',
        kind: 'story',
        title: '🎖️ Campaña',
        md: 'En el **Lab 3A: Pivot Hunt** recorrerás el grafo real de VELVET CICADA con un presupuesto limitado de consultas: cada pivote cuesta, igual que en producción. Encuentra los 4 activos del actor sin ahogarte en ruido.',
      },
    ],
    quiz: [
      {
        id: 's3m3q1',
        domain: 'Collection',
        prompt: 'Passive DNS answers which question?',
        choices: [
          'Who registered this domain, and which other domains share that registrant email?',
          'What did this domain historically resolve to, and what else resolved to this IP?',
          'What certificate does this server present, and which hosts reuse that fingerprint?',
          'What content does this URL serve today, and which files has it delivered to users?',
        ],
        answer: 1,
        explain:
          'pDNS is the historical record of domain↔IP resolutions seen by sensors — the backbone of infrastructure pivoting.',
      },
      {
        id: 's3m3q2',
        domain: 'Collection',
        prompt:
          'WHOIS privacy protection hides registrant details. Which technique can still link domains to a common operator?',
        choices: [
          'None, since privacy protection removes every registration field and the WHOIS pivot ends there',
          'Historical WHOIS plus registration patterns (registrar, nameservers, creation timing, naming)',
          'Pinging each domain and comparing response latency to infer that they share physical hosting',
          'Comparing the domains\' Alexa or Tranco ranks to find ones with similar traffic profiles',
        ],
        answer: 1,
        explain:
          'Pre-privacy historical records and behavioral registration patterns survive WHOIS privacy.',
      },
      {
        id: 's3m3q3',
        domain: 'Collection',
        prompt: 'Certificate Transparency logs are valuable to CTI because they:',
        choices: [
          'Hide pending certificate requests from adversaries until the CA has validated the domain owner',
          'Publish certificates issued by public CAs, exposing new domains and subdomains as infrastructure is stood up',
          'Block invalid or self-signed certificates automatically in the browser before a connection completes',
          'Record the full TLS sessions of each server, so analysts can decrypt past C2 traffic retrospectively',
        ],
        answer: 1,
        explain:
          'CT logs are an append-only public record of certificate issuance — near-real-time discovery of adversary (and your own) infrastructure.',
      },
      {
        id: 's3m3q4',
        domain: 'Collection',
        prompt: 'Which is the STRONGEST infrastructure pivot?',
        choices: [
          'Two domains resolving to the same shared CDN edge IP address on one day',
          'Two servers presenting the same self-signed TLS certificate fingerprint',
          'Two domains using the registrar\'s default nameservers and the same TLD',
          'Two domains registered under .com within the same calendar month',
        ],
        answer: 1,
        explain:
          'A reused self-signed certificate is actor-controlled, rare material. CDN IPs and default nameservers are shared by unrelated tenants.',
      },
      {
        id: 's3m3q5',
        domain: 'Collection',
        prompt:
          'Domains registered in a batch, parked for weeks, then activated shortly before a phishing wave illustrate:',
        choices: [
          'The malicious domain lifecycle — and an opportunity to detect/block before first use',
          'Normal CDN provisioning, where edge domains are pre-registered before traffic shifts',
          'Certificate Transparency at work, since new certificates expose domains before use',
          'DNS load balancing, where idle domains are kept in reserve and rotated in under load',
        ],
        answer: 0,
        explain:
          'Register → age/park → activate → use → burn. Registration-pattern monitoring enables pre-emptive blocking.',
      },
      {
        id: 's3m3q6',
        domain: 'Collection',
        prompt:
          'An IP previously hosted a C2 four years ago. Today it belongs to a cloud provider\'s recycled pool. Treating current tenants as malicious is an error of:',
        choices: [
          'Timeliness/context — infrastructure changes hands, so old resolutions need a time window',
          'Fuzzy hashing — similar resolution histories were treated as the same infrastructure',
          'Certificate validation — the tenant\'s certificate was trusted without checking its chain',
          'Kill chain mapping — a delivery-phase indicator was applied to the C2 phase instead',
        ],
        answer: 0,
        explain:
          'pDNS history requires time-awareness: IPs and domains are recycled. Indicator aging matters (see S3M5).',
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's3m4',
    sectionId: 's3',
    title: 'OSINT, TLP y comunidades de compartición',
    minutes: 14,
    objectives: [
      'Aprovechar OSINT y reporting de vendors sin heredar sus sesgos',
      'Leer registros públicos (WHOIS, pDNS) separando señal de ruido',
      'Distinguir colección pasiva de activa y proteger tu OPSEC',
      'Aplicar el Traffic Light Protocol (TLP 2.0) correctamente',
      'Conocer ISACs, CERTs y comunidades de confianza',
    ],
    blocks: [
      {
        t: 'p',
        md: 'El ecosistema público de CTI es enorme: informes de vendors, blogs de investigadores, repositorios de reglas, registros públicos, redes sociales. Es colección legítima y barata — con dos salvedades: **sesgo de visibilidad** (cada vendor ve solo lo que sus clientes sufren) y **OPSEC** (tu actividad de colección también es observable).',
      },
      { t: 'h', text: 'Leer registros públicos sin quemarse' },
      {
        t: 'p',
        md: 'En S3M3 aprendiste *a dónde* pivotar. Aquí, a **leer la fuente pública tal cual llega** — porque casi nunca llega limpia. Este es el registro del dominio de phishing de la campaña, más su historia en passive DNS:',
      },
      {
        t: 'code',
        lang: 'text',
        title: 'WHOIS + passive DNS del dominio de phishing (ficticio)',
        text: `$ whois cdn-sync-status.example

Domain Name: CDN-SYNC-STATUS.EXAMPLE
Creation Date: 2026-02-27T14:03:11Z
Updated Date: 2026-02-27T14:03:11Z
Registry Expiry Date: 2027-02-27T14:03:11Z
Registrar: NameFlow LLC (IANA ID 9999)
Registrant Organization: Privacy Guard Services
Registrant Email: proxy-7f3a21@privacyguard.example
Name Server: NS1.FASTPARK-DNS.EXAMPLE
Name Server: NS2.FASTPARK-DNS.EXAMPLE

$ pdns lookup cdn-sync-status.example

first_seen           last_seen            type  rdata
2026-02-27 14:22:08  2026-03-01 09:40:51  A     203.0.113.27
2026-03-01 10:02:13  2026-04-18 11:31:55  A     198.51.100.84`,
      },
      {
        t: 'p',
        md: 'Lectura de analista: el **privacy proxy** mata el email como pivote — ruido, no lo persigas. Pero queda señal: la **Creation Date** (dominio de 3 días cuando llegó el primer phishing → registrado *para* esta operación, no comprometido), el par **registrar + nameservers de parking** (si el actor registra en lote, ese patrón se repite en sus otros dominios), y el pDNS muestra el **re-hosting** del 1 de marzo — la primera IP se quemó y migraron. Todo esto lo obtuviste **sin tocar el dominio**: datos ya recolectados por terceros.',
      },
      {
        t: 'p',
        md: 'Esa es la distinción que protege tu investigación: colección **pasiva** (pDNS, Certificate Transparency, caches históricos de WHOIS — lees observaciones de terceros; el actor no puede verte) frente a **activa** (resolver el dominio, visitar el panel, escanear el host — generas tráfico que aterriza en *sus* logs). Regla operativa: **agota lo pasivo primero**; lo activo, solo desde infraestructura de **managed attribution** (entornos desechables sin huella corporativa) y solo cuando el valor esperado justifique arriesgarte a avisar al actor.',
      },
      {
        t: 'check',
        q: {
          q: 'Querying passive DNS history for an adversary domain differs from browsing the domain yourself in that:',
          choices: [
            'Passive DNS is less accurate than browsing, so it should only be used once the site has gone offline',
            'Passive DNS replays data third parties already collected, so the actor cannot see it; browsing hits their logs',
            'Browsing over HTTPS hides the visit from the actor\'s logs, so both methods carry the same exposure',
            'There is no practical difference, since both are public lookups that any internet user can perform',
          ],
          answer: 1,
          explain:
            'Exhaust passive sources first. Active collection is observable and belongs in managed-attribution environments, only when justified.',
        },
      },
      {
        t: 'callout',
        kind: 'warn',
        title: 'OPSEC de colección',
        md: 'No navegues infraestructura adversaria desde la red corporativa: usa entornos aislados y no atribuibles. No consultes en servicios públicos datos que delaten tu investigación (subidas de muestras dirigidas, búsquedas con nombres internos). El adversario también lee los logs de *sus* servidores.',
      },
      { t: 'h', text: 'Traffic Light Protocol (TLP 2.0)' },
      {
        t: 'table',
        headers: ['Marca', 'Quién puede recibirlo'],
        rows: [
          ['TLP:RED', 'Solo los participantes nombrados — ojos concretos, no organizaciones'],
          ['TLP:AMBER', 'Tu organización y sus clientes con necesidad de saber'],
          ['TLP:AMBER+STRICT', 'Solo tu organización — sin clientes'],
          ['TLP:GREEN', 'La comunidad — peers y organizaciones del sector, no público'],
          ['TLP:CLEAR', 'Sin restricción — publicable (en TLP 2.0 sustituyó a TLP:WHITE)'],
        ],
      },
      {
        t: 'callout',
        kind: 'exam',
        title: 'Nota de examen',
        md: 'TLP marca **a quién puedes redistribuir**, no la sensibilidad técnica. AMBER+STRICT (introducido en TLP 2.0) corta la cadena en tu organización, y TLP:CLEAR es el nombre que TLP 2.0 dio a la antigua TLP:WHITE. RED limita a *personas*, no a empresas. Violar TLP destruye la confianza que sostiene la compartición.',
      },
      {
        t: 'callout',
        kind: 'example',
        title: 'Anatomía de un fumble TLP',
        md: 'Un analista recibe de su ISAC un informe **TLP:AMBER** con C2 activos de una campaña en curso y reenvía «solo los IOCs» a una lista de correo abierta, «para proteger a todos». El actor — suscrito a esa lista con un alias, porque él también hace OSINT — rota toda su infraestructura en horas. Resultado: las víctimas aún no notificadas pierden su ventana de detección, el ISAC abre investigación por la fuga, y la organización del analista queda fuera de los intercambios sensibles durante meses. **Compartir más rápido no siempre protege más**: el marking es el juicio del productor sobre quién puede saberlo *sin coste operacional* — y los IOCs extraídos heredan la marca del informe.',
      },
      {
        t: 'p',
        md: 'Las **comunidades de compartición** multiplican tu colección: **ISACs/ISAOs** sectoriales (aviación, finanzas, energía…), **CERTs/CSIRTs** nacionales, grupos de confianza informales y programas de intercambio con peers. La regla de oro es la reciprocidad: quien solo consume acaba fuera.',
      },
      {
        t: 'video',
        title: 'TLP: con quién puedes compartir un informe de inteligencia',
        youtube: 'mHSJuJ_reKE',
        poster: 'videos/tlp-comunidades-poster.png',
        transcript: 'videos/tlp-comunidades-transcript.txt',
      },
      {
        t: 'p',
        md: 'Al consumir informes de vendors: extrae los **TTPs y la lógica analítica**, no solo los IOCs del apéndice. Pregunta siempre: ¿qué visibilidad tiene este vendor? ¿qué no puede ver? ¿sus conclusiones siguen su evidencia? Un informe es una *fuente* que se evalúa, no una verdad que se copia.',
      },
      {
        t: 'check',
        q: {
          q: 'A partner shares a report marked TLP:AMBER. You may share it with:',
          choices: [
            'Anyone, since AMBER only marks it as unverified',
            'Your organization and your clients who need to know',
            'Sector peers in your ISAC, but not your clients',
            'Only the named individuals in the original exchange',
          ],
          answer: 1,
          explain:
            'AMBER permits sharing within your organization and with clients on a need-to-know basis. AMBER+STRICT would exclude clients.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'Why should vendor reporting be weighed against the vendor\'s visibility?',
          choices: [
            'Vendors routinely exaggerate threats to sell their products, so their reports should be discounted',
            'Each vendor only observes activity affecting its own customer base — a structural sampling bias',
            'Vendor reports are TLP:RED by default, so their visibility limits who may read the findings',
            'Vendors cannot analyze malware themselves and rely on public sandboxes for all their findings',
          ],
          answer: 1,
          explain:
            'Visibility bias: conclusions like "this actor only targets sector X" may just reflect who the vendor\'s customers are.',
        },
      },
    ],
    quiz: [
      {
        id: 's3m4q1',
        domain: 'Collection',
        prompt: 'TLP:RED information may be shared with:',
        choices: [
          'Your whole organization, on a need-to-know basis',
          'Only the specific named participants who received it',
          'Sector peers in your ISAC or a trusted sharing group',
          'Your organization and any clients bound by an NDA',
        ],
        choiceExplanations: [
          "Organization-wide circulation expands the audience beyond the participants.",
          "Keep RED within the original exchange. Check the recipient boundary before forwarding.",
          "Membership in the same sector does not put peers in that exchange.",
          "A client relationship grants no onward sharing rights under RED.",
        ],
        answer: 1,
        explain:
          'RED restricts to the exact individuals in the exchange — not their organizations.',
      },
      {
        id: 's3m4q2',
        domain: 'Collection',
        prompt: 'What did TLP 2.0 add over the previous version?',
        choices: [
          'TLP:BLACK for classified government material, and GREEN was renamed COMMUNITY',
          'TLP:AMBER+STRICT (recipient organization only, no clients), and WHITE was renamed CLEAR',
          'Mandatory encryption for AMBER and RED material, and CLEAR was split into WHITE and PUBLIC',
          'A 24-hour embargo on RED material, and AMBER was extended to cover sector peers',
        ],
        choiceExplanations: [
          "BLACK is outside the FIRST set of labels.",
          "AMBER+STRICT limits sharing to the recipient organization. Compare that boundary with ordinary AMBER.",
          "The marking specifies who may receive information. Encryption policy is a separate control.",
          "RED has an audience restriction. Waiting a day gives no permission to redistribute.",
        ],
        answer: 1,
        explain:
          'TLP 2.0 (FIRST) introduced AMBER+STRICT and renamed WHITE→CLEAR.',
      },
      {
        id: 's3m4q3',
        domain: 'Collection',
        prompt:
          'Browsing an active adversary C2 panel from your corporate IP range is dangerous because:',
        choices: [
          'It is illegal in every jurisdiction, so any evidence collected cannot be used in any proceeding',
          'The adversary can observe the visit in server logs, revealing your investigation and organization',
          'The panel can saturate the corporate link, degrading bandwidth for business-critical traffic',
          'Browsers cannot render C2 panels safely, so the page will crash the analyst\'s workstation',
        ],
        answer: 1,
        explain:
          'Collection OPSEC: adversaries watch their own infrastructure logs. Use isolated, non-attributable environments.',
      },
      {
        choiceExplanations: [
          "A member benefit could include a tool discount. That would be incidental to the community's information-sharing role.",
          "Sector peers can exchange relevant observations under agreed handling rules. Shared operating conditions make those lessons useful.",
          "An association may relay a government assessment. It does not thereby gain authority to speak for that government.",
          "A member might separately buy technical services. The core activity is exchange of information among peers.",
        ],
        id: 's3m4q4',
        domain: 'Collection',
        prompt: 'Sector ISACs primarily provide:',
        choices: [
          'Free EDR licenses and managed detection for member organizations in the sector',
          'Trusted intra-sector sharing of threat activity, indicators and best practices',
          'Official government attribution statements on the actors targeting the sector',
          'Penetration testing and red-team services priced for member organizations',
        ],
        answer: 1,
        explain:
          'Information Sharing and Analysis Centers organize trusted exchange among organizations facing similar threats.',
      },
      {
        id: 's3m4q5',
        domain: 'Collection',
        prompt:
          'The MOST durable value to extract from a vendor campaign report is:',
        choices: [
          'The IOC appendix, loaded into blocklists so detections start immediately',
          'The documented TTPs and analytic reasoning, mapped to your own environment',
          'The actor\'s codename, used to correlate the report with other vendors\' reports',
          'The executive summary, which states the vendor\'s attribution and its confidence',
        ],
        answer: 1,
        explain:
          'IOCs age in days; TTP knowledge and analytic logic persist (Pyramid of Pain). Codenames are labels, not analysis.',
      },
      {
        choiceExplanations: [
          "Reading frequently may build knowledge. Moderating a trusted group also requires demonstrated stewardship and contribution.",
          "Repeated one-way participation can erode trust and reduce informal sharing. Specific access decisions depend on the group's rules.",
          "Some public channels allow unrestricted reading. A reciprocal community can instead condition access on sustained participation.",
          "Peers might offer support to a newcomer. The repeated pattern in the question makes continued preferential attention less plausible.",
        ],
        id: 's3m4q6',
        domain: 'Collection',
        prompt:
          'A peer consistently consumes shared intel but never contributes. The likely long-term outcome in trust groups is:',
        choices: [
          'Promotion to moderator, since heavy readers know the material best',
          'Reduced access — reciprocity sustains sharing communities',
          'Nothing changes, because sharing in trust groups is unconditional',
          'More data is sent to them, to encourage future contributions',
        ],
        answer: 1,
        explain:
          'Trust communities run on reciprocity and demonstrated handling discipline; pure consumers lose access.',
      },
      {
        id: 's3m4q7',
        domain: 'Collection',
        prompt:
          'A phishing domain\'s WHOIS shows a privacy-proxy registrant. Which pivots REMAIN useful?',
        choices: [
          'None, since the privacy proxy replaces every registration field with the provider\'s own details',
          'Creation date, registrar, and nameserver pattern: batch-registered domains tend to repeat them',
          'Only the proxy service\'s contact email, which is unique per customer and links all their domains',
          'Only the registry expiry date, since actors renew all their domains on the same anniversary',
        ],
        answer: 1,
        explain:
          'The proxy kills the registrant-email pivot, but registration timing and the registrar/NS combination still profile the actor\'s procurement pattern.',
      },
      {
        id: 's3m4q8',
        domain: 'Collection',
        prompt:
          'A domain was registered three days before it delivered phishing against your organization. The strongest inference is:',
        choices: [
          'It was compromised from a legitimate owner, since brand-new domains cannot pass reputation checks',
          'It was purpose-registered for this operation — typical single-use attack infrastructure',
          'The registrar is complicit, since it let a phishing domain be registered and used so quickly',
          'The campaign has run for years and only now rotated onto this freshly registered domain',
        ],
        answer: 1,
        explain:
          'Short registration-to-use intervals indicate purpose-built, disposable infrastructure rather than a compromised legitimate site.',
      },
      {
        id: 's3m4q9',
        domain: 'Collection',
        prompt:
          'An analyst extracts "just the IOCs" from a TLP:AMBER ISAC report and posts them to an open mailing list. Beyond the trust breach, the operational risk is:',
        choices: [
          'None, because IOCs extracted from a report are not covered by its marking and may be shared freely',
          'The adversary, also watching open sources, learns it is detected and rotates infrastructure before all victims are warned',
          'The mailing list\'s spam filters flag the post, so the IOCs never reach the defenders who need them',
          'The IOCs expire sooner once public, because feeds automatically age out anything seen on open lists',
        ],
        answer: 1,
        explain:
          'Derived content inherits the marking. Premature publication tips off the actor and burns the detection window for everyone else.',
      },
      {
        id: 's3m4q10',
        domain: 'Collection',
        prompt: 'The correct OPSEC sequence when investigating live adversary infrastructure is:',
        choices: [
          'Browse it at once from the corporate network to confirm it is live, then pivot on pDNS, CT and WHOIS records',
          'Exhaust passive sources (pDNS, CT logs, cached WHOIS) first; touch it only from managed-attribution infrastructure when justified',
          'Scan it aggressively from a cloud VM to capture banners and paths before the actor takes it down for good',
          'Upload all related samples to public sandboxes first, so their detonations reveal which servers are still live',
        ],
        answer: 1,
        explain:
          'Passive first, active last and unattributable. Active contact and targeted public uploads can reveal your investigation to the actor.',
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's3m5',
    sectionId: 's3',
    title: 'IOCs, STIX/TAXII y YARA',
    minutes: 13,
    objectives: [
      'Gestionar el ciclo de vida de los indicadores con contexto',
      'Diferenciar STIX (lenguaje) de TAXII (transporte)',
      'Leer y razonar la anatomía de una regla YARA',
    ],
    blocks: [
      {
        t: 'p',
        md: 'Un **IOC (Indicator of Compromise)** es un dato observable asociado a actividad maliciosa: hash, dominio, IP, ruta, mutex, patrón. Un IOC **sin contexto** (¿de qué actor? ¿qué fase? ¿desde cuándo? ¿qué confianza?) es casi ruido: no sabes qué hacer cuando dispara.',
      },
      {
        t: 'p',
        md: 'Los indicadores tienen **ciclo de vida**: se crean (de un incidente o informe), se despliegan (bloqueo/detección), **envejecen** (una dirección puede cambiar de titular y un hash puede perder relevancia aunque su valor siga siendo el mismo) y se **retiran**. Desplegar sin retirar produce blocklists de 500k entradas que bloquean clínicas y colegios que heredaron IPs viejas.',
      },
      { t: 'h', text: 'STIX y TAXII' },
      {
        t: 'p',
        md: '**STIX (Structured Threat Information eXpression)** es el **lenguaje**: objetos JSON estandarizados — `indicator`, `malware`, `threat-actor`, `campaign`, `attack-pattern`, `relationship`… — que expresan inteligencia **con contexto y relaciones**. **TAXII** es el **protocolo de intercambio**. En TAXII 2.1 un cliente puede pedir objetos de una colección. La norma presenta la idea de canales de suscripción, pero deja sus operaciones para una versión futura. Memoriza: *STIX describe, TAXII transporta*.',
      },
      {
        t: 'callout',
        kind: 'example',
        md: 'En STIX: un objeto `indicator` (patrón de un dominio del actor) se conecta vía `relationship` («indicates») con un objeto `malware` (el loader); a su vez, un `intrusion-set` (VELVET CICADA) se conecta con ese malware mediante otra `relationship` («uses»). Si varios grupos usan el mismo programa, esas dos relaciones no bastan para identificar al responsable. Busca qué afirma cada enlace y con qué evidencia.',
      },
      { t: 'h', text: 'Un indicador que llega: ¿ingerir?' },
      {
        t: 'p',
        md: 'Imagina que es el **2 de julio de 2026**. Tu plataforma de inteligencia (TIP) recibe un indicador de una asociación sectorial (ISAC) a través de una colección TAXII. ¿Lo usarías hoy? Compara la fecha del caso con la vigencia, identifica la fuente y revisa los límites de difusión. El ejemplo muestra solo el indicador. La identidad ficticia y la definición de marcado se referencian por su identificador.',
      },
      {
        t: 'code',
        lang: 'json',
        title: 'Indicador STIX 2.1 entrante desde un ISAC (ficticio)',
        text: `{
  "type": "indicator",
  "spec_version": "2.1",
  "id": "indicator--7c1e0a44-2b9f-4d18-a6e3-7d7aeb200052",
  "created": "2026-03-11T08:00:00.000Z",
  "modified": "2026-03-11T08:00:00.000Z",
  "created_by_ref": "identity--f74ff403-172b-4702-bfa3-53c24cef1761",
  "name": "GLASS VIPER phishing domain",
  "pattern_type": "stix",
  "pattern": "[domain-name:value = 'cdn-sync-status.example']",
  "valid_from": "2026-03-11T00:00:00Z",
  "valid_until": "2026-06-25T00:00:00Z",
  "confidence": 70,
  "object_marking_refs": ["marking-definition--939a9414-2ddd-4d32-a0cd-375ea402b003"]
}`,
      },
      {
        t: 'p',
        md: '**Recibir y usar son decisiones distintas.** El emisor dejó de considerar válido el indicador el 25 de junio (`valid_until`). Aún puede servir para interpretar registros históricos. Si tienes observaciones posteriores, conserva el original y documenta tu propia evaluación con fechas y fuentes. Al agrupar duplicados, comprueba si son observaciones independientes o dos copias del mismo informe.\n\n**¿Quién lo afirma y con qué confianza?** `created_by_ref` remite al creador. El 70 de `confidence` expresa su confianza en el dato en una escala de 0 a 100. No significa que el 70 % de las coincidencias sean incidentes. Tanto `confidence` como `valid_until` son opcionales en STIX 2.1. Si faltan, haz explícito qué queda por comprobar.\n\n**¿Con quién puedes compartirlo?** La referencia de `object_marking_refs` corresponde a TLP:AMBER+STRICT. La información se limita a personas de tu organización que necesitan conocerla. Poder leer la colección no te autoriza a reenviar su contenido a un cliente.',
      },
      {
        t: 'check',
        q: {
          q: 'The incoming indicator\'s valid_until (2026-06-25) is already in the past. The BEST action is:',
          choices: [
            'Push it to live blocklists anyway, since the issuer\'s expiry date is advisory and rarely accurate',
            'Use it to retro-hunt historical logs rather than live-block, unless you re-validate it is still actor-controlled',
            'Delete it and stop trusting the source, since publishing expired indicators shows poor quality',
            'Extend valid_until yourself to next year, so the TIP keeps the indicator active in every control',
          ],
          answer: 1,
          explain:
            'An expired indicator is best for retro-hunting; live-blocking a recycled domain harms whoever inherited it. Re-validate before reactivating — never silently extend someone else\'s expiry.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'Your TIP polled a collection on the ISAC server to obtain this object. The polling/transport is provided by ___ and the object\'s structure by ___.',
          choices: [
            'STIX ; TAXII',
            'TAXII ; STIX',
            'TLP ; STIX',
            'YARA ; TAXII',
          ],
          answer: 1,
          explain:
            'The TIP uses TAXII to request objects from the collection. Open one of the returned objects and the properties and relationships you read are defined by STIX.',
        },
      },
      {
        t: 'video',
        title: '¿Bloqueo este dominio? Indicadores, STIX y TAXII',
        youtube: 'jNqhrLgGFmY',
        poster: 'videos/stix-isac-poster.png',
        transcript: 'videos/stix-isac-transcript.txt',
      },
      { t: 'h', text: 'YARA en 60 segundos' },
      {
        t: 'p',
        md: '**YARA** describe ficheros (y memoria) mediante patrones. Anatomía: bloque `meta` (documentación), bloque `strings` (texto, hex, regex) y bloque `condition` (lógica booleana: `2 of them`, `all of them`, tamaños, offsets).',
      },
      {
        t: 'callout',
        kind: 'tip',
        title: 'El arte de la condición',
        md: 'Justifica las cadenas, su combinación y la cobertura buscada. Un único patrón muy específico puede servir para una muestra; un umbral como `2 of ($a,$b,$c)` puede servir para un corpus concreto, pero no es una receta universal. Dos cadenas comunes también producen falsos positivos. El **Lab 3B: YARA Forge** es una simulación por etiquetas, sin compilación ni ejecución real; la ampliación de esta lección añade escritura libre y un corpus inerte verificable con YARA real.',
      },
      {
        t: 'check',
        q: {
          q: 'Which statement is correct?',
          choices: [
            'TAXII is the language for expressing threat information; STIX is the protocol for exchanging it',
            'STIX is the language for expressing threat information; TAXII is the protocol for exchanging it',
            'STIX is a format that only carries file hashes; TAXII adds the context needed to make them useful',
            'TAXII is a sharing protocol that replaces TLP, since its access controls define who may read data',
          ],
          answer: 1,
          explain:
            'STIX describes objects and their relationships. TAXII 2.1 defines how clients exchange those objects through collections.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'A YARA rule with condition "any of them" over three strings, one of which is "Mozilla/5.0", risks:',
          choices: [
            'Missing every variant, because "any" requires all strings to match',
            'False positives on benign files containing the common string',
            'Slow scans that overload the TAXII server distributing the rule',
            'Nothing serious, since more matches simply mean better coverage',
          ],
          answer: 1,
          explain:
            'Common strings + permissive conditions = false positives. Require combinations of rare, independent strings.',
        },
      },
    ],
    quiz: [
      {
        id: 's3m5q1',
        reviewTarget: { block: 5, label: 'Contexto y procedencia' },
        domain: 'Collection',
        prompt: 'What turns a bare indicator into a USEFUL indicator?',
        choices: [
          'Distribution: uploading it to more feeds so more partners can block it right away',
          'Context: associated actor/campaign, kill chain phase, first/last seen, confidence',
          'Normalization: converting it to uppercase and a consistent defanged format',
          'Hashing: replacing the raw value with its SHA-256 so it can be shared safely',
        ],
        answer: 1,
        choiceExplanations: [
          'Wider circulation can help partners learn about a finding. Ten copies of a claim still leave its origin and reliability unresolved.',
          'Dates, provenance and confidence help the reader judge relevance. An assessed campaign link can add meaning even when the actor is unknown.',
          'Consistent formatting can help a system compare records. It cannot tell the analyst when the underlying observation occurred.',
          'A digest may help compare data for equality. It conveys no assessment of the observation and grants no permission to share it.',
        ],
        explain:
          'Imagine two reports containing the same value. One describes a confirmed incident yesterday and the other quotes an unverified claim from years ago. Which details change your interpretation?',
      },
      {
        id: 's3m5q2',
        reviewTarget: { block: 2, label: 'Dirección de las relaciones' },
        domain: 'Collection',
        prompt: 'In STIX, relationships between objects (e.g., indicator "indicates" malware) exist so that:',
        choices: [
          'Bundles compress better, since related objects can share common property values on disk',
          'Context and analytic links travel with the data instead of being lost in flat lists',
          'TAXII servers can bill and rate-limit clients per relationship they download',
          'Indicators expire automatically when the malware they indicate is retired',
        ],
        answer: 1,
        choiceExplanations: [
          'Compression concerns how many bytes the bundle occupies. An uncompressed document still needs to say what connects its objects.',
          'The relationship type gives meaning to the link and the source and target establish direction. A recipient can reconstruct the stated claim.',
          'Service quotas could limit how many objects a client retrieves. Those limits belong to the service, while the link has meaning even offline.',
          'A link can prompt review when a related assessment changes. It does not copy an expiry date into another object.',
        ],
        explain:
          'Try reading two object names without the verb between them. The reader needs to distinguish an indicator that suggests a connection from a group reported to use a tool.',
      },
      {
        id: 's3m5q3',
        reviewTarget: { block: 5, label: 'Retirada y valor histórico' },
        domain: 'Collection',
        prompt: 'Why must indicator lifecycles include RETIREMENT?',
        choices: [
          'Storage is expensive, and TIP licensing is usually priced by the number of active indicators held',
          'Infrastructure is recycled and hashes go stale; old indicators hit innocent current owners as false positives',
          'Regulations such as GDPR require indicators to be deleted seven days after they were first observed',
          'Retired indicators are converted into YARA rules, which is how detections move from network to host',
        ],
        answer: 1,
        choiceExplanations: [
          'Storage and licensing costs vary. A free system would face the same risk of acting on an outdated association.',
          'An address reassigned to a new owner may generate a false alarm. A file digest stays the same for identical bytes, but its relevance to current decisions can fade.',
          'Where personal data rules apply, retention depends on the purpose and applicable requirements. The GDPR storage limitation principle sets no universal seven-day timer.',
          'A change in status is a decision about continued use. It does not transform an old observation into a rule for another system.',
        ],
        explain:
          'Retirement ends routine reliance on a finding. An analyst can still need the old observation to explain a past decision, subject to retention policy.',
      },
      {
        id: 's3m5q4',
        domain: 'Collection',
        prompt: 'The three sections of a typical YARA rule are:',
        choices: [
          'header, body, footer',
          'meta, strings, condition',
          'import, export, main',
          'tactic, technique, procedure',
        ],
        answer: 1,
        explain:
          'meta documents, strings define patterns, condition sets the boolean logic for a match.',
      },
      {
        id: 's3m5q5',
        domain: 'Collection',
        prompt:
          'In a test corpus, every target sample contains at least two of three rare, independent strings, and no benign control contains more than one. Which YARA condition best fits that evidence?',
        choices: [
          'any of them, over the three rare strings plus two common library names',
          '2 of ($rare1,$rare2,$rare3), requiring two of the three rare strings',
          'filesize < 2MB, since every target sample falls within that size range',
          'all of them, requiring every rare string to be present in each sample',
        ],
        answer: 1,
        explain:
          'Two of three matches every target (each has at least two) and excludes every control (each has at most one). Adding common library strings to "any of them" fires on benign files, "all of them" misses targets that lack one string, and file size alone does not separate targets from controls. This is not a universal recipe; re-test against new variants and benign controls.',
      },
      {
        id: 's3m5q6',
        reviewTarget: { block: 2, label: 'Colecciones TAXII' },
        domain: 'Collection',
        prompt: 'A TAXII "collection" is:',
        choices: [
          'A versioned set of YARA rules that a server compiles and pushes to sensors',
          'A logical repository of STIX content that clients can poll/query from a server',
          'A list of TLP markings that define which clients may read a given object',
          'A sandbox feature that groups detonation results by malware family on a server',
        ],
        answer: 1,
        choiceExplanations: [
          'A collection can hold different kinds of intelligence. The server has no obligation to compile the contents or deploy them to devices.',
          'A client with read access can request objects from a named repository through the server. Its permissions may differ between collections.',
          'A sharing label can limit redistribution of a retrieved object. The server separately decides whether the client can read a collection.',
          'Grouping results by family could be a useful view in an analysis product. A collection can serve unrelated objects from several sources.',
        ],
        explain:
          'STIX describes the information being shared. TAXII 2.1 defines how to request objects from a collection. It discusses channels as a concept but leaves their operations to a future version.',
      },
      {
        id: 's3m5q7',
        reviewTarget: { block: 5, label: 'Recepción y uso del dato' },
        domain: 'Collection',
        prompt:
          'Which incoming item is READY for ingestion, and what is the hidden cost of the other?',
        choices: [
          'The bare SHA-256 is ready, since hashes never go stale; the STIX indicator is too heavy for the TIP to parse',
          'The STIX indicator with pattern, valid_until, confidence and source is ready; the bare hash costs SOC time to contextualize',
          'Both are equally ready, since the TIP enriches any indicator automatically and expires it on a default timer',
          'Neither is ready until converted to YARA, since TIPs cannot act on hashes or STIX patterns directly',
        ],
        answer: 1,
        choiceExplanations: [
          'A digest remains stable for unchanged bytes, but someone must still discover why the file mattered and when its relevance should be reviewed.',
          'The structured report supplies the claim, its source, an assessment and a review boundary. Those details save work even when the record is already historical.',
          'A default lifetime is a local assumption. Automatic enrichment cannot guarantee recovery of the original assessment or its intended scope.',
          'Importing an intelligence record and authoring a detection rule are separate activities. A platform can store context without compiling anything.',
        ],
        explain:
          'Here ready means ready for intake and review. Before using the information, check its validity and handling restrictions. STIX 2.1 permits an indicator without valid_until or confidence.',
      },
      {
        id: 's3m5q8',
        reviewTarget: { block: 5, label: 'Vigencia y revisión local' },
        domain: 'Collection',
        prompt:
          'A partner indicator\'s valid_until expired, but your incident shows the domain is STILL beaconing today. You should:',
        choices: [
          'Trust the partner\'s expiry and drop the indicator, since the issuer knows the state of its infrastructure best',
          'Re-validate against your own evidence and, since it is active, keep it in YOUR tracking with fresh dates',
          'Do nothing, because only the partner who owns the indicator may change its validity window',
          'Block every domain the partner has ever shared, since this one proved to outlive its expiry date',
        ],
        answer: 1,
        choiceExplanations: [
          'The stated end time tells you when the issuer ceased to consider the indicator valid. It cannot establish that all related activity stopped.',
          'A separate local assessment can reflect fresh evidence. Preserve the source reference so another analyst can explain why the dates differ.',
          'Only the creator should issue a revised version of the original STIX object. That still leaves you free to document an independent assessment.',
          'One discrepancy calls for a review of this case. It supplies no evidence about unrelated items from the same partner.',
        ],
        explain:
          'Keep the dated partner assessment intact. The observation made today is new evidence, so record who reviewed it, what it shows and when the local conclusion should be checked again.',
      },
      {
        id: 's3m5q9',
        reviewTarget: { block: 5, label: 'Fuentes y duplicados' },
        domain: 'Collection',
        prompt:
          'The partner feed and your internal telemetry both carry update-svc-cdn.com. Correct handling on ingestion is:',
        choices: [
          'Store both as separate indicators, so alerts fire twice and confirm each hit independently',
          'Merge them into one tracked indicator, keeping the strongest context and both source references',
          'Keep only the partner\'s copy, because an external ISAC source is more authoritative than your own',
          'Keep only the internal copy, because your own telemetry outranks anything a partner sends',
        ],
        answer: 1,
        choiceExplanations: [
          'Two alerts for one observation can inflate the apparent weight of the evidence. Keep separate sightings when there really were two events.',
          'One local entry can point to both originals and preserve disagreements about dates or confidence. Retain the source objects for comparison.',
          'The partner may see a broader pattern, but keeping only that account loses the timing and scope of events observed locally.',
          'Internal records anchor the local timeline. Discarding the other report would lose the wider context and its sharing restrictions.',
        ],
        explain:
          'Count observations separately from copies. A partner report may repeat your own information. Check dates and origin before treating agreement as independent support.',
      },
      {
        id: 's3m5q10',
        reviewTarget: { block: 2, label: 'Alcance de una asociación' },
        domain: 'Collection',
        prompt:
          'At ingestion, which STIX construct answers "whose activity is this indicator part of?"',
        choices: [
          'The pattern field, which encodes the observable the indicator matches',
          'A relationship object linking the indicator to a malware/intrusion-set',
          'The valid_from timestamp, which marks when the activity was first seen',
          'The TLP marking, which records which organization produced the object',
        ],
        answer: 1,
        choiceExplanations: [
          'A pattern specifies what would match the indicator. A match can support several competing explanations about the people involved.',
          'The relationship expresses an assessed association. Check its target and supporting evidence before naming a group, especially when software is shared.',
          'The start of validity records when the issuer considers an indicator applicable. A first observation can predate that decision and neither date names an actor.',
          'TLP concerns who may receive information. The creator reference identifies the author of the object, who may be reporting on a different organisation.',
        ],
        explain:
          'Follow the typed link to the activity being described. An indicator can point directly to an intrusion set. A link to software alone leaves open which of several users was responsible.',
      },
    ],
  },
];
