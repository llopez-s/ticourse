import { useMemo, useRef, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { DISTRICTS, MISSIONS, districtFor, findMission, missionFor } from '../../data/actic/curriculum';
import { duration } from '../../data/actic/calendar';
import { emptyAnswer, readyToValidate, type Answer } from '../../lib/actic/assessment';
import { checksFor, type Scope } from '../../lib/actic/credits';
import { blankWork, missionLink, setWork, useBook, write } from '../../lib/actic/progress';
import { startTest, submitTest, testStatus, type Question } from '../../lib/actic/validation';
import Controls, { Solution } from './Controls';
import { useItinerary } from './Credits';

type Status = NonNullable<ReturnType<typeof testStatus>>;
export const testLink = (id: string) => '/actic/convalida/' + id;
const questions = (n: number) => n + (n === 1 ? ' pregunta' : ' preguntes');
const needed = (s: Scope) => Math.ceil((s.size * 4) / 5);
const title = (code: string) => missionFor(code).aims.find((a) => a.code === code)!.title;

/** Entry point shown on a mission or a district while its test is available. */
export function TestLink({ id }: { id: string }) {
  const b = useBook();
  const status = useMemo(() => testStatus(b, id), [b, id]);
  if (status?.state !== 'ready' && status?.state !== 'active') return null;
  const what = districtFor(id) ? 'el districte' : 'la missió';
  return (
    <p>
      <Link className="ac-link" to={testLink(id)}>
        {status.state === 'active' ? 'Reprèn la prova per convalidar ' + what : 'Convalida ' + what}
      </Link>{' '}
      <span className="ac-small">· {questions(status.questions.length)}</span>
    </p>
  );
}

function label({ state, questions: open, scope }: Status) {
  if (state === 'done') return 'Convalidat';
  if (state === 'active') return 'Prova començada';
  if (state === 'locked') return 'Sense prou preguntes noves';
  return questions(open.length) + ' · ' + needed(scope) + ' de ' + scope.size + ' blocs per superar-la';
}

function Row({ status, name }: { status: Status; name: string }) {
  return (
    <div className="ac-spread">
      <Link className="ac-link" to={testLink(status.scope.id)}>
        {name}
      </Link>
      <span className="ac-small">{label(status)}</span>
    </div>
  );
}

export function ValidationIndex() {
  const b = useBook();
  const all = useMemo(
    () => new Map([...DISTRICTS, ...MISSIONS].map(({ id }) => [id as string, testStatus(b, id)!])),
    [b],
  );
  return (
    <div className="ac-stack ac-page">
      <Link className="ac-link ac-small" to="/">
        ← Mapa del curs
      </Link>
      <h1>Proves de convalidació</h1>
      <p>
        Demostra el que ja saps i estalvia’t les missions que domines. Amb un 80 % de blocs encertats convalides
        tota la missió o tot el districte.
      </p>
      {DISTRICTS.map((d) => (
        <section key={d.id} className="ac-card ac-stack" data-area={d.num} aria-labelledby={'prova-' + d.id}>
          <h2 id={'prova-' + d.id}>{d.name}</h2>
          <Row status={all.get(d.id)!} name="Tot el districte" />
          <hr />
          {MISSIONS.filter((m) => m.sectionId === d.id).map((m) => (
            <Row key={m.id} status={all.get(m.id)!} name={m.code + ' · ' + m.title} />
          ))}
        </section>
      ))}
      <p className="ac-small">
        També convalides els blocs que resols a la{' '}
        <Link className="ac-link" to="/actic/diagnosi">
          diagnosi
        </Link>
        , en un simulacre o en el primer intent d’un repte.
      </p>
    </div>
  );
}

function Runner({ status }: { status: Status }) {
  const b = useBook();
  const { id } = status.scope;
  const open = status.questions;
  const answered = ({ key, task }: Question) => readyToValidate(task, b.work[key]?.answer ?? emptyAnswer());
  const [at, setAt] = useState(() =>
    Math.max(
      0,
      open.findIndex((q) => !answered(q)),
    ),
  );
  const head = useRef<HTMLHeadingElement>(null);
  const i = Math.min(at, open.length - 1);
  const question = open[i];
  const blank = open.filter((q) => !answered(q)).length;
  const go = (index: number) => {
    setAt(index);
    requestAnimationFrame(() => head.current?.focus());
  };
  const submit = () => write((prev) => submitTest(prev, id));
  // Every question may have been answered from the diagnostic in the meantime.
  if (!question)
    return (
      <button type="button" className="ac-btn" onClick={submit}>
        Mostra el resultat
      </button>
    );
  const { key, task } = question;
  const save = (answer: Answer) =>
    write((prev) => {
      const draft = prev.work[key] ?? blankWork();
      return draft.checked ? prev : setWork(prev, key, { ...draft, answer });
    });
  const last = i === open.length - 1;
  return (
    <>
      <section className="ac-card ac-stack">
        <p className="ac-label">
          Pregunta {i + 1} de {open.length} · {task.indicator} · {title(task.indicator)}
        </p>
        <h2 tabIndex={-1} ref={head}>
          {task.prompt}
        </h2>
        <Controls key={key} seed={key} task={task} answer={b.work[key]?.answer ?? emptyAnswer()} change={save} />
        <div className="ac-actions">
          {i > 0 && (
            <button type="button" className="ac-btn ac-soft" onClick={() => go(i - 1)}>
              ← Anterior
            </button>
          )}
          {!last && (
            <button type="button" className="ac-btn" onClick={() => go(i + 1)}>
              Següent →
            </button>
          )}
          {(last || !blank) && (
            <button
              type="button"
              className={'ac-btn' + (last ? '' : ' ac-soft')}
              disabled={blank === open.length}
              onClick={submit}
            >
              Corregeix la prova
            </button>
          )}
        </div>
        {last && blank > 0 && (
          <p className="ac-small" role="status">
            {blank === open.length
              ? 'Contesta almenys una pregunta per corregir la prova.'
              : questions(blank) +
                ' en blanc. Compten com a error, però les podràs contestar en un altre intent.'}
          </p>
        )}
      </section>
      <div className="ac-actions ac-times" role="group" aria-label="Preguntes de la prova">
        {open.map((q, j) => (
          <button
            type="button"
            key={q.key}
            aria-pressed={i === j}
            aria-label={'Pregunta ' + (j + 1) + (answered(q) ? ', contestada' : ', en blanc')}
            onClick={() => go(j)}
          >
            {j + 1}
            {answered(q) ? ' ·' : ''}
          </button>
        ))}
      </div>
    </>
  );
}

function Results({ status }: { status: Status }) {
  const b = useBook();
  const plan = useItinerary();
  const last = status.last!;
  const solved = (code: string) => !!plan.origins.get(code) && plan.origins.get(code) !== 'test';
  const hits = last.slots.filter(({ code }) => solved(code)).length;
  const done = status.state === 'done';
  return (
    <section className="ac-card ac-stack">
      <div className={'ac-note ' + (done ? 'ac-success' : 'ac-retry')} role="status">
        <h2>
          {hits} de {last.slots.length} blocs · {done ? 'Convalidat' : 'Encara no'}
        </h2>
        <p>
          {done
            ? 'Durada prevista del curs · ' + duration(plan.total) + '.'
            : 'Calen ' + needed(status.scope) + ' blocs per convalidar-ho tot. Els que has encertat queden convalidats.'}
          {done && hits < last.slots.length && ' Els blocs que has fallat surten al pla per repassar-los.'}
        </p>
      </div>
      {last.slots.map(({ code, question }) => {
        const check = question ? checksFor(code)[question - 1] : undefined;
        const work = check && b.work[check.key];
        const ok = solved(code);
        return (
          <div key={code} className="ac-stack ac-part">
            <div className="ac-spread">
              <strong className={ok ? 'ac-ok' : 'ac-warn'}>
                {ok ? '✓' : 'Revisa'} · {code} · {title(code)}
              </strong>
              {!ok && (
                <Link className="ac-link ac-small" to={missionLink(missionFor(code), code, 'guide')}>
                  Practica aquest bloc
                </Link>
              )}
            </div>
            {!check && (
              <p className="ac-small">
                {ok ? 'Ja l’havies demostrat.' : 'Ja has contestat les dues preguntes d’aquest bloc.'}
              </p>
            )}
            {check && !work?.checked && <p className="ac-small">En blanc.</p>}
            {check && work?.checked && (
              <details>
                <summary>{check.task.prompt}</summary>
                <Solution task={check.task} answer={work.answer} />
              </details>
            )}
          </div>
        );
      })}
    </section>
  );
}

export default function Validation() {
  const { id = '' } = useParams();
  const b = useBook();
  const status = useMemo(() => testStatus(b, id), [b, id]);
  if (!status) return <ValidationIndex />;
  const { scope, state, last } = status;
  const district = districtFor(id);
  const mission = district ? undefined : findMission(id);
  const back = district ? '/section/' + id : '/learn/' + id;
  const known = status.hits;
  return (
    <div
      className="ac-stack ac-page"
      key={id}
      data-area={(district ?? districtFor(mission?.sectionId ?? ''))?.num}
    >
      <Link className="ac-link ac-small" to={back}>
        ← {district ? district.name : mission?.title}
      </Link>
      <div>
        <p className="ac-label">Prova de convalidació · {district ? 'Districte' : 'Missió ' + mission?.code}</p>
        <h1>{district ? district.name : mission?.title}</h1>
      </div>
      {state === 'active' ? (
        <>
          <p>La prova es corregeix al final. Pots sortir i reprendre-la quan vulguis.</p>
          <Runner status={status} />
        </>
      ) : (
        <>
          {last && <Results status={status} />}
          {state === 'done' && !last && (
            <p className="ac-note ac-success">Ja ho tens tot convalidat. No cal fer aquesta prova.</p>
          )}
          {state === 'locked' && (
            <p className="ac-note">
              No queden prou preguntes noves per arribar al 80 %. Resol el cas autònom dels blocs pendents per
              completar {district ? 'les missions' : 'la missió'}.
            </p>
          )}
          {state === 'ready' && (
            <section className="ac-card ac-stack">
              <h2>
                {last ? 'Un altre intent' : 'Abans de començar'} · {questions(status.questions.length)}
              </h2>
              <ul className="ac-bullets">
                <li>
                  Cal demostrar {needed(scope)} de {scope.size} blocs.
                  {known > 0 && ' Ja en tens ' + known + ' i no es tornen a preguntar.'}
                </li>
                <li>Una resposta parcial no compta com a encert. No hi ha límit de temps.</li>
                <li>Cada pregunta només es pot contestar un cop.</li>
                {district && <li>Els blocs surten de totes les missions del districte.</li>}
              </ul>
              <div className="ac-actions">
                <button type="button" className="ac-btn" onClick={() => write((prev) => startTest(prev, id))}>
                  {last ? 'Torna-ho a provar' : 'Comença la prova'}
                </button>
              </div>
            </section>
          )}
        </>
      )}
      <div className="ac-actions">
        <Link className="ac-link" to="/actic/convalida">
          Totes les proves de convalidació
        </Link>
        <Link className="ac-link" to="/">
          Torna al mapa
        </Link>
      </div>
      <p className="ac-small">
        La convalidació no dona XP. Els reptes, el repàs i els simulacres es mantenen.
      </p>
    </div>
  );
}
