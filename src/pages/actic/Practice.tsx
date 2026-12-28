import { useItinerary } from './Credits';
import { nextBlock } from '../../lib/actic/credits';
import { useState, useRef, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { type Mission, type Aim, districtFor } from '../../data/actic/curriculum';
import type { Station } from '../../data/actic/cases/station';
import { loadStations } from '../../data/actic/cases';
import { shuffle } from '../../lib/util';
import { type Exercise } from '../../lib/actic/book';
import {
  blankWork,
  missionLink,
  register,
  setWork,
  withPick,
  useBook,
  write,
  independent,
} from '../../lib/actic/progress';
import Support from './Support';

interface Props {
  m: Mission;
  a: Aim;
  phase: number;
  go: (n: number) => void;
}

export default function Practice(props: Props) {
  const { m, a } = props;
  const [items, setItems] = useState<Record<string, Station>>();
  const [error, setError] = useState(false);
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    let current = true;
    loadStations[m.sectionId]().then(
      (data) => {
        if (current) setItems(data);
      },
      () => {
        if (current) setError(true);
      },
    );
    return () => {
      current = false;
    };
  }, [m.sectionId, attempt]);
  if (error)
    return (
      <div role="alert" className="ac-note ac-retry">
        <p>No s’han pogut obrir els casos. La feina desada es conserva.</p>
        <button
          className="ac-btn ac-soft"
          onClick={() => {
            setError(false);
            setAttempt((v) => v + 1);
          }}
        >
          Torna-ho a provar
        </button>
      </div>
    );
  if (!items?.[a.code]) return <p role="status">Obrint el material…</p>;
  return <Editor key={a.code + '-' + props.phase} {...props} station={items[a.code]} />;
}

function Editor({ m, a, phase, go, station }: { station: Station } & Props) {
  const b = useBook();
  const [undo, setUndo] = useState<Exercise>();
  const head = useRef<HTMLHeadingElement>(null);
  const verdict = useRef<HTMLDivElement>(null);
  const person = districtFor(m.sectionId)!.person;
  const next = nextBlock(useItinerary(), m, a);
  const guide = phase === 1;
  const seqKey = 'case-' + a.code;
  const round = b.selections[seqKey]?.[0] ?? 0;
  const scenario = guide ? 0 : round % 2 === 0 ? 1 : 2;
  const key = (guide ? 'guide-' : 'solo-') + a.code + (guide ? '' : '-' + round);
  const work = b.work[key] ?? blankWork();
  const picks = work.answer.picks;
  const choices = station.choices.map(([label, rule, ...cases]) => [label, rule, ...cases[scenario]] as const);
  const correct = 0;
  const selected = choices.filter((_, i) => picks[i]?.length).length;
  const all = selected === choices.length;
  const missed = choices.filter((_, i) => picks[i]?.[0] !== correct).length;
  const supported = guide || work.helped;
  const update = (replace: Exercise) => write((prev) => setWork(prev, key, replace));
  const choose = (i: number, value: number) => {
    const rows = choices.map((_, j) => (j === i ? [value] : (picks[j] ?? [])));
    setUndo(work);
    update({
      ...work,
      checked: false,
      solved: false,
      helped: work.helped || work.checked,
      answer: { picks: rows, tries: [] },
    });
  };
  const check = () => {
    if (!all || work.checked) return;
    setUndo(undefined);
    write((prev) => {
      if (prev.work[key]?.checked) return prev;
      const checked = setWork(prev, key, { ...work, checked: true, checks: work.checks + 1, solved: !missed });
      return register(
        checked,
        a.outcomes.map((o, i) => ({
          activity: key,
          code: o.key,
          source: guide ? 'guide' : 'solo',
          helped: supported,
          score: picks[i]?.[0] === correct ? 1 : 0,
        })),
      );
    });
    requestAnimationFrame(() => verdict.current?.focus());
  };
  const again = () => {
    setUndo(undefined);
    write((prev) => withPick(prev, seqKey, [(round + 1) % 9999]));
    requestAnimationFrame(() => head.current?.focus());
  };
  if (phase === 0)
    return (
      <div className="ac-stack">
        <div className="ac-note">
          <strong>Com ho resol l’equip</strong>
          <p>{station.example}</p>
        </div>
        <h3>Fixa’t en aquestes decisions</h3>
        <ol className="ac-steps">
          {choices.map(([label, why], i) => (
            <li key={i}>
              <div>
                <strong>{label}</strong>
                <p>{why}</p>
              </div>
            </li>
          ))}
        </ol>
        <div className="ac-actions">
          <button className="ac-btn" type="button" onClick={() => go(1)}>
            Obre la pràctica guiada →
          </button>
          <Support mission={m} />
        </div>
      </div>
    );
  return (
    <div className="ac-stack">
      <div className="ac-note">
        <h3 ref={head} tabIndex={-1}>
          {guide ? 'Encàrrec de pràctica' : 'Cas autònom ' + (scenario === 1 ? 'A' : 'B')}
          {round > 1 && !guide ? ' · Repàs' : ''}
        </h3>
        <p>{station.scenarios[scenario]}</p>
      </div>
      <p>
        {guide
          ? 'Pren les decisions de l’equip. Cada canvi actualitza la proposta. Comprova quina condició la justifica.'
          : 'Tria la millor acció de cada grup per a aquest encàrrec. Revisa la proposta i comprova-la quan estigui a punt.'}
      </p>
      {choices.map(([label, rule, ...options], idx) => {
        const pick = picks[idx]?.[0];
        const reveal = work.checked || (guide && pick !== undefined);
        return (
          <fieldset key={key + '-' + idx} className="ac-rules ac-decision">
            <legend>
              {idx + 1}. {label}
              {a.outcomes[idx].ai ? ' · IA' : ''}
            </legend>
            {shuffle([0, 1, 2], key + '-' + idx).map((k) => (
              <label key={k} className="ac-answer">
                <input type="radio" name={key + '-' + idx} checked={pick === k} onChange={() => choose(idx, k)} />
                {options[k]}
              </label>
            ))}
            {reveal && (
              <div className="ac-join" role="status">
                <strong className={pick === correct ? 'ac-ok' : 'ac-warn'}>
                  {pick === correct ? '✓ S’ajusta al cas.' : 'Revisa la condició de l’encàrrec.'}
                </strong>
                <p>{rule}</p>
                {pick !== correct && work.checked && <p>En aquest cas · {options[correct]}.</p>}
              </div>
            )}
          </fieldset>
        );
      })}
      <div className="ac-note">
        <strong>
          Proposta per a {person} · {selected} / {choices.length}
        </strong>
        {selected === 0 ? (
          <p>Tria una acció per veure com queda la proposta.</p>
        ) : (
          <ol className="ac-steps">
            {choices.map((row, i) => (
              <li key={i}>{picks[i]?.length ? row[2 + picks[i][0]] : 'Decisió pendent'}</li>
            ))}
          </ol>
        )}
      </div>
      <div className="ac-actions">
        <button className="ac-btn" type="button" disabled={!all || work.checked} onClick={check}>
          Comprova la proposta
        </button>
        {undo && (
          <button
            type="button"
            className="ac-link"
            onClick={() => {
              update({ ...undo, helped: work.helped || undo.helped });
              setUndo(undefined);
            }}
          >
            Desfés el canvi
          </button>
        )}
        <Support
          mission={m}
          onOpen={() => {
            if (!work.checked) update({ ...work, helped: true });
          }}
        />
        {!guide && !work.checked && (
          <button type="button" className="ac-link" onClick={() => update({ ...work, helped: true })}>
            Demana una pista
          </button>
        )}
      </div>
      {!guide && work.helped && !work.checked && (
        <div role="status" className="ac-note">
          <strong>Pista · Aquesta pràctica queda registrada amb suport</strong>
          <p>{choices.find((_, idx) => picks[idx]?.[0] !== correct)?.[1] ?? station.example}</p>
        </div>
      )}
      {work.checked && (
        <div tabIndex={-1} ref={verdict} className={'ac-note ' + (work.solved ? 'ac-success' : 'ac-retry')}>
          <strong>
            {work.solved
              ? supported
                ? 'Proposta resolta amb suport'
                : 'Proposta resolta amb autonomia'
              : missed === 1
                ? 'Queda una decisió per revisar'
                : 'Queden ' + missed + ' decisions per revisar'}
          </strong>
          <p>
            {work.solved
              ? 'Has aplicat els criteris al context de la proposta.'
              : 'Repassa els comentaris de cada decisió. Pots modificar-la i tornar-la a comprovar.'}
          </p>
          <p>
            Objectius resolts sense ajuda · {independent(b, a)} de {a.outcomes.length}.
          </p>
          {supported && <p>Aplica el que has après a un cas diferent sense obrir pistes.</p>}
        </div>
      )}
      <div className="ac-actions">
        {guide ? (
          <button type="button" className="ac-btn ac-soft" onClick={() => go(2)}>
            Prova el cas autònom →
          </button>
        ) : (
          <button type="button" className="ac-btn ac-soft" onClick={again}>
            {work.checked && work.helped
              ? 'Comprova-ho amb un cas nou'
              : round === 0
                ? 'Canvia de cas'
                : 'Practica una altra vegada'}
          </button>
        )}
        {next ? (
          <Link to={missionLink(m, next.code, 'demo')} className="ac-link">
            Bloc següent · {next.title} →
          </Link>
        ) : (
          <Link className="ac-link" to={'/section/' + m.sectionId}>
            Continua al districte →
          </Link>
        )}
      </div>
    </div>
  );
}
