import { useItinerary } from './Credits';
import { nextBlock } from '../../lib/actic/credits';
import { useId, useRef } from 'react';
import { Link } from 'react-router-dom';
import { type Mission } from '../../data/actic/curriculum';
import {
  accepted,
  bookings,
  classify,
  evaluateRules,
  PILOT,
  reference,
  steps,
} from '../../lib/actic/reservations';
import { missionLink, pick, pickAt, register, useBook, withPick, write } from '../../lib/actic/progress';
import Support from './Support';

function Rule({
  label,
  choices,
  value,
  set,
}: {
  label: string;
  choices: string[];
  value: number;
  set: (v: number) => void;
}) {
  const name = useId();
  return (
    <fieldset className="ac-rules">
      <legend>{label}</legend>
      {choices.map((option, i) => (
        <label key={option} className="ac-answer" data-on={i + 1 === value}>
          <input type="radio" name={name} onChange={() => set(i + 1)} checked={i + 1 === value} />
          {option}
        </label>
      ))}
    </fieldset>
  );
}

export default function Reservations({
  mission,
  phase,
  go,
}: {
  mission: Mission;
  phase: number;
  go: (n: number) => void;
}) {
  const book = useBook();
  const next = nextBlock(useItinerary(), mission, mission.aims[0]);
  const variant = book.selections['pilot-version']?.[0] ?? 0;
  const key = 'pilot-' + phase + (phase === 2 ? '-' + variant : '');
  const header = useRef<HTMLHeadingElement>(null);
  const { data, arrival } = bookings(phase, variant);
  const cfg = Array.from({ length: 8 }, (_, i) => book.selections[key]?.[i] ?? 0);
  const [clean, columns, hold, extent, added, helped, checked, passed] = cfg;
  const guide = phase === 1;
  const demo = phase === 0;
  const complete = clean && columns && hold && (guide || extent);
  const input = added && phase === 2 ? [...data, arrival] : data;
  const result = evaluateRules(input, cfg, phase);
  const preview = demo ? classify(input, { ...reference, key: columns || 1 }) : result.actual;
  const show = !!(demo || checked || (complete && guide));
  const confirm = () =>
    write((b) => {
      if (b.selections[key]?.[6]) return b;
      const success = result.tests.every(Boolean);
      const saves = withPick(b, key, [clean, columns, hold, extent, added, helped, 1, success ? 1 : 0]);
      return register(
        saves,
        result.tests.map((pass, i) => ({
          code: PILOT + '.' + (i + 1),
          activity: key,
          source: guide ? 'guide' : 'pilot',
          helped: guide || !!helped,
          score: pass ? 1 : 0,
        })),
      );
    });
  const change = (i: number, v: number) => {
    const next = [clean, columns, hold, extent, added, helped || (checked ? 1 : 0), 0, 0];
    next[i] = v;
    pick(key, ...next);
  };
  const restart = () => {
    pick('pilot-version', (variant + 1) % 9999);
    header.current?.focus();
  };

  return (
    <div className="ac-stack">
      <div>
        <p className="ac-label">Full de reserves · {[5, 10, 15][phase]} min</p>
        <h3 ref={header} tabIndex={-1}>
          {steps[phase]}
          {phase === 2 ? ' · Llista ' + (variant + 1) : ''}
        </h3>
      </div>
      <p>
        {demo
          ? 'La Laia ha rebut cinc inscripcions. U01 vol anar a dos tallers. Prova les dues claus i observa quina reserva vàlida desapareix si compares només les persones.'
          : guide
            ? 'Configura la regla de la biblioteca. Preveu què cal fer amb S13 abans de confirmar les inscripcions. El full conserva la primera fila que rep de cada parella.'
            : 'Cada sessió admet una reserva per persona. Les majúscules i els espais dels extrems no han de canviar el codi. Separa els registres incomplets, conserva els altres torns i posa a prova la regla amb una nova inscripció.'}
      </p>
      {demo && (
        <Rule
          label="Comprova si es repeteix…"
          choices={['La persona', 'La sessió', 'La persona i la sessió']}
          value={columns || 1}
          set={(v) => pickAt(key, 1, v)}
        />
      )}
      <div className="ac-sheet">
        <table>
          <caption>Biblioteca central · {input.length} files fictícies</caption>
          <thead>
            <tr>
              <th scope="col">Fila</th>
              <th scope="col">Persona</th>
              <th scope="col">Sessió</th>
              <th scope="col">Estat</th>
            </tr>
          </thead>
          <tbody>
            {input.map((r, i) => (
              <tr key={i}>
                <th scope="row">{i + 2}</th>
                <td>
                  <code>{r.person ? '«' + r.person + '»' : 'Buit'}</code>
                </td>
                <td>{r.slot ? '«' + r.slot + '»' : 'Buit'}</td>
                <td className={show && preview[i] === 'Vàlida' ? 'ac-ok' : show ? 'ac-warn' : ''}>
                  {show ? (preview[i] ?? 'Fora del rang') : 'Pendent'}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        <div role="status" className="ac-count">
          {show ? (
            <>
              <strong>{accepted(preview)} vàlides</strong>
              <span>{preview.filter((x) => x === 'Repetida').length} repetides</span>
              <span>{preview.filter((x) => x === 'Revisa').length} per revisar</span>
              {input.length > preview.length && <span>1 sense calcular</span>}
            </>
          ) : (
            'La regla encara no s’ha aplicat.'
          )}
        </div>
      </div>
      {demo ? (
        <div className="ac-note">
          <strong>
            {columns === 3
              ? 'La clau doble conserva els tres torns.'
              : columns === 2
                ? 'Falta saber qui ha reservat cada torn.'
                : 'S’ha perdut el segon taller d’U01.'}
          </strong>
          <p>
            Les files 5 i 6 repeteixen una parella que ja havia arribat. Les files 3 i 4 comparteixen sessió i
            corresponen a persones diferents.
          </p>
        </div>
      ) : (
        <>
          <Rule
            label="1. Com prepares els codis?"
            choices={['Retallo els espais dels extrems i unifico majúscules', 'Comparo els valors originals']}
            value={clean}
            set={(v) => change(0, v)}
          />
          <Rule
            label="2. Quins camps formen la clau?"
            choices={['Persona', 'Sessió', 'Persona i sessió']}
            value={columns}
            set={(v) => change(1, v)}
          />
          <Rule
            label="3. Què fas si falta un dels camps?"
            choices={['Compto la primera aparició', 'Aparto la fila per revisar-la']}
            value={hold}
            set={(v) => change(2, v)}
          />
          {phase === 2 && (
            <>
              <Rule
                label="4. A quin rang apliques el recompte?"
                choices={['A les ' + data.length + ' files originals', 'A tota la taula a mesura que creix']}
                value={extent}
                set={(v) => change(3, v)}
              />
              <div className="ac-note">
                <p>
                  Arriba una sol·licitud de {arrival.person} per a {arrival.slot}.
                </p>
                <button
                  type="button"
                  className="ac-btn ac-soft"
                  disabled={!complete}
                  onClick={() => change(4, added ? 0 : 1)}
                >
                  {added ? 'Desfés la incorporació' : 'Afegeix la nova fila'}
                </button>
              </div>
            </>
          )}
          <div className="ac-actions">
            <button
              type="button"
              className="ac-btn"
              disabled={!complete || !!checked || (!guide && !added)}
              onClick={confirm}
            >
              Comprova el recompte
            </button>
            <Support
              mission={mission}
              onOpen={() => {
                if (!passed) pickAt(key, 5, 1);
              }}
            />
          </div>
          <div role="status">
            {!!checked && (
              <div className={'ac-note ' + (passed ? 'ac-success' : 'ac-retry')}>
                <strong>
                  {passed ? (guide || helped ? 'Resolució amb suport' : 'Resolució autònoma') : 'Revisa la regla'}
                </strong>
                <p>{result.explanation}</p>
                {!!passed && (
                  <p>
                    Compta les aparicions de la parella des de la primera fila fins a l’actual. Si n’hi ha més
                    d’una, conserva la primera i marca la resta. En ampliar el rang, torna a calcular també els
                    totals.
                  </p>
                )}
                {!!passed && !!helped && !guide && (
                  <p>
                    Ara prova una altra llista sense pistes per deixar constància que ho pots fer amb autonomia.
                  </p>
                )}
              </div>
            )}
          </div>
        </>
      )}
      <div className="ac-actions">
        {phase < 2 ? (
          <button type="button" className="ac-btn" onClick={() => go(phase + 1)}>
            {demo ? 'Configura una regla' : 'Prova-ho sense ajuda'} →
          </button>
        ) : (
          <>
            <button type="button" className={helped ? 'ac-btn' : 'ac-btn ac-soft'} onClick={restart}>
              Practica amb una altra llista
            </button>
            <Link
              className="ac-btn"
              to={next ? missionLink(mission, next.code, 'demo') : '/section/' + mission.sectionId}
            >
              {next
                ? next.code === '1.3.3'
                  ? 'Construeix el tauler'
                  : 'Bloc següent · ' + next.title
                : 'Continua al districte'}{' '}
              →
            </Link>
          </>
        )}
      </div>
    </div>
  );
}
