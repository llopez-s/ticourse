import { useEffect, useState, useRef } from 'react';
import { Link, useParams } from 'react-router-dom';
import { DISTRICTS, MISSIONS, districtFor, findMission, missionFor, SYLLABUS } from '../../data/actic/curriculum';
import { FLASHCARDS, GLOSSARY } from '../../data/study-aids/actic';
import { duration } from '../../data/actic/calendar';
import { useBook, missionLink, independent, record } from '../../lib/actic/progress';
import { queue } from '../../lib/actic/plan';
import { useStore } from '../../lib/store';
import SyncPanel from '../../components/SyncPanel';
import { buildQueue, currentRecallCard, NEW_PER_DAY, review } from '../../lib/srs';
import { useStudyDate } from '../../lib/useStudyDate';
import ProfileExportPanel from '../../components/ProfileExportPanel';
import { Calendar } from './Map';
import { CreditSummary, useItinerary } from './Credits';

export function ReviewBook() {
  const b = useBook();
  const plan = useItinerary();
  const pending = queue(b).filter((t) => t.priority <= 2);
  const independentCount = MISSIONS.flatMap((m) => m.aims).reduce((n, a) => n + independent(b, a), 0);
  return (
    <div className="ac-stack ac-page">
      <h1>Llibreta de repàs</h1>
      <p>
        Has resolt {independentCount} de 208 objectius amb autonomia en aquest perfil local. Quan falles una
        decisió, aquí trobaràs una pràctica relacionada. El repàs torna al cap de 2, 7 o 21 dies segons els
        encerts.
      </p>
      {plan.saved > 0 && (
        <p className="ac-small">
          {plan.credits.size === 1 ? 'Un bloc convalidat' : plan.credits.size + ' blocs convalidats'} ·{' '}
          {duration(plan.saved)} d’estalvi. Si més endavant t’equivoques, podràs repassar el bloc i conservar
          la convalidació.
        </p>
      )}
      {!pending.length && (
        <p className="ac-note">
          Avui no hi ha cap decisió pendent de repàs.{' '}
          <Link className="ac-link" to="/">
            Continua al mapa
          </Link>
        </p>
      )}
      {pending.map((t) => (
        <div key={t.code} className="ac-card ac-stack">
          <p className="ac-label">
            {missionFor(t.code!).title} · {t.minutes} min
          </p>
          <h2>{t.title}</h2>
          <p>{t.why}</p>
          <Link className="ac-btn ac-soft" to={t.to}>
            Recupera el pas
          </Link>
        </div>
      ))}
      <details className="ac-card">
        <summary>Historial d’objectius i reforços</summary>
        <p className="ac-small">
          Es conserven el nombre d’intents i les vuit observacions més recents per objectiu. Les autoavaluacions
          dels fitxers i el reforç de nivell 2 es registren a part.
        </p>
        {Object.keys(b.evidence).length === 0 ? (
          <p>Encara no hi ha intents registrats.</p>
        ) : (
          Object.entries(b.evidence)
            .sort((a, b) => (b[1].recent.at(-1)?.time ?? 0) - (a[1].recent.at(-1)?.time ?? 0))
            .map(([id, e]) => {
              const code = id.split('/').at(-1)!;
              const level = id.includes('/N2/') ? 2 : 3;
              const m = findMission(code);
              if (!m) return null;
              const out = m.aims.flatMap((a) => a.outcomes).find((o) => o.key === code);
              const a = m.aims.find((a) => a.code === code || code.startsWith(a.code + '.'));
              return (
                <details key={id}>
                  <summary>
                    Nivell {level} · {level === 2 ? m.base : (out?.action ?? a?.title ?? m.title)} ({e.count})
                  </summary>
                  <p className="ac-small">
                    {id}
                    {e.independent ? ' · Resolució autònoma registrada' : ''}
                  </p>
                  <ul>
                    {[...e.recent].reverse().map((v) => (
                      <li className="ac-small" key={v.attempt}>
                        {new Date(v.time).toLocaleDateString('ca-ES')} ·{' '}
                        {
                          {
                            base: 'Reforç',
                            guide: 'Pràctica guiada',
                            solo: 'Cas nou',
                            diagnosis: 'Diagnosi',
                            file: 'Autoavaluació',
                            pilot: 'Full de reserves',
                            challenge: 'Repte',
                            exam: 'Simulacre',
                          }[v.source]
                        }
                        {' · '}
                        {v.source === 'file' ? (
                          v.score === 1 ? (
                            'Declarat resolt'
                          ) : (
                            'Repàs demanat'
                          )
                        ) : (
                          <>
                            {v.score === 1 ? 'Assolit' : v.score > 0 ? 'Parcial' : 'Per revisar'}
                            {v.helped ? ' amb suport' : ''}
                          </>
                        )}
                      </li>
                    ))}
                  </ul>
                  <Link className="ac-link" to={missionLink(m, a?.code, 'guide')}>
                    Practica
                  </Link>
                </details>
              );
            })
        )}
      </details>
      <Link className="ac-link" to="/cards">
        Repassa amb targetes →
      </Link>
    </div>
  );
}

export function Cards() {
  const srs = useStore((s) => s.srs);
  const day = useStore((s) => s.day);
  const [revealedFor, setRevealedFor] = useState<string | null>(null);
  const [later, setLater] = useState('');
  const ref = useRef<HTMLHeadingElement>(null);
  const date = useStudyDate();
  const { due, fresh } = buildQueue(
    srs,
    FLASHCARDS.map((c) => c.id),
    date,
    NEW_PER_DAY - (day.date === date ? day.newCards : 0),
  );
  const ids = [...due, ...fresh];
  const { id: current, shown } = currentRecallCard(ids, later, revealedFor);
  useEffect(() => {
    if (revealedFor !== null && current !== revealedFor) setRevealedFor(null);
  }, [current, revealedFor]);
  const card = FLASHCARDS.find((c) => c.id === current);
  return (
    <div className="ac-stack ac-page">
      <h1>Targetes de repàs</h1>
      <p>
        Avui tens {due.length} targetes per consolidar i {fresh.length} de noves. El límit de {NEW_PER_DAY}{' '}
        targetes noves al dia és compartit entre els quatre itineraris.
      </p>
      <section className="ac-card ac-stack">
        {card && <p className="ac-label">{districtFor(card.sectionId)?.name}</p>}
        <h2 ref={ref} tabIndex={-1}>
          {card ? card.front : 'Has completat la cua d’avui'}
        </h2>
        {card ? (
          !shown ? (
            <button type="button" className="ac-btn" onClick={() => setRevealedFor(card.id)}>
              Mostra la resposta
            </button>
          ) : (
            <>
              <p role="status">{card.back}</p>
              <p>Com t’ha anat recordar-la?</p>
              <div className="ac-grid">
                {(
                  [
                    [0, 'De nou'],
                    [3, 'Amb dificultat'],
                    [4, 'Bé'],
                    [5, 'Fàcil'],
                  ] as const
                ).map(([grade, label]) => {
                  const days = review(srs[card.id], grade, date).interval;
                  return (
                    <button
                      type="button"
                      key={grade}
                      className="ac-btn ac-soft"
                      onClick={() => {
                        useStore.getState().gradeCard(card.id, grade);
                        setLater(card.id);
                        setRevealedFor(null);
                        requestAnimationFrame(() => ref.current?.focus());
                      }}
                    >
                      {label} · {!days ? 'avui' : days === 1 ? 'demà' : 'en ' + days + ' dies'}
                    </button>
                  );
                })}
              </div>
            </>
          )
        ) : (
          <Link className="ac-link" to="/glossary">
            Consulta el glossari
          </Link>
        )}
      </section>
    </div>
  );
}

const norm = (s: string) =>
  s
    .toLocaleLowerCase('ca')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .trim();
export function Search({ glossary = false }: { glossary?: boolean }) {
  const [q, setQ] = useState('');
  const [area, setArea] = useState('');
  const match = (s: string) =>
    norm(q)
      .split(/\s+/)
      .every((word) => norm(s).includes(word));
  const terms = GLOSSARY.filter((t) => (!area || t.sectionId === area) && match(t.term + ' ' + t.def)).sort(
    (a, b) => a.term.localeCompare(b.term, 'ca'),
  );
  const targets = glossary
    ? []
    : MISSIONS.filter((m) => !area || area === m.sectionId)
        .flatMap((m) => m.aims.map((a) => ({ m, a })))
        .filter(({ m, a }) =>
          match(
            [
              m.title,
              m.goal,
              m.base,
              m.transfer,
              a.code,
              a.title,
              ...a.outcomes.map((o) => o.action + (o.ai ? ' IA' : '')),
            ].join(' '),
          ),
        );
  return (
    <div className="ac-stack ac-page">
      <h1>{glossary ? 'Glossari' : 'Cerca dins del curs'}</h1>
      <div className="ac-grid">
        <label>
          Paraules o codi de l’objectiu
          <input
            type="search"
            value={q}
            placeholder="Ex. filtratge, IA, 1.3.2"
            onChange={(e) => setQ(e.target.value)}
          />
        </label>
        <label>
          Districte
          <select value={area} onChange={(e) => setArea(e.target.value)}>
            <option value="">Tots els districtes</option>
            {DISTRICTS.map((d) => (
              <option key={d.id} value={d.id}>
                {d.name}
              </option>
            ))}
          </select>
        </label>
      </div>
      <p role="status" className="ac-small">
        {targets.length + terms.length} resultats
        {targets.length + terms.length ? '' : '. Prova una altra paraula o treu el filtre de districte.'}
      </p>
      {targets.map(({ m, a }) => (
        <Link className="ac-card ac-row ac-stack" key={a.code} to={missionLink(m, a.code, 'demo')}>
          <p className="ac-label">
            {a.code} · {m.title}
          </p>
          <h2>{a.title}</h2>
          <p>{a.outcomes.find((o) => match(o.action))?.action ?? m.goal}</p>
        </Link>
      ))}
      {terms.length > 0 && (
        <dl className="ac-stack">
          {terms.map((t) => (
            <div className="ac-card ac-join" key={t.term}>
              <dt>
                <strong>{t.term}</strong>
              </dt>
              <dd>{t.def}</dd>
              <dd>
                <Link className="ac-link" to={'/section/' + t.sectionId}>
                  {districtFor(t.sectionId)?.name}
                </Link>
              </dd>
            </div>
          ))}
        </dl>
      )}
    </div>
  );
}

export function Profile({ milestones = false }: { milestones?: boolean }) {
  const b = useBook();
  const xp = useStore((s) => s.xp);
  const plan = useItinerary();
  const bosses = useStore((s) => s.bosses);
  const exams = useStore((s) => s.exams).filter((e) => e.track === 'actic');
  const n = plan.covered.size;
  const independently = MISSIONS.flatMap((m) => m.aims)
    .flatMap((a) => a.outcomes)
    .filter((o) => record(b, o.key)?.independent).length;
  const address = location.href.split('#')[0] + '#/recupera-actic';
  const [copied, setCopied] = useState(false);
  return (
    <div className="ac-stack ac-page">
      <h1>{milestones ? 'Fites del curs' : 'Perfil i progrés'}</h1>
      <p>
        {xp} XP compartits · {n} de 19 missions cobertes · {exams.length} simulacres de l’ACTIC
      </p>
      <CreditSummary plan={plan} manage />
      <p className="ac-note">
        {independently} / 208 objectius amb evidència autònoma en aquest navegador. El progrés del curs i els
        resultats de pràctica són orientatius.
      </p>
      <ul className="ac-stack">
        {DISTRICTS.map((d) => {
          const list = MISSIONS.filter((m) => m.sectionId === d.id);
          const solved = list.filter((m) => plan.covered.has(m.id)).length;
          return (
            <li key={d.id} data-area={d.num} className="ac-card ac-join">
              <p className="ac-label">
                {solved === list.length && bosses[d.id] >= 80 ? 'Fita assolida' : 'Fita en curs'}
              </p>
              <h2>{d.name}</h2>
              <p>
                {solved} / {list.length} missions cobertes · Millor resultat del repte {bosses[d.id] ?? 0} %
              </p>
              <div className="ac-actions">
                <Link className="ac-link" to={'/section/' + d.id}>
                  Missions
                </Link>
                <Link className="ac-link" to={'/boss/' + d.id}>
                  {d.challenge}
                </Link>
              </div>
            </li>
          );
        })}
      </ul>
      <p className="ac-small">
        Per assolir la fita, cobreix les missions amb pràctiques o convalidacions i obtén almenys un 80 % al
        repte. És un criteri intern del curs. La diagnosi no dona XP.
      </p>
      {!milestones && (
        <>
          <Link to="/exam" className="ac-link">
            Historial de simulacres i revisions →
          </Link>
          <div className="ac-card ac-stack">
            <h2>Continuïtat entre dispositius</h2>
            <p>
              El perfil compartit conserva les missions completades, els reptes, les targetes i el resum de
              les proves. La diagnosi, les convalidacions, els objectius detallats i els simulacres complets
              es desen en aquest navegador.
            </p>
            <p>
              Per recuperar-los en un altre navegador, descarrega la còpia i obre aquesta adreça en un perfil buit
              abans de seleccionar cap curs.
            </p>
            <code>{address}</code>
            <button
              type="button"
              className="ac-btn ac-soft"
              onClick={async () => {
                try {
                  await navigator.clipboard.writeText(address);
                  setCopied(true);
                } catch {
                  setCopied(false);
                }
              }}
            >
              {copied ? 'Adreça copiada' : 'Copia l’adreça de restauració'}
            </button>
          </div>
          <ProfileExportPanel ca />
          <SyncPanel ca />
        </>
      )}
    </div>
  );
}

export function PrintGuide() {
  const { id } = useParams();
  const plan = useItinerary();
  return (
    <div className="ac-stack ac-page ac-print">
      <div className="ac-spread no-print">
        <Link className="ac-link" to="/">
          ← Mapa
        </Link>
        <button type="button" className="ac-btn" onClick={() => window.print()}>
          Imprimeix o desa en PDF
        </button>
      </div>
      <h1>Guia de l’ACTIC avançat</h1>
      <p>
        Alertópolis · Preparació independent · {duration(plan.total)} en total.
        {plan.saved > 0 &&
          ' La diagnosi t’estalvia ' +
            duration(plan.saved) +
            '. Els blocs convalidats són de repàs voluntari.'}{' '}
        Fes una primera prova, comprova els errors amb l’exemple i repeteix-la amb dades diferents. Marca cada
        criteri que puguis demostrar sense ajuda.
      </p>
      <section className="ac-card ac-stack no-print" aria-labelledby="materials-actic">
        <h2 id="materials-actic">Practica fora de línia</h2>
        <p>
          El quadern inclou el calendari original de 60 h, les missions i els cinc reptes. Desa’n una còpia
          per conservar les respostes. Les notes del PDF no canvien el progrés a Alertópolis.
        </p>
        <p>Descomprimeix el paquet per obrir les 19 guies i els 41 fitxers amb dades de pràctica.</p>
        <div className="ac-actions">
          <a className="ac-btn" href={import.meta.env.BASE_URL + 'actic/quadern-actic-3.pdf'} download>
            Quadern emplenable (PDF)
          </a>
          <a className="ac-btn ac-soft" href={import.meta.env.BASE_URL + 'actic/practiques-actic-3.zip'} download>
            Guies i fitxers (ZIP)
          </a>
        </div>
      </section>
      {!id && <Calendar expanded />}
      {MISSIONS.filter((m) => !id || id === m.sectionId).map((m) => (
        <section className="ac-stack" key={m.id}>
          <h2>
            {m.code} · {m.title} · {plan.missions[m.id] ? duration(plan.missions[m.id]) : 'Convalidada'}
          </h2>
          <p>{m.goal}</p>
          {m.aims.map((a) => (
            <div key={a.code}>
              <h3>
                {a.code} · {a.title}
                {plan.credits.has(a.code) && ' · Convalidat'}
              </h3>
              <ol>
                {a.outcomes.map((o) => (
                  <li key={o.key}>
                    □ {o.action}
                    {o.ai ? ' · IA' : ''}
                  </li>
                ))}
              </ol>
            </div>
          ))}
          <p>Cas autònom · {m.transfer}.</p>
          <a className="ac-link" href={SYLLABUS + '#page=' + m.aims[0].page}>
            Currículum 2026 · pàgina {m.aims[0].page}
          </a>
        </section>
      ))}
    </div>
  );
}
