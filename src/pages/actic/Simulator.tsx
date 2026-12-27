import { useId, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import { labs, cleanValues, formatted, type Preview, type Control } from '../../data/actic/simulations';
import { type Mission } from '../../data/actic/curriculum';
import { missionLink, pick, useBook } from '../../lib/actic/progress';

function Setting({ field, value, onChange }: { field: Control; value: number; onChange: (n: number) => void }) {
  const id = useId();
  if (field.type === 'toggle')
    return (
      <label className="ac-answer ac-lab-toggle">
        <input type="checkbox" checked={!!value} onChange={(e) => onChange(Number(e.currentTarget.checked))} />
        {field.label}
      </label>
    );
  if (field.type === 'choices')
    return (
      <label className="ac-lab-field">
        <span>{field.label}</span>
        <select value={value} onChange={(e) => onChange(Number(e.target.value))}>
          {field.options.map((o, i) => (
            <option key={o} value={i}>
              {o}
            </option>
          ))}
        </select>
      </label>
    );
  const visible = formatted(value / field.divisor) + ' ' + field.unit;
  return (
    <div className="ac-lab-field">
      <label htmlFor={id}>
        {field.label} · <strong>{visible}</strong>
      </label>
      <div className="ac-lab-step">
        <button
          type="button"
          className="ac-btn ac-soft"
          disabled={value <= field.min}
          aria-label={'Redueix · ' + field.label}
          onClick={() => onChange(value - 1)}
        >
          −
        </button>
        <input
          id={id}
          type="range"
          min={field.min}
          max={field.max}
          step="1"
          value={value}
          aria-valuetext={visible}
          onChange={(e) => onChange(Number(e.target.value))}
        />
        <button
          type="button"
          className="ac-btn ac-soft"
          disabled={value >= field.max}
          aria-label={'Augmenta · ' + field.label}
          onClick={() => onChange(value + 1)}
        >
          +
        </button>
      </div>
    </div>
  );
}

// Orthographic sketch in a constant scale. The table repeats all dimensions
// and the numerical clearances, including negative values for failed fits.
function Profile({ part }: { part: NonNullable<Preview['model']> }) {
  const k = 6.9,
    x = 28,
    r = x + part.width * k,
    w = part.wall * k;
  const p = [
    [x, 166],
    [x, 58],
    [x + w, 58],
    [x + w, 139],
    [r - w, 139],
    [r - w, 58],
    [r, 58],
    [r, 166],
  ];
  const limit = x + part.limit * k,
    dx = 40,
    dy = -30;
  const offset = ([a, b]: number[]) => [a + dx, b + dy];
  const points = (pairs: number[][]) => pairs.map((pair) => pair.join(',')).join(' ');
  return (
    <svg className="ac-model" viewBox="0 0 357 215" aria-hidden="true">
      <polygon points={points(p.map(offset))} fill="#124650" />
      {[
        [3, 4],
        [2, 3],
        [6, 7],
        [1, 2],
        [5, 6],
      ].map(([a, b], i) => (
        <polygon
          key={a}
          points={points([p[a], offset(p[a]), offset(p[b]), p[b]])}
          stroke="#081e2f"
          strokeWidth="1.25"
          fill={i > 2 ? '#79f0db' : i ? '#136c72' : '#328386'}
        />
      ))}
      <polygon points={points(p)} fill="#36bda8" stroke="#71ead6" strokeWidth="1.4" />
      <path d={'M' + limit + ' 17V181'} stroke="#ffcd84" strokeWidth="2" strokeDasharray="4,4" />
      <path d={'M' + x + ' 173v10m0 -5H' + r + 'm0 -5v10'} stroke="white" fill="none" />
      <text x={(x + r) / 2} y="200" fill="#ecf8ff" fontSize="13" textAnchor="middle">
        {formatted(part.width)} mm
      </text>
      <text x={(x + r) / 2} y="107" fill="#ffffff" fontSize="13" textAnchor="middle">
        {formatted(part.gap)} mm
      </text>
      <text x={limit + 5} y="20" fill="#ffda98" fontSize="12">
        {part.limit} mm
      </text>
    </svg>
  );
}

function Result({ value }: { value: Preview }) {
  const { bars, model } = value;
  return (
    <div className="ac-stack ac-preview">
      {model && <Profile part={model} />}
      {bars && (
        <div className="ac-lab-bars" aria-hidden="true">
          {bars.values.map((n, i) => (
            <div key={i}>
              <span>{bars.labels[i]}</span>
              <div>
                <div style={{ width: Math.min(100, (n * 100) / bars.max) + '%' }} />
              </div>
              <b>
                {formatted(n)} {bars.unit}
              </b>
            </div>
          ))}
        </div>
      )}
      <table aria-label="Resultat de la simulació">
        <thead>
          <tr>
            {value.columns.map((c) => (
              <th key={c} scope="col">
                {c}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {value.rows.length ? (
            value.rows.map((r, i) => (
              <tr key={i}>
                {r.map((v, j) =>
                  j ? (
                    <td key={j}>{v}</td>
                  ) : (
                    <th key={0} scope="row">
                      {v}
                    </th>
                  ),
                )}
              </tr>
            ))
          ) : (
            <tr>
              <td colSpan={value.columns.length}>Cap registre amb aquests filtres.</td>
            </tr>
          )}
        </tbody>
      </table>
    </div>
  );
}

export default function Simulator({ m }: { m: Mission }) {
  const lab = labs[m.code];
  const { selections } = useBook();
  const key = 'sim-' + m.code;
  const s = selections[key]?.[0] === 1 ? 1 : 0;
  const current = key + '-' + s;
  const stored = selections[current + '-saved'];
  const values = cleanValues(lab, selections[current]);
  const result = lab.run(values, s);
  const [undo, setUndo] = useState<number[]>();
  const description = useRef<HTMLParagraphElement>(null);
  const update = (v: number[]) => {
    setUndo(values);
    pick(current, ...v);
  };
  const change = () => {
    setUndo(undefined);
    pick(key, 1 - s);
    requestAnimationFrame(() => description.current?.focus());
  };
  return (
    <div className="ac-stack">
      <p ref={description} tabIndex={-1}>
        <strong>Situació {s + 1} de 2. </strong>
        {lab.objective[s]}
      </p>
      <div className="ac-lab">
        <div className="ac-lab-controls">
          {lab.controls.map((field, i) => (
            <Setting
              key={field.label}
              field={field}
              value={values[i]}
              onChange={(n) => update(values.map((v, j) => (j === i ? n : v)))}
            />
          ))}
        </div>
        <div className="ac-stack">
          <Result value={result} />
          <div className={'ac-note ' + (result.pass ? 'ac-success' : '')} role="status" aria-atomic="true">
            <strong>
              {result.pass ? 'Objectiu assolit · ' : ''}
              {result.result}
            </strong>
            <p>{result.why}</p>
          </div>
        </div>
      </div>
      <div className="ac-actions">
        <button className="ac-btn ac-soft" type="button" onClick={() => pick(current + '-saved', ...values)}>
          {stored?.length ? 'Actualitza la referència' : 'Fixa el resultat per comparar'}
        </button>
        <button
          className="ac-link"
          type="button"
          disabled={!undo}
          onClick={() => {
            if (undo) pick(current, ...undo);
            setUndo(undefined);
          }}
        >
          Desfés l’últim canvi
        </button>
        <button className="ac-link" type="button" onClick={() => update(cleanValues(lab))}>
          Restableix els controls
        </button>
      </div>
      {!!stored?.length && (
        <div className="ac-compare">
          <div role="status">
            <strong>Referència guardada · </strong>
            {lab.run(cleanValues(lab, stored), s).result}
          </div>
          <details>
            <summary>Consulta la prova anterior</summary>
            <Result value={lab.run(cleanValues(lab, stored), s)} />
          </details>
        </div>
      )}
      <details>
        <summary>Una pista per interpretar el resultat</summary>
        <p>{lab.tip}</p>
      </details>
      <div className="ac-actions">
        <button type="button" className="ac-btn ac-soft" onClick={change}>
          {s ? 'Recupera la primera situació' : 'Prova la segona situació'} →
        </button>
        <Link to={missionLink(m, lab.focus, 'guide')} className="ac-link">
          Practica el bloc {lab.focus}
        </Link>
      </div>
      <p className="ac-small">
        Simulació amb dades fictícies. Pots experimentar i reprendre-la. El progrés es comprova al cas autònom.
      </p>
    </div>
  );
}
