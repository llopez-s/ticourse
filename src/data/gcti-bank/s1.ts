import type { Question } from '../../lib/types';

// Reserved mock-exam questions for section s1 (never shown in a lesson quiz).
// Every key rests on what s1m1–s1m6 teach; nothing depends on a point the
// objective map marks [H]. Domain is 'Requirements' for all of them, s1m6
// included. Objective split follows the map: GCTI-5 24, GCTI-3 6, GCTI-1 6,
// GCTI-4 4. Keys are spread 10/10/10/10 over A–D.
export const S1_BANK: Question[] = [
  // ── GCTI-5 · s1m6 (data sources) ─────────────────────────────────────────
  {
    id: 'gb-s1-001',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-5'],
    prompt:
      'At another organization, an analyst rebuilding an intrusion finds a distinctive named-pipe pattern and saves it as an EDR query. The query is ready, but nobody has run it against any other host yet. In the indicator life cycle of Hutchins, Cloppert and Amin, which stage BEST describes where the indicator is now?',
    choices: [
      'Revealed, because it was found while rebuilding the intrusion',
      'Utilized, because it now sits in the EDR console as a query',
      'Matured, because it has now been turned into a usable query',
      'Retired, because the intrusion it came from is now closed',
    ],
    answer: 2,
    explain:
      'Matured is the stage where a revealed indicator becomes something usable, such as a signature, rule or query. It is utilized only when it is used to detect or block, which has not happened yet; "revealed" is where it started. Retirement belongs to a different life cycle (how long an indicator lives in a blocklist), not to this one.',
  },
  {
    id: 'gb-s1-002',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-5'],
    prompt:
      'A vendor report on another company\'s breach names the CVE identifier of the exploited flaw. A junior analyst files it as a behavioral indicator because it "describes how the attack works". What is the BEST correction under the Hutchins, Cloppert and Amin model?',
    choices: [
      'It is atomic: an identifier that cannot be split and keep meaning',
      'It is computed: a value derived by calculation from incident data',
      'It stays behavioral, since a CVE implies a chain of attacker steps',
      'It is not an indicator, since it does not describe the intruder',
    ],
    answer: 0,
    explain:
      'The paper lists vulnerability identifiers with IP and email addresses as atomic indicators. Computed covers values calculated from incident data, such as hashes and regular expressions, and behavioral means a combination of indicators with logic. An indicator describes an intrusion objectively; it does not have to name the actor.',
  },
  {
    id: 'gb-s1-003',
    domain: 'Requirements',
    cognitiveLevel: 'analyze',
    objectiveIds: ['GCTI-5'],
    prompt:
      'At another company, standard NetFlow records show a file server sending 2 GB to an unfamiliar external IP on port 443 between 02:00 and 02:40. The server has no EDR agent. What is the MOST defensible conclusion from the flows alone?',
    choices: [
      'Confidential design files were exfiltrated to that address',
      'A large outbound transfer to that IP took place in that window',
      'Nothing sensitive left, since port 443 is ordinary web traffic',
      'The nightly backup program sent the data to a cloud provider',
    ],
    answer: 1,
    explain:
      'Standard flow records carry addresses, ports, times and byte counts: they prove that about 2 GB went to that IP in that window, which justifies investigating. "Design files were exfiltrated" is the trap: flows normally hold no content, so they cannot say what the bytes were. Port 443 says nothing about benign intent, and which program sent the data needs host data the server does not have.',
  },
  {
    id: 'gb-s1-004',
    domain: 'Requirements',
    cognitiveLevel: 'analyze',
    objectiveIds: ['GCTI-5'],
    prompt:
      'At another company, all web traffic is meant to go through a forward proxy. Within the same hour, the proxy log has no request from a laptop to a suspicious domain, while flow records show the laptop itself sending regular port 443 traffic straight to that domain\'s IP address. What is the MOST likely explanation?',
    choices: [
      'The flows are wrong, since a proxy records every web request',
      'The proxy logged the request under another IP of that domain',
      'The proxy log rotated before the analyst could search it',
      'The implant connects out directly, never crossing the proxy',
    ],
    answer: 3,
    explain:
      'A forward proxy makes the request for the client, so a proxied laptop talks to the proxy, not to the external IP. Flows from the laptop to the destination itself mean the traffic bypassed the proxy, and a proxy only logs what passes through it. Rotation is ruled out by the same-hour search, and a request through the proxy would be logged whatever IP the domain used.',
  },
  {
    id: 'gb-s1-005',
    domain: 'Requirements',
    cognitiveLevel: 'understand',
    objectiveIds: ['GCTI-5'],
    prompt:
      'At another organization, a hunter with Zeek logs from the perimeter sensor needs, for every session to a suspect IP, how long it lasted and how many bytes each side sent. Which Zeek log should she query FIRST?',
    choices: ['conn.log', 'dns.log', 'x509.log', 'files.log'],
    answer: 0,
    explain:
      'conn.log is the per-connection record: addresses, destination port, protocol, duration, bytes on each side and connection state. dns.log holds queries and answers, x509.log certificates and files.log the files seen in traffic; they link back to conn.log through the uid but do not summarize the session.',
  },
  {
    id: 'gb-s1-006',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-5'],
    prompt:
      'An IR manager at another company wants full packet capture of all Internet traffic kept for a year, "so we never lack an answer". Which limitation should the CTI team raise FIRST?',
    choices: [
      'Captures hold only headers and counters, so they miss the content',
      'Captures need an agent on each host, and appliances cannot run one',
      'Captures are the costliest data to store, so they are kept briefly',
      'Captures carry no timestamps, so they cannot join a timeline',
    ],
    answer: 2,
    explain:
      'Full packet capture is the richest source and the most expensive one to store, which is why it is usually kept for a short time or only at chosen points. Headers and counters without content describe flow records, not captures; sniffers capture on the network without host agents, and packets are timestamped.',
  },
  {
    id: 'gb-s1-007',
    domain: 'Requirements',
    cognitiveLevel: 'understand',
    objectiveIds: ['GCTI-5'],
    prompt:
      'At another organization, the SIEM pipeline collapses 12,000 identical firewall deny entries from one host into a single entry with a count before storing it. Which log management function is this, in the terms of NIST SP 800-92?',
    choices: ['Normalization', 'Aggregation', 'Filtering', 'Correlation'],
    answer: 1,
    explain:
      'Aggregation groups identical entries into one. Normalization converts fields into a common format so they can be compared, filtering drops entries that are not wanted, and correlation relates events from different sources; none of them merges duplicates into a count.',
  },
  {
    id: 'gb-s1-008',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-5'],
    prompt:
      'On a busy server at another company, Windows reused one process ID for two different programs within an hour. An analyst wants to follow one of them across Sysmon events without mixing the two up. Which field is BEST to pivot on?',
    choices: ['ParentImage', 'UtcTime', 'ProcessId', 'ProcessGuid'],
    answer: 3,
    explain:
      'Sysmon tracks each process with a ProcessGuid that stays unique even when Windows reuses the process ID. ProcessId is the trap the scenario describes, UtcTime is shared by many events, and the parent image names a program that may start many processes.',
  },
  {
    id: 'gb-s1-009',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-5'],
    prompt:
      'At another company, Windows event 4688 is collected but the command-line policy was never enabled, and Sysmon runs with process-creation logging turned on. An analyst needs the full command line of a suspicious PowerShell launch. Where should she look FIRST?',
    choices: ['Sysmon event 3', 'Sysmon event 1', 'Windows event 4688', 'Sysmon event 11'],
    answer: 1,
    explain:
      'Sysmon event 1 (process creation) records the command line of the process and of its parent. The 4688 Process Command Line field exists but stays empty unless "Include command line in process creation events" is enabled. Event 3 records network connections, not process launches, and event 11 records file creation.',
  },
  {
    id: 'gb-s1-010',
    domain: 'Requirements',
    cognitiveLevel: 'analyze',
    objectiveIds: ['GCTI-5'],
    prompt:
      'At another company, all web traffic must go through a forward proxy that does not inspect TLS. An implant on one laptop beacons over HTTPS, and the analyst wants the exact path and query string of each beacon. What is the MOST accurate assessment of the proxy log?',
    choices: [
      'It ties the laptop to the C2 host and port, not its path',
      'It holds the full URL, because every web request crosses it',
      'It holds nothing, because HTTPS traffic never uses a proxy',
      'It shows the path but hides which client sent it',
    ],
    answer: 0,
    explain:
      'Without TLS inspection the client asks the proxy for CONNECT host:443 and the proxy then forwards encrypted data blindly (RFC 9110, 9.3.6), so the log ties the client to the host name and port, not to the path. "Full URL" is the trap: it holds only for plain HTTP or a proxy that inspects TLS. The request does cross the proxy, and the client is exactly what a proxy log keeps.',
  },
  {
    id: 'gb-s1-011',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-5'],
    prompt:
      'An IDS at another company names an internal IP address as the source of a suspicious outbound transfer. Following the correlation approach in NIST SP 800-86, what should the analyst establish FIRST to learn who was behind it?',
    choices: [
      'Which country hosts the external destination, from public registries',
      'Which IDS signature fired, so that it can be tuned to cut the noise',
      'Which user account was active on that host, from the host\'s own logs',
      'Which other sensors saw the transfer, so the alert can be confirmed',
    ],
    answer: 2,
    explain:
      'No source sees everything, so they are correlated: the IDS ties the event to a host, the host\'s logs tie it to an account, and host records then show what that account did. Tuning the signature or confirming the alert works on the detection, and the destination\'s country says nothing about who inside acted.',
  },
  {
    id: 'gb-s1-012',
    domain: 'Requirements',
    cognitiveLevel: 'understand',
    objectiveIds: ['GCTI-5'],
    prompt:
      'Reviewing NetFlow version 9 data at another organization, an analyst sees two flow records for one HTTPS session between a workstation and a server, one for each direction. What BEST explains this?',
    choices: [
      'The session crossed two Observation Points, so it was split in two',
      'The collector stored the same export twice when it received it',
      'TLS sessions add a separate flow record for the handshake alone',
      'NetFlow version 9 defines a flow as a one-way sequence of packets',
    ],
    answer: 3,
    explain:
      'RFC 3954 defines a NetFlow v9 flow as a unidirectional sequence of packets with common properties, so the two directions of one session are two flows. The split follows the definition, not the number of observation points, and neither the collector nor TLS creates the second record.',
  },
  {
    id: 'gb-s1-013',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-5'],
    prompt:
      'At another company, a manager expects that installing Sysmon on every workstation will stop malicious PowerShell and alert the SOC by itself. Which correction is MOST accurate?',
    choices: [
      'Sysmon blocks such scripts only if event 3 is enabled first',
      'Sysmon alerts on its own, though it cannot block any script',
      'Sysmon only records events; another tool must analyze them',
      'Sysmon works only once the 4688 command-line policy is set',
    ],
    answer: 2,
    explain:
      'Sysmon is a Windows service and driver that writes events to the event log as its configuration asks; it does not analyze or block anything, so alerting needs another tool such as a SIEM. Event 3 is network connections, not a blocking mode, and Sysmon does not depend on the 4688 policy.',
  },
  {
    id: 'gb-s1-014',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-5'],
    prompt:
      'At another organization, a security architect is choosing a network sensor whose main job will be raising classic signature-based intrusion alerts, and asks whether Zeek fits. Based on Zeek\'s own documentation, what is the BEST advice?',
    choices: [
      'Zeek is no classic signature IDS; use Snort or Suricata instead',
      'Zeek fits well, as signature matching is the core of its logs',
      'Zeek fits only if Bro, its former name, is installed beside it',
      'Zeek writes only conn.log, so it has nowhere to put an alert',
    ],
    answer: 0,
    explain:
      'Zeek describes itself as a passive traffic analyzer that writes structured logs, and its documentation points to Snort or Suricata for classic signature detection. Its logs are structured records of activity per protocol (conn, dns, http, ssl, notice, weird…), not signature matches, and Bro is simply its name before 2018, not a separate add-on.',
  },

  // ── GCTI-5 · s1m1, s1m2, s1m4 ───────────────────────────────────────────
  {
    id: 'gb-s1-015',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-5'],
    prompt:
      'At another company, the key judgment of the weekly CTI report is a vendor\'s verdict, "this group is highly dangerous", pasted in unchanged; nobody on the team has weighed the evidence behind it or said how likely or how well-founded it is. Which category of the intelligence process is failing MOST clearly?',
    choices: [
      'Collection, since the verdict came from an outside vendor',
      'Dissemination & Integration, since the report goes out weekly',
      'Processing & Exploitation, since the verdict was not normalized',
      'Analysis & Production, since no analyst judged the verdict',
    ],
    answer: 3,
    explain:
      'Analysis & Production is where information is evaluated and turned into judgments with their likelihood and confidence; forwarding someone else\'s verdict as if it were the team\'s judgment skips exactly that. Where the verdict came from, how it was formatted and how often the report goes out are not the problem.',
  },
  {
    id: 'gb-s1-016',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-5'],
    prompt:
      'A member of Meridian\'s board asks why the CTI team needs analysts when the company "already buys intelligence" from a premium feed. Which reply BEST reflects the lesson\'s sources?',
    choices: [
      'The feed is intelligence, and analysts are needed to load it fast',
      'The feed is information until analysts weigh it against our needs',
      'The feed is intelligence once the SOC has blocked its indicators',
      'The feed is strategic intelligence, which analysts make tactical',
    ],
    answer: 1,
    explain:
      'An organization that "buys intelligence" almost always buys information its own team still has to analyze against its own requirements; intelligence is the analysed product for a decision. Blockable indicators, fast loading or a change of level are not what makes something intelligence: the judgment for a decision is.',
  },
  {
    id: 'gb-s1-017',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-5'],
    prompt:
      'A national risk assessment built on the DHS Risk Lexicon reviews a state-backed group with working implants and a declared aim to steal aerospace designs. Analysts at one aerospace firm find no route by which the group could reach its design systems. How does the DHS lexicon BEST classify the group?',
    choices: [
      'As a threat: DHS requires intent and capability, nothing more',
      'As an adversary only, since without a route it lacks capability',
      'As no threat, since DHS also requires a route to the target',
      'As a risk, since DHS defines a threat as likelihood and impact',
    ],
    answer: 0,
    explain:
      'The DHS lexicon defines an intentional threat by intent and capability, both present here. Opportunity is what the CTI triad adds, so under the triad the group would not be a threat to that firm today; a missing route is not missing capability. Risk is a separate term built from likelihood and consequence.',
  },
  {
    id: 'gb-s1-018',
    domain: 'Requirements',
    cognitiveLevel: 'analyze',
    objectiveIds: ['GCTI-5'],
    prompt:
      'Meridian\'s CISO asks which of two actors deserves the CTI team\'s attention first. Actor 1 runs advanced custom implants but has only ever targeted telecom carriers and has no known route into Meridian. Actor 2 uses commodity tools, keeps phishing Meridian\'s HR mailboxes and has shown interest in propulsion designs. Which answer BEST follows the threat triad?',
    choices: [
      'Actor 1, since the most advanced tooling means the highest threat',
      'Both equally, since each shows at least one strong component',
      'Actor 2, since intent, capability and opportunity all meet here',
      'Neither yet, since no sponsor has been attributed to either one',
    ],
    answer: 2,
    explain:
      'A threat to you needs intent, capability and opportunity against you. Actor 2 has all three toward Meridian; Actor 1 shows strong capability but no intent or route toward Meridian. Sophistication speaks only to capability, and attribution to a sponsor is not part of the triad.',
  },
  {
    id: 'gb-s1-019',
    domain: 'Requirements',
    cognitiveLevel: 'analyze',
    objectiveIds: ['GCTI-5'],
    prompt:
      'At another company, a CTI analyst works on a seller\'s post copied from a criminal forum. Which of her tasks BEST belongs to Analysis & Production rather than Processing & Exploitation in JP 2-0 terms?',
    choices: [
      'Translating the post from Russian into English for the team',
      'Decrypting the password-protected archive the post links to',
      'Correlating the post time with proxy logs converted to UTC',
      'Judging whether the seller is credible and what it means for us',
    ],
    answer: 3,
    explain:
      'JP 2-0 gives translation, decryption and data conversion and correlation as examples of processing and exploitation: the material becomes usable but still says the same thing. Weighing credibility and meaning for the organization is a judgment, the output of analysis and production.',
  },
  {
    id: 'gb-s1-020',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-5'],
    prompt:
      'Three months into a quarter at another company, the CTI lead notices that one network sensor has contributed nothing to any requirement, and moves its budget to a requirement that has no source at all. In JP 2-0 terms, this decision is BEST described as part of:',
    choices: [
      'Collection, since it concerns which sensors gather the data',
      'Evaluation & Feedback, which reassigns sensors as gaps appear',
      'Processing & Exploitation, since the sensor output went unused',
      'Dissemination & Integration, since no consumer got any output',
    ],
    answer: 1,
    explain:
      'JP 2-0 makes evaluation and feedback continuous, aimed at finding failures early, and its own examples include reassigning a sensor and rewording a requirement. Collection is the tempting answer because sensors collect, but deciding that a sensor is not paying off and moving it is evaluation of the process.',
  },
  {
    id: 'gb-s1-021',
    domain: 'Requirements',
    cognitiveLevel: 'analyze',
    objectiveIds: ['GCTI-5'],
    prompt:
      'A vendor rates one extortion group a "high threat" in a report sent to two companies. Company A runs the remote-access product the group exploits and holds the kind of data it sells; Company B runs neither and holds nothing the group has ever sought. What is the BEST reading for Company B\'s CTI team?',
    choices: [
      'The rating does not carry over: a threat is a relation to us',
      'The rating applies to both, since threat belongs to the group',
      'The rating holds for both until the group is tied to a state',
      'The rating is void for both, since vendors cannot rate threats',
    ],
    answer: 0,
    explain:
      'A threat is not a property of the actor but a relation: intent, capability and opportunity against a given organization. For Company B intent and opportunity are missing, so the vendor\'s rating does not carry over. State attribution is not part of the triad, and the rating may well be right for Company A.',
  },
  {
    id: 'gb-s1-022',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-5'],
    prompt:
      'Without any request, an analyst at another company spends two weeks on a polished profile of a group that nobody in the company has asked about. Measured against Lee\'s definition of intelligence, what is MOST clearly missing?',
    choices: [
      'Enough independent sources to rate it with high confidence',
      'A machine-readable format that the SIEM can import directly',
      'A knowledge gap, identified beforehand, that the work fills',
      'An outside vendor that confirms the profile before release',
    ],
    answer: 2,
    explain:
      'Lee describes intelligence as an assessment that fills a previously identified knowledge gap. With no prior question there is no gap to fill, only a collection of facts about a group. Confidence, format and outside review may matter, but none of them supplies the missing question.',
  },
  {
    id: 'gb-s1-023',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-5'],
    prompt:
      'At another company, an espionage group that wants its designs and has working implants never had a way to reach the design network. A new report shows the group has compromised one of the company\'s engineering suppliers, whose network is connected to that design network. The company changed nothing. Which component has MOST clearly changed?',
    choices: ['Intent', 'Capability', 'Consequence', 'Opportunity'],
    answer: 3,
    explain:
      'Opportunity is a real path to you, such as a supplier connected to your network, and it can move from either side: here the actor found the path. Intent and implants were already present, so capability is not what changed, and consequence is a risk term, not part of the triad.',
  },
  {
    id: 'gb-s1-024',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-5'],
    prompt:
      'At another company, the SOC finds a commodity remote-access trojan whose family a vendor report also links to an espionage group. The SOC lead concludes that the espionage group is the company\'s threat. Which response from CTI is BEST?',
    choices: [
      'Agreed: one shared malware family is enough to name the actor',
      'Not yet: a tool is a capability that many actors may share',
      'Agreed, once the trojan\'s hash matches the vendor\'s sample',
      'Not yet: two antivirus engines must first confirm the trojan',
    ],
    answer: 1,
    explain:
      'Malware is a capability, and the same family can be in the hands of many actors with different intentions; the file alone does not say which of them is your threat. A matching hash only proves the same tool, and a second antivirus verdict says nothing about who operates it.',
  },

  // ── GCTI-1 · s1m1 (statements, assumptions, likelihood, confidence) ──────
  {
    id: 'gb-s1-025',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-1'],
    prompt:
      'At another company, a report says: "The server that received the stolen files is almost certainly run by the same operators, because it presents the same self-signed certificate." In Sherman Kent\'s three kinds of statement, this sentence is BEST classified as:',
    choices: [
      'A fact, since the shared certificate makes the link certain',
      'A judgment about something knowable, from indirect evidence',
      'An estimate about something that nobody can know as yet',
      'An assumption, since the link has not been proven beyond doubt',
    ],
    answer: 1,
    explain:
      'Who runs the server is knowable today but known only through circumstantial evidence, Kent\'s second type; "almost certainly" is the qualifier that marks the distance from certainty. An estimate concerns what cannot be known yet, and an assumption is an unverified premise the argument rests on, not its conclusion.',
  },
  {
    id: 'gb-s1-026',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-1'],
    prompt:
      'At another company, a draft judges that a group will probably strike again through the same supplier. A reviewer notes that the whole argument rests on the unverified premise that the supplier has not yet reset the stolen account. Under ICD 203, what is the BEST fix for the draft?',
    choices: [
      'Delete the premise, since unverified material does not belong',
      'Raise the likelihood to "almost certain" to reflect the premise',
      'Merge the premise into the judgment so the text stays shorter',
      'State the premise and explain how the judgment changes if false',
    ],
    answer: 3,
    explain:
      'ICD 203 asks analysts to state assumptions explicitly when they are the linchpin of an argument and to explain what happens to the judgments if they prove false. Deleting or merging the premise hides it from the reader, and an unverified premise lowers, not raises, the certainty of the judgment.',
  },
  {
    id: 'gb-s1-027',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-1'],
    prompt:
      'An editor at another company finds a product that calls one event "likely", a second "highly probable" and a third "very unlikely". Which change BEST follows ICD 203\'s guidance on its likelihood scale?',
    choices: [
      'Use terms from a single row of the scale, or flag the mix',
      'Replace all three terms with confidence levels instead',
      'Add each confidence level to the same sentence as its term',
      'Drop the words and give only the raw number of sources',
    ],
    answer: 0,
    explain:
      'The ICD 203 scale has two rows of equivalent terms; "highly probable" comes from the second row and the other two from the first, and the directive recommends not mixing rows or saying so when they are mixed. Confidence measures something else, and it must not share a sentence with a likelihood term.',
  },
  {
    id: 'gb-s1-028',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-1'],
    prompt:
      'An analyst at another company puts the chance that a leaked access will be resold within a month at about 85 percent. Which ICD 203 likelihood term fits that estimate BEST?',
    choices: ['Likely', 'Almost certain', 'Very likely', 'Roughly even chance'],
    answer: 2,
    explain:
      'In ICD 203, "very likely" (or "highly probable") covers 80–95 %. "Likely" stops at 80 %, "almost certain" starts at 95 %, and "roughly even chance" is 45–55 %.',
  },
  {
    id: 'gb-s1-029',
    domain: 'Requirements',
    cognitiveLevel: 'analyze',
    objectiveIds: ['GCTI-1'],
    prompt:
      'At another company, five independent, credible sources of different types all show that a group has no tool for the firm\'s industrial systems, and the argument needs no key assumptions. The team judges an attack on those systems this year to be unlikely. How should the product BEST express its confidence?',
    choices: [
      'Low, because an unlikely event cannot carry high confidence',
      'Moderate, since confidence must stay one step from likelihood',
      'Omitted, since the likelihood term already conveys the doubt',
      'High, stated in its own sentence, apart from the likelihood',
    ],
    answer: 3,
    explain:
      'JP 2-0 bases confidence on key assumptions, the credibility and diversity of sources and the strength of the argument, all strong here. Likelihood is a separate axis: an unlikely event can be judged with high confidence. ICD 203 wants both stated, but never in the same sentence.',
  },
  {
    id: 'gb-s1-030',
    domain: 'Requirements',
    cognitiveLevel: 'analyze',
    objectiveIds: ['GCTI-1'],
    prompt:
      'A judgment at another company rests on one vendor report and two key assumptions, and is rated low confidence. Which new development would MOST justify raising that confidence?',
    choices: [
      'An independent source of another type confirms one assumption',
      'Six more blogs repeat the vendor report almost word for word',
      'The analyst re-reads the report and now feels far more certain',
      'The event being judged is now rated more likely than before',
    ],
    answer: 0,
    explain:
      'Confidence rests on fewer key assumptions, more credible and diverse sources and a sounder argument; an independent source of a different type that confirms an assumption improves two of them. Copies of one report add volume, not diversity, and Heuer warns that feeling surer is not the same as being more accurate. Likelihood is a different axis.',
  },

  // ── GCTI-3 · s1m5 (requirements and the collection plan) ─────────────────
  {
    id: 'gb-s1-031',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-3'],
    prompt:
      'Suppose Meridian\'s CISO asks which of the company\'s VPN appliances still run unpatched firmware. In JP 2-0 vocabulary, this need for knowledge about one\'s own side is BEST described as which kind of requirement?',
    choices: [
      'A friendly force information requirement (FFIR)',
      'A priority intelligence requirement (PIR)',
      'An essential element of information (EEI)',
      'A specific information requirement (SIR)',
    ],
    answer: 0,
    explain:
      'JP 2-0 calls what a commander needs to know about his own forces an FFIR; together with the PIRs it forms the CCIRs. PIRs and their EEIs concern the adversary and the environment, and SIRs are the basic questions a collection request must answer.',
  },
  {
    id: 'gb-s1-032',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-3'],
    prompt:
      'Late on a Friday, the IR lead sends Meridian\'s CTI team an urgent request: has any partner already reported the lookalike domain seen that morning? According to JP 2-0, what should the team do FIRST?',
    choices: [
      'Open a collection requirement and task the ISAC for new reports',
      'Ask the CISO to designate the question as a new PIR this quarter',
      'Search its own holdings, since the answer may already exist there',
      'Hold it for the quarterly review of standing requirements',
    ],
    answer: 2,
    explain:
      'This is an RFI: specific, time-sensitive and ad hoc. Before tasking anyone, intelligence checks its own databases; if the answer exists it becomes a production requirement, and only if it does not is a collection requirement opened. An RFI is not a new PIR, nor something to park until the standing review.',
  },
  {
    id: 'gb-s1-033',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-3'],
    prompt:
      'Meridian\'s procurement team sends the CTI analyst a proposed requirement about attacks on engineering suppliers. A colleague objects that only the SOC may propose requirements. Based on the JP 2-0 division of roles, which reply is BEST?',
    choices: [
      'Right: only the security operations staff may nominate them',
      'Any section may propose; CTI consolidates; the CISO designates',
      'Procurement may propose, and its proposal becomes a PIR at once',
      'Only the CISO may propose, since the CISO designates the PIRs',
    ],
    answer: 1,
    explain:
      'In JP 2-0 any staff section may nominate requirements, the J-2 consolidates them and recommends approval and order, and the commander designates the PIRs; in Meridian that maps to any team, the CTI analyst and the CISO. A proposal is not a PIR until the decision maker designates it.',
  },
  {
    id: 'gb-s1-034',
    domain: 'Requirements',
    cognitiveLevel: 'analyze',
    objectiveIds: ['GCTI-3'],
    prompt:
      'For Meridian\'s PIR on attempts to steal propulsion designs, the analyst finds no matching mail or proxy entries for the EEI about entry attempts against Meridian, and proposes closing the PIR as "no threat". What is the BEST objection under JP 2-0?',
    choices: [
      'Mail logs do not record entry attempts, so the search was invalid',
      'Only the CISO may run the searches that feed a priority requirement',
      'A PIR can close only once an RFI has gone to every single source',
      'No single EEI answers its PIR; the judgment needs them all together',
    ],
    answer: 3,
    explain:
      'JP 2-0\'s example breaks one PIR into several EEIs; one negative EEI cannot close the PIR, and this one also asks who is trying and how they get in elsewhere. Mail and proxy logs are exactly the sources for that EEI, so the search was valid; who runs it and RFIs to every source are not the issue.',
  },
  {
    id: 'gb-s1-035',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-3'],
    prompt:
      'At another company, an EEI asks whether any internal host has resolved one of five lookalike domains registered last week. Which source can BEST close that EEI?',
    choices: [
      'WHOIS records of the five domains, showing who registered them',
      'The internal sandbox, showing how a sample behaves when it runs',
      'Internal DNS resolver logs, showing which host resolved a name',
      'An ISAC sharing feed, carrying sector alerts and indicators',
    ],
    answer: 2,
    explain:
      'The requirement decides the source: the EEI asks which internal host resolved a name, and the resolver log records the querying host, the query and the answer. WHOIS describes the registration, the sandbox describes a sample, and an ISAC feed describes the sector; none of them sees the company\'s own lookups.',
  },
  {
    id: 'gb-s1-036',
    domain: 'Requirements',
    cognitiveLevel: 'analyze',
    objectiveIds: ['GCTI-3'],
    prompt:
      'Meridian\'s CMF has no source that sees its suppliers\' security, so PIR-3 (has a supplier been compromised and used as a way in?) is a full gap. A contract for supplier telemetry will take six months. How should this month\'s report BEST handle PIR-3?',
    choices: [
      'Report "no indication of supplier compromise" for this month',
      'State that no source covers suppliers, so it cannot be answered',
      'Drop PIR-3 from the list until the new telemetry is in place',
      'Answer it with EDR data, since the EDR covers every company host',
    ],
    answer: 1,
    explain:
      'A requirement with no source is a gap: until a collection requirement is met, the limitation must be stated in each report that touches suppliers. "No indication" when nobody is looking is absence of evidence presented as evidence of absence. Dropping a PIR because it lacks a source hides the gap, and Meridian\'s EDR sees its own hosts, not the suppliers\'.',
  },

  // ── GCTI-4 · application (F3EAD, acting on intelligence, level) ──────────
  {
    id: 'gb-s1-037',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-4'],
    prompt:
      'At another company, CTI exploits the implant that IR recovered from one laptop, extracts a distinctive mutex name and a fallback C2 domain, and passes them to the SOC. A SOC search then finds the same mutex on a second laptop. In F3EAD as Faint and Harris describe it, what does that hit BEST represent?',
    choices: [
      'The next Find, fed by what the exploitation produced',
      'A second Finish, since the SOC has acted on the target',
      'Part of Disseminate, since the SOC received the data',
      'The end of the cycle, since the main effort is complete',
    ],
    answer: 0,
    explain:
      'Faint and Harris describe exploitation as what lets the team find, fix and finish the next target, so the cycle feeds itself: the hit is a new starting point, the next Find. Disseminating the mutex came before the search, a search is not action on the target, and nothing closes the cycle while new leads appear.',
  },
  {
    id: 'gb-s1-038',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-4'],
    prompt:
      'At another company, an alert points to suspicious beaconing somewhere on one subnet. Before isolating anything, IR uses host telemetry to confirm exactly which laptop and which process are beaconing. In F3EAD, which phase BEST describes this confirmation?',
    choices: ['Find', 'Fix', 'Finish', 'Exploit'],
    answer: 1,
    explain:
      'Fix locates the target in space and time with enough certainty to act. The alert was the Find (a lead on where to look); isolation would be the Finish, and Exploit processes what the action captures afterwards.',
  },
  {
    id: 'gb-s1-039',
    domain: 'Requirements',
    cognitiveLevel: 'analyze',
    objectiveIds: ['GCTI-4'],
    prompt:
      'At another company, the CTI team delivers sharp, timely assessments, but nobody may change a detection rule, apply a patch or start a hunt without waiting for a quarterly change board. Which of Lee\'s requirements for benefiting from threat intelligence is MOST clearly unmet?',
    choices: [
      'Knowing which adversaries have intent, capability and opportunity',
      'Telling generating intelligence apart from consuming it',
      'Being able to act on the intelligence once it arrives',
      'Buying enough external feeds to cover every adversary',
    ],
    answer: 2,
    explain:
      'Lee lists three needs: knowing which adversaries are a threat to you, being able to act on the intelligence, and telling generating from consuming. Here the assessments are good, but nobody can change a rule, patch or hunt in time, so the intelligence stays in a drawer. Buying more feeds is not one of the three.',
  },
  {
    id: 'gb-s1-040',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-4'],
    prompt:
      'At another company, the CTI team learns that a foreign state-owned competitor entering its market appears to hold the company\'s proprietary turbine designs. An assessment of this BEST belongs to which INSA level of intelligence?',
    choices: ['Tactical', 'Operational', 'Technical', 'Strategic'],
    answer: 3,
    explain:
      'INSA\'s strategic examples are a competitor deciding to enter your market and indications that a competitor or foreign government has already acquired your intellectual property, and the audience is the CEO, executives and board who set objectives. Operational covers the adversary\'s campaigns, TTPs and chosen attack path; technical is not one of INSA\'s three levels.',
  },

  // ── Extra items (added after the first pass, thin objectives) ───────────
  {
    id: 'gb-s1-041',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-3'],
    prompt:
      'At another company, an EEI must be answered every Monday for a weekly decision. The only source that sees its indicators is a partner portal that publishes its data once a month. While mapping requirements to sources for the collection plan, what should the analyst BEST conclude?',
    choices: [
      'The EEI is covered, since one source does see its indicators',
      'The source is too slow, so the EEI is not really covered yet',
      'The EEI should become a standing PIR reviewed each quarter',
      'The portal should be dropped, since it serves no requirement',
    ],
    answer: 1,
    explain:
      'A source only covers a requirement if its retention and timeliness are enough for the question; monthly data cannot answer a weekly decision in time, so for that decision the EEI is a gap: seek a timelier source or state the limitation. "Covered" is the trap: mapping a source is not enough. The portal does serve the requirement, only late, and turning an EEI into a PIR confuses the levels.',
  },
  {
    id: 'gb-s1-042',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-3'],
    prompt:
      'At another company, the response to an intrusion moves from finding the intruder to rebuilding the affected network over the next two months. The PIRs approved for the investigation phase are still the only ones on the list. What is the BEST next step under JP 2-0?',
    choices: [
      'Keep the same PIRs, since a PIR stays valid until the quarter ends',
      'Hand the PIRs to the SOC, since rebuilding is an operations task',
      'Add new PIRs to the old ones, keeping every investigation question',
      'Have the decision maker set PIRs for the new phase, retire others',
    ],
    answer: 3,
    explain:
      'JP 2-0 ties PIRs to the phases of an operation and has the decision maker update, eliminate and create them as the situation changes; their number must also fit a finite capability. Keeping or merely piling up the old questions ignores both rules, and passing them to the SOC confuses requirements with tasks.',
  },
  {
    id: 'gb-s1-043',
    domain: 'Requirements',
    cognitiveLevel: 'apply',
    objectiveIds: ['GCTI-1'],
    prompt:
      'At another company, a product ends its key judgment with "Confidence: moderate." and nothing else. Under ICD 203, which addition would BEST improve it?',
    choices: [
      'Saying what drives the doubt: gaps, dated reports, key assumptions',
      'Repeating "moderate" beside each likelihood term in the same line',
      'Swapping "moderate" for a percentage taken from the likelihood scale',
      'Listing every source consulted, with no comment on their quality',
    ],
    answer: 0,
    explain:
      'ICD 203 asks analysts to explain the causes of uncertainty, such as information gaps, the age of the information and reliance on assumptions. Confidence must not share a sentence with a likelihood term and is not a percentage from the likelihood scale; a bare source list does not say why the basis is only moderate.',
  },
  {
    id: 'gb-s1-044',
    domain: 'Requirements',
    cognitiveLevel: 'analyze',
    objectiveIds: ['GCTI-1'],
    prompt:
      'At another company, a CTI lead proposes rating each analyst\'s estimates by how certain the analyst says she feels, on the grounds that "the experts who read the most feel surest and so must be right". Based on Heuer, what is the MOST important flaw?',
    choices: [
      'Self-reported certainty cannot be recorded in any consistent way',
      'Experts read less than juniors, so they are rarely the surest',
      'Beyond a minimum, more reading lifts confidence more than accuracy',
      'Certainty matters only for strategic products, not for tactical ones',
    ],
    answer: 2,
    explain:
      'Heuer argues that once an expert has the minimum information, more of it rarely improves accuracy but does raise confidence, often to overconfidence; feeling sure and being right are different things. The other options attack details the lesson does not support.',
  },
];
