import { MISSIONS, DISTRICTS, type Aim, type Mission } from '../../data/actic/curriculum';
import { DIAGNOSIS } from '../../data/actic/diagnosis';
import { EXTENDED_DIAGNOSIS } from '../../data/actic/extendedDiagnosis';
import { SECOND_CHECKS } from '../../data/actic/secondChecks';
import { WEEKS, duration } from '../../data/actic/calendar';
import type { ActicBook, Exercise } from './book';
import { independent, withPick } from './progress';
import { type Activity, fraction, readyToValidate } from './assessment';

export const WEEK_MINUTES = 300;
export const FULL_MINUTES = WEEKS.reduce((sum, [, main, review]) => sum + main + review, 0);

// Round boundaries, not individual shares, so every mission keeps its full budget.
export const blockMinutes: Record<string, number> = {};
for (const m of MISSIONS) {
  const end = (i: number) => 5 * Math.round((m.minutes * i) / (5 * m.aims.length));
  m.aims.forEach((aim, i) => {
    blockMinutes[aim.code] = end(i + 1) - end(i);
  });
}

const tasks = [...DIAGNOSIS, ...EXTENDED_DIAGNOSIS];
// The first edition stored the short diagnostic by position. New checks
// use the stable indicator code, independently of navigation or filtering.
const originalKeys = new Map(DIAGNOSIS.map((task, i) => [task.indicator, 'diag-' + i]));
const keyForCode = (code: string) => originalKeys.get(code) ?? 'extra-' + code;
export const diagnosticKey = (task: Activity) => keyForCode(task.indicator);

export function diagnosticFor(code: string) {
  const path = originalKeys.has(code) ? '/actic/diagnosi' : '/actic/diagnosi-ampliada';
  return { key: keyForCode(code), to: path + '?bloc=' + code };
}

// Two different questions per block. An answered one is never asked again.
export interface Check {
  key: string;
  task: Activity;
}
const first = new Map(tasks.map((task) => [task.indicator, task]));
const second = new Map(SECOND_CHECKS.map((task) => [task.indicator, task]));
export const checksFor = (code: string): Check[] => [
  { key: keyForCode(code), task: first.get(code)! },
  { key: 'retry-' + code, task: second.get(code)! },
];
export const openCheck = (b: ActicBook, code: string) =>
  checksFor(code).find(({ key }) => !b.work[key]?.checked);

export const EXTRA_POSITION = 'diagnosis-extra';

export function nextExtendedCheck(b: ActicBook) {
  const { passed } = diagnosticAwards(b);
  const open = (task: Activity) => !b.work[diagnosticKey(task)]?.checked && !passed.has(task.indicator);
  const saved = EXTENDED_DIAGNOSIS[b.selections[EXTRA_POSITION]?.[0]];
  return saved && open(saved) ? saved : EXTENDED_DIAGNOSIS.find(open);
}

// Verify the saved answer against its activity. A draft or a partial score
// must never count, even if a restored workbook has an inconsistent flag.
export function passedDiagnostic(task: Activity, work?: Exercise) {
  return (
    !!work?.checked &&
    work.solved &&
    work.checks === 1 &&
    !work.helped &&
    work.answer.picks.length === task.rows.length &&
    readyToValidate(task, work.answer) &&
    fraction(task, work.answer) === 1
  );
}

const studyKey = (code: string) => 'study-' + code;
const provenKey = (code: string) => 'proven-' + code;
const PROVEN = ['exam', 'challenge'] as const;
export type Origin = 'diagnosis' | 'test' | (typeof PROVEN)[number];

// A mission test covers every block. A district test samples ten.
export const DISTRICT_BLOCKS = 10;
export interface Scope {
  id: string;
  codes: string[];
  missions: Mission[];
  size: number;
}
function scope(id: string, missions: Mission[], limit = Infinity): Scope {
  const codes = missions.flatMap((m) => m.aims.map((a) => a.code));
  return { id, codes, missions, size: Math.min(limit, codes.length) };
}
const inDistrict = (id: string) => MISSIONS.filter((m) => m.sectionId === id);
const scopes = [
  ...MISSIONS.map((m) => scope(m.id, [m])),
  ...DISTRICTS.map((d) => scope(d.id, inDistrict(d.id), DISTRICT_BLOCKS)),
];
export const scopeFor = (id: string) => scopes.find((s) => s.id === id);
export const reaches = (hits: number, total: number) => hits * 5 >= total * 4;

// One place in a test, saved as an integer: 1000 × question + block. For
// 1.1.3, 1113 is its first question, 2113 the second and 113 a block that
// was not asked because it had been demonstrated or had no question left.
export interface Slot {
  code: string;
  question: number;
}
export const packSlot = ({ code, question }: Slot) => 1000 * question + Number(code.replaceAll('.', ''));
export const testKey = (id: string) => 'prova-' + id;
export const resultKey = (id: string) => 'resultat-' + id;

// Reject a set that this test could never have asked.
export function readSlots(s: Scope, values: number[] = []): Slot[] | undefined {
  const slots = values.map((n) => ({
    code: String(n % 1000).split('').join('.'),
    question: Math.floor(n / 1000),
  }));
  const picked = new Set(slots.map(({ code }) => code));
  const valid =
    slots.length === s.size &&
    picked.size === s.size &&
    slots.every(({ code, question }) => question <= 2 && s.codes.includes(code)) &&
    s.missions.every((m) => m.aims.filter((a) => picked.has(a.code)).length >= 2);
  return valid ? slots : undefined;
}

// Recount the saved answers instead of trusting the mark of a passed test.
function passedTest(b: ActicBook, s: Scope, shown: ReadonlyMap<string, Origin>) {
  const [mark, ...values] = b.selections[resultKey(s.id)] ?? [];
  const slots = mark === 1 && readSlots(s, values);
  return !!slots && reaches(slots.filter(({ code }) => shown.has(code)).length, slots.length);
}

// Blocks the learner has solved, before a passed test adds the rest.
export function demonstrated(b: ActicBook) {
  const shown = new Map<string, Origin>();
  for (const code of first.keys()) {
    const origin = checksFor(code).some(({ key, task }) => passedDiagnostic(task, b.work[key]))
      ? 'diagnosis'
      : PROVEN[(b.selections[provenKey(code)]?.[0] ?? 0) - 1];
    if (origin) shown.set(code, origin);
  }
  return shown;
}

export function diagnosticAwards(b: ActicBook) {
  const shown = demonstrated(b);
  const origins = new Map(shown);
  for (const s of scopes) {
    if (!passedTest(b, s, shown)) continue;
    for (const code of s.codes) if (!origins.has(code)) origins.set(code, 'test');
  }
  const passed = new Set(origins.keys());
  const credits = new Set([...passed].filter((code) => !b.selections[studyKey(code)]?.[0]));
  return { passed, credits, origins };
}

// In an exam or a challenge, every activity on the block has to be right. A
// true or false on its own is too easy to guess.
export function fullySolved(results: { task: Activity; portion: number }[]) {
  const blocks = [...new Set(results.map(({ task }) => task.indicator))];
  return blocks.filter((code) => {
    const own = results.filter(({ task }) => task.indicator === code);
    return own.every((r) => r.portion === 1) && own.some((r) => r.task.kind !== 'boolean');
  });
}
export function grantProven(book: ActicBook, codes: string[], origin: (typeof PROVEN)[number]) {
  return codes
    .filter((code) => !book.selections[provenKey(code)]?.[0])
    .reduce((b, code) => withPick(b, provenKey(code), [PROVEN.indexOf(origin) + 1]), book);
}

// Completion by demonstration and diagnostic credit remain separate. Only
// a full set of genuinely independent cases grants the shared lesson XP.
export function itinerary(b: ActicBook, lessons: Record<string, boolean> = {}) {
  const { passed, credits, origins } = diagnosticAwards(b);
  const covered = new Set<string>();
  const pending = new Set<string>();
  const missions: Record<string, number> = {};
  let saved = 0;
  for (const m of MISSIONS) {
    let reduction = 0;
    for (const a of m.aims) {
      if (credits.has(a.code)) reduction += blockMinutes[a.code];
      else if (!lessons[m.id] && independent(b, a) < a.outcomes.length) pending.add(a.code);
    }
    if (m.aims.every((a) => !pending.has(a.code))) covered.add(m.id);
    missions[m.id] = m.minutes - reduction;
    saved += reduction;
  }
  const total = FULL_MINUTES - saved;
  return {
    passed,
    credits,
    origins,
    covered,
    pending,
    missions,
    saved,
    total,
    weeks: Math.ceil(total / WEEK_MINUTES),
  };
}
export type Itinerary = ReturnType<typeof itinerary>;

// When a block returns to the plan, prefer it over an already covered
// bookmark. Explicit links to any block remain available for review.
export function startBlock(plan: Itinerary, m: Mission, resume: number) {
  const index = m.aims[resume] ? resume : 0;
  if (plan.pending.has(m.aims[index].code) || !m.aims.some((a) => plan.passed.has(a.code))) return index;
  const first = m.aims.findIndex((a) => plan.pending.has(a.code));
  return first >= 0 ? first : index;
}
export function nextBlock(plan: Itinerary, m: Mission, current: Aim) {
  return m.aims.slice(m.aims.indexOf(current) + 1).find((a) => !plan.credits.has(a.code));
}

// Only a learner's choice to keep a block in the plan needs to be stored.
// Re-enabling a credit can never fabricate a successful diagnostic attempt.
export function setCredit(book: ActicBook, code: string, enabled: boolean): ActicBook {
  const { passed, credits } = diagnosticAwards(book);
  if (!passed.has(code) || credits.has(code) === enabled) return book;
  const selections = { ...book.selections };
  if (enabled) delete selections[studyKey(code)];
  else selections[studyKey(code)] = [1];
  return { ...book, selections };
}

// Compress the teaching weeks, but leave the last two full exam sessions intact.
export function courseWeeks(plan: Itinerary): typeof WEEKS {
  if (!plan.saved) return WEEKS;
  const weeks: typeof WEEKS = [];
  const add = (title: string, minutes: number, review = false) => {
    while (minutes > 0) {
      let week = weeks.at(-1);
      if (!week || week[1] + week[2] === WEEK_MINUTES) {
        week = ['', 0, 0];
        weeks.push(week);
      }
      const part = Math.min(minutes, WEEK_MINUTES - week[1] - week[2]);
      week[review ? 2 : 1] += part;
      if (!review) week[0] += (week[0] ? ' · ' : '') + title + ' (' + duration(part) + ')';
      minutes -= part;
    }
  };
  add('Acollida i diagnosi', 60);
  for (const d of DISTRICTS) {
    for (const m of MISSIONS.filter((m) => m.sectionId === d.id)) {
      add(m.code + ' · ' + m.title, plan.missions[m.id]);
    }
    add('Repte · ' + d.name, 120);
    add('Repàs', [30, 30, 45, 45, 30][d.num - 1], true);
  }
  return [...weeks, ...WEEKS.slice(-2)];
}
