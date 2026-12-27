import { useId, useRef } from 'react';
import {
  type Activity,
  type Answer,
  type Row,
  emptyAnswer,
  stepIndex,
  tryStep,
  sameSet,
  fraction,
  decimal,
  weight,
  points,
} from '../../lib/actic/assessment';
import { shuffle } from '../../lib/util';

export function optionOrder(task: Activity, row: Row, index: number, seed: string) {
  const idx = row.options.map((_, i) => i);
  const shared = ['matrix', 'group', 'pair', 'relation'].includes(task.kind);
  return task.kind === 'boolean' ? idx : shuffle(idx, seed + '-' + (shared ? 'table' : index));
}

interface Props {
  task: Activity;
  answer: Answer;
  seed: string;
  change: (next: Answer) => void;
}

function Sequence({ task, answer, seed, change }: Props) {
  const box = useRef<HTMLDivElement>(null);
  const row = task.rows[0];
  const order = answer.picks[0] ?? [];
  const move = (from: number, offset: number) => {
    const seq = [...order];
    seq.splice(from + offset, 0, ...seq.splice(from, 1));
    change({ ...answer, picks: [seq] });
  };
  return (
    <div className="ac-stack" ref={box}>
      <p>Tria les accions en ordre. Pots moure-les amb els botons o treure-les i tornar-les a triar.</p>
      <div className="ac-stack" role="group" aria-label="Accions disponibles">
        {optionOrder(task, row, 0, seed).map((i) => (
          <button
            type="button"
            className="ac-answer"
            key={i}
            aria-disabled={order.includes(i)}
            onClick={() => {
              if (!order.includes(i)) change({ ...answer, picks: [[...order, i]] });
            }}
          >
            <span aria-hidden="true">{order.includes(i) ? '✓' : '+'}</span> {row.options[i]}
          </button>
        ))}
      </div>
      <p role="status">
        {order.length} de {row.options.length} accions ordenades
      </p>
      <ol className="ac-steps">
        {order.map((i, at) => (
          <li key={i}>
            <div className="ac-join">
              <span>{row.options[i]}</span>
              <div className="ac-actions ac-times">
                <button
                  type="button"
                  aria-label={'Puja «' + row.options[i] + '»'}
                  aria-disabled={!at}
                  onClick={() => {
                    if (at) move(at, -1);
                  }}
                >
                  ↑ Puja
                </button>
                <button
                  type="button"
                  aria-label={'Baixa «' + row.options[i] + '»'}
                  aria-disabled={at + 1 === order.length}
                  onClick={() => {
                    if (at + 1 < order.length) move(at, 1);
                  }}
                >
                  ↓ Baixa
                </button>
                <button
                  type="button"
                  aria-label={'Treu «' + row.options[i] + '»'}
                  onClick={() => {
                    change({ ...answer, picks: [order.filter((n) => n !== i)] });
                    box.current?.querySelectorAll('button')[optionOrder(task, row, 0, seed).indexOf(i)]?.focus();
                  }}
                >
                  Treu
                </button>
              </div>
            </div>
          </li>
        ))}
      </ol>
      {order.length > 0 && (
        <button type="button" className="ac-link" onClick={() => change(emptyAnswer())}>
          Reinicia l’ordre
        </button>
      )}
    </div>
  );
}

function Simulation({ task, answer, seed, change }: Props) {
  const i = stepIndex(task, answer);
  const board = useRef<HTMLHeadingElement>(null);
  const n = task.rows.length;
  const tries = answer.tries[i] || 0;
  const previous = i < 0 ? n - 1 : i - 1;
  const skipped = previous >= 0 && !sameSet(answer.picks[previous] ?? [], task.rows[previous].correct);
  const message =
    i < 0
      ? 'Simulació acabada.'
      : tries > 0
        ? 'Torna-ho a provar. ' + (tries === 2 ? 'Et queda 1 intent.' : 'Et queden 2 intents.')
        : i > 0
          ? 'Pas ' + i + ' tancat.'
          : 'Cada acció consumeix un intent. En tens tres per pas.';
  return (
    <div className="ac-sim ac-stack">
      <div className="ac-label">
        Simulació · {i < 0 ? n : i + 1} / {n}
      </div>
      <div role="status">
        {skipped && tries === 0 ? 'Has esgotat els intents del pas anterior. ' : ''}
        {message}
      </div>
      <h3 ref={board} tabIndex={-1}>
        {i < 0 ? 'Has fet tots els passos.' : task.rows[i].label}
      </h3>
      {i >= 0 && (
        <div className="ac-stack" key={i} role="group" aria-label={'Accions del pas ' + (i + 1)}>
          {optionOrder(task, task.rows[i], i, seed).map((k) => (
            <button
              type="button"
              className="ac-answer"
              key={k}
              onClick={() => {
                const next = tryStep(task, answer, i, k);
                change(next);
                if (stepIndex(task, next) !== i) requestAnimationFrame(() => board.current?.focus());
              }}
            >
              {task.rows[i].options[k]}
            </button>
          ))}
        </div>
      )}
    </div>
  );
}

export default function Controls(props: Props) {
  const { task, answer, seed, change } = props;
  const id = useId();
  if (task.kind === 'steps') return <Simulation {...props} />;
  if (task.kind === 'order') return <Sequence {...props} />;
  const multiple = task.kind === 'matrix' || task.kind === 'multiple';
  const assign = (at: number, i: number) => {
    const picks = task.rows.map((_, k) => answer.picks[k] ?? []);
    const prev = picks[at];
    if (task.kind === 'pair') {
      const other = picks.findIndex((v) => v.includes(i));
      if (other !== -1) picks[other] = prev;
    }
    picks[at] = multiple ? (prev.includes(i) ? prev.filter((n) => n !== i) : [...prev, i]) : [i];
    change({ ...answer, picks });
  };
  return (
    <div className="ac-stack">
      {task.kind === 'pair' && (
        <p className="ac-small">
          Cada destinació es fa servir una vegada. Triar-ne una d’ocupada intercanvia les assignacions.
        </p>
      )}
      {task.kind === 'matrix' && <p className="ac-small">Marca totes les relacions vàlides de cada fila.</p>}
      {task.rows.map((row, at) => (
        <fieldset key={at} className="ac-rules">
          <legend>{row.label}</legend>
          <div className={task.rows.length > 1 ? 'ac-choices' : 'ac-rules'}>
            {optionOrder(task, row, at, seed).map((i) => (
              <label key={i} className="ac-answer">
                <input
                  type={multiple ? 'checkbox' : 'radio'}
                  name={id + '-' + at}
                  checked={!!answer.picks[at]?.includes(i)}
                  onChange={() => assign(at, i)}
                />
                {row.options[i]}
              </label>
            ))}
          </div>
        </fieldset>
      ))}
    </div>
  );
}

export function Solution({ task, answer, score = false }: { task: Activity; answer?: Answer; score?: boolean }) {
  const portion = fraction(task, answer);
  return (
    <div className="ac-stack ac-solution">
      {score && (
        <strong>
          {decimal(points(task, answer))} de {decimal(10 * weight(task.kind))} punts · Pes{' '}
          {decimal(weight(task.kind))}
        </strong>
      )}
      {task.rows.map((row, i) => {
        const picked = answer?.picks[i] ?? [];
        const correct = task.kind === 'order' ? portion === 1 : sameSet(picked, row.correct);
        const list = (ix: number[]) => ix.map((j) => row.options[j]).join(task.kind === 'order' ? ' → ' : ' · ');
        return (
          <div key={i} className="ac-join">
            {task.rows.length > 1 && <strong>{row.label}</strong>}
            <p className={correct ? 'ac-ok' : 'ac-warn'}>
              {correct ? '✓ ' : ''}
              {picked.length ? 'Has triat «' + list(picked) + '».' : 'En blanc.'}
            </p>
            {!correct && (
              <p>
                {task.kind === 'order' ? 'Un ordre vàlid' : 'Resposta esperada'} · {list(row.correct)}
              </p>
            )}
            {task.kind === 'steps' && (
              <p className="ac-small">
                {answer?.tries[i] ?? 0} {answer?.tries[i] === 1 ? 'intent' : 'intents'} ·{' '}
                {decimal(correct ? (12 / task.rows.length) * ([0, 1, 0.5, 0.25][answer!.tries[i]] ?? 0) : 0)} punts
              </p>
            )}
          </div>
        );
      })}
      <p>{task.why}</p>
    </div>
  );
}
