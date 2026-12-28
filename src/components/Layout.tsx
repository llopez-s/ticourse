import { canLeaveExam, listenForExamExit } from '../lib/examExit';
import { pinnedHeaderHeight } from '../lib/header';
import { lazy, Suspense, useEffect, useLayoutEffect, useRef, type MouseEvent, type ReactNode } from 'react';
import { Link, NavLink, useNavigate } from 'react-router-dom';
import { useProfileIssue } from '../lib/profileStorage';
import { useStore } from '../lib/store';
import { APP_NAME, APP_TAGLINE } from '../lib/brand';
import { levelInfo, nextRank, rankFor } from '../lib/xp';
import { countQueueForBadge, NEW_PER_DAY } from '../lib/srs';
import { useStudyDate } from '../lib/useStudyDate';
import { isDone } from '../lib/placement';
import { isOptionalSection, modulesOf, sectionsOf, trackOf } from '../data/courseProgress';
import { COURSE_CATALOG } from '../data/courseCatalog';
import { TRACK_IDS, trackByKey } from '../data/trackIds';
import { Bar } from './Bits';
import { BrandMark, Wordmark } from './Brand';

const ActicProgress = lazy(() => import('../pages/actic/Credits').then((m) => ({ default: m.ActicProgress })));

function ProfileNotice() {
  const issue = useProfileIssue();
  const ca = useStore(s => s.track === 'actic');
  if (!issue) return null;
  return (
    <p role="alert" className="mb-4 rounded-xl border border-amber-500 p-3 text-sm text-amber-100">
      {ca ? <>
        {issue === 'conflict' ? 'Una altra pestanya ha desat un progrés diferent. Per protegir-lo, aquesta sessió només es conserva en memòria.'
          : issue === 'unreadable' ? 'No s’ha reconegut el perfil. S’ha conservat la còpia original.'
          : issue === 'unavailable' ? 'No es pot llegir el progrés local.' : 'No s’han pogut desar els canvis en aquest navegador.'}
        {' '}Si recarregues, pots perdre el progrés de la sessió. <Link className="underline" to="/profile">Descarrega una còpia del progrés des del perfil</Link>.
      </> : <>
      {issue === 'conflict'
        ? 'Otra pestaña ha guardado un progreso diferente. Para protegerlo, los cambios de esta sesión se mantienen solo en memoria.'
        : issue === 'unreadable'
        ? 'No se reconoce el perfil guardado. Se conserva sin cambios. Comprueba si hay una versión más reciente de la aplicación.'
        : issue === 'unavailable'
          ? 'No se puede leer el progreso local. Comprueba los permisos de almacenamiento del navegador.'
          : 'No se ha podido guardar el progreso local. Comprueba el espacio disponible y los permisos del navegador.'}
      {' '}Puedes seguir practicando. Al recargar podrías perder los cambios de esta sesión.
      {' '}<Link to="/profile" className="font-semibold underline">Descarga el progreso de esta sesión desde tu perfil</Link>.
      </>}
    </p>
  );
}

/** The active study track for the dashboard and navigation. */
export function useTrackCatalog() {
  const id = useStore((s) => s.track);
  return COURSE_CATALOG[id];
}

/**
 * Deep-link support: content pages call this so that opening a lesson/quiz/
 * boss/lab from another track switches the active track automatically.
 */
export function useSyncTrack(sectionId: string | undefined) {
  const setTrack = useStore((s) => s.setTrack);
  useEffect(() => {
    if (!sectionId) return;
    const t = trackOf(sectionId);
    // Sync when entering a section. A manual track switch is already navigating away.
    if (t !== useStore.getState().track) setTrack(t);
  }, [sectionId, setTrack]);
}

export function useCardCounts() {
  const srs = useStore((s) => s.srs);
  const day = useStore((s) => s.day);
  const track = useTrackCatalog();
  const today = useStudyDate();
  const newUsed = day.date === today ? day.newCards : 0;
  return countQueueForBadge(
    srs,
    track.flashcardIds,
    today,
    NEW_PER_DAY - newUsed,
  );
}

const navLink = ({ isActive }: { isActive: boolean }) =>
  `flex items-center gap-2.5 rounded-lg px-3 py-2 text-sm transition-colors ${
    isActive
      ? 'bg-ink-700 font-semibold text-cyan-300'
      : 'text-slate-300 hover:bg-ink-800 hover:text-slate-100'
  }`;

function GroupLabel({ children }: { children: ReactNode }) {
  return (
    <div className="mb-1 mt-5 px-3 font-mono text-[10px] uppercase tracking-[0.25em] text-slate-400">
      {children}
    </div>
  );
}

function checkStudyLink(event: MouseEvent<HTMLDivElement>) {
  if (event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  const link = event.target instanceof Element ? event.target.closest('a') : null;
  if (!link || (link.target && link.target !== '_self') || !link.hash.startsWith('#/')) return;
  if (link.hash.split('?')[0] !== '#/exam' && !canLeaveExam()) event.preventDefault();
}

function TrackSwitcher({ compact = false }: { compact?: boolean }) {
  const track = useStore((s) => s.track);
  const setTrack = useStore((s) => s.setTrack);
  const navigate = useNavigate();
  const selectTrack = (id: typeof track) => {
    if (track === id) return true;
    if (!canLeaveExam()) return false;
    setTrack(id);
    navigate('/');
    return true;
  };
  return (
    <div
      role="tablist"
      aria-label={track === 'actic' ? 'Itinerari d’estudi' : 'Track de estudio'}
      className={`mx-3 mb-2 grid shrink-0 grid-cols-2 rounded-lg border border-ink-600 bg-ink-850 p-0.5 ${
        compact ? '@min-[28rem]/shell:grid-cols-4 @min-[48rem]/shell:hidden' : ''
      }`}
    >
      {TRACK_IDS.map((id) => (
        <button
          key={id}
          role="tab"
          data-track={id}
          aria-selected={track === id}
          aria-controls="track-panel"
          tabIndex={track === id ? 0 : -1}
          onClick={(event) => {
            if (!selectTrack(id)) {
              event.currentTarget.parentElement?.querySelector<HTMLButtonElement>('[aria-selected="true"]')?.focus();
            }
          }}
          onKeyDown={(event) => {
            const next = trackByKey(id, event.key);
            if (!next) return;
            event.preventDefault();
            if (!selectTrack(next)) return;
            event.currentTarget.parentElement?.querySelector<HTMLButtonElement>('[data-track="' + next + '"]')?.focus();
          }}
          className={`min-h-8 min-w-0 whitespace-nowrap rounded-md px-1 py-1 text-xs font-semibold transition-colors ${
            track === id
              ? 'bg-cyan-500 text-ink-950'
              : 'text-slate-400 hover:text-slate-200'
          }`}
        >
          {COURSE_CATALOG[id].icon} {COURSE_CATALOG[id].name}
        </button>
      ))}
    </div>
  );
}

/**
 * Section links of the active track. The regular list leaves out the optional
 * sections; `optional` renders only those, under their own «Opcional» header
 * (nothing at all when the track has none).
 */
function SectionLinks({ optional = false, covered }: { optional?: boolean; covered?: ReadonlySet<string> }) {
  const lessons = useStore((s) => s.lessons);
  const exempt = useStore((s) => s.exempt);
  const bosses = useStore((s) => s.bosses);
  const track = useTrackCatalog();
  const secs = sectionsOf(track.id).filter(
    (sec) => isOptionalSection(sec.id) === optional,
  );
  if (optional && secs.length === 0) return null;
  return (
    <>
      {optional && <GroupLabel>Opcional</GroupLabel>}
      {secs.map((sec) => {
        const mods = modulesOf(sec.id);
        // Convalidated theory counts as done here too, or the permanent nav
        // contradicts the Dashboard card for the very same section.
        const done = mods.filter((m) => covered?.has(m.id) ?? isDone({ lessons, exempt }, m.id)).length;
        const bossDown = (bosses[sec.id] ?? 0) >= 80;
        return (
          <NavLink key={sec.id} to={`/section/${sec.id}`} title={sec.title} className={navLink}>
            <span className="text-base leading-none">{sec.icon}</span>
            <span className={track.id === 'actic' ? 'min-w-0 flex-1 leading-snug' : 'flex-1 truncate'}>
              {track.id === 'actic' ? 'D' : 'S'}{sec.num} · {sec.short}
            </span>
            <span className="font-mono text-[10px] text-slate-400">
              {bossDown && '⚔️ '}
              {done}/{mods.length}
            </span>
          </NavLink>
        );
      })}
    </>
  );
}

function TopBar() {
  const xp = useStore((s) => s.xp);
  const streak = useStore((s) => s.streak);
  const track = useTrackCatalog();
  const { due, fresh } = useCardCounts();
  const ca = track.id === 'actic';
  const cardLabel = ca ? `Targetes · ${due} per repassar avui · ${fresh} de noves` : `Flashcards · ${due} para repasar hoy · ${fresh} nuevas disponibles`;
  const { level, into, need } = levelInfo(xp);
  const rank = rankFor(level, track.ranks);
  const next = nextRank(level, track.ranks);
  const mobileSections = sectionsOf(track.id).map((section): [string, string, string] => [
    `/section/${section.id}`,
    `${ca ? 'D' : 'S'}${section.num}${isOptionalSection(section.id) ? ' · opc.' : ''}`,
    section.title,
  ]);
  const mobileLinks: (readonly [to: string, label: string, sectionTitle?: string])[] = [
    ['/', ca ? 'Mapa' : 'Panel'],
    ...(ca ? [['/placement','Diagnosi'] as const, ['/errors','Llibreta'] as const] : []),
    ...(track.id === 'secplus' ? [['/security/study', 'Recorrido con vídeos'] as const] : []),
    ...mobileSections,
    ['/exam', ca ? 'Simulacres' : 'Examen'],
    ...(track.supuestos.length > 0 ? [['/supuestos', 'Supuestos'] as const] : []),
    ['/cards', ca ? 'Targetes' : 'Cards'],
    ['/search', ca ? 'Cerca' : 'Buscar'],
    ['/glossary', ca ? 'Glossari' : 'Glosario'],
    ['/achievements', ca ? 'Fites' : 'Logros'],
    ['/profile', 'Perfil'],
  ];

  const header = useRef<HTMLElement>(null);
  useEffect(() => {
    const el = header.current;
    if (!el || typeof ResizeObserver === 'undefined') return;
    const measure = () => {
      el.style.position = pinnedHeaderHeight(el) ? 'sticky' : 'static';
    };
    // The initial notification already measures the header after layout.
    // Reading offsetHeight here can force the entire shell to lay out early.
    const observer = new ResizeObserver(measure);
    observer.observe(el);
    window.addEventListener('resize', measure);
    return () => {
      observer.disconnect();
      window.removeEventListener('resize', measure);
    };
  }, []);

  return (
    <header ref={header} className="no-print sticky top-0 z-20 border-b border-ink-700 bg-ink-950/85 backdrop-blur">
      <div className="flex flex-wrap items-center gap-3 px-4 py-2.5 @min-[48rem]/shell:px-6">
        <Link to="/" aria-label={ca ? 'Alertópolis · Mapa del curs' : `${APP_NAME}: panel de mando`} className="flex items-center gap-1.5 @min-[48rem]/shell:hidden">
          <BrandMark className="h-4 w-4 text-cyan-400" />
          <Wordmark className="text-base leading-none" />
        </Link>

        <div className="hidden items-center gap-3 @min-[48rem]/shell:flex">
          <span
            className="rounded-full border border-ink-600 bg-ink-800 px-3 py-1 text-xs font-semibold text-slate-200"
            title={ca ? (next ? `Rang següent · ${next.name} (nivell ${next.lvl})` : 'Rang màxim') : next ? `Siguiente rango: ${next.name} (nivel ${next.lvl})` : 'Rango máximo'}
          >
            {rank.icon} {ca ? 'Nivell' : 'Lv'} {level} · {rank.name}
          </span>
          <div className="hidden w-44 @min-[64rem]/shell:block">
            <Bar value={(into / need) * 100} className="h-2.5" />
          </div>
          <span className="font-mono text-[11px] text-slate-400">
            {into}/{need} XP
          </span>
        </div>

        <div className="ml-auto flex items-center gap-2">
          <NavLink
            to="/search"
            className={({ isActive }) => `rounded-lg border px-2.5 py-1 text-xs font-semibold transition-colors ${isActive ? 'border-cyan-500 bg-cyan-950 text-cyan-300' : 'border-ink-600 bg-ink-800 text-slate-200 hover:border-cyan-500/60 hover:text-cyan-300'}`}
            aria-label={ca ? 'Cerca dins del curs' : 'Buscar en el curso'}
          >
            ⌕ <span className="hidden @min-[64rem]/shell:inline">{ca ? 'Cerca' : 'Buscar'}</span>
          </NavLink>
          <span
            className="rounded-full border border-ink-600 bg-ink-800 px-2.5 py-1 text-xs font-semibold text-amber-300"
            title={ca ? `Ratxa de ${streak.current} dies · Rècord de ${streak.best}` : `Racha: ${streak.current} día(s) · Mejor: ${streak.best}`}
          >
            🔥 {streak.current}
          </span>
          <span
            className="rounded-full border border-ink-600 bg-ink-800 px-2.5 py-1 text-xs font-semibold text-cyan-200"
            title={ca ? 'Protectors de ratxa per si et saltes un dia' : 'Streak freezes: protegen tu racha si fallas un día'}
          >
            🧊 {streak.freezes}
          </span>
          <Link
            to="/cards"
            className={`rounded-full border px-2.5 py-1 text-xs font-semibold transition-colors ${
              due > 0
                ? 'border-emerald-500/50 bg-emerald-950 text-emerald-300 hover:bg-emerald-900'
                : 'border-ink-600 bg-ink-800 text-slate-400'
            }`}
            aria-label={cardLabel}
            title={cardLabel}
          >
            🃏 {due}
          </Link>
        </div>
      </div>

      {/* Keep all four tracks reachable even at 320px. */}
      <TrackSwitcher compact />
      <nav aria-label={ca ? 'Navegació del curs' : 'Navegación del curso'} className="flex items-center gap-1 overflow-x-auto px-3 pb-2 @min-[48rem]/shell:hidden">
        {mobileLinks.map(([to, label, sectionTitle]) => (
          <NavLink
            key={to}
            to={to}
            aria-label={sectionTitle ? `${label} — ${sectionTitle}` : undefined}
            className={({ isActive }) =>
              `whitespace-nowrap rounded-full px-3 py-1 text-xs ${
                isActive
                  ? 'bg-ink-700 font-semibold text-cyan-300'
                  : 'bg-ink-900 text-slate-400'
              }`
            }
          >
            {label}
          </NavLink>
        ))}
      </nav>
    </header>
  );
}

export default function Layout({ children }: { children: ReactNode }) {
  useLayoutEffect(listenForExamExit, []);
  const track = useTrackCatalog();
  const ca = track.id === 'actic';
  useLayoutEffect(() => {
    document.documentElement.lang = ca ? 'ca' : 'es';
  }, [ca]);
  const mainRef = useRef<HTMLElement>(null);
  return (
    <div className="min-h-screen @container/shell" onClickCapture={checkStudyLink}>
      <a
        href="#contenido"
        className="no-print sr-only focus:fixed focus:top-2 focus:left-2 focus:z-50 focus:not-sr-only focus:rounded-lg focus:bg-ink-950 focus:px-4 focus:py-2 focus:text-cyan-300"
        onClick={(event) => {
          event.preventDefault();
          mainRef.current?.focus();
        }}
      >
        {ca ? 'Salta al contingut' : 'Saltar al contenido'}
      </a>
      <aside className="no-print fixed inset-y-0 left-0 z-30 hidden w-64 flex-col overflow-y-auto border-r border-ink-700 bg-ink-900 @min-[48rem]/shell:flex">
        <Link to="/" className="block px-5 pb-4 pt-5">
          <div className="flex items-center gap-2">
            <BrandMark className="h-5 w-5 text-cyan-400" />
            <Wordmark className="text-xl leading-none" />
            <span className="sr-only">{ca ? 'Mapa del curs' : 'Panel de mando'}</span>
          </div>
          <div className="mt-1.5 text-[11px] leading-snug text-slate-400">{ca ? 'Competències digitals en català' : APP_TAGLINE}</div>
        </Link>
        <TrackSwitcher />

        <nav aria-label={ca ? 'Navegació del curs' : 'Navegación del curso'} className="flex-1 px-3 pb-4">
          <GroupLabel>General</GroupLabel>
          <NavLink to="/" end className={navLink}>
            <span className="text-base leading-none">🛰️</span> {ca ? 'Mapa del curs' : 'Panel de mando'}
          </NavLink>

          <GroupLabel>{ca ? 'Itinerari' : 'Curso'}</GroupLabel>
          {ca && <NavLink to="/placement" className={navLink}><span aria-hidden="true">◎</span> Diagnosi inicial</NavLink>}
          {track.id === 'secplus' ? <NavLink to="/security/study" className={navLink}><span aria-hidden="true">▶</span> Recorrido con vídeos</NavLink> : null}
          <NavLink to="/search" className={navLink}>
            <span className="text-base leading-none">⌕</span> {ca ? 'Cerca dins del curs' : 'Buscar en el curso'}
          </NavLink>
          {ca ? (
            <Suspense fallback={<SectionLinks />}>
              <ActicProgress>{(covered) => <SectionLinks covered={covered} />}</ActicProgress>
            </Suspense>
          ) : <SectionLinks />}
          <NavLink to="/exam" className={navLink}>
            <span className="text-base leading-none">⏱️</span> {ca ? 'Simulacres' : 'Examen de práctica'}
          </NavLink>

          {track.supuestos.length > 0 ? (
            <NavLink to="/supuestos" className={navLink}>
              <span className="text-base leading-none">🗂️</span> Supuestos prácticos
            </NavLink>
          ) : null}

          <SectionLinks optional />

          <GroupLabel>{ca ? 'Entrenament' : 'Entrenamiento'}</GroupLabel>
          {ca && <NavLink to="/errors" className={navLink}><span aria-hidden="true">✎</span> Llibreta de repàs</NavLink>}
          <NavLink to="/cards" className={navLink}>
            <span className="text-base leading-none">🃏</span> {ca ? 'Targetes de repàs' : 'Flashcards'}
          </NavLink>
          <NavLink to="/glossary" className={navLink}>
            <span className="text-base leading-none">📖</span> {ca ? 'Glossari' : 'Glosario · Índice'}
          </NavLink>
          <NavLink to="/achievements" className={navLink}>
            <span className="text-base leading-none">🏆</span> {ca ? 'Fites' : 'Logros'}
          </NavLink>
          <NavLink to="/profile" className={navLink}>
            <span className="text-base leading-none">📊</span> {ca ? 'Perfil i progrés' : 'Perfil y stats'}
          </NavLink>
        </nav>

        <div className="border-t border-ink-700 px-5 py-3 text-[10px] leading-relaxed text-slate-400">
          {track.disclaimer}
        </div>
      </aside>

      <div className="@min-[48rem]/shell:pl-64">
        <TopBar />
        <main id="contenido" ref={mainRef} tabIndex={-1} className="mx-auto w-full max-w-4xl px-4 py-6 @min-[48rem]/shell:px-8">
          <ProfileNotice />
          <div id="track-panel" role="tabpanel" aria-label={track.name}>{children}</div>
        </main>
      </div>
    </div>
  );
}
