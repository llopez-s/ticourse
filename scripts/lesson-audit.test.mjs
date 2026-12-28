// node --test scripts/lesson-audit.test.mjs (synthetic lessons only; no course compilation)
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { auditLessons, groupAuditIssues } from './lib/lesson-audit.mjs';

const prose = (n) => 'word '.repeat(n).trim();
const lesson = (id, blocks, extra = {}) => ({ id, blocks, quiz: [{}], objectives: ['synthetic'], ...extra });
const track = (id, modules) => ({ id, modules });
const freeze = (value) => {
  if (value && typeof value === 'object') {
    for (const child of Object.values(value)) freeze(child);
    Object.freeze(value);
  }
  return value;
};

test('counts prose only and keeps optional checks out of the pacing calculation', () => {
  const blocks = [
    { t: 'h', text: 'Synthetic heading' },
    { t: 'p', md: 'uno dos áé-3' },
    { t: 'check', q: { optional: true } },
    { t: 'list', items: ['a', 'b c'] },
    { t: 'check', q: {} },
    { t: 'quote', md: 'hola 2' },
    { t: 'table', headers: ['x'], rows: [['y', 'z']] },
    { t: 'callout', title: 'T', md: 'sí' },
    { t: 'code', text: 'ignored code' }
  ];
  const tracks = freeze({ demo: track('demo', [lesson('first', blocks, { minutes: 1 })]) });
  assert.deepEqual(auditLessons(tracks), [{
    track: 'demo', id: 'first', words: 14, headings: 1, checks: 1,
    maxHeadingRun: 14, maxCheckRun: 7, afterLastCheck: 7,
    minutes: 1, est: 1, quiz: 1, issues: []
  }]);
  assert.notStrictEqual(auditLessons(tracks), auditLessons(tracks));
});

test('preserves strict thresholds, ordered warnings, and the declared-minute estimate', () => {
  const inputs = [
    lesson('boundary', Array.from({ length: 4 }, () => ({ t: 'p', md: prose(150) }))),
    lesson('long', [{ t: 'p', md: prose(601) }], { objectives: [], quiz: [], minutes: 100 }),
    lesson('runs', [
      { t: 'h', text: 'same' },
      { t: 'p', md: prose(1501) },
      { t: 'h', text: 'same' },
      { t: 'check', q: {} }
    ], { minutes: 1 })
  ];
  const rows = auditLessons(freeze({ example: track('demo', inputs) }));
  assert.deepEqual(rows[0].issues, []);
  assert.equal(rows[0].words, 600);
  assert.deepEqual(rows[1].issues, [
    'sin encabezados', 'sin checkpoints', '1 párrafos de más de 150 palabras',
    'sin objetivos', 'sin quiz', 'duración declarada 100 min, estimada 3'
  ]);
  assert.equal(rows[2].maxHeadingRun, 1501);
  assert.equal(rows[2].maxCheckRun, 1501);
  assert.equal(rows[2].afterLastCheck, 0);
  assert.deepEqual(rows[2].issues, [
    'pocos encabezados', 'tramo largo sin encabezado', 'tramo largo sin checkpoint',
    '1 párrafos de más de 150 palabras', 'encabezados repetidos',
    'duración declarada 1 min, estimada 9'
  ]);
});

test('retains existing quiz-absence exceptions and track/module order', () => {
  const noQuiz = { quiz: [] };
  const tracks = {
    first: track('demo', [
      lesson('s6-synthetic', [], noQuiz),
      lesson('sp6-synthetic', [], noQuiz),
      lesson('other', [], noQuiz)
    ]),
    second: track('secplus', [lesson('last', [], noQuiz)])
  };
  const rows = auditLessons(tracks);
  assert.deepEqual(rows.map((row) => row.id), ['s6-synthetic', 'sp6-synthetic', 'other', 'last']);
  assert.deepEqual(rows.map((row) => row.issues), [[], [], ['sin quiz'], []]);
});

test('groups issue categories without losing order or repeated row IDs', () => {
  const rows = freeze([
    { id: 'a', issues: ['1 párrafos de más de 150 palabras', 'sin objetivos', 'sin objetivos'] },
    { id: 'b', issues: ['2 párrafos de más de 150 palabras', 'duración declarada 10 min, estimada 3'] },
    { id: 'c', issues: [] }
  ]);
  assert.deepEqual(Object.entries(groupAuditIssues(rows)), [
    ['N párrafos de más de N palabras', ['a', 'b']],
    ['sin objetivos', ['a', 'a']],
    ['duración declarada N min, estimada N', ['b']]
  ]);
  assert.deepEqual(groupAuditIssues([]), {});
  assert.notStrictEqual(groupAuditIssues(rows), groupAuditIssues(rows));
});
