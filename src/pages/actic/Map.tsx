import { useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { DISTRICTS, MISSIONS, OFFICIAL_EXAM, districtFor } from '../../data/actic/curriculum';
import { duration } from '../../data/actic/calendar';
import { DIAGNOSIS } from '../../data/actic/diagnosis';
import { courseWeeks, diagnosticFor, diagnosticKey, nextExtendedCheck } from '../../lib/actic/credits';
import { useItinerary, useReadyDistrict } from './Credits';
import { useBook, missionLink, pick, independent } from '../../lib/actic/progress';
import { suggest } from '../../lib/actic/plan';
import { filled } from '../../lib/actic/assessment';
import { useStore } from '../../lib/store';
import { PLAN_MINUTES } from '../../lib/studyPlan';
import City from './City';
import { TestLink } from './Validation';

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
              {i > 0 && item.why === items[0].why
                ? 'Practica el pas següent amb un altre exemple.'
                : item.why}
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
  const plan = useItinerary();
  const weeks = courseWeeks(plan);
  const study = Object.values(plan.missions).reduce((sum, minutes) => sum + minutes, 0);
  return (
    <details open={expanded} className="ac-card">
      <summary>
        Calendari orientatiu · {weeks.length} setmanes de {plan.saved ? 'fins a ' : ''}5 hores
      </summary>
      <div className="ac-stack">
        <p>
          <strong>{duration(plan.total)} en total.</strong> Reserva 1 h per situar-te i fer la diagnosi,{' '}
          {study > 0 && duration(study) + ' per a les missions, '}10 h per als reptes, 8 h per al repàs i 5 h
          per als dos simulacres i la revisió.
          {study === 0 && ' Has convalidat tots els blocs de les missions.'} Pots dedicar part del repàs a
          ampliar la diagnosi i fins a 2 h al reforç de nivell 2.
        </p>
        <ol className="ac-steps">
          {weeks.map(([title, main, review], i) => (
            <li key={i}>
              <div>
                <strong>
                  Setmana {i + 1} · {duration(main + review)}
                </strong>
                {review ? ' en total, amb ' + duration(review) + ' de repàs' : ''}
                {title && <p>{title}</p>}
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
  const plan = useItinerary();
  const n = plan.covered.size;
  const diagnosed = DIAGNOSIS.filter((task) => b.work[diagnosticKey(task)]?.checked).length;
  const extra = nextExtendedCheck(b);
  const last = MISSIONS[b.selections['last-mission']?.[0]];
  const unfinished = last && !plan.covered.has(last.id) ? last : undefined;
  const welcome = !b.active && !b.selections.skip?.[0] && diagnosed < DIAGNOSIS.length && !n && !last;
  const ready = useReadyDistrict(plan);
  const allDone = n === MISSIONS.length && !ready;
  const nextExam = ['A', 'B'].find(
    (form) => !b.history.some((h) => h.form === form && Object.values(h.saved).some(filled)),
  );
  function mainAction() {
    if (b.active) return { to: '/exam', label: 'Ves al simulacre' };
    if (welcome)
      return { to: '/placement', label: diagnosed ? 'Continua la diagnosi' : 'Comença la diagnosi' };
    if (unfinished) return { to: missionLink(unfinished), label: 'Reprèn la missió ' + unfinished.code };
    if (ready) return { to: '/boss/' + ready.id, label: 'Comença el repte' };
    if (allDone) return { to: '/exam', label: 'Prepara els simulacres' };
    const minutes = PLAN_MINUTES[b.selections.minutes?.[0]] ?? 20;
    return { to: suggest(b, minutes)[0].to, label: n ? 'Continua el curs' : 'Comença a practicar' };
  }
  const action = mainAction();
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
          <p>
            {welcome
              ? 'Demostra què ja domines amb 15 activitats. Cada encert convalida un bloc i escurça el curs.'
              : 'Cinc equips necessiten la teva ajuda per obrir els serveis digitals d’Alertópolis.'}
          </p>
          <div className="ac-actions">
            <Link className="ac-btn" to={action.to}>
              {action.label} <span aria-hidden="true">→</span>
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
            <b>{duration(plan.total)}</b> de preparació
          </span>
          <span>
            <b>{n} / 19</b> missions{plan.saved ? ' cobertes' : ''}
          </span>
          <span>
            <b>{DISTRICTS.filter((d) => bosses[d.id] >= 80).length} / 5</b> reptes
          </span>
        </div>
      </section>
      {!b.active && (plan.passed.size > 0 || !welcome) && (
        <div className="ac-note ac-spread">
          <div>
            <strong>
              {plan.credits.size} {plan.credits.size === 1 ? 'bloc convalidat' : 'blocs convalidats'}
            </strong>
            <p className="ac-small">
              {plan.saved
                ? duration(plan.saved) + ' d’estalvi · ' + plan.weeks + ' setmanes de fins a 5 h'
                : 'Cada encert redueix el temps de preparació.'}
            </p>
          </div>
          <div className="ac-actions">
            {!!plan.passed.size && (
              <Link className="ac-link" to="/actic/diagnosi?resum=1">
                Revisa les convalidacions
              </Link>
            )}
            {diagnosed < DIAGNOSIS.length && !welcome && (
              <Link className="ac-link" to="/placement">
                Reprèn la diagnosi
              </Link>
            )}
            {extra && (
              <Link className="ac-link" to={diagnosticFor(extra.indicator).to}>
                Amplia la diagnosi
              </Link>
            )}
            <Link className="ac-link" to="/actic/convalida">
              Proves de convalidació
            </Link>
          </div>
        </div>
      )}
      {!b.active && ready && (
        <section className="ac-card ac-stack" data-area={ready.num}>
          <p className="ac-label">
            Missions{' '}
            {MISSIONS.filter((m) => m.sectionId === ready.id).every((m) => lessons[m.id])
              ? 'completades'
              : 'cobertes'}{' '}
            · {ready.name}
          </p>
          <h2>{ready.challenge}</h2>
          <p>
            Ja pots combinar el que has après al districte. Reserva dues hores per al repte o fes una fase
            cada vegada.
          </p>
          <Link className="ac-btn" to={'/boss/' + ready.id}>
            Ves al repte
          </Link>
        </section>
      )}
      {!b.active && allDone && (
        <section className="ac-card ac-stack ac-success">
          <h2>
            {MISSIONS.every((m) => lessons[m.id])
              ? 'Has completat les 19 missions i els 5 reptes'
              : 'Has cobert les 19 missions i superat els 5 reptes'}
          </h2>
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
            const done = list.filter((m) => plan.covered.has(m.id)).length;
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
                    {done} / {list.length} missions{plan.saved ? ' cobertes' : ''} ·{' '}
                    {duration(list.reduce((t, m) => t + plan.missions[m.id], 120))} amb el repte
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
  const plan = useItinerary();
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
      <TestLink id={d.id} />
      <ol className="ac-stack">
        {MISSIONS.filter((m) => m.sectionId === id).map((m) => {
          const all = m.aims.flatMap((a) => a.outcomes);
          const credited = m.aims.filter((a) => plan.credits.has(a.code)).length;
          const solved = m.aims.reduce((sum, a) => sum + independent(b, a), 0);
          return (
            <li key={m.id}>
              <Link to={missionLink(m)} className="ac-card ac-stack ac-row">
                <p className="ac-label">
                  Missió {m.code} · {plan.missions[m.id] ? duration(plan.missions[m.id]) : 'Convalidada'}
                </p>
                <h2>
                  {m.title} <span aria-hidden="true">→</span>
                </h2>
                <p>{m.goal}</p>
                <span className="ac-small">
                  {lessons[m.id] ? 'Missió completada · ' : plan.covered.has(m.id) ? 'Missió coberta · ' : ''}
                  {credited > 0 &&
                    credited + (credited === 1 ? ' bloc convalidat · ' : ' blocs convalidats · ')}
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
