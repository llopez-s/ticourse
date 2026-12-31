import { useMemo, type ReactNode } from 'react';
import { Link } from 'react-router-dom';
import { DISTRICTS, MISSIONS } from '../../data/actic/curriculum';
import { duration } from '../../data/actic/calendar';
import {
  blockMinutes,
  FULL_MINUTES,
  itinerary,
  setCredit,
  type Itinerary,
  type Origin,
} from '../../lib/actic/credits';
import { missionLink, useBook, write } from '../../lib/actic/progress';
import { useStore } from '../../lib/store';

const ORIGINS: Record<Origin, string> = {
  diagnosis: 'Resolt en una prova o a la diagnosi',
  test: 'Inclòs en una prova superada',
  exam: 'Encertat en un simulacre',
  challenge: 'Encertat en un repte',
};

export function useItinerary() {
  const b = useBook();
  const lessons = useStore((s) => s.lessons);
  return useMemo(() => itinerary(b, lessons), [b, lessons]);
}

export function useReadyDistrict(plan: Itinerary) {
  const bosses = useStore((s) => s.bosses);
  return DISTRICTS.find(
    (d) =>
      !(bosses[d.id] >= 80) &&
      MISSIONS.filter((m) => m.sectionId === d.id).every((m) => plan.covered.has(m.id)),
  );
}

// The common navigation loads this only on the ACTIC track.
export function ActicProgress({ children }: { children: (covered: ReadonlySet<string>) => ReactNode }) {
  const plan = useItinerary();
  return <>{children(plan.covered)}</>;
}

export function CreditToggle({ code, active }: { code: string; active: boolean }) {
  const text = active ? 'Torna a incloure el bloc' : 'Convalida el bloc';
  return (
    <button
      type="button"
      className="ac-link ac-small"
      aria-label={text + ' ' + code}
      onClick={() => write((prev) => setCredit(prev, code, !active))}
    >
      {text}
    </button>
  );
}

export function CreditSummary({ plan, manage = false }: { plan: Itinerary; manage?: boolean }) {
  const count = plan.credits.size;
  return (
    <div className="ac-credit ac-stack">
      <div role="status" aria-atomic="true" className="ac-credit-totals">
        <div>
          <span className="ac-label">Durada del teu itinerari</span>
          <div className="ac-credit-duration">{duration(plan.total)}</div>
          <span className="ac-small">{plan.weeks} setmanes de fins a 5 h</span>
        </div>
        <div>
          <strong className="ac-ok">
            {count} {count === 1 ? 'bloc convalidat' : 'blocs convalidats'}
          </strong>
          <p>
            Estalvi de {duration(plan.saved)} sobre les {duration(FULL_MINUTES)} inicials
          </p>
          <div className="ac-credit-bar" aria-hidden="true">
            <span style={{ width: (100 * plan.saved) / FULL_MINUTES + '%' }} />
          </div>
        </div>
      </div>
      {manage && !!plan.passed.size && (
        <details className="no-print">
          <summary>Revisa les convalidacions</summary>
          <p className="ac-small">
            Cada bloc es resta una sola vegada. Si el vols tornar a incloure al pla, conserves l’encert i el
            podràs convalidar de nou.
          </p>
          {DISTRICTS.map((d) => {
            const rows = MISSIONS.filter((m) => m.sectionId === d.id).flatMap((m) =>
              m.aims.filter((a) => plan.passed.has(a.code)).map((a) => ({ m, a })),
            );
            if (!rows.length) return null;
            return (
              <div key={d.id} data-area={d.num} className="ac-credit-group">
                <p className="ac-label">{d.name}</p>
                <ul>
                  {rows.map(({ m, a }) => (
                    <li key={a.code} className="ac-spread">
                      <div>
                        <Link className="ac-link" to={missionLink(m, a.code, 'demo')}>
                          {a.code} · {a.title}
                        </Link>
                        <p className="ac-small">
                          {plan.credits.has(a.code) ? 'Convalidat' : 'Inclòs al pla'} ·{' '}
                          {duration(blockMinutes[a.code])} · {ORIGINS[plan.origins.get(a.code)!]}
                        </p>
                      </div>
                      <CreditToggle code={a.code} active={plan.credits.has(a.code)} />
                    </li>
                  ))}
                </ul>
              </div>
            );
          })}
        </details>
      )}
    </div>
  );
}
