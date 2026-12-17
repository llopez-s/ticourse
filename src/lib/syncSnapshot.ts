import { TRACK_IDS } from '../data/trackIds';
import type { PlacementResult, ProgressSnapshot, SupuestoBest } from './types';

/** A zero-valued snapshot. Mirrors initialState() in store.ts. */
export function emptySnapshot(): ProgressSnapshot {
  return {
    track: 'gcti',
    xp: 0,
    streak: { current: 0, best: 0, lastDay: null, freezes: 1 },
    activity: {},
    lessons: {},
    quizBest: {},
    labs: {},
    bosses: {},
    exams: [],
    srs: {},
    calibration: {
      low: { n: 0, c: 0 },
      med: { n: 0, c: 0 },
      high: { n: 0, c: 0 },
    },
    totals: {
      questions: 0,
      correct: 0,
      cards: 0,
      maxCombo: 0,
      highConfCorrect: 0,
      perfectQuizzes: 0,
      questsDone: 0,
      checkpoints: 0,
    },
    achievements: {},
    exempt: {},
    placement: [],
    practical: {},
    supuestos: {},
    day: {
      date: '1970-01-01',
      lessons: 0,
      questions: 0,
      correct: 0,
      cards: 0,
      labs: 0,
      highConfCorrect: 0,
      xpEarned: 0,
      newCards: 0,
      questsAwarded: [],
    },
  };
}

/**
 * JSON with object keys sorted, recursively.
 *
 * `JSON.stringify` is key-order sensitive, and two devices build the same maps
 * in whatever order the learner happened to complete things — `activity`,
 * `lessons`, `srs` and the rest. So two snapshots holding *identical* data
 * routinely serialise to different strings. Answering "did anything change?"
 * with raw stringify therefore answers "yes" on every sync, and syncNow writes
 * to KV every time even when the bucket already holds exactly this snapshot.
 * On the free tier that is the difference between a handful of writes a day
 * and the 1,000-write daily cap.
 *
 * Arrays keep their order: `mergeExams`, `mergePlacement` and `mergeDay`
 * already sort every array they produce, so order there is meaningful, not
 * incidental. Keys whose value is `undefined` are dropped, matching
 * `JSON.stringify`, so the two agree on what a snapshot contains.
 */
export function stableStringify(value: unknown): string {
  if (value === null || typeof value !== 'object') {
    return JSON.stringify(value) ?? 'null';
  }
  if (Array.isArray(value)) {
    return `[${value.map((v) => stableStringify(v)).join(',')}]`;
  }
  const obj = value as Record<string, unknown>;
  const fields: string[] = [];
  for (const key of Object.keys(obj).sort()) {
    if (obj[key] === undefined) continue;
    fields.push(`${JSON.stringify(key)}:${stableStringify(obj[key])}`);
  }
  return `{${fields.join(',')}}`;
}

/** Stored blob schema version. Bump when the snapshot shape changes. */
export const SYNC_SCHEMA = 1;

/** Read a wire snapshot without changing the caller's data. */
export function readSnapshot(value: unknown): ProgressSnapshot {
  const body = value as { v?: number; data?: ProgressSnapshot };
  // Reject only blobs NEWER than this client understands. An older `v` is
  // still readable, and rejecting it would strand every existing bucket the
  // moment SYNC_SCHEMA is bumped: the throw happens before the push, so the
  // client could never rewrite the blob at the new version. When SYNC_SCHEMA
  // is bumped, add the upgrade for each older `v` right here, before the
  // shape guard below.
  //
  // `practical` and `supuestos` were added without a schema bump. Older
  // clients ignore the new fields and may push a blob without them; that is
  // safe, because every device keeps its own copy and mergeProgress (union /
  // max per key) restores them on the next sync from an updated client.
  // Bumping SYNC_SCHEMA would require deploying the Worker first: it rejects
  // any PUT whose `v` differs from the version it knows.
  if (!body || typeof body.v !== 'number' || body.v > SYNC_SCHEMA || !body.data) {
    throw new Error('Datos de sincronización de una versión desconocida');
  }

  // Runtime shape guard. The blob is public and writable by anyone who knows
  // the code, and mergeProgress trusts its inputs: a snapshot missing `totals`
  // would make Math.max(x, undefined) === NaN, which then gets written into
  // local state and persisted. Throwing here leaves local progress untouched
  // (syncNow catches, and neither applies the merge nor pushes).
  const d = body.data as Partial<ProgressSnapshot>;
  if (!validProgress(d)) {
    throw new Error('Datos de sincronización incompletos');
  }
  // Blob from an older client: the fields may be missing. Fill them so merge never sees
  // undefined.
  return {
    ...body.data,
    exempt: body.data.exempt ?? {},
    placement: body.data.placement ?? [],
    practical: sanitizePractical(body.data.practical),
    supuestos: sanitizeSupuestos(body.data.supuestos),
  };
}

const isPlainObject = (v: unknown): v is Record<string, unknown> =>
  typeof v === 'object' && v !== null && !Array.isArray(v);
const isFiniteNum = (v: unknown): v is number => typeof v === 'number' && Number.isFinite(v);
const isString = (v: unknown) => typeof v === 'string';
const isFlag = (v: unknown) => typeof v === 'boolean';
const validKey = (key: string) => !Object.hasOwn(Object.prototype, key);

function hasNumbers(v: unknown, fields: string[]) {
  return isPlainObject(v) && fields.every((k) => isFiniteNum(v[k]));
}

function validMap(v: unknown, accepts: (value: unknown) => boolean) {
  return isPlainObject(v) && Object.entries(v).every(([key, value]) =>
    validKey(key) && accepts(value));
}

function validBreakdown(v: unknown) {
  return hasNumbers(v, ['n', 'c']);
}

function validExam(e: ProgressSnapshot['exams'][number]) {
  return !!e && TRACK_IDS.includes(e.track) && isString(e.date)
    && hasNumbers(e, ['pct', 'correct', 'total']) && validMap(e.domains, validBreakdown)
    && [e.wrong, e.blank, e.penalty].every((n) => n === undefined || isFiniteNum(n));
}

function validPlacement(p: PlacementResult) {
  return !!p && TRACK_IDS.includes(p.track) && [p.date, p.sectionId, p.blockId].every(isString)
    && hasNumbers(p, ['pct', 'correct', 'total']) && isFlag(p.passed);
}

function validDay(day: ProgressSnapshot['day'] | undefined) {
  return !!day && isString(day.date)
    && hasNumbers(day, ['lessons', 'questions', 'correct', 'cards', 'labs', 'highConfCorrect', 'xpEarned', 'newCards'])
    && Array.isArray(day.questsAwarded) && day.questsAwarded.every(isString);
}

function validProgress(d: Partial<ProgressSnapshot>): boolean {
  const { streak, totals, day, calibration } = d;
  return !!d.track && TRACK_IDS.includes(d.track) && isFiniteNum(d.xp)
    && !!streak && hasNumbers(streak, ['current', 'best', 'freezes'])
    && (streak.lastDay === null || isString(streak.lastDay))
    && hasNumbers(totals, Object.keys(emptySnapshot().totals))
    && validDay(day)
    && !!calibration && [calibration.low, calibration.med, calibration.high].every(validBreakdown)
    && [d.activity, d.quizBest, d.bosses].every((map) => validMap(map, isFiniteNum))
    && [d.lessons, d.labs].every((map) => validMap(map, isFlag))
    && validMap(d.achievements, isString)
    && validMap(d.srs, (v) => isPlainObject(v) && hasNumbers(v, ['reps', 'interval', 'ease', 'lapses']) && isString(v.due))
    && Array.isArray(d.exams) && d.exams.every(validExam)
    && (d.exempt === undefined || validMap(d.exempt, (v) => isPlainObject(v)
      && (v.status === 'exempt' || v.status === 'revoked') && isString(v.at) && isString(v.via) && isFiniteNum(v.score)))
    && (d.placement === undefined || (Array.isArray(d.placement) && d.placement.every(validPlacement)));
}

/** Keep only `practical` entries whose value is a finite number >= 0. */
function sanitizePractical(v: unknown): Record<string, number> {
  const out: Record<string, number> = {};
  if (!isPlainObject(v)) return out;
  for (const [k, n] of Object.entries(v)) if (validKey(k) && isFiniteNum(n) && n >= 0) out[k] = n;
  return out;
}

function sanitizeBest(v: unknown): SupuestoBest | undefined {
  if (!isPlainObject(v)) return undefined;
  const { grade, auto, at, version } = v;
  if (!isFiniteNum(grade) || !isFiniteNum(auto) || !isFiniteNum(version) || typeof at !== 'string') {
    return undefined;
  }
  return { grade, auto, at, version };
}

/** Keep only well-formed best results; drop a supuesto with nothing valid left. */
function sanitizeSupuestos(v: unknown): ProgressSnapshot['supuestos'] {
  const out: ProgressSnapshot['supuestos'] = {};
  if (!isPlainObject(v)) return out;
  for (const [id, entry] of Object.entries(v)) {
    if (!validKey(id) || !isPlainObject(entry)) continue;
    const practice = sanitizeBest(entry.practice);
    const exam = sanitizeBest(entry.exam);
    if (!practice && !exam) continue;
    out[id] = {};
    if (practice) out[id].practice = practice;
    if (exam) out[id].exam = exam;
  }
  return out;
}
