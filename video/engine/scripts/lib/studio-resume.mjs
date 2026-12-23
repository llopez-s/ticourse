// What the studio's positional arguments ask for. After a pause, `reanudar` goes on with the stored request and
// `reanudar <fase>` runs another phase first: a plain phase stays blocked, so a pause also stops chained orders.
import { existsSync, readFileSync, unlinkSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const control = ['doctor', 'validar', 'estado', 'revisar', 'pausa', 'reanudar'];

/** @returns {{phase: string, resume: boolean} | null} null when the arguments make no sense. */
export function parsePhase(positionals, phases) {
  const [first = 'producir', other] = positionals;
  if (!phases.includes(first) || positionals.length > 2) return null;
  if (other === undefined) return { phase: first, resume: first === 'reanudar' };
  if (first !== 'reanudar' || !phases.includes(other) || control.includes(other)) return null;
  return { phase: other, resume: true };
}

/**
 * Fields of the paused request that the new one keeps. Another phase keeps the design and the profile that the
 * caches depend on (threads and batch change the voice), never the scene, take or poses it was limited to.
 */
export function resumed(old, phase) {
  if (phase === 'reanudar') {
    if (!old) throw Error('No hay ninguna orden guardada. Usa «reanudar <fase>» con la fase que quieras hacer.');
    return old;
  }
  const { designFile, threads, batch, sharedLibrary, compact } = old ?? {};
  return { designFile, threads, batch, sharedLibrary, compact };
}

export function pausedMessage(old, phase) {
  const first = old ? `Trabajo en pausa · ${old.phase}. Usa «reanudar» para seguir, o ` : 'Trabajo en pausa. Usa ';
  return first + `«reanudar ${phase}» para hacer antes esta fase.`;
}

/** The files of one work folder that remember a paused request while another phase goes first. */
export function detour(work) {
  const [pause, job, aside] = ['pausa', 'solicitud.json', 'solicitud-pausada.json'].map((name) => join(work, name));
  return {
    /** Lift the pause. A second detour, or one that failed, never replaces the first request set aside. */
    begin(phase) {
      if (!existsSync(pause)) return;
      if (phase !== 'reanudar' && existsSync(job) && !existsSync(aside)) writeFileSync(aside, readFileSync(job));
      unlinkSync(pause);
    },
    /** After a phase that ended well: put the paused request back, unless that phase was the same work. */
    end(phase) {
      if (!existsSync(aside)) return null;
      const old = JSON.parse(readFileSync(aside, 'utf8'));
      const pending = ![old.phase, 'producir'].includes(phase);
      if (pending) {
        writeFileSync(job, readFileSync(aside));
        writeFileSync(pause, JSON.stringify({ cause: 'Trabajo pendiente', phase: old.phase }));
      }
      unlinkSync(aside);
      return pending ? `Sigue pendiente el trabajo en pausa · ${old.phase}. Usa «reanudar» para continuarlo.` : null;
    },
  };
}
