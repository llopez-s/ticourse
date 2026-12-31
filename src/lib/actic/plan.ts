import { MISSIONS, type Aim, type Mission } from '../../data/actic/curriculum';
import type { PlanStep, PlanMinutes } from '../studyPlan';
import type { ActicBook } from './book';
import { independent, independentLink, latest, missionLink, record } from './progress';
import { diagnosticAwards } from './credits';
type Goal = { m: Mission; a: Aim };
const goals = MISSIONS.flatMap((m) => m.aims.map((a) => ({ m, a })));
export interface Task extends PlanStep {
  code?: string;
  priority: number;
}
const day = 86400000;
function candidate(b: ActicBook, { m, a }: Goal, now: number, credited: boolean): Task | null {
  const count = independent(b, a);
  const isNew = count === 0;
  const full = count === a.outcomes.length;
  const last = a.outcomes.map((o) => latest(b, o.key));
  const newest = Math.max(0, ...last.map((item) => item?.time ?? 0));
  const signals = record(b, a.code)?.recent ?? [];
  const signal = signals
    .slice()
    .reverse()
    .find((e) => e.source !== 'file');
  const file = signals
    .slice()
    .reverse()
    .find((e) => e.source === 'file');
  const make = (priority: number, why: string, mode: 'solo' | 'guide', minutes = 10): Task => ({
    priority,
    why,
    minutes,
    code: a.code,
    to: mode === 'solo' ? independentLink(b, m, a.code) : missionLink(m, a.code, mode),
    title: a.title,
    kind: priority <= 2 ? 'review' : 'practice',
  });
  if (signal && signal.score < 1 && signal.time >= newest) {
    const why =
      signal.source === 'exam'
        ? 'Has perdut punts al simulacre. Practica amb un altre cas.'
        : signal.source === 'challenge'
          ? 'Torna a provar una decisió del repte.'
          : 'A la diagnosi ha costat aquest pas. Repassa’l amb un exemple.';
    return make(signal.source === 'exam' ? 0 : 1, why, 'guide');
  }
  // A diagnostic, exam or challenge success supersedes earlier practice mistakes.
  const successes = signals.filter((e) => e.source !== 'file' && e.score === 1);
  const creditTime = credited ? Math.max(0, ...successes.map((e) => e.time)) : -1;
  const missed = a.outcomes.find((_, i) => {
    const item = last[i];
    return item && item.score < 1 && item.time > creditTime;
  });
  if (missed) {
    return make(
      1,
      'Repassa «' +
        m.base.toLocaleLowerCase('ca') +
        '» amb el reforç de nivell 2. Torna a provar aquest pas. ' +
        missed.action +
        '.',
      'guide',
    );
  }
  // A later mistake can still prompt a review, even for an exempt block.
  if (credited) return null;
  if (file && file.time >= newest && !full) {
    return file.score === 1
      ? make(2, 'Ja has treballat amb el fitxer. Comprova la decisió en una simulació independent.', 'solo', 15)
      : make(2, 'Has demanat repassar la pràctica del fitxer. Prova-la amb ajuda.', 'guide');
  }
  if (last.some((item) => item?.helped)) {
    return make(2, 'Ja ho has practicat amb suport. Prova un cas diferent sense pistes.', 'solo', 15);
  }
  if (full) {
    const first = Math.min(...a.outcomes.map((o) => record(b, o.key)!.independent));
    const times = Math.min(
      ...a.outcomes.map((o) => record(b, o.key)!.recent.filter((e) => !e.helped && e.score === 1).length),
    );
    if (now - first >= (times < 2 ? 2 : times === 2 ? 7 : 21) * day)
      return make(2, 'Recupera de memòria una decisió que ja havies resolt.', 'solo');
    return null;
  }
  if (!isNew) return make(3, 'Acaba de comprovar els passos que falten.', 'solo');
  return make(4, 'Comença per un exemple i practica la decisió amb orientacions.', 'guide');
}
export function queue(b: ActicBook, now = Date.now()) {
  const { credits } = diagnosticAwards(b);
  return goals
    .map((g) => candidate(b, g, now, credits.has(g.a.code)))
    .filter((t): t is Task => !!t)
    .sort((a, b) => a.priority - b.priority);
}
export function suggest(b: ActicBook, budget: PlanMinutes, offset = 0, now = Date.now()): Task[] {
  if (b.active) {
    const left = Math.max(0, Math.ceil((b.active.started + b.active.minutes * 60000 - now) / 60000));
    return [
      {
        kind: 'exam-resume',
        priority: -1,
        to: '/exam',
        minutes: left,
        title: left ? 'Reprèn el simulacre' : 'Consulta el resultat',
        why: left
          ? 'El rellotge continua corrent. Es conserva l’hora límit original.'
          : 'El temps s’ha acabat. Es corregeixen les respostes registrades.',
      },
    ];
  }
  const tasks = queue(b, now);
  const first = tasks[offset % tasks.length];
  if (!first)
    return [
      {
        kind: 'cards',
        priority: 5,
        to: '/cards',
        minutes: Math.min(budget, 10),
        title: 'Consolida els conceptes',
        why: 'Tens tots els blocs coberts. Repassa les targetes o prepara una prova.',
      },
    ];
  const start = tasks.indexOf(first);
  const pending = [...tasks.slice(start), ...tasks.slice(0, start)];
  const chosen: Task[] = [];
  let left: number = budget;
  while (pending.length && left >= 5) {
    const previous = chosen.at(-1);
    const alternate = previous ? pending.findIndex((t) => t.priority <= 2 !== previous.priority <= 2) : 0;
    const [t] = pending.splice(Math.max(0, alternate), 1);
    const minutes = Math.min(left, t.minutes);
    chosen.push({
      ...t,
      minutes,
      why: t.why + (minutes < t.minutes ? ' Fes el primer pas i reprèn la resta més tard.' : ''),
    });
    left -= minutes;
  }
  return chosen;
}
