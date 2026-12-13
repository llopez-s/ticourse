import { lazy, useMemo, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { moduleById, sectionById } from '../data/courseProgress';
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

  const [openedAt] = useState(Date.now);
  const attemptSeed = `${mod.id}-${openedAt}-${attempt}`;
  const questions = useMemo(() => shuffle(bank, attemptSeed), [bank, attemptSeed]);

  const section = sectionById(mod.sectionId);

  return (
    <div>
      <PageTitle
        kicker={`Quiz · S${section?.num}`}
        title={`🎯 ${mod.title}`}
        sub="Apuesta tu confianza en cada respuesta: gana más XP si aciertas con confianza alta, pero pierdes si fallas. Así entrenas tu calibración estimativa."
      />
      <QuizEngine
        key={attempt}
        questions={questions}
        mode="quiz"
        attemptSeed={attemptSeed}
        onFinish={(r) => finishQuiz(mod.id, r.pct, r.maxCombo)}
        onRetry={() => setAttempt((a) => a + 1)}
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
