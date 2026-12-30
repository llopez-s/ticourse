import { useRef, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { DISTRICTS, missionFor } from '../../data/actic/curriculum';
import { DIAGNOSIS } from '../../data/actic/diagnosis';
import { EXTENDED_DIAGNOSIS } from '../../data/actic/extendedDiagnosis';
import {
  blankWork,
  missionLink,
  pick,
  register,
  setWork,
  useBook,
  withPick,
  write,
} from '../../lib/actic/progress';
import { emptyAnswer, fraction, NAMES, readyToValidate } from '../../lib/actic/assessment';
import { suggest } from '../../lib/actic/plan';
import { duration } from '../../data/actic/calendar';
import {
  blockMinutes,
  checksFor,
  diagnosticFor,
  diagnosticKey,
  EXTRA_POSITION,
  nextExtendedCheck,
  type Itinerary,
} from '../../lib/actic/credits';
import { useItinerary, useReadyDistrict, CreditSummary, CreditToggle } from './Credits';
import Controls, { Solution } from './Controls';

function Recommendation({ plan, extendTo }: { plan: Itinerary; extendTo?: string }) {
  const b = useBook();
  const ready = useReadyDistrict(plan);
  const suggestion = suggest(b, 20)[0];
  const next =
    ready && suggestion.priority >= 3
      ? {
          to: '/boss/' + ready.id,
          title: ready.challenge,
          why: 'Ja tens cobertes les missions del districte. Aplica el que saps al repte.',
        }
      : suggestion;
  return (
    <div className="ac-note ac-stack">
      <p>{next.why}</p>
      <div className="ac-actions">
        <Link to={next.to} onClick={() => pick('skip', 1)} className="ac-btn">
          {next.title} →
        </Link>
        {extendTo && (
          <Link className="ac-btn ac-soft" to={extendTo}>
            Amplia la diagnosi
          </Link>
        )}
      </div>
      {extendTo && (
        <p className="ac-small">
          Pots demostrar altres blocs amb 55 activitats opcionals. Tria les que t’interessin.
        </p>
      )}
    </div>
  );
}

function groupByDistrict(questions: typeof DIAGNOSIS) {
  return DISTRICTS.map((district) => ({
    district,
    area: questions
      .map((_, j) => j)
      .filter((j) => missionFor(questions[j].indicator).sectionId === district.id),
  }));
}
const initialGroups = groupByDistrict(DIAGNOSIS);
const extendedGroups = groupByDistrict(EXTENDED_DIAGNOSIS);
const title = (code: string) => missionFor(code).aims.find((a) => a.code === code)?.title;

export default function Diagnosis({ extended = false }: { extended?: boolean }) {
  const b = useBook();
  const plan = useItinerary();
  const ref = useRef<HTMLHeadingElement>(null);
  const [params, setParams] = useSearchParams();
  const [retry, setRetry] = useState(params.get('intent') === '2' ? params.get('bloc') : null);
  const questions = extended ? EXTENDED_DIAGNOSIS : DIAGNOSIS;
  const total = questions.length;
  const position = extended ? EXTRA_POSITION : 'diagnosis';
  const requested = questions.findIndex((q) => q.indicator === params.get('bloc'));
  const i =
    params.get('resum') === '1'
      ? total
      : requested >= 0
        ? requested
        : Math.min(b.selections[position]?.[0] ?? 0, total);
  const move = (j: number, focus = true) => {
    pick(position, j);
    if (params.size) setParams({}, { replace: true });
    if (focus) requestAnimationFrame(() => ref.current?.focus());
  };
  const reviewed = (j: number) => !!questions[j] && !!b.work[diagnosticKey(questions[j])]?.checked;
  const done = questions.filter((_, j) => reviewed(j)).length;
  // After a miss, a second question on the same block. Once started, it stays.
  const checks = questions[i] ? checksFor(questions[i].indicator) : [];
  const second =
    reviewed(i) && (retry === questions[i]?.indicator || !!b.work[checks[1]?.key]) ? checks[1] : undefined;
  const { task, key } = second ?? checks[0] ?? { task: undefined, key: '' };
  const current = b.work[key] ?? blankWork();
  const mission = task && missionFor(task.indicator);
  const district = DISTRICTS.find((d) => d.id === mission?.sectionId);
  const groups = extended ? extendedGroups : initialGroups;
  const extra = nextExtendedCheck(b);
  const extendTo = !extended && extra ? diagnosticFor(extra.indicator).to : undefined;
  const pause = () => write((prev) => withPick(withPick(prev, position, [i]), 'skip', [1]));
  const save = (answer: typeof current.answer) =>
    write((prev) => {
      const draft = prev.work[key] ?? blankWork();
      if (draft.checked) return prev;
      const updated = setWork(prev, key, { ...draft, answer });
      return prev.selections[position]?.[0] === i ? updated : withPick(updated, position, [i]);
    });
  return (
    <div className="ac-stack ac-page">
      <Link className="ac-link ac-small" to="/">
        ← Mapa del curs
      </Link>
      <div>
        <p className="ac-label">
          {extended ? 'Repàs opcional · 55 blocs més' : 'Acollida · 1 h amb la revisió'}
        </p>
        <h1>{extended ? 'Diagnosi ampliada' : 'Diagnosi inicial'}</h1>
      </div>
      <p>
        {extended
          ? 'Tria els blocs que ja domines o segueix l’ordre proposat.'
          : 'Resol tres situacions de cada districte.'}{' '}
        Cada encert complet convalida el bloc avaluat i n’estalvia el temps. Pots ometre activitats i
        reprendre-les. Un cop comprovada, la resposta queda tancada. Si falles, tens una segona pregunta
        diferent.
      </p>
      <div className="ac-spread">
        <strong>
          {done} / {total} revisades
        </strong>
        <Link to="/" className="ac-link" onClick={pause}>
          Deixa la diagnosi per a més tard
        </Link>
      </div>
      {extended && (
        <label>
          <span className="ac-label">Tria un bloc</span>
          <select
            value={task?.indicator ?? ''}
            onChange={(event) => {
              const j = questions.findIndex((q) => q.indicator === event.target.value);
              move(j < 0 ? total : j, false);
            }}
          >
            <option value="">Resum de l’ampliació</option>
            {groups.map(({ district: d, area }) => (
              <optgroup key={d.id} label={d.name}>
                {area.map((j) => {
                  const { indicator: code } = questions[j];
                  return (
                    <option key={code} value={code}>
                      {code} · {plan.credits.has(code) ? 'Convalidat · ' : reviewed(j) ? 'Revisat · ' : ''}
                      {title(code)}
                    </option>
                  );
                })}
              </optgroup>
            ))}
          </select>
        </label>
      )}
      {task ? (
        <section className="ac-card ac-stack">
          <p className="ac-label">
            {i + 1} / {total} · {district?.name} · {NAMES[task.kind]}
            {second && ' · Segona oportunitat'}
          </p>
          <p className="ac-small">
            {task.indicator} · {title(task.indicator)} · {duration(blockMinutes[task.indicator])}
          </p>
          <h2 tabIndex={-1} ref={ref}>
            {task.prompt}
          </h2>
          {!current.checked ? (
            <Controls key={key} seed={key} task={task} answer={current.answer} change={save} />
          ) : (
            <>
              <p className={current.solved ? 'ac-ok' : 'ac-warn'}>
                {current.solved ? 'Ho tens.' : 'Val la pena practicar aquest pas.'}
              </p>
              {plan.passed.has(task.indicator) && (
                <div className="ac-note ac-success">
                  <div role="status">
                    <strong>
                      {plan.credits.has(task.indicator) ? 'Bloc convalidat' : 'Bloc inclòs al pla'} ·{' '}
                      {duration(blockMinutes[task.indicator])}
                    </strong>
                    <p>Durada prevista del curs · {duration(plan.total)}</p>
                  </div>
                  <CreditToggle code={task.indicator} active={plan.credits.has(task.indicator)} />
                </div>
              )}
              <Solution task={task} answer={current.answer} />
              <div className="ac-actions">
                {!second && !plan.passed.has(task.indicator) && (
                  <button
                    type="button"
                    className="ac-btn ac-soft"
                    onClick={() => {
                      setRetry(task.indicator);
                      requestAnimationFrame(() => ref.current?.focus());
                    }}
                  >
                    Prova una altra pregunta
                  </button>
                )}
                <Link className="ac-link" to={missionLink(mission, task.indicator, 'guide')}>
                  Practica aquest objectiu
                </Link>
              </div>
            </>
          )}
          <div className="ac-actions">
            {!current.checked && (
              <button
                type="button"
                className="ac-btn"
                disabled={!readyToValidate(task, current.answer)}
                onClick={() => {
                  write((prev) => {
                    const draft = prev.work[key];
                    if (!draft || draft.checked || !readyToValidate(task, draft.answer)) return prev;
                    const score = fraction(task, draft.answer);
                    const marked = setWork(prev, key, {
                      ...draft,
                      solved: score === 1,
                      checked: true,
                      checks: 1,
                    });
                    return register(marked, [
                      {
                        source: 'diagnosis',
                        activity: key,
                        code: task.indicator,
                        score,
                        helped: draft.helped,
                      },
                    ]);
                  });
                  ref.current?.focus();
                }}
              >
                Comprova la resposta
              </button>
            )}
            <button
              type="button"
              className={'ac-btn ' + (current.checked ? '' : 'ac-soft')}
              onClick={() => move(i + 1)}
            >
              {current.checked
                ? i === total - 1
                  ? 'Veure el resum'
                  : 'Següent →'
                : 'Omet aquesta activitat'}
            </button>
            {!current.checked && current.answer.picks.length > 0 && (
              <button type="button" className="ac-link" onClick={() => save(emptyAnswer())}>
                Neteja
              </button>
            )}
          </div>
        </section>
      ) : (
        <section className="ac-card ac-stack">
          <h2 tabIndex={-1} ref={ref}>
            La teva orientació
          </h2>
          <CreditSummary plan={plan} manage />
          <Recommendation plan={plan} extendTo={extendTo} />
          <h3>{extended ? 'Resultats de l’ampliació' : 'Resultats de la diagnosi inicial'}</h3>
          {groups.map(({ district: d, area }) => {
            const n = area.filter(reviewed).length;
            const hits = area.filter((j) => plan.origins.get(questions[j].indicator) === 'diagnosis').length;
            return (
              <p key={d.id}>
                <Link to={'/section/' + d.id} className="ac-link">
                  {d.name}
                </Link>{' '}
                · {n ? hits + ' de ' + n + ' resoltes del tot' : 'Encara sense dades'}
                {n < area.length
                  ? ' · ' + (area.length - n) + (area.length - n === 1 ? ' pendent' : ' pendents')
                  : ''}
              </p>
            );
          })}
          {done < total && (
            <button
              type="button"
              className="ac-link"
              onClick={() => move(questions.findIndex((_, j) => !reviewed(j)))}
            >
              Recupera una activitat pendent
            </button>
          )}
        </section>
      )}
      <div className="ac-actions ac-times" role="group" aria-label="Activitats de la diagnosi">
        {!extended &&
          questions.map((question, j) => (
            <button
              type="button"
              key={j}
              aria-pressed={i === j}
              aria-label={
                'Activitat ' +
                (j + 1) +
                (plan.credits.has(question.indicator)
                  ? ', bloc convalidat'
                  : reviewed(j)
                    ? ', revisada'
                    : ', pendent')
              }
              onClick={() => move(j)}
            >
              {j + 1}
              {plan.credits.has(question.indicator) ? ' ✓' : reviewed(j) ? ' ·' : ''}
            </button>
          ))}
        <button type="button" aria-pressed={i === total} onClick={() => move(total)}>
          Resum
        </button>
      </div>
      <div className="ac-note ac-stack">
        {extended ? (
          <Link className="ac-link" to="/actic/diagnosi">
            Torna a la diagnosi inicial
          </Link>
        ) : extendTo ? (
          task && (
            <>
              <p>
                Ja domines altres continguts? Pots triar entre 55 activitats opcionals durant el temps de
                repàs.
              </p>
              <Link className="ac-btn ac-soft" to={extendTo}>
                Amplia la diagnosi
              </Link>
            </>
          )
        ) : (
          <Link className="ac-link" to="/actic/diagnosi-ampliada?resum=1">
            Consulta els resultats de l’ampliació
          </Link>
        )}
        <Link className="ac-link" to="/actic/convalida">
          Convalida missions o districtes sencers amb una prova
        </Link>
        <p className="ac-small">
          Les convalidacions redueixen el temps de les missions. Es mantenen els reptes, el repàs i els
          simulacres.
        </p>
      </div>
    </div>
  );
}
