import { lazy, type ComponentType, type LazyExoticComponent } from 'react';
import { useParams } from 'react-router-dom';
import type { CatalogModule } from '../data/courseCatalog';
import { moduleById } from '../data/courseProgress';

const pages = new Map<string, LazyExoticComponent<ComponentType>>();

function pageFor(mod: CatalogModule) {
  let Page = pages.get(mod.id);
  if (!Page) {
    // Start the renderer while the loader index resolves and reuse the page on revisit.
    Page = lazy(async () => {
      const [{ default: ModulePage }, { default: content }] = await Promise.all([
        import('./ModulePage'),
        import('virtual:course-lesson-loaders').then(({ default: loaders }) => loaders[mod.id]()),
      ]);
      return { default: () => <ModulePage mod={mod} content={content} /> };
    });
    pages.set(mod.id, Page);
  }
  return Page;
}

export default function LessonRoute() {
  const { moduleId } = useParams();
  const mod = moduleById(moduleId ?? '');
  if (!mod) return <p className="text-slate-400">Lección no encontrada.</p>;
  const Page = pageFor(mod);
  return <Page key={mod.id} />;
}
