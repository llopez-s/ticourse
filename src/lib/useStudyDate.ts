import { useEffect, useState } from 'react';
import { millisecondsUntilNextDay, todayStr } from './util';

/** A quiet study screen still moves to the learner's next local day.
 * No per-second polling: wake at midnight and on return to a suspended tab. */
export function useStudyDate(): string {
  const [day, setDay] = useState(todayStr);
  useEffect(() => {
    let timer: number | undefined;
    function refresh() {
      if (timer !== undefined) window.clearTimeout(timer);
      const now = new Date();
      setDay(todayStr(now));
      timer = window.setTimeout(refresh, millisecondsUntilNextDay(now));
    }
    refresh();
    document.addEventListener('visibilitychange', refresh);
    window.addEventListener('pageshow', refresh);
    return () => {
      if (timer !== undefined) window.clearTimeout(timer);
      document.removeEventListener('visibilitychange', refresh);
      window.removeEventListener('pageshow', refresh);
    };
  }, []);
  return day;
}
