import { useLayoutEffect } from 'react';
import { Link } from 'react-router-dom';
import ProfileExportPanel from '../../components/ProfileExportPanel';

// Do not select a track before restoration. Selecting one persists a profile.
export default function Restore() {
  useLayoutEffect(() => {
    document.documentElement.lang = 'ca';
    document.title = 'Restaura el progrés · Alertópolis';
  }, []);
  return (
    <main className="mx-auto max-w-xl p-6">
      <h1 className="mb-5 text-2xl font-bold">Restaura el progrés d’Alertópolis</h1>
      <ProfileExportPanel ca />
      <Link to="/" className="text-cyan-200 underline">
        Torna a l’inici
      </Link>
    </main>
  );
}
