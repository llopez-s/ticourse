import assert from 'node:assert/strict';
import test from 'node:test';
import path from 'node:path';
import { pickFrames, preRecordingHtml, sequenceOutDir } from '../qa-frames.mjs';

test('pickFrames: an intercepted message gets a typing still and a finished one', () => {
  const timeline = {
    durationInFrames: 600,
    scenes: [{ id: 's01-a', from: 0, durationInFrames: 600 }],
    cues: [],
    exam: [],
    think: [],
    intercept: [{ scene: 's01-a', from: 100, durationInFrames: 200, adversary: 'SILENT PAGER', text: 'x' }],
  };
  const labels = pickFrames(timeline).flatMap((p) => p.labels);
  assert.ok(labels.includes('s01-a/intercept-typing'));
  assert.ok(labels.includes('s01-a/intercept'));
  assert.deepEqual(pickFrames({ ...timeline, intercept: undefined }).flatMap((p) => p.labels).filter((l) => l.includes('intercept')), []);
});

test('preRecordingHtml presents both widths and escapes labels', () => {
  const html = preRecordingHtml([{ file: 'f0123_s01.jpeg', frame: 123, labels: ['s01/<cue>'] }]);
  assert.match(html, /src="f0123_s01\.jpeg" width="800"/);
  assert.match(html, /src="f0123_s01\.jpeg" width="480"/);
  assert.match(html, /id="guide" type="checkbox" checked/);
  assert.match(html, /872–1046 px/);
  assert.ok(html.includes('Fotograma 123 · s01/&lt;cue&gt;'));
});

test('sequenceOutDir: relative to the repo root, so a dotted folder (.claude/worktrees) is no «extension»', () => {
  const root = path.join('D:', 'repo', '.claude', 'worktrees', 'wt');
  assert.equal(sequenceOutDir(path.join(root, 'video', 'x', 'out', 'qa', 's01-hook'), root), 'video/x/out/qa/s01-hook');
  const outside = path.join('D:', 'elsewhere', 'qa');
  assert.equal(sequenceOutDir(outside, root), outside, 'a folder outside the repo stays absolute');
});
