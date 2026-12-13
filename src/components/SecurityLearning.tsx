import { lazy, Suspense, useState, type ReactNode } from 'react';
import { Link } from 'react-router-dom';
import { gradeItem, type AssessmentItem, type ItemAnswer, type LearningLanguage } from '../lib/securityLearning';
import { useSecurityLearning } from '../lib/useSecurityLearning';
import { remediationVideoFor, type LessonPracticeItem, type LessonVideoLink, type LessonVideoStudy } from '../data/lessonStudy';
import { Panel } from './Bits';
import { shuffle } from '../lib/util';
import { learningButton } from './SecurityEvidencePanel';
export { learningButton, SecurityEvidencePanel } from './SecurityEvidencePanel';

type PracticeItem = AssessmentItem & { remediationVideo?: LessonVideoLink | null };

const CourseRemediationVideo = lazy(async () => {
    const { VIDEO_INVENTORY } = await import('../data/security/video-inventory');
    return {
        default: function CourseRemediationVideo({ item }: { item: AssessmentItem }) {
            return <RemediationVideo video={remediationVideoFor(item.remediation, VIDEO_INVENTORY)} />;
        },
    };
});

function RemediationVideo({ video }: { video: LessonVideoLink | null }) {
    return video ? <Link className="text-cyan-300 underline" to={video.href}>Volver al vídeo: {video.title}</Link> : null;
}

export function LearningItemInput({ item, answer, onChange, language = 'es', disabled = false, shuffleSeed }: {
    item: AssessmentItem;
    answer?: ItemAnswer;
    onChange: (v: ItemAnswer) => void;
    language?: LearningLanguage;
    disabled?: boolean;
    /** Assessment attempts pass their id, so each attempt shows the choices in a new order. */
    shuffleSeed?: string;
}) {
    if (item.kind === 'pbq') {
        const values = answer && !Array.isArray(answer) ? answer : {};
        return <fieldset lang={language} disabled={disabled} className="min-w-0 space-y-4"><legend tabIndex={-1} className="max-w-full mb-3 text-base font-semibold text-slate-100">{item.prompt[language]}</legend>
      <pre tabIndex={0} className="max-w-full whitespace-pre-wrap [overflow-wrap:anywhere] overflow-x-auto rounded-lg border border-ink-600 bg-ink-950 p-4 text-xs leading-6 text-cyan-100">{item.artifacts}</pre>
      {item.criteria.map(c => <label key={c.id} className="block text-sm text-slate-200">{c.label[language]}
        <select aria-label={c.label[language]} className="mt-2 block w-full min-w-0 rounded-lg border border-ink-600 bg-ink-950 p-3 text-slate-100" value={values[c.id] ?? ''} onChange={e => onChange({ ...values, [c.id]: e.target.value })}>
          <option value="">{language === 'es' ? 'Selecciona una configuración' : 'Select a configuration'}</option>
          {shuffle(c.options, `${item.id}-${c.id}`).map(o => <option key={o.id} value={o.id}>{o.text[language]}</option>)}
        </select></label>)}
    </fieldset>;
    }
    const values = Array.isArray(answer) ? answer : [];
    return <fieldset lang={language} disabled={disabled} className="min-w-0"><legend tabIndex={-1} className="max-w-full mb-3 text-base font-semibold leading-relaxed text-slate-100">{item.prompt[language]}</legend>
    <p className="mb-3 text-xs text-slate-400">{item.kind === 'multiple' ? (language === 'es' ? 'Selecciona todas las respuestas solicitadas.' : 'Select all requested answers.') : (language === 'es' ? 'Una respuesta correcta.' : 'Select one answer.')}</p>
    <div className="space-y-2">{(shuffleSeed ? shuffle(item.choices, `${item.id}-${shuffleSeed}`) : item.choices).map(c => <label key={c.id} className={`flex cursor-pointer items-start gap-3 rounded-lg border p-3 text-sm ${values.includes(c.id) ? 'border-cyan-400 bg-cyan-950/40 text-cyan-50' : 'border-ink-600 text-slate-300'}`}>
      <input className="mt-1 accent-cyan-400" type={item.kind === 'multiple' ? 'checkbox' : 'radio'} name={item.id} value={c.id} checked={values.includes(c.id)} onChange={() => onChange(item.kind === 'single' ? [c.id] : values.includes(c.id) ? values.filter(x => x !== c.id) : [...values, c.id])}/><span>{c.text[language]}</span>
    </label>)}</div>
  </fieldset>;
}
export function LearningFeedback({ item, answer }: {
    item: PracticeItem;
    answer?: ItemAnswer;
}) {
    const grade = gradeItem(item, answer);
    return <div className="mt-4 rounded-lg border border-ink-600 bg-ink-950 p-4 text-sm" role="region" lang="es" aria-label="Corrección explicada">
    <p className={`mb-3 font-bold ${grade.score >= 80 && !grade.critical ? 'text-emerald-300' : 'text-amber-200'}`}>{Math.round(grade.score)}%{grade.critical ? ' · criterio crítico pendiente' : ''}</p>
    {item.kind === 'pbq' ? item.criteria.map((c, i) => <p key={c.id} className="mb-2 text-slate-300">{grade.criteria[i].ok ? '✓' : '○'} {c.label.es}: {c.explain.es}</p>) : item.choices.map(c => <p key={c.id} className="mb-2 text-slate-300"><strong className={item.correct.includes(c.id) ? 'text-emerald-300' : 'text-slate-200'}>{item.correct.includes(c.id) ? '✓' : '○'} {c.text.es}:</strong> {c.why.es}</p>)}
    <RemediationLink item={item}/>
  </div>;
}
export function RemediationLink({ item }: {
    item: PracticeItem;
}) {
    const r = item.remediation;
    const destination = r.lessonId.startsWith('f') ? `/security/foundation/${r.lessonId}` : `/learn/${r.lessonId}`;
    return <div className="mt-3 flex flex-wrap gap-3 text-xs"><Link className="text-cyan-300 underline" to={destination}>Repasar {r.lessonId} · objetivo {item.objective}</Link>
    {item.remediationVideo === undefined
        ? <Suspense fallback={null}><CourseRemediationVideo item={item} /></Suspense>
        : <RemediationVideo video={item.remediationVideo} />}
    <Link className="text-cyan-300 underline" to="/cards">Repaso espaciado</Link></div>;
}
export function LearningPractice({ item }: {
    item: PracticeItem;
}) {
    const answer = useSecurityLearning(s => s.snapshot.drafts[item.id]);
    const previous = useSecurityLearning(s => s.snapshot.practice[item.id]);
    const update = useSecurityLearning(s => s.update);
    const error = useSecurityLearning(s => s.error);
    const [checked, setChecked] = useState(!!previous);
    const [language, setLanguage] = useState<LearningLanguage>('es');
    const change = (value: ItemAnswer) => { setChecked(false); update(s => ({ ...s, drafts: { ...s.drafts, [item.id]: value } })); };
    const submit = () => { const grade = gradeItem(item, answer); update(s => ({ ...s, seen: [...new Set([...s.seen, item.id])], practice: { ...s.practice, [item.id]: { first: s.practice[item.id]?.first ?? grade.score, latest: grade.score, helped: !!s.practice[item.id] || !!s.practice[item.id]?.helped } } })); setChecked(true); };
    return <Panel className="my-4"><div className="mb-4 flex items-center justify-between gap-3"><span className="font-mono text-xs text-cyan-400">PRÁCTICA · {item.objective}</span><label className="text-xs text-slate-300">Idioma <select value={language} onChange={e => setLanguage(e.target.value as LearningLanguage)} className="rounded border border-ink-600 bg-ink-950 p-1"><option value="es">Español</option>{item.prompt.en !== item.prompt.es ? <option value="en">English</option> : null}</select></label></div>
    <LearningItemInput item={item} answer={answer} onChange={change} language={language}/>
    <button className={`${learningButton} mt-4`} onClick={submit}>Comprobar mi decisión</button>
    {previous ? <p className="mt-2 text-xs text-slate-400">Primer resultado: {Math.round(previous.first)}% · Último: {Math.round(previous.latest)}%{previous.helped ? ' · corregido con feedback' : ''}</p> : null}
    {error ? <p role="alert" className="mt-3 text-sm text-amber-200">{error}</p> : null}
    {checked ? <LearningFeedback item={item} answer={answer}/> : null}
  </Panel>;
}
export function SecurityVideoStudy({ study, children }: {
    study?: LessonVideoStudy;
    children: ReactNode;
}) {
    if (!study) return <>{children}</>;
    const { id, title, lessonId, chapters, guidingQuestion, objectives, prerequisites, activities, practiceHref } = study;
    return <section className="my-6 scroll-mt-24 rounded-xl border border-cyan-500/30 bg-ink-900/50 p-4" aria-label={`Aprender con ${title}`}>
    <div className="font-mono text-xs uppercase tracking-widest text-cyan-400">Mira · decide · aplica</div>
    <p className="mt-3 text-sm leading-relaxed text-slate-200">{guidingQuestion}</p>
    <p className="mt-2 text-xs text-slate-400">Objetivos: {objectives.length ? objectives.join(', ') : 'Preparación final · estrategia del curso'}. Antes de empezar: {prerequisites.map((id, i) => <span key={id}>{i ? ', ' : ''}<Link className="text-cyan-300 underline" to={`/security/foundation/${id}`}>{id}</Link></span>)}.</p>
    {children}
    <nav aria-label={`Capítulos de ${title}`} className="my-4 flex flex-wrap gap-2">{chapters.map(c => <Link key={c.start} className="rounded border border-ink-600 px-3 py-2 text-xs text-cyan-200 hover:bg-ink-800" to={`/learn/${lessonId}?video=${id}&start=${c.start}`}>{Math.floor(c.start / 60)}:{String(c.start % 60).padStart(2, '0')} · {c.title}</Link>)}</nav>
    <p className="text-xs text-slate-400">Puedes usar el vídeo o su transcripción. Comprueba después lo aprendido en un contexto distinto.</p>
    {activities.map(q => <LearningPractice key={q.id} item={q}/>)}
    <Link className={learningButton} to={practiceHref}>Aplicar en una práctica autónoma</Link>
  </section>;
}
export function SecurityLessonApplication({ items }: {
    items?: LessonPracticeItem[];
}) {
    if (!items) return null;
    return <section className="my-7" aria-label="Aplicar sin ayuda"><h2 className="text-lg font-bold text-slate-100">Aplica lo aprendido a otra situación</h2><p className="mt-2 text-sm text-slate-400">Resuelve antes de consultar la corrección. Estas actividades son entrenamiento y no forman parte de los simulacros.</p>{items.map(item => <LearningPractice key={item.id} item={item} />)}</section>;
}
