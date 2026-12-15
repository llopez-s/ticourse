import type { ReactNode } from 'react';
import type { TrackId } from '../lib/types';
import { useStudyAids, type StudyAids } from '../lib/useStudyAids';
import { PageTitle } from './Bits';

/** Renders the page once its itinerary's cards and glossary are in memory. */
export default function StudyAidsGate({ track, title, children }: {
  track: TrackId; title: string; children: (aids: StudyAids) => ReactNode;
}) {
  const aids = useStudyAids(track);
  if (aids) return <>{children(aids)}</>;
  return (
    <div>
      <PageTitle title={title} />
      <p role="status" className="text-sm text-slate-300">Cargando…</p>
    </div>
  );
}
