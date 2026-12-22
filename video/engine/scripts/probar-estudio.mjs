#!/usr/bin/env node
// Run the model-independent studio regressions on Windows, Linux and macOS.
import { spawn } from 'node:child_process';
import { readdirSync } from 'node:fs';
import { availableParallelism, freemem } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { studioTools } from './lib/studio-tools.mjs';

const scripts = dirname(fileURLToPath(import.meta.url));
const engine = resolve(scripts, '..');
const root = resolve(engine, '../..');
const { python, ffmpeg, ffprobe } = studioTools(engine, root);

const env = {
  ...process.env,
  FFMPEG: ffmpeg,
  FFPROBE: ffprobe,
  PYTHONUTF8: '1',
  PYTHONDONTWRITEBYTECODE: '1',
  OPENBLAS_NUM_THREADS: '1',
};

/** Runs one program and shows its output in one piece, so parallel suites never mix their lines. */
function check(name, program, args) {
  return new Promise((done) => {
    const began = performance.now();
    const child = spawn(program, args, { cwd: root, windowsHide: true, env });
    let text = '';
    for (const pipe of [child.stdout, child.stderr]) pipe.setEncoding('utf8').on('data', (part) => (text += part));
    child.on('error', (error) => (text += error.message));
    child.on('close', (code) => {
      if (code !== 0) process.exitCode = 1;
      const count = /^Ran (\d+) tests?/m.exec(text) ?? /^\D*tests (\d+)$/m.exec(text);
      if (count) total += Number(count[1]);
      const seconds = ((performance.now() - began) / 1000).toFixed(1);
      console.log(`${code === 0 ? 'Bien ' : 'FALLA'} · ${name} · ${count?.[1] ?? '¿?'} pruebas · ${seconds} s`);
      if (code !== 0) console.log(text);
      done();
    });
  });
}

let total = 0;
const suites = [
  'blender-quality',
  'heavy-lock',
  'studio',
  'studio-next',
  'studio-compare',
  'studio-changes',
  'studio-report',
  'studio-resume',
  'studio-sheet',
  'studio-readings',
];
const jobs = [
  () => check('Node', process.execPath, ['--test', ...suites.map((name) => join(scripts, 'lib', name + '.test.mjs'))]),
];
const studio = join(engine, 'studio');
// The slowest first, so that none of them starts alone at the end. A name missing here only runs later.
const slow = ['test_emphasis', 'test_datos', 'test_transitions', 'test_shots', 'test_default_motion', 'test_docs'];
const modules = readdirSync(studio)
  .filter((file) => /^test_.*\.py$/.test(file))
  .map((file) => file.slice(0, -3))
  .sort((a, b) => (slow.indexOf(b) >= 0) - (slow.indexOf(a) >= 0));
for (const name of modules) {
  jobs.push(() => check(name, python, ['-B', '-m', 'unittest', 'discover', '-s', studio, '-p', name + '.py']));
}

// Few at once: a render or a voice job may be running, and each process loads fonts and arrays of its own.
const lanes = Math.max(1, Math.min(4, Math.floor(availableParallelism() / 3), Math.floor(freemem() / 2 ** 29)));
await Promise.all(
  Array.from({ length: lanes }, async () => {
    for (let job = jobs.shift(); job; job = jobs.shift()) await job();
  })
);
console.log(`${total} pruebas · ${process.exitCode ? 'hay fallos' : 'todas bien'} · ${lanes} a la vez`);
