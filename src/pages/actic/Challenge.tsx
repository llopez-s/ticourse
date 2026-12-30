import { useRef } from 'react';
import { Link, useParams } from 'react-router-dom';
import { districtFor, missionFor } from '../../data/actic/curriculum';
import { CHALLENGES, PHASES, TIMES } from '../../data/actic/challenges';
import {
  blankWork,
  useBook,
  setWork,
  write,
  register,
  missionLink,
  pick,
  pickAt,
  withPick,
} from '../../lib/actic/progress';
import { useStore } from '../../lib/store';
import { fraction, readyToValidate, type Activity } from '../../lib/actic/assessment';
import { fullySolved, grantProven } from '../../lib/actic/credits';
import Controls, { Solution } from './Controls';

export default function Challenge() {
  const { id } = useParams();
  const b = useBook();
  const heading = useRef<HTMLHeadingElement>(null);
  const d = districtFor(id ?? '');
  if (!d)
    return (
      <Link className="ac-link" to="/">
        Torna al mapa
      </Link>
    );
  const data = CHALLENGES[d.id];
  const root = 'challenge-' + d.id;
  const [p = 0, attempt = 0, graded = 0] = b.selections[root] ?? [];
  const phase = p <= 4 ? p : 0;
  const key = root + '-' + attempt;
  const stages: Activity[][] = [[], data.build, data.adjust, data.argue, []];
  const tasks = stages.flat();
  const taskKey = (task: Activity) => key + '-' + tasks.indexOf(task);
  const current = (task: Activity) => b.work[taskKey(task)] ?? blankWork();
  const valid = (task: Activity) => readyToValidate(task, current(task).answer);
  const score = (task: Activity) => fraction(task, current(task).answer);
  const results = stages.slice(1, 4).map((group) => group.reduce((sum, t) => sum + score(t), 0) / group.length);
  const percent = Math.round((results.reduce((a, x) => a + x, 0) * 100) / 3);
  const next = () => {
    requestAnimationFrame(() => heading.current?.focus());
  };
  const go = (index: number) => {
    pick(root, index, attempt, graded);
    next();
  };
  const canNavigate = (index: number) =>
    index < phase || index === 0 || stages.slice(0, index).flat().every(valid);
  const submit = () => {
    if (!tasks.every(valid) || graded) return;
    const saved = write((prev) => {
      if (prev.selections[root]?.[2]) return prev;
      const nextBook = withPick(prev, root, [4, attempt, 1]);
      // From the second attempt on, the solutions have already been shown.
      const solved = attempt ? [] : fullySolved(tasks.map((task) => ({ task, portion: score(task) })));
      return register(
        grantProven(nextBook, solved, 'challenge'),
        tasks.map((t) => ({
          activity: taskKey(t),
          source: 'challenge',
          code: t.indicator,
          score: score(t),
          helped: attempt > 0,
        })),
      );
    });
    if (saved) useStore.getState().finishBoss(d.id, percent);
    next();
  };
  return (
    <article className="ac-stack ac-page" data-area={d.num}>
      <Link className="ac-link ac-small" to={'/section/' + d.id}>
        ← {d.name}
      </Link>
      <div>
        <p className="ac-label">Repte del districte · 2 h</p>
        <h1>{d.challenge}</h1>
      </div>
      <p>{data.brief}</p>
      <nav className="ac-actions ac-times" aria-label="Fases del repte">
        {PHASES.map((label, i) => (
          <button
            type="button"
            key={label}
            disabled={!canNavigate(i) || (i === 4 && !graded && phase !== 3)}
            aria-pressed={i === phase}
            onClick={() => {
              if (i === 4 && !graded) submit();
              else go(i);
            }}
          >
            {i + 1}. {i === 4 && !graded ? 'Corregeix' : label}
          </button>
        ))}
      </nav>
      <section className="ac-card ac-stack">
        <div>
          <p className="ac-label">
            Fase {phase + 1} de 5 · {TIMES[phase]} min
          </p>
          <h2 tabIndex={-1} ref={heading}>
            {PHASES[phase]}
          </h2>
        </div>
        {phase === 0 && (
          <p>
            Prepara una proposta, revisa-la amb informació nova i justifica la versió final. Pots sortir entre
            fases i tornar-hi. Les tres parts tenen el mateix pes, amb una fita interna del 80 %.
          </p>
        )}
        <div className="ac-note">
          <strong>Dossier de {d.person}</strong>
          <ul className="ac-bullets">
            {data.materials.map((text) => (
              <li key={text}>{text}</li>
            ))}
          </ul>
        </div>
        {phase >= 2 && (
          <div className="ac-note ac-retry">
            <strong>Canvi de condicions</strong>
            <p>{data.twist}</p>
          </div>
        )}
        {phase > 1 && phase < 4 && (
          <details>
            <summary>Consulta la proposta inicial</summary>
            <ul className="ac-bullets">
              {data.build.map((t) => (
                <li key={t.prompt}>
                  {t.prompt}
                  <p className="ac-small">
                    {t.rows
                      .flatMap((r, i) => (current(t).answer.picks[i] ?? []).map((k) => r.options[k]))
                      .join(' · ')}
                  </p>
                </li>
              ))}
            </ul>
          </details>
        )}
        {stages[phase].map((t, index) => (
          <div className="ac-stack ac-part" key={taskKey(t)}>
            <h3>
              {index + 1}. {t.prompt}
            </h3>
            {graded ? (
              <Solution task={t} answer={current(t).answer} />
            ) : (
              <Controls
                task={t}
                seed={taskKey(t)}
                answer={current(t).answer}
                change={(answer) => write((prev) => setWork(prev, taskKey(t), { ...current(t), answer }))}
              />
            )}
          </div>
        ))}
        {phase === 4 && !!graded && (
          <>
            <div className={'ac-note ' + (percent >= 80 ? 'ac-success' : 'ac-retry')} role="status">
              <h3>
                {percent} % · {percent >= 80 ? 'Repte superat' : 'Torna a practicar les decisions pendents'}
              </h3>
              <p>
                Solució {Math.round(100 * results[0])} % · Adaptació {Math.round(100 * results[1])} % ·
                Justificació {Math.round(100 * results[2])} %
              </p>
              <p>{data.model}</p>
            </div>
            {tasks.map((t) => (
              <details key={taskKey(t)}>
                <summary>
                  {score(t) === 1 ? '✓ ' : 'Revisa · '}
                  {t.prompt}
                </summary>
                <Solution task={t} answer={current(t).answer} />
                {score(t) < 1 && (
                  <Link className="ac-link" to={missionLink(missionFor(t.indicator), t.indicator, 'guide')}>
                    Practica aquest pas
                  </Link>
                )}
              </details>
            ))}
            <fieldset className="ac-rules">
              <legend>Autorevisió final · Sense efecte sobre la puntuació</legend>
              {data.checks.map((text, i) => (
                <label className="ac-answer" key={text}>
                  <input
                    type="checkbox"
                    checked={!!b.selections[key + '-self']?.[i]}
                    onChange={(e) => pickAt(key + '-self', i, Number(e.target.checked))}
                  />
                  {text}
                </label>
              ))}
            </fieldset>
            <div className="ac-actions">
              <button
                type="button"
                className="ac-btn ac-soft"
                onClick={() => {
                  pick(root, 0, (attempt + 1) % 9999, 0);
                  next();
                }}
              >
                Repeteix el repte
              </button>
              <Link className="ac-link" to="/errors">
                Llibreta de repàs
              </Link>
              <Link className="ac-link" to="/">
                Torna al mapa
              </Link>
            </div>
          </>
        )}
        {phase < 4 && (
          <div className="ac-actions">
            {phase > 0 && (
              <button type="button" className="ac-btn ac-soft" onClick={() => go(phase - 1)}>
                ← Enrere
              </button>
            )}
            <button
              type="button"
              className="ac-btn"
              disabled={!canNavigate(phase + 1)}
              onClick={() => {
                if (phase === 3 && !graded) submit();
                else go(phase + 1);
              }}
            >
              {phase === 3 && !graded ? 'Comprova el repte' : PHASES[phase + 1] + ' →'}
            </button>
          </div>
        )}
        {phase < 4 && !canNavigate(phase + 1) && (
          <p className="ac-small">Completa totes les decisions d’aquesta fase per continuar.</p>
        )}
      </section>
    </article>
  );
}
