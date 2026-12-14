import { useMemo } from 'react';
import { Link } from 'react-router-dom';
import { useStore } from '../lib/store';
import { useTrackCatalog } from './Layout';
import { isReviewDue, notebook } from '../lib/notebook';
import { isDone } from '../lib/placement';
import { todayStr } from '../lib/util';
import { EVIDENCE_LABEL, describeEvidence, diagnose, evidenceAction, type EvidenceState } from '../lib/diagnosis';
import { Panel } from './Bits';

const TONE: Record<EvidenceState, string> = {
  none: 'border-ink-600 text-slate-300',
  unchecked: 'border-ink-600 text-slate-200',
  open: 'border-amber-400/70 text-amber-200',
  single: 'border-cyan-500/60 text-cyan-200',
  consolidated: 'border-emerald-400/70 text-emerald-200',
};

/**
 * Reads the quiz marks and the notebook already stored and says, lesson by lesson,
 * what they show. It keeps nothing and changes nothing: closing it leaves no trace.
 */
export function EvidencePanel() {
  const s = useStore();
  const track = useTrackCatalog();
  const rows = useMemo(() => {
    const now = Date.now();
    const today = todayStr();
    const lessons = track.modules.map(m => ({
      id: m.id, hasQuiz: m.hasQuiz, done: isDone(s, m.id), best: s.quizBest[m.id],
    }));
    return diagnose(lessons, notebook(track.id, s.resetGeneration), m => isReviewDue(m, now, today));
  }, [s, track]);
  const byId = new Map(rows.map(r => [r.id, r]));
  const count = (state: EvidenceState) => rows.filter(r => r.state === state).length;

  return (
    <Panel className="mb-5">
      <h2 className="mb-1 font-bold text-slate-100">🧭 Qué sabemos de cada lección</h2>
      <p className="mb-3 text-sm leading-relaxed text-slate-300">
        Una lectura de tus quizzes y de tu cuaderno de errores, sin porcentajes nuevos: dice qué hay
        comprobado y qué no. No cambia tu progreso ni predice tu nota.
      </p>
      <p className="mb-3 text-sm text-slate-200" data-evidence-summary>
        {count('open')} por consolidar · {count('consolidated')} con fallos ya recordados · {count('single')} con una
        sola comprobación · {count('unchecked') + count('none')} sin comprobar
      </p>
      {track.sections.map(section => {
        const lessons = track.modules.filter(m => m.sectionId === section.id);
        if (!lessons.length) return null;
        const open = lessons.filter(m => byId.get(m.id)?.state === 'open').length;
        return (
          <details key={section.id} className="border-t border-ink-700 py-1">
            <summary className="flex min-h-11 cursor-pointer items-center justify-between gap-3 text-sm font-semibold text-slate-100">
              <span>{section.title}</span>
              <span className="text-xs font-normal text-slate-400">
                {open ? `${open} por consolidar` : `${lessons.length} ${lessons.length === 1 ? 'lección' : 'lecciones'}`}
              </span>
            </summary>
            <ul className="mb-2 space-y-2">
              {lessons.map(m => {
                const e = byId.get(m.id)!;
                const action = evidenceAction(e, m.hasQuiz);
                return (
                  <li key={m.id} className="text-sm">
                    <div className="flex flex-wrap items-baseline gap-x-2">
                      <span className="text-slate-100">{m.title}</span>
                      <span className={`rounded border px-1.5 text-xs ${TONE[e.state]}`}>{EVIDENCE_LABEL[e.state]}</span>
                    </div>
                    <p className="text-xs leading-relaxed text-slate-400">
                      {describeEvidence(e)}
                      {e.best !== undefined && ` Mejor nota del quiz: ${e.best} %.`}
                      {action && <>{' '}<Link to={action.to} className="inline-flex min-h-11 items-center text-cyan-300 underline">{action.label}</Link></>}
                    </p>
                  </li>
                );
              })}
            </ul>
          </details>
        );
      })}
    </Panel>
  );
}
