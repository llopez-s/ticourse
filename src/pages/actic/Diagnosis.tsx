import { useRef } from 'react';
import { Link } from 'react-router-dom';
import { DISTRICTS, missionFor } from '../../data/actic/curriculum';
import { DIAGNOSIS } from '../../data/actic/diagnosis';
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
import Controls, { Solution } from './Controls';

const key = (i: number) => 'diag-' + i;
export default function Diagnosis() {
  const b = useBook();
  const ref = useRef<HTMLHeadingElement>(null);
  const total = DIAGNOSIS.length;
  const i = Math.min(b.selections.diagnosis?.[0] ?? 0, total);
  const move = (j: number) => {
    pick('diagnosis', j);
    requestAnimationFrame(() => ref.current?.focus());
  };
  const done = DIAGNOSIS.filter((_, idx) => b.work[key(idx)]?.checked).length;
  const task = DIAGNOSIS[i];
  const current = b.work[key(i)] ?? blankWork();
  const answered = readyToValidate.bind(null, task, current.answer);
  const district = DISTRICTS[Math.floor(i / 3)];
  const suggestion = suggest(b, 20)[0];
  return (
    <div className="ac-stack ac-page">
      <Link className="ac-link ac-small" to="/">
        ← Mapa del curs
      </Link>
      <div>
        <p className="ac-label">Acollida · 1 h amb la revisió</p>
        <h1>Diagnosi inicial</h1>
      </div>
      <p>
        Resol tres situacions de cada districte. Pots ometre qualsevol activitat i reprendre-la més endavant. Els
        resultats orienten la ruta i totes les missions continuen disponibles.
      </p>
      <div className="ac-spread">
        <strong>
          {done} / {total} revisades
        </strong>
        <Link to="/" className="ac-link" onClick={() => pick('skip', 1)}>
          Deixa la diagnosi per a més tard
        </Link>
      </div>
      {task ? (
        <section className="ac-card ac-stack">
          <p className="ac-label">
            {i + 1} / {total} · {district.name} · {NAMES[task.kind]}
          </p>
          <h2 tabIndex={-1} ref={ref}>
            {task.prompt}
          </h2>
          {!current.checked ? (
            <Controls
              key={i}
              seed={key(i)}
              task={task}
              answer={current.answer}
              change={(answer) => write((prev) => setWork(prev, key(i), { ...current, answer }))}
            />
          ) : (
            <>
              <p className={current.solved ? 'ac-ok' : 'ac-warn'}>
                {current.solved ? 'Ho tens.' : 'Val la pena practicar aquest pas.'}
              </p>
              <Solution task={task} answer={current.answer} />
              <Link className="ac-link" to={missionLink(missionFor(task.indicator), task.indicator, 'guide')}>
                Practica aquest objectiu
              </Link>
            </>
          )}
          <div className="ac-actions">
            {!current.checked && (
              <button
                type="button"
                className="ac-btn"
                disabled={!answered()}
                onClick={() => {
                  const score = fraction(task, current.answer);
                  write((prev) => {
                    if (prev.work[key(i)]?.checked) return prev;
                    const marked = setWork(prev, key(i), {
                      ...current,
                      solved: score === 1,
                      checked: true,
                      checks: 1,
                    });
                    return register(marked, [
                      { source: 'diagnosis', activity: key(i), code: task.indicator, score, helped: false },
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
              {current.checked ? (i === total - 1 ? 'Veure el resum' : 'Següent →') : 'Omet aquesta activitat'}
            </button>
            {!current.checked && current.answer.picks.length > 0 && (
              <button
                type="button"
                className="ac-link"
                onClick={() => write((prev) => setWork(prev, key(i), { ...current, answer: emptyAnswer() }))}
              >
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
          {DISTRICTS.map((d) => {
            const area = DIAGNOSIS.map((_, j) => j).slice(3 * (d.num - 1), 3 * d.num);
            const n = area.filter((j) => b.work[key(j)]?.checked).length;
            const hits = area.filter((j) => b.work[key(j)]?.solved).length;
            return (
              <p key={d.id}>
                <Link to={'/section/' + d.id} className="ac-link">
                  {d.name}
                </Link>{' '}
                · {n ? hits + ' de ' + n + ' resoltes del tot' : 'Encara sense dades'}
                {n < 3 ? ' · ' + (3 - n) + ' pendents' : ''}
              </p>
            );
          })}
          <div className="ac-note">
            <p>{suggestion.why}</p>
            <Link
              to={suggestion.to}
              onClick={() => write((prev) => withPick(prev, 'skip', [1]))}
              className="ac-btn"
            >
              {suggestion.title} →
            </Link>
          </div>
          {done < total && (
            <button
              type="button"
              className="ac-link"
              onClick={() => move(DIAGNOSIS.findIndex((_, j) => !b.work[key(j)]?.checked))}
            >
              Recupera una activitat pendent
            </button>
          )}
        </section>
      )}
      <div className="ac-actions ac-times" role="group" aria-label="Activitats de la diagnosi">
        {DIAGNOSIS.map((_, j) => (
          <button
            type="button"
            key={j}
            aria-pressed={i === j}
            aria-label={'Activitat ' + (j + 1) + (b.work[key(j)]?.checked ? ', revisada' : ', pendent')}
            onClick={() => move(j)}
          >
            {j + 1}
            {b.work[key(j)]?.checked ? ' ✓' : ''}
          </button>
        ))}
        <button type="button" aria-pressed={i === total} onClick={() => move(total)}>
          Resum
        </button>
      </div>
    </div>
  );
}
