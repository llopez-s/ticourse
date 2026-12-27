import { useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { DISTRICTS, MISSIONS, OFFICIAL_EXAM, districtFor } from '../../data/actic/curriculum';
import { duration, WEEKS } from '../../data/actic/calendar';
import { useBook, missionLink, pick, independent } from '../../lib/actic/progress';
import { suggest } from '../../lib/actic/plan';
import { filled } from '../../lib/actic/assessment';
import { useStore } from '../../lib/store';
import { PLAN_MINUTES } from '../../lib/studyPlan';
import City from './City';

function Planner() {
  const b = useBook();
  const [offset, setOffset] = useState(0);
  const budget = PLAN_MINUTES[b.selections.minutes?.[0]] ?? 20;
  const items = suggest(b, budget, offset);
  return (
    <section className="ac-card ac-stack ac-planner" aria-labelledby="pla">
      <div className="ac-spread">
        <h2 id="pla">{b.active ? 'Simulacre pendent' : 'La sessió d’avui'}</h2>
        {!b.active && (
          <div className="ac-actions ac-times" role="group" aria-label="Minuts disponibles">
            {PLAN_MINUTES.map((minutes, i) => (
              <button
                type="button"
                key={minutes}
                aria-pressed={minutes === budget}
                onClick={() => pick('minutes', i)}
              >
                {minutes} min
              </button>
            ))}
          </div>
        )}
      </div>
      <div className="ac-stack" aria-live="polite">
        {items.map((item, i) => (
          <div className="ac-join" key={item.to}>
            <div className="ac-title">
              <Link className="ac-link" to={item.to}>
                {item.title} →
              </Link>
              <span className="ac-small">{item.minutes ? item.minutes + ' min' : ''}</span>
            </div>
            <p className="ac-small">
              {i > 0 ? 'Després · ' : ''}
              {i > 0 && item.why === items[0].why ? 'Practica el pas següent amb un altre exemple.' : item.why}
            </p>
          </div>
        ))}
      </div>
      {!b.active && (
        <button type="button" className="ac-link ac-small" onClick={() => setOffset((n) => n + 1)}>
          Canvia la proposta
        </button>
      )}
    </section>
  );
}

export function Calendar({ expanded = false }: { expanded?: boolean }) {
  return (
    <details open={expanded} className="ac-card">
      <summary>Calendari orientatiu · 12 setmanes de 5 hores</summary>
      <div className="ac-stack">
        <p>
          Reserva 1 h per situar-te i fer la diagnosi, 36 h per a les missions i 10 h per als reptes. Les 8 h de
          repàs inclouen fins a 2 h de reforç de nivell 2. Dedica les últimes 5 h als dos simulacres i a
          revisar-los.
        </p>
        <ol className="ac-steps">
          {WEEKS.map(([title, main, review], i) => (
            <li key={title}>
              <div>
                <strong>
                  Setmana {i + 1} · {duration(main)}
                </strong>
                {review ? ' + ' + duration(review) + ' de repàs' : ''}
                <p>{title}</p>
              </div>
            </li>
          ))}
        </ol>
        <p className="ac-small">
          Pots avançar al teu ritme i canviar l’ordre. Els fitxers i les proves addicionals són ampliacions
          voluntàries.
        </p>
      </div>
    </details>
  );
}

export default function Map() {
  const b = useBook();
  const lessons = useStore((s) => s.lessons);
  const bosses = useStore((s) => s.bosses);
  const n = MISSIONS.filter((m) => lessons[m.id]).length;
  const diagnosed = Object.entries(b.work).filter(([k, v]) => k.startsWith('diag-') && v.checked).length;
  const last = MISSIONS[b.selections['last-mission']?.[0]];
  const unfinished = last && !lessons[last.id] ? last : undefined;
  const welcome = !b.active && !b.selections.skip?.[0] && diagnosed < 15 && !n && !last;
  const ready = DISTRICTS.find(
    (d) => !(bosses[d.id] >= 80) && MISSIONS.filter((m) => m.sectionId === d.id).every((m) => lessons[m.id]),
  );
  const allDone = n === MISSIONS.length && !ready;
  const nextExam = ['A', 'B'].find(
    (form) => !b.history.some((h) => h.form === form && Object.values(h.saved).some(filled)),
  );
  const minutes = PLAN_MINUTES[b.selections.minutes?.[0]] ?? 20;
  return (
    <div className="ac-stack ac-page">
      <section className="ac-hero">
        <City />
        <div className="ac-hero-text ac-stack">
          <p className="ac-label">ACTIC avançat · Nivell 3</p>
          <h1>
            La ciutat
            <br /> connectada
          </h1>
          <p>Cinc equips necessiten la teva ajuda per obrir els serveis digitals d’Alertópolis.</p>
          <div className="ac-actions">
            <Link
              className="ac-btn"
              to={
                b.active
                  ? '/exam'
                  : welcome
                    ? '/placement'
                    : unfinished
                      ? missionLink(unfinished)
                      : suggest(b, minutes)[0].to
              }
            >
              {b.active
                ? 'Ves al simulacre'
                : welcome
                  ? diagnosed
                    ? 'Continua la diagnosi'
                    : 'Comença la diagnosi'
                  : unfinished
                    ? 'Reprèn la missió ' + unfinished.code
                    : n
                      ? 'Continua el curs'
                      : 'Comença a practicar'}{' '}
              <span aria-hidden="true">→</span>
            </Link>
            {welcome && (
              <Link className="ac-link" to={missionLink(MISSIONS[0])} onClick={() => pick('skip', 1)}>
                Primera missió
              </Link>
            )}
          </div>
        </div>
        <div className="ac-summary">
          <span>
            <b>60 h</b> de preparació
          </span>
          <span>
            <b>{n} / 19</b> missions
          </span>
          <span>
            <b>{DISTRICTS.filter((d) => bosses[d.id] >= 80).length} / 5</b> reptes
          </span>
        </div>
      </section>
      {!b.active && ready && (
        <section className="ac-card ac-stack" data-area={ready.num}>
          <p className="ac-label">Missions completades · {ready.name}</p>
          <h2>{ready.challenge}</h2>
          <p>
            Ja pots combinar el que has après al districte. Reserva dues hores per al repte o fes una fase cada
            vegada.
          </p>
          <Link className="ac-btn" to={'/boss/' + ready.id}>
            Ves al repte
          </Link>
        </section>
      )}
      {!b.active && allDone && (
        <section className="ac-card ac-stack ac-success">
          <h2>Has completat les 19 missions i els 5 reptes</h2>
          <p>
            {nextExam === 'A'
              ? 'Posa a prova les cinc àrees amb el simulacre A. Reserva 100 minuts i 50 més per revisar què et convé practicar.'
              : nextExam === 'B'
                ? 'Repassa els punts febles a la llibreta. Quan et vegis a punt, fes el simulacre B amb situacions diferents.'
                : 'Ja has practicat els simulacres A i B. Compara els resultats per àrees i tria què vols reforçar.'}
          </p>
          <div className="ac-actions">
            <Link className="ac-btn" to="/exam">
              Simulacres i resultats
            </Link>
            <Link className="ac-link" to="/errors">
              Repassa els errors
            </Link>
          </div>
        </section>
      )}
      <Planner />
      <section aria-labelledby="districtes">
        <div className="ac-spread">
          <h2 id="districtes">Els cinc districtes</h2>
          <Link className="ac-link ac-small" to="/print/index">
            Guia i fitxers
          </Link>
        </div>
        <div className="ac-grid">
          {DISTRICTS.map((d) => {
            const list = MISSIONS.filter((m) => m.sectionId === d.id);
            const done = list.filter((m) => lessons[m.id]).length;
            return (
              <Link key={d.id} to={'/section/' + d.id} className="ac-card ac-district" data-area={d.num}>
                <span className="ac-d-number" aria-hidden="true">
                  0{d.num}
                </span>
                <div className="ac-stack">
                  <p className="ac-label">{d.domain}</p>
                  <h3>
                    {d.name} <span aria-hidden="true">↗</span>
                  </h3>
                  <p>{d.brief}</p>
                  <div className="ac-small">
                    {done} / {list.length} missions · {duration(list.reduce((t, m) => t + m.minutes, 120))} amb el
                    repte
                  </div>
                </div>
              </Link>
            );
          })}
          <Link className="ac-card ac-district ac-assess" to="/exam">
            <span className="ac-d-number" aria-hidden="true">
              ◎
            </span>
            <div className="ac-stack">
              <p className="ac-label">Preparació de la prova</p>
              <h3>
                Simulacres <span aria-hidden="true">↗</span>
              </h3>
              <p>Entrena amb temps real i revisa cada decisió quan acabis.</p>
              <span className="ac-small">60 activitats · 100 min per prova</span>
            </div>
          </Link>
        </div>
      </section>
      <Calendar />
      <p className="ac-small">
        Preparació independent basada en el currículum de 2026. Tot el material és de pràctica. Consulta{' '}
        <a className="ac-link" href={OFFICIAL_EXAM}>
          com funciona la prova oficial
        </a>
        .
      </p>
    </div>
  );
}

export function District() {
  const { id } = useParams();
  const d = districtFor(id ?? '');
  const b = useBook();
  const lessons = useStore((s) => s.lessons);
  if (!d) return <Map />;
  return (
    <div className="ac-stack ac-page" data-area={d.num}>
      <Link className="ac-link ac-small" to="/">
        ← Mapa del curs
      </Link>
      <div>
        <p className="ac-label">
          Districte {d.num} · {d.domain}
        </p>
        <h1>{d.name}</h1>
      </div>
      <div className="ac-brief">
        <div className="ac-avatar" aria-hidden="true">
          {d.person[0]}
        </div>
        <div>
          <p className="ac-small">
            {d.person} · {d.role}
          </p>
          <p>{d.brief}</p>
        </div>
      </div>
      <ol className="ac-stack">
        {MISSIONS.filter((m) => m.sectionId === id).map((m) => {
          const all = m.aims.flatMap((a) => a.outcomes);
          const solved = m.aims.reduce((sum, a) => sum + independent(b, a), 0);
          return (
            <li key={m.id}>
              <Link to={missionLink(m)} className="ac-card ac-stack ac-row">
                <p className="ac-label">
                  Missió {m.code} · {duration(m.minutes)}
                </p>
                <h2>
                  {m.title} <span aria-hidden="true">→</span>
                </h2>
                <p>{m.goal}</p>
                <span className="ac-small">
                  {lessons[m.id] ? 'Missió completada · ' : ''}
                  {solved} / {all.length} objectius resolts amb autonomia aquí
                </span>
              </Link>
            </li>
          );
        })}
      </ol>
      <Link className="ac-card ac-stack ac-row ac-challenge" to={'/boss/' + d.id}>
        <p className="ac-label">Repte del districte · 2 h</p>
        <h2>{d.challenge} →</h2>
        <p>Combina les decisions de les missions i reacciona a un canvi de condicions.</p>
      </Link>
      <Link className="ac-link" to={'/print/' + d.id}>
        Imprimeix la guia del districte
      </Link>
    </div>
  );
}
