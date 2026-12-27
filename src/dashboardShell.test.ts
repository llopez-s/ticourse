import { describe, expect, it } from 'vitest';
import { renderDashboardShell } from './dashboardShell';
import { QUEST_POOL } from './data/quests';

describe('dashboard startup shell', () => {
  it('keeps every prerendered quest row available to the bootstrap', () => {
    const html = renderDashboardShell();
    expect(html).toContain('data-startup-quests="true"');
    const ids = [...html.matchAll(/data-quest="([^"]+)"/g)].map((match) => match[1]);
    expect(ids).toEqual(QUEST_POOL.map((quest) => quest.id));
  });

  it('retains the daily missions, campaign and course sections in order', () => {
    const html = renderDashboardShell();
    const positions = ['Misiones diarias', 'Campaña narrativa', 'Secciones del curso']
      .map((heading) => html.indexOf(heading));
    expect(positions.every((position) => position >= 0)).toBe(true);
    expect(positions[0]).toBeLessThan(positions[1]);
    expect(positions[1]).toBeLessThan(positions[2]);
  });
});
