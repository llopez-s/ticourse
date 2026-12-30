import { MISSIONS, DISTRICTS, type Aim, type Mission } from '../../data/actic/curriculum';
import { DIAGNOSIS } from '../../data/actic/diagnosis';
import { EXTENDED_DIAGNOSIS } from '../../data/actic/extendedDiagnosis';
import { WEEKS, duration } from '../../data/actic/calendar';
import type { ActicBook, Exercise } from './book';
import { independent } from './progress';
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

export const EXTRA_POSITION = 'diagnosis-extra';

export function nextExtendedCheck(b: ActicBook) {
  const saved = EXTENDED_DIAGNOSIS[b.selections[EXTRA_POSITION]?.[0]];
  if (saved && !b.work[diagnosticKey(saved)]?.checked) return saved;
  return EXTENDED_DIAGNOSIS.find((task) => !b.work[diagnosticKey(task)]?.checked);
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

export function diagnosticAwards(b: ActicBook) {
  const passed = new Set<string>();
  const credits = new Set<string>();
  tasks.forEach((task) => {
    const work = b.work[diagnosticKey(task)];
    if (!passedDiagnostic(task, work)) return;
    passed.add(task.indicator);
    if (!b.selections[studyKey(task.indicator)]?.[0]) credits.add(task.indicator);
  });
  return { passed, credits };
}

// Completion by demonstration and diagnostic credit remain separate. Only
// a full set of genuinely independent cases grants the shared lesson XP.
export function itinerary(b: ActicBook, lessons: Record<string, boolean> = {}) {
  const { passed, credits } = diagnosticAwards(b);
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
