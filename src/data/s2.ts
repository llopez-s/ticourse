import type { Module } from '../lib/types';

export const S2_MODULES: Module[] = [
  // -------------------------------------------------------------------------
  {
    id: 's2m1',
    sectionId: 's2',
    title: 'La Cyber Kill Chain',
    minutes: 14,
    objectives: [
      'Recorrer las 7 fases de la Kill Chain con ejemplos reales',
      'Entender por qué el defensor solo necesita romper un eslabón',
      'Reconocer qué fases son observables y cuáles no',
    ],
    blocks: [
      {
        t: 'p',
        md: 'La **Cyber Kill Chain** (Lockheed Martin) modela una intrusión como una cadena de fases que el adversario debe completar **en orden**. Su poder defensivo está en la asimetría: el atacante necesita toda la cadena; al defensor le basta romper **un eslabón** para frustrar el objetivo.',
      },
      {
        t: 'table',
        headers: ['#', 'Fase', 'Qué hace el adversario', 'Ejemplo (VELVET CICADA)'],
        rows: [
          ['1', 'Reconnaissance', 'Investiga objetivo: personas, tecnología, superficie', 'Scrapea LinkedIn de ingenieros de Meridian'],
          ['2', 'Weaponization', 'Prepara el artefacto: payload + exploit/dropper', 'Empaqueta un LNK malicioso dentro de un ZIP «CV_Ingeniero.zip»'],
          ['3', 'Delivery', 'Entrega el artefacto al objetivo', 'Spearphishing a RR.HH. con el ZIP adjunto'],
          ['4', 'Exploitation', 'Ejecuta código aprovechando una debilidad (técnica o humana)', 'La víctima abre el LNK; se lanza PowerShell'],
          ['5', 'Installation', 'Establece persistencia', 'Instala un loader como tarea programada'],
          ['6', 'Command & Control (C2)', 'Canal de mando con la infraestructura del actor', 'Beacon HTTPS a update-svc-cdn.com'],
          ['7', 'Actions on Objectives', 'Cumple su misión', 'Localiza y exfiltra diseños CAD del programa de propulsión'],
        ],
      },
      {
        t: 'callout',
        kind: 'tip',
        title: 'Fase invisible',
        md: '**Weaponization** ocurre en el entorno del adversario: no la observas directamente. La *infieres* analizando el artefacto entregado (metadatos del documento, builder usado, paths de compilación como el **PDB path**). Recon también es mayormente invisible salvo en tus logs públicos.',
      },
      {
        t: 'p',
        md: 'Dos usos prácticos: (1) **comunicar**: «lo paramos en delivery» dice mucho en cuatro palabras; (2) **medir**: si todas tus detecciones disparan en fase 7, llegas tarde — el objetivo es detectar lo más a la izquierda posible.',
      },
      {
        t: 'callout',
        kind: 'warn',
        title: 'Crítica habitual',
        md: 'La Kill Chain modela bien intrusiones con malware y fases lineales, pero encaja peor con insiders, abuso de credenciales válidas o ataques a SaaS. Por eso se complementa con **ATT&CK** (S2M5) y el **Diamond Model** (S2M3). En el examen, conoce sus fortalezas *y* limitaciones.',
      },
      {
        t: 'check',
        q: {
          q: 'An attacker registers a lookalike domain and sends a malicious resume ZIP to HR. Which Kill Chain phase is the email itself?',
          choices: ['Weaponization', 'Delivery', 'Exploitation', 'Reconnaissance'],
          answer: 1,
          explain:
            'Transmitting the weaponized artifact to the victim is Delivery. Building the ZIP was Weaponization; opening/executing is Exploitation.',
        },
      },
      { t: 'h', text: 'Una intrusión, fase a fase' },
      {
        t: 'p',
        md: 'Teoría aparte: así se ve una kill chain reconstruida desde la evidencia. Arriba, las cabeceras del spearphish que recibió RR.HH.; debajo, la cadena de procesos que el EDR registró en el host de la víctima. Lee las anotaciones `[fase]` de la derecha: cada línea del artefacto es evidencia de una fase concreta.',
      },
      {
        t: 'code',
        lang: 'text',
        title: 'Correo + cadena de procesos reconstruida (ficticio)',
        text: `=== EMAIL HEADERS (mail gateway, 2026-03-02 09:41 UTC) ===
From: "Laura Iglesias - Talent" <l.iglesias@meridian-careers.com>   [Delivery]
Return-Path: <bounce@mx1.cdn-sync-status.example>                   [Delivery]
Received: from mx1.cdn-sync-status.example (203.0.113.27)
    by mail.meridian.example; Mon, 2 Mar 2026 09:41:07 +0000        [Delivery]
Subject: Candidatura - Ingeniero de propulsion (CV adjunto)
Attachment: CV_Ingeniero.zip (contiene: CV_Ingeniero.pdf.lnk)       [Weaponization*]

=== EDR PROCESS CHAIN (host ENG-WS-041, mismo dia) ===
09:44:12  explorer.exe
            └─ abre CV_Ingeniero.pdf.lnk                            [Exploitation]
09:44:13  powershell.exe -nop -w hidden -enc SQBFAFgAKA...          [Exploitation]
09:44:19  escribe C:\\ProgramData\\winhlp.exe                         [Installation]
09:44:20  schtasks /create /tn WindowsUpdateCheck
            /tr C:\\ProgramData\\winhlp.exe /sc onlogon               [Installation]
09:45:02  winhlp.exe → TLS update-svc-cdn.com:443 (beacon 60s)      [C2]

* inferida: el LNK dentro del ZIP se construyó en el entorno del actor.`,
      },
      {
        t: 'p',
        md: 'Observa la frontera epistemológica: **Delivery, Exploitation, Installation y C2 están observadas** — cada una tiene un log con timestamp. **Weaponization está inferida**: nadie vio al actor empaquetar el LNK; lo reconstruyes desde el artefacto entregado. Y Reconnaissance ni aparece. Fíjate también en las cabeceras: el `From` muestra un dominio verosímil (`meridian-careers.com`), pero `Return-Path` y `Received` apuntan a `cdn-sync-status.example` — la infraestructura real del envío. Objetivo defensivo: cada control que dispare **a la izquierda del C2** te ahorra todas las fases que siguen.',
      },
      {
        t: 'check',
        q: {
          q: 'The Return-Path/Received headers pointing to cdn-sync-status.example are evidence of which phase?',
          choices: ['Reconnaissance', 'Weaponization', 'Delivery', 'Exploitation'],
          answer: 2,
          explain:
            'Headers document the transmission of the artifact to the victim — Delivery. Exploitation only starts when the LNK is opened; building the ZIP (Weaponization) is inferred, not observed.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'In the EDR chain, the schtasks line and the winhlp.exe→443 line correspond respectively to:',
          choices: [
            'C2 and Actions on Objectives',
            'Installation and Command and Control',
            'Exploitation and Installation',
            'Installation and Actions on Objectives',
          ],
          answer: 1,
          explain:
            'Creating persistence (scheduled task) is Installation; the periodic TLS beacon to adversary infrastructure is C2. No objective action has been observed yet.',
        },
      },
      {
        t: 'video',
        title: 'La Cyber Kill Chain: basta con romper un eslabón',
        youtube: '5pGLeaGeT7c',
        poster: 'videos/kill-chain-eslabon-poster.png',
        transcript: 'videos/kill-chain-eslabon-transcript.txt',
      },
      {
        t: 'p',
        md: 'Cada intrusión analizada produce una kill chain documentada. Varias kill chains comparadas revelan **patrones del adversario** — la base de las campañas (S2M4). Antes, veamos qué hacer defensivamente con cada fase: la matriz de **Courses of Action**.',
      },
    ],
    quiz: [
      {
        id: 's2m1q1',
        domain: 'Intrusion Analysis',
        prompt: 'Place these in correct Kill Chain order: (A) Installation, (B) Delivery, (C) Exploitation, (D) C2',
        choices: ['B → C → A → D', 'C → B → A → D', 'B → A → C → D', 'D → B → C → A'],
        answer: 0,
        explain:
          'Delivery → Exploitation → Installation → C2. The artifact arrives, code executes, persistence is established, then the implant calls home.',
      },
      {
        id: 's2m1q2',
        domain: 'Intrusion Analysis',
        prompt: 'Why is Weaponization special for defenders?',
        choices: [
          'It is the easiest phase to block, because builder kits are hosted on known public infrastructure',
          'It happens in adversary-controlled space and can only be inferred from delivered artifacts',
          'It always involves zero-day exploits, so it surfaces only in vendor vulnerability feeds',
          'It is the only phase that leaves host indicators, so endpoint telemetry records it directly',
        ],
        answer: 1,
        explain:
          'Weaponization is not directly observable; analysts infer it from artifact metadata (builders, compile paths, document properties).',
      },
      {
        id: 's2m1q3',
        domain: 'Intrusion Analysis',
        prompt:
          'A scheduled task that re-launches a loader at every boot corresponds to which phase?',
        choices: ['Exploitation', 'Installation', 'C2', 'Actions on Objectives'],
        answer: 1,
        explain:
          'Establishing persistence mechanisms is Installation. Exploitation was the initial code execution; C2 is the communication channel.',
      },
      {
        id: 's2m1q4',
        domain: 'Intrusion Analysis',
        prompt: 'The core defensive insight of the Kill Chain model is:',
        choices: [
          'Attackers always use all seven phases simultaneously',
          'Defenders must block every phase to succeed',
          'Breaking any single link denies the adversary their objective',
          'Only phase 7 matters because that is where damage occurs',
        ],
        answer: 2,
        explain:
          'The chain is sequential: deny one required step and the objective fails. Defense-in-depth places controls at multiple links.',
      },
      {
        id: 's2m1q5',
        domain: 'Intrusion Analysis',
        prompt:
          'All your detections fire at Actions on Objectives. What does this indicate?',
        choices: [
          'Excellent coverage — the final phase is where the damage occurs, so it matters most of all',
          'Detection posture is too late in the chain; earlier-phase visibility is needed',
          'The adversary is unsophisticated, since a skilled actor would evade the final phase',
          'Your Kill Chain mapping is wrong; those alerts belong to Installation instead',
        ],
        answer: 1,
        explain:
          'Detecting only at the objective phase means the adversary completed everything else unseen. Mature defense shifts detection left.',
      },
      {
        id: 's2m1q6',
        domain: 'Intrusion Analysis',
        prompt:
          'Which scenario fits the Kill Chain model LEAST naturally?',
        choices: [
          'Spearphishing leading to a custom implant',
          'An insider with legitimate access copying files to USB',
          'Exploit of an internet-facing server followed by webshell installation',
          'A watering-hole compromise delivering a loader',
        ],
        answer: 1,
        explain:
          'Insider abuse with valid access skips weaponization/delivery/exploitation — a known limitation of the model, complemented by ATT&CK and Diamond.',
      },
      {
        id: 's2m1q7',
        domain: 'Intrusion Analysis',
        prompt:
          'Given the reconstructed chain (ZIP attachment → LNK → PowerShell → scheduled task → beacon), the EARLIEST phase a host-based control could break is:',
        choices: [
          'Delivery — the mail gateway is a host control running on each workstation',
          'Exploitation — preventing the LNK from launching PowerShell',
          'Installation — deleting the dropped binary before the task runs',
          'C2 — blocking the outbound beacon with the host firewall',
        ],
        answer: 1,
        explain:
          'Delivery happens at the mail gateway (a network control), before the endpoint. The first host-observable step is the LNK execution — Exploitation. Later controls work but concede more ground.',
      },
      {
        id: 's2m1q8',
        domain: 'Intrusion Analysis',
        prompt: 'Which evidence lets an analyst INFER Weaponization without observing it?',
        choices: [
          'The Received header chain showing the sending relay path',
          'The LNK disguised as a PDF inside the ZIP attachment',
          'The scheduled task name created on the compromised host',
          'The 60-second beacon interval recorded in the proxy logs',
        ],
        answer: 1,
        explain:
          'The crafted artifact itself (an LNK masquerading as CV_Ingeniero.pdf) is the product of Weaponization — you reconstruct that phase from what was delivered. The other items evidence Delivery, Installation and C2.',
      },
      {
        id: 's2m1q9',
        domain: 'Intrusion Analysis',
        prompt: 'All of the following would evidence Actions on Objectives EXCEPT:',
        choices: [
          'Bulk read access to CAD design folders from the compromised host',
          'Compression of engineering files into staged archives',
          'Outbound transfer of staged archives to actor infrastructure',
          'The winhlp.exe beacon to update-svc-cdn.com every 60 seconds',
        ],
        answer: 3,
        explain:
          'A periodic beacon is the C2 channel — it enables the mission but is not the mission. Accessing, staging and exfiltrating the target data are the objective actions.',
      },
      {
        id: 's2m1q10',
        domain: 'Intrusion Analysis',
        prompt:
          'The actor spoofed a plausible sender domain (meridian-careers.com) so the email would be trusted and opened. This craft belongs to which phase — and why NOT Reconnaissance?',
        choices: [
          'Reconnaissance, because choosing the domain required researching the company first',
          'Delivery, because it is part of successfully transmitting the artifact to the victim',
          'Exploitation, because it abuses human trust to make the recipient open the file',
          'Weaponization, because the spoofed headers are packaged into the malicious payload',
        ],
        answer: 1,
        explain:
          'Recon gathered the knowledge earlier; applying it so the email lands and gets opened is Delivery craft. Exploitation is the execution that follows the victim opening the LNK.',
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's2m2',
    sectionId: 's2',
    title: 'Courses of Action Matrix',
    minutes: 12,
    objectives: [
      'Definir las acciones defensivas: Discover, Detect, Deny, Disrupt, Degrade, Deceive, Destroy',
      'Cruzarlas con las fases de la Kill Chain en una matriz accionable',
      'Razonar el trade-off entre bloquear y observar (intelligence gain/loss)',
    ],
    blocks: [
      {
        t: 'p',
        md: 'La matriz de **Courses of Action (CoA)** cruza las fases de la Kill Chain con las acciones defensivas disponibles. Convierte el análisis de intrusiones en un **menú de decisiones**: para cada fase observada, ¿qué podemos hacer?',
      },
      {
        t: 'table',
        headers: ['Acción', 'Definición', 'Ejemplo'],
        rows: [
          ['Discover', 'Búsqueda histórica/forense del indicador o comportamiento', 'Buscar el hash del loader en 90 días de logs EDR'],
          ['Detect', 'Identificar la actividad cuando ocurra (alerting)', 'Regla Sigma para LNK que lanza PowerShell'],
          ['Deny', 'Impedir que la acción funcione', 'Bloquear el dominio C2 en el proxy; denegar macros'],
          ['Disrupt', 'Interrumpir la acción mientras ocurre', 'Matar la conexión C2 activa; aislar el host'],
          ['Degrade', 'Reducir la eficacia o velocidad del adversario', 'Throttling del canal de exfiltración'],
          ['Deceive', 'Alimentar al adversario con información falsa', 'Honeypot con documentos señuelo; credenciales canario'],
          ['Destroy', 'Destruir la capacidad o infraestructura adversaria', 'Acción ofensiva — dominio legal de estados'],
        ],
      },
      {
        t: 'callout',
        kind: 'exam',
        title: 'Nota de examen',
        md: 'Distingue **Discover** (mirar hacia atrás: histórico) de **Detect** (mirar hacia delante: alerta en tiempo real), y **Deny** (impide que empiece) de **Disrupt** (corta lo que ya está en marcha). Son los pares que más confunden.',
      },
      {
        t: 'p',
        md: 'La matriz también estructura la **resiliencia**: si tu única defensa contra el delivery es un filtro de correo (Deny), un fallo te deja ciego. Defensa madura = varias celdas pobladas por fase, combinando pasivas y activas.',
      },
      { t: 'h', text: 'Intelligence gain/loss' },
      {
        t: 'p',
        md: 'Bloquear de inmediato no siempre es óptimo. Dejar correr una intrusión **controlada** (mientras proteges los activos) puede revelar objetivos, herramientas secundarias e infraestructura adicional del actor. Es la decisión de **intelligence gain/loss**: cada acción visible le enseña al adversario lo que sabes, y puede hacerle rotar TTPs e infraestructura — perdiendo tú visibilidad futura.',
      },
      {
        t: 'callout',
        kind: 'example',
        md: 'Si bloqueas el dominio C2 a los 5 minutos, el actor registra otro y pierdes la visibilidad. Si lo monitorizas 48h (Degrade + Detect en lugar de Deny inmediato), mapeas sus hosts comprometidos y su horario de operación — y luego desmontas todo de golpe.',
      },
      { t: 'h', text: 'La matriz, rellena' },
      {
        t: 'p',
        md: 'Así queda la matriz CoA de Meridian para la intrusión de VELVET CICADA (S2M1). Cada celda es una acción concreta y ejecutable — no una categoría. Las marcas `[!]` señalan acciones **visibles** para el actor: cada una gasta visibilidad futura, y eso también se decide.',
      },
      {
        t: 'code',
        lang: 'text',
        title: 'Matriz Courses of Action — intrusión VELVET CICADA (extracto de trabajo, ficticia)',
        text: `Leyenda: [!] = acción visible para el actor (coste de inteligencia)

DELIVERY
  Detect : alerta en mail gateway: ZIP con LNK interno
  Deny   : bloquear cdn-sync-status.example en el gateway          [!]
  Deceive: buzón señuelo de RR.HH. que acepta y detona adjuntos

EXPLOITATION
  Detect : regla EDR: LNK que lanza powershell -enc
  Deny   : AppLocker: PowerShell bloqueado para usuarios estándar

INSTALLATION
  Detect : alerta: schtasks /create fuera del inventario aprobado
  Disrupt: aislamiento automático del host al crearse la tarea      [!]

COMMAND & CONTROL
  Detect : anomalía: beacon TLS periódico hacia dominio joven
  Deny   : sinkhole de update-svc-cdn.com                           [!] quema tu visibilidad
  Degrade: throttling del egress hacia el C2 (compra tiempo de mapeo)

ACTIONS ON OBJECTIVES
  Detect : DLP: lecturas masivas en carpetas CAD de propulsión
  Degrade: rate-limit de transferencias salientes no catalogadas
  Deceive: planos CAD señuelo con canary tokens                     (invisible si está bien hecho)`,
      },
      {
        t: 'p',
        md: 'Lee la matriz como un **menú de decisiones con precios**. El sinkhole del C2 es la acción más contundente — y la más cara: el actor sabrá en minutos que fue descubierto y rotará infraestructura, quemando tu visibilidad. La combinación Detect + Degrade en C2 logra contención parcial con poca firma: el actor ve una red lenta, tú ves mucha de su operación. Y la resiliencia se lee por filas: Exploitation con dos celdas pobladas sobrevive al fallo de una; una fase con celda única es un punto único de fallo. La decisión final (¿cuándo desmontar todo?) no es del SOC: es una decisión de riesgo del negocio, informada por tu análisis.',
      },
      {
        t: 'check',
        q: {
          q: 'Which cell of this matrix carries the HIGHEST risk of tipping off the actor, and what is the lower-signature alternative in the same phase?',
          choices: [
            'The DLP detection on CAD reads; alternative: canary tokens on decoy drawings',
            'The C2 sinkhole; alternative: Detect + Degrade (throttle) while mapping the operation',
            'The HR decoy mailbox that detonates attachments; alternative: blocking the domain at the gateway',
            'The EDR rule on LNK→PowerShell; alternative: an AppLocker policy for standard users',
          ],
          answer: 1,
          explain:
            'Sinkholing the C2 domain is immediately visible to the actor and burns future visibility. Detection plus throttling contains risk while preserving the collection channel. Detections and canaries are passive — near-zero signature.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'Searching the last 6 months of DNS logs for a newly learned C2 domain is which Course of Action?',
          choices: ['Detect', 'Discover', 'Deny', 'Disrupt'],
          answer: 1,
          explain:
            'Historical/retrospective search is Discover. Creating an alert for future resolutions would be Detect.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'Quarantining a host while its implant is actively beaconing is:',
          choices: ['Deny', 'Disrupt', 'Deceive', 'Degrade'],
          answer: 1,
          explain:
            'Interrupting an action in progress is Disrupt. Deny prevents the action from succeeding in the first place.',
        },
      },
      {
        t: 'video',
        title: 'Courses of Action: ¿cortas o miras?',
        youtube: 'ghNoHuq7GIk',
        poster: 'videos/coa-precios-poster.png',
        transcript: 'videos/coa-precios-transcript.txt',
      },
    ],
    quiz: [
      {
        id: 's2m2q1',
        domain: 'Intrusion Analysis',
        prompt:
          'Blocking a known-malicious attachment hash at the email gateway BEFORE any user receives it is:',
        choices: ['Detect', 'Deny', 'Disrupt', 'Discover'],
        answer: 1,
        explain:
          'Preventing the delivery from succeeding at all is Deny. Disrupt applies to actions already underway.',
      },
      {
        id: 's2m2q2',
        domain: 'Intrusion Analysis',
        prompt:
          'Deploying decoy engineering documents on a honeypot file share to mislead an intruder is:',
        choices: ['Degrade', 'Deceive', 'Destroy', 'Detect'],
        answer: 1,
        explain:
          'Feeding the adversary false information or fake assets is Deceive.',
      },
      {
        id: 's2m2q3',
        domain: 'Intrusion Analysis',
        prompt: 'Which action is generally OUTSIDE the legal remit of private defenders?',
        choices: ['Deceive', 'Degrade', 'Destroy', 'Discover'],
        answer: 2,
        explain:
          'Destroying adversary capability/infrastructure (hack-back) is offensive action, legally reserved to states in most jurisdictions.',
      },
      {
        id: 's2m2q4',
        domain: 'Intrusion Analysis',
        prompt:
          'An IR lead proposes watching an active C2 channel for 48 hours instead of blocking it immediately. The PRIMARY justification is:',
        choices: [
          'Blocking is technically difficult, because the C2 rides TLS on a shared CDN that the proxy cannot filter safely',
          'Intelligence gain — observing may reveal more infrastructure, tools and objectives before the actor rotates',
          'Compliance — notification rules require a 48-hour observation window before any containment',
          'Alert volume — blocking now would trigger a flood of SOC alerts across the whole fleet',
        ],
        answer: 1,
        explain:
          'The intelligence gain/loss tradeoff: visible defensive action teaches the adversary and may burn future visibility. Controlled observation can map the operation first.',
      },
      {
        id: 's2m2q5',
        domain: 'Intrusion Analysis',
        prompt:
          'Rate-limiting outbound transfers to a suspicious destination, slowing exfiltration without stopping it, is:',
        choices: ['Deny', 'Degrade', 'Disrupt', 'Deceive'],
        answer: 1,
        explain:
          'Reducing the effectiveness/speed of the adversary action without fully stopping it is Degrade.',
      },
      {
        id: 's2m2q6',
        domain: 'Intrusion Analysis',
        prompt:
          'Why should defenders populate MULTIPLE Courses of Action per Kill Chain phase?',
        choices: [
          'Budget: several tools per phase justify security spending and simplify vendor procurement',
          'Resilience: one control per phase is a single point of failure; layered options survive control failures',
          'Audit: assessors expect all seven actions populated in every phase before they sign off',
          'Blocking: stacking controls guarantees the adversary is always stopped at the very first phase of the chain',
        ],
        answer: 1,
        explain:
          'A matrix with one populated cell per phase is brittle. Multiple complementary actions per phase give the defender options and resilience.',
      },
      {
        id: 's2m2q7',
        domain: 'Intrusion Analysis',
        prompt:
          'In the worked matrix, Exploitation has Detect + Deny populated while Actions on Objectives has three cells. A phase left with a SINGLE populated cell means:',
        choices: [
          'That phase is fully covered, since one well-tuned control is enough to stop any technique there',
          'A single point of failure: if that one control fails or is bypassed, the phase goes unopposed',
          'The adversary cannot reach that phase, because earlier phases already absorb the intrusion',
          'The matrix is complete, because the goal is at least one populated cell for every Kill Chain phase',
        ],
        answer: 1,
        explain:
          'One cell per phase is a brittle posture — controls fail, get bypassed, or produce false negatives. Resilience is measured per row: multiple complementary actions per phase.',
      },
      {
        id: 's2m2q8',
        domain: 'Intrusion Analysis',
        prompt:
          'Choosing Detect + Degrade over an immediate C2 Deny is the WRONG call when:',
        choices: [
          'The actor is still in early lateral movement and has not yet located the engineering shares',
          'Crown-jewel data is actively being exfiltrated and every hour of observation costs irreplaceable assets',
          'The SOC wants to map additional adversary infrastructure before the actor rotates its C2 domains next week',
          'Leadership has accepted the monitoring risk in writing and legal counsel has approved the plan',
        ],
        answer: 1,
        explain:
          'Intelligence gain/loss is a trade: observation pays off only while the cost of letting activity run is acceptable. Active exfiltration of critical assets flips the balance — contain now, collect later.',
      },
      {
        id: 's2m2q9',
        domain: 'Intrusion Analysis',
        prompt:
          'After learning the actor drops winhlp.exe, the team (a) sweeps 90 days of EDR telemetry for that filename and (b) creates an alert for future executions. In CoA terms these are respectively:',
        choices: [
          'Detect and Discover',
          'Discover and Detect',
          'Deny and Detect',
          'Discover and Disrupt',
        ],
        answer: 1,
        explain:
          'Retrospective/historical search is Discover (looking backward); the forward-looking alert is Detect. Deny/Disrupt would prevent or interrupt the action itself.',
      },
      {
        id: 's2m2q10',
        domain: 'Intrusion Analysis',
        prompt:
          'Planting decoy CAD drawings seeded with canary tokens in the propulsion file share is BEST classified as:',
        choices: [
          'Degrade, because it slows the adversary down while they sift through worthless drawings',
          'Deceive, because it feeds the adversary false assets and reveals access when tokens fire',
          'Deny, because the real propulsion files stay protected behind the decoy share layer',
          'Destroy, because the stolen data is useless and corrupts the adversary collection effort',
        ],
        answer: 1,
        explain:
          'Feeding false information/assets is Deceive — with the bonus that a fired canary is high-fidelity detection. Nothing was slowed (Degrade) or made impossible (Deny).',
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's2m3',
    sectionId: 's2',
    title: 'El Diamond Model',
    minutes: 14,
    objectives: [
      'Descomponer eventos de intrusión en los 4 vértices del diamante',
      'Usar meta-features y los ejes socio-político y tecnológico',
      'Pivotar analíticamente entre vértices para expandir conocimiento',
    ],
    blocks: [
      {
        t: 'p',
        md: 'El **Diamond Model of Intrusion Analysis** descompone cada **evento** de intrusión en cuatro vértices conectados: **Adversary** (quién), **Capability** (con qué), **Infrastructure** (a través de qué) y **Victim** (contra quién). Su axioma fundacional: *para cada intrusión existe un adversario dando un paso hacia un objetivo usando una capability sobre una infraestructura contra una víctima*.',
      },
      {
        t: 'table',
        headers: ['Vértice', 'Qué contiene', 'Ejemplos'],
        rows: [
          ['Adversary', 'Operador y cliente/beneficiario detrás de la intrusión', 'Persona, grupo, sponsor; email de registro kazuo.tanji@'],
          ['Capability', 'Herramientas y técnicas usadas', 'Loader propio, LNK→PowerShell, webshell, exploit'],
          ['Infrastructure', 'Activos físicos/lógicos que conectan capability con víctima', 'Dominios, IPs, servidores C2, cuentas de email'],
          ['Victim', 'Objetivo y sus activos', 'Meridian Dynamics; servidores CAD; ingenieros de propulsión'],
        ],
      },
      {
        t: 'p',
        md: 'Cada evento lleva **meta-features**: timestamp, fase de la kill chain, resultado, dirección, metodología y recursos. Dos ejes atraviesan el diamante: el **eje socio-político** (Adversary↔Victim: por qué *esta* víctima — la relación de necesidad del adversario) y el **eje tecnológico** (Capability↔Infrastructure: cómo se despliega la técnica). La meta-feature de fase es la que encadena eventos: si ordenas en el tiempo los eventos Diamond relacionados de una intrusión según su fase de la kill chain, obtienes un **activity thread** (lo desarrolla S2M4).',
      },
      {
        t: 'callout',
        kind: 'tip',
        title: 'Distinción examinable',
        md: 'Dentro de Adversary se distingue **operator** (quien teclea) de **customer** (quien se beneficia/encarga). Pueden ser entidades distintas — un contratista operando para un servicio de inteligencia — y la distinción importa para atribución (S4M5).',
      },
      { t: 'h', text: 'Pivoting analítico' },
      {
        t: 'p',
        md: 'El valor operativo del diamante es el **pivoteo**: cada vértice conocido permite descubrir los demás. Desde la víctima (tus logs) sacas la capability (muestra); de la muestra, la infraestructura (C2 hardcodeado); de la infraestructura, más capability (otras muestras que llaman al mismo C2) o un slip del adversario (email de registro). Así se construye el grafo completo de la operación — exactamente lo que harás en el **Lab 3A: Pivot Hunt**.',
      },
      {
        t: 'p',
        md: 'Así se documenta un evento real. El beacon que el SOC escaló la madrugada del 5 de marzo, descompuesto en diamante — con sus meta-features y, en cada vértice, los **pivotes pendientes**:',
      },
      {
        t: 'code',
        lang: 'text',
        title: 'Evento Diamond — E7 del informe MER-2026-019 (ficticio)',
        text: `DIAMOND EVENT E7
Timestamp   : 2026-03-05 02:13 UTC              (meta-feature)
KC phase    : Command & Control                 (meta-feature)
Result      : success                           (meta-feature)
Direction   : victim → infrastructure           (meta-feature)
Methodology : beacon HTTPS, jitter 60s          (meta-feature)
Resources   : hosting, dominio, cert TLS        (meta-feature)

ADVERSARY      : UNKNOWN
  └─ pivote pendiente: WHOIS histórico del dominio →
     registrante 2025: kazuo.tanji@protonmail.com
CAPABILITY     : implante GLASS VIPER (stage-1 loader)
  └─ SHA-256 9f3a...e1 | named pipe vc_pipe_%08x
INFRASTRUCTURE : update-svc-cdn.com → 185.220.x.x (shared hosting)
  └─ cert TLS autofirmado CN=updatesvc,
     visto en 2 IPs más (pivote de alto valor)
VICTIM         : Meridian Dynamics / ENG-WS-041
  └─ workstation de ingeniería de propulsión

Eje socio-político : Adversary ↔ Victim
  ¿por qué Meridian? → IP de propulsión = la necesidad del cliente
Eje tecnológico    : Capability ↔ Infrastructure
  implante + dominio/VPS/cert = cómo se despliega la técnica`,
      },
      {
        t: 'p',
        md: 'Fíjate en dos decisiones de tradecraft. Primera: **Adversary se queda en UNKNOWN** — el diamante no te obliga a rellenar lo que no sabes; te obliga a *saber qué te falta* y qué pivote podría llenarlo. Segunda: no todos los pivotes valen igual. El cert TLS **autofirmado** reutilizado en tres servidores es oro — solo el actor lo despliega. La IP del propio E7, un shared hosting con ~14.000 dominios de terceros, es ruido. Y la distinción **operator vs. customer** vive dentro del vértice Adversary: `kazuo.tanji@` (si el pivote confirma) sería el *operator* que registró el dominio; quién encarga y recibe los diseños de propulsión — el *customer* — sigue siendo otra incógnita.',
      },
      {
        t: 'video',
        title: 'El Diamond Model en acción: el evento E7',
        youtube: 'rwMIu0XBoWQ',
        poster: 'videos/diamond-e7-poster.png',
        transcript: 'videos/diamond-e7-transcript.txt',
      },
      {
        t: 'callout',
        kind: 'example',
        md: 'Evento: beacon HTTPS desde un host de ingeniería a `update-svc-cdn.com`. Victim: workstation de Meridian. Capability: el implante. Infrastructure: el dominio + su IP. Adversary: ¿desconocido aún? El certificado TLS reutilizado y el WHOIS son tus pivotes hacia él.',
      },
      {
        t: 'check',
        q: {
          q: 'From event E7, which pivot has the HIGHEST discriminating power for expanding the adversary infrastructure?',
          choices: [
            'The IP address, because shared hosting connects many actor domains to the same server',
            'The reused self-signed TLS certificate, because only the actor deploys it',
            'The victim hostname, because it identifies the target',
            'The beacon jitter value, because it is unusual',
          ],
          answer: 1,
          explain:
            'A self-signed cert reused across servers is actor-controlled and rare — following it finds actor infrastructure. A shared-hosting IP links to hundreds of unrelated tenants (noise).',
        },
      },
      {
        t: 'check',
        q: {
          q: 'Analysts later find event E9 with the same methodology, the same capability, and a phase of Actions on Objectives, two days after E7. Combining E7 and E9 chronologically produces:',
          choices: [
            'A new Diamond vertex for the recurring methodology',
            'An activity thread — the analytic bridge to S2M4',
            'A completed attribution to the operator behind both',
            'A Courses of Action matrix for both phases',
          ],
          answer: 1,
          explain:
            'Ordering related Diamond events along the kill chain over time builds an activity thread — the unit that S2M4 groups into campaigns. Vertices and CoA are different constructs; attribution needs far more.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'In the Diamond Model, a C2 domain and the VPS hosting it belong to which vertex?',
          choices: ['The Capability vertex', 'The Infrastructure vertex', 'The Adversary vertex', 'The Victim vertex'],
          answer: 1,
          explain:
            'Domains, IPs, and servers that connect capabilities to victims are Infrastructure. The implant itself is the Capability.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'The socio-political axis of the Diamond connects which two vertices?',
          choices: [
            'Capability ↔ Infrastructure',
            'Adversary ↔ Victim',
            'Victim ↔ Infrastructure',
            'Adversary ↔ Capability',
          ],
          answer: 1,
          explain:
            'The socio-political axis explains why this adversary needs/targets this victim; the technology axis runs Capability↔Infrastructure.',
        },
      },
    ],
    quiz: [
      {
        id: 's2m3q1',
        domain: 'Intrusion Analysis',
        prompt: 'The four vertices of the Diamond Model are:',
        choices: [
          'Actor, Tool, Network, Target',
          'Adversary, Capability, Infrastructure, Victim',
          'Adversary, Campaign, IOC, Victim',
          'Intent, Capability, Opportunity, Impact',
        ],
        answer: 1,
        explain:
          "Start with a single event. Identify the parties involved, the means available and the supporting infrastructure. A missing value can remain unknown without changing the model.",
        choiceExplanations: [
          "These everyday words are close, but a capability can be a skill and infrastructure can include a service. Tool and network narrow the model too far.",
          "These are the four core roles. A report may establish the victim while leaving the adversary unidentified.",
          "A campaign can encompass many events. An observable indicator can support a feature of one event. Neither occupies a separate vertex.",
          "Intent and impact help explain why something matters. They leave out the separate roles of the affected party and supporting infrastructure.",
        ],
      },
      {
        id: 's2m3q2',
        domain: 'Intrusion Analysis',
        prompt:
          'A custom PowerShell loader observed in an intrusion maps to which vertex?',
        choices: ['Infrastructure', 'Adversary', 'Capability', 'Victim'],
        answer: 2,
        explain:
          'Tools, malware, exploits and techniques are Capabilities.',
      },
      {
        id: 's2m3q3',
        domain: 'Intrusion Analysis',
        prompt:
          'Within the Adversary vertex, the distinction between OPERATOR and CUSTOMER matters because:',
        choices: [
          'Operators are always more skilled than customers, so capability analysis should focus on them',
          'The hands-on-keyboard crew and the tasking beneficiary can differ, which changes attribution and intent analysis',
          'Customers never hire contractors, so the operator directly reveals the sponsoring state or group',
          'It decides which IOCs to block first, since operator infrastructure rotates faster than the customer-owned assets do',
        ],
        answer: 1,
        explain:
          "Separate the entity carrying out the work from the party whose purpose it serves. An observation identifying the former may leave the latter unresolved.",
        choiceExplanations: [
          "The roles describe responsibility and benefit. Skill is a separate judgment that would require evidence about both parties.",
          "One organization can commission work from another. Identifying the people who performed it does not establish who directed it or why.",
          "Consider a contractor with several clients. Recognizing the contractor alone cannot tell you which client commissioned this work.",
          "A conclusion about who benefited does not establish how frequently any particular asset changes. That would need separate observations.",
        ],
      },
      {
        id: 's2m3q4',
        domain: 'Intrusion Analysis',
        prompt:
          'Starting from a malware sample and extracting its hardcoded C2 domain to find more activity is an example of:',
        choices: [
          'Capability → Infrastructure pivoting',
          'Victim → Adversary pivoting',
          'Infrastructure → Victim pivoting',
          'Adversary → Capability pivoting',
        ],
        answer: 0,
        explain:
          'You moved from the Capability vertex (sample) to the Infrastructure vertex (C2). Analytic pivoting expands knowledge vertex by vertex.',
      },
      {
        id: 's2m3q5',
        domain: 'Intrusion Analysis',
        prompt:
          'Which meta-feature set belongs to a Diamond event?',
        choices: [
          'Timestamp, kill chain phase, result, direction, methodology, resources',
          'Severity, CVSS score, patch level, asset criticality, exposure, owner',
          'Country, language, time zone, registrar, hosting provider, toolmarks',
          'Cost, duration, headcount, budget, analyst hours, ticket priority',
        ],
        answer: 0,
        explain:
          "The core vertices describe the event participants and means. The paper also proposes descriptive fields for timing, context and outcome. An implementation may extend that set.",
        choiceExplanations: [
          "These fields help relate events. For example, two events can involve the same parties but occur at different times with different results.",
          "This set would help prioritize maintenance. It describes the condition and importance of an asset rather than the context of a particular event.",
          "A provider or language may be useful evidence about a specific feature. This list leaves out when the event occurred and what resulted.",
          "A manager could use those fields to cost a review. Analyst hours measure the investigation, which may take place months after the event.",
        ],
      },
      {
        id: 's2m3q6',
        domain: 'Intrusion Analysis',
        prompt:
          'Why does the Diamond Model pair naturally with the Kill Chain?',
        choices: [
          'They were created by the same Lockheed Martin authors, so their terms map one to one',
          'Each phase of an intrusion can be expressed as a Diamond event, and the events chain into an activity thread',
          'The Diamond replaces the need for phases, since the vertices already encode the attack sequence',
          'The Kill Chain handles insider cases and the Diamond handles malware, so together they cover every intrusion type',
        ],
        answer: 1,
        explain:
          "A phase describes where an event fits in a process. The Diamond describes the relationships within it. A phase may contain several events, and the available evidence may leave gaps.",
        choiceExplanations: [
          "The papers have different authors. The models fit together because one supplies a way to organize observations made with the other.",
          "Phase is available as event metadata. Several observations can therefore be connected into a thread while retaining the details of each event.",
          "A diagram of roles has no inherent time order. Reversing the dates of two events need not change the names at their vertices.",
          "The distinction is about the kind of description each model provides. It does not divide all cases into internal actors and malicious software.",
        ],
      },
      {
        id: 's2m3q7',
        domain: 'Intrusion Analysis',
        prompt:
          'In event E7 the Adversary vertex is documented as UNKNOWN with a pending WHOIS pivot. The BEST reading of this practice is:',
        choices: [
          'The analysis failed — every vertex must be filled with confirmed data before any report goes out to readers',
          'The model forces you to make what you do not know explicit, together with the pivot that could fill it',
          'Adversary is optional, because attribution never changes the defensive decisions taken',
          'UNKNOWN means the event should be discarded until more telemetry fills that vertex',
        ],
        answer: 1,
        explain:
          "An explicit unknown separates the limits of the evidence from the facts already established. A proposed follow-up is still a question. Even a confirmed registration record would not by itself identify an operator.",
        choiceExplanations: [
          "A report can be useful with an unresolved identity. A reader may still need a timely account of what happened and which conclusions remain uncertain.",
          "The analyst has documented a gap and a possible way to examine it. The proposed check contributes no confirmed identity until relevant evidence is evaluated.",
          "An unknown value and an irrelevant question are different. Identity can matter for some decisions even when evidence is currently insufficient.",
          "Excluding incomplete observations would bias the record toward well-documented events. Keep what is known and identify the uncertainty.",
        ],
      },
      {
        id: 's2m3q8',
        domain: 'Intrusion Analysis',
        prompt:
          '"Why would this actor need propulsion IP from THIS company?" is a question about which Diamond feature?',
        choices: [
          'The technology axis (Capability ↔ Infrastructure)',
          'The socio-political axis (Adversary ↔ Victim)',
          'The Result meta-feature',
          'The Direction meta-feature',
        ],
        answer: 1,
        explain:
          "Here IP means intellectual property. The question asks why this particular organization holds something the other party values. That is a relationship between parties.",
        choiceExplanations: [
          "The technology relationship explains the means used and what supported them. Those details could stay the same even if the motivation changed.",
          "The interest in a particular company and its designs connects a potential need with the party able to satisfy it. Treat that motive as a hypothesis.",
          "Result records an outcome. A motive could exist even if no designs ever changed hands.",
          "Direction captures the orientation of activity between parties. It cannot explain the economic value of a design to one of them.",
        ],
      },
      {
        id: 's2m3q9',
        domain: 'Intrusion Analysis',
        prompt:
          'Evidence later suggests the intrusion was executed by a contractor crew while the stolen designs flow to a separate beneficiary. In Diamond terms:',
        choices: [
          'Both fit in the Adversary vertex, but the crew is the customer and the beneficiary the operator',
          'Both fit in the Adversary vertex: the crew as operator, the beneficiary as customer',
          'The beneficiary belongs in the Victim vertex, since it is the one receiving the stolen designs',
          'The model cannot represent two entities, so only the crew fills the Adversary vertex',
        ],
        answer: 1,
        explain:
          "Assign roles by what each party did in this scenario. The contractor performed the work and a separate party benefited. Keep the strength of the evidence for each role distinct.",
        choiceExplanations: [
          "The two parties do belong together in the model, but the contractor did the work. In ordinary business terms the contractor supplied a service.",
          "The operator is the crew that acted. The customer is the beneficiary described in the case. The distinction allows separate judgments about the two identities.",
          "Receiving a benefit does not make the recipient the affected organization. Here the owner that lost control of its designs occupies that role.",
          "A single vertex can describe multiple related roles. A diagram with four vertices does not limit the event to four named entities.",
        ],
      },
      {
        id: 's2m3q10',
        domain: 'Intrusion Analysis',
        prompt:
          'A C2 domain hardcoded inside the implant binary is analytically special because:',
        choices: [
          'It proves the operator identity, because the registrant details lead straight to the person behind it',
          'It welds Capability to Infrastructure — a strong link the actor chose at build time, ideal for grouping',
          'It makes the malware easier to detect with hashes, since the domain string is fixed in every build',
          'It belongs to the Victim vertex, because the domain is resolved from inside the compromised network',
        ],
        answer: 1,
        explain:
          'A hardcoded C2 ties the capability and the infrastructure by the actor\'s own deliberate act — far stronger than a shared IP. Strong capability↔infrastructure links are prime grouping evidence (S2M4).',
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's2m4',
    sectionId: 's2',
    title: 'Activity threads y agrupación de intrusiones',
    minutes: 14,
    objectives: [
      'Construir activity threads a partir de eventos Diamond',
      'Agrupar intrusiones relacionadas en activity groups',
      'Recorrer un clustering real paso a paso',
      'Evitar enlaces débiles al correlacionar kill chains',
    ],
    blocks: [
      {
        t: 'p',
        md: 'Una intrusión real no es un evento: es una **secuencia**. Cuando encadenas los eventos Diamond de una misma víctima a lo largo de las fases de la kill chain obtienes un **activity thread** — la historia completa de esa intrusión.',
      },
      {
        t: 'p',
        md: 'El salto analítico llega al comparar **varios threads**: ¿comparten weaponizer? ¿el mismo C2? ¿idéntico patrón de targeting? Los threads con suficientes características comunes se agrupan en un **activity group** — el precursor analítico de lo que públicamente se llama «APT-X» o «intrusion set». Los **activity-attack graphs** superponen los threads observados con los caminos *posibles* del adversario, para anticipar variantes. Y agrupar **no es atribuir**: un enlace fuerte compartido apunta a la misma mano (operator) o a la misma fuente de herramientas, pero quién encarga la operación — el *customer* — es otra pregunta que el código compartido no responde (S4M5). Tampoco esperes infraestructura común: que cada intrusión alquile servidores a proveedores distintos y en países distintos es lo normal y no rompe el grupo.',
      },
      {
        t: 'callout',
        kind: 'warn',
        title: 'El peligro: enlaces débiles',
        md: 'Agrupar dos intrusiones porque ambas usaron `PowerShell` o una herramienta pública (Mimikatz, Cobalt Strike) es un **weak link**: miles de actores comparten esas características. Los enlaces fuertes son **raros y costosos de cambiar**: un weaponizer propio, infraestructura registrada con el mismo patrón, un PDB path único, targeting muy específico. Volveremos sobre esto con rigor en S4M4 (clustering).',
      },
      {
        t: 'table',
        headers: ['Evidencia compartida', 'Fuerza del enlace', 'Por qué'],
        rows: [
          ['Mismo PDB path único en dos loaders', 'Fuerte', 'Artefacto del entorno de desarrollo del actor'],
          ['Mismo certificado TLS autofirmado en 3 C2', 'Fuerte', 'Reutilización de material criptográfico propio'],
          ['Ambas usan Cobalt Strike', 'Débil', 'Herramienta comercial usada por cientos de actores'],
          ['Ambas hacen phishing', 'Muy débil', 'Técnica universal'],
          ['Targeting: mismas 5 empresas de propulsión en 2 semanas', 'Medio-fuerte', 'Patrón de tasking específico'],
        ],
      },
      {
        t: 'check',
        q: {
          q: 'Two intrusions at different companies share: the same custom loader, C2 domains registered with the same email pattern, and aerospace targeting. This MOST supports:',
          choices: [
            'Coincidence, since many actors target aerospace firms with similar custom loaders',
            'Grouping them into one activity group based on multiple strong shared features',
            'Attribution to a specific country, given the targeted sector and the shared tooling',
            'Both being false positives from the same over-broad loader detection signature',
          ],
          answer: 1,
          explain:
            'Multiple rare, costly-to-change shared features justify activity grouping. Note: grouping is NOT yet attribution to a sponsor.',
        },
      },
      { t: 'h', text: 'Walkthrough: dos bandejas de eventos, ¿un actor?' },
      {
        t: 'p',
        md: 'Hagamos el trabajo real. Te llegan estos eventos crudos de dos organizaciones distintas. Antes de seguir leyendo, intenta decidir: ¿cuántos threads hay, y hay base para agruparlos?',
      },
      {
        t: 'code',
        lang: 'text',
        title: 'Eventos crudos consolidados (ficticios)',
        text: `[Victim 1 — Meridian Dynamics]
2026-03-02 09:41  email "Candidatura - Ingeniero de propulsion" (CV_Ingeniero.zip)
2026-03-02 09:44  LNK runs on ENG-WS-041; drops C:\\ProgramData\\winhlp.exe
                  linker artifact: D:\\proj\\cicada\\loader\\Release\\ldr.pdb
2026-03-02 09:45  winhlp.exe beacons -> update-svc-cdn.com:443
2026-03-07 00:52  archive staged: C:\\Windows\\Temp\\~tmp4421.cab
2026-03-07 01:47  1.2 GB out -> transfer-cdn-eu.example

[Victim 2 — Orbital Components (Meridian supplier)]
2026-03-09 08:05  email "PO revision" -> finance@orbital.example
2026-03-09 08:22  attachment runs; drops C:\\Users\\..\\msdtcs.exe
                  linker artifact: D:\\proj\\cicada\\loader\\Release\\ldr.pdb
2026-03-09 08:23  msdtcs.exe beacons -> portal-auth-check.example:443`,
      },
      {
        t: 'p',
        md: '**Paso 1 — separa por víctima y ordena por fases.** Victim 1 es un thread completo: Delivery (phish) → Exploitation (el adjunto se ejecuta) → Installation (`winhlp.exe`) → C2 (beacon) → Actions (staging y exfil de 1,2 GB). Victim 2 es un thread *parcial*: Delivery → Exploitation → Installation → C2, sin acciones finales observadas **todavía**. **Paso 2 — compara los threads con criterios de fuerza**, no con la intuición:',
      },
      {
        t: 'table',
        headers: ['Observación compartida', 'Tipo', 'Veredicto'],
        rows: [
          ['Señuelos distintos: un CV en Meridian, un «PO revision» en Orbital', 'Señuelo a medida', '**Neutro** — se adapta a cada víctima y cambiarlo es barato; que no coincida no rompe el grupo'],
          ['Mismo PDB path `cicada\\loader\\Release\\ldr.pdb`','Artefacto de desarrollo', '**Fuerte** — mismo entorno de build del actor'],
          ['Dominios C2 distintos', 'Infraestructura rotada', '**Neutro** — rotar dominios es barato; su ausencia no rompe el grupo'],
          ['Ambos beacons por HTTPS/443', 'Técnica universal', '**Muy débil** — descártalo como criterio'],
          ['Victim 2 es proveedor de Victim 1', 'Eje socio-político', '**Medio** — coherente con una campaña contra la cadena de suministro'],
        ],
      },
      {
        t: 'p',
        md: '**Veredicto:** un enlace fuerte (el PDB) reforzado por uno medio y coherente (Orbital es proveedor de Meridian) → ambos threads entran en el mismo **activity group candidato**. Y aquí el grafo paga el esfuerzo: si el actor sigue el patrón del thread 1, en Orbital *aún no ha llegado* el staging ni la exfiltración — el **activity-attack graph** te dice exactamente qué buscar y dónde sembrar detección esta noche.',
      },
      {
        t: 'check',
        q: {
          q: 'In the walkthrough, the two intrusions used DIFFERENT C2 domains. Why does the analyst still group them?',
          choices: [
            'Because both beaconed over HTTPS on port 443, revealing the same operator habits at both victims',
            'A strong build artifact (the unique PDB path) outweighs rotated domains; losing a cheap-to-change link does not break a group',
            'Because Victim 2 supplies Victim 1, and a supply-chain relationship alone is enough to group the two intrusions into one cluster',
            'It should not: different C2 domains break the link, so grouping the two intrusions was a mistake',
          ],
          answer: 1,
          explain:
            'Links are weighed by how costly they are for the actor to change. Domains rotate for free; build-environment artifacts persist.',
        },
      },
      {
        t: 'p',
        md: 'Resultado práctico: cuando tu nuevo incidente encaja en un activity group conocido, heredas hipótesis listas para usar — qué hará el actor a continuación, qué herramientas lleva, qué busca — y puedes defenderte **proactivamente**.',
      },
      {
        t: 'check',
        q: {
          q: 'Victim 2\'s thread shows Delivery → Exploitation → Installation → C2 but no staging or exfil yet. Per the activity-attack graph logic, the BEST immediate defensive move is:',
          choices: [
            'Wait for staging or exfiltration to confirm the pattern before committing hunting resources to Victim 2',
            'Hunt and instrument what the group did at Victim 1 but not yet here: archive staging in temp paths and large outbound transfers',
            'Block outbound HTTPS for all Victim 2 users, since both implants beacon over port 443 to their C2 servers',
            'Declare the incident closed once the implant is removed, since no staging or exfiltration was observed',
          ],
          answer: 1,
          explain:
            'Group membership predicts the actor\'s remaining moves. You defend the phases that have not happened yet — that is proactive CTI.',
        },
      },
      {
        t: 'video',
        title: 'De la foto a la película: activity threads y grupos',
        youtube: 'pjGQiqy0CdE',
        poster: 'videos/hilos-pelicula-poster.png',
        transcript: 'videos/hilos-pelicula-transcript.txt',
      },
      {
        t: 'callout',
        kind: 'story',
        title: '🎖️ Campaña',
        md: 'En el **Lab 2A** reconstruirás la kill chain completa de la intrusión de VELVET CICADA en Meridian, y en el **Lab 2B** descompondrás su evidencia en el diamante. Los threads que construyas ahora se convertirán en el activity group del caso.',
      },
    ],
    quiz: [
      {
        id: 's2m4q1',
        domain: 'Intrusion Analysis',
        prompt: 'An activity thread is:',
        choices: [
          'A list of IOCs from one feed, ordered by the date each indicator was first published',
          'The sequence of Diamond events across kill chain phases for a single intrusion',
          'A chain of linked vendor reports that track a single named APT across several years',
          'A SIEM correlation rule linking alerts from the same host within a time window',
        ],
        answer: 1,
        explain:
          "Follow the events associated with a particular adversary and victim in one intrusion. Distinguish the chronology of events from the chronology of the documents that report them.",
        choiceExplanations: [
          "An indicator might be published long after the event. Sorting a feed by publication date could put the earliest event last.",
          "The unit is one intrusion. Events are linked by their relationships and phases, even if some parts of the account are still uncertain.",
          "A reporting history can span many victims and incidents. One report might also document several distinct threads.",
          "A rule may connect alerts within a short interval. A thread is the analytical account the evidence supports and can span more than one device.",
        ],
      },
      {
        id: 's2m4q2',
        domain: 'Intrusion Analysis',
        prompt:
          'Which shared feature provides the STRONGEST basis for linking two intrusions?',
        choices: [
          'Both used phishing emails with resume-themed lures sent to HR staff',
          'Both used PowerShell with encoded commands to launch the first stage',
          'Both delivered a custom implant containing the same unique PDB path',
          'Both occurred during the same week and within the same business hours',
        ],
        answer: 2,
        explain:
          'A unique development artifact is rare and costly to change — a strong link. Phishing and PowerShell are near-universal (weak links).',
      },
      {
        id: 's2m4q3',
        domain: 'Intrusion Analysis',
        prompt: 'The purpose of an activity-attack graph is to:',
        choices: [
          'Replace the kill chain entirely with a graph of every technique the actor has ever used',
          'Overlay observed adversary paths with potential alternative paths to anticipate variations',
          'Chart alert volume per kill chain phase to show where the SOC spends most of its time',
          'Map the adversary organization, linking its operators, customers and sponsors together',
        ],
        answer: 1,
        explain:
          "Read the graph as a comparison between observations and possibilities. A proposed alternative must remain labeled as hypothetical until there is evidence for it.",
        choiceExplanations: [
          "A catalog lists behaviors across many contexts. It would lose the distinction between an observed event in this case and a possible alternative.",
          "The overlay lets a reader ask which parts of an account are supported and which are plausible alternatives. Only the former belong in a factual incident timeline.",
          "An alert chart can reveal where analyst time goes. Counts alone say nothing about the relationships between events or alternative explanations.",
          "A relationship chart can separate a contractor from a client. Its links represent organizational roles, whereas this graph relates events and possibilities.",
        ],
      },
      {
        id: 's2m4q4',
        domain: 'Intrusion Analysis',
        prompt:
          'Why is "both groups use Cobalt Strike" a weak grouping criterion?',
        choices: [
          'Cobalt Strike is detected by all EDRs, so its presence says nothing about the operator skill',
          'Commodity/public tooling is shared across hundreds of unrelated actors, so it discriminates poorly',
          'Cobalt Strike is legal software, so its use cannot be counted as evidence of malicious intent',
          'It is actually a strong criterion, because sharing a C2 framework implies a shared operator team',
        ],
        answer: 1,
        explain:
          "A shared feature carries little weight when it is also common in unrelated cases. Ask how often you would expect the same observation if the two operators were different.",
        choiceExplanations: [
          "A product's visibility to a particular monitoring system concerns how it was observed. Even a perfectly observed feature can be common.",
          "Many unrelated parties can obtain the same product. Its presence is compatible with several explanations, including independent use.",
          "Legitimate uses matter when assessing context. A product can still be relevant evidence without uniquely identifying its user.",
          "The same reasoning would link unrelated authors for using the same word processor. Shared access to a product is weaker than evidence of a shared identity.",
        ],
      },
      {
        id: 's2m4q5',
        domain: 'Intrusion Analysis',
        prompt:
          'Your new incident matches a known activity group. The MAIN practical benefit is:',
        choices: [
          'You can name the attacker publicly and notify the sponsoring government of the activity',
          'You inherit testable hypotheses about the actor\'s next steps, tooling, and objectives',
          'You can close the incident immediately, since the group playbook is already documented',
          'You can skip containment planning, because the group has already been blocked elsewhere',
        ],
        answer: 1,
        explain:
          'Group knowledge gives predictive power: likely persistence methods, staging behavior, and objectives to check proactively.',
      },
      {
        id: 's2m4q6',
        domain: 'Intrusion Analysis',
        prompt: 'An activity group is best described as:',
        choices: [
          'Any two intrusions in the same sector during the same reporting period',
          'A set of activity threads clustered on shared, analytically justified features',
          'A government attribution statement naming the state sponsor of an operation',
          'A malware family tree showing how one codebase evolved across its variants',
        ],
        answer: 1,
        explain:
          "A group is a revisable analytical construct. The original model allows both individual events and threads to be associated using justified similarities and confidence in the evidence.",
        choiceExplanations: [
          "Sector and date can define a useful set of cases to examine. A broad selection criterion alone does not establish a meaningful relationship.",
          "The grouping depends on reasons for treating the shared features as informative. It can change if later evidence weakens those reasons.",
          "An official statement may name a sponsor. Analysts can group related observations even when they have no defensible sponsor attribution.",
          "A family tree describes relationships among software versions. A group can also contain events involving different software or no known software at all.",
        ],
      },
      {
        id: 's2m4q7',
        domain: 'Intrusion Analysis',
        prompt:
          'Two intrusions share a phishing lure theme and a unique PDB path, but use different C2 domains. The correct analytic conclusion is:',
        choices: [
          'No grouping — the infrastructure does not match, and C2 overlap is the minimum required link',
          'Group them: the rare build artifact is a strong link, and rotated infrastructure is expected actor behavior',
          'Group them only if the same IP appears, since shared hosting is the most reliable grouping link between intrusions',
          'Attribute them to a known APT immediately, because a shared lure theme reveals the actor',
        ],
        answer: 1,
        explain:
          'Strong links are rare and costly to change. Infrastructure rotation is cheap, so non-matching C2 carries little negative weight.',
      },
      {
        id: 's2m4q8',
        domain: 'Intrusion Analysis',
        prompt: 'The correct ORDER of analytic construction is:',
        choices: [
          'Activity group → activity threads → Diamond events, starting from the named actor and working down to the evidence',
          'Diamond events → activity threads (per victim, across kill chain phases) → compared threads → activity group',
          'IOC feed → attribution → activity threads, so that each thread inherits the attributed actor',
          'Kill chain → attribution → Diamond events, mapping the phases first and naming the actor second',
        ],
        answer: 1,
        explain:
          "For this bottom-up exercise, begin with documented events and organize them into threads. Comparing threads can support a group. Later evidence can still change its membership.",
        choiceExplanations: [
          "Starting with an existing group can help frame a question. Treating its name as the starting evidence for membership risks circular reasoning.",
          "Each level has a distinct claim. An event records an observation, a thread links events and a proposed group explains similarities across cases.",
          "A feed label is a source claim. Assigning it to all observations in advance would prevent independent assessment of the links between them.",
          "A phase label describes part of a process. It cannot supply an actor identity before the underlying observations have been assessed.",
        ],
      },
      {
        id: 's2m4q9',
        domain: 'Intrusion Analysis',
        prompt:
          'A partially-observed thread (Delivery through C2, nothing after) at a new victim matches a known group. Its analytic value is that it:',
        choices: [
          'Proves data was already stolen, since this group always exfiltrates within hours of C2',
          'Lets defenders anticipate and instrument the unobserved phases the group historically performs next',
          'Means the intrusion failed, because the group would have reached staging and exfiltration by now otherwise',
          'Lowers confidence in the group, because a partial thread contradicts its known playbook',
        ],
        answer: 1,
        explain:
          'The thread\'s gaps become a hunting plan: the group\'s known playbook predicts what should appear next and where to look.',
      },
      {
        id: 's2m4q10',
        domain: 'Intrusion Analysis',
        prompt:
          'Why should "both intrusions beacon over HTTPS on port 443" be discarded as a grouping criterion?',
        choices: [
          'HTTPS beacons are impossible to detect, so the shared feature can never be confirmed in telemetry',
          'It is a near-universal technique with no discriminating power — virtually every modern actor matches it',
          'Port 443 is reserved for legitimate traffic, so the beacons were probably benign software updates',
          'It is actually the strongest available link, because both implants chose the exact same port for their beacons',
        ],
        answer: 1,
        explain:
          'Discrimination comes from rarity. A feature shared by everyone links no one.',
      },
    ],
  },

  // -------------------------------------------------------------------------
  {
    id: 's2m5',
    sectionId: 's2',
    title: 'MITRE ATT&CK y la Pyramid of Pain',
    minutes: 12,
    objectives: [
      'Diferenciar tactics, techniques y procedures en ATT&CK',
      'Usar ATT&CK como lenguaje común y mapa de cobertura',
      'Priorizar indicadores según la Pyramid of Pain',
    ],
    blocks: [
      {
        t: 'p',
        md: '**MITRE ATT&CK** es la base de conocimiento de comportamientos adversarios observados en el mundo real. Su estructura: **Tactics** (el *porqué* — objetivos tácticos como Persistence o Lateral Movement), **Techniques/Sub-techniques** (el *cómo* general — p. ej. `T1053.005 Scheduled Task`), y **Procedures** (la implementación exacta de un actor concreto).',
      },
      {
        t: 'list',
        items: [
          '**Lenguaje común** — «T1566.001» significa lo mismo para tu SOC, tu proveedor y un informe público.',
          '**Mapa de cobertura** — heatmaps de qué técnicas detectas vs. cuáles usa tu amenaza prioritaria.',
          '**Emulación** — el red team reproduce procedures del actor que te importa.',
          '**Estructura de informes** — los TTPs de un informe de campaña se etiquetan con técnicas.',
        ],
      },
      {
        t: 'callout',
        kind: 'warn',
        md: 'ATT&CK es descriptivo, no predictivo ni exhaustivo: que una técnica no esté listada para un grupo solo significa que **no se ha reportado públicamente**. Cuidado también con el «bingo de técnicas»: marcar 200 celdas no es un programa de detección.',
      },
      { t: 'h', text: 'Pyramid of Pain' },
      {
        t: 'p',
        md: 'La **Pyramid of Pain** (David Bianco) ordena los tipos de indicador por el **dolor que causa al adversario** perderlos. Cuanto más arriba actúas, más caro le sale adaptarse:',
      },
      {
        t: 'table',
        headers: ['Nivel', 'Indicador', 'Dolor para el adversario'],
        rows: [
          ['6 (cima)', 'TTPs / comportamientos', 'Tough — reentrenar su forma de operar'],
          ['5', 'Tools', 'Challenging — re-desarrollar o cambiar herramientas'],
          ['4', 'Network/Host artifacts', 'Annoying — reconfigurar artefactos (user-agents, paths, claves de registro)'],
          ['3', 'Domain names', 'Simple — registrar otro dominio'],
          ['2', 'IP addresses', 'Easy — mover el VPS'],
          ['1 (base)', 'Hash values', 'Trivial — recompilar y el hash cambia'],
        ],
      },
      {
        t: 'callout',
        kind: 'exam',
        title: 'Nota de examen',
        md: 'Memoriza el orden de la pirámide y su lógica: hashes triviales de cambiar; TTPs los más dolorosos. La meta de un programa CTI maduro es **detectar comportamientos** (cima), usando los niveles bajos como apoyo táctico de corta vida.',
      },
      { t: 'h', text: 'Del command line al TTP' },
      {
        t: 'p',
        md: 'Los dos frameworks se encuentran en la telemetría. Este es el árbol de procesos del host comprometido de Meridian (S2M1), etiquetado con técnica ATT&CK y nivel de la pirámide. Cada indicador extraíble de este árbol vive en un peldaño distinto:',
      },
      {
        t: 'code',
        lang: 'text',
        title: 'Árbol de procesos EDR mapeado a ATT&CK (ficticio)',
        text: `explorer.exe
 └─ powershell.exe -nop -w hidden -enc SQBFAFgAKA...
      [T1059.001 Command and Scripting Interpreter: PowerShell]
      [Tactic: Execution]           [Pyramid: TTP - tough]
     └─ wcssvc.exe -decode a.txt payload.bin
          (OriginalFileName en PE header: CertUtil.exe → renombrado)
          [T1140 Deobfuscate/Decode Files or Information]
          [Tactic: Defense Evasion] [Pyramid: TTP - tough]
         └─ winhlp.exe   SHA-256 4c81...b3
              [Pyramid: Hash - trivial de rotar]
             └─ schtasks.exe /create /tn WindowsUpdateCheck /sc onlogon
                  [T1053.005 Scheduled Task/Job: Scheduled Task]
                  [Tactic: Persistence]
                  [nombre de tarea → Pyramid: Host artifact - annoying]

winhlp.exe → TLS update-svc-cdn.com:443
      [T1071.001 Application Layer Protocol: Web Protocols]
      [Tactic: Command and Control]
      [dominio → Pyramid: Domain - simple de rotar]`,
      },
      {
        t: 'p',
        md: 'Practica la **escalera de abstracción**: el comando exacto (`schtasks /create /tn WindowsUpdateCheck...`) es la **procedure** de este actor; `T1053.005 Scheduled Task` es la **technique**; Persistence es la **tactic**. Ahora cruza con la pirámide: si tu detección apunta al hash de `winhlp.exe`, el actor la anula recompilando (trivial). Si apunta al *nombre* de la tarea, la anula renombrándola (annoying). Si apunta al **comportamiento** — «PowerShell lanzado por explorer crea una tarea programada no inventariada» — el actor tendría que rediseñar su forma de operar para evadirla: eso es la cima de la pirámide (tough) y la razón de que las techniques de ATT&CK y los TTPs sean la detección más duradera. Aviso final: pintar 200 celdas de un heatmap no es un programa de detección — sin lógica que cace cada técnica, es «technique bingo».',
      },
      {
        t: 'video',
        title: 'Del comando al TTP: ATT&CK y la Pyramid of Pain',
        youtube: 'mRNyVVrRujw',
        poster: 'videos/attack-piramide-poster.png',
        transcript: 'videos/attack-piramide-transcript.txt',
      },
      {
        t: 'check',
        q: {
          q: 'Given THIS process tree, where should limited detection-engineering effort go for the most durable coverage — and why is the winhlp.exe hash the weakest investment?',
          choices: [
            'The file hash — it uniquely identifies the binary, so it stays valid across every future build of the loader',
            'The behavioral chain (certutil decoding, PowerShell spawning a scheduled task): it survives recompiles; the hash dies on rebuild',
            'The C2 IP address, because blocking it at the perimeter halts every later phase of the intrusion at once',
            'Every node equally — ATT&CK gives each mapped technique the same weight, so coverage should be spread evenly',
          ],
          answer: 1,
          explain:
            'Behavior sits atop the pyramid: costly for the actor to change. The hash is trivial to alter (recompile → new hash), so a hash-only rule lapses on the next build.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'The exact command "schtasks /create /tn WindowsUpdateCheck /sc onlogon" in this tree is, in ATT&CK terms, a:',
          choices: [
            'Tactic — the Persistence goal that this scheduled task serves',
            'Technique — the generic Scheduled Task method the command shows',
            'Procedure — this actor\'s specific implementation of T1053.005',
            'Mitigation — the ATT&CK countermeasure entry linked to T1053.005',
          ],
          answer: 2,
          explain:
            'The concrete command with its exact task name is a procedure. T1053.005 (Scheduled Task) is the technique; Persistence is the tactic it serves.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'According to the Pyramid of Pain, which is MOST painful for an adversary to change?',
          choices: ['Their C2 IP addresses and hosts', 'The file hashes of their tools', 'Their core TTPs and tradecraft', 'The domain names they register'],
          answer: 2,
          explain:
            'Behaviors sit at the top: changing how they operate requires retraining and re-tooling. Hashes/IPs/domains are cheap to rotate.',
        },
      },
      {
        t: 'check',
        q: {
          q: 'In ATT&CK, "Persistence" is a:',
          choices: ['Technique', 'Tactic', 'Procedure', 'Sub-technique'],
          answer: 1,
          explain:
            'Tactics are the adversary\'s tactical goals (the "why"); techniques are how they achieve them; procedures are specific implementations.',
        },
      },
    ],
    quiz: [
      {
        id: 's2m5q1',
        domain: 'Intrusion Analysis',
        prompt:
          'In ATT&CK terminology, "the actor creates a scheduled task named WindowsUpdateCheck that runs a renamed PowerShell binary from C:\\ProgramData" is a:',
        choices: ['Tactic', 'Technique', 'Procedure', 'Mitigation'],
        answer: 2,
        explain:
          'A specific actor implementation with exact names/paths is a procedure. Scheduled Task (T1053.005) is the technique; Persistence is the tactic.',
      },
      {
        id: 's2m5q2',
        domain: 'Intrusion Analysis',
        prompt: 'The Pyramid of Pain, from bottom to top, orders indicators as:',
        choices: [
          'Hashes → IPs → Domains → Artifacts → Tools → TTPs',
          'TTPs → Tools → Artifacts → Domains → IPs → Hashes',
          'IPs → Hashes → Domains → Tools → Artifacts → TTPs',
          'Domains → IPs → Hashes → TTPs → Tools → Artifacts',
        ],
        answer: 0,
        explain:
          'Hash values (trivial), IP addresses (easy), domains (simple), network/host artifacts (annoying), tools (challenging), TTPs (tough).',
      },
      {
        id: 's2m5q3',
        domain: 'Intrusion Analysis',
        prompt:
          'Why do hash-based indicators provide the SHORTEST-lived detection value?',
        choices: [
          'Hashing algorithms expire, so SHA-256 values must be recomputed every few months',
          'Any recompilation or byte change produces a new hash at zero cost to the adversary',
          'EDRs cannot match hashes at scale, so the rules are dropped once the fleet grows',
          'Hashes are usually wrong, because sandboxes alter the sample before computing them',
        ],
        answer: 1,
        explain:
          'A single byte change invalidates the hash — the cheapest possible adaptation, hence the pyramid\'s base.',
      },
      {
        id: 's2m5q4',
        domain: 'Intrusion Analysis',
        prompt: 'A defensible use of an ATT&CK heatmap is:',
        choices: [
          'Proving the organization is unhackable once every technique cell shows green coverage',
          'Comparing techniques used by priority threats against current detection coverage to find gaps',
          'Counting covered techniques to report a single security score to the board each quarter',
          'Replacing the threat model, since the heatmap already lists every technique worth defending',
        ],
        answer: 1,
        explain:
          'Overlaying threat-informed technique usage with detection coverage exposes meaningful gaps — threat-informed defense.',
      },
      {
        id: 's2m5q5',
        domain: 'Intrusion Analysis',
        prompt:
          'A group\'s ATT&CK page does not list "Exfiltration Over Web Service." You should conclude:',
        choices: [
          'The group cannot exfiltrate over web services, because ATT&CK lists every technique each group uses',
          'The technique has not been publicly reported for that group — absence of evidence is not evidence of absence',
          'The page is outdated and should be ignored, since ATT&CK group pages are no longer maintained',
          'The group has been inactive since the page was last updated, so the technique is no longer relevant to defenders',
        ],
        answer: 1,
        explain:
          'ATT&CK reflects public reporting. Unlisted ≠ unused. Plan detection for plausible behaviors, not only documented ones.',
      },
      {
        id: 's2m5q6',
        domain: 'Intrusion Analysis',
        prompt:
          'Which detection investment aligns with the TOP of the Pyramid of Pain?',
        choices: [
          'Daily import of a 100k-entry hash blocklist aggregated from several commercial threat feeds',
          'Behavioral analytics for credential-dumping and lateral-movement patterns regardless of tool',
          'Blocking the C2 IP ranges of the priority actor at the perimeter firewall',
          'A weekly blocklist of newly registered domains linked to the actor campaigns',
        ],
        answer: 1,
        explain:
          'Tool-agnostic behavioral detection targets TTPs — the hardest layer for adversaries to change.',
      },
      {
        id: 's2m5q7',
        domain: 'Intrusion Analysis',
        prompt:
          'The line "wcssvc.exe -decode a.txt payload.bin (OriginalFileName: CertUtil.exe)" maps to which tactic and technique?',
        choices: [
          'Execution / T1059.001 Command and Scripting Interpreter: PowerShell',
          'Defense Evasion / T1140 Deobfuscate/Decode Files or Information',
          'Persistence / T1053.005 Scheduled Task/Job: Scheduled Task',
          'Command and Control / T1071.001 Application Layer Protocol: Web Protocols',
        ],
        answer: 1,
        explain:
          'A renamed certutil decoding a staged payload is deobfuscation (T1140), serving Defense Evasion. The rename itself is why detections should key on OriginalFileName, not the on-disk name.',
      },
      {
        id: 's2m5q8',
        domain: 'Intrusion Analysis',
        prompt:
          'The actor replaces renamed-certutil with a bespoke in-house decoder and recompiles its tools for every victim. Which detection from the tree is MOST likely to survive these changes?',
        choices: [
          'The SHA-256 signature for winhlp.exe, the loader written by the decoder stage',
          'A behavioral rule for "explorer→PowerShell→creates non-inventoried logon scheduled task"',
          'The rule matching OriginalFileName CertUtil.exe in the PE header of the renamed binary',
          'The command-line rule for "certutil -decode" writing a file into the user\'s Temp folder',
        ],
        answer: 1,
        explain:
          'Swapping the decoder breaks certutil-specific and hash-specific detections, but the surrounding behavioral chain (execution → persistence via scheduled task) is unchanged — the value of detecting at the top of the pyramid.',
      },
      {
        id: 's2m5q9',
        domain: 'Intrusion Analysis',
        prompt:
          'All of the following are legitimately top-of-pyramid (TTP) detections EXCEPT:',
        choices: [
          'Alerting on any process decoding a file then executing it',
          'Alerting on a logon-persistence scheduled task created by a scripting host',
          'Alerting on the specific SHA-256 hash 4c81...b3 of the winhlp.exe loader',
          'Alerting on encoded PowerShell spawned by explorer.exe',
        ],
        answer: 2,
        explain:
          'A specific hash is the base of the pyramid (trivial to rotate), not a TTP. The other three describe behaviors that persist across the actor\'s cosmetic changes.',
      },
      {
        id: 's2m5q10',
        domain: 'Intrusion Analysis',
        prompt:
          'This tree shows T1071.001 for C2, but the group\'s public ATT&CK page does not list it. The sound conclusion is:',
        choices: [
          'The mapping is wrong and should be removed so the report matches the public group page',
          'ATT&CK pages reflect public reporting; your own observed procedure is valid evidence and unlisted ≠ unused',
          'The group did not really use web protocols; the traffic belongs to another actor active on the same compromised host',
          'The EDR telemetry must be corrupted, since it contradicts the curated ATT&CK knowledge base',
        ],
        answer: 1,
        explain:
          'Absence of a technique on a group page means it has not been publicly reported for them — not that they never use it. Your first-hand observation is primary evidence.',
      },
    ],
  },
];
