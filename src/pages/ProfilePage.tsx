import { useState } from 'react';
import { Link } from 'react-router-dom';
import { useStore } from '../lib/store';
import { useProfileIssue } from '../lib/profileStorage';
import { useSyncStore } from '../lib/syncStore';
import { levelInfo, nextRank, practicalTotal, rankFor, STAKES, CONF_LABEL } from '../lib/xp';
import { lastNDays } from '../lib/util';
import {
  contentSections,
  modulesOf,
  sectionById,
  sectionMastery,
  sectionsOf,
} from '../data/courseProgress';
import { sectionExempt } from '../lib/placement';
import { useTrackCatalog } from '../components/Layout';
import type { Conf } from '../lib/types';
import { Bar, PageTitle, Panel, StatBox } from '../components/Bits';
import SyncPanel from '../components/SyncPanel';
import ProfileExportPanel from '../components/ProfileExportPanel';
import { EvidencePanel } from '../components/EvidencePanel';
import { formatGrade } from '../components/supuestos/SupuestoCard';

function Heatmap() {
  const activity = useStore((s) => s.activity);
  const days = lastNDays(28);
  const tone = (xp: number) =>
    xp === 0
      ? 'bg-ink-800'
      : xp < 50
        ? 'bg-cyan-900'
        : xp < 150
          ? 'bg-cyan-600'
          : 'bg-cyan-400';
  return (
    <div>
      <div className="grid grid-cols-7 gap-1.5">
        {days.map((d) => (
          <div
            key={d}
            title={`${d}: ${activity[d] ?? 0} XP`}
            className={`h-6 rounded ${tone(activity[d] ?? 0)}`}
          />
        ))}
      </div>
      <div className="mt-2 text-[10px] text-slate-500">
        Últimos 28 días · intensidad = XP ganada
      </div>
    </div>
  );
}

function Calibration() {
  const cal = useStore((s) => s.calibration);
  const rows: { c: Conf; target?: number; note: string }[] = [
    { c: 'low', note: 'Si acertaste con dudas, intenta explicar por qué descartaste las demás opciones.' },
    { c: 'med', target: 70, note: 'Incluye las respuestas en las que dejaste la selección inicial.' },
    { c: 'high', target: 85, note: 'Si fallaste con mucha confianza, revisa qué pista te llevó a elegir esa respuesta.' },
  ];
  return (
    <div className="space-y-4 text-sm leading-relaxed text-slate-300">
      <p>Porcentaje de aciertos según la confianza que marcaste en todos los itinerarios.
        Con pocas respuestas, un solo fallo puede cambiar mucho el porcentaje.</p>
      {rows.map(({ c, target, note }) => {
        const { n, c: correct } = cal[c];
        const p = n === 0 ? null : Math.round((correct / n) * 100);
        return (
          <div key={c}>
            <div className="mb-1 flex flex-wrap items-baseline justify-between gap-x-2">
              <strong lang="en" className="text-slate-100">{CONF_LABEL[c]}</strong>
              <span className="tabular-nums">
                {p === null ? 'Sin respuestas' : `${correct} de ${n} · ${p} %`}
              </span>
            </div>
            <Bar
              value={p ?? 0}
              color={
                p === null ? 'bg-ink-700'
                  : target === undefined ? 'bg-cyan-400'
                    : p >= target ? 'bg-emerald-400'
                      : c === 'high' ? 'bg-rose-400' : 'bg-amber-400'
              }
            />
            <div className="mt-1 text-xs text-slate-400">
              XP base en quizzes y jefes · +{STAKES[c].win} al acertar · {STAKES[c].lose ? `−${STAKES[c].lose}` : 0} al fallar
            </div>
            <p className="mt-1 text-xs leading-relaxed text-slate-300">
              {target !== undefined && <span className="font-semibold">Meta del juego ≥{target} %. </span>}
              {note}
            </p>
          </div>
        );
      })}
      <details>
        <summary className="min-h-11 cursor-pointer py-2.5 font-semibold text-cyan-300">
          ¿Cómo interpretar estas metas?
        </summary>
        <p>Las metas orientan la práctica. La confianza cambia los XP base en los quizzes y los
          jefes. En los simulacros comunes se registra sin cambiar la nota ni los XP.</p>
        <p className="mt-2">En la ICD 203, <span lang="en">almost certain</span> expresa una
          probabilidad del 95–99 % para un suceso. La confianza en el análisis se valora aparte.
          Aquí el 85 % es una meta interna de aciertos, sin valor de certificación.</p>
      </details>
    </div>
  );
}

export default function ProfilePage() {
  const s = useStore();
  const track = useTrackCatalog();
  const resetAll = useStore((st) => st.resetAll);
  const profileIssue = useProfileIssue();
  const resetBlocked = profileIssue === 'conflict' || profileIssue === 'unreadable' || profileIssue === 'unavailable';
  const syncCode = useSyncStore((st) => st.code);
  const [confirmReset, setConfirmReset] = useState(false);
  const { level, into, need } = levelInfo(s.xp);
  const rank = rankFor(level, track.ranks);
  const next = nextRank(level, track.ranks);
  const acc =
    s.totals.questions === 0
      ? 0
      : Math.round((s.totals.correct / s.totals.questions) * 100);
  const allPlacement = useStore((st) => st.placement);
  const revokeExemption = useStore((st) => st.revokeExemption);
  const exempt = useStore((st) => st.exempt);
  // Derived OUTSIDE the selector on purpose: a selector that builds a new array
  // on every call returns a fresh reference each time, which makes zustand v5's
  // useSyncExternalStore treat the snapshot as perpetually changed.
  //
  // Both lists are scoped to the active track, like the section masteries just
  // above: the history is per track, and an untagged mix of both tracks' rows
  // would be unreadable the moment GCTI gets a placement test.
  const placement = allPlacement.filter((p) => p.track === track.id);
  const exemptSections = sectionsOf(track.id).filter((sec) =>
    sectionExempt({ exempt }, modulesOf(sec.id).map((m) => m.id)),
  );
  const hasPlacement = track.placement.length > 0;

  return (
    <div>
      <PageTitle kicker="Expediente de analista" title="📊 Perfil y estadísticas" />

      <Panel className="mb-5">
        <div className="flex flex-wrap items-center gap-4">
          <span className="text-5xl">{rank.icon}</span>
          <div className="min-w-0 flex-1">
            <div className="text-lg font-bold text-slate-50">
              {rank.name} · Nivel {level}
            </div>
            <div className="text-xs text-slate-400">
              {s.xp.toLocaleString()} XP total
              {next && ` · siguiente rango: ${next.name} (nivel ${next.lvl})`}
            </div>
            <div className="mt-2">
              <Bar value={(into / need) * 100} className="h-2.5" />
              <div className="mt-0.5 font-mono text-[10px] text-slate-500">
                {into}/{need} XP para nivel {level + 1}
              </div>
            </div>
          </div>
        </div>
      </Panel>

      <div className="mb-5 grid grid-cols-2 gap-3 sm:grid-cols-5">
        <StatBox icon="🔥" value={s.streak.current} label={`Racha (mejor ${s.streak.best})`} />
        <StatBox icon="🎯" value={`${acc}%`} label={`Precisión (${s.totals.questions} preguntas)`} />
        <StatBox icon="⚡" value={s.totals.maxCombo} label="Combo máximo" />
        <StatBox icon="🃏" value={s.totals.cards} label="Repasos de cartas" />
        <StatBox icon="🛠️" value={practicalTotal(s.practical)} label="XP práctico" />
      </div>

      {track.supuestos.length > 0 && (
        <Panel className="mb-5">
          <h2 className="mb-3 font-bold text-slate-100">🗂️ Supuestos prácticos</h2>
          <div className="overflow-x-auto" role="region" aria-label="Notas por supuesto" tabIndex={0}>
            <table className="w-full text-left text-xs">
              <thead className="text-slate-500">
                <tr>
                  <th className="py-1 font-semibold">Supuesto</th>
                  <th className="py-1 font-semibold">Simulacro</th>
                  <th className="py-1 font-semibold">Práctica</th>
                </tr>
              </thead>
              <tbody>
                {track.supuestos.map((m) => {
                  const r = s.supuestos[m.id];
                  const cell = (b?: { grade: number; at: string }) =>
                    b ? (
                      <span className="text-slate-300">
                        {formatGrade(b.grade)}{' '}
                        <span className="font-mono text-slate-500">{b.at.slice(0, 10)}</span>
                      </span>
                    ) : (
                      <span className="text-slate-400">sin hacer</span>
                    );
                  return (
                    <tr key={m.id} className="border-t border-ink-800">
                      <td className="py-1.5 pr-2">
                        <Link to={`/supuesto/${m.id}`} className="text-cyan-300 underline underline-offset-2 hover:text-cyan-200">
                          {m.title}
                        </Link>
                      </td>
                      <td className="py-1.5 pr-2">{cell(r?.exam)}</td>
                      <td className="py-1.5">{cell(r?.practice)}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </Panel>
      )}

      <EvidencePanel />

      <div className="mb-5 grid gap-4 md:grid-cols-2">
        <Panel>
          <h2 className="mb-3 font-bold text-slate-100">🔮 Calibración de confianza</h2>
          <Calibration />
        </Panel>
        <Panel>
          <h2 className="mb-3 font-bold text-slate-100">📆 Actividad</h2>
          <Heatmap />
          <div className="mt-4 space-y-2">
            {contentSections(track.id)
              .filter((sec) => modulesOf(sec.id).length > 0)
              .map((sec) => {
              const m = sectionMastery(sec.id, s);
              return (
                <div key={sec.id}>
                  <div className="mb-0.5 flex justify-between text-xs">
                    <span className="text-slate-300">
                      {sec.icon} S{sec.num} {sec.short}
                    </span>
                    <span className="font-mono text-slate-400">{m}%</span>
                  </div>
                  <Bar
                    value={m}
                    color={m >= 80 ? 'bg-emerald-400' : 'bg-cyan-400'}
                  />
                </div>
              );
            })}
          </div>
        </Panel>
      </div>

      {/* Hidden entirely for a track with no placement test, like the Dashboard
          banner: without blocks there is nothing to invite the learner to and
          no attempt or exemption could exist. */}
      {hasPlacement && (
        <Panel className="mb-5">
          <h2 className="mb-3 font-bold text-slate-100">🎯 Prueba de nivel</h2>
          {placement.length === 0 ? (
            <p className="text-xs text-slate-400">
              Todavía no has hecho ningún bloque.{' '}
              <Link to="/placement" className="text-cyan-300 underline underline-offset-2 hover:text-cyan-200">
                Hacerla ahora →
              </Link>
            </p>
          ) : (
            <div className="space-y-2">
              {placement.map((p, i) => (
                <div key={i} className="flex items-center gap-3 text-xs">
                  <span className="font-mono text-slate-500">{p.date.slice(0, 10)}</span>
                  <span className="flex-1 text-slate-300">
                    {sectionById(p.sectionId)?.title ?? p.sectionId}
                  </span>
                  <span className={p.passed ? 'text-emerald-300' : 'text-amber-300'}>
                    {p.pct}%
                  </span>
                </div>
              ))}
            </div>
          )}
          {exemptSections.length > 0 && (
            <div className="mt-4 border-t border-ink-700 pt-3">
              <div className="mb-2 text-xs font-semibold uppercase tracking-wider text-slate-500">
                Convalidaciones activas
              </div>
              {exemptSections.map((sec) => (
                <div key={sec.id} className="flex items-center gap-3 py-1 text-xs">
                  <span className="flex-1 text-cyan-200">⏩ {sec.title}</span>
                  <button
                    onClick={() => revokeExemption(sec.id)}
                    className="rounded border border-ink-600 px-2 py-1 font-semibold text-slate-300 hover:bg-ink-800"
                  >
                    Anular
                  </button>
                </div>
              ))}
            </div>
          )}
        </Panel>
      )}

      <SyncPanel />
      <ProfileExportPanel />

      <Panel className="border-rose-900/50">
        <h2 className="mb-2 font-bold text-rose-300">⚠️ Zona de peligro</h2>
        <p className="mb-3 text-xs text-slate-400">
          Se borrarán de este navegador el progreso del perfil en las tres pistas
          (XP, racha, tarjetas, logros y exámenes) y los cuadernos de los laboratorios.
          Conservarás el cuaderno del recorrido Security+ y los cuadernos de los
          supuestos prácticos.
        </p>
        {syncCode && (
          <div className="mb-3 text-xs text-slate-400">
            Se desconectará este navegador. Podrás recuperar el progreso de la
            copia sincronizada si vuelves a conectar con el mismo código.
            {confirmReset && (
              <details className="mt-2">
                <summary className="cursor-pointer text-cyan-300">Ver mi código para guardarlo</summary>
                <code className="break-all text-slate-200">{syncCode}</code>
              </details>
            )}
          </div>
        )}
        {resetBlocked && (
          <p role="status" className="mb-3 text-sm text-amber-200">Para proteger la copia guardada, descarga el progreso de esta sesión y recarga antes de reiniciar.</p>
        )}
        {!confirmReset ? (
          <button
            disabled={resetBlocked}
            onClick={() => setConfirmReset(true)}
            className="rounded-lg border border-rose-500/50 px-4 py-2 text-sm font-semibold text-rose-300 hover:bg-rose-950/40"
          >
            Resetear progreso…
          </button>
        ) : (
          <div className="flex gap-2">
            <button
              disabled={resetBlocked}
              onClick={() => {
                resetAll();
                setConfirmReset(false);
              }}
              className="rounded-lg bg-rose-500 px-4 py-2 text-sm font-bold text-ink-950 hover:bg-rose-400"
            >
              Sí, borrar el progreso local
            </button>
            <button
              onClick={() => setConfirmReset(false)}
              className="rounded-lg border border-ink-600 px-4 py-2 text-sm font-semibold text-slate-300 hover:bg-ink-800"
            >
              Cancelar
            </button>
          </div>
        )}
      </Panel>
    </div>
  );
}
