// Keep space for the task when text wraps or the viewport is short.
export function pinnedHeaderHeight(el: HTMLElement | null): number {
  const height = el?.offsetHeight ?? 0;
  return height <= window.innerHeight / 4 ? height : 0;
}
