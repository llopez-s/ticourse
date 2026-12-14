// HashRouter navigation does not unload the document. Read the mounted
// exam marker at the moment of navigation, before changing the active track.
export function canLeaveExam() {
  return !document.querySelector('[data-unsaved-exam]') ||
    window.confirm('¿Salir del examen sin terminar? Perderás este intento y no se guardará la nota. Pulsa Cancelar para seguir respondiendo.');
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
