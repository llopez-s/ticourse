import { useState, useEffect, useRef } from 'react';
import { Link } from 'react-router-dom';
import { DISTRICTS, missionFor } from '../../data/actic/curriculum';
import type { ExamDraft, Finished, Form } from '../../lib/actic/book';
import { useWorkbook, missionLink, write } from '../../lib/actic/progress';
import {
  filled,
  NAMES,
  decimal,
  percentage,
  passes,
  emptyAnswer,
  readyToValidate,
} from '../../lib/actic/assessment';
import {
  type Bank,
  type Interaction,
  completeSet,
  draw,
  startDraft,
  dirty,
  endAt,
  grade,
  MAX_POINTS,
} from '../../lib/actic/exam';
import { fetchBank, dispatchExam } from '../../lib/actic/examSession';
import { useStore } from '../../lib/store';
import Controls, { Solution } from './Controls';
import ExamRules from './ExamRules';

const title = (form: Form) => (form === 'extra' ? 'Prova addicional' : 'Simulacre ' + form);
const focusTitle = (element: HTMLHeadingElement | null) => {
  element?.focus({ preventScroll: true });
};
const when = (ms: number) => new Date(ms).toLocaleString('ca-ES', { dateStyle: 'medium', timeStyle: 'short' });
const panels: Form[] = ['A', 'B', 'extra'];

export default function Exam() {
  const { book: b, issue } = useWorkbook();
  const [chosen, setChosen] = useState<Form>();
  const [minutes, setMinutes] = useState<100 | 125>(100);
  const [review, setReview] = useState<string>();
  const [seed, setSeed] = useState('');
  const [retry, setRetry] = useState(0);
  const [ready, setReady] = useState<{ form: Form; data: Bank } | null>(null);
  const [failed, setFailed] = useState(false);
  const past = b.history.find((d) => d.id === review);
  const form = b.active?.form ?? past?.form ?? chosen;
  const bank = ready?.form === form ? ready?.data : undefined;
  const shared = useStore((s) => s.exams).filter((e) => e.track === 'actic');
  const outside = shared.filter((e) => !b.history.some((h) => new Date(h.started).toISOString() === e.date));
  useEffect(() => {
    if (!form || ready?.form === form) return;
    let disposed = false;
    setFailed(false);
    fetchBank(form).then(
      (data) => {
        if (!disposed) setReady({ form, data });
      },
      () => {
        if (!disposed) setFailed(true);
      },
    );
    return () => {
      disposed = true;
    };
  }, [form, retry, ready?.form]);
  useEffect(() => {
    window.scrollTo(0, 0);
  }, [review, form, b.active?.id]);
  const close = () => {
    setReview(undefined);
    setChosen(undefined);
    setFailed(false);
  };
  const choose = (value: Form) => {
    setFailed(false);
    setSeed(Date.now().toString(36) + '-' + Math.random().toString(36).slice(2, 10));
    setChosen(value);
  };
  if (activeBankProblem()) {
    return (
      <div className="ac-stack ac-page">
        <h1>Simulacres</h1>
        <p role="alert" className="ac-note ac-retry">
          No s’han pogut preparar les 60 activitats.
          {b.active
            ? ' Es conserva l’intent i l’hora límit original.'
            : past
              ? ' Es conserva el resultat.'
              : ' El rellotge encara no ha començat.'}
        </p>
        <div className="ac-actions">
          <button
            type="button"
            className="ac-btn"
            onClick={() => {
              setReady(null);
              setFailed(false);
              setRetry((v) => v + 1);
            }}
          >
            Torna-ho a provar
          </button>
          {!b.active && (
            <button type="button" className="ac-btn ac-soft" onClick={close}>
              Torna a les proves
            </button>
          )}
          <Link className="ac-link" to="/quiz/ac1m3">
            Fes una pràctica curta de reserves
          </Link>
        </div>
      </div>
    );
  }
  function activeBankProblem() {
    if (!form) return false;
    if (failed) return true;
    if (!bank) return false;
    const saved = b.active ?? past;
    return saved ? !completeSet(bank, form, saved.ids) : !draw(bank, form, b.history, seed);
  }
  if (form && !bank)
    return (
      <div className="ac-stack">
        <h1>{title(form)}</h1>
        <p role="status">
          {b.active
            ? 'Recuperant l’intent amb l’hora límit original…'
            : past
              ? 'Carregant la revisió…'
              : 'Preparant les 60 activitats. El temps encara no compta.'}
        </p>
        {!b.active && (
          <button type="button" className="ac-link" onClick={close}>
            Torna a les proves
          </button>
        )}
      </div>
    );
  if (b.active && bank)
    return (
      <Live
        bank={bank}
        d={b.active}
        unsaved={!!issue}
        done={(id) => {
          setChosen(undefined);
          setReview(id);
        }}
      />
    );
  if (past && bank) return <Results result={past} bank={bank} close={close} />;
  if (chosen && bank) {
    const next = draw(bank, chosen, b.history, seed)!;
    return (
      <div className="ac-stack ac-page">
        <button type="button" className="ac-link" onClick={close}>
          ← Totes les proves
        </button>
        <h1 tabIndex={-1} ref={focusTitle}>
          {title(chosen)}
        </h1>
        <section className="ac-card ac-stack">
          <h2>60 activitats preparades</h2>
          <p>
            En començar, el temps corre encara que surtis de la pàgina. Pots reprendre la prova en aquest
            navegador. No es mostren pistes ni solucions fins al final.
          </p>
          {!!next.repeated && (
            <p role="alert" className="ac-note ac-retry">
              Ja has vist {next.repeated} d’aquestes activitats. La repetició serveix d’entrenament i pot afavorir
              la puntuació.
            </p>
          )}
          <fieldset className="ac-rules">
            <legend>Temps disponible</legend>
            {([100, 125] as const).map((t) => (
              <label className="ac-answer" key={t}>
                <input type="radio" name="temps" checked={minutes === t} onChange={() => setMinutes(t)} />
                {t === 100 ? 'Ordinari · 100 minuts' : 'Ampliat · 125 minuts'}
              </label>
            ))}
          </fieldset>
          {!!issue && (
            <p className="ac-warn">
              En aquest navegador la represa no està garantida. Pots fer la prova en una sola sessió.
            </p>
          )}
          <button
            type="button"
            className="ac-btn"
            onClick={() => {
              const draft = startDraft(bank, chosen, b.history, seed, minutes, Date.now());
              if (draft)
                write((prev) =>
                  prev.active || prev.history.length !== b.history.length ? prev : { ...prev, active: draft },
                );
            }}
          >
            Comença el simulacre · {minutes} min
          </button>
        </section>
        <ExamRules />
      </div>
    );
  }
  return (
    <div className="ac-stack ac-page">
      <div>
        <p className="ac-label">Nivell 3 · Pràctica independent</p>
        <h1>Simulacres</h1>
      </div>
      <p>
        Hi ha 60 activitats per prova. Disposes de 100 minuts o de 125 amb temps ampliat. El resultat ponderat és
        orientatiu. Reserva uns 50 minuts per revisar cada prova.
      </p>
      <ExamRules />
      <div className="ac-stack">
        {panels.map((f) => {
          const used = b.history.filter((h) => h.form === f).length;
          return (
            <section className="ac-card ac-stack" key={f}>
              <div className="ac-spread">
                <h2>{title(f)}</h2>
                <span className="ac-small">
                  {used ? used + (used === 1 ? ' intent' : ' intents') : 'Sense estrenar'}
                </span>
              </div>
              <p>
                {f === 'A'
                  ? 'Posa a prova les cinc àrees. Després, recupera els objectius amb més dificultats a la llibreta.'
                  : f === 'B'
                    ? 'Reserva aquesta prova per comprovar el progrés amb casos diferents dels del simulacre A.'
                    : 'Combina 60 casos d’un fons de 180. Les tres primeres proves addicionals no repeteixen activitats entre si.'}
              </p>
              <button type="button" className="ac-btn ac-soft" onClick={() => choose(f)}>
                {f === 'extra' ? 'Prepara una prova addicional' : 'Prepara el simulacre ' + f}
              </button>
            </section>
          );
        })}
      </div>
      <h2>Historial i revisió</h2>
      {!b.history.length && !outside.length && <p>Quan tanquis una prova podràs revisar-la aquí.</p>}
      {[...b.history].reverse().map((h) => (
        <div key={h.id} className="ac-card ac-stack">
          <p className="ac-small">
            {when(h.started)} · {h.minutes} min · {title(h.form)}
          </p>
          <strong>
            {decimal(h.points)} / {MAX_POINTS} · {percentage(h.points, MAX_POINTS)}
          </strong>
          <button
            className="ac-link"
            type="button"
            onClick={() => {
              setFailed(false);
              setReview(h.id);
            }}
          >
            Revisa les respostes
          </button>
        </div>
      ))}
      {outside.map((e) => (
        <p key={e.date} className="ac-small">
          {when(Date.parse(e.date))} · {decimal(e.pct)} % · Resum sincronitzat. El detall és al navegador d’origen
          o a la còpia exportada.
        </p>
      ))}
      <p className="ac-small">
        Activitats originals d’Alertópolis. Els fitxers són locals al navegador i es poden inspeccionar. Compara
        intents amb la mateixa durada. Repetir un cas pot fer pujar la nota.
      </p>
    </div>
  );
}

function countdown(seconds: number) {
  const n = Math.max(seconds, 0);
  return Math.floor(n / 60) + ':' + String(n % 60).padStart(2, '0');
}

function Live({
  bank,
  d,
  unsaved,
  done,
}: {
  bank: Bank;
  d: ExamDraft;
  unsaved: boolean;
  done: (id: string) => void;
}) {
  const [now, setNow] = useState(Date.now);
  const i = d.cursor;
  const deadline = endAt(d);
  const seconds = Math.ceil((deadline - now) / 1000);
  const task = bank[d.ids[i]];
  const registered = Object.values(d.saved).filter(filled).length;
  const ref = useRef<HTMLHeadingElement>(null);
  const box = useRef<HTMLDialogElement>(null);
  const action = (event: Interaction) => {
    const closed = dispatchExam(bank, d, event);
    if (closed) done(closed.id);
  };
  useEffect(() => {
    const update = () => {
      const next = Date.now();
      setNow(next);
      if (next >= deadline) action({ type: 'tick' });
    };
    update();
    const timer = window.setInterval(update, 500);
    document.addEventListener('visibilitychange', update);
    window.addEventListener('pageshow', update);
    const guard = (e: BeforeUnloadEvent) => {
      if (unsaved) {
        e.preventDefault();
        e.returnValue = true;
      }
    };
    window.addEventListener('beforeunload', guard);
    return () => {
      clearInterval(timer);
      document.removeEventListener('visibilitychange', update);
      window.removeEventListener('pageshow', update);
      window.removeEventListener('beforeunload', guard);
    };
  }, [d, deadline, unsaved]);
  useEffect(() => {
    ref.current?.focus();
  }, [i]);
  return (
    <div className="ac-stack ac-page ac-live" data-actic-clock="" data-unsaved-exam={unsaved ? '' : undefined}>
      <h1>{title(d.form)}</h1>
      <div className="ac-exambar">
        <div>
          <p className="ac-label">Temps restant</p>
          <b role="timer" className={seconds <= 300 ? 'ac-warn' : ''}>
            {countdown(seconds)}
          </b>
        </div>
        <span>
          {registered} / 60 registrades
          <br />
          {d.validated.length} validades
        </span>
        <button type="button" className="ac-btn ac-soft" onClick={() => box.current?.showModal()}>
          Acaba
        </button>
      </div>
      <div className="sr-only" role="status">
        {seconds <= 60 ? 'Queda un minut o menys' : seconds <= 300 ? 'Queden cinc minuts o menys' : ''}
      </div>
      <section className="ac-card ac-stack">
        <div className="ac-spread">
          <p className="ac-label">
            Activitat {i + 1} de 60 · {NAMES[task.kind]}
          </p>
          <button
            type="button"
            className="ac-link"
            aria-pressed={d.flagged.includes(i)}
            onClick={() => action({ type: 'flag' })}
          >
            {d.flagged.includes(i) ? '★ Treu la marca' : '☆ Marca per revisar'}
          </button>
        </div>
        <h2 ref={ref} tabIndex={-1}>
          {task.prompt}
        </h2>
        <Controls
          key={i}
          task={task}
          answer={d.edit}
          seed={d.id + '-' + d.ids[i]}
          change={(answer) => action({ type: 'edit', answer })}
        />
        <div className="ac-spread">
          <p className="ac-small" role="status">
            {dirty(d)
              ? 'Canvi pendent. Valida o navega per registrar-lo.'
              : d.validated.includes(i)
                ? 'Validada'
                : filled(d.saved[i])
                  ? 'Resposta registrada'
                  : 'En blanc'}
          </p>
          {task.kind !== 'steps' && filled(d.edit) && (
            <button
              type="button"
              className="ac-link"
              onClick={() => action({ type: 'edit', answer: emptyAnswer() })}
            >
              Deixa en blanc
            </button>
          )}
        </div>
        <div className="ac-actions">
          <button
            type="button"
            className="ac-btn ac-soft"
            disabled={i === 0}
            onClick={() => action({ type: 'move', index: i - 1 })}
          >
            ← Anterior
          </button>
          <button
            type="button"
            className="ac-btn"
            disabled={!readyToValidate(task, d.edit)}
            onClick={() => action({ type: 'validate' })}
          >
            {d.validated.length === 59 && !d.validated.includes(i) ? 'Valida i acaba' : 'Valida'}
          </button>
          <button
            type="button"
            className="ac-btn ac-soft"
            disabled={i === 59}
            onClick={() => action({ type: 'move', index: i + 1 })}
          >
            Següent →
          </button>
        </div>
      </section>
      <nav className="ac-stack" aria-label="Navega per les activitats">
        <p className="ac-small">✓ Validada · • Registrada · ★ Marcada per revisar ({d.flagged.length})</p>
        <div className="ac-numbers">
          {d.ids.map((id, j) => {
            const flag = d.flagged.includes(j),
              valid = d.validated.includes(j),
              saved = filled(d.saved[j]);
            return (
              <button
                key={id}
                type="button"
                aria-current={j === i ? 'step' : undefined}
                data-valid={valid}
                aria-label={
                  'Activitat ' +
                  (j + 1) +
                  (valid ? ', validada' : saved ? ', registrada' : ', en blanc') +
                  (flag ? ', marcada' : '')
                }
                onClick={() => action({ type: 'move', index: j })}
              >
                {j + 1}
                <small>
                  {flag ? '★' : ''}
                  {valid ? '✓' : saved ? '•' : ''}
                </small>
              </button>
            );
          })}
        </div>
      </nav>
      <dialog ref={box} className="ac-dialog" aria-labelledby="final">
        <div className="ac-stack">
          <h2 id="final">Vols acabar la prova?</h2>
          <p>
            Hi ha {d.validated.length} activitats validades i {d.flagged.length} marques de revisió. En confirmar
            també es registra la resposta visible. Ja no podràs fer canvis.
          </p>
          <p>El rellotge segueix corrent · {countdown(seconds)}</p>
          <div className="ac-actions">
            <button type="button" className="ac-btn ac-soft" onClick={() => box.current?.close()}>
              Continua la prova
            </button>
            <button type="button" className="ac-btn" onClick={() => action({ type: 'finish' })}>
              Confirma i acaba
            </button>
          </div>
        </div>
      </dialog>
    </div>
  );
}

function Results({ result, bank, close }: { result: Finished; bank: Bank; close: () => void }) {
  const [filter, setFilter] = useState<'all' | 'misses'>('misses');
  const g = grade(bank, result);
  const met = passes(g.earned, MAX_POINTS);
  const targets = g.results.filter((row) => row.portion < 1);
  const elapsed = Math.max(0, Math.round((result.closed - result.started) / 1000));
  return (
    <div className="ac-stack ac-page">
      <button className="ac-link" type="button" onClick={close}>
        ← Totes les proves
      </button>
      <div>
        <p className="ac-label">
          {title(result.form)} · {when(result.started)}
        </p>
        <h1 tabIndex={-1} ref={focusTitle}>
          Resultat i revisió
        </h1>
      </div>
      <section className={'ac-card ac-stack ' + (met ? 'ac-success' : 'ac-retry')}>
        <h2>
          {decimal(g.earned)} / {MAX_POINTS} punts · {percentage(g.earned, MAX_POINTS)}
        </h2>
        <strong>
          {met ? 'Has assolit el llindar orientatiu del 70 %.' : 'Encara no has arribat als 399 punts.'}
        </strong>
        <p>
          {result.end === 'timeout'
            ? 'Temps exhaurit. Només s’han corregit les respostes registrades.'
            : result.end === 'manual'
              ? 'Has acabat la prova.'
              : 'Has validat totes les activitats.'}
        </p>
        <p>
          {g.perfect} completes · {60 - g.perfect - g.blank} amb punts perduts · {g.blank} en blanc
        </p>
        <p className="ac-small">
          Temps emprat · {countdown(elapsed)} de {result.minutes} minuts. És una simulació independent, sense valor
          acreditatiu.
        </p>
      </section>
      <section className="ac-card ac-stack">
        <h2>Per àrees</h2>
        {g.sections.map((s) => (
          <div className="ac-join" key={s.area}>
            <strong>{DISTRICTS[s.area - 1].domain}</strong>
            <div className="ac-spread">
              <span>
                {decimal(s.earned)} de {s.maximum} · {percentage(s.earned, s.maximum)}
              </span>
              {!passes(s.earned, s.maximum) && (
                <Link className="ac-link" to={'/section/ac' + s.area}>
                  Repassa l’àrea
                </Link>
              )}
            </div>
          </div>
        ))}
      </section>
      {g.blank === 60 ? (
        <div className="ac-card ac-stack">
          <p>
            Has deixat la prova en blanc. La pots revisar aquí. Aquesta prova no canvia el pla de repàs ni dona
            punts d’experiència.
          </p>
          <Link className="ac-btn" to="/">
            Torna al pla d’avui
          </Link>
        </div>
      ) : (
        <>
          <p>
            Dedica 15 minuts a identificar errors, 25 a provar altres casos i 10 a planificar el repàs. A la
            llibreta trobaràs activitats de les missions relacionades.
          </p>
          <Link className="ac-btn" to="/errors">
            Ves a la llibreta
          </Link>
        </>
      )}
      <ExamRules />
      <div className="ac-actions ac-times" role="group" aria-label="Filtre de revisió">
        <button type="button" aria-pressed={filter === 'misses'} onClick={() => setFilter('misses')}>
          Punts perduts ({targets.length})
        </button>
        <button type="button" aria-pressed={filter === 'all'} onClick={() => setFilter('all')}>
          Totes (60)
        </button>
      </div>
      {(filter === 'misses' ? targets : g.results).map(({ task, i, answer, earned, maximum }) => (
        <details className="ac-card" key={i}>
          <summary>
            {i + 1}. {task.prompt} · {decimal(earned)}/{maximum}
          </summary>
          <div className="ac-stack">
            <Solution task={task} answer={answer} score />
            <Link className="ac-link" to={missionLink(missionFor(task.indicator), task.indicator, 'guide')}>
              Practica l’objectiu {task.indicator} amb un altre cas
            </Link>
          </div>
        </details>
      ))}
    </div>
  );
}
