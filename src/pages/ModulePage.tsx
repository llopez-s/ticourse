import { ReadingPlace } from '../components/ReadingPlace';
import { useMemo, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import type { CatalogModule } from '../data/courseCatalog';
import type { CourseLesson } from '../data/courseLesson';
import { nextLessonAfter, sectionById, trackOf } from '../data/courseProgress';
import { useStore } from '../lib/store';
import { exemptActive } from '../lib/placement';
import BlockRenderer from '../components/BlockRenderer';
import { Panel } from '../components/Bits';
import { useSyncTrack } from '../components/Layout';
import { SecurityLessonApplication } from '../components/SecurityLearning';

export default function ModulePage({ mod, content }: { mod: CatalogModule; content: CourseLesson }) {
  const [params] = useSearchParams();
  const blockParam = params.get('block');
  const focusedBlock = blockParam !== null && /^\d+$/.test(blockParam) ? Number(blockParam) : null;
  const lessons = useStore((s) => s.lessons);
  const exempt = useStore((s) => s.exempt);
  const completeLesson = useStore((s) => s.completeLesson);
  const [answered, setAnswered] = useState(0);
  useSyncTrack(mod.sectionId);

  const totalChecks = useMemo(
    () => content.blocks.filter((b) => b.t === 'check' && !b.q.optional).length,
    [content],
  );

  // Long lessons get a way to jump to a section; the target is focused and outlined on arrival.
  const headings = useMemo(
    () => content.blocks.flatMap((b, index) => b.t === 'h' ? [{ index, text: b.text }] : []),
    [content],
  );

  const section = sectionById(mod.sectionId);
  const completed = !!lessons[mod.id];
  const convalidated = !completed && exemptActive({ exempt }, mod.id);
  const canComplete = answered >= totalChecks;
  // The exam path never leads into an optional section; inside one, "next"
  // simply follows its own lessons.
  const nextMod = nextLessonAfter(trackOf(mod.sectionId), mod);

  return (
    <div>
      <div className="mb-6">
        <Link
          to={`/section/${mod.sectionId}`}
          className="font-mono text-xs uppercase tracking-[0.2em] text-cyan-400 hover:text-cyan-300"
        >
          ← S{section?.num} · {section?.short}
        </Link>
        <h1 tabIndex={-1} className="mt-1 text-2xl font-bold text-slate-50">{mod.title}</h1>
        <div className="mt-1 text-xs text-slate-500">
          ⏱ {mod.minutes} min de lectura y práctica
          {completed && (
            <span className="ml-2 font-semibold text-emerald-400">
              ✓ completada
            </span>
          )}
        </div>
      </div>

      <ReadingPlace
        track={trackOf(mod.sectionId)}
        lesson={mod.id}
        blocks={content.blocks}
        intro={<>
          <Panel className="mb-6">
            <div className="mb-2 text-xs font-bold uppercase tracking-wider text-slate-400">
              🎯 Objetivos
            </div>
            <ul className="list-disc space-y-1 pl-5 text-sm text-slate-300 marker:text-cyan-400">
              {content.objectives.map((o, i) => (
                <li key={i}>{o}</li>
              ))}
            </ul>
          </Panel>

          {headings.length >= 4 && (
            <details className="mb-6 rounded-xl border border-ink-700 bg-ink-900 px-4" data-lesson-contents>
              <summary className="flex min-h-11 cursor-pointer items-center text-sm font-semibold text-slate-100">
                En esta lección · {headings.length} apartados
              </summary>
              <nav aria-label="Apartados de la lección">
                <ol className="mb-3 list-decimal pl-5 text-sm marker:text-slate-500">
                  {headings.map(h => (
                    <li key={h.index}>
                      <Link replace to={`/learn/${mod.id}?block=${h.index}`} className="inline-flex min-h-11 items-center text-cyan-300 underline">
                        {h.text}
                      </Link>
                    </li>
                  ))}
                </ol>
              </nav>
            </details>
          )}

          {convalidated && (
            <Panel className="mb-6 border-cyan-500/40 bg-cyan-950/20 text-sm text-cyan-100">
              ⏩ Convalidada por tu prueba de nivel. Puedes leerla igualmente — al terminarla
              contará como estudiada.
            </Panel>
          )}
        </>}
      >
        <BlockRenderer
          blocks={content.blocks}
          lessonVideos={content.study?.videos}
          focusedBlock={focusedBlock}
          rewardEnabled={!completed}
          onCheckAnswered={() => setAnswered((a) => a + 1)}
        />
      </ReadingPlace>

      <SecurityLessonApplication items={content.study?.application} />
      <div className="mt-8 rounded-2xl border border-ink-700 bg-ink-900 p-5">
        {!completed ? (
          <>
            <div className="mb-3 text-sm text-slate-300">
              {totalChecks > 0 && !canComplete
                ? `Responde los checkpoints para completar la lección (${answered}/${totalChecks}).`
                : '¡Lección leída! Márcala como completada para ganar XP.'}
            </div>
            <button
              onClick={() => completeLesson(mod.id)}
              disabled={!canComplete}
              className="rounded-lg bg-emerald-500 px-5 py-2.5 text-sm font-bold text-ink-950 transition-colors hover:bg-emerald-400 disabled:cursor-not-allowed disabled:bg-ink-700 disabled:text-slate-500"
            >
              ✓ Completar lección (+50 XP)
            </button>
          </>
        ) : (
          <div className="flex flex-wrap items-center gap-3">
            <span className="text-sm font-semibold text-emerald-400">
              ✓ Lección completada
            </span>
            <div className="ml-auto flex flex-wrap gap-2">
              {mod.hasQuiz && (
                <Link
                  to={`/quiz/${mod.id}`}
                  className="rounded-lg bg-cyan-500 px-4 py-2 text-sm font-bold text-ink-950 hover:bg-cyan-400"
                >
                  🎯 Hacer el quiz
                </Link>
              )}
              {nextMod && (
                <Link
                  to={`/learn/${nextMod.id}`}
                  className="rounded-lg border border-ink-600 px-4 py-2 text-sm font-semibold text-slate-200 hover:bg-ink-800"
                >
                  Siguiente lección →
                </Link>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
