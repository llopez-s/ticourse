#!/usr/bin/env node
// Run the model-independent studio regressions on Windows, Linux and macOS.
import { spawnSync } from 'node:child_process';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { studioTools } from './lib/studio-tools.mjs';

const scripts = dirname(fileURLToPath(import.meta.url));
const engine = resolve(scripts, '..');
const root = resolve(engine, '../..');
const { python, ffmpeg, ffprobe } = studioTools(engine, root);

function check(program, args) {
  const result = spawnSync(program, args, {
    cwd: root,
    stdio: 'inherit',
    windowsHide: true,
    env: {
      ...process.env,
      FFMPEG: ffmpeg,
      FFPROBE: ffprobe,
      PYTHONUTF8: '1',
      PYTHONDONTWRITEBYTECODE: '1',
      OPENBLAS_NUM_THREADS: '1',
    },
  });
  if (result.error) throw result.error;
  if (result.status !== 0) process.exitCode = result.status || 1;
}

const suites = [
  'blender-quality',
  'heavy-lock',
  'studio',
  'studio-next',
  'studio-compare',
  'studio-changes',
  'studio-report',
  'studio-sheet',
  'studio-readings',
];
check(process.execPath, ['--test', ...suites.map((name) => join(scripts, 'lib', name + '.test.mjs'))]);
check(python, ['-B', '-m', 'unittest', 'discover', '-s', join(engine, 'studio'), '-p', 'test_*.py']);
