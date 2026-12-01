import { useMemo } from 'react';
import { Link, useParams } from 'react-router-dom';
import { modulesOf, sectionById, modulesOfTrack } from '../data/course';
import { TRACKS } from '../data/tracks';
import { buildIndex, lessonLabels, type IndexEntry } from '../lib/printIndex';
import PrintBlocks from '../components/PrintBlocks';
import { useSyncTrack } from '../components/Layout';

function IndexList({ entries }: { entries: IndexEntry[] }) {
  return (
    <div className="print-index">
      {entries.map((e) => (
        <p key={e.term}>
          <strong>{e.term}</strong>{' '}
          {e.refs.map((r, i) => (
            <span key={r.moduleId}>
              {i > 0 ? '; ' : ''}
              {r.lesson}
              {r.heading ? ` «${r.heading}»` : ''}
            </span>
          ))}
        </p>
      ))}
    </div>
  );
}

function Toolbar({ back }: { back: string }) {
  return (
    <div className="no-print print-toolbar">
      <Link to={back}>← Volver</Link>
      <button type="button" onClick={() => window.print()}>
        Imprimir
      </button>
    </div>
  );
}

/** `/print/:sectionId` — one GCTI section as a printable page; `/print/index` — the whole track's term index. */
export default function PrintSectionPage({ indexOnly = false }: { indexOnly?: boolean }) {
  const { sectionId } = useParams();
  // The static route `/print/index` has no `:sectionId` param, so it passes `indexOnly`.
  const isIndex = indexOnly || sectionId === 'index';
  const found = isIndex ? undefined : sectionById(sectionId ?? '');
  const section = found?.track === 'gcti' ? found : undefined;
  useSyncTrack(isIndex ? 's1' : section?.id);

  const mods = useMemo(
    () => (isIndex ? modulesOfTrack('gcti') : section ? modulesOf(section.id) : []),
    [isIndex, section],
  );
  const labels = useMemo(() => lessonLabels(mods), [mods]);
  const index = useMemo(() => buildIndex(mods, TRACKS.gcti.glossary), [mods]);

  if (!isIndex && !section) {
    return <p>Sección no encontrada.</p>;
  }

  return (
    <div className="print-page">
      <Toolbar back={isIndex ? '/' : `/section/${section!.id}`} />
      {isIndex ? (
        <>
          <h1>Índice de términos · GCTI</h1>
          <p className="print-note">Cada término del glosario con la lección y el apartado donde aparece.</p>
          <IndexList entries={index} />
        </>
      ) : (
        <>
          <h1>
            Sección {section!.num} · {section!.title}
          </h1>
          <p className="print-note">{section!.subtitle}</p>
          {mods.map((m) => (
            <article key={m.id} className="print-lesson">
              <h2>
                {labels.get(m.id)} {m.title}
              </h2>
              <PrintBlocks blocks={m.blocks} />
            </article>
          ))}
          <section className="print-lesson">
            <h2>Índice de términos de la sección {section!.num}</h2>
            <IndexList entries={index} />
          </section>
        </>
      )}
    </div>
  );
}
