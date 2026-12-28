// Structural reading audit of every lesson, from the itineraries as shown. Counts only: it
// judges form (orientation, pacing, retrieval practice), never whether the content is right.
// Usage: node scripts/audit-lessons.mjs [out.json]
import { build } from 'esbuild';
import { writeFileSync } from 'node:fs';
import { auditLessons, groupAuditIssues } from './lib/lesson-audit.mjs';
const { outputFiles } = await build({ entryPoints: ['src/data/tracks.ts'], platform: 'node', format: 'cjs', bundle: true, write: false, loader: { '.json': 'json' } });
const m = { exports: {} }; new Function('module', 'require', outputFiles[0].text)(m, () => ({}));
const rows = auditLessons(m.exports.TRACKS);
if (process.argv[2]) writeFileSync(process.argv[2], JSON.stringify(rows, null, 1));
const tally = groupAuditIssues(rows);
console.log(rows.length, 'lecciones;', rows.filter(r => r.issues.length === 0).length, 'sin observaciones');
for (const [k, ids] of Object.entries(tally).sort((a, b) => b[1].length - a[1].length)) console.log(String(ids.length).padStart(3), k, '·', ids.join(' '));
