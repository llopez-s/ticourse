import assert from 'node:assert/strict';
import { existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync, utimesSync } from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import test from 'node:test';
import { HEAVY_LOCK_FILE, QA_LOCK_FILE, acquireHeavyLock, retrySharing } from './heavy-lock.mjs';

const tmp = () => path.join(mkdtempSync(path.join(os.tmpdir(), 'heavy-lock-')), 'heavy.lock');
const quiet = { log: () => {} };

test('acquireHeavyLock: takes a free lock, names its owner, and release() frees it', () => {
  const file = tmp();
  const release = acquireHeavyLock('qa-frames ir-halden', { file, pid: 101, log: quiet });
  const owner = JSON.parse(readFileSync(file, 'utf8'));
  assert.equal(owner.pid, 101);
  assert.equal(owner.what, 'qa-frames ir-halden');
  release();
  assert.equal(existsSync(file), false);
});

test('acquireHeavyLock: waits while a live process holds it, then goes', () => {
  const file = tmp();
  writeFileSync(file, JSON.stringify({ pid: 202, what: 'render siem', since: 'now' }));
  const said = [];
  let waits = 0;
  const release = acquireHeavyLock('qa-frames x', {
    file,
    pid: 303,
    alive: (pid) => pid === 202 && existsSync(file),
    sleep: () => {
      waits += 1;
      rmSync(file); // the render finishes while we wait
    },
    log: { log: (m) => said.push(m) },
  });
  assert.equal(waits, 1);
  assert.equal(said.length, 1, 'says once what it is waiting for');
  assert.match(said[0], /render siem.*202/);
  assert.equal(JSON.parse(readFileSync(file, 'utf8')).pid, 303);
  release();
});

test('acquireHeavyLock: a lock whose owner died is taken over at once', () => {
  const file = tmp();
  writeFileSync(file, JSON.stringify({ pid: 404, what: 'render crashed', since: 'then' }));
  const release = acquireHeavyLock('verify-voice', {
    file,
    pid: 505,
    alive: () => false,
    sleep: () => assert.fail('no wait'),
    log: quiet,
  });
  assert.equal(JSON.parse(readFileSync(file, 'utf8')).pid, 505);
  release();
});

test('acquireHeavyLock: release() never removes a lock someone else took since', () => {
  const file = tmp();
  const release = acquireHeavyLock('a', { file, pid: 606, log: quiet });
  writeFileSync(file, JSON.stringify({ pid: 707, what: 'b', since: 'now' }));
  release();
  assert.equal(JSON.parse(readFileSync(file, 'utf8')).pid, 707);
});

test('acquireHeavyLock: RENDER_LOCK=0 skips the queue', () => {
  const file = tmp();
  const release = acquireHeavyLock('x', { file, env: { RENDER_LOCK: '0' }, log: quiet });
  assert.equal(existsSync(file), false);
  release();
});

test('qa-frames has its own lane: a still batch never waits for Whisper or a render on the heavy lock', () => {
  assert.notEqual(QA_LOCK_FILE, HEAVY_LOCK_FILE);
  assert.equal(path.dirname(QA_LOCK_FILE), path.dirname(HEAVY_LOCK_FILE), 'both in the shared temp folder');
  const dir = mkdtempSync(path.join(os.tmpdir(), 'heavy-lock-'));
  const heavy = path.join(dir, 'heavy.lock');
  const qa = path.join(dir, 'qa.lock');
  writeFileSync(heavy, JSON.stringify({ pid: 404, what: 'produce audio donde-corre', since: 'now' }));
  let waits = 0;
  const release = acquireHeavyLock('qa-frames donde-corre', {
    file: qa,
    pid: 505,
    alive: () => true,
    sleep: () => (waits += 1),
    log: quiet,
  });
  assert.equal(waits, 0);
  assert.equal(JSON.parse(readFileSync(qa, 'utf8')).pid, 505);
  release();
  assert.equal(existsSync(heavy), true, 'the heavy lock is untouched');
});

test('heavy-lock stays owned across a nested attempt, cleans handlers and checks the ticket', () => {
  const file = tmp();
  const before = process.listenerCount('exit');
  const release = acquireHeavyLock('outer', { file, env: {} });
  assert.throws(() => acquireHeavyLock('inner', { file, env: {} }), /Already holding/);
  const data = JSON.parse(readFileSync(file, 'utf8'));
  assert.equal(data.what, 'outer');
  writeFileSync(file, JSON.stringify({ ...data, token: 'new-owner' }));
  release();
  release();
  assert.equal(existsSync(file), true);
  assert.equal(process.listenerCount('exit'), before);
});

test('wait for a surviving child of this job only, even after a launcher interruption', () => {
  const file = tmp(),
    activity = file + '.json';
  const stale = acquireHeavyLock('launcher', {
    file,
    activity,
    pid: 101,
    alive: (id) => id === 203,
    env: {},
    log: quiet,
  });
  const lockId = stale.lockId;
  writeFileSync(activity, JSON.stringify({ state: 'running', lockId, pid: 202, childPids: [203] }));
  stale();
  assert.ok(existsSync(file));
  let waits = 0;
  const next = acquireHeavyLock('next', {
    file,
    pid: 304,
    alive: (id) => id === 203,
    env: {},
    log: quiet,
    sleep: () => {
      assert.equal(++waits, 1);
      writeFileSync(activity, JSON.stringify({ state: 'running', lockId: 'other', pid: 203 }));
    },
  });
  assert.equal(waits, 1);
  next();
  assert.ok(!existsSync(file));
});

test('a late stale-owner check cannot replace a live ticket from another waiter', () => {
  const file = tmp();
  writeFileSync(file, JSON.stringify({ pid: 102, token: 'stale' }));
  let waits = 0;
  const release = acquireHeavyLock('last', {
    file,
    pid: 105,
    env: {},
    log: quiet,
    alive: (id) => {
      if (id === 102) writeFileSync(file, JSON.stringify({ pid: 104, token: 'new' }));
      return id === 104;
    },
    sleep: () => {
      assert.equal(++waits, 1);
      assert.equal(JSON.parse(readFileSync(file, 'utf8')).token, 'new');
      rmSync(file);
    },
  });
  assert.equal(waits, 1);
  release();
});

test('only one launcher may reclaim a stale lock, including the final unlink', () => {
  const file = tmp(),
    guard = file + '.reclaim';
  writeFileSync(file, JSON.stringify({ pid: 203, token: 'stale' }));
  writeFileSync(guard, JSON.stringify({ pid: 404, token: 'other-reclaimer' }));
  let waits = 0;
  const release = acquireHeavyLock('waiter', {
    file,
    pid: 505,
    env: {},
    log: quiet,
    alive: (id) => id === 404,
    sleep: () => {
      waits++;
      if (waits === 1) {
        assert.equal(JSON.parse(readFileSync(file)).token, 'stale');
        writeFileSync(file, JSON.stringify({ pid: 404, token: 'running' }));
        rmSync(guard);
      } else {
        assert.equal(waits, 2);
        assert.equal(JSON.parse(readFileSync(file)).token, 'running');
        rmSync(file);
      }
    },
  });
  assert.equal(waits, 2);
  release();
  assert.ok(!existsSync(guard));
});

test('recover from an interrupted reclaimer and an old incomplete ticket', () => {
  const file = tmp(),
    guard = file + '.reclaim';
  const then = new Date(Date.now() - 30000);
  writeFileSync(file, '{"pid":');
  utimesSync(file, then, then);
  writeFileSync(guard, JSON.stringify({ pid: 404, token: 'interrupted' }));
  const release = acquireHeavyLock('restart', {
    file,
    pid: 505,
    env: {},
    log: quiet,
    alive: (id) => id === 505,
    sleep: () => assert.fail('stale lock should be free'),
  });
  assert.equal(JSON.parse(readFileSync(file)).token, release.lockId);
  release();
  for (const f of [file, guard, guard + '.reclaim']) assert.ok(!existsSync(f));
});

test('a ticket still being written is left intact', () => {
  const file = tmp();
  writeFileSync(file, '{');
  let calls = 0;
  const release = acquireHeavyLock('next', {
    file,
    pid: 505,
    env: {},
    log: quiet,
    alive: () => false,
    sleep: () => {
      assert.equal(++calls, 1);
      assert.equal(readFileSync(file, 'utf8'), '{');
      rmSync(file);
    },
  });
  assert.equal(calls, 1);
  release();
});

test('Windows sharing retries are bounded and do not swallow real access errors or normal contention', () => {
  const calls = [];
  const fail = (code) => {
    throw Object.assign(Error(code), { code });
  };
  const sequence = ['EPERM', 'EACCES', 'EBUSY'];
  const fd = retrySharing(
    () => (sequence.length ? fail(sequence.shift()) : 45),
    (ms) => calls.push(ms)
  );
  assert.equal(fd, 45);
  assert.deepEqual(calls, [5, 10, 20]);
  assert.throws(
    () =>
      retrySharing(
        () => fail('EEXIST'),
        () => assert.fail('expected a busy ticket')
      ),
    /EEXIST/
  );
  let wait = 0;
  assert.throws(
    () =>
      retrySharing(
        () => fail('EPERM'),
        (ms) => {
          wait += ms;
        }
      ),
    /EPERM/
  );
  assert.equal(wait, 635);
});
