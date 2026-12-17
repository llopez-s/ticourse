import { readSnapshot, SYNC_SCHEMA } from './syncSnapshot';
import type { ProgressSnapshot } from './types';

export { mergeProgress } from './syncMerge';
export { emptySnapshot, stableStringify, SYNC_SCHEMA } from './syncSnapshot';

/**
 * Base URL of the sync Worker. Public, not a secret. Empty disables the whole
 * feature: no network call is ever attempted and the UI says so.
 */
export const SYNC_URL: string =
  'https://ticourse-sync.ojamajo.workers.dev';

/** Codes shorter than this are guessable enough to warn about. */
const MIN_CODE_LENGTH = 16;

/**
 * NFC first: an accented code typed on one device may arrive decomposed (NFD)
 * and on another composed (NFC). Those are different byte strings and would
 * hash to two different buckets for what the user typed as one code.
 */
export const normalizeCode = (code: string) =>
  code.normalize('NFC').trim().toLowerCase();

/**
 * SHA-256 of the normalized code, hex encoded. Runs in the browser, so the
 * code itself never reaches the network — the server only ever sees a digest.
 */
export async function hashCode(code: string): Promise<string> {
  const bytes = new TextEncoder().encode(normalizeCode(code));
  const digest = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(digest))
    .map((b) => b.toString(16).padStart(2, '0'))
    .join('');
}

export const isWeakCode = (code: string) =>
  normalizeCode(code).length < MIN_CODE_LENGTH;

const WORDS = [
  'ancla', 'faro', 'muelle', 'grua', 'marea', 'proa', 'brisa', 'dique',
  'norte', 'calma', 'niebla', 'rumbo', 'quilla', 'popa', 'costa', 'vela',
];

/**
 * A memorable, high-entropy code: three words plus twelve random base-36 chars.
 *
 * Each 32-bit draw is truncated to its low six base-36 digits (36^6 < 2^32), so
 * one draw carries ~31 bits, not 32. Two draws plus the three word picks
 * (4 bits each) put the code at roughly 74 bits — well past anything a bucket
 * scan could reach, and the digest stored server-side is unsalted, so the code
 * itself has to carry all the strength.
 */
export function generateCode(): string {
  const rnd = new Uint32Array(5);
  crypto.getRandomValues(rnd);
  const words = Array.from(rnd.slice(0, 3), (n) => WORDS[n % WORDS.length]);
  const chunk = (n: number) => n.toString(36).padStart(6, '0').slice(-6);
  const tail = chunk(rnd[3]) + chunk(rnd[4]);
  return [...words, tail].join('-');
}

const endpoint = (hash: string) => `${SYNC_URL}/p/${hash}`;

/** Fetch the remote snapshot. Returns null when the bucket does not exist yet. */
export async function pull(hash: string): Promise<ProgressSnapshot | null> {
  const res = await fetch(endpoint(hash), { cache: 'no-store', headers: { accept: 'application/json' } });
  if (res.status === 404) return null;
  if (!res.ok) throw new Error(`Sync pull failed (${res.status})`);
  return readSnapshot(await res.json());
}

/**
 * Write the snapshot to the bucket.
 *
 * `keepalive` is opt-in and off by default: per the Fetch standard a keepalive
 * request whose body exceeds 64 KiB fails with a TypeError before it is even
 * sent, and a heavy user's snapshot grows past that (activity gains an entry
 * every day, forever) while the Worker itself accepts 512 KB. Only the
 * tab-hide path — where the document may be torn down mid-flight — asks for it.
 */
export async function push(
  hash: string,
  data: ProgressSnapshot,
  opts: { keepalive?: boolean } = {},
): Promise<void> {
  const body = JSON.stringify({ v: SYNC_SCHEMA, data });
  const res = await fetch(endpoint(hash), {
    method: 'PUT',
    headers: { 'content-type': 'application/json' },
    body,
    keepalive: !!opts.keepalive && new TextEncoder().encode(body).byteLength <= 64 * 1024,
  });
  if (!res.ok) throw new Error(`Sync push failed (${res.status})`);
}
