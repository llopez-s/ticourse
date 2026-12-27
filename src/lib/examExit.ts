// HashRouter navigation does not unload the document. Read the mounted
// exam marker at the moment of navigation, before changing the active track.
export function canLeaveExam() {
  if (document.querySelector('[data-actic-clock]')) {
    return window.confirm(document.querySelector('[data-unsaved-exam]')
      ? 'Vols sortir? No s’ha pogut desar l’intent i pots perdre els canvis.'
      : 'Vols sortir del simulacre? Pots tornar-hi des del mateix navegador, però el rellotge continuarà corrent.');
  }
  if (document.querySelector('[data-unsaved-exam]'))
    return window.confirm('¿Salir del examen sin terminar? Perderás este intento y no se guardará la nota. Pulsa Cancelar para seguir respondiendo.');
  // A stored attempt survives, but its clock is real time and keeps running.
  return !document.querySelector('[data-saved-exam]') ||
    window.confirm('¿Salir del examen? El intento queda guardado en este navegador y podrás continuarlo desde Examen, pero su reloj sigue corriendo. Pulsa Cancelar para seguir respondiendo.');
}

// Window listeners can run in registration order even during capture.
// Subscribe in Layout before HashRouter attaches its own layout effect.
// Only an active common exam installs a handler.
type Handler = (event: PopStateEvent) => void;
let handler: Handler | undefined;

export function listenForExamExit() {
  const check = (event: PopStateEvent) => handler?.(event);
  window.addEventListener('popstate', check);
  return () => window.removeEventListener('popstate', check);
}

export function onExamExit(check: Handler) {
  handler = check;
  return () => { if (handler === check) handler = undefined; };
}
