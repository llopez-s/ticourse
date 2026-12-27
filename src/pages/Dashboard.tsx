import { readReview } from '../lib/reviewSession';
import { hasNotebookDraft, isReviewDue, notebook } from '../lib/notebook';
import { bookmarks } from '../lib/reading';
import { Suspense, lazy, useMemo } from 'react';
import { Link } from 'react-router-dom';
// The planner is its own chunk: pages that never show it must not pay for it.
const StudySession = lazy(() => import('../components/StudySession'));
import { useStore } from '../lib/store';
import {
  contentSections,
  examReadiness,
  isOptionalSection,
  labsOf,
  modulesOf,
  nextModule,
  moduleById,
  trackOf,
  sectionMastery,
  sectionsOf,
} from '../data/courseProgress';
import { questsForDate, DAILY_ALL_BONUS, QUEST_POOL } from '../data/quests';
import { useCardCounts, useTrackCatalog } from '../components/Layout';
import { dayDiff } from '../lib/util';
import { useStudyDate } from '../lib/useStudyDate';
import { levelInfo, practicalTotal, rankFor } from '../lib/xp';
import { exemptActive, isDone } from '../lib/placement';
import { Bar, Panel, Ring } from '../components/Bits';
import { Skyline } from '../components/Skyline';
import { SecurityEvidencePanel } from '../components/SecurityEvidencePanel';

function QuestsPanel({ prerender }: { prerender: boolean }) {
  const day = useStore((s) => s.day);
  const today = useStudyDate();
  const quests = prerender ? QUEST_POOL : questsForDate(today);
  const live = day.date === today;
  const allDone = live && day.questsAwarded.includes('daily-all');

  return (
    <Panel>
      <div className="mb-3 flex items-center justify-between">
        <h2 className="font-bold text-slate-100">🗓️ Misiones diarias</h2>
        <span className="text-xs text-slate-500">
          {allDone ? `Bonus +${DAILY_ALL_BONUS} XP conseguido ✓` : `Las 3 = +${DAILY_ALL_BONUS} XP extra`}
        </span>
      </div>
      <div className="space-y-3" data-startup-quests={prerender || undefined}>
        {quests.map((q) => {
          const prog = live ? Math.min(day[q.counter], q.target) : 0;
          const done = live && day.questsAwarded.includes(q.id);
          return (
            <div key={q.id} data-quest={prerender ? q.id : undefined} className="flex items-center gap-3">
              <span className="text-xl">{q.icon}</span>
              <div className="min-w-0 flex-1">
                <div className="flex items-baseline justify-between gap-2">
                  <span
                    className={`text-sm font-medium ${done ? 'text-emerald-300 line-through' : 'text-slate-200'}`}
                  >
                    {q.desc}
                  </span>
                  <span className="font-mono text-xs text-slate-500">
                    {done ? '✓' : `${prog}/${q.target}`}
                  </span>
                </div>
                <Bar
                  value={done ? 100 : (prog / q.target) * 100}
                  color={done ? 'bg-emerald-400' : 'bg-cyan-400'}
                  className="mt-1 h-1.5"
                />
              </div>
              <span className="font-mono text-xs text-amber-300">+{q.xp}</span>
            </div>
          );
        })}
      </div>
    </Panel>
  );
}

function CampaignPanel() {
  const labs = useStore((s) => s.labs);
  const bosses = useStore((s) => s.bosses);
  const track = useTrackCatalog();
  const missions = track.labs
    .filter((l) => l.mission)
    .sort((a, b) => a.mission!.n - b.mission!.n);
  const secs = contentSections(track.id);
  const bossesDown = secs.filter((s) => (bosses[s.id] ?? 0) >= 80).length;

  return (
    <Panel>
      <div className="mb-1 font-mono text-[10px] uppercase tracking-[0.25em] text-emerald-400">
        Campaña narrativa
      </div>
      <h2 className="font-bold text-slate-100">🎖️ {track.campaign.title}</h2>
      <p className="mb-4 mt-1 text-xs leading-relaxed text-slate-400">
        {track.campaign.intro}
      </p>
      <div className="mb-3 space-y-2">
        {missions.map((m) => {
          const done = !!labs[m.id];
          return (
            <Link
              key={m.id}
              to={`/lab/${m.id}`}
              className={`flex items-center gap-2 rounded-lg border px-3 py-2 text-sm transition-colors ${
                done
                  ? 'border-emerald-500/30 bg-emerald-950/20 text-emerald-200'
                  : 'border-ink-600 bg-ink-850 text-slate-300 hover:bg-ink-800'
              }`}
            >
              <span className="font-mono text-xs">{done ? '✅' : '◻️'}</span>
              <span className="flex-1">
                Misión {m.mission!.n}: {m.title}
              </span>
              <span className="text-xs text-slate-500">{m.icon}</span>
            </Link>
          );
        })}
      </div>
      <div className="flex items-center gap-2 text-xs text-slate-400">
        <span>Bosses derrotados:</span>
        {secs.map((s) => (
          <span
            key={s.id}
            title={s.boss!.adversary}
            className={
              (bosses[s.id] ?? 0) >= 80 ? '' : 'opacity-25 grayscale'
            }
          >
            ⚔️
          </span>
        ))}
        <span className="ml-auto font-mono">
          {bossesDown}/{secs.length}
        </span>
      </div>
      {bossesDown >= 1 && (
        <details className="mt-3">
          <summary className="cursor-pointer text-xs font-semibold text-cyan-300">
            📁 Dossier del caso ({bossesDown}/{secs.length} fragmentos)
          </summary>
          <div className="mt-2 space-y-2">
            {secs
              .filter((s) => (bosses[s.id] ?? 0) >= 80)
              .map((s) => (
                <p
                  key={s.id}
                  className="rounded-lg border border-ink-700 bg-ink-850 p-3 font-mono text-[11px] leading-relaxed text-slate-300"
                >
                  {s.boss!.dossier}
                </p>
              ))}
          </div>
        </details>
      )}
    </Panel>
  );
}

/** Optional sections (SY0-801 novelties): outside the exam path, so a card of their own below the grid. */
function OptionalSections() {
  const s = useStore();
  const track = useTrackCatalog();
  const secs = sectionsOf(track.id).filter((sec) => isOptionalSection(sec.id));
  if (secs.length === 0) return null;
  return (
    <div className="mt-6">
      <h2 className="mb-3 text-sm font-bold uppercase tracking-wider text-slate-400">
        Opcional
      </h2>
      <div className="grid gap-3">
        {secs.map((sec) => {
          const mods = modulesOf(sec.id);
          const done = mods.filter((m) => isDone(s, m.id)).length;
          return (
            <div
              key={sec.id}
              className="flex flex-wrap items-center gap-4 rounded-xl border border-dashed border-ink-600 bg-ink-900/60 p-4"
            >
              <div className="min-w-0 flex-1">
                <div className="text-sm font-bold text-slate-100">
                  {sec.icon} {sec.title} · opcional
                </div>
                <div className="mt-0.5 text-xs text-slate-400">{sec.subtitle}</div>
                <div className="mt-1 font-mono text-[11px] text-slate-500">
                  {done}/{mods.length} lecciones hechas
                </div>
              </div>
              <Link
                to={`/section/${sec.id}`}
                className="rounded-lg border border-ink-600 px-4 py-2 text-sm font-semibold text-slate-200 hover:bg-ink-800"
              >
                {done > 0 ? 'Continuar' : 'Empezar'} →
              </Link>
            </div>
          );
        })}
      </div>
    </div>
  );
}

export default function Dashboard({ prerender = false }: { prerender?: boolean }) {
  const s = useStore();
  const track = useTrackCatalog();
  const { level } = levelInfo(s.xp);
  const rank = rankFor(level, track.ranks);
  const readiness = examReadiness(track.id, s);
  const next = nextModule(track.id, s);
  const history = notebook(track.id, s.resetGeneration);
  const draft = readReview(track.id, s.resetGeneration).review;
  // Match local references without downloading question banks on the panel.
  // The notebook verifies the current content before showing the question.
  const series = draft && draft.items.every(item => history?.some(m =>
    m.id === item.id && m.signature === item.signature)) ? draft : undefined;
  const unfinished = series && series.answers.length < series.items.length;
  const seriesLabel = series && (unfinished
    ? `Continuar repaso · pregunta ${series.answers.length + 1} de ${series.items.length}`
    : 'Ver resumen del repaso');
  const pending = history?.filter(m => m.schedule.reps < 2);
  const cards = useCardCounts();
  const today = useStudyDate();
  const now = Date.now();
  const due = pending?.filter(m => isReviewDue(m, now, today)).length ?? 0;
  const path = track.modules.filter(m => !isOptionalSection(m.sectionId));
  const read = path.filter(m => s.lessons[m.id]).length;
  const exempt = path.filter(m => !s.lessons[m.id] && exemptActive(s, m.id)).length;
  const marks = bookmarks(track.id, s.resetGeneration) ?? [];
  const recent = marks.map(mark => moduleById(mark.lesson))
    .find(mod => mod && trackOf(mod.sectionId) === track.id && !isDone(s, mod.id));
  const resume = next && marks.find(mark => mark.lesson === next.id);
  const continueSeries = !next && unfinished;
  const review = !next && (continueSeries || due > 0);
  const drill = !next && !review && cards.due > 0;
  const cardText = `${cards.due} para repasar hoy · ${cards.fresh} nuevas disponibles`;
  const returning = !!(read || exempt || recent || pending?.length || cards.due);
  // What the session planner may use: only counts and ids already stored in this browser.
  const read_ = path.filter(m => isDone(s, m.id));
  const untested = read_.find(m => m.hasQuiz && s.quizBest[m.id] === undefined);
  const weakest = read_.filter(m => m.hasQuiz && s.quizBest[m.id] !== undefined && s.quizBest[m.id] < 80)
    .sort((x, y) => s.quizBest[x.id] - s.quizBest[y.id])[0];
  const quizLength = track.id === 'gcti' ? 10 : 8;
  const signals = useMemo(() => ({
    series: unfinished && series ? { left: series.items.length - series.answers.length } : undefined,
    dueMistakes: due,
    pendingMistakes: (pending?.length ?? 0) - due,
    cardsDue: cards.due,
    cardsFresh: cards.fresh,
    lesson: next ? { id: next.id, title: next.title, minutes: next.minutes, resumeAt: resume ? resume.index : undefined } : undefined,
    quiz: untested ? { id: untested.id, title: untested.title, questions: quizLength } : undefined,
    practice: weakest ? { id: weakest.id, title: weakest.title, questions: quizLength, best: s.quizBest[weakest.id] } : undefined,
    sprint: track.id === 'secplus' ? undefined : track.exam.sprint,
    daysAway: s.streak.lastDay ? Math.max(0, dayDiff(s.streak.lastDay, today)) : null,
    lessonsDone: read + exempt,
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }), [unfinished, series?.answers.length, due, pending?.length,
    cards.due, cards.fresh, next?.id, resume?.index, untested?.id, weakest?.id, track.id, s.streak.lastDay, today, read, exempt]);

  return (
    <div className="study-home">
      {/* The channel banner's city: the greeting sits in its sky. Below xl the
          text takes the full width, so it stays above the skyline; from xl on it
          narrows and the low rooftops run under it, left of the beacon tower. */}
      <section className="relative mb-6 overflow-hidden rounded-xl border border-ink-700 bg-ink-950 @min-[80rem]/shell:min-h-[172px]">
        <div aria-hidden="true" className="city-sky absolute inset-0" />
        <Skyline className={`absolute inset-x-0 bottom-0 w-full @min-[48rem]/shell:h-[150px] ${returning ? 'h-[80px]' : 'h-[120px]'}`} />
        <div className={`relative px-5 pt-5 @min-[48rem]/shell:px-6 @min-[48rem]/shell:pb-[158px] @min-[80rem]/shell:max-w-[28rem] @min-[80rem]/shell:pb-12 ${returning ? 'pb-[88px]' : 'pb-[128px]'}`}>
          <div className="font-mono text-xs uppercase tracking-[0.2em] text-cyan-400">
            Centro de operaciones
          </div>
          <h1 className="mt-1 text-2xl font-bold text-slate-50">
            Hola, {rank.name} {rank.icon}
          </h1>
          <p className={`mt-1 text-sm text-slate-300 ${returning ? 'hidden @min-[48rem]/shell:block' : ''}`}>
            {track.tagline}
          </p>
          <p className="mt-1 text-xs text-slate-400">
            Nivel {level} · 🛠️ {practicalTotal(s.practical)} XP práctico
          </p>
        </div>
      </section>

      {/* top row: continue + readiness */}
      <div className="mb-5 grid gap-4 @min-[48rem]/shell:grid-cols-3">
        <Suspense fallback={<div className="min-h-64 rounded-xl border border-cyan-500/40 bg-ink-900 @min-[48rem]/shell:col-span-2" />}>
          <StudySession key={track.id} track={track.id} generation={s.resetGeneration} signals={signals} className="@min-[48rem]/shell:col-span-2" />
        </Suspense>
        <div className="flex items-center justify-center gap-4 rounded-xl border border-ink-700 bg-ink-900 p-4">
          <Ring
            value={readiness}
            size={84}
            stroke={8}
            color={readiness >= 75 ? '#34d399' : readiness >= 40 ? '#22d3ee' : '#64748b'}
          />
          <div className="min-w-[8rem] flex-1">
            <div className="text-sm font-bold text-slate-100">
              Progreso de estudio
            </div>
            <div className="text-xs leading-relaxed text-slate-400">
              Incluye convalidaciones y mejores notas. No predice tu nota de examen.
            </div>
          </div>
        </div>
      </div>
      <div className="mb-4 grid gap-3 @min-[40rem]/shell:grid-cols-2">
        <Link to={series && !continueSeries ? '/errors?resume=1' : '/errors'} className="rounded-xl border border-ink-600 p-4 text-sm text-cyan-200 hover:bg-ink-800">
          {series && !continueSeries ? seriesLabel : 'Cuaderno de errores'}
          <span className="block text-slate-300">{pending
            ? `${pending.length} por consolidar · ${due} para hoy` : 'Almacenamiento no disponible'}</span>
          {hasNotebookDraft(track.id, s.resetGeneration) && <span className="block text-amber-200">Cambios sin guardar en esta pestaña</span>}
          {!series && !!pending?.length && <span className="block text-xs text-slate-400">{pending.length === 1 ? 'Reintentar una pregunta' : `Repaso breve · hasta ${Math.min(3, pending.length)} preguntas`}</span>}
        </Link>
        <Link to={drill ? '/exam' : '/cards'} className="rounded-xl border border-ink-600 p-4 text-sm text-cyan-200 hover:bg-ink-800">
          {drill ? 'Examen de práctica' : 'Flashcards'}
          <span className="block text-slate-300">{drill ? 'Comprueba qué recuerdas' : cardText}</span>
        </Link>
        {review && <Link to="/exam" className="py-2 text-sm text-cyan-200 underline">Examen de práctica</Link>}
      </div>
      <details className="mb-4 text-sm text-slate-300">
        <summary className="cursor-pointer py-3 text-cyan-200">
          Cómo se calcula · {read} de {path.length} lecciones leídas{exempt > 0 && ` · ${exempt} solo por convalidación`}
        </summary>
        <p>El porcentaje promedia las secciones evaluables. En cada una cuentan las lecturas y convalidaciones (40 %), la mejor nota de cada quiz o convalidación (30 %), los laboratorios (15 %) y el jefe (15 %, máximo al llegar a 80 %). Si falta un componente, se reparte su peso entre los demás.</p>
        <p className="mt-2">Una nota antigua puede ocultar un fallo reciente. Consulta el cuaderno para decidir qué reforzar. Las tarjetas nuevas son opcionales y el límite diario se comparte entre cursos.</p>
      </details>
      {recent && recent.id !== next?.id && (
        <Link to={`/learn/${recent.id}?resume`} className="mb-5 block py-2 text-sm text-cyan-300 underline">
          Retomar otra lectura · {recent.title}
        </Link>
      )}

      {track.supuestos.length > 0 && (
        <Link
          to="/supuestos"
          className="mb-5 block rounded-xl border border-cyan-500/40 bg-cyan-950/20 p-4 transition-colors hover:border-cyan-400"
        >
          <div className="text-sm font-bold text-cyan-100">🗂️ Supuestos prácticos</div>
          <div className="mt-1 text-xs text-cyan-200/80">
            {track.supuestos.filter((m) => (s.supuestos[m.id]?.exam?.grade ?? 0) >= 5).length} de{' '}
            {track.supuestos.length} aprobados en simulacro
          </div>
        </Link>
      )}

      {track.placement.length > 0 &&
        (s.placement.some((p) => p.track === track.id) ? (
          <Link
            to="/placement"
            className="mb-5 block text-xs font-semibold text-cyan-300 hover:text-cyan-200"
          >
            🎯 Prueba de nivel · revisa qué puedes convalidar →
          </Link>
        ) : (
          <Link
            to="/placement"
            className="mb-5 block rounded-xl border border-cyan-500/40 bg-cyan-950/20 p-4 transition-colors hover:border-cyan-400"
          >
            <div className="text-sm font-bold text-cyan-100">
              🎯 ¿Ya sabes algo de esto?
            </div>
            <div className="mt-1 text-xs text-cyan-200/80">
              Haz la prueba de nivel y sáltate lo que ya dominas.
            </div>
          </Link>
        ))}



      <div className="mb-5 grid gap-4 @min-[48rem]/shell:grid-cols-2">
        <QuestsPanel prerender={prerender} />
        <CampaignPanel />
      </div>

      {track.id === 'secplus' ? <SecurityEvidencePanel /> : null}
      {/* sections */}
      <h2 className="mb-3 text-sm font-bold uppercase tracking-wider text-slate-400">
        Secciones del curso
      </h2>
      <div className="grid gap-3 @min-[40rem]/shell:grid-cols-2">
        {sectionsOf(track.id)
          .filter((sec) => !isOptionalSection(sec.id))
          .map((sec) => {
          const mods = modulesOf(sec.id);
          const labs = labsOf(sec.id);
          if (mods.length === 0 && sec.boss) {
            return (
              <div
                key={sec.id}
                className="flex items-center gap-4 rounded-xl border border-dashed border-ink-700 bg-ink-900/50 p-4 opacity-70"
              >
                <Ring value={0} size={56} stroke={5} />
                <div className="min-w-0 flex-1">
                  <div className="truncate text-sm font-bold text-slate-300">
                    {sec.icon} S{sec.num} · {sec.short}
                  </div>
                  <div className="mt-0.5 text-xs text-slate-500">
                    Próximamente · contenido en preparación
                  </div>
                </div>
              </div>
            );
          }
          const lessonsDone = mods.filter((m) => isDone(s, m.id)).length;
          const labsDone = labs.filter((l) => s.labs[l.id]).length;
          const mastery = sectionMastery(sec.id, s);
          const bossDown = (s.bosses[sec.id] ?? 0) >= 80;
          return (
            <Link
              key={sec.id}
              to={`/section/${sec.id}`}
              className="flex items-center gap-4 rounded-xl border border-ink-700 bg-ink-900 p-4 transition-colors hover:border-ink-500 hover:bg-ink-850"
            >
              <Ring value={mastery} size={56} stroke={5} />
              <div className="min-w-0 flex-1">
                <div className="truncate text-sm font-bold text-slate-100">
                  {sec.icon} S{sec.num} · {sec.short}
                </div>
                <div className="mt-0.5 text-xs text-slate-500">
                  {lessonsDone}/{mods.length} lecciones
                  {labs.length > 0 && <> · {labsDone}/{labs.length} labs</>}
                  {sec.boss && (
                    <>
                      {' '}
                      ·{' '}
                      <span className={bossDown ? 'text-emerald-400' : ''}>
                        {bossDown ? '⚔️ boss ✓' : '☠️ boss'}
                      </span>
                    </>
                  )}
                </div>
              </div>
              <span className="text-slate-600">→</span>
            </Link>
          );
        })}
      </div>

      <OptionalSections />
    </div>
  );
}
