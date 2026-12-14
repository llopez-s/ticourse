import type { ReviewOverlay } from './types';

/** Review data for GCTI section s2 «Intrusiones» (lessons s2m1 … s2m5). */
export const GCTI_S2_REVIEW: ReviewOverlay = {
  // ── s2m1 · La Cyber Kill Chain ──────────────────────────────────────────
  s2m1q1: {
    why: [
      'Delivery, Exploitation, Installation, then C2. The artifact has to arrive before code can run, persistence follows execution, and only an installed implant calls home.',
      'Exploitation cannot come before Delivery. Nothing can execute on the victim until the weaponized artifact has been transmitted to it.',
      'Installation before Exploitation reverses cause and effect. Persistence is set up by code that is already running, so execution must come first.',
      'C2 cannot open the sequence. The channel exists only after an implant has been delivered, executed and installed on the host.',
    ],
    objectives: ['GCTI-6'],
  },
  s2m1q2: {
    why: [
      'Builder kits live in the adversary\'s own environment, where you have no control to place. Blocking starts at Delivery, the first phase that touches your systems.',
      'Weaponization takes place where you have no sensors. You reconstruct it from the delivered artifact: document metadata, the builder used, compile paths such as a PDB path.',
      'Weaponization pairs a payload with an exploit or a dropper, and many cases use no zero-day at all. The lesson\'s example is a plain LNK inside a ZIP.',
      'It leaves no trace on your hosts because it happens before anything reaches them. Host indicators begin with Exploitation and Installation.',
    ],
    objectives: ['GCTI-6'],
  },
  s2m1q3: {
    why: [
      'Exploitation is the first code execution, such as the LNK launching PowerShell. The scheduled task comes afterwards and serves a different purpose: surviving reboots.',
      'A task that relaunches the loader at every boot is a persistence mechanism. Establishing persistence is what the Installation phase means.',
      'C2 is the communication channel to actor infrastructure. The task keeps the loader alive so it can beacon, but the task itself talks to nobody.',
      'Actions on Objectives is the mission itself, such as finding and exfiltrating data. Persistence prepares for the mission without accomplishing it.',
    ],
    objectives: ['GCTI-6'],
  },
  s2m1q4: {
    why: [
      'The model is sequential. Each phase depends on the previous one having succeeded, which is exactly what gives the defender a place to interrupt.',
      'That is the attacker\'s burden turned upside down. The adversary needs every phase; the defender needs to stop only one of them.',
      'This is the asymmetry the model highlights. The objective requires the whole chain, so denying any one required step frustrates it.',
      'Damage shows up in the last phase, but waiting for it means the adversary completed six phases unopposed. The model argues for acting earlier.',
    ],
    objectives: ['GCTI-6'],
  },
  s2m1q5: {
    why: [
      'The last phase is where harm occurs, which is why detecting only there is the worst timing. Nothing earlier was seen or stopped.',
      'If alerts appear only at the objective, the adversary finished every earlier phase unseen. The lesson uses the chain to measure this: detect as far left as possible.',
      'Where your alerts fire describes your visibility, not the actor\'s skill. A capable actor passing unseen through early phases produces the same picture.',
      'Nothing in the scenario suggests mislabelled alerts. The finding is about where coverage is missing, and relabelling would hide that gap.',
    ],
    objectives: ['GCTI-6'],
  },
  s2m1q6: {
    why: [
      'Spearphishing with a custom implant is the textbook case: a built artifact, a delivery, an execution, persistence and a channel, all in linear order.',
      'An insider already holds valid access, so there is no weaponization, delivery or exploitation to map. The lesson names insiders and valid-credential abuse as the model\'s weak fit.',
      'A server exploit followed by a webshell maps cleanly: delivery of the exploit, exploitation of the service, and the webshell as Installation.',
      'A watering hole changes only the delivery vector. The loader still has to be delivered, executed and installed, so the linear phases apply.',
    ],
    objectives: ['GCTI-6'],
  },
  s2m1q7: {
    why: [
      'Delivery is indeed earlier, but the mail gateway is a network control that sits in front of the endpoints. The question asks for a host-based control.',
      'The first step that happens on the endpoint is the LNK launching PowerShell. A host control such as an application policy can break the chain there, before persistence exists.',
      'Removing the dropped binary works, yet by then code has already executed on the host. An earlier host-based break was available at Exploitation.',
      'A host firewall can cut the beacon, but that concedes execution and persistence first. It is a late place to break the chain: code has already run and persisted on the host.',
    ],
    objectives: ['GCTI-6'],
    heading: 'Una intrusión, fase a fase',
  },
  s2m1q8: {
    why: [
      'The relay path in the Received headers documents how the message travelled to the victim. That is observed evidence of Delivery.',
      'The crafted LNK posing as a PDF is the product of Weaponization. Nobody saw the actor build it, so the phase is inferred from the artifact that arrived.',
      'A task name created on the host is observed evidence of Installation. It tells you about persistence, not about how the artifact was built.',
      'The beacon interval in proxy logs is observed C2 behaviour. It describes the channel after compromise, well past the build stage.',
    ],
    objectives: ['GCTI-6'],
    heading: 'Una intrusión, fase a fase',
  },
  s2m1q9: {
    why: [
      'Bulk reads of the CAD folders are the actor locating the data it came for. That is the mission under way, so it does evidence Actions on Objectives.',
      'Packing engineering files into staged archives prepares the theft. Staging belongs to the objective phase, like the staged .cab in the case.',
      'Sending the archives out to actor infrastructure is exfiltration, the completion of the objective in this intrusion.',
      'A periodic beacon is the Command and Control channel. It makes the mission possible but is not the mission, so it is the item that does not evidence Actions on Objectives.',
    ],
    objectives: ['GCTI-6'],
    heading: 'Una intrusión, fase a fase',
  },
  s2m1q10: {
    why: [
      'Research on the company did happen first, and that research was Reconnaissance. Using the result so the message is trusted belongs to a later phase.',
      'A plausible sender exists to make the transmission succeed: the email lands and gets opened. Recon supplied the knowledge; applying it to the email is Delivery craft.',
      'Human trust is involved, which makes this tempting. In the model, Exploitation is the execution that follows when the victim opens the LNK.',
      'Weaponization builds the artifact, here the LNK inside the ZIP. The sender address is part of how the message is transmitted, not part of the payload.',
    ],
    objectives: ['GCTI-6'],
    heading: 'Una intrusión, fase a fase',
  },

  // ── s2m2 · Courses of Action Matrix ─────────────────────────────────────
  s2m2q1: {
    why: [
      'Detect would raise an alert when the attachment arrives. Here the message is stopped outright, which goes further than identifying it.',
      'The block prevents the delivery from ever succeeding. Deny means keeping the action from working in the first place.',
      'Disrupt interrupts something already in progress, like killing an active C2 session. No user received the attachment, so nothing was under way.',
      'Discover is a retrospective search, for example looking for the hash in past logs. A gateway block acts on future mail.',
    ],
    objectives: ['GCTI-6'],
  },
  s2m2q2: {
    why: [
      'Decoys may waste the intruder\'s time, but Degrade means reducing the speed or effectiveness of an action, as throttling does. The stated purpose here is to mislead.',
      'Honeypots and decoy documents feed the adversary false information. That is the definition of Deceive in the matrix.',
      'Destroy targets the adversary\'s own capability or infrastructure. A decoy share sits on the defender\'s network and damages nothing.',
      'A honeypot can produce alerts as a side effect. The question describes the intent to mislead, and Detect would be the alert alone.',
    ],
    objectives: ['GCTI-6'],
  },
  s2m2q3: {
    why: [
      'Deception with honeypots and canary credentials happens inside your own environment, so it is within a private defender\'s reach.',
      'Throttling or rate-limiting traffic on your own network is ordinary defensive work and raises no question of authority.',
      'Destroying adversary capability or infrastructure is offensive action. The lesson marks it as the legal domain of states.',
      'Searching your own historical logs is the most passive action in the matrix and entirely within your remit.',
    ],
    objectives: ['GCTI-6'],
  },
  s2m2q4: {
    why: [
      'Difficulty of blocking is a constraint, not a reason to watch. The decision in the lesson is about what observation can teach you.',
      'This is the intelligence gain/loss decision. A visible block tells the actor what you know and prompts rotation, while controlled observation can map hosts, tools and objectives first.',
      'The lesson gives no rule that requires waiting before containment. The 48 hours come from an analytic choice.',
      'Alert volume is an operational nuisance. It does not justify leaving an adversary channel open; the expected intelligence gain does.',
    ],
    objectives: ['GCTI-6'],
    heading: 'Intelligence gain/loss',
  },
  s2m2q5: {
    why: [
      'Deny would stop the transfers from working at all. Here they continue, only more slowly.',
      'Throttling reduces the speed and effectiveness of the exfiltration without ending it. That is Degrade, and it buys time to map the operation.',
      'Disrupt would cut the transfer while it runs, as isolating the host does. Slowing it leaves the action alive.',
      'Deceive feeds false information, such as decoy files. Rate-limiting changes how fast real data moves, not what the adversary sees.',
    ],
    objectives: ['GCTI-6'],
  },
  s2m2q6: {
    why: [
      'The matrix is a decision aid for defensive options. Spending and procurement are not what its rows measure.',
      'If a mail filter is your only answer to delivery, one failure leaves you blind. Several populated cells per phase mean another action still stands when one fails.',
      'A full grid is not the goal, and Destroy is outside a private defender\'s remit anyway. The aim is workable options where they matter.',
      'More layers raise the odds of stopping an intrusion somewhere, but nothing guarantees a stop at the first phase. Layers exist because controls fail.',
    ],
    objectives: ['GCTI-6'],
  },
  s2m2q7: {
    why: [
      'One control, however well tuned, can fail, be bypassed or miss a variant. With nothing behind it, the phase has no second chance.',
      'Resilience is read row by row. A phase with one populated cell depends entirely on that control, and the lesson calls it a single point of failure.',
      'The number of cells describes your options, not the adversary\'s reach. Earlier controls can fail, and then this phase is the next line.',
      'One cell per phase is the brittle posture the lesson warns about. A mature matrix has several complementary actions in each phase.',
    ],
    objectives: ['GCTI-6'],
    heading: 'La matriz, rellena',
  },
  s2m2q8: {
    why: [
      'Before the actor finds the engineering shares, the cost of watching is still low. That is when observation tends to pay off.',
      'Observation is worth it only while the assets stay protected. Once critical data is leaving, each hour costs something you cannot recover, so contain first.',
      'Mapping more infrastructure before a rotation is the gain side of the trade. It argues for observing, as long as assets are safe.',
      'When to act is a business risk decision. Written acceptance and legal approval mean the trade-off was made by the right people.',
    ],
    objectives: ['GCTI-6'],
    heading: 'Intelligence gain/loss',
  },
  s2m2q9: {
    why: [
      'These are the right two actions in the wrong order. The 90-day sweep looks backward and the alert looks forward.',
      'Sweeping historical telemetry is Discover; an alert for future executions is Detect. The lesson flags this pair as the one most often confused.',
      'Neither step prevents anything. A sweep finds past executions, and Deny would be blocking the file from running.',
      'The sweep is Discover, but an alert only tells you the file ran. Disrupt would interrupt it, for example by isolating the host.',
    ],
    objectives: ['GCTI-6'],
  },
  s2m2q10: {
    why: [
      'Sifting decoys may cost the intruder time, but nothing was throttled. Degrade reduces the speed or effectiveness of the action itself.',
      'Decoy drawings are false assets fed to the adversary, which is Deceive. A fired canary token also tells you someone opened them.',
      'The decoys block nothing. Access to the share still works, and Deny would mean the action fails.',
      'Destroy acts against the adversary\'s capability or infrastructure. Planting files in your own share damages neither.',
    ],
    objectives: ['GCTI-6'],
    heading: 'La matriz, rellena',
  },

  // ── s2m3 · El Diamond Model ─────────────────────────────────────────────
  s2m3q1: { objectives: ['GCTI-6'] },
  s2m3q2: {
    why: [
      'Infrastructure is what carries the capability to the victim: domains, IPs, C2 servers, email accounts. A loader is the thing being carried.',
      'Custom tooling can hint at who is behind it, but the Adversary vertex holds the operator and customer, not their software.',
      'Tools, malware, exploits and techniques make up the Capability vertex. A custom PowerShell loader is a tool.',
      'The Victim vertex holds the target and its assets. The loader runs on the victim\'s host but belongs to the attacker\'s means.',
    ],
    objectives: ['GCTI-6'],
  },
  s2m3q3: { objectives: ['GCTI-6'] },
  s2m3q4: {
    why: [
      'The sample is a Capability and the hardcoded C2 domain is Infrastructure. Moving from one to the other is how the lesson expands knowledge vertex by vertex.',
      'That path would start from your own logs or assets and end at who is behind the intrusion. Here the starting point is a malware sample.',
      'This would mean starting from a domain or IP and finding who else it touched. The scenario runs the other way: the sample came first.',
      'That starts from a known actor and looks for its tools. Nobody has been identified here; the sample is the starting point.',
    ],
    objectives: ['GCTI-6', 'GCTI-8'],
    heading: 'Pivoting analítico',
  },
  s2m3q5: { objectives: ['GCTI-6'] },
  s2m3q6: { objectives: ['GCTI-6'] },
  s2m3q7: { objectives: ['GCTI-6'], heading: 'Pivoting analítico' },
  s2m3q8: { objectives: ['GCTI-6'], heading: 'Pivoting analítico' },
  s2m3q9: { objectives: ['GCTI-6'], heading: 'Pivoting analítico' },
  s2m3q10: {
    why: [
      'Hardcoding a domain in the binary says nothing about who registered it. A registration record names an email at best, often false or behind a privacy proxy, so it proves no identity.',
      'The actor put that domain into the build on purpose, so capability and infrastructure are tied by its own act. That is far stronger grouping evidence than a shared IP.',
      'A fixed string inside the file does not make hashes last. Any rebuild changes the hash, whether or not the domain stays.',
      'Where the lookup originates does not change what the domain is. A C2 domain connects capability to victim, so it is Infrastructure.',
    ],
    objectives: ['GCTI-6'],
    heading: 'Pivoting analítico',
  },

  // ── s2m4 · Activity threads y agrupación de intrusiones ─────────────────
  s2m4q1: { objectives: ['GCTI-6'] },
  s2m4q2: {
    why: [
      'Resume-themed phishing to HR is common practice among unrelated actors. The lesson rates shared phishing as a very weak link.',
      'Encoded PowerShell is used by thousands of actors. A feature that nearly everyone shares cannot single anyone out.',
      'A unique PDB path comes from the actor\'s own build environment. It is rare and costly to change, which is what makes a link strong.',
      'Timing overlap is circumstantial. Many unrelated intrusions fall in the same week and the same working hours.',
    ],
    objectives: ['GCTI-2'],
  },
  s2m4q3: { objectives: ['GCTI-6'] },
  s2m4q4: { objectives: ['GCTI-2'] },
  s2m4q5: {
    why: [
      'Grouping is not attribution. A match says the same hand or tool source is likely at work, not who ordered the operation.',
      'A known group comes with expectations you can check: what the actor does next, what tools it brings, what it is after. That lets you defend ahead of it.',
      'A match widens the work. The playbook tells you which later phases to hunt for in your own environment.',
      'Blocks at another organization do not protect your network. The group\'s history is what tells you which containment to plan.',
    ],
    objectives: ['GCTI-2'],
    heading: 'Walkthrough: dos bandejas de eventos, ¿un actor?',
  },
  s2m4q6: { objectives: ['GCTI-2'] },
  s2m4q7: {
    why: [
      'Matching C2 is not a requirement. Rotating domains is cheap, so their absence counts as neutral in the walkthrough.',
      'The PDB path is a build-environment artifact, rare and costly to change. Different C2 domains are what a rotating actor would be expected to show.',
      'A shared IP is often shared hosting with thousands of unrelated tenants. It is among the noisiest links, not a precondition.',
      'A lure theme is cheap to copy and tailored per victim. Grouping also stops short of naming who is behind the activity.',
    ],
    objectives: ['GCTI-2'],
    heading: 'Walkthrough: dos bandejas de eventos, ¿un actor?',
  },
  s2m4q8: {
    objectives: ['GCTI-6', 'GCTI-2'],
    heading: 'Walkthrough: dos bandejas de eventos, ¿un actor?',
  },
  s2m4q9: {
    why: [
      'A match predicts what may come; it proves nothing about what has happened. No staging or exfiltration has been observed at this victim.',
      'The gaps in the thread become a hunting plan. The group\'s known pattern says what should appear next and where to place detection.',
      'An unobserved phase may simply not have happened yet. In the walkthrough the first victim was exfiltrated several days after the initial beacon.',
      'The observed phases agree with the playbook. Missing later phases reflect timing or visibility, not a contradiction.',
    ],
    objectives: ['GCTI-2'],
    heading: 'Walkthrough: dos bandejas de eventos, ¿un actor?',
  },
  s2m4q10: {
    why: [
      'The beacons were observed in both cases, so confirmation is not the problem. The problem is that the feature says nothing about who.',
      'Discrimination comes from rarity. Nearly every modern implant beacons over HTTPS on 443, so two intrusions sharing it are no more likely to be related.',
      'The destination was actor infrastructure in both intrusions. The traffic is malicious; it is only useless for telling actors apart.',
      'Choosing the default HTTPS port is not a choice that distinguishes anyone. The walkthrough rates this observation as very weak.',
    ],
    objectives: ['GCTI-2'],
    heading: 'Walkthrough: dos bandejas de eventos, ¿un actor?',
  },

  // ── s2m5 · MITRE ATT&CK y la Pyramid of Pain ────────────────────────────
  s2m5q1: {
    why: [
      'A tactic is the goal, the why. Here that would be Persistence, with no detail about how it is achieved.',
      'The technique is the general method, T1053.005 Scheduled Task. The statement adds a task name, a renamed binary and a path, which is more specific.',
      'Exact names and paths describe how this particular actor implements the technique. That level of detail is a procedure.',
      'A mitigation is a defensive countermeasure listed against a technique. The statement describes what the actor did.',
    ],
    objectives: ['GCTI-4'],
    heading: 'Del command line al TTP',
  },
  s2m5q2: {
    why: [
      'From base to top: hashes (trivial), IPs (easy), domains (simple), network and host artifacts (annoying), tools (challenging), TTPs (tough). The order follows rising cost to the adversary.',
      'These are the right levels listed from the top down. The question asks for bottom to top, starting with the cheapest to change.',
      'Hashes sit below IP addresses, and artifacts below tools. Recompiling is cheaper than moving a server, and reconfiguring an artifact is cheaper than replacing a tool.',
      'This order mixes cheap and costly levels. TTPs belong at the very top, since changing behaviour hurts the adversary most.',
    ],
    objectives: ['GCTI-4'],
    heading: 'Pyramid of Pain',
  },
  s2m5q3: {
    why: [
      'The algorithm does not expire. The value stops matching because the file changes, not because SHA-256 ages.',
      'Changing one byte or recompiling yields a different hash at no cost. That is why hashes form the base of the pyramid, labelled trivial.',
      'Hash matching is cheap for defenders and scales well. The weakness lies on the adversary\'s side: the value is easy to replace.',
      'A correctly computed hash identifies that exact file reliably. Its limit is that it identifies only that file.',
    ],
    objectives: ['GCTI-4'],
    heading: 'Pyramid of Pain',
  },
  s2m5q4: {
    why: [
      'Green cells show where detections are claimed, not that they work or that nothing can get past them. ATT&CK is not exhaustive either.',
      'Overlaying what your priority threats use on what you can detect shows the gaps that matter. This is the coverage-map use the lesson describes.',
      'Counting cells is the technique bingo the lesson warns about. A total hides whether the covered techniques are the ones your threats use.',
      'The heatmap needs a threat model to say which techniques matter. Without one, every cell looks equally important.',
    ],
    objectives: ['GCTI-4'],
  },
  s2m5q5: {
    why: [
      'ATT&CK is descriptive and not exhaustive. A group page records what has been publicly reported, not everything the group can do.',
      'An unlisted technique has not been publicly reported for that group, and nothing more follows. Detection should still cover plausible behaviour.',
      'The page is still useful for what it does document. One missing technique says nothing about maintenance.',
      'A missing technique says nothing about whether the group is active. The page reflects reporting, not current operations.',
    ],
    objectives: ['GCTI-4'],
  },
  s2m5q6: {
    why: [
      'Hashes are the base of the pyramid. A large blocklist is support with a short life, because recompiling defeats each entry.',
      'Detecting credential dumping and lateral movement whatever the tool targets behaviour. TTPs are the top level, the costliest for an adversary to change.',
      'IP addresses are the second level from the bottom. Moving a VPS is easy for the actor.',
      'Domain names are the third level. Registering another domain is simple, so the list ages quickly.',
    ],
    objectives: ['GCTI-4'],
    heading: 'Pyramid of Pain',
  },
  s2m5q7: {
    why: [
      'In the tree that label belongs to the parent, powershell.exe with its encoded command. The quoted line is the child process doing the decoding.',
      'A renamed certutil run with -decode turns a staged text file into a payload. The tree labels it T1140 under Defense Evasion.',
      'Scheduled Task is the schtasks node further down the tree. The quoted line creates no persistence.',
      'Web-protocol C2 is the winhlp.exe beacon to the domain. Decoding a local file involves no network channel.',
    ],
    objectives: ['GCTI-4'],
    heading: 'Del command line al TTP',
  },
  s2m5q8: {
    why: [
      'Recompiling for every victim gives the loader a new hash each time. A signature on one hash stops matching at the next build.',
      'The behaviour of execution followed by a logon task outside the inventory stays the same whichever decoder is used. To evade it the actor would have to change how it operates.',
      'This rule depends on certutil being present under another name. A bespoke decoder has no CertUtil.exe header value to match.',
      'This rule is tied to the certutil command line. Once the tool is replaced, the string never appears.',
    ],
    objectives: ['GCTI-4'],
    heading: 'Del command line al TTP',
  },
  s2m5q9: {
    why: [
      'Decode-then-execute by any process describes a behaviour. It holds whichever decoder or file name the actor uses, so it is a TTP-level detection.',
      'A scripting host creating a logon task describes how the actor persists. Renaming the task does not evade it, which makes it TTP-level.',
      'One specific hash is the base of the pyramid. A recompile rotates it, so it is the item that is not a TTP detection.',
      'Encoded PowerShell spawned by explorer is a behavioural pattern. It keeps firing after cosmetic changes to files and names.',
    ],
    objectives: ['GCTI-4'],
    heading: 'Del command line al TTP',
  },
  s2m5q10: {
    why: [
      'Removing an observed technique to match a public page throws away first-hand evidence. The page can be incomplete; your telemetry is what happened.',
      'Group pages reflect public reporting only. What you observed in your own telemetry is valid evidence, and an unlisted technique may simply be unreported.',
      'Nothing in the tree points to a second actor. The beacon comes from winhlp.exe, the loader from this same intrusion.',
      'ATT&CK is descriptive and not exhaustive, so a gap in it does not contradict your data. Telemetry is not judged against a public page.',
    ],
    objectives: ['GCTI-4'],
  },
};
