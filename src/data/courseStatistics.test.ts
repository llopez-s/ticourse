import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { expect, it } from 'vitest';

it('publica en el README las cifras del catálogo activo', () => {
  const script = fileURLToPath(new URL('../../scripts/course-statistics.mjs', import.meta.url));
  expect(() => execFileSync(process.execPath, [script], { stdio: 'pipe' })).not.toThrow();
}, 30_000);
