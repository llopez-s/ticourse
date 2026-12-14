import { lessonDraft, type QuizStep } from '../lib/lessonDraft';
import { lazy, useCallback, useMemo, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { moduleById, sectionById, trackOf } from '../data/courseProgress';
import loaders from 'virtual:course-quiz-loaders';
import type { CatalogModule } from '../data/courseCatalog';
import type { Question } from '../lib/types';
import { useStore } from '../lib/store';
import QuizEngine from '../components/QuizEngine';
import { shuffle } from '../lib/util';
import { PageTitle } from '../components/Bits';
import { useSyncTrack } from '../components/Layout';

// Keep the lazy component stable across retries and use the route's Suspense/error boundary.
const quizzes = new Map(Object.entries(loaders).map(([id, load]) => [
  id, lazy(async () => {
    const { default: bank } = await load();
    return { default: ({ mod }: { mod: CatalogModule }) => <Quiz mod={mod} bank={bank} /> };
  }),
]));

export default function QuizPage() {
  const { moduleId } = useParams();
  const mod = moduleById(moduleId ?? '');
  useSyncTrack(mod?.sectionId);
  const Page = mod && quizzes.get(mod.id);
  if (!mod || !Page) return <p className="text-slate-400">Quiz no encontrado.</p>;
  return <Page mod={mod} />;
}

function Quiz({ mod, bank }: { mod: CatalogModule; bank: Question[] }) {
  const finishQuiz = useStore((s) => s.finishQuiz);
  const [attempt, setAttempt] = useState(0);

  const [draft] = useState(() => lessonDraft(mod.id, useStore.getState().resetGeneration, bank));
  const [failed, setFailed] = useState(draft.blocked);
  const [finished, setFinished] = useState(false);
  const resume = attempt === 0 ? draft.initial : undefined;
  const [openedAt] = useState(Date.now);
  const attemptSeed = resume?.seed ?? `${mod.id}-${openedAt}-${attempt}`;
  const questions = useMemo(() => shuffle(bank, attemptSeed), [bank, attemptSeed]);

  const save = useCallback((step: QuizStep) => {
    const empty = !step.idx && step.chosen === null && step.conf === 'med';
    setFailed(!(empty ? draft.save() : draft.save(attemptSeed, step)));
  }, [draft, attemptSeed]);

  function restart() {
    setFailed(!draft.save());
    setFinished(false);
    setAttempt(a => a + 1);
  }

  const section = sectionById(mod.sectionId);

  return (
    <div>
      <PageTitle
        kicker={`Quiz · S${section?.num}`}
        title={`🎯 ${mod.title}`}
        sub="Apuesta tu confianza en cada respuesta: gana más XP si aciertas con confianza alta, pero pierdes si fallas. Así entrenas tu calibración estimativa."
      />
      {resume && !finished && (
        <div className="mb-3 flex flex-wrap items-center gap-x-3 text-sm text-slate-300">
          <span>Intento recuperado en esta pestaña. Las respuestas confirmadas ya cuentan.</span>
          <button className="min-h-11 text-cyan-300 underline" onClick={() => {
            if (window.confirm('¿Descartar este intento? Se mantienen los XP y los errores ya registrados.')) restart();
          }}>Empezar de nuevo</button>
        </div>
      )}
      {failed && <p role="status">No se puede guardar este intento en la pestaña. Si recargas, podrías perder respuestas.</p>}
      <QuizEngine
        lessonTrack={trackOf(mod.sectionId)}
        resume={resume?.step}
        onStep={save}
        key={attempt}
        questions={questions}
        mode="quiz"
        attemptSeed={attemptSeed}
        onFinish={(r) => {
          setFinished(true);
          setFailed(!draft.save());
          finishQuiz(mod.id, r.pct, r.maxCombo);
        }}
        onRetry={restart}
        resultExtra={() => (
          <div className="mb-4 flex flex-wrap gap-2">
            <Link
              to={`/section/${mod.sectionId}`}
              className="rounded-lg border border-ink-600 px-4 py-2 text-sm font-semibold text-slate-200 hover:bg-ink-800"
            >
              ← Volver a la sección
            </Link>
          </div>
        )}
      />
    </div>
  );
}
