// Keep space for the task when text wraps or the viewport is short.
export function pinnedHeaderHeight(el: HTMLElement | null): number {
  const height = el?.offsetHeight ?? 0;
  return height <= window.innerHeight / 4 ? height : 0;
}

// A tall section must start below the sticky header. Near the end of a lesson
// the browser may already have reached the scroll limit with the target visible.
export function focusLessonBlock(el: HTMLElement) {
  if (el.tabIndex < 0) el.tabIndex = -1;
  el.focus({ preventScroll: true });
  el.scrollIntoView({ block: 'start', behavior: 'instant' });
  const clearance = pinnedHeaderHeight(document.querySelector('header')) + 16;
  const offset = el.getBoundingClientRect().top - clearance;
  if (offset < 0) window.scrollBy({top: offset, behavior: 'instant'});
}
