import { afterEach, describe, expect, it, vi } from 'vitest';
import type { ExamDraft, ExamDraftRead } from './examDraft';
import { pausedExamClock, watchPausedExamClock } from './examDraftClock';

const draft: ExamDraft = {
  v: 1, track: 'opo', generation: 1, n: 2, minutes: 2, seed: 'clock', started: 1_000,
  deadline: 121_000, revision: [['q1', 1], ['q2', 2]], answers: [{ chosen: 0 }],
  chosen: null, conf: 'med', tab: 'tab',
};
function setup(time: number) {
  vi.useFakeTimers();
  vi.setSystemTime(time);
  const window = new EventTarget();
  const document = new EventTarget();
  vi.stubGlobal('window', window);
  vi.stubGlobal('document', document);
  const storage = (key: string | null) => {
    const event = Object.assign(new Event('storage'), { key });
    window.dispatchEvent(event);
  };
  return { window, document, storage };
}
afterEach(() => { vi.useRealTimers(); vi.unstubAllGlobals(); });

describe('paused exam clock lifecycle', () => {
  it('wakes on displayed minute boundaries, expires, and cancels listeners when the page leaves', () => {
    const { document, window } = setup(60_999);
    const read: ExamDraftRead = { status: 'ok', draft };
    const refresh = vi.fn(() => pausedExamClock(read, 1, Date.now()).refreshIn);
    const stop = watchPausedExamClock(refresh);
    expect(refresh).toHaveBeenCalledTimes(1);
    expect(vi.getTimerCount()).toBe(1);
    vi.advanceTimersByTime(1);
    expect(refresh).toHaveBeenCalledTimes(2);
    expect(refresh).toHaveLastReturnedWith(60_000);
    // A resumed browser may have skipped a tick; re-read wall time immediately.
    vi.setSystemTime(120_999);
    document.dispatchEvent(new Event('visibilitychange'));
    window.dispatchEvent(new Event('pageshow'));
    expect(vi.getTimerCount()).toBe(1);
    expect(refresh).toHaveLastReturnedWith(1);
    vi.advanceTimersByTime(1);
    expect(refresh).toHaveLastReturnedWith(null);
    expect(vi.getTimerCount()).toBe(0);
    stop();
    const calls = refresh.mock.calls.length;
    document.dispatchEvent(new Event('visibilitychange'));
    window.dispatchEvent(new Event('pageshow'));
    expect(refresh).toHaveBeenCalledTimes(calls);
  });

  it('re-reads only relevant cross-tab storage events and removes the timer when all answers are submitted', () => {
    const { storage } = setup(1_000);
    let read: ExamDraftRead = { status: 'ok', draft };
    const refresh = vi.fn(() => pausedExamClock(read, 1, Date.now()).refreshIn);
    const stop = watchPausedExamClock(refresh, 'exam:opo');
    storage('exam:other');
    expect(refresh).toHaveBeenCalledTimes(1);
    storage('exam:opo');
    expect(refresh).toHaveBeenCalledTimes(2);
    expect(vi.getTimerCount()).toBe(1);
    read = { status: 'ok', draft: { ...draft, answers: [{ chosen: 0 }, { chosen: -1 }] } };
    storage(null);
    expect(refresh).toHaveBeenCalledTimes(3);
    expect(refresh).toHaveLastReturnedWith(null);
    expect(vi.getTimerCount()).toBe(0);
    stop();
    storage('exam:opo');
    expect(refresh).toHaveBeenCalledTimes(3);
  });

  it('does not subscribe to storage in the exam page, and cancels a still-running tick at unmount', () => {
    const { storage, window, document } = setup(1_000);
    const refresh = vi.fn(() => 60_000);
    const stop = watchPausedExamClock(refresh);
    storage('exam:opo');
    expect(refresh).toHaveBeenCalledTimes(1);
    expect(vi.getTimerCount()).toBe(1);
    stop();
    expect(vi.getTimerCount()).toBe(0);
    window.dispatchEvent(new Event('pageshow'));
    document.dispatchEvent(new Event('visibilitychange'));
    vi.advanceTimersByTime(120_000);
    expect(refresh).toHaveBeenCalledTimes(1);
  });
});
