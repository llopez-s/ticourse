import { describe, expect, it } from 'vitest';
import { TRACKS } from '../tracks';
import { GCTI_OBJECTIVES } from '../gcti-objectives';
import { GCTI_REVIEW, OPO_REVIEW } from '.';
import type { ReviewOverlay } from './types';
import { feedback20261214 } from '../security/feedback-2026-12-14';
import { feedbackDecember } from '../security/feedback-december';

const lessons = (track: 'gcti' | 'opo' | 'secplus') => new Map(TRACKS[track].modules.flatMap(m => m.quiz.map(q => [q.id, { q, m }] as const)));
const words = (s: string) => s.trim().split(/\s+/).length;

describe.each([
  ['gcti', GCTI_REVIEW], ['opo', OPO_REVIEW],
] as const)('review data of %s', (track, overlay: ReviewOverlay) => {
  const byId = lessons(track);

  it('only names questions of its own track', () => {
    expect(Object.keys(overlay).filter(id => !byId.has(id))).toEqual([]);
  });

  it('points every heading at a heading of the question\'s own lesson, by its exact text', () => {
    const lost: string[] = [];
    for (const [id, r] of Object.entries(overlay)) {
      if (!r.heading) continue;
      const { m } = byId.get(id)!;
      const found = m.blocks.filter(b => b.t === 'h' && b.text === r.heading).length;
      if (found !== 1) lost.push(`${id}: «${r.heading}» ×${found}`);
    }
    expect(lost).toEqual([]);
  });

  it('explains every option, each in its own words', () => {
    const bad: string[] = [];
    for (const [id, r] of Object.entries(overlay)) {
      if (!r.why) continue;
      const { q } = byId.get(id)!;
      if (r.why.length !== q.choices.length) bad.push(`${id}: ${r.why.length} explanations for ${q.choices.length} options`);
      if (new Set(r.why.map(s => s.trim())).size !== r.why.length) bad.push(`${id}: repeated explanation`);
      r.why.forEach((s, i) => { if (words(s) < 8) bad.push(`${id}[${i}]: too short to explain anything`); });
    }
    expect(bad).toEqual([]);
  });

  it('uses only the objectives of its own track', () => {
    const known = new Set<string>(track === 'gcti' ? GCTI_OBJECTIVES.map(o => o.id) : []);
    const bad = Object.entries(overlay).flatMap(([id, r]) => (r.objectives ?? []).filter(o => !known.has(o)).map(o => `${id}: ${o}`));
    expect(bad).toEqual([]);
    for (const r of Object.values(overlay)) if (r.objectives) expect(r.objectives.length).toBeGreaterThan(0);
  });
});

it('every GCTI quiz question names an official objective, and only GCTI ones', () => {
  const known = new Set<string>(GCTI_OBJECTIVES.map(o => o.id));
  const quiz = TRACKS.gcti.modules.flatMap(m => m.quiz);
  expect(quiz.filter(q => !q.objectiveIds?.length).map(q => q.id)).toEqual([]);
  expect(quiz.flatMap(q => q.objectiveIds!.filter(o => !known.has(o)).map(o => `${q.id}: ${o}`))).toEqual([]);
});

it('keeps each track\'s objectives apart', () => {
  // Redes y ENS has no objective catalogue of its own: a GCTI or SY0-701 code there would be invented.
  expect(TRACKS.opo.modules.flatMap(m => m.quiz).filter(q => q.objectiveIds?.length).map(q => q.id)).toEqual([]);
  const secplus = TRACKS.secplus.modules.flatMap(m => m.quiz);
  expect(secplus.flatMap(q => (q.objectiveIds ?? []).filter(o => /^GCTI-/.test(o)))).toEqual([]);
  // The optional SY0-801 section must not show 701 objective numbers.
  expect(secplus.filter(q => /^sp7/.test(q.id) && q.objectiveIds?.length).map(q => q.id)).toEqual([]);
});

it('every quiz question of the three tracks explains each of its options', () => {
  const missing: string[] = [];
  for (const track of Object.values(TRACKS)) for (const m of track.modules) for (const q of m.quiz) {
    const why = q.choiceExplanations;
    if (!why || why.length !== q.choices.length) missing.push(q.id);
    else if (why.some(s => /does not meet the specific requirement/.test(s))) missing.push(q.id + ' (generic)');
  }
  expect(missing).toEqual([]);
});

it('the December Security+ explanations match the options shown and never overlap the earlier set', () => {
  const byId = lessons('secplus');
  expect(Object.keys(feedback20261214).filter(id => !byId.has(id))).toEqual([]);
  expect(Object.keys(feedback20261214).filter(id => id in feedbackDecember)).toEqual([]);
  for (const [id, why] of Object.entries(feedback20261214)) {
    expect(why.length, id).toBe(byId.get(id)!.q.choices.length);
    expect(new Set(why).size, id).toBe(why.length);
  }
});

it('at least a hundred more questions than before lead to a specific heading', () => {
  const targets = (t: 'gcti' | 'opo' | 'secplus') => TRACKS[t].modules.flatMap(m => m.quiz).filter(q => q.reviewTarget).length;
  // 39 before this batch: 14 GCTI, 25 Security+, none in Redes y ENS.
  expect(targets('gcti') + targets('opo') + targets('secplus')).toBeGreaterThanOrEqual(139);
  expect(targets('opo')).toBeGreaterThan(0);
});
