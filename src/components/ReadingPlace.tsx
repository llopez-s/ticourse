import { useLayoutEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import { useSearchParams } from 'react-router-dom';
import { anchors, bookmarks, locate, saveReading, type Bookmark } from '../lib/reading';
import type { Block, TrackId } from '../lib/types';
import { useStore } from '../lib/store';

export function ReadingPlace({ track, lesson, blocks, intro, children }: {
  track: TrackId; lesson: string; blocks: Block[]; intro: ReactNode; children: ReactNode;
}) {
  const generation = useStore(s => s.resetGeneration);
  const points = useMemo(() => anchors(blocks, lesson, generation), [blocks, lesson, generation]);
  const [params] = useSearchParams();
  const root = useRef<HTMLDivElement>(null);
  const [initial] = useState(() => bookmarks(track, generation));
  const [mark, setMark] = useState(() => initial?.find(m => m.lesson === lesson));
  const [failed, setFailed] = useState(initial === null);
  const target = mark && locate(points, mark);
  const active = useRef(false);
  const reset = useRef(() => {});

  useLayoutEffect(() => {
    const items = root.current!.firstElementChild!.children;
    let pending: Bookmark | undefined;
    let timer: number | undefined;
    active.current = false;
    let last = -1;
    const flush = () => {
      clearTimeout(timer);
      if (!pending) return;
      if (!saveReading(track, lesson, generation, pending)) setFailed(true);
      pending = undefined;
    };
    reset.current = () => {
      active.current = false;
      last = -1;
      pending = undefined;
      clearTimeout(timer);
      if (!saveReading(track, lesson, generation)) setFailed(true);
      setMark(undefined);
      window.scrollTo({ top: 0, behavior: 'instant' });
      document.querySelector('h1')?.focus({ preventScroll: true });
    };
    const activate = () => { active.current = true; };
    const scroll = () => {
      if (!active.current || !items.length) return;
      const line = Math.min(innerHeight * 0.35, 240);
      let i = 0;
      while (i < items.length && items[i].getBoundingClientRect().bottom < line) i++;
      const index = Math.min(i, items.length - 1);
      if (index === last || items[index].getBoundingClientRect().top > innerHeight) return;
      last = index;
      pending = points[index];
      clearTimeout(timer);
      timer = window.setTimeout(flush, 450);
    };
    const inputs = ['wheel', 'touchmove', 'keydown', 'pointerdown'];
    inputs.forEach(name => window.addEventListener(name, activate, { passive: true }));
    window.addEventListener('scroll', scroll);
    window.addEventListener('pagehide', flush);
    document.addEventListener('visibilitychange', flush);
    return () => {
      inputs.forEach(name => window.removeEventListener(name, activate));
      window.removeEventListener('scroll', scroll);
      window.removeEventListener('pagehide', flush);
      document.removeEventListener('visibilitychange', flush);
      flush();
    };
  }, [points, track, lesson, generation, params]);

  function resume(index: number) {
    const el = root.current?.firstElementChild?.children[index] as HTMLElement | undefined;
    if (!el) return;
    active.current = false;
    el.tabIndex = -1;
    el.focus({ preventScroll: true });
    el.scrollIntoView({ block: 'start', behavior: 'instant' });
    window.scrollBy(0, -Math.min(120, innerHeight / 3));
  }

  useLayoutEffect(() => {
    if (!target || !params.has('resume') || params.has('video') || params.has('block')) return;
    const frame = requestAnimationFrame(() => resume(target.index));
    return () => cancelAnimationFrame(frame);
  }, [params, target]);

  return <>
    {failed && <p role="status" className="mb-4 text-amber-200">No se puede guardar la posición en este navegador. Puedes seguir leyendo.</p>}
    {mark && <div className="mb-5 flex flex-wrap items-center gap-3 text-sm text-slate-200">
      {target ? <button className="rounded-lg bg-cyan-400 px-4 py-3 font-bold text-ink-950" onClick={() => resume(target.index)}>
        {target.key === mark.key ? 'Retomar lectura' : 'Contenido actualizado · Volver al apartado'} · bloque {target.index + 1}
      </button> : <span>El apartado guardado ha cambiado. Revisa los objetivos.</span>}
      <button className="py-3 text-cyan-300 underline" onClick={() => reset.current()}>Empezar desde el principio</button>
      <span>Solo en este navegador. Los checkpoints se responden de nuevo al volver.</span>
    </div>}
    {intro}
    <div ref={root}>{children}</div>
  </>;
}
