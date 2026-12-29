import type { ExamDraftRead } from './examDraft';

export interface PausedExamStatus {
  minutesLeft: number;
  answered: number;
  total: number;
}

/** A bank-free view of the same absolute deadline on the dashboard and exam page. */
export function pausedExamClock(read: ExamDraftRead | null, generation: number, now: number): {
  paused: PausedExamStatus | undefined;
  refreshIn: number | null;
} {
  if (read?.status !== 'ok' || read.draft.generation !== generation)
    return { paused: undefined, refreshIn: null };
  const draft = read.draft;
  const left = Math.max(0, draft.deadline - now);
  const answered = draft.answers.length;
  const total = draft.revision.length;
  return {
    paused: { minutesLeft: Math.ceil(left / 60_000), answered, total },
    // Wake on the next displayed minute (or expiry), never keep a clock for
    // a fully submitted draft that is only waiting to be corrected.
    refreshIn: left > 0 && answered < total ? (left - 1) % 60_000 + 1 : null,
  };
}

/** Re-read at the next visible boundary or when a backgrounded tab returns.
 * The dashboard also listens for edits to its draft in another tab; the exam
 * page receives storage changes from its own draft owner instead. */
export function watchPausedExamClock(refresh: () => number | null, storageKey?: string) {
  let timer: ReturnType<typeof setTimeout> | undefined;
  function update() {
    clearTimeout(timer);
    timer = undefined;
    const delay = refresh();
    if (delay !== null) timer = setTimeout(update, delay);
  }
  const onStorage = (event: StorageEvent) => {
    if (event.key === null || event.key === storageKey) update();
  };
  update();
  document.addEventListener('visibilitychange', update);
  window.addEventListener('pageshow', update);
  if (storageKey !== undefined) window.addEventListener('storage', onStorage);
  return () => {
    clearTimeout(timer);
    document.removeEventListener('visibilitychange', update);
    window.removeEventListener('pageshow', update);
    if (storageKey !== undefined) window.removeEventListener('storage', onStorage);
  };
}
