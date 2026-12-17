// One heavy job at a time on this machine: Remotion renders (render.mjs, qa-frames.mjs) and Whisper
// (import-recording's transcription, verify-voice). In V5 three scene agents rendered stills while
// Whisper transcribed the narrator: everything ran 2–3× slower and a timeline build hung for 20 min.
// With the lock they queue instead. It lives in the OS temp folder, so the main checkout and every
// worktree share it. RENDER_LOCK=0 skips it (e.g. a job that is known to be alone).
import { closeSync, openSync, readFileSync, rmSync, statSync, writeSync } from 'node:fs';
import { randomUUID } from 'node:crypto';
import os from 'node:os';
import path from 'node:path';
import { pidAlive } from './bundle-cache.mjs';

export const HEAVY_LOCK_FILE = path.join(os.tmpdir(), 'alertopolis-heavy-job.lock');
/**
 * qa-frames has its own lane (2026-12-10, donde-corre): a batch of stills is a few frames, not a full render, and the
 * scene builders' checks waited 40 min behind verify-voice's Whisper on the heavy lock. Stills still queue among
 * themselves (four builders at once would each start Chrome), but no longer behind Whisper or a full render.
 */
export const QA_LOCK_FILE = path.join(os.tmpdir(), 'alertopolis-qa-frames.lock');

/** A lock file this young that cannot be parsed is still being written by its owner: wait, do not steal it. */
const WRITING_GRACE_MS = 5000;
const held = new Map();

function sleepSync(ms) {
  Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, ms);
}

// Windows can briefly report sharing errors while an unlinked file is still open.
// Surface persistent access errors. They are never evidence of a stale ticket.
export function retrySharing(operation, sleep = sleepSync) {
  for (let delay = 5; ; delay *= 2) {
    try {
      return operation();
    } catch (error) {
      if (delay > 320 || !['EPERM', 'EACCES', 'EBUSY'].includes(error.code)) throw error;
      sleep(delay);
    }
  }
}

function readOwner(file) {
  try {
    const owner = JSON.parse(retrySharing(() => readFileSync(file, 'utf8')));
    if (Number.isSafeInteger(owner?.pid) && owner.pid > 0) return owner;
  } catch (error) {
    if (error.code === 'ENOENT') return null;
    if (!(error instanceof SyntaxError)) throw error;
    // The writer may still be between open('wx') and close.
  }
  const stat = retrySharing(() => statSync(file, { throwIfNoEntry: false }));
  if (!stat) return null;
  if (Date.now() - stat.mtimeMs < WRITING_GRACE_MS) return { pid: null, what: 'otra tarea', since: 'ahora' };
  return { pid: 0, token: [stat.ino, stat.mtimeMs, stat.size].join('-') };
}

// If the owning launcher disappears, its Python/Blender child may still be
// committing work. Only trust the status file for exactly this acquisition.
function workersAlive(owner, alive) {
  if (!owner?.activity || !owner.token) return false;
  try {
    const status = JSON.parse(retrySharing(() => readFileSync(owner.activity, 'utf8')));
    if (status.state !== 'running' || status.lockId !== owner.token) return false;
    return [status.pid, ...(status.childPids ?? [])].some((id) => Number.isSafeInteger(id) && id > 0 && alive(id));
  } catch (error) {
    if (['EPERM', 'EACCES', 'EBUSY'].includes(error.code)) throw error;
    return false;
  }
}

/**
 * Waits until no other live process holds the lock, takes it, and returns `release()`. A lock whose
 * owner is gone (or that is unreadable and old) is taken over. Says once what it is waiting for.
 */
export function acquireHeavyLock(
  what,
  {
    file = HEAVY_LOCK_FILE,
    pid = process.pid,
    alive = pidAlive,
    sleep = sleepSync,
    pollMs = 2000,
    log = console,
    env = process.env,
    activity,
  } = {}
) {
  if (env.RENDER_LOCK === '0') return () => {};
  const id = path.resolve(file);
  const local = held.get(id);
  if (local?.pid === pid) throw new Error('Already holding heavy-lock for ' + local.what);
  let told = false;
  for (;;) {
    let fd;
    try {
      fd = retrySharing(() => openSync(file, 'wx'));
    } catch (err) {
      if (err.code !== 'EEXIST') throw err;
      const owner = readOwner(file);
      if (!owner) continue;
      const live =
        owner.pid === null || (owner.pid > 0 && owner.pid !== pid && alive(owner.pid)) || workersAlive(owner, alive);
      if (!live) {
        // Two launchers can both finish the stale check before either unlinks the old ticket.
        // Serialize only reclamation. If a reclaimer itself crashed, its short-lived guard is
        // recovered with the same protocol. Normal acquisition still uses one exclusive open.
        const unlock = acquireHeavyLock('recuperar ' + what, {
          file: id + '.reclaim',
          pid,
          alive,
          sleep,
          pollMs,
          log,
          env,
        });
        try {
          const current = readOwner(file);
          if (!current || current.pid !== owner.pid || current.token !== owner.token || current.since !== owner.since)
            continue;
          if (!workersAlive(current, alive)) retrySharing(() => rmSync(file, { force: true }));
        } finally {
          unlock();
        }
        continue;
      }
      if (!told) {
        log.log(
          `heavy-lock: waiting for «${owner.what}» (pid ${owner.pid ?? '?'}, since ${owner.since}) — RENDER_LOCK=0 skips the queue`
        );
        told = true;
      }
      sleep(pollMs);
      continue;
    }
    const ticket = { pid, what, since: new Date().toISOString(), token: randomUUID(), ...(activity ? { activity } : {}) };
    try {
      writeSync(fd, JSON.stringify(ticket));
    } finally {
      closeSync(fd);
    }
    held.set(id, ticket);
    let released = false;
    const release = () => {
      if (released) return;
      released = true;
      process.off('exit', release);
      if (held.get(id) === ticket) held.delete(id);
      const current = readOwner(file);
      if (current?.pid === pid && current.token === ticket.token && !workersAlive(current, alive))
        retrySharing(() => rmSync(file, { force: true }));
    };
    release.lockId = ticket.token;
    process.once('exit', release);
    return release;
  }
}
