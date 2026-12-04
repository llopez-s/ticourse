import { StrictMode } from 'react';
import { flushSync } from 'react-dom';
import { createRoot } from 'react-dom/client';
import App from './App';
import { reconcilePersistedReset, useStore } from './lib/store';
import type { TrackId } from './lib/types';

const NAV_SCROLL_AREAS = ['aside', 'header nav'];
const FOCUS_AREAS = ['header nav', 'header', 'aside', 'main'];

function restoreDashboardFocus(
  root: HTMLElement,
  previous: HTMLElement,
  area: string | undefined,
  track?: TrackId,
) {
  const scope = area ? root.querySelector(area) : root;
  if (!scope) return;

  let target: HTMLElement | null | undefined;
  if (previous.matches('main')) {
    target = root.querySelector('main');
  } else if (previous.dataset.track) {
    target = scope.querySelector<HTMLButtonElement>('[data-track="' + (track ?? previous.dataset.track) + '"]');
  } else if (previous instanceof HTMLAnchorElement) {
    const href = previous.getAttribute('href');
    const links = Array.from(scope.querySelectorAll<HTMLAnchorElement>('a[href]'))
      .filter((link) => link.getAttribute('href') === href);
    target = links.find((link) =>
      link.getAttribute('aria-label') === previous.getAttribute('aria-label') &&
      link.textContent?.trim() === previous.textContent?.trim(),
    ) ?? links[0];
  }
  target?.focus({ preventScroll: true });
}

export function mountApp(root: HTMLElement, track?: TrackId) {
  reconcilePersistedReset();
  if (track && track !== useStore.getState().track) useStore.getState().setTrack(track);

  const replacingShell = root.childElementCount > 0;
  const continueDashboard = replacingShell && (!location.hash || location.hash === '#/');
  const focused = document.activeElement;
  const startupFocus = continueDashboard && focused instanceof HTMLElement && root.contains(focused)
    ? focused
    : undefined;
  const focusArea = FOCUS_AREAS.find((selector) => startupFocus?.closest(selector));
  const scroll = continueDashboard ? { left: window.scrollX, top: window.scrollY } : undefined;
  const navScroll = continueDashboard
    ? NAV_SCROLL_AREAS.map((selector) => {
        const node = root.querySelector(selector);
        return { selector, left: node?.scrollLeft ?? 0, top: node?.scrollTop ?? 0 };
      })
    : [];

  const client = createRoot(root);
  const render = () => client.render(
    <StrictMode>
      <App />
    </StrictMode>,
  );

  // Replace the visible dashboard before yielding after the startup handlers are removed.
  if (replacingShell) flushSync(render);
  else render();

  if (startupFocus) restoreDashboardFocus(root, startupFocus, focusArea, track);
  for (const { selector, left, top } of navScroll) {
    root.querySelector(selector)?.scrollTo({ left, top, behavior: 'instant' });
  }
  if (scroll) window.scrollTo({ ...scroll, behavior: 'instant' });
}
