import { existsSync, readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { ALL_MODULES, ALL_PLACEMENT, moduleById, sampleExam } from './course';
import { TRACKS, TRACK_IDS } from './tracks';
import { PRACTICAL_EXPANSIONS } from './practical';
import { PLATFORM_EXPANSIONS } from './practical/platforms';
import { LABS } from './labs';
import { VIDEO_INVENTORY } from './security/video-inventory';
import { S1_MODULES } from './s1';
import { S2_MODULES } from './s2';
import { S3_MODULES } from './s3';
import { S4_MODULES } from './s4';
import { S5_MODULES } from './s5';
import { S6_MODULES } from './s6';
import { SP1_MODULES } from './secplus/sp1';
import { SP2_MODULES } from './secplus/sp2';
import { SP3_MODULES } from './secplus/sp3';
import { SP4_MODULES } from './secplus/sp4';
import { SP5_MODULES } from './secplus/sp5';
import { SP6_MODULES } from './secplus/sp6';
import { SP7_MODULES } from './secplus/sp7';
import { OP1_MODULES } from './opo/op1';
import { OP2_MODULES } from './opo/op2';
import { OP5_MODULES } from './opo/op5';
import { OP3_MODULES } from './opo/op3';
import { OP4_MODULES } from './opo/op4';
import { OP6_MODULES } from './opo/op6';

import { ACTIC_MODULES } from './actic/track';

const originals = [...S1_MODULES, ...S2_MODULES, ...S3_MODULES, ...S4_MODULES, ...S5_MODULES, ...S6_MODULES,
  ...SP1_MODULES, ...SP2_MODULES, ...SP3_MODULES, ...SP4_MODULES, ...SP5_MODULES, ...SP6_MODULES, ...SP7_MODULES,
  ...OP1_MODULES, ...OP2_MODULES, ...OP3_MODULES, ...OP4_MODULES, ...OP5_MODULES, ...OP6_MODULES, ...ACTIC_MODULES];

describe('practical curriculum compatibility', () => {
  it('preserves module IDs, original block indices, quizzes and official domain weights', () => {
    expect(ALL_MODULES.map((m) => m.id)).toEqual(originals.map((m) => m.id));
    for (const original of originals) {
      const mod = moduleById(original.id)!;
      expect(mod.blocks.slice(0, original.blocks.length), original.id).toEqual(original.blocks);
      expect(mod.quiz.map(q => q.id), original.id).toEqual(original.quiz.map(q => q.id));
      for (const before of original.quiz) {
        const after = mod.quiz.find(q => q.id === before.id)!;
        expect([after.prompt, after.answer, after.domain, after.explain], before.id).toEqual([before.prompt, before.answer, before.domain, before.explain]);
      }
      // The review layer may add explanations, objectives and a heading, and nothing else.
      if (!original.sectionId.startsWith('sp')) for (const before of original.quiz) {
        const after = mod.quiz.find(q => q.id === before.id)!;
        expect(after, before.id).toMatchObject(before);
        expect(Object.keys(after).filter(k => !(k in before)).every(k => ['choiceExplanations', 'objectiveIds', 'reviewTarget'].includes(k)), before.id).toBe(true);
      }
    }
    expect(TRACKS.secplus.domains.map((d) => TRACKS.secplus.domainWeights[d])).toEqual([.12, .22, .18, .28, .20]);
    expect(TRACKS.gcti.domains.map((d) => TRACKS.gcti.domainWeights[d])).toEqual([.2, .2, .2, .2, .2]);
  });

  it('keeps advanced practice out of default exams, bosses, placement and lesson completion', () => {
    for (const [id, extra] of Object.entries(PRACTICAL_EXPANSIONS)) {
      expect(moduleById(id)?.minutes, id).toBeGreaterThan(originals.find((m) => m.id === id)!.minutes);
      const checks = extra.blocks.filter((b) => b.t === 'check');
      for (const block of checks) {
        if (block.t !== 'check') continue;
        // Only the elementary identity distinction and stealer evidence checks are required.
        // MISP and Maltego are official GCTI material, so their checks are required too.
        const platform = PLATFORM_EXPANSIONS[id]?.blocks.includes(block) ?? false;
        if (platform) expect(block.q.optional, id).toBe(false);
        else if (id !== 'sp4m8' && id !== 'sp2m6') expect(block.q.optional, id).toBe(true);
        expect(block.q.choices).toHaveLength(4);
        expect(block.q.answer).toBeGreaterThanOrEqual(0);
        expect(block.q.answer).toBeLessThan(4);
        expect(block.q.explain!.length).toBeGreaterThan(80);
      }
    }
    for (const track of TRACK_IDS) {
      const pool = originals.filter((m) => TRACKS[track].sections.some((s) => s.id === m.sectionId)).flatMap((m) => m.quiz);
      expect(TRACKS[track].modules.flatMap((m) => m.quiz).map(q=>q.id)).toEqual(pool.map(q=>q.id));
      // The mock draws from the lesson quizzes and the reserved bank, never from practical checks.
      const examPool = [...pool, ...(TRACKS[track].examBank ?? [])];
      for (const q of sampleExam(track, 90, 'practical-safety')) expect(examPool.some(original => original.id === q.id)).toBe(true);
    }
    expect(ALL_PLACEMENT.flatMap((b) => b.questions)).toHaveLength(120);
  });

  it('resolves every new lesson/lab link and restricts references to primary documentation', () => {
    // CompTIA links this exact objectives PDF from its V8 certification page.
    const securityPlusV8References = new Set([
      'https://www.comptia.org/en-us/certifications/security/v8/',
      'https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/efe4d00ab0b7980a594b83edf67db802/CompTIA_Security__SY0-801_Exam_Objectives__2.0_.pdf',
    ]);
    for (const mod of ALL_MODULES) for (const block of mod.blocks) {
      if (block.t !== 'links') continue;
      for (const item of block.items) {
        if (item.href.startsWith('/learn/')) {
          const [lessonId, query] = item.href.slice(7).split('?');
          const lesson = moduleById(lessonId);
          expect(lesson, item.href).toBeDefined();
          if (query !== undefined) {
            const params = new URLSearchParams(query);
            const video = VIDEO_INVENTORY.find(v => v.id === params.get('video') &&
              v.lessonId === lessonId && v.status === 'integrated');
            expect(video, item.href).toBeDefined();
            expect(lesson?.blocks.some(b => b.t === 'video' && b.transcript === video?.transcript), item.href).toBe(true);
            expect(video?.chapters.some(c => String(c.start) === params.get('start')), item.href).toBe(true);
          }
        } else if (item.href.startsWith('/lab/')) expect(LABS.some((lab) => lab.id === item.href.slice(5)), item.href).toBe(true);
        else if (mod.sectionId.startsWith('ac')) {
          expect(item.href).toMatch(/^https:\/\/actic\.gencat\.cat\/web\/\.content\/01_informacio\/documents\/arxius\/Curr_formatiu_ACTIC_2026_CA_def\.pdf#page=(4[3-9]|5[0-9]|6[0-2])$/);
        } else if (mod.sectionId !== 'sp7' || !securityPlusV8References.has(item.href)) {
          expect([
            'learn.microsoft.com', 'docs.virustotal.com', 'yara.readthedocs.io',
            'www.nvb.nl', 'docs.suricata.io', 'www.rfc-editor.org',
            'www.circl.lu', 'www.misp-project.org', 'docs.maltego.com',
          ], item.href).toContain(new URL(item.href).hostname);
        }
      }
    }
  });

  it('places the TaHiTI hunting capsule after s5m5\'s other expansion and points to it from s1m3', () => {
    const titles = moduleById('s5m5')!.blocks.flatMap((b) => (b.t === 'callout' ? [b.title ?? ''] : []));
    expect(titles.at(-1)).toContain('TaHiTI');
    expect(titles.findIndex((t) => t.includes('Dos preguntas'))).toBeLessThan(titles.length - 1);
    const s1m3Links = moduleById('s1m3')!.blocks.flatMap((b) => (b.t === 'links' ? b.items.map((i) => i.href) : []));
    expect(s1m3Links).toContain('/learn/s5m5');
  });

  it('places the Suricata capsule at the end of sp4m7 and links it from GCTI s3m5', () => {
    const titles = moduleById('sp4m7')!.blocks.flatMap((b) => (b.t === 'callout' ? [b.title ?? ''] : []));
    expect(titles.at(-1)).toContain('Suricata');
    const rules = moduleById('sp4m7')!.blocks.flatMap((b) => (b.t === 'code' && b.lang === 'suricata' ? [b.text] : []));
    expect(rules.join('\n')).toMatch(/sid:1000101;[\s\S]*sid:1000103;/);
    const s3m5Links = moduleById('s3m5')!.blocks.flatMap((b) => (b.t === 'links' ? b.items.map((i) => i.href) : []));
    expect(s3m5Links).toContain('/learn/sp4m7');
  });

  it('ships the Suricata lab: one block in sp4m7, a packaged capture and a real-engine verifier', () => {
    expect(moduleById('sp4m7')!.blocks.filter((b) => b.t === 'suricata-practice')).toHaveLength(1);
    expect(existsSync('public/labs/suricata-practice.zip')).toBe(true);
    expect(readFileSync('public/labs/suricata-practice/verify.py', 'utf8')).toContain('--simulate-ips');
  });

  it('ships an inert corpus, a real-engine verifier and an honest browser editor', () => {
    expect(existsSync('public/labs/yara-practice.zip')).toBe(true);
    expect(readFileSync('public/labs/yara-practice/verify.py', 'utf8')).toContain('yara.compile');
    expect(moduleById('s3m5')!.blocks.filter((b) => b.t === 'yara-practice')).toHaveLength(1);
    expect(readFileSync('src/components/labs/YaraLab.tsx', 'utf8')).toContain('no compila ni ejecuta YARA');
    expect(readFileSync('src/components/YaraPractice.tsx', 'utf8')).toContain('no compila ni ejecuta YARA');
  });
});
