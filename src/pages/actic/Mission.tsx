import { lazy, Suspense, useState, useEffect, useLayoutEffect, useRef } from 'react';
import { Link, useLocation, useNavigate, useParams } from 'react-router-dom';
import { districtFor, findMission, type Mission, MISSIONS, SYLLABUS } from '../../data/actic/curriculum';
import { duration, allocation } from '../../data/actic/calendar';
import {
  accomplished,
  independent,
  independentLink,
  missionLink,
  selectVariant,
  useBook,
  withPick,
  write,
} from '../../lib/actic/progress';
import { PILOT, steps } from '../../lib/actic/reservations';
import { useStore } from '../../lib/store';
import { blockMinutes, diagnosticFor, openCheck, startBlock } from '../../lib/actic/credits';
import { CreditToggle, useItinerary } from './Credits';
import { TestLink } from './Validation';
import Practice from './Practice';
import Reservations from './Reservations';

const Simulator = lazy(() => import('./Simulator'));
const Materials = lazy(() => import('./Materials'));
const modes = ['demo', 'guide', 'solo'] as const;
export default function MissionPage() {
  const { id } = useParams();
  const m = findMission(id || '');
  if (!m)
    return (
      <div>
        <h1>Missió desconeguda</h1>
        <Link className="ac-link" to="/">
          Torna al mapa
        </Link>
      </div>
    );
  return <Lesson key={m.id} m={m} />;
}

function Experiment({ m, expanded }: { m: Mission; expanded: boolean }) {
  const [open, setOpen] = useState(expanded);
  return (
    <details className="ac-experiment" open={open} onToggle={(e) => setOpen(e.currentTarget.open)}>
      <summary>Simulador de la missió · {m.simulation}</summary>
      {open && (
        <Suspense fallback={<p role="status">Obrint el simulador…</p>}>
          <Simulator m={m} />
        </Suspense>
      )}
    </details>
  );
}

function Lesson({ m }: { m: Mission }) {
  const b = useBook();
  const plan = useItinerary();
  const [files, setFiles] = useState(false);
  const district = districtFor(m.sectionId)!;
  const { search, pathname } = useLocation();
  const navigate = useNavigate();
  const params = new URLSearchParams(search);
  const resume = b.selections['resume-' + m.id] ?? [0, 0];
  // Choose the starting block on entry. Grading the last case must leave its feedback visible.
  const [start] = useState(() => startBlock(plan, m, resume[0]));
  const target = params.get('objectiu');
  const ai = target
    ? Math.max(
        0,
        m.aims.findIndex((a) => a.code === target),
      )
    : start;
  const a = m.aims[ai] ?? m.aims[0];
  const mode = modes.findIndex((p) => params.get('pas') === p);
  const phase =
    mode >= 0
      ? mode
      : pathname.startsWith('/quiz/')
        ? 2
        : target || ai !== resume[0]
          ? 0
          : modes[resume[1]]
            ? resume[1]
            : 0;
  const head = useRef<HTMLHeadingElement>(null);
  const completed = accomplished(b, m);
  const done = useStore((s) => s.lessons[m.id]);
  const go = (n: number) =>
    navigate(n === 2 ? independentLink(b, m, a.code) : missionLink(m, a.code, modes[n]));
  const diagnostic = diagnosticFor(a.code);
  const open = openCheck(b, a.code);
  const retry = open && open.key !== diagnostic.key;
  const credited = plan.credits.has(a.code);
  const planned = plan.missions[m.id];
  const minutes = allocation(m.id, planned);
  const previous = useRef(search);
  useEffect(() => {
    if (previous.current !== search) {
      head.current?.focus();
      previous.current = search;
    }
  }, [search]);
  useLayoutEffect(() => {
    const request = new URLSearchParams(search).get('cas');
    const index = MISSIONS.indexOf(m);
    write((book) => {
      let next = phase === 2 ? selectVariant(book, a.code, request) : book;
      const saved = book.selections['resume-' + m.id];
      if (saved?.[0] !== ai || saved?.[1] !== phase) next = withPick(next, 'resume-' + m.id, [ai, phase]);
      if (book.selections['last-mission']?.[0] !== index) next = withPick(next, 'last-mission', [index]);
      return next;
    });
  }, [m, ai, a.code, phase, search]);
  useEffect(() => {
    if (completed && !done) useStore.getState().completeLesson(m.id);
  }, [completed, done, m.id]);
  return (
    <article className="ac-stack ac-page" data-area={district.num}>
      <Link className="ac-link ac-small" to={'/section/' + district.id}>
        ← {district.name}
      </Link>
      <div>
        <p className="ac-label">
          Missió {m.code} · {planned ? duration(planned) : 'Convalidada'}
          {planned < m.minutes && ' · Estalvi de ' + duration(m.minutes - planned)}
        </p>
        <h1>{m.title}</h1>
      </div>
      <div className="ac-brief">
        <div className="ac-avatar" aria-hidden="true">
          {district.person[0]}
        </div>
        <div>
          <p className="ac-small">
            {district.person} · {district.role}
          </p>
          <p>{m.goal}</p>
        </div>
      </div>
      <TestLink id={m.id} />
      <details className="ac-card">
        <summary>
          Objectius de la missió · {m.aims.filter((item) => !plan.pending.has(item.code)).length} /{' '}
          {m.aims.length} blocs
        </summary>
        <p className="ac-small">
          {planned ? (
            <>
              {minutes[0]} min de demostració · {minutes[1]} min de pràctica guiada · {minutes[2]} min de
              treball autònom
            </>
          ) : (
            'Pots repassar qualsevol bloc de manera voluntària.'
          )}
        </p>
        <ol className="ac-stack">
          {m.aims.map((item) => (
            <li key={item.code}>
              <Link
                className="ac-link"
                aria-current={a === item ? 'step' : undefined}
                to={missionLink(m, item.code, 'demo')}
              >
                {item.code} · {item.title}
              </Link>
              <span className="ac-small">
                {' '}
                · {plan.credits.has(item.code) && 'Convalidat · '}
                {independent(b, item)}/{item.outcomes.length} amb autonomia
              </span>
            </li>
          ))}
        </ol>
      </details>
      <section className="ac-card ac-stack ac-work" aria-labelledby="block">
        <div>
          <p className="ac-label">
            Bloc {m.aims.indexOf(a) + 1} de {m.aims.length} · {a.code}
          </p>
          <h2 tabIndex={-1} ref={head} id="block">
            {a.title}
          </h2>
        </div>
        {plan.passed.has(a.code) ? (
          <div className="ac-note ac-spread">
            <div role="status">
              <strong>
                {credited ? 'Bloc convalidat' : 'Bloc inclòs al pla'} · {duration(blockMinutes[a.code])}
              </strong>
              {credited && (
                <p className="ac-small">Pots practicar-lo quan vulguis. El temps ja s’ha descomptat.</p>
              )}
            </div>
            <CreditToggle code={a.code} active={credited} />
          </div>
        ) : (
          open && (
            <p className="ac-small">
              <Link to={diagnostic.to + (retry ? '&intent=2' : '')} className="ac-link">
                {retry
                  ? 'Torna a provar de convalidar aquest bloc amb una altra pregunta'
                  : 'Comprova si pots convalidar aquest bloc'}
              </Link>{' '}
              · {duration(blockMinutes[a.code])}
            </p>
          )
        )}
        <nav className="ac-segment no-print" aria-label="Passos de la missió">
          {steps.map((s, i) => (
            <Link
              key={s}
              aria-current={i === phase ? 'step' : undefined}
              to={missionLink(m, a.code, modes[i])}
            >
              {i + 1}. {s}
            </Link>
          ))}
        </nav>
        <Experiment
          m={m}
          key={a.code + '-' + phase}
          expanded={phase === 0 && m.aims[0] === a && a.code !== PILOT}
        />
        {a.code === PILOT ? (
          <Reservations key={phase} mission={m} phase={phase} go={go} />
        ) : (
          <Practice key={m.id} m={m} a={a} phase={phase} go={go} />
        )}
        <details>
          <summary>Criteris i font del bloc</summary>
          <ol className="ac-steps">
            {a.outcomes.map((o) => (
              <li key={o.key}>
                {o.action}
                {o.ai ? ' · IA' : ''}
              </li>
            ))}
          </ol>
          <a className="ac-link ac-small" href={SYLLABUS + '#page=' + a.page}>
            Currículum ACTIC 2026 · Nivell 3, pàgina {a.page}
          </a>
        </details>
      </section>
      <details
        className="ac-card"
        onToggle={(e) => {
          if (e.currentTarget.open) setFiles(true);
        }}
      >
        <summary>Fitxers de pràctica opcionals</summary>
        {files && (
          <Suspense fallback={<p role="status">Preparant els fitxers…</p>}>
            <Materials m={m} />
          </Suspense>
        )}
      </details>
      {(done || plan.covered.has(m.id)) && (
        <p role="status" className="ac-note ac-success">
          {done ? 'Missió completada.' : 'Missió coberta amb convalidacions.'} Pots repetir qualsevol bloc o
          començar el repte del districte.
        </p>
      )}
      <div className="ac-actions">
        <Link className="ac-link" to={'/section/' + m.sectionId}>
          Totes les missions
        </Link>
        <Link className="ac-link" to={'/boss/' + m.sectionId}>
          Repte del districte →
        </Link>
      </div>
    </article>
  );
}
