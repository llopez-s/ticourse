import './index.css';
import { parseTrackId, trackByKey } from './data/trackIds';
import { questsForDate } from './data/quests';
import { PROFILE_RESET_STORAGE_KEY, PROFILE_STORAGE_KEY, SYNC_STORAGE_KEY } from './lib/storageKeys';
import type { TrackId } from './lib/types';
import { todayStr } from './lib/util';

const root = document.getElementById('root')!;
const template = document.querySelector<HTMLTemplateElement>('#initial-dashboard');

function isDashboard() {
  return !location.hash || location.hash === '#/';
}

function readDashboardStorage() {
  try {
    const profile = localStorage.getItem(PROFILE_STORAGE_KEY);
    const sync = JSON.parse(localStorage.getItem(SYNC_STORAGE_KEY) ?? 'null');
    const reset = Number(localStorage.getItem(PROFILE_RESET_STORAGE_KEY));
    const resetPending = Number.isSafeInteger(reset) && reset > 0 &&
      reset > (JSON.parse(profile ?? 'null')?.state?.resetGeneration ?? 0);
    return { hasProfile: Boolean(profile), syncConfigured: Boolean(sync?.state?.code), resetPending };
  } catch {
    return undefined;
  }
}

function trackButton(target: EventTarget | null) {
  return target instanceof Element ? target.closest<HTMLButtonElement>('button[data-track]') : null;
}

let nextTrack: TrackId | undefined;
const startup = new AbortController();

function enableStartupNavigation() {
  root.addEventListener('click', (event) => {
    const button = trackButton(event.target);
    if (button) nextTrack = parseTrackId(button.dataset.track);
    if (event.target instanceof Element && event.target.closest('a[href="#contenido"]')) {
      event.preventDefault();
      root.querySelector('main')?.focus();
    }
  }, { signal: startup.signal });
  root.addEventListener('keydown', (event) => {
    const button = trackButton(event.target);
    const current = parseTrackId(button?.dataset.track);
    const next = current && trackByKey(current, event.key);
    if (!next) return;
    event.preventDefault();
    button?.parentElement?.querySelector<HTMLButtonElement>('[data-track="' + next + '"]')?.focus();
    nextTrack = next;
  }, { signal: startup.signal });
  // A native dashboard link can change the hash before React has loaded.
  window.addEventListener('hashchange', () => {
    if (!isDashboard()) nextTrack = undefined;
  }, { signal: startup.signal });
  window.addEventListener('storage', (event) => {
    if (event.key === PROFILE_RESET_STORAGE_KEY && readDashboardStorage()?.resetPending) {
      nextTrack = undefined;
      root.replaceChildren();
    }
  }, { signal: startup.signal });
}

const storage = template && isDashboard() ? readDashboardStorage() : undefined;
// Start the full app immediately when it needs to synchronize or apply a reset.
const canShowDashboard = storage && !storage.syncConfigured && !storage.resetPending;
let returning: Promise<void> | undefined;
if (canShowDashboard && storage.hasProfile) {
  // Retain only the parsed skyline from the build-time template for this view.
  const skyline = template?.content.querySelector('[data-dashboard-skyline]');
  skyline?.remove();
  returning = import('virtual:returning-dashboard').then(({ renderReturningDashboard }) => {
    if (startup.signal.aborted || !isDashboard()) return;
    const currentStorage = readDashboardStorage();
    if (!currentStorage || currentStorage.syncConfigured || currentStorage.resetPending) return;
    const profile = localStorage.getItem(PROFILE_STORAGE_KEY);
    const markup = profile && renderReturningDashboard(profile);
    if (markup) {
      // The renderer escapes saved data before producing dashboard markup.
      root.insertAdjacentHTML('beforeend', markup);
      if (skyline) root.querySelector('[data-startup-skyline]')?.replaceWith(skyline);
      enableStartupNavigation();
    }
  }).catch(() => {
    // The regular app still loads if startup rendering or storage is unavailable.
  });
} else if (template && canShowDashboard) {
  const quests = template.content.querySelector('[data-startup-quests]');
  if (quests) {
    // The local date may differ from the build date or build server's timezone.
    const rows = new Map(Array.from(quests.children, (row) => [row.getAttribute('data-quest'), row]));
    quests.replaceChildren(...questsForDate(todayStr()).map(({ id }) => rows.get(id)!));
    root.append(template.content);
    enableStartupNavigation();
  }
}
template?.content.replaceChildren();
template?.remove();

async function loadApp() {
  if (returning) {
    // If the smaller renderer stalls, give the app a chance to load in parallel.
    let timeout: number | undefined;
    try {
      await Promise.race([returning, new Promise<void>((ready) => { timeout = window.setTimeout(ready, 1500); })]);
    } finally {
      window.clearTimeout(timeout);
    }
  }
  return import('./main');
}

void loadApp().then(({ mountApp }) => {
  mountApp(root, isDashboard() ? nextTrack : undefined);
  startup.abort();
}).catch((error: unknown) => {
  startup.abort();
  console.error(error);
  const message = document.createElement('p');
  message.className = 'mx-auto max-w-4xl px-4 py-4 text-amber-200';
  message.setAttribute('role', 'alert');
  message.append('No se pudo cargar el curso. ');
  const reload = document.createElement('button');
  reload.type = 'button';
  reload.className = 'font-semibold underline';
  reload.textContent = 'Recargar página';
  reload.addEventListener('click', () => location.reload());
  message.append(reload);
  root.prepend(message);
});
