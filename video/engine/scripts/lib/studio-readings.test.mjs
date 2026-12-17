import test from 'node:test';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { mkdtempSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { readingRows, readingPage, makeReadings } from './studio-readings.mjs';

const template = fileURLToPath(new URL('../../studio/readings.html', import.meta.url));
const timeline = {
  fps: 30,
  scenes: [
    { id: 'uno', title: 'La entrada', from: 0, durationInFrames: 90 },
    { id: 'dos', title: '<Una & dos>', from: 90, durationInFrames: 90 },
  ],
  captions: [
    { a: 10, b: 50, text: 'Hola' },
    { a: 90, b: 150, text: 'Fíjate en <esto>\ny en 3 > 2.' },
  ],
};
function review() {
  return {
    sha256: '2'.repeat(64),
    samples: Object.fromEntries(
      [480, 800].map((w) => [
        w,
        [{ label: 'inicio' }, { label: 'cc-001', frame: 30, lines: 1 }, { label: 'cc-002', frame: 120, lines: 2 }],
      ])
    ),
  };
}
test('reading proof pairs both widths at the same instant, linking by chapter and reading rate', () => {
  const report = review();
  const rows = readingRows(timeline, report);
  assert.equal(rows[0].at, '00:00,333');
  assert.equal(rows[1].cps, [...timeline.captions[1].text].length / 2);
  const page = readingPage(readFileSync(template, 'utf8'), rows, report.sha256);
  assert.match(page, /&lt;Una &amp; dos&gt;/);
  assert.match(page, /&lt;esto&gt;/);
  assert.match(page, /href="#cc-002">Mayor velocidad/);
  assert.equal((page.match(/<img /g) || []).length, 4);
  assert.ok(page.includes(report.sha256));
  assert.doesNotMatch(page, /https?:|<script|\{\{/);
});
test('wrong midpoints, missing or duplicated screenshots and third lines stop the report', () => {
  for (const change of [
    (r) => r.pop(),
    (r) => r.push(r[1]),
    (r) => r[1].frame++,
    (r) => (r[2].lines = 3),
    (r) => (r[2].label = 'cc-003'),
  ]) {
    const report = review();
    change(report.samples[800]);
    assert.throws(() => readingRows(timeline, report));
  }
});
test('a later playback keeps the previous proof intact and detects a damaged cached image', async (t) => {
  const base = mkdtempSync(join(tmpdir(), 'studio-read-'));
  t.after(() => rmSync(base, { recursive: true, force: true }));
  const home = join(base, 'estudio', 'piloto'),
    folder = join(home, 'revision');
  mkdirSync(folder, { recursive: true });
  const report = review();
  const hash = async (p) => createHash('sha256').update(readFileSync(p)).digest('hex');
  const save = () => makeReadings({ home, folder, template, report, timeline, hash });
  for (const row of readingRows(timeline, report))
    for (const p of row.pictures) writeFileSync(join(folder, p.name), p.name);
  const first = await save();
  assert.deepEqual(await save(), first);
  const name = '800-cc-001.png';
  writeFileSync(join(folder, name), 'updated');
  const second = await save();
  assert.notEqual(second.id, first.id);
  assert.equal(readFileSync(join(folder, 'lecturas', first.id, name), 'utf8'), name);
  const cached = join(folder, 'lecturas', second.id, name);
  writeFileSync(cached, 'damaged');
  await assert.rejects(save, /alterada/);
  assert.equal(readFileSync(cached, 'utf8'), 'damaged');
});
