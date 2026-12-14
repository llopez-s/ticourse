import { lastQuestion, rememberQuestion } from '../lib/assessmentPosition';
import { pinnedHeaderHeight } from '../lib/header';
import { useEffect, useLayoutEffect, useRef, useState } from 'react';
import { Link, useParams, useSearchParams } from 'react-router-dom';
import { EXAM_FORMS } from '../data/security/exams';
import { FOUNDATION_EXIT } from '../data/security/foundations';
import { finishLearningAttempt, startLearningAttempt, type ItemAnswer } from '../lib/securityLearning';
import { useSecurityLearning } from '../lib/useSecurityLearning';
import { useStore } from '../lib/store';
import { LearningFeedback, LearningItemInput, learningButton } from '../components/SecurityLearning';
import { PageTitle, Panel } from '../components/Bits';
export default function SecurityAssessmentPage() {
    const { id } = useParams();
    const [params, setParams] = useSearchParams();
    const reviewId = params.get('attempt');
    const form = [...EXAM_FORMS, FOUNDATION_EXIT].find(f => f.id === id);
    const snapshot = useSecurityLearning(s => s.snapshot);
    const update = useSecurityLearning(s => s.update);
    const canRetry = useSecurityLearning(s => s.canRetry);
    const storageError = useSecurityLearning(s => s.error);
    const setTrack = useStore(s => s.setTrack);
    const [now, setNow] = useState(Date.now);
    const [confirmFinish, setConfirmFinish] = useState(false);
    const attempts = snapshot.attempts.filter(a => a.formId === id);
    const running = attempts.find(a => a.finishedAt === undefined);
    const attempt = reviewId !== null ? attempts.find(a => a.id === reviewId && a.finishedAt !== undefined)
        : running ?? attempts.reduce<(typeof attempts)[number] | undefined>(
            (latest, a) => !latest || a.startedAt >= latest.startedAt ? a : latest, undefined);
    const initialPosition = () => {
        const index = lastQuestion(form, attempt);
        return { id: attempt?.id, index, resumed: index > 0, failed: false };
    };
    const [position, setPosition] = useState(initialPosition);
    // The router can reuse this page for another form or a historical review.
    if (position.id !== attempt?.id) {
        setPosition(initialPosition());
        setConfirmFinish(false);
    }
    const { index } = position;
    const active = attempt && attempt.finishedAt === undefined;
    useEffect(() => setTrack('secplus'), [setTrack]);
    useEffect(() => { if (!active)
        return; const tick = () => setNow(Date.now()); const timer = setInterval(tick, 1000); document.addEventListener('visibilitychange', tick); return () => { clearInterval(timer); document.removeEventListener('visibilitychange', tick); }; }, [active]);
    useEffect(() => { if (!attempt || !active || !form || now < attempt.deadline || attempt.revision !== form.revision)
        return; update(s => ({ ...s, attempts: s.attempts.map(a => a.id === attempt.id ? finishLearningAttempt(a, form, now) : a) })); }, [attempt, active, form, now, update]);
    const toolbar = useRef<HTMLDivElement>(null);
    const itemHeader = useRef<HTMLDivElement>(null);
    const question = useRef<HTMLDivElement>(null);
    // The mobile header and the exam clock can both wrap. Reserve their
    // actual heights for native keyboard scrolling as well as item changes.
    useLayoutEffect(() => {
        if (!attempt) return;
        const header = document.querySelector('header');
        const bar = toolbar.current;
        const root = document.documentElement;
        const previous = root.style.scrollPaddingTop;
        const measure = () => {
            const top = pinnedHeaderHeight(header);
            if (bar) {
                bar.style.top = top + 'px';
                bar.style.position = top + bar.offsetHeight < window.innerHeight / 2 ? 'sticky' : 'static';
            }
            const clock = bar?.style.position === 'sticky' ? bar.offsetHeight : 0;
            root.style.scrollPaddingTop = (top + clock + 12) + 'px';
        };
        measure();
        const observer = new ResizeObserver(measure);
        if (header) observer.observe(header);
        if (bar) observer.observe(bar);
        window.addEventListener('resize', measure);
        return () => {
            root.style.scrollPaddingTop = previous;
            observer.disconnect();
            window.removeEventListener('resize', measure);
        };
    }, [attempt?.id, active]);
    useEffect(() => {
        const legend = question.current?.querySelector('legend');
        legend?.focus({ preventScroll: true });
        itemHeader.current?.scrollIntoView({ block: 'start' });
    }, [attempt?.id, index]);
    if (!form)
        return <Panel>Evaluación no encontrada. <Link to="/security/study?view=exam">Ver formas disponibles</Link></Panel>;
    if (reviewId !== null && !attempt)
        return <Panel>Intento no encontrado. <Link to={`/security/assessment/${form.id}`}>Volver a la evaluación</Link></Panel>;
    const start = () => { const time = Date.now(); update(s => startLearningAttempt(s, form, time, crypto.randomUUID())); if (reviewId !== null) setParams({}, { replace: true }); setNow(time); setConfirmFinish(false); };
    const intro = <><p className="text-sm leading-7 text-slate-300">{form.id === 'foundation-exit' ? '24 situaciones de fundamentos en español. Objetivo: 80%.' : '90 elementos en inglés: 74 de respuesta única, 12 de selección múltiple y cuatro PBQs. Objetivo interno: 85% global, 80% por dominio y práctico, sin fallos críticos.'} La corrección aparece al entregar. El reloj continúa aunque cierres la página. Las respuestas y la última pregunta visitada se guardan en este dispositivo si hay espacio disponible.</p><p className="mt-3 text-xs leading-relaxed text-slate-400">Puedes marcar y revisar antes de entregar. Consultar materiales o declarar ayuda impide que un simulacro cuente como evidencia nueva. Son casos originales incluidos en una web estática; no es una evaluación confidencial ni supervisada.</p></>;
    if (!attempt)
        return <div><PageTitle kicker="Evaluación independiente" title={form.title} sub={`${form.items.length} elementos · ${form.minutes} minutos`}/><Panel>{intro}{storageError && <p role="alert" className="mt-3 text-amber-200">{storageError}</p>}<button className={`${learningButton} mt-5`} onClick={start}>Comenzar evaluación</button></Panel></div>;
    const selected = Math.min(index, form.items.length - 1);
    const item = form.items[selected];
    const answer = attempt.answers[item.id];
    const answered = new Set(form.items.filter(q => Object.values(attempt.answers[q.id] ?? {}).some(Boolean)).map(q => q.id));
    const remaining = Math.max(0, Math.ceil((attempt.deadline - now) / 1000));
    const finished = attempt.finishedAt !== undefined;
    const locked = finished || Date.now() >= attempt.deadline;
    const navigateTo = (next: number) => {
        const failed = !locked && !rememberQuestion(form, attempt, next);
        setPosition({ id: attempt.id, index: next, resumed: false, failed });
        setConfirmFinish(false);
    };
    const change = (value: ItemAnswer) => update(s => ({ ...s, attempts: s.attempts.map(a => a.id === attempt.id && !a.finishedAt && Date.now() < a.deadline ? { ...a, answers: { ...a.answers, [item.id]: value } } : a) }));
    const help = () => update(s => ({ ...s, attempts: s.attempts.map(a => a.id === attempt.id ? { ...a, helps: [...new Set([...a.helps, 'declared-help'])] } : a) }));
    const flag = () => update(s => ({ ...s, attempts: s.attempts.map(a => a.id === attempt.id ? { ...a, flagged: a.flagged.includes(item.id) ? a.flagged.filter(x => x !== item.id) : [...a.flagged, item.id] } : a) }));
    const finish = () => update(s => ({ ...s, attempts: s.attempts.map(a => a.id === attempt.id ? finishLearningAttempt(a, form, Date.now()) : a) }));
    return <div><Link className="text-cyan-300 underline" to="/security/study?view=exam">← Evaluaciones y evidencias</Link><PageTitle kicker={finished ? 'Revisión explicada en español' : 'Evaluación en curso'} title={form.title} sub={finished ? `${attempt.overall === undefined ? 'Sin nota' : `${Math.round(attempt.overall)}%`} · ${attempt.exposedBefore ? 'repetición' : 'primera exposición'}${attempt.helps.length ? ' · con ayudas' : ''}${attempt.imported ? ' · importado como práctica' : ''}` : `${form.items.length} elementos · ${Math.floor(remaining / 60)}:${String(remaining % 60).padStart(2, '0')} restantes`}/>

    {attempt.revision !== form.revision ? <Panel>El contenido de este intento pertenece a otra revisión. Su historial se conserva; comienza un intento de la versión actual para practicar.<button className={`${learningButton} ml-3`} onClick={start}>Nueva versión</button></Panel> : <>
    {finished ? <Panel className="mb-5"><div className="flex flex-wrap gap-4 text-sm text-slate-300">{Object.entries(attempt.domains ?? {}).map(([d, v]) => <p key={d}>Dominio {d}: <strong className="text-slate-100">{Math.round(v)}%</strong></p>)}{attempt.practical !== undefined ? <p>Práctico: <strong>{Math.round(attempt.practical)}%</strong></p> : null}</div><p className="mt-3 text-xs text-slate-400">Estos porcentajes describen este intento; no equivalen a puntos del examen oficial. Cada PBQ aporta un elemento normalizado y ofrece crédito parcial por criterios.</p><button className={`${learningButton} mt-4`} onClick={start}>{running ? 'Volver al intento en curso' : 'Repetir para practicar'}</button></Panel> : <div ref={toolbar} className="z-10 mb-5 flex flex-wrap items-center gap-3 rounded-xl border border-cyan-500/40 bg-ink-950 p-3"><span className="font-mono text-lg text-cyan-200" aria-label="Tiempo restante">{Math.floor(remaining / 60)}:{String(remaining % 60).padStart(2, '0')}</span><span className="text-xs text-slate-400">{answered.size}/{form.items.length} con respuesta</span><button className={`${learningButton} ml-auto`} onClick={help}>{attempt.helps.length ? 'Ayuda registrada' : 'He consultado ayuda'}</button></div>}
    <details className="mb-5" open={finished}><summary className="cursor-pointer text-sm font-semibold text-cyan-200">{finished ? 'Revisar resultados por elemento' : 'Navegar y revisar preguntas marcadas'}</summary><nav aria-label="Elementos de la evaluación" className="mt-3 flex flex-wrap gap-2">{form.items.map((q, i) => <button key={q.id} className={`min-w-10 rounded-lg border px-2 py-2 text-xs ${i === selected ? 'border-cyan-300 bg-cyan-950 text-cyan-100' : attempt.flagged.includes(q.id) ? 'border-amber-400 text-amber-100' : 'border-ink-600 text-slate-300'}`} aria-label={`Elemento ${i + 1}${attempt.flagged.includes(q.id) ? ' marcado' : ''}${answered.has(q.id) ? ' respondido' : ''}`} aria-current={i === selected ? 'step' : undefined} onClick={() => navigateTo(i)}>{i + 1}{attempt.flagged.includes(q.id) ? ' ★' : answered.has(q.id) ? ' ·' : ''}</button>)}</nav></details>
    <Panel><div ref={itemHeader}>
        {!locked && position.resumed && <p role="status" className="mb-3 text-sm text-cyan-200">Has vuelto a la pregunta {selected + 1}. El reloj ha seguido en marcha.</p>}
        {!locked && position.failed && !storageError && <p role="status" className="mb-3 text-sm text-amber-200">No se pudo guardar la posición. Anota el número de pregunta antes de salir.</p>}
        {storageError && <div className="mb-4">
            <p className="mb-2 text-sm text-amber-200" role="alert">{storageError}</p>
            {canRetry && <button className={learningButton} onClick={() => {
                update(s => s);
                if (!useSecurityLearning.getState().error) question.current?.querySelector('legend')?.focus();
            }}>Reintentar guardado</button>}
            <Link className="block py-3 text-sm text-cyan-300 underline" to="/security/study?view=workbook">Mi cuaderno de Security+</Link>
        </div>}
        <div className="mb-4 flex items-center justify-between gap-4"><span className="font-mono text-xs text-cyan-400">{selected + 1}/{form.items.length} · {item.kind === 'pbq' ? 'PBQ' : item.kind === 'multiple' ? 'MULTIPLE SELECT' : 'SINGLE SELECT'}</span>{!finished ? <button className="min-h-10 text-sm text-amber-200 underline" onClick={flag}>{attempt.flagged.includes(item.id) ? 'Quitar marca' : 'Marcar para revisar'}</button> : null}</div></div><div ref={question} className="min-w-0 [overflow-wrap:anywhere]"><LearningItemInput key={`${attempt.id}-${item.id}`} item={item} answer={answer} onChange={change} disabled={locked} shuffleSeed={attempt.id} language={form.id === 'foundation-exit' ? 'es' : 'en'}/></div>{finished ? <LearningFeedback item={item} answer={answer}/> : null}</Panel>
    <div className="my-5 flex flex-wrap gap-3"><button className={learningButton} disabled={selected === 0} onClick={() => navigateTo(selected - 1)}>Anterior</button><button className={learningButton} disabled={selected === form.items.length - 1} onClick={() => navigateTo(selected + 1)}>Siguiente</button>{!finished ? <button className={`${learningButton} ml-auto`} onClick={() => setConfirmFinish(true)}>Preparar entrega</button> : null}</div>
    {confirmFinish && !finished ? <Panel className="border-amber-500/40"><p className="text-sm text-slate-300">Al entregar se revelará la corrección. Los elementos sin respuesta puntúan cero. Si has usado ayuda externa, regístrala antes de entregar.</p><div className="mt-4 flex flex-wrap gap-3"><button className={learningButton} onClick={help}>Registrar ayuda externa</button><button className={learningButton} onClick={finish}>Entregar y ver corrección</button><button className={learningButton} onClick={() => setConfirmFinish(false)}>Seguir revisando</button></div></Panel> : null}
    </>}
  </div>;
}
