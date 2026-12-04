import { Link } from 'react-router-dom';
import { preparationEvidence } from '../lib/securityLearning';
import { useSecurityLearning } from '../lib/useSecurityLearning';
import { Panel } from './Bits';

export const learningButton = 'rounded-lg border border-cyan-500/40 bg-cyan-950/30 px-4 py-2 text-sm font-semibold text-cyan-100 hover:bg-cyan-900/40 focus-visible:outline-2 focus-visible:outline-cyan-300 disabled:opacity-40';

export function SecurityEvidencePanel() {
    const snapshot = useSecurityLearning(s => s.snapshot);
    const evidence = preparationEvidence(snapshot);
    return <Panel className="my-5 border-cyan-500/30"><div className="font-mono text-xs uppercase tracking-widest text-cyan-400">Evidencias de preparación · Security+</div>
    <h2 className="mt-2 text-lg font-bold text-slate-100">{evidence.ready ? 'Criterios internos alcanzados' : 'Construye una preparación comprobable'}</h2>
    <p className="mt-2 text-sm leading-relaxed text-slate-300">Fundamentos: {evidence.fundamentals ? 'superados' : 'pendientes'} · Formas recientes sin ayudas: {evidence.qualifying.length}. Se requieren dos formas distintas, separadas siete días, en los últimos 30 días.</p>
    <p className="mt-2 text-xs text-slate-400">85% global, 80% por dominio y práctico; sin fallos críticos. Umbrales provisionales del curso, sin equivalencia con la puntuación oficial. Evidencias guardadas en este dispositivo.</p>
    {evidence.exhausted && !evidence.ready ? <p className="mt-2 text-sm text-amber-200">Ya has abierto las tres formas. Repetir sirve para practicar; necesitarás casos nuevos o validación externa para obtener evidencia nueva.</p> : null}
    <div className="mt-4 flex flex-wrap gap-3"><Link className={learningButton} to="/security/study">Recorrido de 24 semanas</Link><Link className={learningButton} to="/security/study?view=exam">Simulacros independientes</Link></div>
  </Panel>;
}
