import { describe, expect, it } from 'vitest';
import { DISTRICTS, MISSIONS, missionFor, targetId } from './curriculum';
import { WEEKS, allocation } from './calendar';
import { loadStations } from './cases';
import { ACTIC_TRACK } from './track';
import { SUPPORT } from './support';
import { DIAGNOSIS } from './diagnosis';
import { EXTENDED_DIAGNOSIS } from './extendedDiagnosis';
import { SECOND_CHECKS } from './secondChecks';
import { PILOT } from '../../lib/actic/reservations';
import { fraction } from '../../lib/actic/assessment';

const aims = MISSIONS.flatMap((m) => m.aims);
const outcomes = aims.flatMap((a) => a.outcomes);
describe('Currículum ACTIC 2026 · N3', () => {
  it('cobreix totes les missions, indicadors i resultats, sense confondre nivells', () => {
    expect(MISSIONS).toHaveLength(19);
    expect(aims).toHaveLength(70);
    expect(new Set(aims.map((a) => a.code)).size).toBe(70);
    expect(outcomes).toHaveLength(208);
    expect(new Set(outcomes.map((o) => o.key)).size).toBe(208);
    expect(['P', 'A', 'C'].map((t) => outcomes.filter((o) => o.type === t).length)).toEqual([150, 53, 5]);
    expect(outcomes.filter((o) => o.ai)).toHaveLength(20);
    expect(aims.every((a) => a.page >= 43 && a.page <= 62)).toBe(true);
    expect(aims.find((a) => a.code === '4.5.5')?.title).toMatch(/fòrum/);
    expect(targetId(3, PILOT)).not.toBe(targetId(2, PILOT));
    expect(new Set(ACTIC_TRACK.flashcards.map((c) => c.id)).size).toBe(43);
    expect(ACTIC_TRACK.glossary).toHaveLength(43);
    for (const m of MISSIONS) {
      expect(
        m.aims.every((a) => missionFor(a.code) === m && a.outcomes.every((o) => o.key.startsWith(a.code + '.'))),
      ).toBe(true);
      const tip = SUPPORT[m.code];
      expect(tip.code.startsWith(m.code + '.')).toBe(true);
      expect(tip.page).toBeLessThan(43);
      expect(new Set(tip.options).size).toBe(3);
    }
  });
  it('distribueix 60 hores en dotze setmanes, amb 6 + 12 + 18 hores de missions', () => {
    expect(WEEKS).toHaveLength(12);
    expect(WEEKS.every(([, lesson, review]) => lesson + review === 300)).toBe(true);
    expect(WEEKS.reduce((s, [, , review]) => s + review, 0)).toBe(480);
    const blocks = MISSIONS.map((m) => allocation(m.id, m.minutes));
    expect([0, 1, 2].map((i) => blocks.reduce((s, t) => s + t[i], 0))).toEqual([360, 720, 1080]);
    expect(60 + MISSIONS.reduce((s, m) => s + m.minutes, 0) + 120 * DISTRICTS.length + 480 + 2 * 150).toBe(3600);
  });
  it('ofereix tres activitats inicials per districte i una diagnosi pròpia per als 70 blocs', () => {
    expect(ACTIC_TRACK.placement).toEqual([]);
    for (const d of DISTRICTS)
      expect(DIAGNOSIS.filter((t) => missionFor(t.indicator).sectionId === d.id)).toHaveLength(3);
    const combined = [...DIAGNOSIS, ...EXTENDED_DIAGNOSIS];
    expect(combined.map((t) => t.indicator).sort()).toEqual(aims.map((a) => a.code).sort());
    for (const t of combined) {
      expect(aims.some((a) => a.code === t.indicator)).toBe(true);
      expect(fraction(t, { picks: t.rows.map((r) => r.correct), tries: [] })).toBe(1);
    }
  });
  it('té una segona pregunta diferent per bloc, sense pistes per la llargada', () => {
    expect(SECOND_CHECKS.map((t) => t.indicator)).toEqual(aims.map((a) => a.code));
    const all = [...DIAGNOSIS, ...EXTENDED_DIAGNOSIS, ...SECOND_CHECKS];
    expect(new Set(all.map((t) => t.prompt)).size).toBe(140);
    expect(new Set(all.map((t) => t.why)).size).toBe(140);
    let longest = 0;
    let choices = 0;
    for (const t of SECOND_CHECKS) {
      expect(fraction(t, { picks: t.rows.map((r) => r.correct), tries: [] }), t.indicator).toBe(1);
      expect(t.kind).not.toBe('boolean');
      expect(t.why.length, t.indicator).toBeGreaterThan(60);
      for (const r of t.rows) {
        expect(new Set(r.options).size, t.indicator).toBe(r.options.length);
        expect(r.options.every((o) => o === o.trim() && o.length > 0)).toBe(true);
        expect(r.correct.every((k) => !!r.options[k])).toBe(true);
        if (t.kind === 'single' || t.kind === 'gaps') {
          const [good, ...rest] = r.options.map((o) => o.length);
          choices++;
          if (good > Math.max(...rest)) longest++;
        }
      }
      if (t.kind === 'pair') expect(new Set(t.rows.flatMap((r) => r.correct)).size).toBe(t.rows.length);
      // Every category is used at least once.
      if (t.kind === 'group')
        expect(new Set(t.rows.flatMap((r) => r.correct)).size, t.indicator).toBe(t.rows[0].options.length);
    }
    expect(longest / choices).toBeLessThan(0.45);
  });
  it('tot resultat disposa de demostració, actuació, variant i criteri de retorn', async () => {
    const seen = new Set<string>();
    const scenarios = new Set<string>();
    let distractors = 0;
    for (const d of DISTRICTS) {
      const cases = await loadStations[d.id]();
      for (const [code, station] of Object.entries(cases)) {
        const aim = aims.find((a) => a.code === code)!;
        expect(missionFor(code).sectionId).toBe(d.id);
        expect(station.choices, code).toHaveLength(aim.outcomes.length);
        expect(station.example.length).toBeGreaterThan(55);
        for (const brief of station.scenarios) {
          expect(brief.length).toBeGreaterThan(45);
          expect(scenarios.has(brief)).toBe(false);
          scenarios.add(brief);
        }
        station.choices.forEach(([label, why, ...actions], i) => {
          expect(label.length).toBeGreaterThan(5);
          expect(why.length).toBeGreaterThan(30);
          expect(new Set(actions.map((row) => row[0])).size).toBe(3);
          for (const row of actions) {
            expect(row).toHaveLength(3);
            expect(new Set(row.map((value) => value.toLocaleLowerCase('ca'))).size).toBe(3);
            expect(row.every((v) => v === v.trim() && v.length > 2 && !/[|\u200b]/.test(v))).toBe(true);
            distractors += row.length - 1;
          }
          seen.add(aim.outcomes[i].key);
        });
      }
    }
    expect(scenarios.size).toBe(207);
    expect(distractors).toBe(1230);
    expect(aims.find((a) => a.code === PILOT)!.outcomes).toHaveLength(3);
    expect(outcomes.filter((o) => !seen.has(o.key)).map((o) => o.key)).toEqual(['1.3.2.1', '1.3.2.2', '1.3.2.3']);
  });
});
