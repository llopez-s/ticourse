import { Route, Routes, Link } from 'react-router-dom';
import { useWorkbook } from '../../lib/actic/progress';
import { lazy, Suspense } from 'react';
import Diagnosis from './Diagnosis';
import Validation, { ValidationIndex } from './Validation';
import Map, { District } from './Map';
import MissionPage from './Mission';
import './actic.css';

const Exam = lazy(() => import('./Exam'));
const Challenge = lazy(() => import('./Challenge'));
const study = () => import('./Study');
const Search = lazy(() => study().then((m) => ({ default: m.Search })));
const ReviewBook = lazy(() => study().then((m) => ({ default: m.ReviewBook })));
const Cards = lazy(() => study().then((m) => ({ default: m.Cards })));
const Profile = lazy(() => study().then((m) => ({ default: m.Profile })));
const PrintGuide = lazy(() => study().then((m) => ({ default: m.PrintGuide })));

export default function Portal() {
  const { issue } = useWorkbook();
  return (
    <div lang="ca" className="ac">
      {issue && (
        <div role="alert" className="ac-note ac-retry">
          <strong>
            {issue === 'conflict'
              ? 'Hi ha una altra versió del perfil.'
              : issue === 'invalid'
                ? 'La còpia local de l’ACTIC és il·legible.'
                : 'No es poden desar els canvis en aquest navegador.'}
          </strong>
          <p>
            {issue === 'conflict'
              ? 'Recarrega la pàgina abans de continuar.'
              : 'Es conserva l’última còpia del navegador. La feina nova es pot perdre si tanques la pàgina.'}
          </p>
          <Link to="/profile" className="ac-link">
            Descarrega una còpia del progrés
          </Link>
        </div>
      )}
      <Suspense fallback={<p role="status">Carregant el material…</p>}>
        <Routes>
          <Route path="/exam" element={<Exam />} />
          <Route path="/boss/:id" element={<Challenge />} />
          <Route path="/errors" element={<ReviewBook />} />
          <Route path="/cards" element={<Cards />} />
          <Route path="/glossary" element={<Search glossary />} />
          <Route path="/search" element={<Search />} />
          <Route path="/profile" element={<Profile />} />
          <Route path="/achievements" element={<Profile milestones />} />
          <Route path="/print/index" element={<PrintGuide />} />
          <Route path="/print/:id" element={<PrintGuide />} />
          <Route path="/placement" element={<Diagnosis />} />
          <Route path="/actic/diagnosi" element={<Diagnosis />} />
          <Route path="/actic/diagnosi-ampliada" element={<Diagnosis extended />} />
          <Route path="/actic/convalida" element={<ValidationIndex />} />
          <Route path="/actic/convalida/:id" element={<Validation />} />
          <Route path="/section/:id" element={<District />} />
          <Route path="/learn/:id" element={<MissionPage />} />
          <Route path="/quiz/:id" element={<MissionPage />} />
          <Route path="*" element={<Map />} />
        </Routes>
      </Suspense>
    </div>
  );
}
