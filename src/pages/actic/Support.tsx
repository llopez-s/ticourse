import { useId, useRef, useState } from 'react';
import { SUPPORT } from '../../data/actic/support';
import { SYLLABUS, type Mission } from '../../data/actic/curriculum';
import { register, write } from '../../lib/actic/progress';
import { shuffle } from '../../lib/util';

export default function Support({
  mission,
  onOpen,
  label = 'Repassa el nivell 2',
}: {
  mission: Mission;
  onOpen?: () => void;
  label?: string;
}) {
  const box = useRef<HTMLDialogElement>(null);
  const button = useRef<HTMLButtonElement>(null);
  const title = useId();
  const [picked, setPicked] = useState<number>();
  const tip = SUPPORT[mission.code];
  if (!tip) return null;
  return (
    <>
      <button
        className="ac-btn ac-soft"
        ref={button}
        aria-haspopup="dialog"
        type="button"
        onClick={() => {
          setPicked(undefined);
          onOpen?.();
          box.current?.showModal();
        }}
      >
        {label}
      </button>
      <dialog className="ac-dialog" ref={box} aria-labelledby={title} onClose={() => button.current?.focus()}>
        <div className="ac-stack">
          <p className="ac-label">Reforç · Nivell 2</p>
          <h2 id={title}>{mission.base}</h2>
          <p>{tip.example}</p>
          <fieldset className="ac-stack">
            <legend>{tip.question}</legend>
            {shuffle(
              tip.options.map((_, i) => i),
              'N2.' + mission.id,
            ).map((i) => (
              <button
                type="button"
                key={i}
                className="ac-answer"
                aria-pressed={i === picked}
                onClick={() => {
                  setPicked(i);
                  write((b) =>
                    register(b, [
                      {
                        source: 'base',
                        code: tip.code,
                        activity: 'base-' + mission.id,
                        helped: true,
                        score: i === 0 ? 1 : 0,
                      },
                    ]),
                  );
                }}
              >
                {tip.options[i]}
              </button>
            ))}
          </fieldset>
          <div role="status">
            {picked !== undefined && (
              <p className={picked === 0 ? 'ac-ok' : 'ac-warn'}>
                {picked === 0 ? 'Molt bé. ' : 'Torna-ho a pensar. '}
                {tip.why}
              </p>
            )}
          </div>
          <a className="ac-link ac-small" href={SYLLABUS + '#page=' + tip.page} target="_blank" rel="noreferrer">
            Nivell 2 · {tip.code} · Font en una pestanya nova
          </a>
          <button className="ac-btn" type="button" onClick={() => box.current?.close()}>
            Torna a la tasca
          </button>
        </div>
      </dialog>
    </>
  );
}
