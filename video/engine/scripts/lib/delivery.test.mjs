import assert from 'node:assert/strict';
import test from 'node:test';
import { imageArgs, masterArgs } from './delivery.mjs';

test('adaptive music is opt-in and a command-line gain wins over the manifest', () => {
  assert.deepEqual(masterArgs({}), { program: [], delivery: [] });
  assert.deepEqual(masterArgs({ clarity: true }), { program: ['--clarity'], delivery: ['--clarity'] });
  const manifest = { clarity: true, mix: { bedDb: -1, duckDb: 0 } };
  assert.deepEqual(masterArgs(manifest, -4).program, ['--clarity', '--bed-db', '-4', '--duck-db', '0']);
});

test('only final YouTube renders with clarity switch to PNG frames and CRF 15', () => {
  const yt = { host: 'youtube', crf: 19, x264Preset: 'medium' };
  const repo = { ...yt, host: 'repo' };
  assert.deepEqual(imageArgs(yt, false, true), ['--crf=15', '--x264-preset=fast', '--image-format=png']);
  assert.deepEqual(imageArgs(yt, true, true), imageArgs(yt, true, false));
  assert.deepEqual(imageArgs(repo, false, true), imageArgs(repo, false, false));
  assert.deepEqual(imageArgs(yt, false), ['--crf=19', '--x264-preset=medium', '--image-format=jpeg', '--jpeg-quality=92']);
});
