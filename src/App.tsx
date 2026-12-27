import { lazy, Suspense, useEffect, useLayoutEffect, type ReactNode } from 'react';
import { HashRouter, Route, Routes, useLocation } from 'react-router-dom';
import Layout from './components/Layout';
import Toasts from './components/Toasts';
import Dashboard from './pages/Dashboard';
import LessonRoute from './pages/LessonRoute';
import { useSync } from './lib/useSync';
import { useStore } from './lib/store';
import SecurityLearningHelpObserver from './components/SecurityLearningHelpObserver';
import RouteLoadBoundary from './components/RouteLoadBoundary';
const RestoreActic = lazy(() => import('./pages/actic/Restore'));
const ActicPortal = lazy(() => import('./pages/actic/Portal'));
const SectionPage = lazy(() => import('./pages/SectionPage'));
const NotebookPage = lazy(() => import('./pages/NotebookPage'));
const QuizPage = lazy(() => import('./pages/QuizPage'));
const LabPage = lazy(() => import('./pages/LabPage'));
const BossPage = lazy(() => import('./pages/BossPage'));
const ExamPage = lazy(() => import('./pages/ExamPage'));
const PlacementPage = lazy(() => import('./pages/PlacementPage'));
const CardsPage = lazy(() => import('./pages/CardsPage'));
const GlossaryPage = lazy(() => import('./pages/GlossaryPage'));
const AchievementsPage = lazy(() => import('./pages/AchievementsPage'));
const ProfilePage = lazy(() => import('./pages/ProfilePage'));
const SearchPage = lazy(() => import('./pages/SearchPage'));
const PrintSectionPage = lazy(() => import('./pages/PrintSectionPage'));
const SecurityStudyPage = lazy(() => import('./pages/SecurityStudyPage'));
const SecurityFoundationPage = lazy(() => import('./pages/SecurityFoundationPage'));
const SecurityPracticePage = lazy(() => import('./pages/SecurityPracticePage'));
const SecurityAssessmentPage = lazy(() => import('./pages/SecurityAssessmentPage'));
const SupuestoPage = lazy(() => import('./pages/SupuestoPage'));
const SupuestosPage = lazy(() => import('./pages/SupuestosPage'));

const HOME_TITLE = document.title;

function PageContent({ children }: { children: ReactNode }) {
  const { pathname } = useLocation();
  const ca = useStore((s) => s.track === 'actic');
  const resetGeneration = useStore((s) => s.resetGeneration);
  useLayoutEffect(() => {
    window.scrollTo(0, 0);
  }, [pathname]);
  // The tab title names the page (WCAG 2.4.2): it is the first thing a screen reader says on
  // arrival. Pages load lazily, so wait for the heading instead of guessing a name per route.
  useEffect(() => {
    const main = document.querySelector('main');
    const name = () => {
      // Decorative emoji at the start of a heading would be read out as its name.
      const h1 = main?.querySelector('h1')?.textContent?.replace(/^[^\p{L}\p{N}¿¡«]+/u, '').trim();
      // A quiz carries its lesson's name: say which of the two this tab is.
      if (h1) document.title = pathname === '/' && !ca ? HOME_TITLE : `${pathname.startsWith('/quiz/') ? ca ? 'Pràctica · ' : 'Quiz · ' : ''}${h1} · Alertópolis`;
      return !!h1;
    };
    if (!main || (name() && !ca)) return;
    const seen = new MutationObserver(() => { if (name() && !ca) seen.disconnect(); });
    seen.observe(main, { childList: true, subtree: true });
    return () => seen.disconnect();
  }, [pathname, ca]);
  // A different lesson or assessment starts with its own local state. Query
  // parameters can still change tabs or video chapters within the same page.
  const independentWorkbook = pathname.startsWith('/security/') || pathname.startsWith('/supuesto/');
  const page = pathname.startsWith('/learn/') ? 'la lección'
    : pathname.startsWith('/supuesto/') ? 'el supuesto'
    : 'esta página';
  return (
    <RouteLoadBoundary key={independentWorkbook ? pathname : pathname + ':' + resetGeneration} page={page}>
      {children}
    </RouteLoadBoundary>
  );
}

export default function App() {
  useSync();
  return <HashRouter><CourseRouter /></HashRouter>;
}

function CourseRouter() {
  const { pathname } = useLocation();
  const track = useStore(s => s.track);
  const direct = /^\/actic(?:\/|$)|^\/(?:learn|section|quiz|print|boss)\/ac\d/.test(pathname);
  const actic = direct || (track === 'actic' && /^\/(?:exam|placement|errors|cards|search|glossary|achievements|profile|print\/index)?\/?$/.test(pathname));
  useLayoutEffect(() => {
    if (direct && useStore.getState().track !== 'actic') useStore.getState().setTrack('actic');
  }, [direct, pathname]);
  if (pathname === '/recupera-actic') return <Suspense fallback={<p role="status" lang="ca">Carregant la restauració…</p>}><RestoreActic /></Suspense>;
  return (
    <>
      {!actic && <SecurityLearningHelpObserver />}
      <Layout>
        <Toasts />
        <Suspense fallback={<p role="status" className="p-6 text-cyan-200">{actic ? 'Carregant l’itinerari…' : 'Cargando recorrido…'}</p>}>
          <PageContent>
            {actic ? <ActicPortal /> : <Routes>
              <Route path="/security/study" element={<SecurityStudyPage />} />
              <Route path="/security/foundation/:id" element={<SecurityFoundationPage />} />
              <Route path="/security/practice/:id" element={<SecurityPracticePage />} />
              <Route path="/security/assessment/:id" element={<SecurityAssessmentPage />} />
              <Route path="/" element={<Dashboard />} />
              <Route path="/section/:id" element={<SectionPage />} />
              <Route path="/learn/:moduleId" element={<LessonRoute />} />
              <Route path="/errors" element={<NotebookPage />} />
              <Route path="/quiz/:moduleId" element={<QuizPage />} />
              <Route path="/lab/:labId" element={<LabPage />} />
              <Route path="/supuestos" element={<SupuestosPage />} />
              <Route path="/supuesto/:id" element={<SupuestoPage />} />
              <Route path="/boss/:sectionId" element={<BossPage />} />
              <Route path="/exam" element={<ExamPage />} />
              <Route path="/placement" element={<PlacementPage />} />
              <Route path="/placement/:blockId" element={<PlacementPage />} />
              <Route path="/cards" element={<CardsPage />} />
              <Route path="/print/index" element={<PrintSectionPage indexOnly />} />
              <Route path="/print/:sectionId" element={<PrintSectionPage />} />
              <Route path="/glossary" element={<GlossaryPage />} />
              <Route path="/search" element={<SearchPage />} />
              <Route path="/achievements" element={<AchievementsPage />} />
              <Route path="/profile" element={<ProfilePage />} />
              <Route path="*" element={<Dashboard />} />
            </Routes>}
          </PageContent>
        </Suspense>
        <Toasts after />
      </Layout>
    </>
  );
}
