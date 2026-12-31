import { describe, expect, it } from 'vitest';
import { ALL_MODULES, ALL_PLACEMENT, ALL_QUESTIONS, contentSections, sectionById } from './course';
import { isYouTubeBlock, isYouTubeId } from '../lib/youtube';
import { CLASSIFY_DATA, LABS, ORDER_DATA, SELECT_DATA } from './labs';
import { TRACKS } from './tracks';
import { VIDEO_INVENTORY } from './security/video-inventory';
import { GCTI_BANK } from './gcti-bank';
import { PLACEMENT_BLOCK_N } from '../lib/placement';

const norm = (s: string) => s.toLowerCase().replace(/\s+/g, ' ').trim();

describe('content integrity', () => {
  it('questions have 4 choices, a valid answer and an explanation', () => {
    for (const q of ALL_QUESTIONS) {
      expect(q.choices, q.id).toHaveLength(4);
      expect(q.answer, q.id).toBeGreaterThanOrEqual(0);
      expect(q.answer, q.id).toBeLessThan(4);
      expect(q.explain.length, q.id).toBeGreaterThan(20);
    }
  });

  it('inline checks have 4 choices and a valid answer', () => {
    for (const m of ALL_MODULES) {
      for (const b of m.blocks) {
        if (b.t !== 'check') continue;
        expect(b.q.choices, m.id).toHaveLength(4);
        expect(b.q.answer, m.id).toBeGreaterThanOrEqual(0);
        expect(b.q.answer, m.id).toBeLessThan(4);
      }
    }
  });

  it('modules, cards, glossary and labs point at existing sections', () => {
    for (const m of ALL_MODULES) {
      expect(sectionById(m.sectionId), m.id).toBeDefined();
    }
    for (const t of Object.values(TRACKS)) {
      for (const c of t.flashcards) {
        expect(sectionById(c.sectionId), c.id).toBeDefined();
      }
      for (const g of t.glossary) {
        expect(sectionById(g.sectionId), g.term).toBeDefined();
      }
      for (const l of t.labs) {
        expect(sectionById(l.sectionId), l.id).toBeDefined();
      }
    }
  });

  it('lab data exists for every classify/order/select lab', () => {
    for (const l of LABS) {
      if (l.kind === 'classify') expect(CLASSIFY_DATA[l.id], l.id).toBeDefined();
      if (l.kind === 'order') expect(ORDER_DATA[l.id], l.id).toBeDefined();
      if (l.kind === 'select') expect(SELECT_DATA[l.id], l.id).toBeDefined();
    }
  });

  it('classify items only use declared categories', () => {
    for (const [id, d] of Object.entries(CLASSIFY_DATA)) {
      const cats = new Set(d.categories.map((c) => c.id));
      for (const item of d.items) expect(cats.has(item.answer), `${id}: ${item.text}`).toBe(true);
    }
  });

  it('Security+ Domain 1 is complete', () => {
    const d1 = ALL_MODULES.filter((m) => m.sectionId === 'sp1');
    expect(d1.map((m) => m.id)).toEqual([
      'sp1m1', 'sp1m2', 'sp1m3', 'sp1m4', 'sp1m5', 'sp1m6', 'sp1m7',
    ]);
    const qs = d1.flatMap((m) => m.quiz);
    expect(qs.length).toBeGreaterThanOrEqual(40);
    for (const q of qs) expect(q.domain).toBe('General Security Concepts');
    for (const m of d1) {
      expect(m.blocks.filter((b) => b.t === 'check').length, m.id).toBeGreaterThanOrEqual(3);
      expect(m.quiz.length, m.id).toBeGreaterThanOrEqual(6);
    }
    expect(TRACKS.secplus.flashcards.length).toBeGreaterThanOrEqual(25);
    expect(TRACKS.secplus.glossary.length).toBeGreaterThanOrEqual(40);
    expect(TRACKS.secplus.labs.filter((l) => l.sectionId === 'sp1').map((l) => l.id)).toEqual(['spl1a', 'spl1b', 'spl1c']);
  });

  it('Security+ Domain 2 is complete', () => {
    const d2 = ALL_MODULES.filter((m) => m.sectionId === 'sp2');
    expect(d2.map((m) => m.id)).toEqual([
      'sp2m1', 'sp2m2', 'sp2m3', 'sp2m4', 'sp2m5', 'sp2m6', 'sp2m7', 'sp2m8',
    ]);
    const qs = d2.flatMap((m) => m.quiz);
    expect(qs.length).toBeGreaterThanOrEqual(56);
    for (const q of qs) expect(q.domain).toBe('Threats, Vulnerabilities & Mitigations');
    for (const m of d2) {
      expect(m.blocks.filter((b) => b.t === 'check').length, m.id).toBeGreaterThanOrEqual(3);
      expect(m.quiz.length, m.id).toBeGreaterThanOrEqual(7);
    }
    expect(TRACKS.secplus.flashcards.filter((c) => c.sectionId === 'sp2').length).toBeGreaterThanOrEqual(28);
    expect(TRACKS.secplus.glossary.filter((g) => g.sectionId === 'sp2').length).toBeGreaterThanOrEqual(44);
    expect(TRACKS.secplus.labs.filter((l) => l.sectionId === 'sp2').map((l) => l.id)).toEqual(['spl2a', 'spl2b', 'spl2c']);
  });

  it('Security+ Domain 3 is complete', () => {
    const d3 = ALL_MODULES.filter((m) => m.sectionId === 'sp3');
    expect(d3.map((m) => m.id)).toEqual([
      'sp3m1', 'sp3m2', 'sp3m3', 'sp3m4', 'sp3m5', 'sp3m6', 'sp3m7',
    ]);
    const qs = d3.flatMap((m) => m.quiz);
    expect(qs.length).toBeGreaterThanOrEqual(53);
    for (const q of qs) expect(q.domain).toBe('Security Architecture');
    for (const m of d3) {
      expect(m.blocks.filter((b) => b.t === 'check').length, m.id).toBeGreaterThanOrEqual(3);
      expect(m.quiz.length, m.id).toBeGreaterThanOrEqual(7);
    }
    expect(TRACKS.secplus.flashcards.filter((c) => c.sectionId === 'sp3').length).toBeGreaterThanOrEqual(30);
    expect(TRACKS.secplus.glossary.filter((g) => g.sectionId === 'sp3').length).toBeGreaterThanOrEqual(46);
    expect(TRACKS.secplus.labs.filter((l) => l.sectionId === 'sp3').map((l) => l.id)).toEqual(['spl3a', 'spl3b', 'spl3c']);
  });

  it('Security+ Domain 4 is complete', () => {
    const d4 = ALL_MODULES.filter((m) => m.sectionId === 'sp4');
    expect(d4.map((m) => m.id)).toEqual([
      'sp4m1', 'sp4m2', 'sp4m3', 'sp4m4', 'sp4m5', 'sp4m6',
      'sp4m7', 'sp4m8', 'sp4m9', 'sp4m10', 'sp4m11',
    ]);
    const qs = d4.flatMap((m) => m.quiz);
    expect(qs.length).toBeGreaterThanOrEqual(82);
    for (const q of qs) expect(q.domain).toBe('Security Operations');
    for (const m of d4) {
      expect(m.blocks.filter((b) => b.t === 'check').length, m.id).toBeGreaterThanOrEqual(3);
      expect(m.quiz.length, m.id).toBeGreaterThanOrEqual(7);
    }
    expect(TRACKS.secplus.flashcards.filter((c) => c.sectionId === 'sp4').length).toBeGreaterThanOrEqual(36);
    expect(TRACKS.secplus.glossary.filter((g) => g.sectionId === 'sp4').length).toBeGreaterThanOrEqual(55);
    expect(TRACKS.secplus.labs.filter((l) => l.sectionId === 'sp4').map((l) => l.id)).toEqual(['spl4a', 'spl4b', 'spl4c']);
  });

  it('Security+ Domain 5 is complete', () => {
    const d5 = ALL_MODULES.filter((m) => m.sectionId === 'sp5');
    expect(d5.map((m) => m.id)).toEqual([
      'sp5m1', 'sp5m2', 'sp5m3', 'sp5m4', 'sp5m5', 'sp5m6', 'sp5m7', 'sp5m8',
    ]);
    const qs = d5.flatMap((m) => m.quiz);
    expect(qs.length).toBeGreaterThanOrEqual(59);
    for (const q of qs) {
      expect(q.domain).toBe('Security Program Management & Oversight');
    }
    for (const m of d5) {
      expect(m.blocks.filter((b) => b.t === 'check').length, m.id).toBeGreaterThanOrEqual(3);
      expect(m.quiz.length, m.id).toBeGreaterThanOrEqual(7);
    }
    expect(TRACKS.secplus.flashcards.filter((c) => c.sectionId === 'sp5').length).toBeGreaterThanOrEqual(32);
    expect(TRACKS.secplus.glossary.filter((g) => g.sectionId === 'sp5').length).toBeGreaterThanOrEqual(48);
    expect(TRACKS.secplus.labs.filter((l) => l.sectionId === 'sp5').map((l) => l.id)).toEqual(['spl5a', 'spl5b', 'spl5c']);
  });

  it('the whole Security+ track is playable: every content section has questions', () => {
    for (const sec of TRACKS.secplus.sections) {
      if (!sec.boss) continue;
      const qs = ALL_MODULES.filter((m) => m.sectionId === sec.id).flatMap((m) => m.quiz);
      // boss battles draw 12 questions from the section
      expect(qs.length, sec.id).toBeGreaterThanOrEqual(12);
    }
  });

  it('order labs have at least 6 steps', () => {
    for (const [id, d] of Object.entries(ORDER_DATA)) {
      expect(d.steps.length, id).toBeGreaterThanOrEqual(6);
    }
  });

  it('select labs pick exactly pickN good options', () => {
    for (const [id, d] of Object.entries(SELECT_DATA)) {
      expect(d.options.filter((o) => o.good).length, id).toBe(d.pickN);
    }
  });

  it('every track section id carries its track', () => {
    for (const t of Object.values(TRACKS)) {
      for (const s of t.sections) expect(s.track).toBe(t.id);
    }
  });
});

describe('placement blocks', () => {
  it('hold exactly 12 well-formed questions in their own domain', () => {
    for (const b of ALL_PLACEMENT) {
      expect(b.title.length, b.id).toBeGreaterThan(0);
      expect(b.blurb.length, b.id).toBeGreaterThan(0);
      expect(b.questions, b.id).toHaveLength(PLACEMENT_BLOCK_N);
      for (const q of b.questions) {
        expect(q.choices, q.id).toHaveLength(4);
        expect(Number.isInteger(q.answer), q.id).toBe(true);
        expect(q.answer, q.id).toBeGreaterThanOrEqual(0);
        expect(q.answer, q.id).toBeLessThan(4);
        expect(q.explain.length, q.id).toBeGreaterThan(20);
        expect(q.prompt.length, q.id).toBeGreaterThan(0);
        expect(q.domain, q.id).toBe(b.domain);
      }
    }
  });

  it('question ids run contiguously from q1 to q12 with no gaps or extras', () => {
    for (const b of ALL_PLACEMENT) {
      const expected = Array.from({ length: PLACEMENT_BLOCK_N }, (_, i) => `${b.id}q${i + 1}`);
      expect(b.questions.map((q) => q.id), b.id).toEqual(expected);
    }
  });

  it('use the pl- id family and are globally unique', () => {
    const ids = ALL_PLACEMENT.flatMap((b) => [b.id, ...b.questions.map((q) => q.id)]);
    expect(new Set(ids).size).toBe(ids.length);
    for (const id of ids) expect(id.startsWith('pl-'), id).toBe(true);
    const lesson = new Set([
      ...ALL_QUESTIONS.map((q) => q.id),
      ...ALL_MODULES.map((m) => m.id),
    ]);
    for (const id of ids) expect(lesson.has(id), id).toBe(false);
  });

  it('never reuse a lesson question', () => {
    const lesson = new Set(ALL_QUESTIONS.map((q) => norm(q.prompt)));
    for (const b of ALL_PLACEMENT) {
      for (const q of b.questions) {
        expect(lesson.has(norm(q.prompt)), q.id).toBe(false);
      }
    }
  });

  it('point at a section that exists', () => {
    for (const b of ALL_PLACEMENT) {
      expect(sectionById(b.sectionId), b.id).toBeDefined();
    }
  });

  // A track may ship with no placement test at all — the Dashboard, Profile and
  // /placement all check for that and degrade — but a half-covered one would
  // silently leave a section unskippable, so partial coverage is the failure.
  it('a track with a placement test has one block per content section, in order', () => {
    for (const t of Object.values(TRACKS)) {
      if (t.placement.length === 0) continue;
      const secs = contentSections(t.id).map((s) => s.id);
      expect(t.placement.map((b) => b.sectionId), t.id).toEqual(secs);
    }
  });

  it('GCTI and Security+ have one', () => {
    for (const t of [TRACKS.gcti, TRACKS.secplus]) {
      expect(t.placement.length, t.id).toBeGreaterThan(0);
    }
  });
});

describe('lesson videos', () => {
  // Only the fs calls this test needs, typed locally so the suite does not
  // depend on @types/node being installed.
  type Fs = {
    existsSync(path: URL): boolean;
    statSync(path: URL): { size: number };
    readFileSync(path: URL, encoding: 'utf8'): string;
  };
  const loadFs = async (): Promise<Fs> => import(/* @vite-ignore */ ['node', 'fs'].join(':'));
  const publicFile = (path: string) => new URL(`../../public/${path}`, import.meta.url);

  // Every t:'video' block from all tracks, with the lesson that embeds it.
  const allVideos = ALL_MODULES.flatMap((m) =>
    m.blocks.flatMap((b) => (b.t === 'video' ? [{ module: m.id, block: b }] : [])),
  );
  const videos = allVideos.flatMap((v) => (isYouTubeBlock(v.block) ? [] : [{ module: v.module, block: v.block }]));
  const youtubeVideos = allVideos.flatMap((v) => (isYouTubeBlock(v.block) ? [{ module: v.module, block: v.block }] : []));
  const moduleOf = (src: string) => videos.find((v) => v.block.src === src)?.module;

  it('the explainers sit in the lessons the video plan puts them in', () => {
    expect(moduleOf('videos/siem-blue-team.mp4')).toBe('sp4m6');
    expect(moduleOf('videos/forense-adquisicion.mp4')).toBe('sp4m11');
    expect(youtubeVideos.find((v) => v.block.youtube === 'rwMIu0XBoWQ')?.module).toBe('s2m3');
    // V4 continues V3's E7 pivots, before Lab 3A: the order is video, then lab
    expect(youtubeVideos.find((v) => v.block.youtube === '69gfP6duB00')?.module).toBe('s3m3');
    // V5 walks the Halden case through the phases, right after the table of phases and classic errors
    expect(youtubeVideos.find((v) => v.block.youtube === 'AvtZI9iylQc')?.module).toBe('sp4m10');
    // V5b tests the new plan and goes hunting, after the threat-hunting check and before the closing paragraph
    expect(youtubeVideos.find((v) => v.block.youtube === 'dzLWHM7VpsI')?.module).toBe('sp4m10');
    // V7 reads s2m5's process tree, right before the checks that ask about the same tree
    expect(youtubeVideos.find((v) => v.block.youtube === 'mRNyVVrRujw')?.module).toBe('s2m5');
    // V6 gathers identity and access in the port, after the MFA check and before the exam note
    expect(youtubeVideos.find((v) => v.block.youtube === 'RdUWXFQxOkY')?.module).toBe('sp4m8');
    // V8 closes s3m5's STIX/TAXII half, after the TAXII-vs-STIX check and before YARA
    expect(youtubeVideos.find((v) => v.block.youtube === 'jNqhrLgGFmY')?.module).toBe('s3m5');
    // AP05 writes the ALRTDEMO rule in s3m5's complementary YARA part, after FP/FN and overfitting and before the editor
    // steps; AP06 runs it with the real engine and prepares the hand-off, after the two practice checks
    expect(youtubeVideos.find((v) => v.block.youtube === 'fl02bWFRSUc')?.module).toBe('s3m5');
    expect(youtubeVideos.find((v) => v.block.youtube === '2KXShpLy67s')?.module).toBe('s3m5');
    // V9 sums up s4m3 after its checks and hands over to Lab 4B: lesson, checks, video, lab
    expect(youtubeVideos.find((v) => v.block.youtube === 'Q2-pG0ALFKI')?.module).toBe('s4m3');
    // V23 sums up s4m5 (the three levels, false flags and when a name is worth it) after its checks, before the exam note
    expect(youtubeVideos.find((v) => v.block.youtube === 'Q2Xk9Lczm6U')?.module).toBe('s4m5');
    // V10 reads one night's three trails in sp2m7, after the 900-accounts check and before the closing paragraph
    expect(youtubeVideos.find((v) => v.block.youtube === 'k51SLJxEiPc')?.module).toBe('sp2m7');
    // V11 gathers sp1m6 at its end, after the steganography-to-blockchain list and before the paragraph that hands over to PKI
    expect(youtubeVideos.find((v) => v.block.youtube === 'SAx6KSeEOwU')?.module).toBe('sp1m6');
    // V12 replays sp1m7's chain and revocation in a console, after the OCSP stapling check and before key escrow
    expect(youtubeVideos.find((v) => v.block.youtube === 'IlOHl8Lmq_w')?.module).toBe('sp1m7');
    // V13 sums up s2m1 after the demo's checks and before the paragraph that hands over to Courses of Action and s2m4
    expect(youtubeVideos.find((v) => v.block.youtube === '5pGLeaGeT7c')?.module).toBe('s2m1');
    // V22 sums up s2m2 (the verbs, the matrix and the price of each action) after its checks and sends to Lab 2C
    expect(youtubeVideos.find((v) => v.block.youtube === 'ghNoHuq7GIk')?.module).toBe('s2m2');
    // V16 draws sp3m4's zones, placement and failure modes on the port, after the mirror-port check and before the
    // paragraph that hands over to firewalls and VPNs (sp3m5)
    expect(youtubeVideos.find((v) => v.block.youtube === '64jGEA0_ttM')?.module).toBe('sp3m4');
    // V17 walks sp3m5's three ways in (802.1X, site-to-site IPSec, remote access), after the full-tunnel check and
    // before the exam note
    expect(youtubeVideos.find((v) => v.block.youtube === 'HzzY9C4cDNw')?.module).toBe('sp3m5');
    // V20 replays sp1m3's flow in the port (a request to the ERP and who decides what), after the adaptive identity
    // check and before the paragraph that goes down to physical security
    expect(youtubeVideos.find((v) => v.block.youtube === 'u87izuH2GJc')?.module).toBe('sp1m3');
    // V21 shows sp4m2's wireless section in the port (the signal that spills, SAE, enterprise mode and EAP), after the
    // WPA3-Enterprise check and before mobile devices
    expect(youtubeVideos.find((v) => v.block.youtube === '9qoRWsqMzps')?.module).toBe('sp4m2');
    // V14 turns s2m4's events into threads and groups, after the last check (Victim 2's partial thread) and before
    // the campaign callout that sends the learner to Labs 2A and 2B
    expect(youtubeVideos.find((v) => v.block.youtube === 'pjGQiqy0CdE')?.module).toBe('s2m4');
    // V15 triages the sandbox report after the triage paragraph and before the four checks on its data
    expect(youtubeVideos.find((v) => v.block.youtube === 'Xbd_x8mOAqc')?.module).toBe('s3m2');
    // V18 triages a new report after sp4m5's September example and before the paragraph that closes the cycle
    expect(youtubeVideos.find((v) => v.block.youtube === 'P9nft88qkZs')?.module).toBe('sp4m5');
    // V19 walks sp2m4's three text boxes after the stored-XSS check and before the exam note on the two reflexes
    expect(youtubeVideos.find((v) => v.block.youtube === '5yD7BO4UYGQ')?.module).toBe('sp2m4');
    // V25 puts numbers on R-014 (SLE, ALE and the control against the ALE), after the last check of sp5m3 and before
    // the paragraph that hands over to the risk register
    expect(youtubeVideos.find((v) => v.block.youtube === 'KEDZnHP4rZE')?.module).toBe('sp5m3');
    // V26 replays sp5m4's BIA (what is promised and what is measured), after the last check and before the paragraph
    // that hands over to third parties
    expect(youtubeVideos.find((v) => v.block.youtube === 'szeeKG5zfYI')?.module).toBe('sp5m4');
    // V24 replays sp3m7's recovery in the port (sites, tests and the backup that is not a copy until restored), after
    // the ransomware check and before the paragraph that closes Domain 3
    expect(youtubeVideos.find((v) => v.block.youtube === 'JPPAYkZb_ds')?.module).toBe('sp3m7');
    // V27 reads s5m3's YARA condition and Sigma rule (what each one looks at and what breaks it), after the first
    // check (any of $s*) and before STIX/TAXII
    expect(youtubeVideos.find((v) => v.block.youtube === 'OHxUu9cjnVA')?.module).toBe('s5m3');
    // V28, the first case-and-exam video, puts sp1m1's two labels (category and type) on three port controls with three
    // exam-style questions, after the «Deterrent no es preventive» callout and before the paragraph that hands over to sp1m2
    expect(youtubeVideos.find((v) => v.block.youtube === 'y9bjWKwN5fg')?.module).toBe('sp1m1');
    // V29, a case-and-exam capsule, asks what each identification method can and cannot see (scans with and without an
    // account, SAST/DAST/SBOM, threat feeds), after sp4m4's «En la Autoridad Portuaria de Halden» callout and before the
    // paragraph that hands over to sp4m5
    expect(youtubeVideos.find((v) => v.block.youtube === 'TuXDvIcJOj0')?.module).toBe('sp4m4');
    // V30 takes sp4m1's baseline to the port (establish, deploy and maintain, each target by its channel, and OT
    // compensated until it can be patched) with three exam-style questions, after the Halden callout and before the
    // paragraph that hands over to sp4m2
    expect(youtubeVideos.find((v) => v.block.youtube === 'NO2ZOT2crCo')?.module).toBe('sp4m1');
    // V32 follows one network disk through sp4m3's asset life (found by enumeration, given an owner and a classification,
    // retired by sanitization or destruction with its certificate) with three exam-style questions, after the Halden
    // callout and before the paragraph that hands over to sp4m4
    expect(youtubeVideos.find((v) => v.block.youtube === '1JFdRT7Gkxs')?.module).toBe('sp4m3');
    // AP01 (practical series) follows the Graph flow of sp4m8's practical expansion, before the solved case and its check
    expect(youtubeVideos.find((v) => v.block.youtube === 'X8REnX3XQ7A')?.module).toBe('sp4m8');
    // AP02 closes sp4m10's practical expansion in the same way: after revocation and CAE, before the solved case
    expect(youtubeVideos.find((v) => v.block.youtube === 'Ucj3DFO_oak')?.module).toBe('sp4m10');
    // AP03 compares Faro, Atlas and Eco against two requirements, after s3m1's pilot table and before the step-by-step resolution
    expect(youtubeVideos.find((v) => v.block.youtube === 'Vh8xJjYALqQ')?.module).toBe('s3m1');
    // AP04 follows sample A from the hash to a defensible relation, after s3m2's «sin premium o sin datos» paragraph and before the solved case
    expect(youtubeVideos.find((v) => v.block.youtube === 'CB-TTDBRF3I')?.module).toBe('s3m2');
    // AP07 compares Bruma, Cobalto and Duna by unit and relevance, after s4m4's dataset table and before the step-by-step resolution
    expect(youtubeVideos.find((v) => v.block.youtube === 'DBcK-Y0WItM')?.module).toBe('s4m4');
    // G02 gives the board and the SOC each its own product and builds the Sliding Scale in order, after s1m3's exam
    // note on the scale, followed by the «Si comparas con el vídeo» callout and then the threat-hunting check
    expect(youtubeVideos.find((v) => v.block.youtube === 'FW0X9_djBv4')?.module).toBe('s1m3');
    // G08 reads the five TLP marks, replays the AMBER fumble and closes on reciprocity, after s3m4's paragraph on
    // sharing communities and before the one on vendor reports
    expect(youtubeVideos.find((v) => v.block.youtube === 'mHSJuJ_reKE')?.module).toBe('s3m4');
    // dato-a-juicio climbs from a bare IP to a judgment, then splits threat (intent, capability, opportunity) from risk,
    // at the end of s1m1 after «Lo esencial» and before the paragraph that hands over to s1m2
    expect(youtubeVideos.find((v) => v.block.youtube === 'qNNJgHIN9KY')?.module).toBe('s1m1');
    // producto-bluf ships the 11:40 UTC flash alert, puts the BLUF first and reads the ICD 203 bands apart from
    // confidence, at the end of s5m1's base blocks after the strategic-assessment check
    expect(youtubeVideos.find((v) => v.block.youtube === 'JAbH56on6CA')?.module).toBe('s5m1');
    // ciclo-pir walks the six phases of the lifecycle and writes the first PIRs for Meridian's CISO, after s1m4's
    // F3EAD paragraphs, followed by the «Si comparas con el vídeo» callout and then the second check
    expect(youtubeVideos.find((v) => v.block.youtube === 'rM8Syyp6JlM')?.module).toBe('s1m4');
    // sesgos-analista puts a name to four shortcuts (anchoring, confirmation, availability, mirror imaging), at the
    // end of s4m1 after the exam note and before the six questions
    expect(youtubeVideos.find((v) => v.block.youtube === '0CKs-L9M-Ts')?.module).toBe('s4m1');
    // falacias-cti separates bias from fallacy and marks the authority, circular and feed-echo steps, at the end of
    // s4m2 after the exam note and before the six questions
    expect(youtubeVideos.find((v) => v.block.youtube === 'nWKR9OGxHdY')?.module).toBe('s4m2');
    // V35 sorts sp2m1's six threat actors into three pairs (the attributes give the pair, the motivation picks one of
    // the two) with three exam-style questions, after the Halden callout and before the paragraph that hands over to
    // sp2m2's vectors
    expect(youtubeVideos.find((v) => v.block.youtube === 'aODnqnaMy7w')?.module).toBe('sp2m1');
    // V36 draws sp2m2's map of ways in at the port (the attack surface, one path seen up close, the supplier nobody at
    // the desk controls) with three exam-style questions, after the managed-service-provider check and before the
    // paragraph that hands over to social engineering
    expect(youtubeVideos.find((v) => v.block.youtube === 'E0iZgu8LxHo')?.module).toBe('sp2m2');
    // V34, a case-and-exam principal, reads sp2m3's social engineering by how it arrives, what it asks for, who it
    // pretends to be and whether it knows it lies, with four exam-style questions, after the «Misinformation no es
    // disinformation» callout and before the paragraph that hands over to vulnerabilities
    expect(youtubeVideos.find((v) => v.block.youtube === '-a8r3pd_Ilo')?.module).toBe('sp2m3');
    // V38 asks where sp2m5's flaw was born (the shared machine, the cloud's layers, the phone in the pocket) with three
    // exam-style questions, after the «Cómo clasificar rápido en el examen» callout and before the rooting and side
    // loading check
    expect(youtubeVideos.find((v) => v.block.youtube === 'l0uQFtEGN4s')?.module).toBe('sp2m5');
    // V37 picks sp2m8's BEST mitigation by the cause (what really failed, where the device is, whether it should be
    // there at all) with three exam-style questions, after the «Nota de examen: tres reflejos» callout and before the
    // paragraph that closes Domain 2
    expect(youtubeVideos.find((v) => v.block.youtube === 'H7-dijBeFfs')?.module).toBe('sp2m8');
    // V45, now the first video of sp3 in course order, walks sp3m1's three decisions before a new cloud app (IaC with
    // the secrets outside, a serverless function and how to watch it, microservices that check who calls) with three
    // exam-style questions, after the Halden callout and before the paragraph that hands over to sp3m2
    expect(youtubeVideos.find((v) => v.block.youtube === 'vUBVKXDS9HM')?.module).toBe('sp3m1');
    // V46 takes sp3m2's proposal to move two office apps from VMs to containers (what is fixed in the image, what the
    // shared host kernel keeps, where it lives vs. who manages it) with three exam-style questions, after the Halden
    // callout and before the paragraph that hands over to sp3m3
    expect(youtubeVideos.find((v) => v.block.youtube === '8r0OvoLgKTk')?.module).toBe('sp3m2');
    // V33 names sp2m6's malware from what it does (how it moves, what it does inside, what it hides or waits for, what
    // betrays a machine) with five exam-style questions, after the «Halden, turno de noche» callout and before the
    // paragraph that hands over to sp2m7's attacks
    expect(youtubeVideos.find((v) => v.block.youtube === 'PbBKS_xuJ68')?.module).toBe('sp2m6');
    // V31 tells sp4m9's automation from its orchestration (one task or a whole flow, SOAR, what a failing flow costs) with
    // three exam-style questions, after the last check (the service account of the orchestration platform) and before the
    // paragraph that hands over to incident response
    expect(youtubeVideos.find((v) => v.block.youtube === 'G5ywhPJ7LbQ')?.module).toBe('sp4m9');
    // V49 takes sp1m2's four ideas (what breaks, who touches it, how much is missing) through a port case with three
    // exam-style questions, after the last check (the gap analysis after an acquisition) and before the paragraph that
    // hands over to Zero Trust
    expect(youtubeVideos.find((v) => v.block.youtube === 'X-ObxPQZZHc')?.module).toBe('sp1m2');
    // V50 walks sp1m4's plan from the street to the bait with three exam-style questions, after the «Un señuelo mal
    // aislado es una puerta real» callout and before the paragraph that hands over to change management
    expect(youtubeVideos.find((v) => v.block.youtube === 'DOxNzxPHibQ')?.module).toBe('sp1m4');
    // V51 follows one change from start to finish with three exam-style questions, after sp1m5's last check (the Git
    // repository of firewall configurations) and before the paragraph that hands over to cryptography
    expect(youtubeVideos.find((v) => v.block.youtube === 'ZLeS-1X4ypg')?.module).toBe('sp1m5');
    // V48 asks where the data is and what protects it with three exam-style questions, after the «los tres cortes que
    // más caen del 3.3» exam note and before the paragraph that hands over to sp3m7
    expect(youtubeVideos.find((v) => v.block.youtube === '7TqjjnbP56c')?.module).toBe('sp3m6');
    // V47 asks three questions of what must not stop (what rules, does it answer in time and fit, is there a patch and can
    // it go on) over a crane on the port's quay, with three exam-style questions, after sp3m3's last check (the buoy
    // sensors) and before the paragraph that hands over to sp3m4
    expect(youtubeVideos.find((v) => v.block.youtube === 'qANC8-P3v1Y')?.module).toBe('sp3m3');
    // V40 sorts four papers into policy, standard, procedure and guideline, with three exam-style questions, after the
    // port callout and before the paragraph that hands over to sp5m2
    expect(youtubeVideos.find((v) => v.block.youtube === 'OiJ6X0-nKGY')?.module).toBe('sp5m1');
    // V41 asks who decides, who applies and who answers over the passenger list, with three exam-style questions, after
    // sp5m2's last check and before the paragraph that hands over to sp5m3
    expect(youtubeVideos.find((v) => v.block.youtube === '1Im0etwQFE8')?.module).toBe('sp5m2');
    // V42 weighs a vendor's evidence, what falls before and after signing and what each paper fixes, with three
    // exam-style questions, after the port callout and before the paragraph that hands over to sp5m6
    expect(youtubeVideos.find((v) => v.block.youtube === 'gJ6zP3VOesw')?.module).toBe('sp5m5');
    // V43 looks before launching, cares afterwards and deletes on time, with three exam-style questions, after the port
    // callout and before the paragraph that hands over to sp5m7
    expect(youtubeVideos.find((v) => v.block.youtube === 'S9yW5SeLShc')?.module).toBe('sp5m6');
    // V39 tells declaring from proving and the four ways to test, with five exam-style questions, after the last check
    // of sp5m7 and before the paragraph that hands over to the awareness lesson
    expect(youtubeVideos.find((v) => v.block.youtube === 'mvQK4M8kc_8')?.module).toBe('sp5m7');
    // V44 asks why somebody did it, what is measured and for whom, with three exam-style questions, after sp5m8's last
    // check and before the paragraph that closes the five domains
    expect(youtubeVideos.find((v) => v.block.youtube === 'actmHdOKvEY')?.module).toBe('sp5m8');
    // V54 walks the triage assistant of Halden: what it may do, with which permissions and who checks it, after the
    // guided example and before the optional checks
    expect(youtubeVideos.find((v) => v.block.youtube === 'ZH078lxIDFs')?.module).toBe('sp7m3');
    // V57 maps the SY0-701 objectives onto the SY0-801 draft as a supermarket being refitted, after the gap analysis check
    // and before the short task its closing card points at
    expect(youtubeVideos.find((v) => v.block.youtube === 'uOraRdyoDWA')?.module).toBe('sp7m1');
    // V53 hides an order in a document for Halden's assistant and limits the damage outside the model, after the
    // «Idea para llevarte» callout and before the optional checks
    expect(youtubeVideos.find((v) => v.block.youtube === '9Jfuq0WloDc')?.module).toBe('sp7m2');
    // V55 follows a QR poster to a stolen session token and impossible travel, after the guided scenario's list and
    // before the optional checks
    expect(youtubeVideos.find((v) => v.block.youtube === 'kOotP93kQn8')?.module).toBe('sp7m4');
    // V52 practises how to answer five exam questions from different domains, after the check on the two domains that
    // make half the exam and before the study plan that sends the learner to the mock exam
    expect(youtubeVideos.find((v) => v.block.youtube === 'ArrQwo4oHeY')?.module).toBe('sp6m1');
    // V56 follows a key written in code to a public repository and secrets scanning, after «Para recordar» and before
    // the first check
    expect(youtubeVideos.find((v) => v.block.youtube === 'uavP1_CfUBI')?.module).toBe('sp7m5');
    // V58 reaches a cut-off device out of band and keeps backups immutable, after the backups paragraph and before the
    // checks of the last part
    expect(youtubeVideos.find((v) => v.block.youtube === 'KpabKLc4DgA')?.module).toBe('sp7m6');
    // V59 walks an extortion note through negotiation and notification, after the last check and before «Tarea breve»
    expect(youtubeVideos.find((v) => v.block.youtube === 'fgwIidduN64')?.module).toBe('sp7m7');
    // casos-espejo pairs each of the five historical cases with what it taught, after s5m4's side-by-side table and
    // before the first check
    expect(youtubeVideos.find((v) => v.block.youtube === 'R8Wz-jIkG6U')?.module).toBe('s5m4');
    // feedback-madurez tells vanity metrics from outcome metrics and walks the maturity stages, after s5m5's maturity
    // list and before the first check
    expect(youtubeVideos.find((v) => v.block.youtube === '4HCiCUA9itY')?.module).toBe('s5m5');
    // Redes y ENS: trama-arcedo walks encapsulation, ARP and TCP/UDP, after op1m1's last check and before the exam
    // callout; vlan-arcedo walks access, trunk and native VLAN, after op1m3's last check and before the Security+ link
    expect(youtubeVideos.find((v) => v.block.youtube === '2nfwf0chOAk')?.module).toBe('op1m1');
    expect(youtubeVideos.find((v) => v.block.youtube === 'U1RSSBd7o1A')?.module).toBe('op1m3');
    // wan-wifi-arcedo walks the MPLS lane against the VPN over Internet, channels 1-6-11 and the WLAN controller, after
    // op1m5's last check and before the wifi-security link
    expect(youtubeVideos.find((v) => v.block.youtube === '9lfwX1PgpaA')?.module).toBe('op1m5');
    // subredes-arcedo reads a prefix, splits the office block with VLSM, exits with PAT and drops broadcast in IPv6,
    // after op1m2's last check and before the exam callout
    expect(youtubeVideos.find((v) => v.block.youtube === 'oTPcjIaQG1M')?.module).toBe('op1m2');
    // ipsec-arcedo explains SAs, ESP against AH, IKEv2, NAT-T and the MTU/MSS sum of the backup tunnel, after op2m2's
    // last check and before the links
    expect(youtubeVideos.find((v) => v.block.youtube === 'rqEM506Rmms')?.module).toBe('op2m2');
    // tls-arcedo tells offload, re-encryption and passthrough apart, then SNI/ALPN in the clear and who asks for a client
    // certificate, after op4m5's last check and before the links
    expect(youtubeVideos.find((v) => v.block.youtube === 'rekJkKjUyUE')?.module).toBe('op4m5');
    // capa7-arcedo reads Host against SNI, tells who the client was (Forwarded, X-Forwarded-For, PROXY protocol) and what
    // persistence does and does not save, after op4m3's closing Consorcio callout
    expect(youtubeVideos.find((v) => v.block.youtube === 'OH760euzKNs')?.module).toBe('op4m3');
    // dhcp-arcedo goes from DORA to T1/T2, the relay and failover, then the DHCPv6 M and O flags and DHCP snooping, after
    // op3m3's closing «Lo que más se confunde» callout
    expect(youtubeVideos.find((v) => v.block.youtube === 'X5GBa3UTuWg')?.module).toBe('op3m3');
    // rutas-arcedo goes from longest prefix to administrative distance, the floating static, OSPF, BGP and VRRP, after op1m4's
    // closing «Cómo cae en un examen» callout
    expect(youtubeVideos.find((v) => v.block.youtube === 'AB0EQZzYFew')?.module).toBe('op1m4');
    // dns-ad-arcedo goes from split horizon and forwarders to the SRV records, dynamic update and TSIG, DNSSEC's chain of trust
    // and DoT/DoH, after op3m2's closing «Lo que más se confunde» callout
    expect(youtubeVideos.find((v) => v.block.youtube === 'u_-C-o05vu8')?.module).toBe('op3m2');
  });

  it('links the eight published NTP chapters to the player in op3m4', () => {
    const video = youtubeVideos.find((v) => v.block.youtube === 'K87EvevUQjk');
    expect(video?.module).toBe('op3m4');
    expect(video?.block.transcript).toBe('videos/hora-arcedo-transcript.txt');
    const lesson = ALL_MODULES.find((m) => m.id === 'op3m4')!;
    const links = lesson.blocks.flatMap((b) => b.t === 'links' ? b.items : [])
      .filter(({ href }) => href.includes('video=hora-arcedo'));
    expect(links.map(({ href }) => href)).toEqual(
      [0, 27, 73, 104, 165, 204, 248, 283].map((s) => `/learn/op3m4?video=hora-arcedo&start=${s}`),
    );
  });

  it('links the eight DNS chapters to the player in op3m1', () => {
    const video = youtubeVideos.find((v) => v.block.youtube === 'RRg4Kg3EB_o');
    expect(video?.module).toBe('op3m1');
    expect(video?.block.transcript).toBe('videos/dns-arcedo-transcript.txt');
    const lesson = ALL_MODULES.find((m) => m.id === 'op3m1')!;
    const links = lesson.blocks.flatMap((b) => b.t === 'links' ? b.items : [])
      .filter(({ href }) => href.includes('video=dns-arcedo'));
    expect(links.map(({ href }) => href)).toEqual(
      [0, 19, 72, 111, 161, 200, 253, 287].map((s) => `/learn/op3m1?video=dns-arcedo&start=${s}`),
    );
  });

  it('links the ten Active Directory chapters to the player in op5m2', () => {
    const video = youtubeVideos.find((v) => v.block.youtube === '8gpdCmWsv-4');
    expect(video?.module).toBe('op5m2');
    expect(video?.block.transcript).toBe('videos/dominio-arcedo-transcript.txt');
    const lesson = ALL_MODULES.find((m) => m.id === 'op5m2')!;
    const links = lesson.blocks.flatMap((b) => b.t === 'links' ? b.items : [])
      .filter(({ href }) => href.includes('video=dominio-arcedo'));
    expect(links.map(({ href }) => href)).toEqual(
      [0, 23, 94, 137, 205, 242, 308, 348, 419, 464].map((s) => `/learn/op5m2?video=dominio-arcedo&start=${s}`),
    );
  });

  it('links the eleven 802.1X chapters to the player in op3m5', () => {
    const video = youtubeVideos.find((v) => v.block.youtube === 'Aor4MQ20NgA');
    expect(video?.module).toBe('op3m5');
    expect(video?.block.transcript).toBe('videos/acceso-red-arcedo-transcript.txt');
    const lesson = ALL_MODULES.find((m) => m.id === 'op3m5')!;
    const links = lesson.blocks.flatMap((b) => b.t === 'links' ? b.items : [])
      .filter(({ href }) => href.includes('video=acceso-red-arcedo'));
    expect(links.map(({ href }) => href)).toEqual(
      [0, 19, 71, 126, 162, 217, 255, 295, 332, 389, 433].map((s) => `/learn/op3m5?video=acceso-red-arcedo&start=${s}`),
    );
  });

  it('links the ten LDAP bind chapters to the player in op5m1', () => {
    const video = youtubeVideos.find((v) => v.block.youtube === 'T6X4w4bbNG8');
    expect(video?.module).toBe('op5m1');
    expect(video?.block.transcript).toBe('videos/bind-arcedo-transcript.txt');
    const lesson = ALL_MODULES.find((m) => m.id === 'op5m1')!;
    const links = lesson.blocks.flatMap((b) => b.t === 'links' ? b.items : [])
      .filter(({ href }) => href.includes('video=bind-arcedo'));
    expect(links.map(({ href }) => href)).toEqual(
      [0, 20, 73, 112, 178, 216, 284, 322, 380, 420].map((s) => `/learn/op5m1?video=bind-arcedo&start=${s}`),
    );
  });

  it('links the twelve layer-2 VPN and Red SARA chapters to the player in op2m5', () => {
    const video = youtubeVideos.find((v) => v.block.youtube === 'i0nUK2rw9Y4');
    expect(video?.module).toBe('op2m5');
    expect(video?.block.transcript).toBe('videos/capa2-sara-arcedo-transcript.txt');
    const lesson = ALL_MODULES.find((m) => m.id === 'op2m5')!;
    const links = lesson.blocks.flatMap((b) => b.t === 'links' ? b.items : [])
      .filter(({ href }) => href.includes('video=capa2-sara-arcedo'));
    expect(links.map(({ href }) => href)).toEqual(
      [0, 23, 86, 124, 204, 252, 297, 340, 376, 412, 439, 473].map((s) => `/learn/op2m5?video=capa2-sara-arcedo&start=${s}`),
    );
  });

  it('links the ten maturity and compensating-measures chapters to the player in op6m3', () => {
    const video = youtubeVideos.find((v) => v.block.youtube === 'lyrEK4FqLOc');
    expect(video?.module).toBe('op6m3');
    expect(video?.block.transcript).toBe('videos/compensar-arcedo-transcript.txt');
    const lesson = ALL_MODULES.find((m) => m.id === 'op6m3')!;
    const links = lesson.blocks.flatMap((b) => b.t === 'links' ? b.items : [])
      .filter(({ href }) => href.includes('video=compensar-arcedo'));
    expect(links.map(({ href }) => href)).toEqual(
      [0, 19, 73, 115, 177, 213, 269, 310, 355, 397].map((s) => `/learn/op6m3?video=compensar-arcedo&start=${s}`),
    );
  });

  it('links the eleven zero-trust and bastion chapters to the player in op2m3', () => {
    const video = youtubeVideos.find((v) => v.block.youtube === 'F-7UE-eRAm8');
    expect(video?.module).toBe('op2m3');
    expect(video?.block.transcript).toBe('videos/confianza-cero-arcedo-transcript.txt');
    const lesson = ALL_MODULES.find((m) => m.id === 'op2m3')!;
    const links = lesson.blocks.flatMap((b) => b.t === 'links' ? b.items : [])
      .filter(({ href }) => href.includes('video=confianza-cero-arcedo'));
    expect(links.map(({ href }) => href)).toEqual(
      [0, 19, 61, 102, 138, 208, 249, 320, 358, 409, 445].map((s) => `/learn/op2m3?video=confianza-cero-arcedo&start=${s}`),
    );
  });

  it('every list of chapters opens the player of its own lesson at each chapter of a video it shows', () => {
    const lists = ALL_MODULES.flatMap((m) =>
      m.blocks.flatMap((b) => {
        const links = b.t === 'links' ? b.items.map((i) => i.href).filter((href) => href.includes('?video=')) : [];
        return links.length ? [{ lesson: m, links }] : [];
      }),
    );
    expect(lists.length).toBeGreaterThan(0);
    for (const { lesson, links } of lists) {
      const id = new URLSearchParams(links[0].split('?')[1]).get('video');
      const video = VIDEO_INVENTORY.find((v) => v.id === id);
      expect(lesson.blocks.some((b) => b.t === 'video' && b.transcript === video?.transcript), `${lesson.id} · ${id}`).toBe(true);
      expect(links).toEqual(video?.chapters.map((c) => `/learn/${lesson.id}?video=${id}&start=${c.start}`));
    }
  });

  it('every video block points at relative public assets that exist', async () => {
    expect(videos.length).toBeGreaterThan(0);
    const fs = await loadFs();
    for (const { module, block } of videos) {
      const assets = [
        [block.src, /\.mp4$/],
        [block.poster, /\.(png|jpe?g|webp)$/],
        [block.transcript, /\.txt$/],
        [block.captions, /\.vtt$/],
      ] as const;
      for (const [path, ext] of assets) {
        const where = `${module}: ${path}`;
        expect(path, where).toMatch(ext);
        expect(path.startsWith('/') || path.includes('..'), where).toBe(false);
        expect(fs.existsSync(publicFile(path)), where).toBe(true);
      }
      expect(block.title.trim().length, module).toBeGreaterThan(0);
      expect(fs.statSync(publicFile(block.src)).size, block.src).toBeLessThan(50 * 1024 * 1024);
      expect(fs.readFileSync(publicFile(block.transcript), 'utf8').length, block.transcript).toBeGreaterThan(200);
      // WEBVTT header, a blank line, then the first cue (any identifier) and its timing.
      expect(fs.readFileSync(publicFile(block.captions), 'utf8'), block.captions).toMatch(
        /^WEBVTT\r?\n\r?\n[^\r\n]+\r?\n\d\d:\d\d:\d\d\.\d{3} --> /,
      );
    }
  });

  // Report slow or missing local resources by lesson. The timeout applies to
  // a single block, independently of the size of the growing course catalog.
  it.each(youtubeVideos)(
    'YouTube block in $module ($block.youtube) has a valid id, poster and transcript in public/',
    async ({ module, block }) => {
      const fs = await loadFs();
      expect(isYouTubeId(block.youtube), `${module}: ${block.youtube}`).toBe(true);
      for (const [path, ext] of [[block.poster, /\.(png|jpe?g|webp)$/], [block.transcript, /\.txt$/]] as const) {
        expect(path, module).toMatch(ext);
        expect(path.startsWith('/') || path.includes('..'), module).toBe(false);
        expect(fs.existsSync(publicFile(path)), `${module}: ${path}`).toBe(true);
      }
      expect(fs.readFileSync(publicFile(block.transcript), 'utf8').length, block.transcript).toBeGreaterThan(200);
    },
  );

  it('no two video blocks share an asset', () => {
    const paths = [
      ...videos.flatMap(({ block }) => [block.src, block.poster, block.transcript, block.captions]),
      ...youtubeVideos.flatMap(({ block }) => [block.youtube, block.poster, block.transcript]),
    ];
    expect(new Set(paths).size).toBe(paths.length);
  });
});

describe('GCTI answer-length cues', () => {
  // Choices are shuffled on screen, but length still gave the answer away: the
  // key was the longest option in 178 of 210 quiz questions (2026-11-30 audit).
  type Item = { id: string; choices: string[]; answer: number };
  const quiz: Item[] = TRACKS.gcti.modules.flatMap((m) => m.quiz);
  const checks: Item[] = TRACKS.gcti.modules.flatMap((m) =>
    m.blocks.flatMap((b, i) =>
      b.t === 'check' && !b.q.optional
        ? [{ id: `${m.id}#${i}`, choices: b.q.choices, answer: b.q.answer }]
        : [],
    ),
  );
  const measure = (items: Item[]) => {
    let longest = 0;
    let shortest = 0;
    const standOut: string[] = [];
    for (const q of items) {
      const len = q.choices.map((c) => c.length);
      const key = len[q.answer];
      const others = len.filter((_, i) => i !== q.answer);
      if (key > Math.max(...others)) longest++;
      if (key < Math.min(...others)) shortest++;
      if (key >= 1.3 * Math.max(...others) || key <= 0.6 * Math.min(...others)) standOut.push(q.id);
    }
    return { longest, shortest, standOut, n: items.length };
  };

  for (const [name, items] of [
    ['quiz', quiz],
    ['checkpoints', checks],
    ['bank', GCTI_BANK.map((q) => ({ id: q.id, choices: q.choices, answer: q.answer }))],
  ] as const) {
    it(`${name}: the key is not usually the longest or the shortest option`, () => {
      const r = measure(items);
      if (r.n === 0) return; // the GCTI bank is empty until a section is deepened
      // Chance level with four options is 25 %.
      expect(r.longest / r.n, `${name} longest`).toBeLessThanOrEqual(0.35);
      expect(r.shortest / r.n, `${name} shortest`).toBeLessThanOrEqual(0.35);
    });

    it(`${name}: the key never stands out by length`, () => {
      expect(measure(items).standOut).toEqual([]);
    });
  }
});
