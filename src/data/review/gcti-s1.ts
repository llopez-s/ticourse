import type { ReviewOverlay } from './types';

/**
 * GCTI section s1 (s1m1 … s1m6): per-option explanations for the questions
 * that had none, and the lesson heading to reread for every question.
 */
export const GCTI_S1_REVIEW: ReviewOverlay = {
  // ── s1m1 ¿Qué es inteligencia? ────────────────────────────────────────────
  s1m1q2: { heading: 'Data → information → intelligence' },
  s1m1q3: { heading: 'Tres tipos de afirmación' },
  s1m1q4: {
    why: [
      'HUMINT means obtaining information from people. It would apply if the analyst messaged a broker, for example through a persona; here she only reads and engages no one.',
      'MASINT deals with technical measurements and signatures. Forum adverts are published text that anyone with access can read, so nothing is being measured.',
      'SIGINT means intercepting signals or communications. The adverts sit on an openly accessible forum, so no interception takes place, even though the content travels over a network.',
      'An openly accessible forum is a public source, and reading it without interacting is passive collection from open sources. The underground setting does not change the discipline.',
    ],
    heading: 'Las disciplinas de colección (INTs)',
  },
  s1m1q5: { heading: 'Proceso, producto y profesión' },
  s1m1q6: { heading: 'La fuente más valiosa: tu propia red' },
  s1m1q7: { heading: 'Inteligencia: para qué sirve' },
  s1m1q8: { heading: 'Data → information → intelligence' },
  s1m1q9: { heading: 'Tres tipos de afirmación' },
  s1m1q10: { heading: 'Incertidumbre: probabilidad y confianza' },
  s1m1q11: { heading: 'Incertidumbre: probabilidad y confianza' },
  s1m1q12: { heading: 'Incertidumbre: probabilidad y confianza' },

  // ── s1m2 Amenaza y riesgo ────────────────────────────────────────────────
  s1m2q2: { heading: 'El malware no es la amenaza' },
  s1m2q3: {
    why: [
      'The collective has publicly announced a campaign against your industry, so the motivation to target organizations like yours is present. Intent would be the gap if it had shown no interest in your sector.',
      'The portal is internet-facing and reachable, so a path to your systems exists. Opportunity would be the gap if the service could not be reached at all, as in an isolated facility.',
      'Capability has to fit your environment. Exploit kits that cannot compromise your hardened, patched portal are not a means against you, even though they worked on other companies.',
      'A loud campaign and an exposed service give intent and a path, but the triad needs all three at once. With no tool that works on your portal, the collective is not a threat to you today.',
    ],
    heading: 'Los tres componentes en escenarios',
  },
  s1m2q4: { heading: 'Riesgo: dónde entra CTI' },
  s1m2q5: {
    why: [
      'Resources help, but the argument of Hutchins, Cloppert and Amin does not rest on them. A small team gains the same advantage, because it comes from how an intrusion is structured.',
      'Deterrence by prosecution is a legal matter outside the model. The advantage describes what a defender can do inside the intrusion chain, whatever the attacker fears.',
      'Adversaries can and do change tools. The paper says their habit of reusing tools and infrastructure is a liability for them, which is different from being unable to change.',
      'The adversary must complete every phase to reach its goal, so a single mitigation at any phase breaks the chain. That is why the attacker has no inherent advantage.',
    ],
    heading: 'La ventaja del defensor',
  },
  s1m2q6: { heading: 'Los tres componentes en escenarios' },
  s1m2q7: {
    why: [
      'The DHS Risk Lexicon lets an adversary hold intent without yet having the capability, and reserves threat for intent plus capability. Declared hostility with no tooling makes the group an adversary and nothing more.',
      'Declared hostility covers one of the two things the DHS lexicon requires of a threat. With no tooling and no known intrusions there is no capability yet, so the label is premature.',
      'Risk is the potential for an unwanted outcome, set by its likelihood and its consequences. It describes a possible event and its cost, whereas the question asks how to label the actor.',
      "A vulnerability is a weakness on the defender's side that makes harm possible. Forum posts show an actor's wish to cause harm and say nothing about weaknesses in aerospace companies.",
    ],
    heading: 'Qué es una threat (y para quién)',
  },
  s1m2q8: { heading: 'Lo que hace falta para usar threat intelligence' },
  s1m2q9: { heading: 'Los tres componentes en escenarios' },
  s1m2q10: { heading: 'Riesgo: dónde entra CTI' },
  s1m2q11: {
    why: [
      'Blocking the first beacon denied command and control, so the adversary could not complete the chain. The payload and its persistence already ran on the host, and that still needs incident response.',
      "This is the saying the defender's advantage rejects. Delivery, execution and persistence succeeded, yet without command and control the adversary cannot reach its objective.",
      'Stopping delivery is one chance among several. A mitigation at any later phase, here command and control, also breaks the chain, so the defense worked, only later than ideal.',
      'Knowing who is behind it would help anticipate a return, but the outcome can be read from the phases alone: which ones completed and where the chain stopped.',
    ],
    heading: 'La ventaja del defensor',
  },
  s1m2q12: {
    why: [
      "A new build would indeed carry a different hash, but that concerns future detection of the file. The analyst's objection is about the person who placed it and whether they can still get in.",
      'Reimaging may be a sensible response step, and saying that deleting files never removes malware is too absolute. Either way it treats the file as the whole problem and ignores who placed it.',
      'Closing a case does not depend on naming a sponsor, and many intruders have no government behind them. What matters is whether the intruder still has intent and a path into the network.',
      'The trojan is a capability. The threat is the operator who placed it: deleting one file leaves their intent and their entry path untouched, and they can return with another tool.',
    ],
    heading: 'El malware no es la amenaza',
  },
  s1m2q13: {
    why: [
      'A feed tells you more about what the group does. It changes none of the three components: the group still wants your sector, still has a working exploit and can still reach the appliance.',
      'Insurance reduces the financial consequence of a breach, which is a different part of the risk equation. The group keeps its intent, its capability and its path to you.',
      'Intent and capability belong to the adversary, but opportunity also depends on the victim. Removing the exposed appliance closes the path, so the triad is no longer complete against you.',
      "Naming a sponsor is attribution. It leaves the group's interest in your sector, its working exploit and your exposed appliance exactly as they were.",
    ],
    heading: 'Los tres componentes en escenarios',
  },

  // ── s1m3 Niveles de CTI y la Sliding Scale ───────────────────────────────
  s1m3q1: { heading: 'Tres niveles: de dónde vienen' },
  s1m3q2: { heading: 'Producto correcto para audiencia correcta' },
  s1m3q3: {
    why: [
      'Passive defenses are systems added onto an architecture, so Architecture has to come before them. This order also puts Intelligence ahead of Active Defense, although analysts must be working the network before intelligence can be applied.',
      'Lee orders the scale Architecture, Passive Defense, Active Defense, Intelligence, Offense, and advises investing from the left and getting a return there before committing significant resources further right.',
      'Starting with Intelligence is the common trap. An assessment only pays off when a defensible architecture and analysts on the network can act on it, so Lee places it fourth.',
      'Architecture does come first, but analysts build on the protection and visibility that passive systems provide, so Passive Defense precedes Active Defense. Offense is the far right end, after Intelligence.',
    ],
    heading: 'La Sliding Scale of Cyber Security',
  },
  s1m3q4: {
    why: [
      'Architecture means planning, building and maintaining systems with security in mind, for example segmenting or patching. An endpoint product is a system added on top of that design.',
      'Tempting because the product stops malware, but Active Defense needs analysts monitoring and responding inside their own network. Here the blocking happens without any analyst acting.',
      'Lee defines Passive Defense as systems added to the architecture that give protection or visibility without constant human interaction. A tuned product that blocks known malware on its own fits that definition.',
      'The product may rely on vendor signatures, but the Intelligence category means producing an assessment that fills a knowledge gap. Deploying a blocking tool produces no assessment.',
    ],
    heading: 'La Sliding Scale of Cyber Security',
  },
  s1m3q5: { heading: 'La Sliding Scale of Cyber Security' },
  s1m3q6: { heading: 'El nivel lo fija la pregunta, no el equipo' },
  s1m3q7: {
    why: [
      'The date of use does not set the level; the question being answered does. An exercise next week can still need knowledge of how an adversary operates across its campaigns.',
      "INSA lists an adversary's TTPs and the trend of its capabilities as operational intelligence. How a cell gets in, what it runs and how its methods changed over five waves is that kind of knowledge.",
      "A span of months suggests strategy, but INSA's strategic level concerns the organization's own objectives and what it has that others want. Time horizons are only a rule of thumb.",
      "Host detail sounds tactical, and running a detection or answering a host alert would be. She asks for knowledge of the cell's methods tracked over time, which INSA places one level up.",
    ],
    heading: 'El nivel lo fija la pregunta, no el equipo',
  },
  s1m3q9: { heading: 'Producto correcto para audiencia correcta' },
  s1m3q10: {
    why: [
      'Architecture is about making the systems themselves more defensible, for example by segmenting or patching. Tuning detections and searching logs is analyst work on top of the existing design.',
      'A SIEM collecting and alerting unattended is Passive Defense. The question is about her work: a person tuning detections and reviewing logs is no longer a system running on its own.',
      "Lee places consuming intelligence in Active Defense: an analyst applying someone else's report to tune detections and search for the threat inside her own network.",
      'The work starts from an intelligence report, which is the trap. The Intelligence category means generating an assessment that fills a knowledge gap; she applies one the ISAC already produced.',
    ],
    heading: 'Generar frente a consumir inteligencia',
  },
  s1m3q11: {
    why: [
      'Finding adversaries is the purpose, but Active Defense begins when analysts work the alerts and search their own network. For now nobody is assigned to review them.',
      'Passive Defense covers systems added to the architecture that provide protection or visibility without constant human interaction. Sensors that record and alert on their own give visibility with nobody at the controls.',
      'The sensors are attached to the network, yet Architecture means designing and maintaining systems to be defensible in themselves, as with segmentation or patching. Monitoring added on top sits one category to the right.',
      'Recording connections is raw data collection at most. The Intelligence category requires turning data into an assessment that fills an identified knowledge gap, and nobody is analysing anything here.',
    ],
    heading: 'La Sliding Scale of Cyber Security',
  },
  s1m3q12: {
    why: [
      "The aim is to learn, which sounds like Intelligence, but Lee places an intelligence operation inside the adversary's network closer to Offense. He also holds that a civilian organization cannot currently act there within the spirit of the law.",
      "Lee defines Active Defense inside the defender's own network: monitoring, responding and learning there. Entering the attacker's staging server crosses that boundary, and Active Defense is not hack-back.",
      'Passive Defense means systems added to your own architecture that protect or give visibility unattended. Getting into a server the firm does not own is a deliberate human operation on foreign ground.',
      "Where the action happens, more than its purpose, moves it to the right of the scale. An operation in the adversary's systems acts outside the firm's own, so Lee places it near Offense even when the goal is only to learn.",
    ],
    heading: 'Generar frente a consumir inteligencia',
  },

  // ── s1m4 El ciclo de inteligencia ────────────────────────────────────────
  s1m4q1: { heading: '4.2 Planning & Direction: todo empieza por la pregunta' },
  s1m4q2: {
    why: [
      'Detonation seems to gather new data, but the binary had already been collected. Collection was obtaining the sample; what follows converts it into something usable.',
      'JP 2-0 describes processing and exploitation as converting collected material into usable forms. Detonating the sample and normalizing its indicators does that without yet judging what they mean.',
      'A normalized format makes later sharing easier, but dissemination and integration is delivering a finished product to whoever needs it. Nothing reaches a consumer at this point.',
      'Analysis and production starts when someone judges what the indicators mean for a decision, with a likelihood and a confidence. Parsing and normalizing leave the meaning open.',
    ],
    heading: '4.3 Collection y Processing & Exploitation',
  },
  s1m4q3: { heading: '4.5 Evaluation & Feedback: durante todo el proceso' },
  s1m4q4: { heading: '4.2 Planning & Direction: todo empieza por la pregunta' },
  s1m4q5: {
    why: [
      'Find does come round again, but only once exploitation and analysis of what the action captured have produced a new lead. Going straight back to it skips the intelligence half of the cycle.',
      'Disseminate is the last phase. Results can only be shared widely after the captured material has been exploited and analyzed.',
      'The order is Find, Fix, Finish, Exploit, Analyze, Disseminate. After the action, what was captured is processed and exploited, the step Faint and Harris call the most critical one.',
      'Fix comes before Finish: it pins the target down in space and time with enough certainty to act. Once Finish is done, that work is already behind the team.',
    ],
    heading: '4.6 F3EAD: cuando operaciones e inteligencia van juntas',
  },
  s1m4q6: { heading: '4.4 Analysis & Production y Dissemination & Integration' },
  s1m4q7: { heading: '4.1 Seis categorías, no seis pasos en fila' },
  s1m4q8: { heading: '4.4 Analysis & Production y Dissemination & Integration' },
  s1m4q9: { heading: '4.5 Evaluation & Feedback: durante todo el proceso' },
  s1m4q10: {
    why: [
      'Faint and Harris say the opposite: when Finish ends, the main effort is just beginning. Isolating the host is the action, and treating it as the goal wastes everything the action captured.',
      'The main effort is exploit-analyze-disseminate, and Exploit is the most critical single step because it leads to the next target. The isolated host and its sample are the material to work now.',
      'Keeping the ticket open is right, but the order is wrong. In F3EAD, Exploit and Analyze come before Disseminate, because there is little worth sharing until the captured material has been worked.',
      'Looking for the next target sounds proactive, but in F3EAD the next Find is fed by what exploitation produces. Closing the ticket and turning to outside feeds throws away the best lead available.',
    ],
    heading: '4.6 F3EAD: cuando operaciones e inteligencia van juntas',
  },
  s1m4q11: { heading: '4.1 Seis categorías, no seis pasos en fila' },
  s1m4q12: { heading: '4.7 Fallos típicos por fase' },

  // ── s1m5 Requirements y PIRs ─────────────────────────────────────────────
  s1m5q1: { heading: 'Requisito, PIR y quién decide' },
  s1m5q2: { heading: 'Qué hace bueno a un PIR' },
  s1m5q3: { heading: 'Del requisito al plan de colección' },
  s1m5q4: { heading: 'De PIR a EEI, information requirement y RFI' },
  s1m5q5: { heading: 'Qué hace bueno a un PIR' },
  s1m5q6: { heading: 'Requisito, PIR y quién decide' },
  s1m5q7: { heading: 'De PIR a EEI, information requirement y RFI' },
  s1m5q8: { heading: 'De PIR a EEI, information requirement y RFI' },
  s1m5q9: { heading: 'De PIR a EEI, information requirement y RFI' },
  s1m5q10: { heading: 'De PIR a EEI, information requirement y RFI' },
  s1m5q11: { heading: 'Del requisito al plan de colección' },
  s1m5q12: { heading: 'Qué hace bueno a un PIR' },

  // ── s1m6 Las fuentes de datos del analista ───────────────────────────────
  s1m6q1: { heading: 'Indicadores: qué son y de qué tipo' },
  s1m6q2: { heading: 'Indicadores: qué son y de qué tipo' },
  s1m6q3: { heading: 'Mapa de fuentes: qué pregunta responde cada una' },
  s1m6q4: { heading: 'Mapa de fuentes: qué pregunta responde cada una' },
  s1m6q5: { heading: 'Flujos: NetFlow e IPFIX' },
  s1m6q6: { heading: 'Flujos: NetFlow e IPFIX' },
  s1m6q7: { heading: 'Proxy y DNS' },
  s1m6q8: { heading: 'Proxy y DNS' },
  s1m6q9: { heading: 'Zeek y la captura de paquetes' },
  s1m6q10: { heading: 'SIEM y repositorios de logs' },
  s1m6q11: { heading: 'El host: EDR, Sysmon y eventos de Windows' },
  s1m6q12: { heading: 'Forense del host y volatilidad' },
};
