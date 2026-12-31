import { useEffect, useMemo, useRef, useState, useLayoutEffect } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import quizzes from 'virtual:course-quiz-loaders';
import exams from 'virtual:course-exam-loaders';
import { moduleById, modulesOf, sectionsOf } from '../data/courseProgress';
import { useStore } from '../lib/store';
import { hasNotebookDraft, retryNotebook, isReviewDue, reviewQueue, plannedReview, plannedReviewQueue, projectNotebookRows, notebook, revealQuestions, recordMistakes, reviewPath, type Mistake } from '../lib/notebook';
import { readReview, restoreReview, saveReview } from '../lib/reviewSession';
import { md } from '../lib/md';
import { shuffle, todayStr } from '../lib/util';
import type { Question, TrackId } from '../lib/types';

type Item = { q: Question; lesson?: string; section?: string };
type Row = Item & { m: Mistake };
const primary = 'rounded-lg bg-cyan-400 px-4 py-3 font-bold text-ink-950';
const secondary = 'rounded-lg border border-slate-500 p-3 text-left text-slate-100';

async function bank(track: TrackId, ids: Set<string>) {
  const map = new Map<string, Item>();
  const sections = sectionsOf(track);
  const lessons = sections.flatMap(s => modulesOf(s.id)).filter(m => m.hasQuiz);
  // Only lesson banks with recorded errors need loading.
  await Promise.all(lessons.filter(m => [...ids].some(id => id.startsWith(m.id + 'q'))).map(async m => {
    const { default: questions } = await quizzes[m.id]();
    for (const q of questions) map.set(q.id, { q, lesson: m.id, section: m.sectionId });
  }));
  if (track !== 'secplus' && track !== 'actic' && [...ids].some(id => !map.has(id))) {
    const { default: scope } = await exams[track]();
    for (const q of scope.examBank ?? []) map.set(q.id, { q, section: sections.find(s => s.domain === q.domain)?.id });
  }
  return map;
}

export default function NotebookPage() {
  const track = useStore(s => s.track);
  const generation = useStore(s => s.resetGeneration);
  return <LoadNotebook key={track + generation} track={track} generation={generation} />;
}

function LoadNotebook({ track, generation }: { track: TrackId; generation: number }) {
  const [loaded, setLoaded] = useState<Map<string, Item>>();
  const [failed, setFailed] = useState(false);
  useEffect(() => {
    let current = true;
    const ids = new Set(notebook(track, generation)?.map(m => m.id));
    bank(track, ids).then(data => {
      if (current) setLoaded(data);
    }, () => {
      if (current) setFailed(true);
    });
    return () => { current = false; };
  }, [track, generation]);
  if (failed) return <div role="alert">No se han podido cargar las preguntas. Tu cuaderno sigue guardado.
    <button className={secondary} onClick={() => location.reload()}>Volver a cargar</button>
  </div>;
  if (!loaded) return <p role="status">Cargando las preguntas del cuaderno…</p>;
  return <Notebook track={track} generation={generation} questions={loaded} />;
}

function Related({ row }: { row: Row }) {
  const mod = row.lesson && moduleById(row.lesson);
  if (mod) return <Link className="text-cyan-300 underline" to={reviewPath(mod.id, row.q.reviewTarget)}>{row.q.reviewTarget?.label ?? mod.title}</Link>;
  return <Link className="text-cyan-300 underline" to={row.section ? '/section/' + row.section : '/search'}>Repasar <span lang={row.q.id.startsWith('op') ? 'es' : 'en'}>{row.q.domain}</span></Link>;
}

function ReviewStatus({ mistake }: { mistake?: Mistake }) {
  if (!mistake) return null;
  if (mistake.schedule.reps >= 2) return <p>Dos aciertos espaciados · Sin repaso pendiente</p>;
  const eligible = Math.max(mistake.attempted + 86400000, new Date(mistake.schedule.due + 'T00:00:00').getTime());
  // Avoid displaying an earlier minute than the actual 24-hour boundary.
  const next = new Date(Math.ceil(eligible / 60000) * 60000);
  const label = mistake.schedule.reps ? 'Un acierto espaciado' : mistake.immediate ? 'Acierto de práctica' : 'Por consolidar';
  return <p>{label} · {eligible <= Date.now() ? 'Disponible para repasar' :
    'Próximo repaso desde ' + next.toLocaleString('es', {dateStyle:'short',timeStyle:'short'})}</p>;
}

function Solution({ row, chosen }: { row: Row; chosen: number }) {
  const { q } = row;
  const lang = q.id.startsWith('op') ? 'es' : 'en';
  return <div className="space-y-3 py-3">
    {chosen !== q.answer && <p>Tu respuesta · {chosen < 0 ? 'En blanco' : <span lang={lang}>{md(q.choices[chosen])}</span>}</p>}
    {chosen >= 0 && chosen !== q.answer && q.choiceExplanations &&
      <p lang={lang}>{md(q.choiceExplanations[chosen])}</p>}
    <p data-solution={q.id} className="text-emerald-200">Correcta · <span lang={lang}>{md(q.choices[q.answer])}</span></p>
    <p lang={lang}>{md(q.explain)}</p>
    <Related row={row} />
  </div>;
}

function Notebook({ track, generation, questions }: {
  track: TrackId; generation: number; questions: Map<string, Item>;
}) {
  const [list, setList] = useState(() => notebook(track, generation));
  const [section, setSection] = useState('');
  const [lesson, setLesson] = useState('');
  const [params, setParams] = useSearchParams();
  const planned = plannedReview(params);
  const dueOnly = params.get('due') === '1';
  const [filter, setFilter] = useState(dueOnly ? 'due' : 'pending');
  const [reading, setReading] = useState<string[]>([]);
  // HashRouter keeps this view mounted when the short plan opens the full
  // notebook or history changes its query. Only reset on a new view intent,
  // not when the learner changes a filter or the resume flag is consumed.
  useLayoutEffect(() => {
    setFilter(dueOnly ? 'due' : 'pending');
    setReading([]);
  }, [dueOnly, planned?.mode, planned?.limit]);
  const typeFilter = useRef<HTMLSelectElement>(null);
  const [saved, setSaved] = useState(() => readReview(track, generation));

  // A filter or review step must not re-sign every recorded question. Both inputs
  // are replaced on data changes; eligibility still uses the live clock below.
  const rows = useMemo(() => projectNotebookRows(list, questions), [list, questions]);
  const paused = restoreReview(saved, rows);
  const initial = params.get('resume') === '1' ? paused : undefined;
  const [session, setSession] = useState<Row[]>(initial?.items ?? []);
  const [answers, setAnswers] = useState<number[]>(initial?.answers ?? []);
  const [index, setIndex] = useState(initial?.answers.length ?? 0);
  // Consume the panel shortcut once so a later pause survives a reload.
  useEffect(() => {
    if (params.get('resume') !== '1') return;
    const clean = new URLSearchParams(params);
    clean.delete('resume');
    setParams(clean, {replace:true});
  }, [params, setParams]);
  const [failed, setFailed] = useState(() => hasNotebookDraft(track, generation));
  const [retried, setRetried] = useState(false);
  const heading = useRef<HTMLHeadingElement>(null);
  const feedback = useRef<HTMLHeadingElement>(null);
  const row = session[index];
  const chosen = answers[index];
  const order = useMemo(() => row ? shuffle(row.q.choices.map((_, i) => i), String(Date.now())) : [], [row]);
  useLayoutEffect(() => {
    const el = chosen === undefined ? heading.current : feedback.current;
    el?.focus({ preventScroll: true });
    el?.scrollIntoView({ block: 'center' });
  }, [session, index, chosen, planned?.mode, planned?.limit]);

  const container = useRef<HTMLDivElement>(null);
  // A solution may stay open for days. Recheck only the answers actually in
  // view when returning to the tab or scrolling back to an old correction.
  useEffect(() => {
    const root = container.current;
    if (!root || !list?.length) return;
    const seen = new Map(list.map(m => [m.id, m.attempted]));
    const targets = () => root.querySelectorAll<HTMLElement>('[data-solution]');
    function refresh(elements: HTMLElement[]) {
      if (document.hidden || generation !== useStore.getState().resetGeneration) return;
      const exposed: Question[] = [];
      const now = Date.now();
      for (const el of elements) {
        const id = el.dataset.solution;
        if (!id || !seen.has(id) || now - seen.get(id)! < 60000 || el.closest('details:not([open])')) continue;
        const rect = el.getBoundingClientRect();
        const height = Math.min(innerHeight, rect.bottom) - Math.max(0, rect.top);
        const item = questions.get(id);
        if (!item || rect.height <= 0 || height < rect.height / 2) continue;
        const center = document.elementFromPoint(rect.left + rect.width / 2, rect.top + rect.height / 2);
        if (el.contains(center)) exposed.push(item.q);
      }
      if (!exposed.length) return;
      const ok = revealQuestions(track, generation, exposed);
      setFailed(!ok);
      setRetried(false);
      if (ok || hasNotebookDraft(track, generation)) setList(notebook(track, generation));
    }
    const resume = () => refresh(Array.from(targets()));
    const observer = typeof IntersectionObserver === 'undefined' ? null :
      new IntersectionObserver(entries => refresh(entries.filter(e => e.intersectionRatio >= 0.5)
        .map(e => e.target as HTMLElement)), {threshold: 0.5});
    targets().forEach(el => observer?.observe(el));
    document.addEventListener('visibilitychange', resume);
    window.addEventListener('pageshow', resume);
    return () => {
      observer?.disconnect();
      document.removeEventListener('visibilitychange', resume);
      window.removeEventListener('pageshow', resume);
    };
  }, [track, generation, list, questions, filter, section, lesson, session, index, chosen]);

  const selected = rows.filter(r => (!section || r.section === section) && (!lesson || r.lesson === lesson));
  const now = Date.now();
  const today = todayStr();
  const visible = selected.filter(({m}) => {
    if (filter === 'repeat') return m.misses >= 2;
    if (filter === 'blank') return m.chosen < 0;
    if (filter === 'due') return isReviewDue(m, now, today) || reading.includes(m.id);
    return filter === 'all' || m.schedule.reps < 2;
  });
  // Opening a solution postpones credit, but it must remain readable until closed.
  const available = filter === 'due' ? visible.filter(r => isReviewDue(r.m, now, today)) : visible;
  const queue = reviewQueue(available, now, today);
  const shortQueue = planned ? plannedReviewQueue(rows, planned, now, today) : [];
  const currentMistake = (item: Row) => list?.find(m => m.id === item.q.id);
  const allSpaced = session.every(item => (currentMistake(item)?.schedule.reps ?? 0) >= 2);
  const firstMiss = session.find((item, i) => answers[i] !== item.q.answer);
  function pause() {
    setSession([]);
    setIndex(0);
    setAnswers([]);
  }
  function start(items: Row[]) {
    setSaved(saveReview(track, generation, saved, items, []));
    setReading([]);
    setIndex(0);
    setSession(items);
    setAnswers([]);
  }
  function answer(i: number) {
    if (chosen !== undefined || !row || useStore.getState().resetGeneration !== generation) return;
    const ok = recordMistakes(track, generation, [{q: row.q, chosen: i}]);
    setFailed(!ok);
    setRetried(false);
    setList(notebook(track, generation));
    if (ok) setSaved(saveReview(track, generation, saved, session, [...answers, i]));
    setAnswers([...answers, i]);
  }
  function retry() {
    const ok = retryNotebook(track, generation);
    setList(notebook(track, generation));
    setRetried(true);
    setFailed(!ok);
    if (!ok) return;
    if (session.length) setSaved(saveReview(track, generation, saved, session, answers));
    heading.current?.focus();
  }
  const lastResult = row && currentMistake(row);
  return <div ref={container} className="space-y-4 [overflow-wrap:anywhere] text-slate-200">
    <h1 className="text-2xl font-bold" ref={heading} tabIndex={-1}>
      {row ? 'Repaso · ' + (index + 1) + ' de ' + session.length : session.length ? 'Resultado del repaso' : 'Cuaderno de errores'}
    </h1>
    {failed && list && hasNotebookDraft(track, generation) ? <div className="space-y-2 rounded-xl border border-amber-500 p-3">
      <p role="alert">{retried ? 'Los cambios siguen sin guardarse.' : 'Cambios del cuaderno sin guardar.'} Solo están en esta pestaña. Revisa el espacio o los permisos y vuelve a guardar antes de recargar o cerrar.</p>
      <button className={secondary} onClick={retry}>Guardar cambios del cuaderno</button>
    </div> : failed || !list ? <p role="alert">No se puede actualizar el cuaderno. Comprueba el almacenamiento y si otra pestaña ha cambiado los datos. El progreso general se gestiona aparte.</p>
      : retried && <p role="status">Cambios del cuaderno guardados.</p>}
    {saved.unavailable && <p role="alert">No se puede actualizar la serie guardada. Puedes seguir practicando aquí. Si tienes otra pestaña abierta, recarga antes de retomar el repaso.</p>}
    {row ? <>
      <p lang={track === 'opo' ? 'es' : 'en'}>{md(row.q.prompt)}</p>
      {chosen === undefined ? <div role="group" aria-label={`Respuestas de la pregunta ${index + 1}`} className="grid gap-3">
        {order.map(i => <button key={i} className={secondary} lang={track === 'opo' ? 'es' : 'en'} onClick={() => answer(i)}>{md(row.q.choices[i])}</button>)}
        <button className={secondary} onClick={() => answer(-1)}>Dejar en blanco</button>
      </div> : <>
        <h2 tabIndex={-1} ref={feedback} className="text-xl font-bold">{chosen === row.q.answer ? 'Acierto' : chosen < 0 ? 'En blanco' : 'Incorrecto'}</h2>
        {chosen === row.q.answer && lastResult && <p role="status" className="text-sm text-cyan-200">
          {lastResult.immediate
            ? 'Acierto de práctica. Aún no cuenta como acierto espaciado. Espera al próximo repaso sin consultar la solución.'
            : lastResult.schedule.reps >= 2 ? 'Ya has conseguido dos aciertos espaciados.' : 'Primer acierto espaciado. Queda otro repaso para consolidar.'}
        </p>}
        <Solution row={row} chosen={chosen} />
      </>}
      <div className="flex flex-wrap gap-3">
        {chosen !== undefined && <button className={primary} onClick={() => setIndex(index + 1)}>{index + 1 < session.length ? 'Siguiente' : 'Ver resumen'}</button>}
        {!failed && !saved.unavailable && <button className={secondary} onClick={pause}>Pausar repaso</button>}
      </div>
    </> : session.length ? <>
      <p>Has acertado {session.filter((r,i) => r.q.answer === answers[i]).length} de {session.length}.</p>
      {firstMiss ? <p>Empieza por <Related row={firstMiss} />. Explica qué pista te faltó antes de volver a intentarlo.</p>
        : <p>Has acertado toda la serie. {allSpaced
          ? 'Cada pregunta tiene dos aciertos espaciados. Prueba a explicar los conceptos con un ejemplo distinto.'
          : 'Para comprobar qué recuerdas sin pistas, espera al próximo repaso de cada pregunta pendiente.'}</p>}
      {session.map((r,i) => <div key={r.q.id} className="space-y-2 border-t border-slate-600 pt-3">
        <h2 className="font-bold">Pregunta {i + 1} · {answers[i] === r.q.answer ? 'Acierto' : answers[i] < 0 ? 'En blanco' : 'Por reforzar'} · <span lang={track === 'opo' ? 'es' : 'en'}>{r.q.domain}</span></h2>
        <p lang={track === 'opo' ? 'es' : 'en'}>{md(r.q.prompt)}</p>
        <ReviewStatus mistake={currentMistake(r)} />
        <Related row={r} />
      </div>)}
      <button className={primary} onClick={() => start([])}>Volver al cuaderno</button>
    </> : <>
      {paused && <section aria-label="Último repaso" className="space-y-3 rounded-xl border border-cyan-700 p-4">
        <h2 className="font-bold">{paused.answers.length === paused.items.length ? 'Repaso terminado' : 'Repaso en curso'}</h2>
        <p>{paused.answers.length} de {paused.items.length} respuestas guardadas en este navegador.</p>
        <div className="flex flex-wrap gap-3">
          <button className={primary} onClick={() => {
            setReading([]);
            setSession(paused.items);
            setAnswers(paused.answers);
            setIndex(paused.answers.length);
          }}>{paused.answers.length === paused.items.length ? 'Ver resumen guardado' : 'Continuar repaso'}</button>
          <button className={secondary} onClick={() => start([])}>Cerrar serie y conservar errores</button>
        </div>
        <p className="text-sm">Para iniciar otra serie, cierra esta. Los fallos y aciertos registrados se conservan.</p>
      </section>}
      {saved.review && !paused && <p role="status">La serie guardada contiene preguntas que han cambiado o ya no están disponibles. Puedes iniciar otra.</p>}
      <p>El historial detallado empieza con esta versión en este navegador. Incluye quizzes de lección y exámenes comunes finalizados. El repaso no da XP ni cambia tus notas.</p>
      <p>Para confirmar un recuerdo, acierta en dos repasos espaciados. Espera la fecha indicada y deja al menos 24 horas desde tu último intento. Si vuelves a ver la solución, el plazo vuelve a empezar.</p>
      {list && list.length > rows.length && <p>Hay preguntas actualizadas o retiradas. Se omiten para evitar mostrar una corrección equivocada.</p>}
      {planned ? <section aria-label="Tramo del plan de hoy" className="space-y-3 rounded-xl border border-cyan-700 p-4">
        <h2 className="font-bold">Tramo del plan de hoy</h2>
        <p>Hasta {planned.limit} {planned.limit === 1 ? 'pregunta' : 'preguntas'} · {planned.mode === 'due' ? 'repaso espaciado pendiente' : 'práctica sin repaso pendiente'}. Las demás quedan para otro rato.</p>
        <p role="status">{shortQueue.length
          ? shortQueue.length === 1 ? '1 pregunta disponible para este tramo.' : shortQueue.length + ' preguntas disponibles para este tramo.'
          : 'Ya no hay preguntas disponibles para este tramo.'}</p>
        {!paused && shortQueue.length > 0 && <button className={primary} onClick={() => start(shortQueue)}>
          Repasar {shortQueue.length} {shortQueue.length === 1 ? 'pregunta' : 'preguntas'} del plan
        </button>}
        <Link to={planned.mode === 'due' ? '/errors?due=1' : '/errors'} className="block min-h-11 py-2 text-cyan-300 underline">Ver cuaderno completo</Link>
      </section> : <>
      <div className="grid gap-3 md:grid-cols-3">
        <select aria-label="Sección" className="min-w-0 bg-slate-800 p-3" value={section} onChange={e => {setReading([]); setSection(e.target.value); setLesson('');}}>
          <option value="">Todas las secciones</option>
          {sectionsOf(track).map(s => <option key={s.id} value={s.id}>{s.short}</option>)}
        </select>
        <select aria-label="Lección" className="min-w-0 bg-slate-800 p-3" value={lesson} onChange={e => {setReading([]); setLesson(e.target.value);}}>
          <option value="">Todas las lecciones</option>
          {sectionsOf(track).filter(s => !section || section === s.id).flatMap(s => modulesOf(s.id)).map(m => <option key={m.id} value={m.id}>{m.title}</option>)}
        </select>
        <select ref={typeFilter} aria-label="Tipo de error" className="min-w-0 bg-slate-800 p-3" value={filter} onChange={e => {setReading([]); setFilter(e.target.value);}}>
          <option value="pending">Por consolidar</option><option value="due">Para hoy</option>
          <option value="repeat">Recurrentes</option><option value="blank">En blanco</option><option value="all">Todo el historial</option>
        </select>
      </div>
      <p role="status">{queue.length ? queue.length === 1 ? '1 pregunta' : queue.length + ' preguntas' : reading.length ? 'Sin más preguntas para hoy.' : 'No hay errores para esta selección.'}</p>
      {queue.length > 1 && <p className="text-sm text-slate-300">La serie prioriza los repasos vencidos y después los fallos recurrentes.</p>}
      <div className="flex flex-wrap gap-3">
        {!paused && [3,5,10].filter(n => n <= queue.length || (n === 3 && queue.length > 0)).map(n =>
          <button key={n} className={n === 3 ? primary : secondary} onClick={() => start(queue.slice(0,n))}>Repasar {Math.min(n, queue.length)}</button>)}
      </div>
      {visible.map((r,i) => <article key={r.q.id} aria-labelledby={`error-${r.q.id}`} className="space-y-3 rounded-xl border border-slate-600 p-4">
        <h2 id={`error-${r.q.id}`} className="font-bold">Pregunta {i + 1} · <span lang={track === 'opo' ? 'es' : 'en'}>{r.q.domain}</span></h2>
        <p className="text-sm text-cyan-200">{new Date(r.m.last).toLocaleDateString('es')} · {r.m.misses} {r.m.misses === 1 ? 'fallo' : 'fallos'} · {r.m.blanks} en blanco</p>
        <p lang={track === 'opo' ? 'es' : 'en'}>{md(r.q.prompt)}</p>
        <ReviewStatus mistake={r.m} />
        {!paused && <button className={secondary} onClick={() => start([r])}>Reintentar<span className="sr-only"> pregunta {i + 1}</span></button>}
        <details onToggle={event => {
          if (useStore.getState().resetGeneration !== generation) return;
          if (!event.currentTarget.open) {
            if (reading.includes(r.m.id)) {
              if (event.currentTarget.contains(document.activeElement)) typeFilter.current?.focus();
              setReading(ids => ids.filter(id => id !== r.m.id));
            }
            return;
          }
          const ok = revealQuestions(track, generation, [r.q]);
          setFailed(!ok);
          setRetried(false);
          if (filter === 'due') setReading(ids => [...ids, r.m.id]);
          if (ok || hasNotebookDraft(track, generation)) setList(notebook(track, generation));
        }}><summary className="min-h-11 cursor-pointer py-3 text-cyan-300">Ver corrección<span className="sr-only"> de la pregunta {i + 1}</span></summary>
          {reading.includes(r.m.id) && <p className="mt-2 text-sm text-amber-200">Has visto la solución. Al cerrar, la pregunta saldrá de «Para hoy» y seguirá en «Por consolidar».</p>}
          <Solution row={r} chosen={r.m.chosen} />
        </details>
      </article>)}
      </>}
      <Link to="/" className="block text-cyan-300 underline">Volver al panel</Link>
    </>}
  </div>;
}
