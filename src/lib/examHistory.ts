import { canLeaveExam, onExamExit } from './examExit';

type Position = { browser?: number; router?: number };

function position(): Position {
  // Native hash changes can have a null history.state. Older browsers expose
  // only the router index for entries created by React Router.
  const navigation = (window as Window & {
    navigation?: { currentEntry?: { index: number } };
  }).navigation;
  return { browser: navigation?.currentEntry?.index, router: history.state?.idx };
}

export function returnDistance(origin: Position, destination: Position) {
  for (const key of ['browser', 'router'] as const) {
    const from = origin[key];
    const to = destination[key];
    if (from !== undefined && to !== undefined && Number.isSafeInteger(from) &&
        Number.isSafeInteger(to) && from >= 0 && to >= 0 && from !== to) return from - to;
  }
  return null;
}

export function guardExamHistory() {
  const origin = position();
  let restore: { x: number; y: number; focus: Element | null } | null = null;
  let frame = 0;
  function onPop(event: PopStateEvent) {
    if (/^#\/exam(?:[?#]|$)/.test(location.hash)) {
      const previous = restore;
      restore = null;
      if (previous) {
        frame = requestAnimationFrame(() => {
          if (previous.focus instanceof HTMLElement && previous.focus.isConnected)
            previous.focus.focus({ preventScroll: true });
          window.scrollTo({ left: previous.x, top: previous.y, behavior: 'instant' });
        });
      }
      return;
    }
    const distance = returnDistance(origin, position());
    if (distance === null || canLeaveExam()) return;
    // popstate fires after traversal. Keep HashRouter from unmounting the
    // running attempt and return to the original entry without pushing a copy.
    event.stopImmediatePropagation();
    restore = { x: window.scrollX, y: window.scrollY, focus: document.activeElement };
    history.go(distance);
  }
  const remove = onExamExit(onPop);
  return () => {
    remove();
    cancelAnimationFrame(frame);
  };
}
