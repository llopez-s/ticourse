import { Link } from 'react-router-dom';
import { materials, worksheet, resourceUrl } from '../../data/actic/materials';
import type { Mission } from '../../data/actic/curriculum';
import { independentLink, missionLink, record, register, useBook, write } from '../../lib/actic/progress';

export default function Materials({ m }: { m: Mission }) {
  const b = useBook();
  const { focus, first, again, why, solution, files } = materials[m.code];
  const last = record(b, focus)
    ?.recent.slice()
    .reverse()
    .find((e) => e.source === 'file');
  function selfCheck(score: number) {
    write((book) =>
      register(book, [{ code: focus, activity: 'fitxer-' + m.id, source: 'file', helped: true, score }]),
    );
  }
  return (
    <div className="ac-stack">
      <strong>{m.file}</strong>
      <p>
        Treballa amb una còpia de les dades fictícies. Els fitxers es queden al teu dispositiu. També pots resoldre
        la missió sencera dins d’Alertópolis.
      </p>
      <ol className="ac-steps">
        <li>{first}</li>
        <li>{again}</li>
      </ol>
      {files.some((f) => f.name.endsWith('.csv')) && (
        <p className="ac-small">
          Per obrir els CSV, tria UTF-8 i el punt i coma com a separador. Importa els codis com a text i els
          decimals amb punt.
        </p>
      )}
      {m.code === '1.3' && (
        <p className="ac-small">
          Obre el llibre amb un full de càlcul. El groc indica els camps que pots canviar. Fes servir codis de
          persona alfanumèrics i un dels dos torns de cada mes.
        </p>
      )}
      {m.code === '3.3' && (
        <p className="ac-small">
          El model SCAD és editable amb un editor de text. És un exercici virtual de disseny i cotes. La impressió
          i l’encaix físic requeririen una comprovació al taller.
        </p>
      )}
      <div className="ac-actions ac-files">
        {[...files, worksheet(m)].map((f) => (
          <a key={f.name} className="ac-link" download={f.name} href={resourceUrl(f, import.meta.env.BASE_URL)}>
            Descarrega {f.name}
          </a>
        ))}
      </div>
      {(m.code === '4.5' || m.code === '3.2') && (
        <div className="ac-actions">
          {[
            ['by', 'BY'],
            ['by-sa', 'BY-SA'],
            ['by-nd', 'BY-ND'],
            ['by-nc', 'BY-NC'],
          ].map(([id, name]) => (
            <a
              key={id}
              href={'https://creativecommons.org/licenses/' + id + '/4.0/deed.ca'}
              className="ac-link ac-small"
            >
              CC {name} 4.0
            </a>
          ))}
        </div>
      )}
      <details className="ac-note">
        <summary>Compara la feina amb la solució comentada</summary>
        <p>{why}</p>
        <p>{solution}</p>
        <p>
          Has pogut justificar totes dues decisions? Desa una autoavaluació a la llibreta. L’autonomia es comprova
          al cas interactiu.
        </p>
        <div className="ac-actions">
          <button
            type="button"
            className="ac-btn ac-soft"
            disabled={last?.score === 1}
            onClick={() => selfCheck(1)}
          >
            Ho he pogut justificar
          </button>
          <button type="button" className="ac-link" disabled={last?.score === 0} onClick={() => selfCheck(0)}>
            Necessito repassar-ho
          </button>
        </div>
        <p role="status">
          {last &&
            (last.score === 1
              ? 'Has indicat que has resolt la pràctica.'
              : 'Has marcat la pràctica per repassar-la.')}
        </p>
        <Link
          to={last?.score === 0 ? missionLink(m, focus, 'guide') : independentLink(b, m, focus)}
          className="ac-link"
        >
          Comprova-ho al bloc {focus} →
        </Link>
      </details>
    </div>
  );
}
