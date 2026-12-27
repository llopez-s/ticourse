import { Link } from 'react-router-dom';
import { useStore } from '../lib/store';
import {
  contentSections,
  isOptionalSection,
  modulesOf,
  sectionsOf,
} from '../data/courseProgress';
import { questsForDate, DAILY_ALL_BONUS, QUEST_POOL } from '../data/quests';
import { useStudyDate } from '../lib/useStudyDate';
import { isDone } from '../lib/placement';
import { useTrackCatalog } from './Layout';
import { Bar, Panel } from './Bits';

export function QuestsPanel({ prerender }: { prerender: boolean }) {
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

export function CampaignPanel() {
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
export function OptionalSections() {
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
