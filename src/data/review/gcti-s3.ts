import type { ReviewOverlay } from './types';

export const GCTI_S3_REVIEW: ReviewOverlay = {
  // ---------------------------------------------------------------- s3m1
  s3m1q1: { objectives: ['GCTI-3'], heading: 'Un CMF sobre la mesa' },
  s3m1q2: { objectives: ['GCTI-3'] },
  s3m1q3: { objectives: ['GCTI-3'], heading: 'Un CMF sobre la mesa' },
  s3m1q4: { objectives: ['GCTI-3'] },
  s3m1q5: { objectives: ['GCTI-3'] },
  s3m1q6: { objectives: ['GCTI-3', 'GCTI-5'] },
  s3m1q7: { objectives: ['GCTI-3'], heading: 'Un CMF sobre la mesa' },
  s3m1q8: { objectives: ['GCTI-3'], heading: 'Un CMF sobre la mesa' },
  s3m1q9: {
    objectives: ['GCTI-3'],
    heading: 'Tres feeds ficticios · el requisito determina la elección',
  },
  s3m1q10: {
    objectives: ['GCTI-3'],
    heading: 'Tres feeds ficticios · el requisito determina la elección',
  },

  // ---------------------------------------------------------------- s3m2
  s3m2q1: {
    why: [
      "Detonating a sample in an isolated machine and recording what it does is dynamic analysis. It complements static work but is the opposite method, because the code actually runs.",
      "Static analysis reads the file as it sits: strings, imports, resources and signature, with nothing executed. That is the defining difference from watching behaviour in a sandbox.",
      "Packing tends to hide strings and imports, which makes static reading harder. Static analysis applies to any file and is not reserved for packed samples.",
      "Contacted hosts and beacons are observed when a sample runs, so network evidence is typical of dynamic analysis. Static review can surface a hardcoded address, among much else, without emulating any handshake.",
    ],
    objectives: ['GCTI-7'],
  },
  s3m2q2: {
    why: [
      "Compile time and linker version are separate header fields, and the lesson notes that actors sometimes fake the timestamp. Imphash ignores them; it is computed only from the import table.",
      "Imphash is a hash of the normalized imported libraries and functions of a PE. Files sharing it are candidates to examine, since unrelated binaries can import the same things.",
      "Size and section layout can hint at packing, but they are not what imphash digests. Packing can in fact change the imports and so change the imphash.",
      "Icons and version resources can be compared during static analysis, yet they are a different feature. Imphash says nothing about lure themes, only about which imports the executable declares.",
    ],
    objectives: ['GCTI-7'],
    heading: 'Leer un informe de sandbox',
  },
  s3m2q3: {
    why: [
      "Multi-AV services scan and detonate in isolated environments. The risk is who can see the submitted file and its hash, not other customers being infected.",
      "Actors watch public services for their own hashes. A targeted implant appearing there tells them they were found, so they can rotate infrastructure; sensitive embedded data also becomes visible to other licensees.",
      "Uploading a file does not strip its PE metadata: imphash and PDB path stay readable. The harm is exposure, not loss of data.",
      "Admissibility is a legal question the lesson does not address, and it varies by case. The investigative risk tested here is alerting the actor and leaking internal content.",
    ],
    objectives: ['GCTI-7'],
  },
  s3m2q4: {
    why: [
      "A sandbox records all traffic, including time synchronization and certificate-list checks made by the operating system. Blocking everything a malicious sample touched can break legitimate services across the fleet.",
      "Triage comes before action: sort the hosts into actor infrastructure, legitimate services the malware abuses and operating-system noise, validating function, context and time for each one.",
      "Liveness matters later, but resolving suspect domains from the corporate network is active collection the actor can observe. A live domain may also be a perfectly legitimate service.",
      "YARA describes file or memory content, so a domain string only helps when it is embedded in a sample. Writing rules does not decide which of the 14 are actually C2.",
    ],
    objectives: ['GCTI-7'],
    heading: 'Leer un informe de sandbox',
  },
  s3m2q5: {
    why: [
      "A hardcoded C2 domain is a resource the adversary registered and operates to reach the victim, which is what the Infrastructure vertex holds. It is also the natural start for pDNS and WHOIS pivots.",
      "A mutex is created by the implant on the host, so it describes the malware itself. It feeds Capability and makes a host detection rule, not an infrastructure pivot.",
      "Compiler details describe how the tool was built. They belong with Capability as build artifacts and say nothing about the servers or domains the actor uses.",
      "Ransom-note wording is content produced by the tool and its operators. It may help compare samples, but it names no domain, address or server.",
    ],
    objectives: ['GCTI-7', 'GCTI-6'],
  },
  s3m2q6: {
    why: [
      "The scenario says the certificate is unusual and identical, the opposite of routinely shared material. Calling it coincidence throws away a lead before it has been checked.",
      "Shared signing material is a strong lead: verify the fingerprint and the signature's validity, then look for independent evidence. Stolen or reused certificates mean it cannot alone establish one family, campaign or actor.",
      "A valid signature shows who signed, not that the code is safe. Actors sign with stolen or purpose-registered certificates, so trusting the issuer here is an appeal to authority.",
      "Issuing a certificate that is later abused does not make the authority the operator. The link worth following is between the samples and whoever holds the signing key.",
    ],
    objectives: ['GCTI-7'],
    heading: 'Leer un informe de sandbox',
  },
  s3m2q7: {
    why: [
      "Compile time can suggest working hours, but it is a coarse value many builds share, and the lesson warns that actors sometimes fake it. It narrows far less than a project path.",
      "A distinctive PDB path exposes the directory structure of the build project, which few unrelated binaries would share. It can still be copied or forged, so it prioritizes candidates without proving authorship.",
      "File size does not stay constant across a family's builds: a small change or a repack alters it, and countless unrelated files share any given size.",
      "A count of imports is a single number that many unrelated programs share. Even the full import list, summarized as imphash, only generates candidates.",
    ],
    objectives: ['GCTI-7'],
    heading: 'Leer un informe de sandbox',
  },
  s3m2q8: {
    why: [
      "A named pipe is a channel the implant creates on the local host, not a resource the actor hosts on the internet. Its proprietary name format is a trait of the malware; only the domain is infrastructure.",
      "The pipe-name format is built into the implant, so it describes Capability. The contacted domain is a server the actor operates, so it is Infrastructure. One sample feeds several vertices.",
      "Being hardcoded in the configuration tells you where the domain was found, not what it is. The domain is an external resource the actor controls, which places it under Infrastructure.",
      "Victim holds who or what was targeted, and Adversary the operator. An artifact seen on a host is still a property of the tool, and a domain is not the person who registered it.",
    ],
    objectives: ['GCTI-7', 'GCTI-6'],
    heading: 'Leer un informe de sandbox',
  },
  s3m2q9: {
    why: [
      "A certificate authority checks that a publisher exists, not that its software is harmless. Actors obtain certificates by theft or by registering plausible companies, so signed never means safe.",
      "An unknown signer with a plausible name deserves scrutiny and gives you a pivot: check the certificate's fingerprint and validity and look for other files it signed. It proves neither safety nor malice yet.",
      "Absence from an allow-list shows only that you do not know the signer. The lesson is explicit that an unknown name does not prove malice, and theft is one possibility among several.",
      "Signing data is a useful artifact: the same certificate on other files can surface related samples. Ignoring it discards a pivot the report hands you.",
    ],
    objectives: ['GCTI-7'],
    heading: 'Leer un informe de sandbox',
  },
  s3m2q10: {
    why: [
      "Uploading everywhere maximizes exposure: the actor may be watching for the hash, and any internal data inside the file becomes available to other subscribers. A faster verdict does not offset that by default.",
      "Looking up the hash sends no file, so it tells the actor nothing new. Uploading comes only after weighing the benefit against alerting the actor and exposing embedded data.",
      "Asking a vendor privately can be reasonable, but the idea that such submissions never spread is an assumption to confirm in the vendor's terms. It is not the zero-exposure first step.",
      "Posting the hash of a targeted implant in public is itself a signal the actor can read. Peers are better asked through a trusted channel with a suitable TLP marking.",
    ],
    objectives: ['GCTI-7'],
  },

  // ---------------------------------------------------------------- s3m3
  s3m3q1: {
    why: [
      "Registrant details and shared registrant emails come from WHOIS and registration records. Passive DNS holds no ownership data, only resolutions.",
      "Passive DNS is the history of domain-to-address resolutions gathered by sensors. It answers where a domain pointed in the past and which other names pointed to the same address.",
      "Certificates and fingerprint reuse are read from TLS data and Certificate Transparency logs. Resolution history does not record which certificate a server presents.",
      "Current page content requires visiting or scanning the URL, which is active collection. Passive DNS records name resolutions, not what was served or downloaded.",
    ],
    objectives: ['GCTI-8'],
  },
  s3m3q2: {
    why: [
      "Privacy hides the registrant, but creation date, registrar and nameservers stay visible. Records captured before privacy was enabled may also survive in historical WHOIS.",
      "Historical WHOIS can show details recorded before privacy was applied, and the combination of registrar, nameservers, creation timing and naming repeats when an actor registers in batches.",
      "Latency depends on network path and load, so it cannot show common ownership. Pinging is also active contact that lands in the actor's logs.",
      "Popularity rankings measure traffic volume. Two domains with similar ranks share nothing about who registered or operates them.",
    ],
    objectives: ['GCTI-8'],
  },
  s3m3q3: {
    why: [
      "Transparency does the reverse of hiding: issued certificates are published for anyone to read. That openness is exactly what makes the logs a collection source.",
      "Public CAs log each certificate they issue, so a new domain or subdomain becomes visible almost as soon as the actor obtains a certificate, often before it is used. Self-signed certificates do not appear.",
      "Rejecting invalid certificates is the browser's validation job. The logs are an append-only record of issuance and block nothing.",
      "The logs contain certificates, not traffic or private keys. Nothing in them lets anyone decrypt sessions, past or present.",
    ],
    objectives: ['GCTI-3'],
  },
  s3m3q4: {
    why: [
      "A CDN edge address belongs to the provider and serves many unrelated customers. One shared day on it says almost nothing about common control.",
      "A self-signed certificate is created by whoever runs the server, so the same fingerprint on two servers points to one operator. It is a dedicated resource with very few tenants.",
      "Default registrar nameservers and a popular TLD are shared by millions of domains. Resources with that many tenants fill the graph with false neighbours.",
      "Countless unrelated domains are registered under .com every month. Timing becomes useful only within a narrow window and together with the same registrar and nameservers.",
    ],
    objectives: ['GCTI-8'],
    heading: 'Pivotes ruidosos: cuándo NO seguir',
  },
  s3m3q5: {
    why: [
      "Batch registration, a dormant parking period to gain age, then activation just before use is the typical lifecycle. Spotting the batch pattern lets you block the domains before their first use.",
      "A CDN provider operates its own edge names; its customers do not batch-register and park domains for weeks. The link to a phishing wave points to an actor preparing infrastructure.",
      "Certificate Transparency can reveal a domain nearing activation, but it is a source of signals. It is not the name of the register, park and activate pattern described.",
      "Load balancing spreads traffic for one service across servers. It does not involve ageing unused domains and switching them on ahead of a phishing run.",
    ],
    objectives: ['GCTI-8'],
  },
  s3m3q6: {
    why: [
      "A resolution or hosting record is true for a period. Four years later the address has new tenants, so the old link needs a time window before it supports any judgment.",
      "Fuzzy hashing compares file content for approximate similarity. No file comparison is involved here; the mistake concerns when the address was used.",
      "Nobody accepted a certificate in this scenario. The error is carrying an old observation about an address forward to its present users.",
      "Mislabelling a kill chain phase would be a different error. The C2 role was correct four years ago; what failed is assuming it still holds.",
    ],
    objectives: ['GCTI-8'],
    heading: 'Lo que el grafo no te dice',
  },

  // ---------------------------------------------------------------- s3m4
  s3m4q1: { objectives: ['GCTI-9'], heading: 'Traffic Light Protocol (TLP 2.0)' },
  s3m4q2: { objectives: ['GCTI-9'], heading: 'Traffic Light Protocol (TLP 2.0)' },
  s3m4q3: {
    why: [
      "Legality varies by country and circumstance, so a blanket claim is unsupported. The lesson's concern is operational: what the visit reveals to the adversary.",
      "The adversary reads the logs of their own server. A request from your corporate range tells them who is investigating, so active contact belongs in isolated, non-attributable environments.",
      "One analyst viewing a web panel uses negligible bandwidth. The cost is not network load but the trace left on the actor's side.",
      "A hostile page can carry risk for the workstation, which is one more reason for isolation, but a crash is not the expected outcome. The certain effect is the logged visit.",
    ],
    objectives: ['GCTI-3'],
    heading: 'Leer registros públicos sin quemarse',
  },
  s3m4q4: { objectives: ['GCTI-9'] },
  s3m4q5: {
    why: [
      "Loading the appendix gives quick coverage, but indicators age within days as the actor rotates infrastructure. That makes it the least durable part of the report.",
      "How the actor operates and how the vendor reasoned from evidence stay useful long after domains change. Mapping those TTPs to your own environment produces detections that persist.",
      "A codename is a vendor's label for its own cluster, and clusters from different vendors need not match. It helps you find related reading, not defend anything.",
      "The summary's attribution is a conclusion to weigh against the vendor's visibility and evidence, not a finding to copy. By itself it changes little in your defences.",
    ],
    objectives: ['GCTI-3'],
  },
  s3m4q6: { objectives: ['GCTI-9'] },
  s3m4q7: {
    why: [
      "The proxy replaces the registrant fields, not the whole record. Creation date, registrar and nameservers remain readable in the lesson's example.",
      "Creation date, registrar and nameserver pattern are still visible, and an actor who registers in batches tends to repeat that combination across other domains.",
      "The proxy address belongs to the privacy service and masks the customer. The lesson calls it noise: chasing it leads to the provider, not to the actor's other domains.",
      "Expiry is usually just the creation date plus the registration term, so it adds little, and nothing supports actors renewing everything on one date. Other fields also remain.",
    ],
    objectives: ['GCTI-8'],
    heading: 'Leer registros públicos sin quemarse',
  },
  s3m4q8: {
    why: [
      "A compromised legitimate site normally has an older registration and its own history. Three days of age points the other way, and reputation checks are not evidence of compromise.",
      "A gap of days between registration and malicious use indicates a domain bought for this operation and disposable by design. That reading comes from the creation date, without touching the domain.",
      "Registrars process huge volumes automatically. Fast registration followed by abuse shows the actor's preparation, not the registrar's intent.",
      "The domain's age says when this piece of infrastructure appeared, nothing about how long the campaign has existed. A long history would need other evidence.",
    ],
    objectives: ['GCTI-8'],
    heading: 'Leer registros públicos sin quemarse',
  },
  s3m4q9: {
    why: [
      "Extracted indicators inherit the marking of the report they came from. AMBER limits them to the organization and its clients with a need to know, whatever the format.",
      "The actor also reads open sources. Seeing those indicators published, they rotate infrastructure within hours, and victims not yet notified lose their chance to detect the activity.",
      "A filtered post would be an inconvenience. The damage in the lesson's case comes from the message arriving, in front of the wrong reader.",
      "Indicators lose value because the actor abandons the infrastructure once tipped off, not because feeds expire anything seen in public. The lesson teaches no such automatic rule.",
    ],
    objectives: ['GCTI-9'],
    heading: 'Traffic Light Protocol (TLP 2.0)',
  },
  s3m4q10: {
    why: [
      "Browsing from the corporate network puts your address in the actor's logs before you have learned anything. Passive records should come first, not after the contact.",
      "pDNS, CT logs and cached WHOIS are third-party observations the actor cannot see you read. Active contact comes last, from disposable infrastructure with no corporate footprint, when its value justifies the risk.",
      "A cloud VM hides the corporate range, but aggressive scanning is loud and tells the actor someone is looking. Speed does not justify skipping the passive sources.",
      "Public uploads of targeted samples can alert the actor and expose data. They are a collection decision to weigh, not a safe way to test which servers are live.",
    ],
    objectives: ['GCTI-3'],
    heading: 'Leer registros públicos sin quemarse',
  },

  // ---------------------------------------------------------------- s3m5
  s3m5q1: { objectives: ['GCTI-3'] },
  s3m5q2: { objectives: ['GCTI-9'] },
  s3m5q3: { objectives: ['GCTI-3'] },
  s3m5q4: {
    why: [
      "Header, body and footer describe the layout of a document or message. YARA rules have no blocks with those names.",
      "meta documents the rule, strings declares the text, hex or regex patterns, and condition holds the boolean logic that decides whether a file matches.",
      "YARA does have an import statement for modules such as pe, but it sits outside the rule and is not one of its three sections. Export and main are programming terms.",
      "Tactic, technique and procedure is the TTP hierarchy used to describe adversary behaviour, as in ATT&CK. It is not rule syntax.",
    ],
    objectives: ['GCTI-7'],
    heading: 'YARA en 60 segundos',
  },
  s3m5q5: {
    why: [
      "With any of them, a single string is enough. A common library name appears in benign files, so controls would match and produce false positives.",
      "Every target holds at least two of the rare strings, so it matches; every control holds at most one, so it does not. The threshold fits this corpus and must be re-tested on new variants.",
      "The size range is true of the targets, but nothing says the controls are larger. Size alone cannot separate them, and a bigger variant would be missed.",
      "Targets are only guaranteed two of the three strings. Requiring all three would miss any sample lacking one, which is a false negative.",
    ],
    objectives: ['GCTI-7'],
    heading: 'YARA en 60 segundos',
  },
  s3m5q6: { objectives: ['GCTI-9'] },
  s3m5q7: { objectives: ['GCTI-3'] },
  s3m5q8: { objectives: ['GCTI-3'] },
  s3m5q9: { objectives: ['GCTI-3'] },
  s3m5q10: { objectives: ['GCTI-9'] },
};
