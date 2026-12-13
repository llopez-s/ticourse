import { useEffect, useMemo, useRef, useState, useLayoutEffect } from 'react';
import { Link } from 'react-router-dom';
import quizzes from 'virtual:course-quiz-loaders';
import exams from 'virtual:course-exam-loaders';
import { moduleById, modulesOf, sectionsOf } from '../data/courseProgress';
import { useStore } from '../lib/store';
import { matches, notebook, reveal, recordMistakes, type Mistake } from '../lib/notebook';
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
  if (track !== 'secplus' && [...ids].some(id => !map.has(id))) {
    const { default: scope } = await exams[track]();
    for (const q of scope.examBank ?? []) map.set(q.id, { q, section: sections.find(s => s.domain === q.domain)?.id });
  }
  return map;
}

export default function NotebookPage() {
  const track = useStore(s => s.track);
  const generation = useStore(s => s.resetGeneration);
  return <LoadNotebook key={track} track={track} generation={generation} />;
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
  if (mod) return <Link className="text-cyan-300 underline" to={'/learn/' + mod.id}>{mod.title}</Link>;
  return <Link className="text-cyan-300 underline" to={row.section ? '/section/' + row.section : '/search'}>Repasar {row.q.domain}</Link>;
}

function Solution({ row, chosen }: { row: Row; chosen: number }) {
  const { q } = row;
  const lang = q.id.startsWith('op') ? 'es' : 'en';
  return <div className="space-y-3 py-3">
    <p>Tu respuesta · {chosen < 0 ? 'En blanco' : <span lang={lang}>{md(q.choices[chosen])}</span>}</p>
    {chosen >= 0 && chosen !== q.answer && q.choiceExplanations &&
      <p lang={lang}>{md(q.choiceExplanations[chosen])}</p>}
    <p className="text-emerald-200">Correcta · <span lang={lang}>{md(q.choices[q.answer])}</span></p>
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
  const [filter, setFilter] = useState('pending');
  const [session, setSession] = useState<Row[]>([]);
  const [answers, setAnswers] = useState<number[]>([]);
  const [index, setIndex] = useState(0);
  const [failed, setFailed] = useState(false);
  const heading = useRef<HTMLHeadingElement>(null);
  const feedback = useRef<HTMLHeadingElement>(null);
  const row = session[index];
  const chosen = answers[index];
  const order = useMemo(() => row ? shuffle(row.q.choices.map((_, i) => i), String(Date.now())) : [], [row]);
  useLayoutEffect(() => {
    const el = chosen === undefined ? heading.current : feedback.current;
    el?.focus({ preventScroll: true });
    el?.scrollIntoView({ block: 'center' });
  }, [session, index, chosen]);

  const rows = (list ?? []).flatMap(m => {
    const item = questions.get(m.id);
    return item && matches(m, item.q) ? [{ ...item, m }] : [];
  });
  const selected = rows.filter(r => (!section || r.section === section) && (!lesson || r.lesson === lesson));
  const visible = selected.filter(({m}) => {
    if (filter === 'repeat') return m.misses >= 2;
    if (filter === 'blank') return m.chosen < 0;
    if (filter === 'due') return m.schedule.reps < 2 && m.schedule.due <= todayStr() && Date.now() - m.attempted >= 86400000;
    return filter === 'all' || m.schedule.reps < 2;
  });
  function start(items: Row[]) {
    setIndex(0);
    setSession(items);
    setAnswers([]);
  }
  function answer(i: number) {
    if (chosen !== undefined || !row || useStore.getState().resetGeneration !== generation) return;
    if (!recordMistakes(track, generation, [{q: row.q, chosen: i}])) setFailed(true);
    else setList(notebook(track, generation));
    setAnswers([...answers, i]);
  }
  return <div className="space-y-4 [overflow-wrap:anywhere] text-slate-200">
    <h1 className="text-2xl font-bold" ref={heading} tabIndex={-1}>
      {row ? 'Repaso · ' + (index + 1) + ' de ' + session.length : session.length ? 'Resultado del repaso' : 'Cuaderno de errores'}
    </h1>
    {(failed || !list) && <p role="alert">No se puede guardar el cuaderno en este navegador. El progreso general se gestiona aparte.</p>}
    {row ? <>
      <p lang={track === 'opo' ? 'es' : 'en'}>{md(row.q.prompt)}</p>
      {chosen === undefined ? <div className="grid gap-3">
        {order.map(i => <button key={i} className={secondary} lang={track === 'opo' ? 'es' : 'en'} onClick={() => answer(i)}>{md(row.q.choices[i])}</button>)}
        <button className={secondary} onClick={() => answer(-1)}>Dejar en blanco</button>
      </div> : <>
        <h2 tabIndex={-1} ref={feedback} className="text-xl font-bold">{chosen === row.q.answer ? 'Acierto' : chosen < 0 ? 'En blanco' : 'Incorrecto'}</h2>
        <Solution row={row} chosen={chosen} />
        <button className={primary} onClick={() => setIndex(index + 1)}>{index + 1 < session.length ? 'Siguiente' : 'Ver resumen'}</button>
      </>}
    </> : session.length ? <>
      <p>Has acertado {session.filter((r,i) => r.q.answer === answers[i]).length} de {session.length}. Revisa primero los fallos y vuelve otro día para comprobar qué recuerdas.</p>
      {session.map((r,i) => <div key={r.q.id} className="space-y-2 border-t border-slate-600 pt-3">
        <strong>{answers[i] === r.q.answer ? 'Acierto' : answers[i] < 0 ? 'En blanco' : 'Por reforzar'} · {r.q.domain}</strong>
        <p lang={track === 'opo' ? 'es' : 'en'}>{md(r.q.prompt)}</p><Related row={r} />
      </div>)}
      <button className={primary} onClick={() => start([])}>Volver al cuaderno</button>
    </> : <>
      <p>El historial detallado empieza con esta versión en este navegador. Incluye quizzes de lección y exámenes comunes finalizados. El repaso no da XP ni cambia tus notas.</p>
      <p>Para confirmar un recuerdo, acierta en dos repasos espaciados. Deja al menos 24 horas desde tu último intento o consulta de la solución y espera la fecha indicada.</p>
      {list && list.length > rows.length && <p>Hay preguntas actualizadas o retiradas. Se omiten para evitar mostrar una corrección equivocada.</p>}
      <div className="grid gap-3 md:grid-cols-3">
        <select aria-label="Sección" className="min-w-0 bg-slate-800 p-3" value={section} onChange={e => {setSection(e.target.value); setLesson('');}}>
          <option value="">Todas las secciones</option>
          {sectionsOf(track).map(s => <option key={s.id} value={s.id}>{s.short}</option>)}
        </select>
        <select aria-label="Lección" className="min-w-0 bg-slate-800 p-3" value={lesson} onChange={e => setLesson(e.target.value)}>
          <option value="">Todas las lecciones</option>
          {sectionsOf(track).filter(s => !section || section === s.id).flatMap(s => modulesOf(s.id)).map(m => <option key={m.id} value={m.id}>{m.title}</option>)}
        </select>
        <select aria-label="Tipo de error" className="min-w-0 bg-slate-800 p-3" value={filter} onChange={e => setFilter(e.target.value)}>
          <option value="pending">Por consolidar</option><option value="due">Para hoy</option>
          <option value="repeat">Recurrentes</option><option value="blank">En blanco</option><option value="all">Todo el historial</option>
        </select>
      </div>
      <p role="status">{visible.length ? visible.length === 1 ? '1 pregunta' : visible.length + ' preguntas · errores más recientes primero' : 'No hay errores para esta selección.'}</p>
      <div className="flex flex-wrap gap-3">
        {[3,5,10].filter(n => n <= visible.length || (n === 3 && visible.length > 0)).map(n =>
          <button key={n} className={n === 3 ? primary : secondary} onClick={() => start(visible.slice(0,n))}>Repasar {Math.min(n, visible.length)}</button>)}
      </div>
      {visible.map(r => <article key={r.q.id} className="space-y-3 rounded-xl border border-slate-600 p-4">
        <p className="text-sm text-cyan-200">{r.q.domain} · {new Date(r.m.last).toLocaleDateString('es')} · {r.m.misses} {r.m.misses === 1 ? 'fallo' : 'fallos'} · {r.m.blanks} en blanco</p>
        <p lang={track === 'opo' ? 'es' : 'en'}>{md(r.q.prompt)}</p>
        <p>{r.m.schedule.reps >= 2 ? 'Dos aciertos espaciados' : r.m.schedule.reps ? 'Un acierto espaciado' : r.m.immediate ? 'Acierto de práctica' : 'Por consolidar'} · Próximo repaso desde {new Date(Math.max(r.m.attempted + 86400000, new Date(r.m.schedule.due + 'T00:00:00').getTime())).toLocaleString('es', {dateStyle:'short',timeStyle:'short'})}</p>
        <button className={secondary} onClick={() => start([r])}>Reintentar</button>
        <details onToggle={event => {
          if (!event.currentTarget.open || useStore.getState().resetGeneration !== generation) return;
          if (!reveal(track, generation, r.m.id)) setFailed(true);
          else setList(notebook(track, generation));
        }}><summary className="cursor-pointer py-2 text-cyan-300">Ver corrección</summary><Solution row={r} chosen={r.m.chosen} /></details>
      </article>)}
      <Link to="/" className="block text-cyan-300 underline">Volver al panel</Link>
    </>}
  </div>;
}
